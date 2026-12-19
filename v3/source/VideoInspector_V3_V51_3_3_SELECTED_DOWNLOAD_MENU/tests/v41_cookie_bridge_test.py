import hls_downloader


def test_cookie_provider_is_runtime_only_and_scoped_by_url():
    seen=[]
    hls_downloader.set_runtime_cookie_provider(lambda url: seen.append(url) or "session=fixture")
    try:
        headers=hls_downloader._headers("https://media.example/video.m3u8", {})
        assert headers["Cookie"] == "session=fixture"
        assert seen == ["https://media.example/video.m3u8"]
    finally:
        hls_downloader.set_runtime_cookie_provider(None)


def test_cookie_provider_failure_does_not_break_unauthenticated_mode():
    hls_downloader.set_runtime_cookie_provider(lambda url: (_ for _ in ()).throw(RuntimeError("no browser")))
    try:
        headers=hls_downloader._headers("https://media.example/video.m3u8", {})
        assert "Cookie" not in headers
    finally:
        hls_downloader.set_runtime_cookie_provider(None)
