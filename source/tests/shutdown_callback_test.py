import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from browser_manager import BrowserManager


class Timeline:
    def __init__(self):
        self.events = []

    def emit(self, event_type, data=None, severity="INFO"):
        self.events.append((event_type, data, severity))


class Guard:
    def __init__(self):
        self.events = []

    def emit_repetition_aware(self, event_type, data):
        self.events.append((event_type, data))


class ExplodingRequest:
    def __getattribute__(self, name):
        if name == "_impl_obj":
            return object.__getattribute__(self, name)
        raise AssertionError(f"late callback touched request attribute: {name}")


def main():
    timeline = Timeline()
    guard = Guard()
    manager = BrowserManager({"host": "127.0.0.1", "port": 9222}, timeline, guard)

    # Simulate a queued Playwright request callback arriving after manager.close().
    manager._closed = True
    manager._on_request(ExplodingRequest())
    manager._on_response(ExplodingRequest())
    manager._on_request_failed(ExplodingRequest())
    manager._on_request_finished(ExplodingRequest())

    assert not guard.events, "late callbacks must not emit raw events after detach"
    assert manager._late_callbacks_ignored == 4, manager._late_callbacks_ignored

    print("SHUTDOWN CALLBACK TEST OK")


if __name__ == "__main__":
    main()
