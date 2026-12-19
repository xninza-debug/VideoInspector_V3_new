# VideoInspector V3 Modular V46 — 변경 및 검증 기록

기준 소스: 사용자가 업로드한 `VideoInspector_V3_Modular_V45.zip`.
기존 V45 기능을 유지하는 것을 전제로 네 묶음의 보완사항을 반영했다.

## 1. 다운로드/영상 완성
- 기존 TS/MP4 직접 다운로드 코드는 유지했다.
- HLS 세그먼트별 파일 존재·크기·수신 개수를 검증하고 `download_result.json`에 남긴다.
- HLS 초기화 세그먼트 존재/크기/상태를 별도 기록한다.
- 병합 실행 여부, 입력 조각 수, 출력 크기, 컨테이너 표식 검증을 기록한다.
- 누락 또는 병합/검증 미완료 시 `segments_tmp` 원본을 보존한다.
- ffprobe가 있으면 미디어 스트림/길이 구조 검사를 추가한다. 이는 사람의 실제 재생 테스트를 대체하지 않으며 `whole_file_playback_tested=false`를 유지한다.
- 회차 번호가 있으면 `S03E04` 또는 `E04`를 다운로드 폴더와 기본 파일명에 반영한다. 회차 번호가 분석에서 제공되지 않으면 임의로 생성하지 않는다.
- 후보가 없는 세션에 `analysis/candidate_pipeline_audit.json`을 생성해 분석 JSON의 URL 객체, 후보 규칙 통과/탈락, RAW 이벤트 수/유형을 기록한다.
- 임시 `.bin`은 최종 영상 파일로 승격하지 않는다. `download_result.json`의 `output_path`가 완성 결과의 기준이다.

## 2. 사용자 조작 및 종료 이력
- Analyzer: Enter 정상 종료와 Ctrl+C 사용자 중단을 구분해 기록한다.
- PIA: Enter 정상 종료와 Ctrl+C 사용자 중단을 지원한다.
- 종료 요청 시각과 종료 완료 시각을 별도로 기록한다.
- 종료 요청 시점의 종료 유형 및 종료 단계가 shutdown report/manifest에 기록된다.
- 이전 실행 manifest가 RUNNING 상태로 남아 있으면 다음 실행에서 비정상 종료 흔적을 표시한다. 강제 종료·전원 차단·프로세스 오류의 정확한 원인은 구분할 수 없으므로 UNKNOWN으로 남긴다.
- PlayerObserver는 PLAYER_PLAYING / PLAYER_STATE / PLAYER_ENDED 등 관찰 가능한 상태 변화를 기존 RAW timeline에 기록한다. 실제 사용자 의도는 추정하지 않는다.

## 3. 종료 상태 모니터링
- 종료 요청 직후 안내 문구와 현재 단계 표시.
- 경과 시간 및 단계 heartbeat 표시.
- 작업량을 정확히 알 수 없을 때 예상 남은 시간은 `계산 중`으로 표시하며 임의 ETA를 만들지 않는다.
- 30초 이상 동일 단계가 지속되면 지연 주의 표시.
- 종료 완료 시 상태와 총 소요 시간 출력.

## 4. 검증
- V45 기존 테스트: 73 passed.
- V46 추가 테스트: 회차 파일명, 후보 파이프라인 감사, 종료 상태 표시.
- 총 테스트: 77 passed (현재 빌드 환경에서 실행).
- Python compileall: 통과.
- ZIP 무결성: 패키징 후 별도 검사 예정.

## 실제 PC에서 추가 확인해야 할 항목
- Windows 10 CMD에서 Enter/Ctrl+C 키 입력과 화면 갱신.
- Chrome Beta CDP attach 및 PIA 확장 이벤트 기록.
- mimitv19의 블랙머니 직접 다운로드 회귀 테스트.
- 수상한 노래방/퍼시 잭슨 HLS 세그먼트 실제 수신·병합.
- 콕콕의 실제 미디어 후보 탐지 결과.
- ffprobe 결과와 최종 파일의 실제 재생.

이 빌드는 자동 테스트 통과본이며 위의 실사이트 검증까지 완료했다는 의미는 아니다.
