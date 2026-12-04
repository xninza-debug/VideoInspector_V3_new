# VideoInspector V3 분석 보고서

- 이벤트: 3034
- 사이트: 1
- 페이지/탭: 1
- 프레임: 5
- Player: 4
- 관측 리소스 인벤토리: 941
- 리소스 유형: {'UNKNOWN': 12, 'TEXT_RESOURCE': 27, 'STYLE': 88, 'SCRIPT': 124, 'IMAGE': 276, 'FONT': 410, 'MEDIA_MANIFEST': 4}
- 미디어 후보 요청: 4
- 응답 단독 미디어 후보: 0
- 실패 요청: 9
- 수집 품질: REVIEW
- Manifest 분석: {'manifest_count': 4, 'parsed_manifest_count': 4, 'player_linked_manifest_count': 4, 'media_mime_supported_resource_count': 0, 'non_media_resource_count': 37, 'byte_signature_verified_count': 0, 'note': 'V16 records browser-observed response metadata; it does not capture media segment bodies or claim byte-signature verification.'}
- 감사 경고: ['REQUESTS_WITHOUT_TERMINAL_EVENT', 'TRANSIENT_PLAYER_NAVIGATION_SKIPS']
- PlayerObserver hard errors: 0
- Navigation-skip events: 5

## 사이트

- `mvking19.org`

## 미디어 요청 상위 후보

- `MEDIA_MANIFEST` `200` `https://player.pongping.top/stream/m3u8/eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjM2NzQ1NCwiZXhwIjoxNzk2MzY3NzU0LCJpZCI6Mjc1OTcyLCJwYXRoIjoiL3ZpZGVvcy8yMDI1MTAvMDQvYTNkODkyZDAtYjY5OC00NjZhLWFiMDEtM2YxZDdjZDJlYTQ4L2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.DbyPoosKroKmn-hh_3BPD59PA7fJEIfkEKYWRPNV68s` — PROBABLE / file_name=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjM2NzQ1NCwiZXhwIjoxNzk2MzY3NzU0LCJpZCI6Mjc1OTcyLCJwYXRoIjoiL3ZpZGVvcy8yMDI1MTAvMDQvYTNkODkyZDAtYjY5OC00NjZhLWFiMDEtM2YxZDdjZDJlYTQ4L2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.DbyPoosKroKmn-hh_3BPD59PA7fJEIfkEKYWRPNV68s / size=UNKNOWN / page_title=폭군의 셰프 (2025) - 스페셜 퇴궁은 없어 - 무비킹 / page_site=mvking19.org / source_host=player.pongping.top / player_context_duration=61:31 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-2d992a39b31fb0e5
- `MEDIA_MANIFEST` `200` `https://player.pongping.top/stream/m3u8/eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjM2NzQ1OSwiZXhwIjoxNzk2MzY3NzU5LCJpZCI6MjYzMTI5LCJwYXRoIjoiL3ZpZGVvcy8yMDI1MDgvMzEvYjdmNDM1YzUtNmZlZC00ZTIwLWI5ZGQtMTc2Y2YwZDEwN2E1L2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.B65-AtuF1pxGaFEpAMuWWeTuUKijxN3ij5rGEsl753Q` — PROBABLE / file_name=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjM2NzQ1OSwiZXhwIjoxNzk2MzY3NzU5LCJpZCI6MjYzMTI5LCJwYXRoIjoiL3ZpZGVvcy8yMDI1MDgvMzEvYjdmNDM1YzUtNmZlZC00ZTIwLWI5ZGQtMTc2Y2YwZDEwN2E1L2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.B65-AtuF1pxGaFEpAMuWWeTuUKijxN3ij5rGEsl753Q / size=UNKNOWN / page_title=폭군의 셰프 (2025) - 제4회 250831 - 무비킹 / page_site=mvking19.org / source_host=player.pongping.top / player_context_duration=79:18 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-897d5dd4fc25b037
- `MEDIA_MANIFEST` `200` `https://player.pongping.top/stream/m3u8/eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjM2NzQ3NSwiZXhwIjoxNzk2MzY3Nzc1LCJpZCI6MjYwMDkwLCJwYXRoIjoiL3ZpZGVvcy8yMDI1MDgvMjMvMTA4MjY2YWUtMDM1Ni00MTI4LTgxNTUtNDhjYmRhM2RkZjllL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.KbLqMHL19HzYP6Yen5TDXFTgTumnUAAty2LZwwUyy7c` — PROBABLE / file_name=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjM2NzQ3NSwiZXhwIjoxNzk2MzY3Nzc1LCJpZCI6MjYwMDkwLCJwYXRoIjoiL3ZpZGVvcy8yMDI1MDgvMjMvMTA4MjY2YWUtMDM1Ni00MTI4LTgxNTUtNDhjYmRhM2RkZjllL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.KbLqMHL19HzYP6Yen5TDXFTgTumnUAAty2LZwwUyy7c / size=UNKNOWN / page_title=폭군의 셰프 (2025) - 제1회 250823 - 무비킹 / page_site=mvking19.org / source_host=player.pongping.top / player_context_duration=78:07 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-d56fbb40115cdb40
- `MEDIA_MANIFEST` `200` `https://player.pongping.top/stream/m3u8/eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjM2NzQ4OCwiZXhwIjoxNzk2MzY3Nzg4LCJpZCI6MjcyMzcxLCJwYXRoIjoiL3ZpZGVvcy8yMDI1MDkvMjAvNTVkN2NkYjYtZDI4Yi00ODVkLWIxMzktNjFlYTgyMWNlNWVhL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.YAvTtY8vgCAjjRHuz3Ivq9lBJQEZ-KTG8dYA0eFNrlw` — PROBABLE / file_name=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjM2NzQ4OCwiZXhwIjoxNzk2MzY3Nzg4LCJpZCI6MjcyMzcxLCJwYXRoIjoiL3ZpZGVvcy8yMDI1MDkvMjAvNTVkN2NkYjYtZDI4Yi00ODVkLWIxMzktNjFlYTgyMWNlNWVhL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.YAvTtY8vgCAjjRHuz3Ivq9lBJQEZ-KTG8dYA0eFNrlw / size=UNKNOWN / page_title=폭군의 셰프 (2025) - 제9회 250920 - 무비킹 / page_site=mvking19.org / source_host=player.pongping.top / player_context_duration=78:55 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-488204b2838ef65c

