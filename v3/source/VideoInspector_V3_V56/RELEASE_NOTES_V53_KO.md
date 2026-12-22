# VideoInspector V3 V53 - Python 실행기 전환

## 핵심 변경
- 기존 BAT 메뉴 실행 구조를 Python 콘솔 메뉴(`launcher.py`)로 교체.
- `VIDEO_INSPECTOR_V3.bat`은 Python 3.13 실행만 담당하는 최소 시작 파일로 축소.
- 기존 메뉴 번호 1~11, 51, 52 유지.
- PIA HYBRID는 기존 순서대로 Observer 실행 후 2초 뒤 V3 FULL Analyzer 실행.
- 분석기/다운로더/PIA/결과관리 프로그램은 별도 CMD 콘솔에서 실행.
- 하위 프로그램의 예외·종료 코드·출력을 개별 로그에 저장하고, 하위 프로그램 종료가 메인 메뉴를 닫지 않도록 분리.
- 메뉴 11은 기존 HLS TMP 복구 프로그램에 연결. 기존 REM 호환 주석은 Python 메뉴 11 경로 바로 위에 의미를 보존해 유지.
- 기존 분석·다운로드·PIA 기능 소스는 변경하지 않음.

## 실행
프로젝트 폴더에서 `VIDEO_INSPECTOR_V3.bat` 실행. Python 3.13 설치 및 `py -3.13` 명령이 필요함.

## 로그
- 메인 메뉴: `logs/launcher/launcher.jsonl`
- 하위 프로그램: `logs/launcher/child_<program>_<timestamp>.log`

## 검증
- Python compileall: PASS
- pytest: 133 passed
- Windows 10 + Chrome Beta 실기동/사이트별 다운로드/최종 영상 재생은 사용자 PC에서 별도 확인 필요.
