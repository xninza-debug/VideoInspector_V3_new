# V51.2 — TVMON Detached Player Analyzer

## 추가
- 메뉴 `52. TVMON ANALYZER - detached player media analysis` 추가.
- 52번은 이미 열린 Chrome Beta CDP 탭 목록을 표시하고 사용자가 분리된 플레이어 탭을 선택하도록 함.
- 선택 탭의 Request/Response/RequestFailed와 HTML5 video 상태를 관찰하고 RAW JSONL로 저장.
- MP4/WebM/MKV, HLS M3U8, DASH MPD의 실제 응답을 다운로드 후보로 분류.
- TS/M4S 등 개별 세그먼트는 완성된 영상으로 오인하지 않도록 후보 목록에서 제외하고 RAW 이벤트에만 보존.
- `results/analysis_tvmon_.../analysis/media_analysis.json`에 기존 V3 다운로드 관리자가 읽을 수 있는 후보 스키마로 저장.
- 메뉴 6은 기존 `analysis_*` 세션 자동 검색을 통해 52번 결과를 읽음. 다운로드 엔진 자체는 변경하지 않음.
- Cookie/Authorization 값은 저장하거나 재전송하지 않음. 접근 제한·DRM 우회 기능 없음.

## 보존
- 메뉴 3/4/5 기존 실행 경로 유지.
- 메뉴 51 기존 플레이어 분리 기능 유지.
- 메뉴 6 기존 다운로드 엔진 및 기존 사이트 다운로드 경로 유지.

## 검증 범위
- 자동 테스트는 코드 구조와 후보 스키마 호환성 확인용이며 실제 TVMON 다운로드 성공을 증명하지 않음.
- 실제 검증은 사용자 Chrome Beta에서 `51 → 새 탭 재생 → 52 → 6` 실행 후 최종 파일의 크기/컨테이너/재생 상태까지 확인해야 함.