## Player

- `player-2d992a39b31fb0e5` frame=frame-000002 src=`blob:https://player-v2.pongping.top/e2f25243-9b59-4b17-b15a-680d87340f4a` duration=3691.0331860000138 currentTime=0 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['DPlayer', 'Hls.js']
- `player-897d5dd4fc25b037` frame=frame-000003 src=`blob:https://player-v2.pongping.top/85738764-9916-4741-bcbf-a6e3f54563e8` duration=4758.63352799993 currentTime=3559.36352 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['DPlayer', 'Hls.js']
- `player-d56fbb40115cdb40` frame=frame-000004 src=`blob:https://player-v2.pongping.top/f4a5af0b-2af6-45e1-8c72-ee4f24875d73` duration=4687.566478999986 currentTime=3029.426663 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['DPlayer', 'Hls.js']
- `player-488204b2838ef65c` frame=frame-000005 src=`blob:https://player-v2.pongping.top/6ef96049-f5a2-4f91-a52f-6df2e751a6b3` duration=4735.3001349999995 currentTime=3253.204226 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['DPlayer', 'Hls.js']

## 팝업/새 페이지 관계

- 없음

## 패턴

- 반복 URL: 200
- 연속 번호 후보: 208
- MIME 종류: 11

## 수집 감사

- request=941 response=933
- request without response=8
- response without request=0
- request states={'FINISHED': 931, 'FAILED': 9, 'NO_RESPONSE_OR_TERMINAL_EVENT': 1}
- sequence gaps=0
- parse errors=0
- PlayerObserver hard errors=0
- navigation skips=5


## 분석 범위 및 완료 상태

- 전체 상태: **REVIEW_REQUIRED**
- 원본 JSONL: 13/13개 읽음
- 파싱 이벤트: 3,034개
- 원본 파일 용량: 5.84 MB (6,128,798 bytes)
- JSON 파싱 오류: 0개
- Sequence 누락/중복/공백: 0 / 0 / 0

### 분석 항목별 상태

