from __future__ import annotations

import json
import mimetypes
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path
from urllib.parse import urlparse, unquote


# ============================================================
# VideoInspector V3 - Download Test V5
#
# Current project layout:
#   G:\VideoInspector_V3
#     ├─ download_test.py
#     └─ results\
#
# This program is intentionally separate from main.py.
# It uses the latest analysis/media_analysis.json and performs
# a conservative real-download test for one user-selected URL.
#
# No Cookie / Authorization is sent.
# No VPN/proxy control is performed.
# No automatic retry is performed.
# ============================================================

PROJECT_ROOT = Path(__file__).resolve().parent
RESULTS_ROOT = PROJECT_ROOT / "results"
DOWNLOADS_ROOT = PROJECT_ROOT / "downloads"

DIRECT_STATUSES = {
    "STRONG_DIRECT_CANDIDATE",
    "DIRECT_CANDIDATE",
}

MEDIA_CATEGORIES = {
    "MEDIA_FILE",
    "MEDIA_DATA",
}

VIDEO_MIME_PREFIXES = (
    "video/",
)

HLS_MIMES = {
    "application/vnd.apple.mpegurl",
    "application/x-mpegurl",
    "audio/mpegurl",
    "audio/x-mpegurl",
}

PLAYER_ASSET_HOSTS = {
    "cdn.plyr.io",
}

PLAYER_ASSET_NAMES = {
    "blank.mp4",
}

MAX_DISPLAY_CANDIDATES = 30


def safe_text(value, default=""):
    if value is None:
        return default
    return str(value).strip()


def safe_int(value, default=None):
    try:
        return int(value)
    except (TypeError, ValueError):
        return default


def is_http_url(value):
    return isinstance(value, str) and value.lower().startswith(("http://", "https://"))


def host_from_url(url):
    try:
        return (urlparse(url).hostname or "").lower()
    except Exception:
        return ""


def filename_from_url(url):
    try:
        name = Path(unquote(urlparse(url).path)).name
        return name or "download.bin"
    except Exception:
        return "download.bin"


def normalize_mime(value):
    return safe_text(value).split(";", 1)[0].strip().lower()


def get_extension(url, mime):
    try:
        suffix = Path(unquote(urlparse(url).path)).suffix.lower().lstrip(".")
        if suffix and len(suffix) <= 8:
            return suffix
    except Exception:
        pass

    mime = normalize_mime(mime)
    mapping = {
        "video/mp4": "mp4",
        "video/mp2t": "ts",
        "application/vnd.apple.mpegurl": "m3u8",
        "application/x-mpegurl": "m3u8",
        "audio/mpegurl": "m3u8",
        "audio/x-mpegurl": "m3u8",
    }
    return mapping.get(mime, "bin")


def is_hls_candidate(candidate):
    mime = normalize_mime(candidate.get("mime"))
    url = safe_text(candidate.get("url")).lower()
    return mime in HLS_MIMES or ".m3u8" in url


def is_ts_candidate(candidate):
    mime = normalize_mime(candidate.get("mime"))
    url = safe_text(candidate.get("url")).lower()
    return mime == "video/mp2t" or re.search(r"\.ts(?:$|[?#])", url) is not None


def is_mp4_candidate(candidate):
    mime = normalize_mime(candidate.get("mime"))
    url = safe_text(candidate.get("url")).lower()
    return mime == "video/mp4" or re.search(r"\.mp4(?:$|[?#])", url) is not None


def is_player_asset(candidate):
    url = safe_text(candidate.get("url"))
    host = host_from_url(url)
    name = filename_from_url(url).lower()

    if host in PLAYER_ASSET_HOSTS:
        return True
    if name in PLAYER_ASSET_NAMES:
        return True
    if "blank.mp4" in url.lower():
        return True
    return False


def candidate_kind(candidate):
    if is_player_asset(candidate):
        return "PLAYER_ASSET"
    if is_hls_candidate(candidate):
        return "HLS_MANIFEST"
    if is_ts_candidate(candidate):
        return "HLS_SEGMENT"
    if is_mp4_candidate(candidate):
        return "DIRECT_MP4"
    mime = normalize_mime(candidate.get("mime"))
    if mime.startswith("video/"):
        return "OTHER_VIDEO"
    return "OTHER_MEDIA"


