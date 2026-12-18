import base64
import json
import sys
import tempfile
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from analyze_results import analyze


def ev(seq, typ, data, ts='2026-12-02T12:00:00+00:00'):
    return {'sequence': seq, 'timestamp': ts, 'session_id': 'v16-validation',
            'severity': 'INFO', 'event_type': typ, 'data': data}


def main():
    page = 'https://site.example/watch/1'
    frame = 'https://site.example/player'
    manifest_url = 'https://cdn.example/master.m3u8'
    body = '''#EXTM3U\n#EXT-X-STREAM-INF:BANDWIDTH=900000,RESOLUTION=1280x720\nmedia/index.m3u8\n'''
    seg_url = 'https://cdn.example/media/seg-1.m4s'
    image_url = 'https://cdn.example/media/seg-2.png'
    events = [
        ev(1, 'PLAYER_OBSERVATION', {'player_id': 'player-1', 'page_id': 'p1', 'frame_id': 'f1'}),
        ev(2, 'NETWORK_REQUEST', {'request_id': 'r-manifest', 'url': manifest_url, 'page_id': 'p1', 'frame_id': 'f1',
            'page_url_at_event': page, 'page_title_at_event': 'Test video', 'page_site_at_event': 'site.example', 'frame_url_at_event': frame}),
        ev(3, 'NETWORK_RESPONSE', {'request_id': 'r-manifest', 'url': manifest_url, 'status': 200,
            'content_type': 'application/vnd.apple.mpegurl', 'manifest_body_base64': base64.b64encode(body.encode()).decode(),
            'manifest_body_bytes': len(body), 'page_id': 'p1', 'frame_id': 'f1', 'page_url_at_event': page,
            'page_title_at_event': 'Test video', 'page_site_at_event': 'site.example', 'frame_url_at_event': frame}),
        ev(4, 'NETWORK_REQUEST', {'request_id': 'r-seg', 'url': seg_url, 'page_id': 'p1', 'frame_id': 'f1', 'resource_type': 'media'}),
        ev(5, 'NETWORK_RESPONSE', {'request_id': 'r-seg', 'url': seg_url, 'status': 206, 'content_type': 'video/mp4',
            'content_length': '4096', 'content_range': 'bytes 0-4095/10000', 'page_id': 'p1', 'frame_id': 'f1'}),
        ev(6, 'NETWORK_REQUEST', {'request_id': 'r-img', 'url': image_url, 'page_id': 'p1', 'frame_id': 'f1', 'resource_type': 'image'}),
        ev(7, 'NETWORK_RESPONSE', {'request_id': 'r-img', 'url': image_url, 'status': 200, 'content_type': 'image/png',
            'content_length': '300', 'page_id': 'p1', 'frame_id': 'f1'}),
    ]
    # Child URLs belong to the nested media playlist; add an independent media playlist manifest.
    media_body = '#EXTM3U\n#EXTINF:6,\nseg-1.m4s\n#EXTINF:6,\nseg-2.png\n'
    events.extend([
        ev(8, 'NETWORK_REQUEST', {'request_id': 'r-media-playlist', 'url': 'https://cdn.example/media/index.m3u8', 'page_id': 'p1', 'frame_id': 'f1'}),
        ev(9, 'NETWORK_RESPONSE', {'request_id': 'r-media-playlist', 'url': 'https://cdn.example/media/index.m3u8', 'status': 200,
            'content_type': 'application/vnd.apple.mpegurl', 'manifest_body_base64': base64.b64encode(media_body.encode()).decode(),
            'manifest_body_bytes': len(media_body), 'page_id': 'p1', 'frame_id': 'f1', 'page_url_at_event': page,
            'page_title_at_event': 'Test video', 'page_site_at_event': 'site.example', 'frame_url_at_event': frame}),
    ])
    # Actual observed resources use URLs declared by the nested playlist.
    events[3]['data']['url'] = 'https://cdn.example/media/seg-1.m4s'
    events[4]['data']['url'] = 'https://cdn.example/media/seg-1.m4s'
    events[5]['data']['url'] = 'https://cdn.example/media/seg-2.png'
    events[6]['data']['url'] = 'https://cdn.example/media/seg-2.png'

    with tempfile.TemporaryDirectory() as td:
        session = Path(td) / 'session'; session.mkdir()
        (session / 'events_0001.jsonl').write_text('\n'.join(json.dumps(x) for x in events) + '\n', encoding='utf-8')
        out, _ = analyze(session)
        download = json.loads((session / 'download' / 'download_manifest.json').read_text(encoding='utf-8'))
        validation = json.loads((session / 'download' / 'validation_report.json').read_text(encoding='utf-8'))
        rel = json.loads((session / 'download' / 'stream_relationships.json').read_text(encoding='utf-8'))
        assert download['schema_version'] == '1.2'
        assert len(download['manifests']) == 2
        media_item = next(x for x in download['manifests'] if x['stream'].get('playlist_type') == 'MEDIA')
        assert media_item['player']['player_id'] == 'player-1'
        states = {x['url']: x['validation_status'] for x in media_item['validation']['resources']}
        assert states['https://cdn.example/media/seg-1.m4s'] == 'MEDIA_MIME_SUPPORTED_NOT_BYTE_VERIFIED'
        assert states['https://cdn.example/media/seg-2.png'] == 'OBSERVED_NON_MEDIA_MIME'
        size_report = media_item['validation']['segment_size_analysis']
        assert size_report['manifest_declared_segment_count'] == 2
        assert 'sum_of_observed_segment_content_lengths_bytes' in size_report
        assert len(validation['items']) == 2 and len(rel['relationships']) == 2
        assert (session / 'download' / 'validation_report.json').exists()
    print('MANIFEST VALIDATION INTEGRATION TEST OK')


if __name__ == '__main__':
    main()
