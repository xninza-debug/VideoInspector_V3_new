# VideoInspector V3 V54 변경 내용

## 기준
- 입력 기준: 업로드된 `VideoInspector_V3_V53_PYTHON_LAUNCHER` 전체 ZIP.
- V53 원본 기능과 기존 메뉴를 유지하는 방향으로 수정.
- 기존 `new_code`의 비ASCII 파일명은 제거하고 역할별 모듈로 이동.

## 신규 코드 통합
원래 `new_code`에는 Python 파일 4개가 있었다. 화면 녹화기 2개는 기능이 중복되어 하나의 독립 기록기로 통합했고, 나머지 두 파일은 별도 분석·프록시 캡처 모듈로 정리했다.

| 신규 모듈 | V54 위치 | 통합 방법 |
|---|---|---|
| Integrated recorder | `01_ANALYZER/independent_recorder.py` | 화면 변경 캡처, OS 네트워크 연결 메타데이터, 명시적 URL GET 옵션을 한 기록기로 통합 |
| Copilot page recorder | 별도 파일로 유지하지 않음 | 중복 화면 녹화 기능을 위 독립 기록기에 통합 |
| Gemini recorder addon | `01_ANALYZER/mitm_capture_addon.py` | 선택형 mitmproxy addon으로 통합. Cookie/Authorization 원문 헤더 저장 제거 |
| Gemini capture analyzer | `01_ANALYZER/capture_analyzer.py` | 세션 경로를 인자로 받는 오프라인 분석기로 통합 |

## 메뉴
- 12: 독립 화면 / OS 네트워크 기록기
- 13: 프록시 캡처 결과 분석
- 14: 선택형 로컬 HTTPS 프록시 캡처

메뉴 14는 브라우저 프록시 경로를 변경하는 별도 선택 기능이다. Chrome 설정은 자동 변경하지 않는다. HTTPS 캡처는 사용자가 명시적으로 프록시를 설정하고 로컬 인증서를 신뢰하도록 구성해야 할 수 있다. 일반 V3/CDP 분석에는 필요하지 않다.

## TVMON 메뉴 52
- 요청, 응답, 실패, 미디어 후보, Manifest, KEY, Segment 건수를 이벤트 발생 시 CMD에 표시.
- 경과 시간과 마지막 이벤트를 실시간 상태 줄에 표시.
- KEY 응답 길이를 기록하고 16 bytes가 아니면 raw AES-128 키 길이와 불일치 경고.
- 16 bytes도 키의 유효성이나 다운로드 성공을 증명하지 않는다는 문구 표시.
- 저장 전 후보는 다운로드 큐에 전달되지 않은 상태로 명확히 표시. 저장 완료 후 메뉴 6에서 선택하도록 안내.
- Enter 및 Ctrl+C로 관찰을 종료하고 RAW 이벤트를 보존.

## 개인정보 / 보안
- 새 mitmproxy addon은 raw Cookie 및 Authorization 헤더 값을 저장하지 않는다. 헤더 이름과 쿠키 이름 존재 여부만 기록한다.
- 선택형 캡처의 HTML/JSON 본문에는 페이지 개인정보가 포함될 수 있으므로 로컬 보관 및 공유 전 검토가 필요하다.
- 인증정보 추출, 접근제어 우회, DRM 우회 또는 보호 스트림 복호화 기능은 추가하지 않았다.

## 보존 범위
- Chrome Beta CDP attach-only 분석 흐름 유지.
- 기존 V3 분석기, 다운로드 관리자, PIA SAFE/HYBRID/FULL, 결과 관리자 및 기존 메뉴 유지.
- 기존 MIMITV 다운로드 성공 경로를 의도적으로 변경하지 않음.
- 드라마 회차 매핑 및 AV19 신규 작업은 이번 변경 범위에서 재개하지 않음.

## 검증 결과
- V53 기존 테스트: 133 passed.
- Python compileall: PASS.
- 신규 독립 기록기 및 캡처 분석기 CLI help: PASS.
- TVMON 분석기 실행 시 CDP 연결 오류를 예상대로 표시함: 실제 Chrome 연결은 이 환경에 없어 실기동 검증 불가.
- Windows 10 / Chrome Beta 실사이트 동작, TVMON 실제 이벤트 수집, 다운로드 및 최종 영상 재생은 사용자 PC에서 확인해야 함.

## 실시간 다운로드 후보 상태판 보완
- 메뉴 52 CMD 상단에 `NO CANDIDATE`, `DETECTING`, `READY`, `BLOCKED` 상태판을 표시합니다.
- 상태가 바뀌는 즉시 큰 텍스트 배너로 표시하고, ANSI 색상을 지원하는 CMD에서는 READY(초록), BLOCKED(빨강), DETECTING(노랑)으로 강조합니다. 색상 미지원 환경에서도 상태 문구와 테두리는 유지됩니다.
- READY는 정상 HTTP 응답을 받은 Manifest/직접 미디어 후보가 세션 저장 후 다운로드 목록에서 선택 가능한 상태라는 뜻입니다. 실제 다운로드 성공을 의미하지 않습니다.
- 기록 중에는 `WILL REGISTER AFTER SAVE`로 표시합니다. Enter로 기록을 저장한 뒤 세션 후보가 저장되면 `OPTION 6`에서 선택할 수 있습니다. 기록 중 다운로드 목록에 이미 등록된 것처럼 표시하지 않습니다.
- KEY 응답 HTTP 401/403 또는 후보 응답 실패는 BLOCKED로 표시합니다. KEY 200은 키 유효성이나 복호화 성공을 증명하지 않으므로 별도 검증이 필요합니다.
- 공통 판정·표시 유틸리티: `01_ANALYZER/media_status.py`.
