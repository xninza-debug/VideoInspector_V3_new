# VideoInspector V3 V52 통합 빌드

## 기준선
- V51.3.5를 다운로드/HLS/DASH/TMP/병합 코드의 기준선으로 사용.
- V51.3.5의 TVMON 후보 수집, HLS/DASH 다운로드, TMP 복구, 세그먼트 조립 코드는 삭제하거나 대체하지 않음.
- MIMITV 다운로드 경로는 변경하지 않음. 회차 메타데이터 기능의 추가 개발도 하지 않음.

## 반영
- 메뉴 51을 TVMON/AV19 공용 플레이어 탭 분리로 확장. 기존 CDP 세션에 연결하며 사이트 페이지에서 관찰한 iframe 플레이어 URL을 새 탭으로 엶.
- 메뉴 52 TVMON 분석 기능과 기존 다운로드/병합 모듈을 보존.
- 메뉴 11 HLS TMP 복구 분기 바로 앞에 CMD 안정성 보존용 REM 줄을 유지:
  `rem if "%CHOICE%"=="11" goto RECOVER_HLS_TMP`

## 검증 범위
- Python compileall 및 자동 테스트 결과는 BUILD_VERIFICATION_V52.md 참조.
- 자동 테스트는 실제 TVMON/TVROOM 사이트 다운로드나 최종 영상 재생을 증명하지 않음.
- AV19의 새 탭 분리도 실제 Chrome Beta에서 별도 확인 필요.
