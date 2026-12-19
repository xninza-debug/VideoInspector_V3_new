# V51.1 — TVMON Player Detach Only

- 메뉴 `5-1`을 숫자 `51`로 변경.
- 기존 수동 iframe 선택/분석 방식 대신, TVMON 페이지에서 iframe 문서 요청과 하위 프레임 이동을 미리 감시하는 one-shot 분리 기능 추가.
- 플레이어 후보가 포착되면 같은 Chrome CDP BrowserContext에서 새 탭을 열어 일반 페이지 이동을 시도.
- 기존 TVMON 탭과 기존 V3 메뉴(3·4·5번)는 유지.
- 51에서는 네트워크/미디어 분석을 수행하지 않고 최소 상태만 `results/tvmon_detach_.../detach_status.json`에 저장.
- 인증·접근 제한·DRM·사이트 재생 제한 우회 기능은 포함하지 않음.
- 자동 테스트 통과는 실제 TVMON 재생 성공을 의미하지 않음. 실제 Chrome Beta 사이트 검증은 미완료.
