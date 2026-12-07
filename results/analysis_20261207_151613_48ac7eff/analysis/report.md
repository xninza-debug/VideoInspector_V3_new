# VideoInspector V3 분석 보고서

- 이벤트: 2392
- 사이트: 2
- 페이지/탭: 3
- 프레임: 6
- Player: 2
- 관측 리소스 인벤토리: 716
- 리소스 유형: {'UNKNOWN': 13, 'TEXT_RESOURCE': 22, 'STYLE': 62, 'SCRIPT': 84, 'IMAGE': 207, 'FONT': 326, 'MEDIA_MANIFEST': 2}
- 미디어 후보 요청: 2
- 응답 단독 미디어 후보: 0
- 실패 요청: 2
- 수집 품질: GOOD
- Manifest 분석: {'manifest_count': 2, 'parsed_manifest_count': 2, 'player_linked_manifest_count': 2, 'media_mime_supported_resource_count': 0, 'non_media_resource_count': 40, 'byte_signature_verified_count': 0, 'note': 'V16 records browser-observed response metadata; it does not capture media segment bodies or claim byte-signature verification.'}
- 감사 경고: ['TRANSIENT_PLAYER_NAVIGATION_SKIPS']
- PlayerObserver hard errors: 0
- Navigation-skip events: 3

## 사이트

- `mvking19.org`
- `player-v2.pongping.top`

## 미디어 요청 상위 후보

- `MEDIA_MANIFEST` `200` `https://player.pongping.top/stream/m3u8/eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjYyNDE5NCwiZXhwIjoxNzk2NjI0NDk0LCJpZCI6MTcxNDYyLCJwYXRoIjoiL3ZpZGVvcy8yMDI0MTAvMDEvMjdjMTIyZTUtZjA0OC00N2JhLWE4Y2EtNTUxZDFmMDRiZWEzL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.508SDJ4gKt8aE2qXsgk4VpFP17z9mWm6d-Q1KQauKLo` — PROBABLE / file_name=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjYyNDE5NCwiZXhwIjoxNzk2NjI0NDk0LCJpZCI6MTcxNDYyLCJwYXRoIjoiL3ZpZGVvcy8yMDI0MTAvMDEvMjdjMTIyZTUtZjA0OC00N2JhLWE4Y2EtNTUxZDFmMDRiZWEzL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.508SDJ4gKt8aE2qXsgk4VpFP17z9mWm6d-Q1KQauKLo / size=UNKNOWN / page_title=데드풀과 울버린 (2024) - 본편 - 무비킹 / page_site=mvking19.org / source_host=player.pongping.top / player_context_duration=127:47 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-897d5dd4fc25b037
- `MEDIA_MANIFEST` `200` `https://player.pongping.top/stream/m3u8/eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjYyNDIxNCwiZXhwIjoxNzk2NjI0NTE0LCJpZCI6NDEyNjcxLCJwYXRoIjoiL3ZpZGVvcy8yMDI2MTIvMDcvMjVlYzY5ZmItOGE1Mi00ZWE2LWEzNTMtYjY1OTc3NGQzZDhhL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.KthFv_K1jIcVI3dwHhCc4sqwjuFy9n6BaTiMitHsfRc` — PROBABLE / file_name=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjYyNDIxNCwiZXhwIjoxNzk2NjI0NTE0LCJpZCI6NDEyNjcxLCJwYXRoIjoiL3ZpZGVvcy8yMDI2MTIvMDcvMjVlYzY5ZmItOGE1Mi00ZWE2LWEzNTMtYjY1OTc3NGQzZDhhL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.KthFv_K1jIcVI3dwHhCc4sqwjuFy9n6BaTiMitHsfRc / size=UNKNOWN / page_title=윤희 (2014) - 본편 - 무비킹 / page_site=mvking19.org / source_host=player.pongping.top / player_context_duration=89:46 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-488204b2838ef65c

## Player

