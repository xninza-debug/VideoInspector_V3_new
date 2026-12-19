from __future__ import annotations

import threading
import time
from datetime import datetime, timezone


def utc_now():
    return datetime.now(timezone.utc).isoformat()


class ShutdownStatus:
    """Console heartbeat for shutdown work; never invents an ETA."""
    def __init__(self, request_type: str):
        self.request_type = request_type
        self.started = time.monotonic()
        self.stage_name = "종료 준비"
        self.detail = "요청을 접수했습니다."
        self._stop = threading.Event()
        self._thread = None

    def start(self):
        print("\n================================================", flush=True)
        print(f"[{self.request_type} 요청 접수]", flush=True)
        print("종료 절차를 시작합니다. 잠시 기다려 주세요.", flush=True)
        print("예상 남은 시간: 작업량 확인 전에는 계산할 수 없습니다.", flush=True)
        print("CMD 창을 닫지 마세요.", flush=True)
        self._thread = threading.Thread(target=self._heartbeat, daemon=True)
        self._thread.start()

    def stage(self, name: str, detail: str = ""):
        self.stage_name = name
        self.detail = detail
        elapsed = int(time.monotonic() - self.started)
        print(f"[종료 진행] {name} | 경과 {elapsed // 60:02d}:{elapsed % 60:02d} | {detail}", flush=True)

    def _heartbeat(self):
        last_change = time.monotonic()
        last_state = (self.stage_name, self.detail)
        while not self._stop.wait(5):
            elapsed = int(time.monotonic() - self.started)
            state = (self.stage_name, self.detail)
            if state != last_state:
                last_change = time.monotonic()
                last_state = state
            stalled = time.monotonic() - last_change >= 30
            warning = " | [주의] 동일 단계 30초 이상 지속" if stalled else ""
            print(f"[종료 대기] 현재 단계={self.stage_name} | 경과={elapsed // 60:02d}:{elapsed % 60:02d} | 예상 남은 시간=계산 중{warning}", flush=True)

    def finish(self, status: str):
        self._stop.set()
        if self._thread:
            self._thread.join(timeout=1)
        elapsed = time.monotonic() - self.started
        print(f"[종료 처리 {status}] 총 소요 {elapsed:.1f}초", flush=True)
        return {"request_type": self.request_type, "requested_at_utc": utc_now(),
                "completed_at_utc": utc_now(), "elapsed_seconds": round(elapsed, 3),
                "final_status": status, "last_stage": self.stage_name}