def kind_label(kind):
    return {
        "DIRECT_MP4": "★★★ 실제 MP4 후보",
        "HLS_MANIFEST": "★★ HLS 원본 후보",
        "HLS_SEGMENT": "HLS 세그먼트",
        "OTHER_VIDEO": "★ 기타 영상",
        "PLAYER_ASSET": "플레이어 자산",
        "OTHER_MEDIA": "기타 미디어",
    }.get(kind, kind)


def candidate_priority(candidate):
    kind = candidate_kind(candidate)
    status = safe_text(candidate.get("status"))

    if kind == "DIRECT_MP4" and status == "STRONG_DIRECT_CANDIDATE":
        priority = 0
    elif kind == "DIRECT_MP4":
        priority = 1
    elif kind == "HLS_MANIFEST":
        priority = 2
    elif kind == "OTHER_VIDEO":
        priority = 3
    elif kind == "HLS_SEGMENT":
        priority = 4
    elif kind == "PLAYER_ASSET":
        priority = 5
    else:
        priority = 6

    size = safe_int(candidate.get("size"), 0) or 0
    score = candidate.get("score")
    try:
        score_value = float(score)
    except (TypeError, ValueError):
        score_value = 0.0

    # Larger real media gets a small tie-break preference.
    return (priority, -score_value, -size, candidate.get("id", ""))


def latest_session_dir():
    if not RESULTS_ROOT.exists():
        raise FileNotFoundError(f"결과 폴더가 없습니다: {RESULTS_ROOT}")

    sessions = [
        p for p in RESULTS_ROOT.glob("analysis_*")
        if p.is_dir()
    ]

    if not sessions:
        raise FileNotFoundError(
            f"분석 세션 폴더가 없습니다: {RESULTS_ROOT}"
        )

    return max(sessions, key=lambda p: p.stat().st_mtime)


def load_analysis(session_dir):
    analysis_dir = session_dir / "analysis"
    candidates = [
        analysis_dir / "media_analysis.json",
        session_dir / "media_analysis.json",
    ]

    analysis_file = next((p for p in candidates if p.exists()), None)

    if analysis_file is None:
        raise FileNotFoundError(
            "media_analysis.json을 찾지 못했습니다.\n"
            f"검색 위치: {analysis_dir}"
        )

    with analysis_file.open("r", encoding="utf-8") as f:
        data = json.load(f)

    return analysis_file, data


def looks_like_candidate(obj):
    if not isinstance(obj, dict):
        return False

    url = (
        obj.get("url")
        or obj.get("media_url")
        or obj.get("request_url")
        or obj.get("source_url")
    )

    category = safe_text(obj.get("category"))
    status = safe_text(
        obj.get("downloadability")
        or obj.get("download_status")
        or obj.get("status")
    )

    return (
        is_http_url(url)
        and (
            category in MEDIA_CATEGORIES
            or status in DIRECT_STATUSES
            or "video/" in normalize_mime(
                obj.get("mime")
                or obj.get("mime_type")
                or obj.get("content_type")
            )
            or ".m3u8" in safe_text(url).lower()
            or ".mp4" in safe_text(url).lower()
            or ".ts" in safe_text(url).lower()
        )
    )


def normalize_candidate(obj):
    url = (
        obj.get("url")
        or obj.get("media_url")
        or obj.get("request_url")
        or obj.get("source_url")
    )

    mime = (
        obj.get("mime")
        or obj.get("mime_type")
        or obj.get("content_type")
        or ""
    )

    player = (
        obj.get("player")
        or obj.get("player_id")
        or obj.get("player_relation")
        or ""
    )

    player_confidence = (
        obj.get("player_confidence")
        or obj.get("player_status")
        or ""
    )

    status = (
        obj.get("downloadability")
        or obj.get("download_status")
        or obj.get("status")
        or ""
    )

    return {
        "id": safe_text(
            obj.get("candidate")
            or obj.get("candidate_id")
            or obj.get("id")
        ),
        "category": safe_text(obj.get("category")),
        "status": safe_text(status),
        "score": obj.get("score"),
        "http": obj.get("http") if obj.get("http") is not None else obj.get("status_code"),
        "mime": normalize_mime(mime),
        "size": obj.get("size") if obj.get("size") is not None else obj.get("content_length"),
        "range": safe_text(
            obj.get("range")
            or obj.get("content_range")
            or obj.get("accept_ranges")
        ),
        "player": safe_text(player),
        "player_confidence": safe_text(player_confidence),
        "url": safe_text(url),
        "source_site": safe_text(
            obj.get("site")
            or obj.get("site_name")
            or obj.get("source_site")
            or obj.get("page_host")
        ),
    }


