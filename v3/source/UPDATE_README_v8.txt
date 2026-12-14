VideoInspector V3 - v8 shutdown callback fix
Build date: 2026-11-30

This is an OVERLAY update for the latest VideoInspector_V3_new source.
Do not delete or replace unrelated source files.

Replace:
  source/browser_manager.py

Add:
  source/tests/shutdown_callback_test.py

Purpose:
- Prevent queued Playwright request/response callbacks from touching closed
  Playwright objects after V3 listener detach / playwright.stop().
- Keep Chrome Beta attach-only behavior unchanged.
- Preserve the existing raw-event policy during normal collection.
- Add a regression test for late callbacks after shutdown.

Why this change is required:
The 2026-11-30 17:10 result showed repeated CancelledError and
TargetClosedError exceptions from browser_manager.py::_on_request after
shutdown had already started. The callback was still calling
request.all_headers() after the Playwright connection was being torn down.

Test:
  cd /d G:\VideoInspector_V3_new\source
  python tests\shutdown_callback_test.py

Expected:
  SHUTDOWN CALLBACK TEST OK
