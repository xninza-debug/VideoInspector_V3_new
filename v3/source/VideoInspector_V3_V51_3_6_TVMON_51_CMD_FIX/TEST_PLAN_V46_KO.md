# V46 실제 PC 테스트 절차 (Windows 10 / Chrome Beta)

먼저 기존 V3/V45 폴더를 덮어쓰지 말고 새 폴더에 압축을 푼다. 예: `G:\VideoInspector_V3_Modular_V46`.

## 1. 설치 및 실행 확인
1. `INSTALL_DEPENDENCIES.bat` 실행.
2. `VIDEO_INSPECTOR_V3.bat` 실행.
3. 메뉴가 표시되고 창이 즉시 닫히지 않는지 확인.
4. Chrome Beta CDP 연결은 기존 방식대로 `start_chrome_beta.bat`을 사용한다.

## 2. Analyzer Enter 정상 종료 테스트
1. CDP가 켜진 Chrome Beta에서 테스트 페이지를 연다.
2. V3 메뉴에서 Analyzer(V3 FULL)를 실행한다.
3. 영상 재생을 시작하고 CMD에 이벤트 수가 증가하는지 확인한다.
4. CMD에서 Enter를 한 번 누른다.
5. `[ENTER 요청 접수]`와 종료 진행 단계/경과 시간이 표시되는지 확인한다.
6. 종료 완료까지 CMD 창을 닫지 않는다.
7. 결과 폴더에서 `shutdown_report.json`, `session_manifest.json`, `RAW/index.json`, `analysis`, `SUMMARY/summary.json`을 확인한다.
8. `stop_reason` 또는 `stop_input_method`가 `ENTER_NORMAL` / `ENTER`인지 확인한다.

## 3. Analyzer Ctrl+C 사용자 중단 테스트
1. Analyzer를 새로 실행하고 영상 이벤트가 기록되는지 확인한다.
2. CMD에서 Ctrl+C를 한 번 누른다.
3. 중단 요청 접수 안내와 종료 단계/경과 시간이 표시되는지 확인한다.
4. 종료 완료까지 기다린다.
5. `shutdown_report.json`에서 `CTRL_C_USER_INTERRUPT` 및 `CTRL_C` 기록을 확인한다.
6. RAW / ANALYSIS / SUMMARY가 가능한 범위에서 생성됐는지 확인한다.

## 4. PIA Enter / Ctrl+C 테스트
1. Chrome Beta에서 해당 프로필의 PIA 확장이 활성화되어 있는지 확인한다.
2. 메뉴에서 PIA SAFE를 실행한다.
3. 브라우저 탭을 열거나 이동해 PIA 이벤트 수가 증가하는지 확인한다.
4. 첫 번째 실행은 Enter로 종료하고 `SUMMARY/summary.json`의 `ENTER_NORMAL`을 확인한다.
5. 두 번째 실행은 Ctrl+C로 종료하고 `CTRL_C_USER_INTERRUPT`를 확인한다.
6. 두 실행의 결과 폴더가 서로 분리되어 있는지 확인한다.

## 5. HLS 세그먼트 / 병합 테스트
1. 우선 기존에 성공했던 직접 TS/MP4 후보를 한 번 다운로드해 회귀 여부를 확인한다.
2. HLS VOD 후보를 선택해 다운로드한다.
3. 진행 중 세그먼트 수신량이 증가하는지 확인한다.
4. 완료 후 `download_result.json`에서 아래 항목을 확인한다.
   - `segments_total`, `segments_downloaded`
   - `segment_file_validation.status`
   - `initialization_validation.status`
   - `merge.status`, `merge.input_part_count`, `merge.output_bytes`
   - `media_probe.status`, `playability_validation`
   - `source_segments_preserved`
5. 누락/빈 파일/병합 실패/스트림 검증 미확인 시 `segments_tmp`가 보존되는지 확인한다.
6. `whole_file_playback_tested`는 실제 사람의 재생 확인을 하지 않았다면 반드시 `false`여야 한다.

## 6. 회차 폴더 및 파일명 테스트
1. 드라마 목록 페이지에서 V3 FULL 분석으로 회차 링크를 수집한다.
2. 메뉴의 회차 페이지 스캔을 실행한다.
3. 각 회차 페이지에서 필요한 경우 직접 재생하고 안내에 따라 Enter로 다음 단계로 진행한다.
4. 다운로드 관리에서 회차별 목록을 선택한다.
5. 회차 정보가 확인된 후보의 폴더/파일명에 `S03E04` 또는 `E04` 형식이 들어가는지 확인한다.
6. 회차 정보가 관찰되지 않은 후보에 임의의 회차 번호가 붙지 않는지 확인한다.

## 7. 콕콕 후보 누락 진단
1. 콕콕 페이지를 관찰한 실행의 결과 폴더를 확인한다.
2. `analysis/candidate_pipeline_audit.json`을 연다.
3. `analysis_objects_with_url`, `analysis_objects_passing_candidate_rule`, `downloader_candidates_after_source_merge`를 비교한다.
4. `media_signal_counts`, `raw_event_types`, `examples`에서 URL/MIME/확장자 근거가 어느 단계까지 존재하는지 확인한다.
5. 이 파일은 후보 추출 경로 진단 자료이며, 다운로드 가능성이 확인됐다는 의미는 아니다.

## 8. 임시 파일 및 비정상 종료 흔적 확인
1. 미완료 HLS의 `.bin`은 `segments_tmp` 안에만 남고 최종 영상 `output_path`로 지정되지 않는지 확인한다.
2. 테스트 실행 중 CMD 창을 강제로 닫는 테스트는 마지막에만 별도 폴더에서 수행한다.
3. 다음 실행 때 이전 세션에 `recovery_audit.json`이 생성되고 원인이 `UNKNOWN`으로 표시되는지 확인한다.
4. 강제 종료, 전원 차단, 프로세스 오류는 로그만으로 정확히 구별할 수 없으므로 원인을 임의로 단정하지 않는다.

## 테스트 결과 공유
문제가 있으면 해당 실행 폴더의 `TREE`와 다음 파일을 우선 공유한다.
- Analyzer: `shutdown_report.json`, `session_manifest.json`, `SUMMARY/summary.json`
- PIA: `session_manifest.json`, `SUMMARY/summary.json`, `RAW/events.jsonl`
- Downloader: 각 영상 폴더의 `download_result.json`
- 후보 미발견: `analysis/candidate_pipeline_audit.json`