def collect_candidates(data):
    found = []
    seen = set()

    def walk(obj):
        if isinstance(obj, dict):
            if looks_like_candidate(obj):
                c = normalize_candidate(obj)
                key = (
                    c["url"],
                    c["category"],
                    c["status"],
                    c["id"],
                )
                if c["url"] and key not in seen:
                    seen.add(key)
                    found.append(c)

            for value in obj.values():
                walk(value)

        elif isinstance(obj, list):
            for value in obj:
                walk(value)

    walk(data)

    # First phase intentionally keeps the existing analyzer's candidate
    # evidence, then sorts for human selection.
    found.sort(key=candidate_priority)
    return found


def display_value(value, fallback="None"):
    if value is None or value == "":
        return fallback
    return str(value)


def print_candidate(index, candidate):
    kind = candidate_kind(candidate)
    url = candidate["url"]
    host = host_from_url(url)

    print(f"[{index}] {kind_label(kind)}")
    print(f"    Candidate : {display_value(candidate['id'], '(ID 없음)')}")
    print(f"    Site      : {display_value(candidate['source_site'] or host, host)}")
    print(f"    Host      : {host}")
    print(f"    Category  : {display_value(candidate['category'])}")
    print(f"    Score     : {display_value(candidate['score'])}")
    print(f"    HTTP      : {display_value(candidate['http'])}")
    print(f"    MIME      : {display_value(candidate['mime'])}")
    print(f"    Size      : {display_value(candidate['size'])}")
    print(f"    Range     : {display_value(candidate['range'])}")
    print(
        f"    Player    : "
        f"{display_value(candidate['player'])}"
        f" / {display_value(candidate['player_confidence'], 'UNKNOWN')}"
    )
    print(f"    URL       : {url}")
    print()


def print_candidate_summary(candidates):
    groups = {}
    for c in candidates:
        groups.setdefault(candidate_kind(c), 0)
        groups[candidate_kind(c)] += 1

    print()
    print("=" * 72)
    print("VideoInspector V3 - 다운로드 테스트 후보")
    print("=" * 72)
    print()

    print(
        f"전체 후보 : {len(candidates)}개  |  "
        f"화면 표시 : 최대 {MAX_DISPLAY_CANDIDATES}개"
    )
    print()

    for kind in (
        "DIRECT_MP4",
        "HLS_MANIFEST",
        "OTHER_VIDEO",
        "HLS_SEGMENT",
        "PLAYER_ASSET",
        "OTHER_MEDIA",
    ):
        if groups.get(kind):
            print(f"  {kind_label(kind)} : {groups[kind]}개")

    print()
    print("-" * 72)
    print("실제 테스트 우선순위")
    print("-" * 72)
    print()

    for i, candidate in enumerate(candidates[:MAX_DISPLAY_CANDIDATES], 1):
        print_candidate(i, candidate)

    if len(candidates) > MAX_DISPLAY_CANDIDATES:
        print(
            f"... 나머지 {len(candidates) - MAX_DISPLAY_CANDIDATES}개는 "
            "현재 화면에서 숨김 처리했습니다."
        )
        print()


def choose_candidate(candidates):
    while True:
        try:
            value = input(
                "테스트할 번호를 입력하세요 "
                "(Enter=1, q=취소): "
            ).strip()
        except (EOFError, KeyboardInterrupt):
            print()
            return None

        if value.lower() == "q":
            return None

        if value == "":
            return candidates[0]

        try:
            number = int(value)
        except ValueError:
            print("숫자 또는 q를 입력하세요.")
            continue

        if 1 <= number <= min(len(candidates), MAX_DISPLAY_CANDIDATES):
            return candidates[number - 1]

        print(
            f"1~{min(len(candidates), MAX_DISPLAY_CANDIDATES)} "
            "범위의 번호를 입력하세요."
        )


