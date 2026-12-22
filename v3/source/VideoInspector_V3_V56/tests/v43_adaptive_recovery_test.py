import json
from pathlib import Path

from adaptive_interference_engine import AdaptiveInterferenceEngine
from separate_tab_analyzer import SeparateTabAnalyzer


def test_interference_engine_detects_explicit_devtools_notice():
    engine = AdaptiveInterferenceEngine()
    result = engine.observe("page-1", "https://site.example/watch", [
        {"media": [{"current_time": 12, "paused": False}],
         "frames": [{"url": "https://player.example/embed"}],
         "interference_signals": ["DEVTOOLS_DETECTED"]}
    ], now=100.0)
    assert result["disruption_detected"] is True
    assert result["strategy"] == "SEPARATE_TAB_FALLBACK"
    assert "DEVTOOLS_DETECTED" in result["reasons"]


def test_interference_engine_does_not_open_tab_for_plain_iframe():
    engine = AdaptiveInterferenceEngine()
    result = engine.observe("page-1", "https://site.example/watch", [
        {"media": [{"current_time": 0, "paused": True}],
         "frames": [{"url": "https://player.example/embed"}],
         "interference_signals": []}
    ], now=100.0)
    assert result["disruption_detected"] is False
    assert result["strategy"] == "ORIGINAL_PAGE_PRIMARY"


def test_interference_engine_detects_player_disappearance_with_frame():
    engine = AdaptiveInterferenceEngine()
    engine.observe("page-1", "https://site.example/watch", [
        {"media": [{"current_time": 1}], "frames": [], "interference_signals": []}
    ], now=100.0)
    result = engine.observe("page-1", "https://site.example/watch", [
        {"media": [], "frames": [{"url": "https://player.example/embed"}],
         "interference_signals": []}
    ], now=105.0)
    assert result["disruption_detected"] is True
    assert "PLAYER_MEDIA_DISAPPEARED_WITH_PLAYER_FRAME_PRESENT" in result["reasons"]


def test_v43_config_keeps_original_page_primary_and_tab_limits():
    cfg = json.loads((Path(__file__).resolve().parents[1] / "01_ANALYZER" / "config.json").read_text(encoding="utf-8"))
    st = cfg["collection"]["separate_tab_analysis"]
    assert st["auto_open_video_frames"] is False
    assert st["max_new_tabs_per_session"] == 0
    assert st["max_tabs_per_source_page"] == 0


def test_v43_hls_audio_assembly_checks_cancellation():
    src = (Path(__file__).resolve().parents[1] / "02_DOWNLOADER" / "hls_downloader.py").read_text(encoding="utf-8")
    assert "except (DownloadCancelled, KeyboardInterrupt):" in src
    assert "AUDIO_RENDITION_DOWNLOAD_FAILED" in src
    assert "while True:" in src and "_check_cancelled()" in src
    audio_function = src[src.index("def _download_separate_audio"):src.index("class KeyAccessError")]
    assert "shutil.copyfileobj(src, out, CHUNK_SIZE)" not in audio_function
    assert "out.write(block)" in audio_function


def test_v43_referer_is_only_reused_when_observed():
    src = (Path(__file__).resolve().parents[1] / "01_ANALYZER" / "separate_tab_analyzer.py").read_text(encoding="utf-8")
    assert "V47_PASSIVE_ONLY_USER_REQUIREMENT" in src
    assert "observed_navigation_referer(url)" not in src
    assert 'goto_options["referer"]' not in src


def test_seen_player_frame_remains_eligible_for_later_fallback():
    src = (Path(__file__).resolve().parents[1] / "01_ANALYZER" / "separate_tab_analyzer.py").read_text(encoding="utf-8")
    candidate = src.index("queued_player_frames.append")
    seen_guard = src.index("if key in self._seen_frames:", candidate)
    assert candidate < seen_guard


def test_browser_manager_reuses_only_exact_observed_referer():
    from browser_manager import BrowserManager
    manager = BrowserManager.__new__(BrowserManager)
    manager._observed_navigation_referers = {
        "https://player.example/embed?id=1": "https://site.example/watch/1"
    }
    assert manager.observed_navigation_referer("https://player.example/embed?id=1") == "https://site.example/watch/1"
    assert manager.observed_navigation_referer("https://player.example/embed?id=2") is None


def test_dash_reuses_observed_nonsecret_headers_only(monkeypatch):
    import dash_downloader as dash

    captured = {}
    class Response:
        pass
    def fake_urlopen(request, timeout):
        captured["headers"] = dict(request.header_items())
        captured["timeout"] = timeout
        return Response()
    monkeypatch.setattr(dash.urllib.request, "urlopen", fake_urlopen)
    dash._request("https://cdn.example/manifest.mpd", timeout=60, observed={
        "user_agent": "ObservedBrowser/1.0",
        "accept": "application/dash+xml",
        "referer": "https://site.example/watch",
        "origin": "https://site.example",
        "cookie_present": True,
        "authorization_present": True,
    })
    headers = {k.lower(): v for k, v in captured["headers"].items()}
    assert headers["user-agent"] == "ObservedBrowser/1.0"
    assert headers["accept"] == "application/dash+xml"
    assert headers["referer"] == "https://site.example/watch"
    assert headers["origin"] == "https://site.example"
    assert "cookie" not in headers and "authorization" not in headers
    assert captured["timeout"] == 12


def test_hls_request_timeout_is_bounded_to_twelve_seconds(monkeypatch):
    import hls_downloader as hls

    captured = {}
    class Response:
        pass
    def fake_urlopen(request, timeout):
        captured["timeout"] = timeout
        return Response()
    monkeypatch.setattr(hls.urllib.request, "urlopen", fake_urlopen)
    hls._request("https://cdn.example/key.bin", timeout=30)
    assert captured["timeout"] == 12


