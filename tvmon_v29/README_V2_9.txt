TVMON Standalone Diagnostic V2.9.6
==================================

CMD and encoding
----------------
- CMD operational output is English-only.
- Batch files contain ASCII commands only and use Windows CRLF line endings.
- Korean explanations are kept in this README and are not printed by BAT files.
- Python stdout/stderr are displayed live and copied to UTF-8 transcript files.

실행 화면은 영문만 사용합니다. 한글 설명은 이 문서에만 두며 BAT 파일과 CMD 출력에는 넣지 않습니다.

Run
---
1. Start Chrome Beta with CDP port 9222 enabled.
2. Run run_tvmon_v2_9.bat.
3. Wait for [READY].
4. Open a page containing media that you are authorized to inspect and play it.
5. Press Enter or Ctrl+C to request controlled shutdown.

Self-test
---------
- run_self_test.bat is not required for every run.
- Run it after updates or when troubleshooting.
- It uses a local loopback test server and synthetic test media. It does not verify a remote website.

Results
-------
All runtime output is stored under tvmon_test_results:
 tvmon_test_results/
   launcher_*.txt
   launcher_self_test_*.txt
   self_test/
   tvmon_v2_9_YYYYMMDD_HHMMSS/
      cmd_tvmon_*.txt
      events.jsonl
      manifests/
      downloads/

HLS behavior
------------
- Parses master/media playlists, relative URIs, query strings, EXTINF, EXT-X-MAP, EXT-X-BYTERANGE, implicit byte-range offsets, EXT-X-KEY and EXT-X-SESSION-KEY.
- Chooses the highest-bandwidth variant when no separate audio rendition is required.
- Requires EXT-X-ENDLIST before treating a playlist as complete VOD.
- Checks HTTP 206 and Content-Range for byte-range resources.
- Downloads supported, complete, unencrypted HLS resources using the observed browser request headers. Cookie/Authorization are forwarded only to the playlist origin.
- Encrypted/key-signaled streams are reported and skipped. No key retrieval, license exchange, AES/SAMPLE-AES decryption, or DRM bypass is performed.
- Separate audio rendition muxing and nested master playlists are reported as unsupported.
- A successful byte concatenation is not proof of playable media; use ffprobe or a media player for final validation.

Requirements
------------
- Windows 10 or later
- Python 3.10+
- Playwright Python package
- Chrome Beta with CDP endpoint http://127.0.0.1:9222
- ffprobe optional


V2.9.6 DOWNLOAD FOCUS
- Direct media downloads reuse the browser request context and remove partial Range headers before requesting the complete file.
- HLS variant and segment requests reuse ordinary browser request headers; Cookie/Authorization are restricted to the playlist origin.
- Encrypted HLS remains classified and skipped; no key retrieval or decryption is performed.
