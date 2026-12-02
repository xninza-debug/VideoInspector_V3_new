"""Offline HLS/DASH manifest parsing for downloader-oriented analysis.
Only parses captured manifest text; performs no network access or DRM bypass.
"""
from urllib.parse import urljoin
import xml.etree.ElementTree as ET


def _attrs(line):
    # HLS attribute lists may contain quoted commas.
    out, token, quoted = {}, '', False
    parts=[]
    for ch in line:
        if ch=='"': quoted=not quoted
        if ch==',' and not quoted:
            parts.append(token); token=''
        else: token+=ch
    if token: parts.append(token)
    for part in parts:
        if '=' in part:
            k,v=part.split('=',1); out[k.strip()]=v.strip().strip('"')
    return out


def parse_hls(text, manifest_url):
    lines=[x.strip() for x in (text or '').replace('\r','').split('\n') if x.strip()]
    if not lines or lines[0] != '#EXTM3U':
        return {'status':'INVALID','format':'HLS','manifest_url':manifest_url,'error':'Missing #EXTM3U'}
    result={'status':'PARSED','format':'HLS','manifest_url':manifest_url,'playlist_type':'MEDIA','variants':[], 'renditions':[], 'segments':[], 'media_sequence':0,'init_segment':None,'keys':[]}
    pending_variant=None; pending_duration=None; pending_range=None
    for line in lines[1:]:
        if line.startswith('#EXT-X-STREAM-INF:'):
            pending_variant=_attrs(line.split(':',1)[1]); continue
        if line.startswith('#EXT-X-MEDIA:'):
            a=_attrs(line.split(':',1)[1]); result['renditions'].append({'type':a.get('TYPE'),'group_id':a.get('GROUP-ID'),'name':a.get('NAME'),'language':a.get('LANGUAGE'),'uri':urljoin(manifest_url,a['URI']) if a.get('URI') else None,'default':a.get('DEFAULT')=='YES','autoselect':a.get('AUTOSELECT')=='YES'}); continue
        if line.startswith('#EXT-X-MEDIA-SEQUENCE:'):
            try: result['media_sequence']=int(line.split(':',1)[1])
            except ValueError: pass
        elif line.startswith('#EXT-X-MAP:'):
            a=_attrs(line.split(':',1)[1]); result['init_segment']={'url':urljoin(manifest_url,a['URI']) if a.get('URI') else None,'byte_range':a.get('BYTERANGE')}
        elif line.startswith('#EXT-X-KEY:'):
            a=_attrs(line.split(':',1)[1]); result['keys'].append({'method':a.get('METHOD'),'key_format':a.get('KEYFORMAT'),'uri_present':bool(a.get('URI')),'drm_or_encryption_indicated':a.get('METHOD') not in (None,'NONE')})
        elif line.startswith('#EXTINF:'):
            try: pending_duration=float(line.split(':',1)[1].split(',',1)[0])
            except ValueError: pending_duration=None
        elif line.startswith('#EXT-X-BYTERANGE:'):
            pending_range=line.split(':',1)[1]
        elif not line.startswith('#'):
            absolute=urljoin(manifest_url,line)
            if pending_variant is not None:
                a=pending_variant
                result['variants'].append({'url':absolute,'bandwidth':_int(a.get('BANDWIDTH')),'average_bandwidth':_int(a.get('AVERAGE-BANDWIDTH')),'width':_int(a.get('RESOLUTION','').split('x')[0]),'height':_int(a.get('RESOLUTION','').split('x')[-1]) if 'x' in a.get('RESOLUTION','') else None,'codecs':a.get('CODECS'),'audio_group':a.get('AUDIO'),'subtitle_group':a.get('SUBTITLES')})
                result['playlist_type']='MASTER'; pending_variant=None
            else:
                result['segments'].append({'url':absolute,'duration_seconds':pending_duration,'byte_range':pending_range,'sequence':result['media_sequence']+len(result['segments'])})
                pending_duration=None; pending_range=None
    result['track_summary']={'video_variants':len(result['variants']),'audio_renditions':sum(x['type']=='AUDIO' for x in result['renditions']),'subtitle_renditions':sum(x['type']=='SUBTITLES' for x in result['renditions'])}
    result['downloadability_evidence']='MANIFEST_PARSED_NOT_DOWNLOAD_VERIFIED'
    return result


def _int(v):
    try: return int(v)
    except (TypeError,ValueError): return None


def parse_dash(text, manifest_url):
    result={'status':'PARSED','format':'DASH','manifest_url':manifest_url,'periods':[],'tracks':[],'content_protection_indicated':False}
    try: root=ET.fromstring(text or '')
    except (ET.ParseError, TypeError) as exc:
        return {'status':'INVALID','format':'DASH','manifest_url':manifest_url,'error':str(exc)}
    def local(tag): return tag.rsplit('}',1)[-1]
    result['mpd_type']=root.attrib.get('type','static')
    for pidx,period in enumerate(x for x in root.iter() if local(x.tag)=='Period'):
        period_data={'period_index':pidx,'id':period.attrib.get('id'),'tracks':[]}
        for aset in (x for x in period if local(x.tag)=='AdaptationSet'):
            mime=aset.attrib.get('mimeType'); content=aset.attrib.get('contentType')
            role=content or ('video' if (mime or '').startswith('video/') else 'audio' if (mime or '').startswith('audio/') else 'unknown')
            lang=aset.attrib.get('lang')
            for rep in (x for x in aset if local(x.tag)=='Representation'):
                track={'period_index':pidx,'role':role,'language':lang,'id':rep.attrib.get('id'),'mime_type':rep.attrib.get('mimeType',mime),'codecs':rep.attrib.get('codecs',aset.attrib.get('codecs')),'bandwidth':_int(rep.attrib.get('bandwidth')),'width':_int(rep.attrib.get('width')),'height':_int(rep.attrib.get('height')),'base_url':None,'segment_template':None,'segment_list':None,'segment_base':None}
                for child in list(rep)+list(aset):
                    tag=local(child.tag)
                    if tag=='BaseURL' and child.text: track['base_url']=urljoin(manifest_url,child.text.strip())
                    elif tag=='SegmentTemplate': track['segment_template']=dict(child.attrib)
                    elif tag=='SegmentList': track['segment_list']={'attributes':dict(child.attrib),'segments':[{'media':s.attrib.get('media'),'index':s.attrib.get('index')} for s in child if local(s.tag)=='SegmentURL'],'initialization':next((dict(s.attrib) for s in child if local(s.tag)=='Initialization'),None)}
                    elif tag=='SegmentBase': track['segment_base']=dict(child.attrib)
                period_data['tracks'].append(track); result['tracks'].append(track)
        period_data['tracks_count']=len(period_data['tracks']); result['periods'].append(period_data)
    result['content_protection_indicated']=any(local(x.tag)=='ContentProtection' for x in root.iter())
    result['downloadability_evidence']='MANIFEST_PARSED_NOT_DOWNLOAD_VERIFIED'
    return result


def parse_manifest(text, url, content_type=None):
    lower=(url or '').lower(); mime=(content_type or '').lower()
    if lower.split('?',1)[0].endswith('.mpd') or 'dash+xml' in mime:
        return parse_dash(text,url)
    return parse_hls(text,url)
