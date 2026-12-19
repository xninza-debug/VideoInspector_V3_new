# V51.3.1 — TVROOM DASH 병합 보완

## 이번 수정의 기준
- V51.3 공통 병합기를 기준으로 이어서 수정했다.
- HLS 병합 코드와 미미티비에서 검증된 기존 다운로드 경로는 변경하지 않았다.
- 새 병합기를 별도로 만들지 않고 HLS/DASH가 함께 사용하는 `segment_assembler.py`를 DASH에서도 계속 사용한다.

## 수정 내용
1. DASH `SegmentTemplate` 상속 처리
   - MPD → Period → AdaptationSet → Representation 순서로 속성을 합친다.
   - 하위 Representation에 `startNumber`만 있고 상위 AdaptationSet에 `media`, `initialization`, `duration`, `timescale`이 있는 구성에서도 상위 속성을 잃지 않도록 수정했다.
   - SegmentTimeline은 가장 가까운 하위 선언이 상위 선언을 덮어쓰도록 처리한다.
2. DASH 트랙 종류 판별
   - `contentType`뿐 아니라 AdaptationSet 또는 Representation의 `mimeType`도 확인한다.
   - Representation에만 `mimeType="video/mp4"` 또는 `audio/mp4`가 선언된 경우에도 영상/음성 트랙으로 분류한다.
3. 병합 기록 명확화
   - 초기화 리소스 포함 여부와 실제 조립한 리소스 수를 결과 JSON에 기록한다.
   - FFmpeg mux 완료를 실제 재생 검증으로 오인하지 않도록 상태명을 구분한다.
4. 원본 TMP 보존
   - 기존 공통 조립기의 순서 검증, 파일 누락/빈 파일 확인, 임시 `.part` 후 원자적 교체 동작을 유지한다.
   - 실패 시 TMP 원본은 삭제하지 않는다.

## TVMON 관련
- TVMON HLS도 미미티비와 동일한 `segment_assembler.py`를 사용한다. 정상적으로 복호화된 HLS 세그먼트는 기존 병합 경로로 조립된다.
- 다만 기존 TVMON 결과의 AES-128 키 응답은 16바이트가 아닌 65바이트로 진단됐다. 이 상태에서는 복호화 단계에서 중단되므로 병합 단계에 도달하지 않는다.
- 잘못된 키 응답을 임의 절단/변환하거나 DRM을 우회하지 않는다. 키 응답 문제가 해결되지 않으면 TVMON 병합 성공으로 판정하지 않는다.

## 자동 검증
- DASH 상위 SegmentTemplate 속성 상속 테스트
- Representation MIME type 기반 트랙 판별 테스트
- 로컬 HTTP 서버를 통한 초기화 파일 + 미디어 세그먼트 순서 조립 테스트
- 공통 조립기의 순서/바이트 수 검증
- HLS 기존 V24 통합 회귀 테스트

## 검증 한계
- 자동 테스트는 합성 MPD/세그먼트를 사용했다.
- TVROOM 실제 사이트에서 TMP 파일을 받아 최종 영상이 생성되고 재생되는지는 아직 사용자 환경에서 확인되지 않았다.
- TVMON의 65바이트 키 응답 문제도 해결된 것이 아니다.
