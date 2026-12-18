# V49 변경 사항

## CDP 상태 표시
- 메인 메뉴의 CDP 상태 확인을 `netstat` 문자열 검색에서 Chrome DevTools HTTP API(`/json/version`) 실제 응답 검사로 변경.
- API 응답에 `webSocketDebuggerUrl`이 있을 때만 `CONNECTED` 표시.
- netstat 도움말 등 불필요한 긴 출력이 메뉴 아래에 나타나지 않도록 제거.

## Chrome Beta 실행
- 실행 전에 포트 점유 여부만으로 실패 처리하지 않고 CDP API를 직접 확인.
- 기존 CDP API가 응답하면 중복 Chrome 실행을 하지 않고 기존 CDP를 사용하도록 안내.
- 새 Chrome Beta를 실행한 경우 최대 15초 동안 CDP API 응답을 기다림.
- 시간 내 응답하지 않으면 짧은 오류 안내만 표시.

## 범위와 검증 한계
- PIA 서버 상태 표시는 기존 health endpoint 확인을 유지.
- V48의 분석기, 다운로더, PIA, 공통 회차 처리 기능은 변경하지 않음.
- BAT 파일의 Windows 실제 실행은 사용자 PC에서 최종 확인 필요.
