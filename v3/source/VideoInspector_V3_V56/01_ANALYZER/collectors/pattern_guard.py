import hashlib
import json
import threading
import time
from collections import defaultdict, deque


class PatternGuard:
    """Raw-event pass-through plus burst metadata.

    This class MUST NOT suppress, replace, sample, or aggregate raw events.
    Repetition analysis is recorded as additional events only.
    """

    def __init__(self, config, timeline):
        self.window_seconds = float(config.get("repeat_window_seconds", 10))
        self.threshold = int(config.get("repeat_threshold", 100))
        self.timeline = timeline
        self._lock = threading.RLock()
        self._seen = defaultdict(deque)
        self._burst_active = set()

    def emit_repetition_aware(self, event_type, data):
        # Always preserve the original event.
        self.timeline.emit(event_type, data)
        signature = self._signature(event_type, data)
        with self._lock:
            now = time.monotonic()
            q = self._seen[signature]
            cutoff = now - self.window_seconds
            while q and q[0] < cutoff:
                q.popleft()
            q.append(now)
            count = len(q)
            if count >= self.threshold and signature not in self._burst_active:
                self._burst_active.add(signature)
                self.timeline.emit(
                    "BURST_DETECTED",
                    {
                        "signature": signature,
                        "event_type": event_type,
                        "window_seconds": self.window_seconds,
                        "events_in_window": count,
                        "raw_events_preserved": True,
                    },
                    severity="WARNING",
                )
            elif count < max(1, self.threshold // 2):
                self._burst_active.discard(signature)

    @staticmethod
    def _signature(event_type, data):
        data = data if isinstance(data, dict) else {}
        base = {
            "event_type": event_type,
            "url": data.get("url") or data.get("request_url"),
            "method": data.get("method"),
            "status": data.get("status"),
            "content_type": data.get("content_type"),
        }
        return hashlib.sha256(
            json.dumps(
                base, sort_keys=True, ensure_ascii=False, default=str
            ).encode("utf-8")
        ).hexdigest()[:24]

    def close(self):
        # No raw event data is hidden or summarized here.
        return
