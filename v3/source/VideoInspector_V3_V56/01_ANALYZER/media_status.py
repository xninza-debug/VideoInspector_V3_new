"""Shared, conservative media-candidate status classification and CMD display."""
from __future__ import annotations

import sys


COLORS = {"READY": "92", "BLOCKED": "91", "DETECTING": "93", "NO CANDIDATE": "90", "DOWNLOADING": "96", "COMPLETED": "92"}


def classify_download_status(candidates: dict, key_http_statuses: list[int] | None = None) -> tuple[str, str]:
    """Return (status, reason); this never claims a candidate is a completed download."""
    key_http_statuses = key_http_statuses or []
    if any(code in (401, 403) for code in key_http_statuses):
        return "BLOCKED", f"KEY request denied (HTTP {next(code for code in reversed(key_http_statuses) if code in (401, 403))})"
    if not candidates:
        return "NO CANDIDATE", "No manifest or direct media candidate observed"

    responded = [row for row in candidates.values() if row.get("response_observed")]
    successful = [row for row in responded if isinstance(row.get("http"), int) and 200 <= row["http"] < 300]
    failed = [row for row in responded if isinstance(row.get("http"), int) and not 200 <= row["http"] < 300]
    if successful:
        return "READY", "Candidate has a successful media/manifest response; KEY/media validation may still be pending"
    if failed:
        return "BLOCKED", f"Candidate response unsuccessful (HTTP {failed[-1].get('http')})"
    return "DETECTING", "Candidate request observed; waiting for response evidence"


def render_download_status(status: str, reason: str, candidate_count: int,
                           key_state: str, queue_state: str = "WILL REGISTER AFTER SAVE") -> None:
    """Print a high-visibility status banner; ANSI color is used only on TTYs."""
    color = COLORS.get(status, "97")
    use_color = bool(getattr(sys.stdout, "isatty", lambda: False)())
    title = f" DOWNLOAD STATUS : {status} "
    if use_color:
        title = f"\033[{color};1m{title}\033[0m"
    border = "#" * 72
    print("\n" + border, flush=True)
    print("#" + title.center(70) + "#", flush=True)
    print("#" + f" Candidates observed: {candidate_count}".ljust(70) + "#", flush=True)
    print("#" + f" Reason: {reason}"[:68].ljust(70) + "#", flush=True)
    print("#" + f" KEY state: {key_state}"[:68].ljust(70) + "#", flush=True)
    print("#" + f" Download list: {queue_state}"[:68].ljust(70) + "#", flush=True)
    print(border, flush=True)
