# VideoInspector V3 분석 보고서

- 이벤트: 1304
- 사이트: 1
- 페이지/탭: 1
- 프레임: 3
- Player: 1
- 관측 리소스 인벤토리: 382
- 리소스 유형: {'UNKNOWN': 7, 'TEXT_RESOURCE': 10, 'STYLE': 37, 'SCRIPT': 49, 'IMAGE': 125, 'FONT': 153, 'MEDIA_MANIFEST': 1}
- 미디어 후보 요청: 1
- 응답 단독 미디어 후보: 0
- 실패 요청: 3
- 수집 품질: GOOD
- Manifest 분석: {'manifest_count': 1, 'parsed_manifest_count': 1, 'player_linked_manifest_count': 1, 'media_mime_supported_resource_count': 0, 'non_media_resource_count': 20, 'byte_signature_verified_count': 0, 'note': 'V16 records browser-observed response metadata; it does not capture media segment bodies or claim byte-signature verification.'}
- 감사 경고: []
- PlayerObserver hard errors: 0
- Navigation-skip events: 0

## 사이트

- `mvking19.org`

## 미디어 요청 상위 후보

- `MEDIA_MANIFEST` `200` `https://player.pongping.top/stream/m3u8/eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjI3OTUxMiwiZXhwIjoxNzk2Mjc5ODEyLCJpZCI6MTM5MjU5LCJwYXRoIjoiL3ZpZGVvcy8yMDI0MDIvMDcvOTk0Y2QxMjktODFmNi00YmE2LWFkYTAtMTIyODBiZTMwZDEwL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0._hoaUzGmaXVZshGvQLf5hvC6F_ifR1GcQ-SGHBfdxBs` — PROBABLE / file_name=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjI3OTUxMiwiZXhwIjoxNzk2Mjc5ODEyLCJpZCI6MTM5MjU5LCJwYXRoIjoiL3ZpZGVvcy8yMDI0MDIvMDcvOTk0Y2QxMjktODFmNi00YmE2LWFkYTAtMTIyODBiZTMwZDEwL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0._hoaUzGmaXVZshGvQLf5hvC6F_ifR1GcQ-SGHBfdxBs / size=UNKNOWN / page_title=서울의 봄 (2023) - 본편 - 무비킹 / page_site=mvking19.org / source_host=player.pongping.top / player_context_duration=142:00 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-897d5dd4fc25b037

## Player

- `player-897d5dd4fc25b037` frame=frame-000003 src=`blob:https://player-v2.pongping.top/34db5a97-d5b9-4ca1-b97a-15aad36fcdb3` duration=8520.045206999896 currentTime=7142.027597 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['DPlayer', 'Hls.js']

## 팝업/새 페이지 관계

- 없음

## 패턴

- 반복 URL: 200
- 연속 번호 후보: 130
- MIME 종류: 11

## 수집 감사

- request=382 response=381
- request without response=1
- response without request=0
- request states={'FINISHED': 379, 'FAILED': 3}
- sequence gaps=0
- parse errors=0
- PlayerObserver hard errors=0
- navigation skips=0


## 분석 범위 및 완료 상태

- 전체 상태: **REVIEW_REQUIRED**
- 원본 JSONL: 7/7개 읽음
- 파싱 이벤트: 1,304개
- 원본 파일 용량: 2.31 MB (2,421,966 bytes)
- JSON 파싱 오류: 0개
- Sequence 누락/중복/공백: 0 / 0 / 0

### 분석 항목별 상태

- **COMPLETE** — 원본 JSONL 파일 읽기: {"files_found": 7, "files_read": 7, "events_parsed": 1304, "bytes_read_from_files": 2421966, "line_count_including_blank": 1304}
- **COMPLETE** — JSON 파싱: {"errors": 0}
- **COMPLETE** — 이벤트 순서/중복 검증: {"sequence_gaps": 0, "duplicate_sequence_values": 0, "events_without_sequence": 0}
- **PARTIAL** — 네트워크 요청·응답 상관관계: {"requests": 382, "responses": 381}
- **COMPLETE** — 플레이어 및 Manifest 분석: {"players": 1, "manifest_count": 1, "parsed_manifests": 1}
- **NOT_PERFORMED** — 실제 파일 바이트/무결성 검증: {"reason": "V19/V20 관찰 데이터에는 미디어 세그먼트 본문 및 완성 파일 바이트 검증이 포함되지 않음"}
- **NOT_PERFORMED** — 실제 다운로드 실행: {"reason": "분석 단계에서는 다운로드 실행 여부를 검증하지 않음"}

### 실제 영상/미디어 파일 정보

| 구분 | 파일명 | URL 경로 | 크기 | MIME | 코덱 | 해상도 | HTTP | 플레이어 | 후보 판정 | 실제 다운로드 테스트 |
|---|---|---|---:|---|---|---|---:|---|---|---|
| MEDIA_MANIFEST | eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjI3OTUxMiwiZXhwIjoxNzk2Mjc5ODEyLCJpZCI6MTM5MjU5LCJwYXRoIjoiL3ZpZGVvcy8yMDI0MDIvMDcvOTk0Y2QxMjktODFmNi00YmE2LWFkYTAtMTIyODBiZTMwZDEwL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0._hoaUzGmaXVZshGvQLf5hvC6F_ifR1GcQ-SGHBfdxBs | /stream/m3u8/eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjI3OTUxMiwiZXhwIjoxNzk2Mjc5ODEyLCJpZCI6MTM5MjU5LCJwYXRoIjoiL3ZpZGVvcy8yMDI0MDIvMDcvOTk0Y2QxMjktODFmNi00YmE2LWFkYTAtMTIyODBiZTMwZDEwL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0._hoaUzGmaXVZshGvQLf5hvC6F_ifR1GcQ-SGHBfdxBs | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-897d5dd4fc25b037 | MANIFEST_CANDIDATE | NOT_PERFORMED |

### 오류 및 확인 필요 사항

- **MEDIUM / REQUEST_WITHOUT_RESPONSE**: 요청은 기록됐지만 응답이 연결되지 않음; 다음 확인: 실패 이벤트, 타임아웃, 탭 종료 및 수집 경계 이벤트 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조

### 추가 분석이 필요한 내용 및 다음에 필요한 데이터

#### 1. 우선순위 HIGH
- 현재 근거: Manifest가 수집/파싱됨
- 미확인/부족: Manifest 선언 리소스 1022개 중 미관측 1001개; 응답 MIME은 바이트 서명 검증이 아님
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
| `events_0001.jsonl` | READ | 1.89 KB (1,932 bytes) | 8 |
| `sites\mvking19.org\root__ba8c6d76fd\events_0001.jsonl` | READ | 21.94 KB (22,462 bytes) | 39 |
| `sites\mvking19.org\video_-_-2023__ee33f0b522\events_0001.jsonl` | READ | 578.54 KB (592,429 bytes) | 380 |
| `sites\mvking19.org\video_-_-2023__ee33f0b522\events_0002.jsonl` | READ | 590.40 KB (604,568 bytes) | 110 |
| `sites\mvking19.org\video_-_-2023__ee33f0b522\events_0003.jsonl` | READ | 204.69 KB (209,598 bytes) | 54 |
| `sites\mvking19.org\video__5608fd2440\events_0001.jsonl` | READ | 516.17 KB (528,554 bytes) | 352 |
| `sites\mvking19.org\video__d54a0c20f3\events_0001.jsonl` | READ | 451.58 KB (462,423 bytes) | 361 |
