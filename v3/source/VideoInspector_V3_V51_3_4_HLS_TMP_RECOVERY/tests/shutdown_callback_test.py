import pathlib, sys, threading, time
ROOT=pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from browser_manager import BrowserManager
class Timeline:
    def __init__(self): self.events=[]
    def emit(self,*a,**k): self.events.append((a,k))
class Guard:
    def emit_repetition_aware(self,*a): pass

def main():
    m=BrowserManager({'host':'127.0.0.1','port':9222},Timeline(),Guard())
    entered=threading.Event(); release=threading.Event(); finished=threading.Event()
    def callback():
        entered.set(); release.wait(2); finished.set()
    wrapped=m._wrap_callback(callback)
    t=threading.Thread(target=wrapped); t.start(); assert entered.wait(1)
    started=time.monotonic()
    m.close()
    elapsed=time.monotonic()-started
    assert elapsed < 1.0, 'close must detach listeners without waiting indefinitely for an in-flight callback'
    assert not finished.is_set() and m._active_callbacks==1
    release.set(); assert m.wait_for_callbacks(2); t.join(2)
    assert finished.is_set() and m._active_callbacks==0
    ignored_before=m._late_callbacks_ignored
    wrapped()
    assert m._late_callbacks_ignored==ignored_before+1
    print('SHUTDOWN CALLBACK DETACH/DRAIN TEST OK')
if __name__=='__main__': main()
