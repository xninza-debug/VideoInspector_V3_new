# V50 빌드 검증 기록

- 기준 패키지: VideoInspector_V3_Modular_V49.zip (라이브러리에서 직접 확보)
- 버전: V50
- Python 문법 검사: 주요 변경 파일 통과
- 자동화 테스트: `90 passed`
- 새 테스트: 5개 사이트 영화/드라마 증거표 생성 테스트
- 추가 파일: `01_ANALYZER/site_media_matrix.py`, `01_ANALYZER/reanalyze.py`, `01_ANALYZER/run_reanalyze.bat`, `TEST_PLAN_V50_KO.md`, `RELEASE_NOTES_V50_KO.md`
- 변경 파일: `01_ANALYZER/main.py`, `01_ANALYZER/analyze_results.py`, `01_ANALYZER/issue_tracker.py`, `VIDEO_INSPECTOR_V3.bat`, `VERSION.txt`

## 검증 범위 제한

- 자동화 테스트는 로컬 코드/샘플 이벤트 기반입니다.
- Windows 10 + Chrome Beta에서 실제 CDP 실행은 수행하지 않았습니다.
- MimiTV/CokCok/MVKing/TVMON/AV19의 실사이트 영화·드라마 분석과 다운로드는 사용자 PC에서 검증해야 합니다.
- 기존 MimiTV 영화 다운로드 동작은 변경하지 않았지만, 해당 사이트에서 TMP가 제거되는지는 실 다운로드 후 확인해야 합니다.
- TVMON PIA는 이벤트 통합·관찰 상태를 기록할 수 있도록 증거표를 추가했으며, 사이트별 접근 성공을 보장하지 않습니다.
