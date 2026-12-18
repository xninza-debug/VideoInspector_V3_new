import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from manifest_analysis import parse_hls, parse_dash


def main():
    master = '''#EXTM3U
#EXT-X-VERSION:7
#EXT-X-STREAM-INF:BANDWIDTH=1500000,AVERAGE-BANDWIDTH=1200000,RESOLUTION=1280x720,CODECS="avc1.4d401f,mp4a.40.2",AUDIO=aud,SUBTITLES=sub,FRAME-RATE=29.97
720/index.m3u8
#EXT-X-MEDIA:TYPE=AUDIO,GROUP-ID=aud,NAME=English,LANGUAGE=en,URI=audio.m3u8,DEFAULT=YES
#EXT-X-MEDIA:TYPE=SUBTITLES,GROUP-ID=sub,NAME=English,LANGUAGE=en,URI=subs.m3u8
'''
    h = parse_hls(master, 'https://example.test/master.m3u8')
    assert h['playlist_type'] == 'MASTER' and h['variants'][0]['height'] == 720
    assert h['variants'][0]['audio_group'] == 'aud'
    assert h['track_summary']['audio_renditions'] == 1 and h['track_summary']['subtitle_renditions'] == 1

    media = '''#EXTM3U
#EXT-X-VERSION:7
#EXT-X-TARGETDURATION:6
#EXT-X-MEDIA-SEQUENCE:12
#EXT-X-MAP:URI="init.mp4",BYTERANGE="1000@0"
#EXTINF:6.0,first
#EXT-X-BYTERANGE:500@1000
seg.mp4
#EXTINF:5.5,second
#EXT-X-BYTERANGE:500
seg.mp4
#EXT-X-ENDLIST
'''
    m = parse_hls(media, 'https://example.test/a/index.m3u8')
    assert m['media_sequence'] == 12 and len(m['segments']) == 2
    assert m['init_segment']['url'].endswith('init.mp4')
    assert m['segments'][1]['byte_range']['offset'] == 1500
    assert m['endlist'] and m['total_duration_seconds'] == 11.5

    dash = '''<MPD xmlns="urn:mpeg:dash:schema:mpd:2011"><BaseURL>assets/</BaseURL><Period>
      <AdaptationSet contentType="video" mimeType="video/mp4"><SegmentTemplate timescale="1000" media="v-$Number$.m4s"><SegmentTimeline><S t="0" d="6000" r="1"/></SegmentTimeline></SegmentTemplate><Representation id="v1" bandwidth="900000" width="1280" height="720"/></AdaptationSet>
      <AdaptationSet contentType="audio" lang="en"><Representation id="a1" bandwidth="128000"/></AdaptationSet>
      <AdaptationSet mimeType="application/ttml+xml"><Role value="subtitle"/><Representation id="s1"/></AdaptationSet>
      </Period></MPD>'''
    d = parse_dash(dash, 'https://example.test/manifest.mpd')
    assert len(d['tracks']) == 3 and d['tracks'][0]['height'] == 720
    assert d['tracks'][0]['base_url'] == 'https://example.test/assets/'
    assert d['tracks'][0]['segment_template']['timeline'][0]['r'] == '1'
    assert d['tracks'][2]['role'] == 'subtitle'
    assert parse_hls('not a playlist', 'https://example.test/a.m3u8')['status'] == 'INVALID'
    print('MANIFEST ANALYSIS TEST OK')


if __name__ == '__main__':
    main()
