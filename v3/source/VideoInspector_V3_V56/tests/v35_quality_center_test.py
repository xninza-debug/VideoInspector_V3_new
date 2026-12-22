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


def test_quality_center_reconciles_download_failures_and_playback(tmp_path):
    analysis = tmp_path/'results'/'sess-1'/'analysis'
    analysis.mkdir(parents=True)
    (analysis/'summary.json').write_text(json.dumps({'event_count':10}),encoding='utf-8')
    (analysis/'media_analysis.json').write_text(json.dumps({'items':[{
        'request_id':'r1','url':'https://cdn.example/a.mp4','page_url_at_event':'https://site.example/watch',
        'request_context':{'cookie_present':True,'cookie_names':['sid'],'referer_present':True},
        'downloadability':{'status':'CANDIDATE'}}]}),encoding='utf-8')
    (analysis/'collection_audit.json').write_text(json.dumps({'collection_quality':'GOOD'}),encoding='utf-8')
    (analysis/'analysis_status.json').write_text(json.dumps({'status':'COMPLETE'}),encoding='utf-8')
    (analysis/'separate_tab_analysis.json').write_text(json.dumps({'summary':{
        'tabs_opened':1,'playback_observations':1,'playing_observations':1},'episode_link_candidates':[]}),encoding='utf-8')
    downloads=tmp_path/'downloads'/'sess-1'/'site'/'video'
    downloads.mkdir(parents=True)
    (downloads/'download_result.json').write_text(json.dumps({'schema':'VideoInspector V3 download_test_v37',
        'result':{'status':'DOWNLOAD_BLOCKED','http':403,'bytes':0,'diagnosis':'unconfirmed'}}),encoding='utf-8')
    report=build_quality_report(analysis, tmp_path/'downloads')
    assert report['summary']['download_result_count']==1
    assert report['summary']['download_failure_count']==1
    assert report['summary']['browser_cookie_observed_candidates']==1
    assert (analysis/'request_context_audit.html').exists()
    assert (analysis/'download_failure_analysis.html').exists()
