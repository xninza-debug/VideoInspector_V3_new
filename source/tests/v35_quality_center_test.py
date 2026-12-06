import json
from pathlib import Path
from quality_center import build_quality_report

def test_quality_center_generates_three_pages(tmp_path):
    (tmp_path/'summary.json').write_text(json.dumps({'event_count':12}),encoding='utf-8')
    (tmp_path/'media_analysis.json').write_text(json.dumps({'items':[{
        'request_id':'r1','url':'https://cdn.example/video.m3u8','page_url_at_event':'https://site.example/watch',
        'category':'MEDIA_MANIFEST','downloadability':{'status':'UNKNOWN'}}]}),encoding='utf-8')
    (tmp_path/'collection_audit.json').write_text(json.dumps({'collection_quality':'PARTIAL'}),encoding='utf-8')
    (tmp_path/'analysis_status.json').write_text(json.dumps({'status':'COMPLETE'}),encoding='utf-8')
    result=build_quality_report(tmp_path)
    assert result['summary']['media_candidates']==1
    for name in ('quality_report.json','quality_dashboard.html','quality_verification.html','quality_improvements.html'):
        assert (tmp_path/name).exists()

def test_quality_center_flags_missing_event_context(tmp_path):
    for name,obj in [('summary.json',{'event_count':1}),('media_analysis.json',{'items':[{'request_id':'x','url':'https://cdn.example/a.mp4'}]}),
                     ('collection_audit.json',{'collection_quality':'UNKNOWN'}),('analysis_status.json',{})]:
        (tmp_path/name).write_text(json.dumps(obj),encoding='utf-8')
    result=build_quality_report(tmp_path)
    assert any(x['title']=='페이지 컨텍스트 보완' for x in result['findings'])
