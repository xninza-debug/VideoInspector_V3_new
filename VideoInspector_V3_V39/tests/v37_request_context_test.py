from request_context_audit import summarize_headers, redact_headers, compare_context_summaries


def test_cookie_values_are_not_persisted_but_names_are_observed():
    headers = {"Cookie": "session=SECRET123; pref=abc", "Referer": "https://site.example/watch",
               "Authorization": "Bearer SECRET_TOKEN", "User-Agent": "Chrome"}
    summary = summarize_headers(headers)
    safe = redact_headers(headers)
    assert summary["cookie_present"] is True
    assert summary["cookie_names"] == ["pref", "session"]
    assert "SECRET123" not in str(summary)
    assert "SECRET_TOKEN" not in str(summary)
    assert safe["Cookie"] == "[REDACTED]"
    assert safe["Authorization"] == "[REDACTED]"


def test_browser_vs_downloader_cookie_and_referer_gap_is_reported():
    browser = summarize_headers({"Cookie": "session=x", "Referer": "https://site.example/watch"})
    result = compare_context_summaries(browser, {"User-Agent": "test"})
    fields = {x["field"] for x in result["differences"]}
    assert "cookie_present" in fields
    assert "referer_present" in fields
    assert result["downloader_request"]["cookie_present"] is False
