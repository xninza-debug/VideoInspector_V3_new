# V54 변경 기록 — 2026-12-20

## 반영
1. 메뉴 5 V3 FULL에 색상 기반 다운로드 준비 상태판을 추가.
2. 메뉴 52 TVMON ANALYZER의 기존 색상 상태판과 동일한 상태 의미를 사용하도록 정리.
3. 메뉴 5에 manifest/media/KEY 요청·응답 후보 카운터 추가.
4. 20초 고정 재생/대기/자동 종료 조건을 두지 않도록 실행 안내를 명확히 함. 분석은 Enter 종료까지 실제 이벤트를 계속 수집.
5. TVMON 분석기가 HLS manifest의 `EXT-X-KEY` 선언을 파싱해 manifest와 KEY URI를 연결하고, 브라우저 관찰 KEY 응답의 HTTP 상태 및 길이를 결과 JSON에 기록.
6. TVMON 분석 결과의 `MEDIA_MANIFEST` 후보가 메뉴 6 다운로드 관리자의 후보 형식으로 인식되는지 회귀 테스트 추가.
7. HTTP 401/403 KEY 거부 시 `BLOCKED` 및 원인 메시지를 표시. 접근 제한 우회는 하지 않음.

## 상태 의미
- `NO CANDIDATE`: manifest/media 후보를 아직 관찰하지 못함.
- `DETECTING`: 요청 후보는 관찰했으나 성공 응답을 기다리는 중.
- `READY`: 정상 manifest/media 응답 관찰. 다운로드 성공을 의미하지 않음.
- `BLOCKED`: KEY HTTP 401/403 또는 명확한 응답 거부.
- 다운로드 완료/최종 재생 검증은 메뉴 6의 다운로드 결과에서 별도로 판정.

## 검증
- Python compileall: PASS
- pytest: 150 passed
- Chrome Beta 실제 사이트 테스트: 이 빌드 작업에서는 미실행

## TVMON 다운로드 한계
KEY URI가 서버에서 HTTP 401/403으로 거부되면 현재 관찰 자료만으로 정상 복호화 파일을 만들 수 없습니다. 이 빌드는 해당 URI와 응답 상태를 연결해 실패 지점을 분명히 기록합니다. 서버 거부를 우회하거나 DRM/접근제어를 무력화하지 않습니다.
