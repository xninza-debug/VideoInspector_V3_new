"""Safe request-context diagnostics.

Credential values are never persisted. Cookie names and an ephemeral keyed
fingerprint are retained so requests within one process can be compared.
"""
from __future__ import annotations
import hashlib
import hmac
import os
from urllib.parse import urlsplit

_PROCESS_SALT = os.urandom(32)
SENSITIVE_HEADERS = {"cookie", "set-cookie", "authorization", "proxy-authorization"}


def _get(headers, name):
    if not isinstance(headers, dict):
        return None
    target = name.lower()
    for key, value in headers.items():
        if str(key).lower() == target:
            return str(value) if value is not None else ""
    return None


def summarize_headers(headers):
    headers = headers if isinstance(headers, dict) else {}
    cookie = _get(headers, "cookie") or ""
    cookie_names = []
    for part in cookie.split(";"):
        if "=" in part:
            name = part.split("=", 1)[0].strip()
            if name:
                cookie_names.append(name)
    cookie_names = sorted(set(cookie_names))
    fingerprint = hmac.new(_PROCESS_SALT, cookie.encode("utf-8", "replace"), hashlib.sha256).hexdigest() if cookie else None
    referer = _get(headers, "referer")
    origin = _get(headers, "origin")
    ua = _get(headers, "user-agent")
    accept = _get(headers, "accept")
    return {
        "cookie_present": bool(cookie),
        "cookie_count": len(cookie_names),
        "cookie_names": cookie_names,
        "cookie_fingerprint_session_scoped": fingerprint,
        "authorization_present": bool(_get(headers, "authorization")),
        "proxy_authorization_present": bool(_get(headers, "proxy-authorization")),
        "referer_present": bool(referer),
        "referer": referer,
        "origin_present": bool(origin),
        "origin": origin,
        "user_agent_present": bool(ua),
        "user_agent": ua,
        "accept_present": bool(accept),
        "accept": accept,
        "range": _get(headers, "range"),
        "sec_fetch_site": _get(headers, "sec-fetch-site"),
        "sec_fetch_mode": _get(headers, "sec-fetch-mode"),
        "sec_fetch_dest": _get(headers, "sec-fetch-dest"),
    }


def redact_headers(headers):
    if not isinstance(headers, dict):
        return headers
    result = {}
    for key, value in headers.items():
        if str(key).lower() in SENSITIVE_HEADERS:
            result[key] = "[REDACTED]" if value else ""
        else:
            result[key] = value
    return result


def compare_contexts(browser_headers, downloader_headers):
    browser = summarize_headers(browser_headers)
    downloader = summarize_headers(downloader_headers)
    fields = ("cookie_present", "authorization_present", "referer_present",
              "origin_present", "user_agent", "accept", "range")
    differences = []
    for field in fields:
        if browser.get(field) != downloader.get(field):
            differences.append({"field": field, "browser": browser.get(field),
                                "downloader": downloader.get(field)})
    return {"browser_observed": browser, "downloader_request": downloader,
            "differences": differences,
            "interpretation": "Request-context differences are diagnostic clues only; they do not establish the server's denial reason."}


def same_site_relation(source_url, target_url):
    try:
        a = urlsplit(source_url); b = urlsplit(target_url)
        if not a.hostname or not b.hostname:
            return "UNKNOWN"
        return "SAME_HOST" if a.hostname.lower() == b.hostname.lower() else "CROSS_HOST"
    except Exception:
        return "UNKNOWN"


def compare_context_summaries(browser_summary, downloader_headers):
    browser = browser_summary if isinstance(browser_summary, dict) else {}
    downloader = summarize_headers(downloader_headers)
    fields = ("cookie_present", "authorization_present", "referer_present",
              "origin_present", "user_agent", "accept", "range")
    differences = []
    for field in fields:
        if browser.get(field) != downloader.get(field):
            differences.append({"field": field, "browser": browser.get(field),
                                "downloader": downloader.get(field)})
    return {"browser_observed": browser, "downloader_request": downloader,
            "differences": differences,
            "cookie_note": "Cookie values are not stored or replayed. Cookie presence/names and a process-scoped fingerprint are diagnostic only.",
            "interpretation": "Request-context differences are diagnostic clues only; they do not establish the server's denial reason."}
