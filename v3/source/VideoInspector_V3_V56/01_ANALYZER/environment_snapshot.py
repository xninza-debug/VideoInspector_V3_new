"""Reproducibility metadata; deliberately excludes cookies and credential values."""
import json, platform, sys
from datetime import datetime, timezone
from pathlib import Path

def write_environment(session_dir, browser_info=None, config=None):
    payload={"schema":"VideoInspector V3 environment v1","schema_version":1,
      "captured_at_utc":datetime.now(timezone.utc).isoformat(),
      "python":{"version":sys.version,"executable_name":Path(sys.executable).name},
      "platform":{"system":platform.system(),"release":platform.release(),"machine":platform.machine()},
      "browser":{k:v for k,v in (browser_info or {}).items() if k in {"Browser","Protocol-Version","User-Agent","V8-Version","WebKit-Version"}},
      "cdp_mode":"attach-only","credential_values_saved":False,
      "config_summary":{"host":(config or {}).get("cdp",{}).get("host"),
                        "port":(config or {}).get("cdp",{}).get("port")}}
    out=Path(session_dir)/"environment.json"
    out.write_text(json.dumps(payload,ensure_ascii=False,indent=2),encoding="utf-8")
    return out
