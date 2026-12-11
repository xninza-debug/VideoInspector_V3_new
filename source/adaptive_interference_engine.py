"""Modular, evidence-based browser interference diagnosis and recovery policy.

This engine observes browser/player lifecycle signals and selects conservative recovery
actions. It never hides automation, alters site code, defeats challenges, or evades
access controls.
"""
from __future__ import annotations

from collections import deque
import re
import time


class InterferenceDiagnosisEngine:
    """Classifies browser/player disruption from independent observable signals."""

    def __init__(self, navigation_window_seconds=45, navigation_threshold=2):
        self.window = max(10.0, float(navigation_window_seconds))
        self.navigation_threshold = max(1, int(navigation_threshold))
        self._states = {}

    def observe(self, page_id, page_url, scan_results, now=None):
        now = time.monotonic() if now is None else now
        state = self._states.setdefault(page_id, {
            "urls": deque(), "last_media_count": None, "last_frame_urls": set(),
            "last_observed": None,
        })
        urls = state["urls"]
        if page_url and (not urls or urls[-1][0] != page_url):
            urls.append((page_url, now))
        while urls and now - urls[0][1] > self.window:
            urls.popleft()

        media = [m for r in scan_results for m in r.get("media", [])]
        frames = [f for r in scan_results for f in r.get("frames", [])]
        frame_urls = {f.get("url") for f in frames if f.get("url")}
        reasons = []
        nav_changes = max(0, len(urls) - 1)
        if nav_changes >= self.navigation_threshold:
            reasons.append("REPEATED_MAIN_PAGE_NAVIGATION")

        signals = []
        for result in scan_results:
            for signal in result.get("interference_signals", []) or []:
                if signal not in signals:
                    signals.append(signal)
        reasons.extend(signals)

        previous_media = state["last_media_count"]
        if previous_media and not media and frame_urls:
            reasons.append("PLAYER_MEDIA_DISAPPEARED_WITH_PLAYER_FRAME_PRESENT")

        previous_frames = state["last_frame_urls"]
        frame_churn = len(previous_frames.symmetric_difference(frame_urls)) if previous_frames else 0
        if previous_frames and frame_churn >= 4 and frame_urls:
            reasons.append("PLAYER_FRAME_SET_CHANGED")

        state["last_media_count"] = len(media)
        state["last_frame_urls"] = frame_urls
        state["last_observed"] = now

        strong = any(x in reasons for x in (
            "DEVTOOLS_DETECTED", "ACCESS_DENIED_NOTICE", "PLAYER_BLOCK_NOTICE",
            "REPEATED_MAIN_PAGE_NAVIGATION",
        ))
        medium = "PLAYER_MEDIA_DISAPPEARED_WITH_PLAYER_FRAME_PRESENT" in reasons
        return {
            "disruption_detected": bool(strong or medium),
            "confidence": "HIGH" if strong else ("MEDIUM" if medium else "LOW"),
            "reasons": reasons,
            "navigation_changes_in_window": nav_changes,
            "media_element_count": len(media),
            "player_frame_count": len(frame_urls),
            "frame_set_change_count": frame_churn,
            "interference_signals": signals,
            "scope": "OBSERVATION_AND_LEGITIMATE_BROWSER_RECOVERY_ONLY",
        }


class RecoveryStrategyManager:
    """Chooses bounded, non-evasive recovery actions from diagnosis evidence."""

    def select(self, diagnosis, fallback_enabled=True, candidate_count=0):
        detected = bool(diagnosis.get("disruption_detected"))
        if detected and fallback_enabled and candidate_count > 0:
            strategy = "SEPARATE_TAB_FALLBACK"
            action = "OPEN_BOUNDED_SAME_CONTEXT_PLAYER_TAB"
        elif detected and not fallback_enabled:
            strategy = "ORIGINAL_PAGE_PRIMARY"
            action = "RECORD_ONLY_FALLBACK_DISABLED"
        elif detected and candidate_count <= 0:
            strategy = "ORIGINAL_PAGE_PRIMARY"
            action = "RECORD_NO_PLAYER_TAB_CANDIDATE"
        else:
            strategy = "ORIGINAL_PAGE_PRIMARY"
            action = "CONTINUE_ORIGINAL_PAGE_ANALYSIS"
        return {
            "strategy": strategy,
            "recovery_action": action,
            "fallback_enabled": bool(fallback_enabled),
            "candidate_count": int(candidate_count),
            "retry_policy": "NO_UNBOUNDED_RETRIES",
        }


class AdaptiveInterferenceEngine:
    """Coordinates diagnosis and recovery selection for VideoInspector V3."""

    def __init__(self, navigation_window_seconds=45, navigation_threshold=2):
        self.diagnosis = InterferenceDiagnosisEngine(
            navigation_window_seconds, navigation_threshold)
        self.recovery = RecoveryStrategyManager()

    def observe(self, page_id, page_url, scan_results, now=None, fallback_enabled=True,
                candidate_count=None):
        diagnosis = self.diagnosis.observe(page_id, page_url, scan_results, now)
        if candidate_count is None:
            candidate_count = sum(len(r.get("frames", [])) for r in scan_results)
        strategy = self.recovery.select(
            diagnosis, fallback_enabled=fallback_enabled,
            candidate_count=candidate_count)
        return {**diagnosis, **strategy}
