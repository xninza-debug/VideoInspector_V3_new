"""Conservative media assembly diagnostics and verified remux helper.

Never guesses segment order from filesystem order when a manifest is available.
Never removes source fragments. DRM/access-control bypass is intentionally absent.
"""
from __future__ import annotations
import json, hashlib, shutil, subprocess
from pathlib import Path
from urllib.parse import urlsplit
from datetime import datetime, timezone

def sha256(path):
    h=hashlib.sha256()
    with open(path,"rb") as f:
        for block in iter(lambda:f.read(1024*1024),b""): h.update(block)
    return h.hexdigest()

def inspect_fragments(paths):
    rows=[]
    for item in paths:
        p=Path(item)
        if not p.is_file(): continue
        size=p.stat().st_size
        with p.open("rb") as f: head=f.read(32)
        kind="UNKNOWN"
        if head.startswith(b"\x47") or (len(head)>188 and head[188:189]==b"\x47"): kind="TS_POSSIBLE"
        elif len(head)>=8 and head[4:8]==b"ftyp": kind="MP4_OR_FMP4"
        elif head.startswith(b"<!DOCTYPE") or head.startswith(b"<html") or b"<html" in head[:32].lower(): kind="HTML_ERROR"
        rows.append({"path":str(p),"size":size,"sha256":sha256(p),"kind":kind,
                     "empty":size==0,"valid_payload_hint":kind not in ("HTML_ERROR","UNKNOWN") and size>0})
    return rows

def validate_with_ffmpeg(source, output_report=None, decode=False):
    ffmpeg=shutil.which("ffmpeg")
    ffprobe=shutil.which("ffprobe")
    result={"ffmpeg_available":bool(ffmpeg),"ffprobe_available":bool(ffprobe),
            "source":str(source),"probe":"NOT_RUN","decode":"NOT_RUN","errors":[]}
    if ffprobe:
        p=subprocess.run([ffprobe,"-v","error","-show_format","-show_streams","-of","json",str(source)],
                         capture_output=True,text=True,timeout=120)
        result["probe"]="PASS" if p.returncode==0 else "FAIL"
        if p.returncode: result["errors"].append(p.stderr[-3000:])
        else:
            try:
                data=json.loads(p.stdout); result["streams"]=[{"codec_type":x.get("codec_type"),"codec_name":x.get("codec_name")} for x in data.get("streams",[])]
                result["duration"]=data.get("format",{}).get("duration")
            except Exception as exc: result["errors"].append(str(exc))
    if decode and ffmpeg:
        p=subprocess.run([ffmpeg,"-v","error","-i",str(source),"-f","null","-"],
                         capture_output=True,text=True,timeout=180)
        result["decode"]="PASS" if p.returncode==0 else "FAIL"
        if p.returncode: result["errors"].append(p.stderr[-3000:])
    if output_report:
        Path(output_report).write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding="utf-8")
    return result

def remux_copy(source, destination):
    ffmpeg=shutil.which("ffmpeg")
    if not ffmpeg: return {"status":"SKIPPED","reason":"FFmpeg not installed"}
    source,destination=Path(source),Path(destination)
    destination.parent.mkdir(parents=True,exist_ok=True)
    tmp=destination.with_suffix(destination.suffix+".part")
    p=subprocess.run([ffmpeg,"-y","-v","error","-i",str(source),"-map","0","-c","copy","-movflags","+faststart",str(tmp)],
                     capture_output=True,text=True,timeout=180)
    if p.returncode or not tmp.exists() or tmp.stat().st_size==0:
        try: tmp.unlink()
        except OSError: pass
        return {"status":"FAILED","error":p.stderr[-3000:]}
    check=validate_with_ffmpeg(tmp,decode=False)
    if check.get("probe")!="PASS":
        try: tmp.unlink()
        except OSError: pass
        return {"status":"FAILED","reason":"Remux output failed ffprobe validation","validation":check}
    tmp.replace(destination)
    return {"status":"SUCCESS","output":str(destination),"bytes":destination.stat().st_size,"validation":check}

def write_merge_audit(session_dir, fragment_paths):
    root=Path(session_dir)/"analysis"; root.mkdir(parents=True,exist_ok=True)
    rows=inspect_fragments(fragment_paths)
    payload={"schema":"VideoInspector SmartMerge audit v1","created_at_utc":datetime.now(timezone.utc).isoformat(),
      "fragment_count":len(rows),"total_bytes":sum(x["size"] for x in rows),
      "html_error_count":sum(x["kind"]=="HTML_ERROR" for x in rows),
      "unknown_count":sum(x["kind"]=="UNKNOWN" for x in rows),
      "fragments":rows,"source_files_preserved":True,
      "limitations":["Filesystem order is not proof of manifest order.","TS/fMP4 signatures are preliminary hints, not full validation.",
       "This audit does not decrypt DRM or bypass HTTP authorization."]}
    out=root/"smartmerge_audit.json"; out.write_text(json.dumps(payload,ensure_ascii=False,indent=2),encoding="utf-8")
    return out,payload


def assemble_local_manifest(manifest_path, destination):
    """Assemble a locally saved HLS manifest via FFmpeg copy-remux.

    Only local, unencrypted manifests are accepted. Remote URLs and key tags
    are not fetched/decrypted by this helper.
    """
    manifest=Path(manifest_path).resolve()
    destination=Path(destination).resolve()
    if not manifest.is_file(): return {"status":"FAILED","reason":"Manifest file not found"}
    text=manifest.read_text(encoding="utf-8",errors="replace")
    if "#EXT-X-KEY:" in text and "METHOD=NONE" not in text:
        return {"status":"BLOCKED","reason":"Encrypted HLS manifest; no key retrieval/decryption attempted"}
    for line in text.splitlines():
        line=line.strip()
        if not line or line.startswith("#"): continue
        parsed=urlsplit(line)
        if parsed.scheme in ("http","https"):
            return {"status":"BLOCKED","reason":"Manifest references remote resources; local-only assembly required"}
        candidate=(manifest.parent/line).resolve()
        try: candidate.relative_to(manifest.parent)
        except ValueError: return {"status":"BLOCKED","reason":"Manifest resource escapes its local workspace"}
        if not candidate.is_file():
            return {"status":"FAILED","reason":f"Missing local segment: {candidate.name}"}
    ffmpeg=shutil.which("ffmpeg")
    if not ffmpeg: return {"status":"SKIPPED","reason":"FFmpeg not installed"}
    destination.parent.mkdir(parents=True,exist_ok=True)
    tmp=destination.with_suffix(destination.suffix+".part")
    proc=subprocess.run([ffmpeg,"-y","-v","error","-protocol_whitelist","file,crypto,data",
                         "-i",str(manifest),"-map","0","-c","copy","-movflags","+faststart",str(tmp)],
                        capture_output=True,text=True,timeout=300)
    if proc.returncode or not tmp.exists() or tmp.stat().st_size==0:
        try: tmp.unlink()
        except OSError: pass
        return {"status":"FAILED","error":proc.stderr[-3000:]}
    validation=validate_with_ffmpeg(tmp,decode=False)
    if validation.get("probe")!="PASS":
        try: tmp.unlink()
        except OSError: pass
        return {"status":"FAILED","reason":"Output validation failed","validation":validation}
    tmp.replace(destination)
    return {"status":"SUCCESS","output":str(destination),"bytes":destination.stat().st_size,
            "validation":validation,"source_manifest_preserved":True}