def test_separate_tab_fallback_uses_previously_seen_candidate_after_later_disruption():
    from separate_tab_analyzer import SeparateTabAnalyzer

    class Timeline:
        def __init__(self): self.events = []
        def emit(self, event_type, data=None, severity="INFO"):
            self.events.append((event_type, data or {}, severity))

    class Response:
        status = 200
        url = "https://player.example/embed"

    class Tab:
        def __init__(self):
            self.url = "about:blank"
            self.closed = False
            self.goto_options = None
            self.context = None
        def is_closed(self): return self.closed
        def title(self): return "Player"
        def goto(self, url, **kwargs):
            self.url = url
            self.goto_options = kwargs
            return Response()
        def evaluate(self, _script): return []

    class Context:
        def __init__(self): self.tabs = []
        def new_page(self):
            tab = Tab()
            tab.context = self
            self.tabs.append(tab)
            return tab

    class Page:
        def __init__(self, context):
            self.url = "https://site.example/watch"
            self.context = context
            self.frames = [self]
            self.snapshot = {
                "frames": [{"url": "https://player.example/embed", "width": 640, "height": 360}],
                "episodes": [], "media": [{"current_time": 1, "paused": False}],
                "interference_signals": [],
            }
        def is_closed(self): return False
        def evaluate(self, _script): return self.snapshot
        def title(self): return "Watch"

    class Manager:
        def __init__(self, page): self.page = page
        def pages(self): return [self.page]
        def _page_context(self, page):
            return {"page_id": "source-1", "page_url": page.url, "page_title": "Watch"}
        def _frame_context(self, frame): return {}
        def observed_navigation_referer(self, url):
            return "https://site.example/watch" if url == "https://player.example/embed" else None
        def _attach_page(self, page, initial=False): pass
        def _page_id(self, page): return "player-tab-1"
        def _safe_page_url(self, page): return page.url
        def _safe_title(self, page): return page.title()

    context = Context()
    page = Page(context)
    timeline = Timeline()
    analyzer = SeparateTabAnalyzer(Manager(page), timeline, {
        "enabled": True, "fallback_on_disruption": True,
        "max_new_tabs_per_session": 3, "max_tabs_per_source_page": 2,
        "scan_interval_seconds": 5,
    })
    analyzer.poll()
    assert context.tabs == []  # iframe alone does not trigger fallback
    page.snapshot["interference_signals"] = ["DEVTOOLS_DETECTED"]
    analyzer._next_scan = 0
    analyzer.poll()
    assert len(context.tabs) == 0
    assert not any(e[0] == "SEPARATE_TAB_OPEN_REQUESTED" for e in timeline.events)
    assert any(e[0] == "PLAYER_EXECUTION_STRATEGY_SELECTED" and
               e[1].get("strategy") == "ORIGINAL_PAGE_PRIMARY" for e in timeline.events)


def test_quality_report_does_not_fail_when_original_page_strategy_is_correct(tmp_path):
    from quality_center import build_quality_report

    analysis = tmp_path / "analysis"
    analysis.mkdir()
    for name, payload in {
        "summary.json": {"event_count": 0},
        "media_analysis.json": {"items": []},
        "collection_audit.json": {"collection_quality": "UNKNOWN"},
        "analysis_status.json": {},
        "separate_tab_analysis.json": {
            "summary": {"video_frame_candidates": 1, "tabs_opened": 0,
                        "playback_observations": 0, "playing_observations": 0},
            "execution_strategy_diagnostics": [{"strategy": "ORIGINAL_PAGE_PRIMARY"}],
            "event_counts": {}, "episode_link_candidates": [],
        },
    }.items():
        (analysis / name).write_text(json.dumps(payload), encoding="utf-8")
    report = build_quality_report(analysis)
    checks = {x["check"]: x["status"] for x in report["checks"]}
    assert checks["적응형 별도 탭 전환"] == "NOT_APPLICABLE"
    assert checks["별도 탭 실제 재생 진행 확인"] == "NOT_APPLICABLE"


def test_quality_report_fails_when_requested_fallback_did_not_open(tmp_path):
    from quality_center import build_quality_report

    analysis = tmp_path / "analysis"
    analysis.mkdir()
    for name, payload in {
        "summary.json": {"event_count": 0},
        "media_analysis.json": {"items": []},
        "collection_audit.json": {"collection_quality": "UNKNOWN"},
        "analysis_status.json": {},
        "separate_tab_analysis.json": {
            "summary": {"video_frame_candidates": 1, "tabs_opened": 0,
                        "playback_observations": 0, "playing_observations": 0},
            "execution_strategy_diagnostics": [{"strategy": "SEPARATE_TAB_FALLBACK"}],
            "event_counts": {}, "episode_link_candidates": [],
        },
    }.items():
        (analysis / name).write_text(json.dumps(payload), encoding="utf-8")
    report = build_quality_report(analysis)
    checks = {x["check"]: x["status"] for x in report["checks"]}
    assert checks["적응형 별도 탭 전환"] == "FAIL"
    assert checks["별도 탭 실제 재생 진행 확인"] == "FAIL"


def test_dom_scan_emits_visible_interference_signals():
    from separate_tab_analyzer import SCAN_SCRIPT
    assert "개발자 도구.{0,40}(?:열려|감지|닫|종료)" in SCAN_SCRIPT
    assert "ACCESS_DENIED_NOTICE" in SCAN_SCRIPT
    assert "PLAYER_BLOCK_NOTICE" in SCAN_SCRIPT
