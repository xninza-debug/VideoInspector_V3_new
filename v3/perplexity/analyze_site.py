#!/usr/bin/env python3
"""
사이트 분석용 Playwright 스크립트 (disable-devtool 등 안티 디버깅 우회 통합)

사용 예:
  python analyze_site.py --url https://av19c.com
  python analyze_site.py --url https://av19c.com --headful --debugger-killer
  python analyze_site.py --url https://av19c.com --block-redirect --dump-html out.html

설치:
  pip install playwright
  playwright install chromium
  # 선택(CDP 감지 우회에 가장 효과적): pip install patchright && patchright install chromium
  # 선택(stealth): pip install playwright-stealth
"""

import argparse
import json
from datetime import datetime

# --- (중요) patchright 가 설치돼 있으면 자동으로 그것을 사용한다.
#     patchright 는 CDP(Runtime.enable) 흔적까지 지워 주므로
#     "개발자 도구 감지" 류 사이트에 가장 효과적이다.
try:
    from patchright.sync_api import sync_playwright  # type: ignore
    USING_PATCHRIGHT = True
except Exception:
    from playwright.sync_api import sync_playwright  # type: ignore
    USING_PATCHRIGHT = False


NEUTRALIZE_INIT = r"""
(() => {
  try { console.clear = function(){}; } catch (e) {}
  try {
    Object.defineProperty(window, 'outerWidth',  { get: () => window.innerWidth });
    Object.defineProperty(window, 'outerHeight', { get: () => window.innerHeight });
  } catch (e) {}
  // DisableDevtool 인스턴스가 생기면 즉시 중단
  const lock = setInterval(() => {
    if (window.DisableDevtool) {
      try { window.DisableDevtool.isSuspend = true; } catch (e) {}
      try { if (window.DisableDevtool.close) window.DisableDevtool.close(); } catch (e) {}
      clearInterval(lock);
    }
  }, 0);
  // location.replace/assign 를 통한 우회 리다이렉트 차단(가능한 범위)
  try {
    const isBad = (u) => typeof u === 'string' && (u.includes('/dg.html') || u.includes('devtool'));
    const _replace = location.replace.bind(location);
    const _assign  = location.assign.bind(location);
    location.replace = (u) => { if (!isBad(u)) _replace(u); };
    location.assign  = (u) => { if (!isBad(u)) _assign(u); };
  } catch (e) {}
})();
"""

DEBUGGER_KILLER = r"""
(() => {
  const _Function = Function;
  window.Function = new Proxy(_Function, {
    construct(target, args) {
      try {
        return new target(...args.map(a =>
          typeof a === 'string' ? a.replace(/debugger/g, '') : a));
      } catch (e) { return new target(...args); }
    }
  });
})();
"""