def build_headers(url):
    host = host_from_url(url)

    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/159.0.0.0 Safari/537.36"
        ),
        "Accept": (
            "video/mp4,video/webm,video/*;q=0.9,"
            "application/vnd.apple.mpegurl,*/*;q=0.8"
        ),
        "Accept-Language": "ko-KR,ko;q=0.9,en-US;q=0.8,en;q=0.7",
    }

    # Referer is only supplied when the analysis itself has a usable page
    # URL. The current media_analysis schema may not contain it, so do not
    # invent one.
    return headers


def validate_file(path, kind):
    if not path.exists() or path.stat().st_size <= 0:
        return False, "파일 크기가 0입니다."

    with path.open("rb") as f:
        head = f.read(32)

    if kind == "DIRECT_MP4":
        if len(head) >= 8 and head[4:8] == b"ftyp":
            return True, "MP4 헤더 확인"
        return False, "MP4 ftyp 헤더를 확인하지 못했습니다."

    if kind == "HLS_SEGMENT":
        # MPEG-TS usually has sync byte 0x47 at packet boundaries.
        if head[:1] == b"\x47":
            return True, "MPEG-TS sync byte 확인"
        # Some servers/content may not begin exactly at a TS boundary.
        return True, "파일 수신 완료 (TS 구조는 추가 분석 필요)"

    if kind == "HLS_MANIFEST":
        sample = path.read_bytes()[:4096]
        if b"#EXTM3U" in sample:
            return True, "HLS #EXTM3U 확인"
        return False, "HLS manifest 형식을 확인하지 못했습니다."

    return True, "파일 수신 완료"


def download_candidate(candidate, session_dir):
    url = candidate["url"]
    kind = candidate_kind(candidate)

    if not is_http_url(url):
        raise ValueError("HTTP/HTTPS URL이 아닙니다.")

    candidate_id = candidate["id"] or "UNKNOWN_CANDIDATE"
    safe_id = re.sub(r"[^A-Za-z0-9._-]+", "_", candidate_id)

    folder = DOWNLOADS_ROOT / session_dir.name / safe_id
    folder.mkdir(parents=True, exist_ok=True)

    filename = filename_from_url(url)
    if filename in ("", ".", ".."):
        filename = f"download.{get_extension(url, candidate['mime'])}"

    destination = folder / filename
    result_path = folder / "download_result.json"

    headers = build_headers(url)

    print()
    print("---------------- 다운로드 테스트 시작 ----------------")
    print(f"Candidate : {candidate_id}")
    print(f"Type      : {kind_label(kind)}")
    print(f"Site      : {candidate['source_site'] or host_from_url(url)}")
    print(f"URL       : {url}")
    print("연결 수   : 1")
    print("재시도    : 0")
    print("Cookie    : 전달하지 않음")
    print("Authorization: 전달하지 않음")
    print("403/429   : 즉시 실패 처리")
    print("500/502/503/504: 재시도하지 않고 결과 기록")
    print(f"저장 위치: {destination}")

    start = time.perf_counter()
    result = {
        "schema": "VideoInspector V3 download_test_v5",
        "session": session_dir.name,
        "candidate": candidate,
        "test_policy": {
            "connections": 1,
            "retries": 0,
            "cookie_sent": False,
            "authorization_sent": False,
            "vpn_control": False,
            "proxy_control": False,
        },
        "request": {
            "url": url,
            "headers": headers,
        },
        "result": {
            "status": "DOWNLOAD_FAILED",
            "http": None,
            "bytes": 0,
            "elapsed_seconds": None,
            "average_bytes_per_second": None,
            "file_check": None,
            "validation": None,
            "output_path": str(destination),
            "error": None,
        },
    }

    request = urllib.request.Request(
        url,
        headers=headers,
        method="GET",
    )

    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            http_status = response.getcode()
            result["result"]["http"] = http_status

            if http_status in (403, 429):
                result["result"]["status"] = "DOWNLOAD_BLOCKED"
                result["result"]["error"] = f"HTTP {http_status}"
                raise RuntimeError(f"HTTP {http_status}")

            if http_status in (500, 502, 503, 504):
                result["result"]["status"] = "DOWNLOAD_SERVER_ERROR"
                result["result"]["error"] = f"HTTP {http_status}"
                raise RuntimeError(f"HTTP {http_status}")

            total = 0
            with destination.open("wb") as f:
                while True:
                    chunk = response.read(1024 * 256)
                    if not chunk:
                        break
                    f.write(chunk)
                    total += len(chunk)

            elapsed = max(time.perf_counter() - start, 0.000001)
            speed = total / elapsed

            result["result"]["bytes"] = total
            result["result"]["elapsed_seconds"] = round(elapsed, 6)
            result["result"]["average_bytes_per_second"] = round(speed, 2)

            valid, validation_message = validate_file(destination, kind)
            result["result"]["file_check"] = "OK" if valid else "FAILED"
            result["result"]["validation"] = validation_message

            if total > 0 and valid:
                result["result"]["status"] = "DOWNLOAD_SUCCESS"
            else:
                result["result"]["status"] = "DOWNLOAD_FAILED"
                result["result"]["error"] = validation_message

    except urllib.error.HTTPError as exc:
        result["result"]["http"] = exc.code

        if exc.code in (403, 429):
            result["result"]["status"] = "DOWNLOAD_BLOCKED"
        elif exc.code in (500, 502, 503, 504):
            result["result"]["status"] = "DOWNLOAD_SERVER_ERROR"
        else:
            result["result"]["status"] = "DOWNLOAD_HTTP_ERROR"

        result["result"]["error"] = f"HTTP {exc.code}: {exc.reason}"

    except KeyboardInterrupt:
        result["result"]["status"] = "DOWNLOAD_INTERRUPTED"
        result["result"]["error"] = "사용자에 의해 다운로드 테스트가 중단되었습니다."

        if destination.exists():
            try:
                result["result"]["bytes"] = destination.stat().st_size
            except OSError:
                pass

        result["result"]["elapsed_seconds"] = round(
            time.perf_counter() - start, 6
        )

        print()
        print("사용자에 의해 다운로드 테스트가 중단되었습니다.")

    except urllib.error.URLError as exc:
        result["result"]["status"] = "DOWNLOAD_CONNECTION_ERROR"
        result["result"]["error"] = str(exc.reason)

    except Exception as exc:
        result["result"]["error"] = f"{type(exc).__name__}: {exc}"

    finally:
        elapsed = max(time.perf_counter() - start, 0.000001)
        result["result"]["elapsed_seconds"] = round(elapsed, 6)

        if result["result"]["bytes"] and not result["result"]["average_bytes_per_second"]:
            result["result"]["average_bytes_per_second"] = round(
                result["result"]["bytes"] / elapsed, 2
            )

        with result_path.open("w", encoding="utf-8") as f:
            json.dump(result, f, ensure_ascii=False, indent=2)

    print()
    print("---------------- 테스트 완료 ----------------")
    print(f"최종 결과 : {result['result']['status']}")
    print(f"HTTP       : {display_value(result['result']['http'])}")
    print(f"받은 크기  : {result['result']['bytes']:,} bytes")

    speed = result["result"]["average_bytes_per_second"]
    if speed is not None:
        print(f"평균 속도  : {speed:,.0f} B/s")

    print(f"파일 검사  : {display_value(result['result']['file_check'])}")
    if result["result"]["validation"]:
        print(f"파일 검증  : {result['result']['validation']}")
    print(f"결과 JSON  : {result_path}")
    print()

    return result


