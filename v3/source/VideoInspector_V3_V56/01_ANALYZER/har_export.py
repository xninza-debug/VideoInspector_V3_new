"""Privacy-conscious HAR 1.2 exporter for VideoInspector V3 event streams."""
from __future__ import annotations
import json, base64, hashlib
from pathlib import Path
from datetime import datetime, timezone
from urllib.parse import urlsplit, urlunsplit

SENSITIVE = {"cookie", "set-cookie", "authorization", "proxy-authorization", "x-api-key"}

def _headers(value, redact=True):
    out=[]
    if isinstance(value, dict):
        items=value.items()
    elif isinstance(value, list):
        items=((x.get("name"),x.get("value")) for x in value if isinstance(x,dict))
    else:
        items=[]
    for k,v in items:
        if k is None: continue
        name=str(k)
        out.append({"name":name,"value":"[REDACTED]" if redact and name.lower() in SENSITIVE else str(v)})
    return out

def _safe_url(url, redact=True):
    try:
        p=urlsplit(str(url or ""))
        return urlunsplit((p.scheme,p.netloc,p.path,"[REDACTED]" if redact and p.query else p.query,""))
    except Exception: return str(url or "")

def export_har(session_dir, redact=True):
    session=Path(session_dir)
    entries=[]
    for path in sorted(session.rglob("events_*.jsonl")):
        for line in path.read_text(encoding="utf-8",errors="replace").splitlines():
            try: e=json.loads(line)
            except Exception: continue
            d=e.get("data") if isinstance(e.get("data"),dict) else e
            typ=str(e.get("event_type") or e.get("type") or "").upper()
            if not any(x in typ for x in ("REQUEST","RESPONSE","FINISHED","FAILED")): continue
            url=d.get("url") or d.get("request_url")
            if not url or not str(url).startswith(("http://","https://")): continue
            started=e.get("timestamp") or d.get("timestamp") or datetime.now(timezone.utc).isoformat()
            method=d.get("method") or "GET"
            status=d.get("status") or d.get("status_code") or 0
            try: status=int(status)
            except Exception: status=0
            req_headers=_headers(d.get("headers") or d.get("request_headers"),redact)
            resp_headers=_headers(d.get("response_headers"),redact)
            mime=d.get("mime_type") or d.get("content_type") or ""
            try: size=int(d.get("content_length") or d.get("size") or 0)
            except Exception: size=0
            correlation_seed = str(d.get("request_id") or (url + "|" + str(started))).encode("utf-8", "replace")
            trace_id = hashlib.sha256(correlation_seed).hexdigest()[:32]
            span_id = hashlib.sha256(b"span|" + correlation_seed).hexdigest()[:16]
            entries.append({"startedDateTime":started,"time":0,
              "request":{"method":str(method),"url":_safe_url(url,redact),"httpVersion":"",
                "cookies":[],"headers":req_headers,"queryString":[],"headersSize":-1,"bodySize":-1},
              "response":{"status":status,"statusText":"","httpVersion":"","cookies":[],
                "headers":resp_headers,"content":{"size":size,"mimeType":str(mime)},"redirectURL":"",
                "headersSize":-1,"bodySize":size if size else -1},
              "cache":{},"timings":{"send":-1,"wait":-1,"receive":-1},
              "_vi_event_type":typ,"_vi_request_id":d.get("request_id"),
              "_vi_trace_id":trace_id,"_vi_span_id":span_id})
    entries.sort(key=lambda x:x["startedDateTime"])
    payload={"log":{"version":"1.2","creator":{"name":"VideoInspector V3","version":"56"},
      "pages":[],"entries":entries,"comment":"Request/response metadata only; response bodies are not captured. Query strings and credentials are redacted by default."}}
    out=session/"analysis"/"session.har"
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps(payload,ensure_ascii=False,indent=2),encoding="utf-8")
    return out, len(entries)
