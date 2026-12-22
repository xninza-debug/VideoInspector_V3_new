# V55 테스트 안내 (Windows 10)

## 준비
1. ZIP을 기존 프로젝트와 다른 새 폴더에 압축 해제합니다.
2. `INSTALL_DEPENDENCIES.bat`을 한 번 실행합니다.
3. `start_chrome_beta.bat`으로 전용 Chrome Beta를 실행합니다.
4. Chrome Beta에서 테스트할 영상 페이지를 엽니다.

## 메뉴 55 통합 테스트
1. `VIDEO_INSPECTOR_V3.bat` 실행.
2. 메뉴에서 `55` 입력.
3. 분석기가 Chrome Beta의 현재 탭에 연결되는지 확인합니다.
4. 기록 시작 안내가 나오면 Chrome Beta로 이동해 `Ctrl+R`을 누릅니다.
5. 영상이 로드되고 네트워크 이벤트가 수집되는 동안 기다립니다. 고정 20초 제한은 없습니다.
6. 수집을 끝낼 때 분석기 CMD에서 Enter를 누릅니다.
7. 분석 종료 후 메뉴 55가 새 세션의 최우선 영상 후보 1개를 판정하고 다운로드를 시도하는지 확인합니다.
8. CMD에 표시되는 `[MENU 55 RESULT]`와 결과 경로를 확인합니다.

## TVMON detached-player 테스트
1. TVMON 메인 페이지에서 기존 메뉴 `51` 실행.
2. 새 탭에 분리 플레이어가 열리고 영상이 표시/재생되는지 확인.
3. 새 플레이어 탭을 활성화합니다.
4. 메뉴 `55` 실행 후 Ctrl+R/기록/Enter 절차를 진행합니다.
5. 별도 TVMON 상세 기록이 필요하면 기존 `52`도 독립 실행해 비교합니다.

## 결과 확인
- 분석 원본: `results/<새 분석 세션>/RAW/`
- 미디어 분석: `results/<새 분석 세션>/analysis/media_analysis.json`
- 메뉴 55 결과: `results/<새 분석 세션>/analysis/menu55_auto_download.json`
- 다운로드 세부 결과: 해당 다운로드 폴더의 `download_result.json`

## 결과 판정
- `DOWNLOAD_SUCCESS`: 기존 다운로더가 성공 상태를 반환.
- `BLOCKED_KEY_ACCESS_DENIED`: 관찰된 KEY 요청이 HTTP 401/403.
- `BLOCKED_DRM_PROTECTED`: 알려진 DRM 선언 확인.
- `NO_CANDIDATE`: 다운로드 가능한 후보 유형을 찾지 못함.
- 기타 오류: `menu55_auto_download.json`과 다운로드 결과 JSON의 오류 필드를 확인.

단위 테스트 통과는 실제 사이트 다운로드 성공을 보증하지 않습니다. 사이트별 결과를 별도로 기록해 주세요.