- **COMPLETE** — 원본 JSONL 파일 읽기: {"files_found": 13, "files_read": 13, "events_parsed": 3034, "bytes_read_from_files": 6128798, "line_count_including_blank": 3034}
- **COMPLETE** — JSON 파싱: {"errors": 0}
- **COMPLETE** — 이벤트 순서/중복 검증: {"sequence_gaps": 0, "duplicate_sequence_values": 0, "events_without_sequence": 0}
- **PARTIAL** — 네트워크 요청·응답 상관관계: {"requests": 941, "responses": 933}
- **COMPLETE** — 플레이어 및 Manifest 분석: {"players": 4, "manifest_count": 4, "parsed_manifests": 4}
- **NOT_PERFORMED** — 실제 파일 바이트/무결성 검증: {"reason": "V19/V20 관찰 데이터에는 미디어 세그먼트 본문 및 완성 파일 바이트 검증이 포함되지 않음"}
- **NOT_PERFORMED** — 실제 다운로드 실행: {"reason": "분석 단계에서는 다운로드 실행 여부를 검증하지 않음"}

### 실제 영상/미디어 파일 정보

| 구분 | 파일명 | URL 경로 | 크기 | MIME | 코덱 | 해상도 | HTTP | 플레이어 | 후보 판정 | 실제 다운로드 테스트 |
|---|---|---|---:|---|---|---|---:|---|---|---|
| MEDIA_MANIFEST | eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjM2NzQ1NCwiZXhwIjoxNzk2MzY3NzU0LCJpZCI6Mjc1OTcyLCJwYXRoIjoiL3ZpZGVvcy8yMDI1MTAvMDQvYTNkODkyZDAtYjY5OC00NjZhLWFiMDEtM2YxZDdjZDJlYTQ4L2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.DbyPoosKroKmn-hh_3BPD59PA7fJEIfkEKYWRPNV68s | /stream/m3u8/eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjM2NzQ1NCwiZXhwIjoxNzk2MzY3NzU0LCJpZCI6Mjc1OTcyLCJwYXRoIjoiL3ZpZGVvcy8yMDI1MTAvMDQvYTNkODkyZDAtYjY5OC00NjZhLWFiMDEtM2YxZDdjZDJlYTQ4L2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.DbyPoosKroKmn-hh_3BPD59PA7fJEIfkEKYWRPNV68s | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-2d992a39b31fb0e5 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjM2NzQ1OSwiZXhwIjoxNzk2MzY3NzU5LCJpZCI6MjYzMTI5LCJwYXRoIjoiL3ZpZGVvcy8yMDI1MDgvMzEvYjdmNDM1YzUtNmZlZC00ZTIwLWI5ZGQtMTc2Y2YwZDEwN2E1L2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.B65-AtuF1pxGaFEpAMuWWeTuUKijxN3ij5rGEsl753Q | /stream/m3u8/eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjM2NzQ1OSwiZXhwIjoxNzk2MzY3NzU5LCJpZCI6MjYzMTI5LCJwYXRoIjoiL3ZpZGVvcy8yMDI1MDgvMzEvYjdmNDM1YzUtNmZlZC00ZTIwLWI5ZGQtMTc2Y2YwZDEwN2E1L2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.B65-AtuF1pxGaFEpAMuWWeTuUKijxN3ij5rGEsl753Q | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-897d5dd4fc25b037 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjM2NzQ3NSwiZXhwIjoxNzk2MzY3Nzc1LCJpZCI6MjYwMDkwLCJwYXRoIjoiL3ZpZGVvcy8yMDI1MDgvMjMvMTA4MjY2YWUtMDM1Ni00MTI4LTgxNTUtNDhjYmRhM2RkZjllL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.KbLqMHL19HzYP6Yen5TDXFTgTumnUAAty2LZwwUyy7c | /stream/m3u8/eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjM2NzQ3NSwiZXhwIjoxNzk2MzY3Nzc1LCJpZCI6MjYwMDkwLCJwYXRoIjoiL3ZpZGVvcy8yMDI1MDgvMjMvMTA4MjY2YWUtMDM1Ni00MTI4LTgxNTUtNDhjYmRhM2RkZjllL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.KbLqMHL19HzYP6Yen5TDXFTgTumnUAAty2LZwwUyy7c | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-d56fbb40115cdb40 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjM2NzQ4OCwiZXhwIjoxNzk2MzY3Nzg4LCJpZCI6MjcyMzcxLCJwYXRoIjoiL3ZpZGVvcy8yMDI1MDkvMjAvNTVkN2NkYjYtZDI4Yi00ODVkLWIxMzktNjFlYTgyMWNlNWVhL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.YAvTtY8vgCAjjRHuz3Ivq9lBJQEZ-KTG8dYA0eFNrlw | /stream/m3u8/eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjM2NzQ4OCwiZXhwIjoxNzk2MzY3Nzg4LCJpZCI6MjcyMzcxLCJwYXRoIjoiL3ZpZGVvcy8yMDI1MDkvMjAvNTVkN2NkYjYtZDI4Yi00ODVkLWIxMzktNjFlYTgyMWNlNWVhL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.YAvTtY8vgCAjjRHuz3Ivq9lBJQEZ-KTG8dYA0eFNrlw | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-488204b2838ef65c | MANIFEST_CANDIDATE | NOT_PERFORMED |

