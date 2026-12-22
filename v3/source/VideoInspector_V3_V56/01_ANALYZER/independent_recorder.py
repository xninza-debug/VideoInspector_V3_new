#!/usr/bin/env python3
"""Independent screen/network/HTTP recorder. No F12, CDP, or browser injection."""
import argparse, json, time, hashlib, threading, urllib.request, urllib.error, urllib.parse
from datetime import datetime, timezone
from pathlib import Path

def now(): return datetime.now(timezone.utc).isoformat(timespec='milliseconds')
def log(path, kind, **data):
    with path.open('a', encoding='utf-8') as f:
        f.write(json.dumps({'time':now(),'kind':kind,**data},ensure_ascii=False)+'\n')
def screen_worker(folder, stop, interval, errors):
    try:
        import pyautogui
        prev=None; i=0
        (folder/'frames').mkdir(exist_ok=True)
        while not stop.is_set():
            try:
                img=pyautogui.screenshot(); digest=hashlib.sha256(img.tobytes()).hexdigest()
                changed=digest!=prev; filename=None
                if changed:
                    filename=f'frames/{i:06d}.png'; img.save(folder/filename)
                pos=pyautogui.position()
                log(folder/'screen.jsonl','screen',frame=filename,changed=changed,sha256=digest,mouse=[pos.x,pos.y],size=list(img.size))
                prev=digest;i+=1
            except Exception as e: errors.append('screen: '+str(e));break
            stop.wait(interval)
    except Exception as e: errors.append('screen init: '+str(e))
def network_worker(folder,stop,interval,errors):
    try:
        import psutil
        while not stop.is_set():
            try:
                rows=[]
                for c in psutil.net_connections(kind='inet'):
                    def addr(a): return [a.ip,a.port] if a else None
                    rows.append({'local':addr(c.laddr),'remote':addr(c.raddr),'status':c.status,'pid':c.pid,'type':str(c.type)})
                log(folder/'network.jsonl','connections',connections=rows)
            except (psutil.AccessDenied,PermissionError) as e:
                errors.append('network permission: '+str(e));break
            except Exception as e: errors.append('network: '+str(e));break
            stop.wait(interval)
    except Exception as e: errors.append('network init: '+str(e))
def http_worker(folder,stop,interval,url,errors):
    # Explicit public HTTP GET only. No cookies, credentials, interception or TLS bypass.
    parsed=urllib.parse.urlsplit(url)
    if parsed.scheme not in ('http','https') or not parsed.hostname:
        errors.append('Invalid HTTP URL');return
    i=0
    while not stop.is_set():
        entry={'url':url}
        try:
            req=urllib.request.Request(url,headers={'User-Agent':'PageRecorder/1.0'})
            with urllib.request.urlopen(req,timeout=10) as res:
                raw=res.read(1024*1024+1)
                entry.update(status=res.status,final_url=res.url,headers=dict(res.headers),truncated=len(raw)>1024*1024)
                body=raw[:1024*1024]
                filename=f'http/{i:06d}.bin';(folder/'http').mkdir(exist_ok=True)
                (folder/filename).write_bytes(body)
                entry['body_file']=filename
        except urllib.error.HTTPError as e:
            entry.update(status=e.code,error=str(e))
        except Exception as e: entry['error']=str(e)
        log(folder/'http.jsonl','http',**entry);i+=1
        stop.wait(interval)
def record(args):
    folder=Path(args.output)/datetime.now().strftime('%Y%m%d_%H%M%S_%f')
    folder.mkdir(parents=True)
    (folder/'config.json').write_text(json.dumps({'started':now(),'url':args.url,'interval':args.interval,'duration':args.duration},indent=2),encoding='utf-8')
    stop=threading.Event();errors=[];workers=[]
    for func,params in [(screen_worker,(folder,stop,args.interval,errors)),(network_worker,(folder,stop,args.interval,errors))]:
        t=threading.Thread(target=func,args=params,daemon=True);t.start();workers.append(t)
    if args.url:
        t=threading.Thread(target=http_worker,args=(folder,stop,args.http_interval,args.url,errors),daemon=True);t.start();workers.append(t)
    print('Recording:',folder.resolve(),'\nCtrl+C to stop. Close sensitive windows first.')
    try:
        if args.duration==0:
            while True: time.sleep(.3)
        else: time.sleep(args.duration)
    except KeyboardInterrupt: pass
    finally:
        stop.set()
        for t in workers:t.join(timeout=12)
        (folder/'errors.json').write_text(json.dumps(errors,ensure_ascii=False,indent=2),encoding='utf-8')
        print('Saved:',folder.resolve(),'Errors:',errors)
def analyze(args):
    folder=Path(args.session); timeline=[]
    for name in ('screen','network','http'):
        p=folder/(name+'.jsonl')
        if p.exists():
            for line in p.read_text(encoding='utf-8').splitlines():
                if line.strip():
                    try:timeline.append(json.loads(line))
                    except json.JSONDecodeError:pass
    timeline.sort(key=lambda e:e['time'])
    reader=None
    if args.ocr:
        import easyocr
        reader=easyocr.Reader(['ko','en'],gpu=False)
    prev=set()
    for e in timeline:
        if e['kind']=='screen' and e.get('frame') and reader:
            matches=reader.readtext(str(folder/e['frame']),detail=1)
            e['ocr']=[{'text':text,'box':box,'confidence':float(conf)} for box,text,conf in matches]
            current={x['text'] for x in e['ocr']}
            e['new_text']=sorted(current-prev);e['removed_text']=sorted(prev-current);prev=current
    counts={k:sum(e['kind']==k for e in timeline) for k in ('screen','connections','http')}
    (folder/'timeline.json').write_text(json.dumps({'counts':counts,'events':timeline},ensure_ascii=False,indent=2),encoding='utf-8')
    with (folder/'timeline.jsonl').open('w',encoding='utf-8') as f:
        for e in timeline:f.write(json.dumps(e,ensure_ascii=False)+'\n')
    print('Saved:',(folder/'timeline.json').resolve(),'Counts:',counts)
def main():
    p=argparse.ArgumentParser(description='F12/CDP-free local session recorder')
    sub=p.add_subparsers(dest='command',required=True)
    r=sub.add_parser('record');r.add_argument('--url',default='',help='Optional explicit URL for independent GET requests')
    r.add_argument('--interval',type=float,default=2);r.add_argument('--http-interval',type=float,default=30)
    r.add_argument('--duration',type=float,default=120,help='0 = until Ctrl+C');r.add_argument('--output',default='recordings')
    a=sub.add_parser('analyze');a.add_argument('--session',required=True);a.add_argument('--ocr',action='store_true')
    args=p.parse_args()
    if args.command=='record':
        if args.interval<.2 or args.http_interval<5 or args.duration<0:p.error('interval >= 0.2, http-interval >= 5, duration >= 0')
        record(args)
    else:analyze(args)
if __name__=='__main__':main()
