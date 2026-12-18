# V51.1 빌드 검증 기록

기준 프로젝트: V51 COMPLETE CODE
변경 버전: V51.1 TVMON Player Detach Only

## 변경 확인

- 메인 메뉴에서 `5-1`을 제거하고 `51`로 변경.
- `51`은 `01_ANALYZER/tvmon_detach.py`를 실행.
- 기존 Chrome Beta CDP 컨텍스트에 연결하며 브라우저를 새로 실행하거나 닫지 않음.
- TVMON 탭에서 iframe 문서 요청 및 하위 프레임 이동을 사전 등록한 이벤트 핸들러로 감시.
- 플레이어 후보가 감지되면 동일 BrowserContext에서 새 탭을 만들고 일반 URL 탐색을 수행.
- 51 기능에서는 분석·미디어 요청 수집·다운로드를 수행하지 않음.
- 기존 3·4·5번 기능의 BAT 라우팅은 유지.

## 자동 검증

- `python -m compileall -q 01_ANALYZER 02_DOWNLOADER 03_PIA 04_SHARED 05_RESULT_MANAGER`: 통과
- `python -m pytest -q`: **104 passed**
- ZIP 무결성 검사: 통과 (`testzip=None`)
- ZIP 내 결과 폴더, 다운로드 폴더, `__pycache__`, `.pytest_cache`, `.pyc`: 제외 확인

## 미검증 항목

- 실제 Windows 10 / Chrome Beta에서 51 실행
- TVMON 영상 클릭 시 실제 iframe 포착 여부
- 새 탭의 실제 영상 재생 여부
- TVMON의 방해 코드가 iframe 요청 전에 최상위 페이지를 이동시키는 경우의 포착 성공 여부

자동 테스트는 메뉴·코드 구조·후보 필터만 확인하며, 실사이트 재생 성공을 의미하지 않음.
