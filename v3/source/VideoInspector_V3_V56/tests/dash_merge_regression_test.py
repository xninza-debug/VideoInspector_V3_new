import tempfile
import unittest
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / '02_DOWNLOADER'))
import dash_downloader
from segment_assembler import assemble_ordered_segments
import xml.etree.ElementTree as ET


class DashMergeRegressionTests(unittest.TestCase):
    def test_segment_template_attributes_inherit_from_adaptation_set(self):
        xml = '''<MPD mediaPresentationDuration="PT4S">
          <Period><AdaptationSet mimeType="video/mp4">
            <SegmentTemplate timescale="1" media="chunk-$Number$.m4s"
                             initialization="init-$RepresentationID$.mp4" duration="2"/>
            <Representation id="v1" bandwidth="1000">
              <SegmentTemplate startNumber="7"/>
            </Representation>
          </AdaptationSet></Period></MPD>'''
        root = ET.fromstring(xml)
        period = list(root)[0]
        aset = list(period)[0]
        rep = list(aset)[1]
        init, urls, mode = dash_downloader._build_track_segments(
            rep, aset, period, root, 'https://media.example/path/manifest.mpd', 4)
        self.assertEqual(mode, 'SegmentTemplate')
        self.assertEqual(init, 'https://media.example/path/init-v1.mp4')
        self.assertEqual(urls, [
            'https://media.example/path/chunk-7.m4s',
            'https://media.example/path/chunk-8.m4s'])

    def test_representation_mime_type_can_identify_video_track(self):
        xml = '''<MPD mediaPresentationDuration="PT2S"><Period>
          <AdaptationSet><Representation id="v1" bandwidth="1000" mimeType="video/mp4">
            <BaseURL>video.mp4</BaseURL></Representation></AdaptationSet>
        </Period></MPD>'''
        root = ET.fromstring(xml)
        period = list(root)[0]
        aset = list(period)[0]
        rep = list(aset)[0]
        self.assertEqual(dash_downloader._track_role(aset, [rep]), 'video')


    def test_download_dash_assembles_inherited_init_and_media_resources(self):
        mpd = b'''<MPD type="static" mediaPresentationDuration="PT2S"><Period>
          <AdaptationSet><SegmentTemplate timescale="1" duration="1"
            initialization="init.mp4" media="seg-$Number$.m4s"/>
            <Representation id="v1" bandwidth="1000" mimeType="video/mp4">
              <SegmentTemplate startNumber="1"/>
            </Representation>
          </AdaptationSet></Period></MPD>'''
        payloads = {'/manifest.mpd': mpd, '/init.mp4': b'INIT',
                    '/seg-1.m4s': b'SEG1', '/seg-2.m4s': b'SEG2'}

        class Handler(BaseHTTPRequestHandler):
            def do_GET(self):
                body = payloads.get(self.path)
                if body is None:
                    self.send_error(404)
                    return
                self.send_response(200)
                self.send_header('Content-Length', str(len(body)))
                self.end_headers()
                self.wfile.write(body)
            def log_message(self, *args):
                pass

        server = HTTPServer(('127.0.0.1', 0), Handler)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            with tempfile.TemporaryDirectory() as tmp:
                result = dash_downloader.download_dash(
                    f'http://127.0.0.1:{server.server_port}/manifest.mpd',
                    'TEST', tmp, 'tvroom_test')
                track = result['result']['track_results'][0]
                assembled = Path(track['output_path'])
                self.assertEqual(track['role'], 'video')
                self.assertTrue(track['initialization_included'])
                self.assertEqual(assembled.read_bytes(), b'INITSEG1SEG2')
                self.assertEqual(track['resources_assembled'], 3)
                self.assertTrue((Path(tmp) / 'dash_segments_tmp' / 'track_01' / 'init.bin').is_file())
        finally:
            server.shutdown()
            server.server_close()

    def test_shared_assembler_preserves_manifest_order_and_exact_byte_count(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            parts = []
            for name, payload in [('init.bin', b'INIT'), ('segment_00001.bin', b'AAA'),
                                  ('segment_00002.bin', b'BBB')]:
                p = root / name
                p.write_bytes(payload)
                parts.append(p)
            output = root / 'assembled.mp4'
            result = assemble_ordered_segments(parts, output)
            self.assertEqual(output.read_bytes(), b'INITAAABBB')
            self.assertEqual(result['bytes'], 10)
            self.assertTrue(result['atomic_replace'])


if __name__ == '__main__':
    unittest.main()