- `player-897d5dd4fc25b037` frame=frame-000003 src=`blob:https://player-v2.pongping.top/cbc0a381-5ad8-4448-ada2-ea739e7ccd7c` duration=7667.208333 currentTime=2090.034916 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['DPlayer', 'Hls.js']
- `player-488204b2838ef65c` frame=frame-000005 src=`blob:https://player-v2.pongping.top/4ef14785-29b3-426f-95b7-a1f6ab16f497` duration=5386.631299999977 currentTime=2884.026777 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['DPlayer', 'Hls.js']

## 팝업/새 페이지 관계

- 없음

## 패턴

- 반복 URL: 200
- 연속 번호 후보: 181
- MIME 종류: 12

## 수집 감사

- request=716 response=715
- request without response=1
- response without request=0
- request states={'FINISHED': 714, 'FAILED': 2}
- sequence gaps=0
- parse errors=0
- PlayerObserver hard errors=0
- navigation skips=3


## 분석 범위 및 완료 상태

- 전체 상태: **REVIEW_REQUIRED**
- 원본 JSONL: 14/14개 읽음
- 파싱 이벤트: 2,392개
- 원본 파일 용량: 4.54 MB (4,759,320 bytes)
- JSON 파싱 오류: 0개
- Sequence 누락/중복/공백: 0 / 0 / 0

### 분석 항목별 상태

- **COMPLETE** — 원본 JSONL 파일 읽기: {"files_found": 14, "files_read": 14, "events_parsed": 2392, "bytes_read_from_files": 4759320, "line_count_including_blank": 2392}
- **COMPLETE** — JSON 파싱: {"errors": 0}
- **COMPLETE** — 이벤트 순서/중복 검증: {"sequence_gaps": 0, "duplicate_sequence_values": 0, "events_without_sequence": 0}
- **PARTIAL** — 네트워크 요청·응답 상관관계: {"requests": 716, "responses": 715}
- **COMPLETE** — 플레이어 및 Manifest 분석: {"players": 2, "manifest_count": 2, "parsed_manifests": 2}
- **NOT_PERFORMED** — 실제 파일 바이트/무결성 검증: {"reason": "V19/V20 관찰 데이터에는 미디어 세그먼트 본문 및 완성 파일 바이트 검증이 포함되지 않음"}
- **NOT_PERFORMED** — 실제 다운로드 실행: {"reason": "분석 단계에서는 다운로드 실행 여부를 검증하지 않음"}

### 실제 영상/미디어 파일 정보

| 구분 | 파일명 | URL 경로 | 크기 | MIME | 코덱 | 해상도 | HTTP | 플레이어 | 후보 판정 | 실제 다운로드 테스트 |
|---|---|---|---:|---|---|---|---:|---|---|---|
| MEDIA_MANIFEST | eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjYyNDE5NCwiZXhwIjoxNzk2NjI0NDk0LCJpZCI6MTcxNDYyLCJwYXRoIjoiL3ZpZGVvcy8yMDI0MTAvMDEvMjdjMTIyZTUtZjA0OC00N2JhLWE4Y2EtNTUxZDFmMDRiZWEzL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.508SDJ4gKt8aE2qXsgk4VpFP17z9mWm6d-Q1KQauKLo | /stream/m3u8/eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjYyNDE5NCwiZXhwIjoxNzk2NjI0NDk0LCJpZCI6MTcxNDYyLCJwYXRoIjoiL3ZpZGVvcy8yMDI0MTAvMDEvMjdjMTIyZTUtZjA0OC00N2JhLWE4Y2EtNTUxZDFmMDRiZWEzL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.508SDJ4gKt8aE2qXsgk4VpFP17z9mWm6d-Q1KQauKLo | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-897d5dd4fc25b037 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjYyNDIxNCwiZXhwIjoxNzk2NjI0NTE0LCJpZCI6NDEyNjcxLCJwYXRoIjoiL3ZpZGVvcy8yMDI2MTIvMDcvMjVlYzY5ZmItOGE1Mi00ZWE2LWEzNTMtYjY1OTc3NGQzZDhhL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.KthFv_K1jIcVI3dwHhCc4sqwjuFy9n6BaTiMitHsfRc | /stream/m3u8/eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjYyNDIxNCwiZXhwIjoxNzk2NjI0NTE0LCJpZCI6NDEyNjcxLCJwYXRoIjoiL3ZpZGVvcy8yMDI2MTIvMDcvMjVlYzY5ZmItOGE1Mi00ZWE2LWEzNTMtYjY1OTc3NGQzZDhhL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.KthFv_K1jIcVI3dwHhCc4sqwjuFy9n6BaTiMitHsfRc | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-488204b2838ef65c | MANIFEST_CANDIDATE | NOT_PERFORMED |

