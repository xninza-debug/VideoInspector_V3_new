# VideoInspector V3 V51.3.6 변경 사항

## 51번 TVMON 실행창 안정화
- 메인 메뉴에서 51번을 직접 Python 명령으로 실행하던 방식을 전용 `01_ANALYZER\run_tvmon_detach.bat` 실행으로 분리.
- `%ComSpec%`를 명시해 별도 CMD 프로세스를 생성하고 `/d /k`로 실행창을 유지.
- Python Launcher 또는 Playwright 누락 시 원인을 출력.
- TVMON 스크립트 종료 코드와 오류 내용을 확인할 수 있도록 실행창을 유지.
- 52번, V3 FULL(5번), TVMON 분석 로직은 변경하지 않음.

## 검증 범위
- 메뉴 실행 문자열 및 전용 런처 존재 여부를 자동 테스트.
- Python 소스 컴파일 검사.
- Windows 10 실제 CMD에서 기존 메뉴 창이 유지되는지는 사용자 PC에서 확인 필요. 이 환경에서는 Windows CMD 동작을 직접 재현할 수 없음.
