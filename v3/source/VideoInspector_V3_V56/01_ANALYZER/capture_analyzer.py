import json
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import urlparse
from bs4 import BeautifulSoup

import argparse

DEFAULT_DIR = Path("recordings/proxy_capture")


def main() -> None:
    parser = argparse.ArgumentParser(description="Analyze a V3 proxy-capture session")
    parser.add_argument("--session", default=str(DEFAULT_DIR))
    args = parser.parse_args()
    out_dir = Path(args.session)
    log_file = out_dir / "captures.jsonl"
    report_file = out_dir / "report.md"
    if not log_file.exists():
        raise FileNotFoundError(f"Missing capture log: {log_file}")

    records = [json.loads(line) for line in log_file.read_text(encoding="utf-8").splitlines() if line.strip()]

    host_counts = Counter()
    status_counts = Counter()
    mime_counts = Counter()
    host_bytes = defaultdict(int)
    api_endpoints = set()
    page_titles = []
    discovered_links = set()
    script_srcs = set()

    for r in records:
        host = r.get("host", "")
        status = r.get("status", 0)
        ct = (r.get("content_type") or "unknown").split(";")[0].strip().lower()
        size = int(r.get("size") or 0)
        url = r.get("url", "")

        host_counts[host] += 1
        status_counts[status] += 1
        mime_counts[ct] += 1
        host_bytes[host] += size

        if "json" in ct or "/api/" in url.lower():
            api_endpoints.add(f"{r.get('method')} {url}")

        body_rel = r.get("body_file")
        if body_rel:
            body_path = out_dir / body_rel
            if body_path.exists() and body_path.suffix == ".html":
                soup = BeautifulSoup(body_path.read_text(encoding="utf-8", errors="ignore"), "html.parser")
                if soup.title and soup.title.string:
                    page_titles.append((url, soup.title.string.strip()))
                for a in soup.find_all("a", href=True):
                    discovered_links.add(a["href"])
                for s in soup.find_all("script", src=True):
                    script_srcs.add(s["src"])

    lines = [
        "# Capture Analysis Report",
        f"- Total records: {len(records)}",
        f"- Unique hosts: {len(host_counts)}",
        f"- API/JSON endpoint candidates: {len(api_endpoints)}",
        "",
        "## HTTP Status Distribution",
    ]
    for k, v in status_counts.most_common():
        lines.append(f"- {k}: {v}")

    lines += ["", "## Top Hosts (requests / total bytes)"]
    for host, cnt in host_counts.most_common(15):
        lines.append(f"- `{host}`: {cnt}requests / {host_bytes[host]:,} bytes")

    lines += ["", "## MIME Type Distribution"]
    for ct, cnt in mime_counts.most_common(15):
        lines.append(f"- `{ct}`: {cnt}건")

    lines += ["", "## HTML Titles"]
    for url, title in page_titles[:20]:
        lines.append(f"- {title} (`{url}`)")

    lines += ["", "## API / JSON Candidates"]
    for ep in sorted(api_endpoints)[:50]:
        lines.append(f"- {ep}")

    lines += ["", "## External Script References (top 30)"]
    for src in sorted(script_srcs)[:30]:
        lines.append(f"- {src}")

    report_file.write_text("\n".join(lines), encoding="utf-8")
    print(f"Analysis saved: {report_file.resolve()}")


if __name__ == "__main__":
    main()