### 오류 및 확인 필요 사항

- **MEDIUM / REQUEST_WITHOUT_RESPONSE**: 요청은 기록됐지만 응답이 연결되지 않음; 다음 확인: 실패 이벤트, 타임아웃, 탭 종료 및 수집 경계 이벤트 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조

### 추가 분석이 필요한 내용 및 다음에 필요한 데이터

#### 1. 우선순위 HIGH
- 현재 근거: Manifest가 수집/파싱됨
- 미확인/부족: Manifest 선언 리소스 2905개 중 미관측 2860개; 응답 MIME은 바이트 서명 검증이 아님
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
| `sites\mvking19.org\video_-_-2025_1_-250823__fb3b732b86\events_0001.jsonl` | READ | 599.64 KB (614,035 bytes) | 377 |
| `sites\mvking19.org\video_-_-2025_1_-250823__fb3b732b86\events_0002.jsonl` | READ | 467.89 KB (479,118 bytes) | 117 |
| `sites\mvking19.org\video_-_-2025_4_-250831__e311e88a12\events_0001.jsonl` | READ | 599.26 KB (613,642 bytes) | 378 |
| `sites\mvking19.org\video_-_-2025_4_-250831__e311e88a12\events_0002.jsonl` | READ | 548.62 KB (561,786 bytes) | 113 |
| `sites\mvking19.org\video_-_-2025_9_-250920__92a851c422\events_0001.jsonl` | READ | 599.42 KB (613,806 bytes) | 379 |
| `sites\mvking19.org\video_-_-2025_9_-250920__92a851c422\events_0002.jsonl` | READ | 545.39 KB (558,481 bytes) | 105 |
| `sites\mvking19.org\video_-_-2025__3a6ce7a13c\events_0001.jsonl` | READ | 600.04 KB (614,437 bytes) | 347 |
| `sites\mvking19.org\video_-_-2025__3a6ce7a13c\events_0002.jsonl` | READ | 283.00 KB (289,795 bytes) | 74 |
| `sites\mvking19.org\video__60373da1ca\events_0001.jsonl` | READ | 585.45 KB (599,503 bytes) | 379 |
| `sites\mvking19.org\video__e60c132c0c\events_0001.jsonl` | READ | 23.26 KB (23,820 bytes) | 13 |
| `sites\mvking19.org\video__f93a1c7cf2\events_0001.jsonl` | READ | 551.04 KB (564,261 bytes) | 365 |
| `sites\mvking19.org\video__ff3f68c82f\events_0001.jsonl` | READ | 580.26 KB (594,182 bytes) | 379 |


## V23 실제 재생 영상 추적 및 다운로드 가능성 진단

실제 다운로드 및 파일 무결성 검증을 수행하지 않았다면 다운로드 성공으로 단정하지 않습니다.

- 확인된 외부 사이트: 1개\n- 탭(Page 객체): 1개\n- 고유 HTTP 페이지 URL: 1개\n- 브라우저 내부 페이지: 0개\n- 알려진 플레이어 placeholder: 0개 (본 영상 후보에서 제외)\n- 플레이어 연결 미디어 후보: 4개\n- `player_source_trace.json`에서 blank 자산 이후 같은 플레이어/프레임의 실제 미디어 요청을 확인하세요.\n\n### STREAM_CANDIDATE_VALIDATION_REQUIRED — 폭군의 셰프 (2025) - 스페셜 퇴궁은 없어 - 무비킹

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 폭군의 셰프 (2025) - 제4회 250831 - 무비킹

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 폭군의 셰프 (2025) - 제1회 250823 - 무비킹

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 폭군의 셰프 (2025) - 제9회 250920 - 무비킹

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

## V23 썸네일 및 광고/탭 분석

- 썸네일/이미지/트랙 참조: 335개
- 플레이어 내부 광고/스킵/소스 전환 후보: 0개
- 탭/광고 흐름 이벤트: 33개
- 주의: 이미지 요청 관측은 이미지 바이트 저장 완료를 뜻하지 않으며, VTT cue 및 sprite 좌표 파싱 여부는 개별 증거로 확인해야 합니다.
