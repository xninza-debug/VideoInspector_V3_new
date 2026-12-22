# Optional independent capture modules

These modules are separate from the normal CDP analyzer and do not replace it.

## 1. Independent screen / connection recorder

Run from the project root:

`python 01_ANALYZER/independent_recorder.py record --interval 2 --duration 0 --output recordings/independent`

Stop with Ctrl+C. It records changed screenshots and periodic OS network-connection metadata. The OS connection list is not a per-request browser network trace and may require elevated permissions. Optional packages: `pyautogui`, `psutil`.

Analyze an existing session:

`python 01_ANALYZER/independent_recorder.py analyze --session recordings/independent/<session-folder>`

Add `--ocr` only when `easyocr` is installed. OCR is offline and optional.

## 2. Proxy capture addon

Optional and deliberately separate. Install `mitmproxy` and run menu option 14. It starts a local proxy at `127.0.0.1:8080`; the user must configure the browser proxy manually. HTTPS inspection may require explicitly trusting the local proxy CA. This changes the browser's network path and is not equivalent to passive CDP observation. Do not use it on sensitive browsing sessions.

The addon records request/response metadata, header names, cookie-name presence, and selected text response bodies up to 5 MiB. Raw Cookie and Authorization values are not written. Response bodies may still contain private page data; keep the capture folder local and review it before sharing.

Analyze:

`python 01_ANALYZER/capture_analyzer.py --session recordings/proxy_capture`

## 3. Scope and limits

- These modules do not extract browser credentials, bypass access controls, defeat DRM, or decrypt protected media.
- The independent recorder's optional `--url` performs an explicit ordinary HTTP GET; it is not browser request interception and does not automatically inherit browser cookies.
- Screen capture can contain private information. Close sensitive windows before recording.
