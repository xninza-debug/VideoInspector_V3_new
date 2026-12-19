# V47 사용자 테스트 절차

이 빌드는 **문제 수정 확인용 테스트 빌드**입니다. 아래 순서대로 진행하고, 각 단계에서 결과 폴더가 생성되는지 확인합니다.

## 1. 설치 및 기본 실행
1. ZIP을 `G:\VideoInspector_V3_Modular_V47`에 압축 해제합니다.
2. `INSTALL_DEPENDENCIES.bat`을 한 번 실행합니다.
3. `VIDEO_INSPECTOR_V3.bat`을 실행합니다.
4. 메뉴에서 1번을 선택해 Chrome Beta CDP 전용 프로필을 실행합니다.
5. Chrome Beta가 열린 뒤 메뉴로 돌아와 5번 V3 FULL을 실행합니다.
6. 분석기 CMD에 전체 이벤트 수/증가 속도/저장 용량이 즉시 표시되는지 확인합니다.
7. Chrome Beta에서 테스트할 사이트의 영상 페이지를 직접 열고 재생합니다.
8. 사이트가 새 탭을 직접 열면 그 탭은 관찰 대상에 포함되어야 합니다. **V3가 별도 탭을 새로 만들면 안 됩니다.**

## 2. Analyzer 종료 테스트
1. Analyzer CMD에서 Enter를 한 번 눌러 종료합니다.
2. 종료 단계 [1/6]~[6/6]이 표시되는지 확인합니다.
3. 결과 폴더에 RAW 이벤트, ANALYSIS, SUMMARY가 생성되는지 확인합니다.
4. 같은 방식으로 Analyzer를 다시 실행합니다.
5. 이번에는 Ctrl+C를 눌러 종료합니다.
6. `일괄 작업을 끝내시겠습니까 (Y/N)?`가 나타나는지 확인합니다. 메인 메뉴에서 직접 실행했다면 이 프롬프트 없이 종료되어야 합니다.
7. 종료 후 Chrome Beta가 계속 열려 있는지 확인합니다.

## 3. PIA SAFE 이벤트 전달 테스트
1. 메인 메뉴에서 3번 PIA SAFE를 실행합니다.
2. Chrome Beta 확장 프로그램에서 PIA Access Controller가 활성화되어 있는지 확인합니다.
3. 일반 웹페이지를 새로고침하거나 탭을 하나 열고 다른 페이지로 이동합니다.
4. PIA CMD에서 5초 이내에 `[PIA 상태] 수신 이벤트=숫자`가 증가하는지 확인합니다.
5. `RAW=생성됨`으로 바뀌는지 확인합니다.
6. 이벤트 수가 0인 채로 유지되면 정상이라고 판단하지 말고 Ctrl+C로 종료합니다.
7. PIA 결과 폴더에서 `RAW/events.jsonl`, `ANALYSIS/event_analysis.json`, `SUMMARY/summary.json`을 확인합니다.

## 4. PIA HYBRID 테스트
1. Chrome Beta CDP가 실행 중인지 확인합니다.
2. 메인 메뉴에서 4번 PIA HYBRID를 실행합니다.
3. PIA CMD와 V3 Analyzer CMD 두 창이 각각 열리는지 확인합니다.
4. 같은 페이지에서 탭 이동과 영상 재생을 수행합니다.
5. 먼저 V3 Analyzer를 Enter로 종료합니다.
6. 다음 PIA 창을 Ctrl+C로 종료합니다.
7. PIA 결과 폴더에 `HYBRID/combined_events.jsonl` 및 병합 요약이 생성되는지 확인합니다.

## 5. HLS 다운로드 테스트
1. Analyzer를 실행해 mimitv19 등 이전에 관찰 데이터가 있던 사이트의 영상 페이지에서 실제 재생을 수행합니다.
2. Analyzer를 Enter로 종료하고 결과가 생성될 때까지 기다립니다.
3. 메인 메뉴 6번 다운로드 관리자를 실행합니다.
4. HLS 후보가 있으면 한 개만 먼저 선택합니다.
5. 세그먼트 수신이 끝나면 병합이 실제 시도되는지 확인합니다.
6. `download_result.json`에서 다음 항목을 확인합니다.
   - `segment_file_validation.status`
   - `merge.attempted` 및 `merge.status`
   - `output_path`, `bytes`
   - `media_probe.status`
   - `playability_validation`
   - `whole_file_playback_tested`
7. 최종 파일이 생성되면 직접 재생해 봅니다. ffprobe PASS만으로 실제 재생 성공이라고 판정하지 않습니다.
8. 실패하면 `segments_tmp`의 `.bin` 파일은 임시 원본이므로 완성 영상으로 취급하지 않습니다.

## 6. 회차 번호 테스트
1. 회차 링크가 있는 드라마 페이지를 관찰합니다.
2. `analysis/separate_tab_analysis.json` 또는 회차 카탈로그에서 `E19 - 제06회`의 회차 번호가 6으로 기록되는지 확인합니다.
3. `E19 - 제2회`는 2로 기록되어야 합니다.
4. 회차 번호 근거가 없는 `E19 - 특별편`은 회차 번호를 비워 두어야 합니다.
5. 실제 영상 주소가 회차 페이지에서 관찰되지 않았다면 자동으로 연결된 것으로 간주하지 않습니다.

## 7. 제출할 결과
아래 폴더를 GitHub에 올리거나 공유하면 다음 분석을 진행할 수 있습니다.
- 해당 Analyzer 세션 폴더 전체
- 해당 PIA 세션 폴더 전체
- 해당 다운로드 작업 폴더의 `download_result.json` 및 `segments_tmp` 목록
- CMD 화면에서 이벤트 수가 증가하는지, 종료 단계가 정상 진행되는지에 대한 간단한 메모

## 자동 테스트와 실사용 테스트의 구분
- 자동 테스트: Python 단위/회귀 테스트. V47 코드 내부의 정책·경로·회차 처리 등을 확인합니다.
- 실사용 테스트: Windows 10, Chrome Beta, 확장 프로그램, 실제 사이트, 실제 영상 재생/다운로드에서만 확인할 수 있습니다. 자동 테스트 통과가 실사용 성공을 의미하지 않습니다.
