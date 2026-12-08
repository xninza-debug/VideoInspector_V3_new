# Offline, local-only download engine verification. ffprobe is optional.
from pathlib import Path
from hls_self_test import run_hls_self_tests
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.request import Request, urlopen
import threading, hashlib, subprocess, tempfile, json, shutil, struct, time
HERE=Path(__file__).resolve().parent
RESULTS=HERE/'tvmon_test_results'
RUN_DIR=RESULTS/'self_test'
RUN_DIR.mkdir(parents=True, exist_ok=True)
SRC=HERE/'sample_test.mp4'
DATA=SRC.read_bytes()

def inspect_mp4(path):
    data=path.read_bytes()
    boxes=[]; pos=0
    while pos+8 <= len(data):
        size=struct.unpack('>I',data[pos:pos+4])[0]
        typ=data[pos+4:pos+8].decode('latin1')
        header=8
        if size==1:
            if pos+16>len(data): raise RuntimeError('truncated extended MP4 box')
            size=struct.unpack('>Q',data[pos+8:pos+16])[0]; header=16
        elif size==0:
            size=len(data)-pos
        if size<header or pos+size>len(data): raise RuntimeError(f'invalid/truncated MP4 box: {typ}')
        boxes.append(typ); pos+=size
    if pos != len(data): raise RuntimeError('trailing/truncated MP4 bytes')
    required={'ftyp','moov','mdat'}
    missing=required-set(boxes)
    if missing: raise RuntimeError('MP4 required boxes missing: '+','.join(sorted(missing)))
    return {'top_level_boxes':boxes,'bytes':len(data),'container':'ISO-BMFF/MP4'}

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path != '/sample.mp4': self.send_error(404); return
        r=self.headers.get('Range')
        if r:
            a,b=r.replace('bytes=','').split('-',1); a=int(a); b=int(b) if b else len(DATA)-1
            part=DATA[a:b+1]
            self.send_response(206); self.send_header('Content-Type','video/mp4')
            self.send_header('Content-Range',f'bytes {a}-{b}/{len(DATA)}')
            self.send_header('Content-Length',str(len(part))); self.end_headers(); self.wfile.write(part); return
        self.send_response(200); self.send_header('Content-Type','video/mp4')
        self.send_header('Content-Length',str(len(DATA))); self.send_header('Accept-Ranges','bytes')
        self.end_headers(); self.wfile.write(DATA)
    def log_message(self,*a): pass

server=ThreadingHTTPServer(('127.0.0.1',0),Handler)
threading.Thread(target=server.serve_forever,daemon=True).start()
url=f'http://127.0.0.1:{server.server_port}/sample.mp4'
out=RUN_DIR/'self_test_download.mp4'; tmp=RUN_DIR/'self_test_download.mp4.part'
report={'test':'TVMON V2.9.6 offline download and HLS self-test','started_at':time.strftime('%Y-%m-%d %H:%M:%S'),'checks':{}}
try:
    with urlopen(Request(url,headers={'Range':'bytes=0-0'}),timeout=5) as r:
        assert r.status==206 and r.read()==DATA[:1], 'Range probe failed'
        report['checks']['http_range']='PASS (206)'
    h=hashlib.sha256(); n=0
    with urlopen(Request(url,headers={'User-Agent':'TVMON-Diagnostic/2.9.6'}),timeout=10) as r:
        assert r.status==200
        report['checks']['http_download']='PASS (200)'
        with tmp.open('wb') as f:
            while True:
                chunk=r.read(1024*1024)
                if not chunk: break
                f.write(chunk); h.update(chunk); n+=len(chunk)
    assert n==len(DATA), f'size mismatch {n}/{len(DATA)}'
    tmp.replace(out)
    assert hashlib.sha256(out.read_bytes()).hexdigest()==hashlib.sha256(DATA).hexdigest()
    report['checks']['size']='PASS'; report['checks']['sha256']='PASS'
    report['checks']['mp4_structure']=inspect_mp4(out)
    ffprobe=shutil.which('ffprobe')
    if ffprobe:
        probe=subprocess.run([ffprobe,'-v','error','-show_entries','format=format_name,duration','-of','json',str(out)],capture_output=True,text=True,timeout=15)
        if probe.returncode==0:
            report['checks']['ffprobe']=json.loads(probe.stdout)
        else:
            report['checks']['ffprobe']='AVAILABLE_BUT_FAILED: '+probe.stderr.strip()
            report['checks']['ffprobe_note']='MP4 box validation passed; ffprobe playback metadata check did not.'
    else:
        report['checks']['ffprobe']='SKIPPED (ffprobe not installed)'
        report['checks']['ffprobe_note']='Internal ISO-BMFF structure check used instead; install FFmpeg only if ffprobe duration/decoder validation is desired.'
    report['checks']['hls_local_tests']=run_hls_self_tests(RUN_DIR)
    report.update({'result':'PASS','downloaded_bytes':n,'sha256':h.hexdigest(),'finished_at':time.strftime('%Y-%m-%d %H:%M:%S')})
except Exception as e:
    report.update({'result':'FAIL','error':repr(e),'finished_at':time.strftime('%Y-%m-%d %H:%M:%S')})
    raise
finally:
    server.shutdown(); server.server_close()
    if tmp.exists(): tmp.unlink()
    if out.exists(): out.unlink()
    (RUN_DIR/'self_test_result.json').write_text(json.dumps(report,ensure_ascii=True,indent=2),encoding='utf-8')
    print(json.dumps(report,ensure_ascii=True,indent=2))
