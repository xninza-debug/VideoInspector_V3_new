import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / '02_DOWNLOADER'))
sys.path.insert(0, str(ROOT / '01_ANALYZER'))


def test_v47_analyzer_is_passive_only():
    cfg = json.loads((ROOT / '01_ANALYZER' / 'config.json').read_text(encoding='utf-8'))
    st = cfg['collection']['separate_tab_analysis']
    assert st['enabled'] is True  # scan candidates
    assert st['fallback_on_disruption'] is False
    assert st['auto_open_video_frames'] is False
    assert st['auto_open_episode_pages'] is False
    assert st['max_new_tabs_per_session'] == 0
    source = (ROOT / '01_ANALYZER' / 'separate_tab_analyzer.py').read_text(encoding='utf-8')
    assert 'def _open(self, source_page, url, source_context, kind):' in source
    method = source.split('def _open(self, source_page, url, source_context, kind):', 1)[1].split('def _poll_opened_tabs', 1)[0]
    assert 'return False' in method
    assert 'new_page(' not in method and '.goto(' not in method


def test_episode_number_does_not_confuse_series_e19_with_episode():
    from episode_manager import load_episode_rows
    import tempfile
    with tempfile.TemporaryDirectory() as tmp:
        session = Path(tmp)
        analysis = session / 'analysis'
        analysis.mkdir()
        payload = {'episode_link_candidates': [
            {'url': 'https://example.test/show/e19-06', 'label': 'E19 - 제06회'},
            {'url': 'https://example.test/show/e19-02', 'label': 'E19 - 제2회'},
            {'url': 'https://example.test/show/e19-other', 'label': 'E19 - 특별편'}
        ]}
        (analysis / 'separate_tab_analysis.json').write_text(json.dumps(payload, ensure_ascii=False), encoding='utf-8')
        _, rows = load_episode_rows(session)
        assert [r['episode_number'] for r in rows] == [6, 2, None]


def test_output_folder_uses_short_identifier_not_duplicate_long_title():
    import tempfile
    import download_test as dt
    with tempfile.TemporaryDirectory() as tmp:
        dt.DOWNLOADS_ROOT = Path(tmp)
        title = '매우 긴 드라마 제목 ' * 20
        candidate = {'id': 'candidate-123', 'url': 'https://media.test/video.m3u8',
                     'page_url': 'https://example.test/watch/1', 'page_title': title,
                     'analysis_session': 'analysis_test'}
        folder, output_title = dt.output_folder_for(candidate, Path('analysis_test'), 1)
        assert len(folder.name) < 60
        assert len(output_title) <= 64
        assert 'candidate-123' not in str(folder)


def test_hls_records_path_preflight_and_playback_not_run_state():
    source = (ROOT / '02_DOWNLOADER' / 'hls_downloader.py').read_text(encoding='utf-8')
    assert 'path_preflight' in source
    assert 'OUTPUT_PATH_TOO_LONG' in source
    assert 'whole_file_playback_tested' in source
    assert 'NOT_RUN' in source


def test_pia_extension_uses_keepalive_retry_and_local_failure_audit():
    source = (ROOT / '03_PIA' / 'browser_extension' / 'background.js').read_text(encoding='utf-8')
    assert 'keepalive: true' in source
    assert 'attempt <= 3' in source
    assert 'piaDeliveryFailures' in source