def main():
    print("=" * 72)
    print("          VideoInspector V3 - Download Test V5")
    print("     Candidate Organization + Conservative Download Test")
    print("=" * 72)
    print()

    try:
        session_dir = latest_session_dir()
        analysis_file, data = load_analysis(session_dir)
        candidates = collect_candidates(data)

        if not candidates:
            print("다운로드 테스트 후보를 찾지 못했습니다.")
            print(f"분석 파일 : {analysis_file}")
            return 1

        print(f"분석 세션 : {session_dir.name}")
        print(f"분석 파일 : {analysis_file}")
        print()

        print_candidate_summary(candidates)

        selected = choose_candidate(candidates)

        if selected is None:
            print("다운로드 테스트를 취소했습니다.")
            return 0

        result = download_candidate(selected, session_dir)

        # Keep the process open for another test, as the previous tester did.
        # This makes it possible to test several candidates in one run.
        while True:
            selected = choose_candidate(candidates)
            if selected is None:
                print("다운로드 테스트를 종료합니다.")
                break
            download_candidate(selected, session_dir)

        return 0 if result else 1

    except KeyboardInterrupt:
        print()
        print("사용자에 의해 프로그램이 중단되었습니다.")
        return 130

    except Exception as exc:
        print()
        print(f"다운로드 테스트 실행 오류: {type(exc).__name__}: {exc}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
