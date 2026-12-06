from separate_tab_analyzer import SeparateTabAnalyzer

class Timeline:
    def __init__(self): self.rows=[]
    def emit(self, name, data=None, severity='INFO'): self.rows.append((name,data or {},severity))

class Tab:
    def __init__(self,url): self.url=url; self.title='Independent video'; self._closed=False
    def goto(self,url,wait_until=None,timeout=None): self.url=url
    def is_closed(self): return self._closed

class Context:
    def __init__(self): self.created=[]
    def new_page(self):
        tab=Tab('about:blank'); self.created.append(tab); return tab

class Page:
    def __init__(self): self.url='https://series.example/watch'; self.title='Series'; self.context=Context()
    def is_closed(self): return False
    def evaluate(self,script):
        return {
            'frames':[{'url':'https://player.example/embed/abc','title':'Main Player','visible':True,'width':640,'height':360,'ad_hint':False}],
            'episodes':[{'url':'https://series.example/episode/2','label':'Episode 2'}],
            'media':[]}

class Manager:
    def __init__(self,page): self.page=page; self.attached=[]
    def pages(self): return [self.page]
    def _page_context(self,page): return {'page_id':'page-1','page_url':page.url,'page_title':page.title}
    def _attach_page(self,page,initial=False): self.attached.append(page)
    def _page_id(self,page): return 'page-2'
    def _safe_page_url(self,page): return page.url
    def _safe_title(self,page): return page.title

def test_video_iframe_opens_separate_tab_and_episode_is_discovered_only():
    page=Page(); manager=Manager(page); timeline=Timeline()
    analyzer=SeparateTabAnalyzer(manager,timeline,{'enabled':True,'auto_open_video_frames':True,
        'auto_open_episode_pages':False,'max_new_tabs_per_session':3,'scan_interval_seconds':2})
    analyzer.poll()
    assert len(page.context.created)==1
    assert page.context.created[0].url=='https://player.example/embed/abc'
    names=[r[0] for r in timeline.rows]
    assert 'VIDEO_FRAME_CANDIDATE' in names
    assert 'SEPARATE_TAB_OPEN_RESULT' in names
    assert 'EPISODE_LINK_CANDIDATE' in names
    assert len(page.context.created)==1

def test_ad_iframe_not_opened():
    page=Page(); manager=Manager(page); timeline=Timeline()
    page.evaluate=lambda script:{'frames':[{'url':'https://ads.example/banner','title':'advertisement','visible':True,'width':640,'height':360,'ad_hint':True}], 'episodes':[], 'media':[]}
    analyzer=SeparateTabAnalyzer(manager,timeline,{'enabled':True,'auto_open_video_frames':True})
    analyzer.poll()
    assert not page.context.created