### 오류 및 확인 필요 사항

- **MEDIUM / REQUEST_WITHOUT_RESPONSE**: 요청은 기록됐지만 응답이 연결되지 않음; 다음 확인: 실패 이벤트, 타임아웃, 탭 종료 및 수집 경계 이벤트 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조

### 추가 분석이 필요한 내용 및 다음에 필요한 데이터

#### 1. 우선순위 HIGH
- 현재 근거: Manifest가 수집/파싱됨
- 미확인/부족: Manifest 선언 리소스 2612개 중 미관측 2571개; 응답 MIME은 바이트 서명 검증이 아님
- 필요한 데이터:
  - 선언된 하위 리소스 URL과 실제 네트워크 요청 대조
  - 각 리소스의 상태·MIME·Content-Length·Content-Range
  - 리다이렉트 및 요청 ID 연결 정보
- 다음 연쇄 확인:
  - 미관측 리소스가 수집 시간 범위 밖인지 확인
  - 세그먼트 순서와 플레이어/프레임 관계 확인
  - 초기화 세그먼트 및 변형 스트림 관계 확인
#### 2. 우선순위 HIGH
- 현재 근거: 직접 파일형 MEDIA_FILE 후보가 관측되지 않음
- 미확인/부족: Manifest/세그먼트/확장자 없는 미디어 요청 형태일 수 있어 직접 파일명과 전체 크기 확정 불가
- 필요한 데이터:
  - Manifest 하위 리소스 관측
  - 응답 MIME 및 길이/범위 정보
  - 플레이어 currentSrc와 네트워크 요청의 시간·프레임 연결
- 다음 연쇄 확인:
  - 개별 리소스가 영상 본체인지 보조 데이터인지 분류
  - 세그먼트 전체 집합과 총량 추정 가능 여부 검증

### 해석 시 주의사항

- 다운로드 후보 점수/HTTP 응답 성공은 완전한 파일 다운로드 성공을 의미하지 않음.
- Content-Length는 해당 응답의 크기이며 전체 영상 크기와 동일하다고 단정하지 않음.
- HLS/DASH 세그먼트 크기의 합은 미관측 세그먼트·중복·암호화·컨테이너 오버헤드 때문에 전체 영상 크기와 다를 수 있음.
- 코덱·해상도·프레임레이트는 실제 미디어 바이트나 신뢰할 수 있는 메타데이터가 없으면 UNKNOWN으로 둠.
- GOOD 수집 품질은 기본 이벤트 무결성만 뜻하며 모든 미디어 경로의 관측 완전성을 보장하지 않음.

### 원본 JSONL 파일별 읽기 현황

