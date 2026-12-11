import contextlib
import io
import tempfile
import unittest
from pathlib import Path

import download_test
from hls_downloader import parse_media_playlist


class V30DownloadListTests(unittest.TestCase):
    def setUp(self):
        self.candidate = {
            "url": "https://cdn.example.test/path/master.m3u8?token=secret123",
            "page_url": "https://nooo43.tv/watch/25?session=private",
            "source_site": "nooo43.tv",
            "page_title": "욕망의 덫 제25회 다시보기 - 누누티비",
            "video_title": "",
            "id": "C-25",
            "category": "MEDIA_MANIFEST",
            "mime": "application/vnd.apple.mpegurl",
            "http": 200,
            "player_id": "P-1",
            "player_confidence": "CONFIRMED",
            "analysis_session": "analysis_test",
            "session_refs": ["analysis_test"],
        }

    def test_cmd_candidate_display_has_only_three_fields(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            download_test.print_candidate(4, self.candidate)
        text = out.getvalue()
        self.assertIn("[4] 사이트      : nooo43.tv", text)
        self.assertIn("영상 제목   : 욕망의 덫 제25회 다시보기 - 누누티비", text)
        self.assertIn("미디어 서버 : cdn.example.test", text)
        self.assertNotIn("Candidate", text)
        self.assertNotIn("HTTP / MIME", text)
        self.assertNotIn("secret123", text)

    def test_page_title_is_preferred_over_video_metadata(self):
        candidate = dict(self.candidate)
        candidate["video_title"] = "Internal video title"
        self.assertEqual(download_test.candidate_title(candidate, 1), "욕망의 덫 제25회 다시보기 - 누누티비")

    def test_detail_report_redacts_query_values(self):
        old_root = download_test.DOWNLOADS_ROOT
        with tempfile.TemporaryDirectory() as tmp:
            download_test.DOWNLOADS_ROOT = Path(tmp)
            try:
                json_path, text_path = download_test.write_candidate_details_report([self.candidate])
                self.assertTrue(json_path.exists())
                self.assertTrue(text_path.exists())
                content = json_path.read_text(encoding="utf-8") + text_path.read_text(encoding="utf-8")
                self.assertIn("[query-redacted]", content)
                self.assertNotIn("secret123", content)
                self.assertIn("C-25", content)
            finally:
                download_test.DOWNLOADS_ROOT = old_root

    def test_hls_encryption_metadata_only(self):
        playlist = """#EXTM3U\n#EXT-X-KEY:METHOD=AES-128,URI=\"https://keys.example.test/key.bin?token=abc\",IV=0x1234\n#EXTINF:5.0,\nseg001.ts\n#EXT-X-ENDLIST\n"""
        parsed = parse_media_playlist(playlist, "https://media.example.test/master.m3u8")
        self.assertEqual(parsed["encrypted"][0]["method"], "AES-128")
        self.assertTrue(parsed["encrypted"][0]["key_uri_present"])
        self.assertTrue(parsed["encrypted"][0]["iv_present"])
        self.assertNotIn("URI", parsed["encrypted"][0])


if __name__ == "__main__":
    unittest.main()