def main():
    ap = argparse.ArgumentParser(description="Playwright 사이트 분석 / 안티디버깅 우회")
    ap.add_argument("--url", required=True)
    ap.add_argument("--headful", action="store_true")
    ap.add_argument("--wait", type=float, default=4.0)
    ap.add_argument("--dump-html", metavar="FILE")
    ap.add_argument("--dump-json", metavar="FILE")
    ap.add_argument("--dump-console", action="store_true")

    ap.add_argument("--no-block-script", action="store_true",
                    help="외부 disable-devtool 스크립트 차단 끄기")
    ap.add_argument("--no-init", action="store_true", help="init 무력화 끄기")
    ap.add_argument("--debugger-killer", action="store_true", help="debugger 문 무력화")
    ap.add_argument("--no-stealth", action="store_true")
    ap.add_argument("--block-redirect", action="store_true",
                    help="dg.html 등 안내페이지로의 리다이렉트 요청을 차단(권장)")
    ap.add_argument("--block-extra", default="", help="추가 차단 URL 조각(콤마)")
    ap.add_argument("--ua", default=None)

    args = ap.parse_args()

    needles = ["disable-devtool", "disable_devtool", "disabledevtool"]
    needles += [s.strip() for s in args.block_extra.split(",") if s.strip()]

    netlog = []

    with sync_playwright() as p:
        # patchright 는 launch 인자에 channel="chrome" 권장
        launch_opts = {"headless": not args.headful}
        if USING_PATCHRIGHT:
            launch_opts["channel"] = "chrome"
        browser = p.chromium.launch(**launch_opts)

        ctx = browser.new_context(
            user_agent=args.ua,
            viewport={"width": 1280, "height": 800},
            locale="ko-KR",
        )
        page = ctx.new_page()

        # 기법 1: 외부 안티디버깅 스크립트 차단 + (선택) 리다이렉트 페이지 차단
        def router(route):
            u = route.request.url.lower()
            if any(n.lower() in u for n in needles):
                return route.abort()
            if args.block_redirect and ("/dg.html" in u or "devtool" in u):
                return route.abort()
            return route.continue_()
        page.route("**/*", router)

        # 기법 2: init 스크립트
        if not args.no_init:
            page.add_init_script(NEUTRALIZE_INIT)
        if args.debugger_killer:
            page.add_init_script(DEBUGGER_KILLER)

        # 기법 3: stealth (설치돼 있을 때)
        stealth_applied = False
        if not args.no_stealth and not USING_PATCHRIGHT:
            try:
                from playwright_stealth import Stealth
                Stealth().apply_stealth_sync(page)
                stealth_applied = True
            except Exception:
                try:
                    from playwright_stealth import stealth_sync
                    stealth_sync(page)
                    stealth_applied = True
                except Exception:
                    stealth_applied = False

        def on_response(resp):
            try:
                netlog.append({"status": resp.status, "method": resp.request.method,
                               "type": resp.request.resource_type, "url": resp.url})
            except Exception:
                pass
        page.on("response", on_response)
        if args.dump_console:
            page.on("console", lambda m: print(f"[console:{m.type}] {m.text}"))

        print(f"[*] 엔진: {'patchright' if USING_PATCHRIGHT else 'playwright'}")
        print(f"[*] 접속: {args.url}")
        page.goto(args.url, wait_until="domcontentloaded", timeout=60000)
        page.wait_for_timeout(int(args.wait * 1000))

        title = page.title()
        final_url = page.url
        blocked = "/dg.html" in final_url

        print(f"[*] 제목: {title}")
        print(f"[*] 최종 URL: {final_url}")
        print(f"[*] 적용 -> block_script={not args.no_block_script}, "
              f"init={not args.no_init}, debugger_killer={args.debugger_killer}, "
              f"stealth={stealth_applied}, block_redirect={args.block_redirect}")
        if blocked:
            print("[!] 여전히 안내페이지(dg.html)로 이동했습니다. "
                  "patchright 설치 또는 --block-redirect 를 시도하세요.")
        else:
            print("[+] 실제 페이지에 도달했습니다.")

        if args.dump_html:
            html = page.content()
            with open(args.dump_html, "w", encoding="utf-8") as f:
                f.write(html)
            print(f"[+] HTML 저장: {args.dump_html} ({len(html)} bytes)")

        if args.dump_json:
            data = {"url": args.url, "final_url": final_url, "title": title,
                    "engine": "patchright" if USING_PATCHRIGHT else "playwright",
                    "crawled_at": datetime.now().isoformat(),
                    "network": netlog}
            with open(args.dump_json, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            print(f"[+] 네트워크 로그 저장: {args.dump_json} ({len(netlog)}건)")

        api_hits = [r for r in netlog if r["type"] in ("xhr", "fetch")]
        if api_hits:
            print(f"[*] XHR/Fetch {len(api_hits)}건 (상위 10):")
            for r in api_hits[:10]:
                print(f"    {r['status']} {r['method']} {r['url'][:100]}")

        browser.close()


if __name__ == "__main__":
    main()
