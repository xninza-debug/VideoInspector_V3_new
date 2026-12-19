# V51.3.2 변경 사항

## 이번 통합 수정
- V51.3.1의 DASH SegmentTemplate 상속 및 트랙 판별 보완 유지.
- `download_test.py`의 후보 정규화 과정에서 회차 메타데이터가 누락되던 문제 수정.
- `episode_id`, `episode_title`, `episode_number`, `season`, `episode_url`, `episode_mapping_status`, `episode_mapping_evidence`를 정규화 후에도 보존.
- 회차 정보가 보존되면 기존 `candidate_title()` 규칙에 따라 `S01E16 - 제목` 또는 `E16 - 제목` 형식으로 출력 제목을 생성.
- 회차 번호가 확인되지 않은 후보에는 번호를 임의로 부여하지 않음.

## 검증 범위
- 오프라인 회귀 테스트로 후보 정규화 후 회차 메타데이터 보존 및 출력 제목 생성 확인.
- 실제 MimiTV 사이트에서 모든 회차 페이지가 연결되는지, TVROOM/TVMON 실제 다운로드가 완료되는지는 별도 현장 검증 필요.