| 파일 | 상태 | 크기 | 줄 수 |
|---|---|---:|---:|
| `events_0001.jsonl` | READ | 19.35 KB (19,813 bytes) | 19 |
| `sites\mvking19.org\root__ba8c6d76fd\events_0001.jsonl` | READ | 60.34 KB (61,785 bytes) | 33 |
| `sites\mvking19.org\video_-2014__12cdc53be9\events_0001.jsonl` | READ | 451.67 KB (462,506 bytes) | 298 |
| `sites\mvking19.org\video_-2014__12cdc53be9\events_0002.jsonl` | READ | 592.00 KB (606,205 bytes) | 213 |
| `sites\mvking19.org\video_-2014__12cdc53be9\events_0003.jsonl` | READ | 180.78 KB (185,117 bytes) | 58 |
| `sites\mvking19.org\video_-_-2024__0d29f592b9\events_0001.jsonl` | READ | 599.26 KB (613,645 bytes) | 352 |
| `sites\mvking19.org\video_-_-2024__0d29f592b9\events_0002.jsonl` | READ | 597.18 KB (611,514 bytes) | 127 |
| `sites\mvking19.org\video_-_-2024__0d29f592b9\events_0003.jsonl` | READ | 316.72 KB (324,323 bytes) | 89 |
| `sites\mvking19.org\video__5608fd2440\events_0001.jsonl` | READ | 599.92 KB (614,319 bytes) | 365 |
| `sites\mvking19.org\video__5608fd2440\events_0002.jsonl` | READ | 35.62 KB (36,471 bytes) | 27 |
| `sites\mvking19.org\video__d54a0c20f3\events_0001.jsonl` | READ | 599.79 KB (614,181 bytes) | 414 |
| `sites\mvking19.org\video__d54a0c20f3\events_0002.jsonl` | READ | 545.14 KB (558,227 bytes) | 363 |
| `sites\player-v2.pongping.top\player_v3_eyJhbGciOiJkaXIiLCJlbmMiOiJBMjU2R0NNIn0..6oUZPxK0dyiYrKVD.frQb5dCXp8RC__ecd54124f4\events_0001.jsonl` | READ | 26.05 KB (26,679 bytes) | 18 |
| `sites\player-v2.pongping.top\player_v3_eyJhbGciOiJkaXIiLCJlbmMiOiJBMjU2R0NNIn0..pHlcy4RAN5e8tP6s.StfRTr6DokAL__74fbf38270\events_0001.jsonl` | READ | 23.96 KB (24,535 bytes) | 16 |


## 자동 이슈 인덱스 (V29)

- 감지 이슈: 139개\n- 원본 JSONL 파일 인덱스: 14개\n- 이슈 상세: `analysis/issues/issues.jsonl`\n- 파일 지문: `analysis/issues/file_inventory.json`\n- 이슈는 조사 시작점을 제공하며, 원인 확정이나 원본 이벤트 대체 자료가 아닙니다.\n

## V23 실제 재생 영상 추적 및 다운로드 가능성 진단

실제 다운로드 및 파일 무결성 검증을 수행하지 않았다면 다운로드 성공으로 단정하지 않습니다.

- 확인된 외부 사이트: 2개\n- 탭(Page 객체): 3개\n- 고유 HTTP 페이지 URL: 3개\n- 브라우저 내부 페이지: 0개\n- 알려진 플레이어 placeholder: 0개 (본 영상 후보에서 제외)\n- 플레이어 연결 미디어 후보: 2개\n- `player_source_trace.json`에서 blank 자산 이후 같은 플레이어/프레임의 실제 미디어 요청을 확인하세요.\n\n### STREAM_CANDIDATE_VALIDATION_REQUIRED — 데드풀과 울버린 (2024) - 본편 - 무비킹

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 윤희 (2014) - 본편 - 무비킹

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

## V23 썸네일 및 광고/탭 분석

- 썸네일/이미지/트랙 참조: 301개
- 플레이어 내부 광고/스킵/소스 전환 후보: 0개
- 탭/광고 흐름 이벤트: 53개
- 주의: 이미지 요청 관측은 이미지 바이트 저장 완료를 뜻하지 않으며, VTT cue 및 sprite 좌표 파싱 여부는 개별 증거로 확인해야 합니다.
