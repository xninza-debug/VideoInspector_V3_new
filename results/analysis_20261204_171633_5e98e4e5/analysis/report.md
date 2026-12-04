# VideoInspector V3 분석 보고서

- 이벤트: 3865
- 사이트: 1
- 페이지/탭: 1
- 프레임: 6
- Player: 4
- 관측 리소스 인벤토리: 1212
- 리소스 유형: {'UNKNOWN': 18, 'TEXT_RESOURCE': 38, 'STYLE': 130, 'SCRIPT': 170, 'IMAGE': 493, 'FONT': 359, 'MEDIA_MANIFEST': 4}
- 미디어 후보 요청: 4
- 응답 단독 미디어 후보: 0
- 실패 요청: 4
- 수집 품질: REVIEW
- Manifest 분석: {'manifest_count': 4, 'parsed_manifest_count': 4, 'player_linked_manifest_count': 4, 'media_mime_supported_resource_count': 0, 'non_media_resource_count': 76, 'byte_signature_verified_count': 0, 'note': 'V16 records browser-observed response metadata; it does not capture media segment bodies or claim byte-signature verification.'}
- 감사 경고: ['REQUESTS_WITHOUT_TERMINAL_EVENT', 'TRANSIENT_PLAYER_NAVIGATION_SKIPS']
- PlayerObserver hard errors: 0
- Navigation-skip events: 5

## 사이트

- `tvroom51.org`

## 미디어 요청 상위 후보

- `MEDIA_MANIFEST` `200` `https://player.pongping.top/stream/m3u8/eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjM3MjIwNCwiZXhwIjoxNzk2MzcyNTA0LCJpZCI6MzUxMDI2LCJwYXRoIjoiL3ZpZGVvcy8yMDI2MDUvMjIvNjdkOTJjMTgtODUxOC00NzQxLTlmMmItNmJkODU0ZWI2ODVjL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.uPiv2kdR-bdQeW3LsE79NKlHOs-pvmE_hbuBAyyhanU` — PROBABLE / file_name=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjM3MjIwNCwiZXhwIjoxNzk2MzcyNTA0LCJpZCI6MzUxMDI2LCJwYXRoIjoiL3ZpZGVvcy8yMDI2MDUvMjIvNjdkOTJjMTgtODUxOC00NzQxLTlmMmItNmJkODU0ZWI2ODVjL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.uPiv2kdR-bdQeW3LsE79NKlHOs-pvmE_hbuBAyyhanU / size=UNKNOWN / page_title=짱구 (2026) - 본편 - 티비룸 / page_site=tvroom51.org / source_host=player.pongping.top / player_context_duration=95:11 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-897d5dd4fc25b037
- `MEDIA_MANIFEST` `200` `https://player.pongping.top/stream/m3u8/eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjM3MjIzNCwiZXhwIjoxNzk2MzcyNTM0LCJpZCI6MzY5Njk5LCJwYXRoIjoiL3ZpZGVvcy8yMDI2MDgvMDIvNzA3ZGZiZWUtZWRiOS00ZjdiLWFiMTItZTk1MDkzMzViODc1L2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.pWnEQH28Mf4skOztrhWldVTDYwpHtbl7XMezLQf99g8` — PROBABLE / file_name=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjM3MjIzNCwiZXhwIjoxNzk2MzcyNTM0LCJpZCI6MzY5Njk5LCJwYXRoIjoiL3ZpZGVvcy8yMDI2MDgvMDIvNzA3ZGZiZWUtZWRiOS00ZjdiLWFiMTItZTk1MDkzMzViODc1L2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.pWnEQH28Mf4skOztrhWldVTDYwpHtbl7XMezLQf99g8 / size=UNKNOWN / page_title=김부장 (2026) - 더 유니버스.E02 - 티비룸 / page_site=tvroom51.org / source_host=player.pongping.top / player_context_duration=60:41 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-d56fbb40115cdb40
- `MEDIA_MANIFEST` `200` `https://player.pongping.top/stream/m3u8/eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjM3MjIzOSwiZXhwIjoxNzk2MzcyNTM5LCJpZCI6MzY4NTUxLCJwYXRoIjoiL3ZpZGVvcy8yMDI2MDcvMjYvNmQ1NDYzODEtYzZjYi00YTVhLWJiY2UtMjIxNGQyZDMyNWMxL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.vmx61aVp5_zwBMmf1SFrMst6DFp_OXGRnLcvn-Xq_aQ` — PROBABLE / file_name=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjM3MjIzOSwiZXhwIjoxNzk2MzcyNTM5LCJpZCI6MzY4NTUxLCJwYXRoIjoiL3ZpZGVvcy8yMDI2MDcvMjYvNmQ1NDYzODEtYzZjYi00YTVhLWJiY2UtMjIxNGQyZDMyNWMxL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.vmx61aVp5_zwBMmf1SFrMst6DFp_OXGRnLcvn-Xq_aQ / size=UNKNOWN / page_title=김부장 (2026) - 최종회 260725 - 티비룸 / page_site=tvroom51.org / source_host=player.pongping.top / player_context_duration=72:31 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-488204b2838ef65c
- `MEDIA_MANIFEST` `200` `https://player.pongping.top/stream/m3u8/eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjM3MjI1MCwiZXhwIjoxNzk2MzcyNTUwLCJpZCI6MzY0NzgwLCJwYXRoIjoiL3ZpZGVvcy8yMDI2MDcvMTIvYzBkMmQ5YWQtMjEzOS00YzQwLWI5ZWEtYTJmZDdiYmNkNTEyL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.sG3qISLDVwyg4XVhJoVmVbKEYe51R-d1I6W5gqo9wAU` — PROBABLE / file_name=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjM3MjI1MCwiZXhwIjoxNzk2MzcyNTUwLCJpZCI6MzY0NzgwLCJwYXRoIjoiL3ZpZGVvcy8yMDI2MDcvMTIvYzBkMmQ5YWQtMjEzOS00YzQwLWI5ZWEtYTJmZDdiYmNkNTEyL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.sG3qISLDVwyg4XVhJoVmVbKEYe51R-d1I6W5gqo9wAU / size=UNKNOWN / page_title=김부장 (2026) - 제6회 260711 - 티비룸 / page_site=tvroom51.org / source_host=player.pongping.top / player_context_duration=67:19 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-80c820f3eb6f3e81

## Player

- `player-897d5dd4fc25b037` frame=frame-000003 src=`blob:https://player-v2.pongping.top/9fba4198-c9fc-4bc1-953c-092eed636118` duration=5711.666657000015 currentTime=4369.85686 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['DPlayer', 'Hls.js']
- `player-d56fbb40115cdb40` frame=frame-000004 src=`blob:https://player-v2.pongping.top/14bbcf02-d38b-4123-80c9-f12d3fbf23d6` duration=3641.2376000000554 currentTime=0 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['DPlayer', 'Hls.js']
- `player-488204b2838ef65c` frame=frame-000005 src=`blob:https://player-v2.pongping.top/cf17fdcb-f20a-433a-8fb6-6c52a5be710a` duration=4351.847499999956 currentTime=3979.757512 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['DPlayer', 'Hls.js']
- `player-80c820f3eb6f3e81` frame=frame-000006 src=`blob:https://player-v2.pongping.top/b7387111-f5b5-4a70-a129-325b625c5053` duration=4039.2351999999514 currentTime=2146.529264 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['DPlayer', 'Hls.js']

## 팝업/새 페이지 관계

- 없음

## 패턴

- 반복 URL: 200
- 연속 번호 후보: 248
- MIME 종류: 12

## 수집 감사

- request=1212 response=1207
- request without response=5
- response without request=0
- request states={'FINISHED': 1201, 'NO_RESPONSE_OR_TERMINAL_EVENT': 3, 'RESPONSE_RECEIVED_NO_FINISH_EVENT': 4, 'FAILED': 4}
- sequence gaps=0
- parse errors=0
- PlayerObserver hard errors=0
- navigation skips=5


## 분석 범위 및 완료 상태

- 전체 상태: **REVIEW_REQUIRED**
- 원본 JSONL: 18/18개 읽음
- 파싱 이벤트: 3,865개
- 원본 파일 용량: 6.82 MB (7,151,573 bytes)
- JSON 파싱 오류: 0개
- Sequence 누락/중복/공백: 0 / 0 / 0

### 분석 항목별 상태

- **COMPLETE** — 원본 JSONL 파일 읽기: {"files_found": 18, "files_read": 18, "events_parsed": 3865, "bytes_read_from_files": 7151573, "line_count_including_blank": 3865}
- **COMPLETE** — JSON 파싱: {"errors": 0}
- **COMPLETE** — 이벤트 순서/중복 검증: {"sequence_gaps": 0, "duplicate_sequence_values": 0, "events_without_sequence": 0}
- **PARTIAL** — 네트워크 요청·응답 상관관계: {"requests": 1212, "responses": 1207}
- **COMPLETE** — 플레이어 및 Manifest 분석: {"players": 4, "manifest_count": 4, "parsed_manifests": 4}
- **NOT_PERFORMED** — 실제 파일 바이트/무결성 검증: {"reason": "V19/V20 관찰 데이터에는 미디어 세그먼트 본문 및 완성 파일 바이트 검증이 포함되지 않음"}
- **NOT_PERFORMED** — 실제 다운로드 실행: {"reason": "분석 단계에서는 다운로드 실행 여부를 검증하지 않음"}

### 실제 영상/미디어 파일 정보

| 구분 | 파일명 | URL 경로 | 크기 | MIME | 코덱 | 해상도 | HTTP | 플레이어 | 후보 판정 | 실제 다운로드 테스트 |
|---|---|---|---:|---|---|---|---:|---|---|---|
| MEDIA_MANIFEST | eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjM3MjIwNCwiZXhwIjoxNzk2MzcyNTA0LCJpZCI6MzUxMDI2LCJwYXRoIjoiL3ZpZGVvcy8yMDI2MDUvMjIvNjdkOTJjMTgtODUxOC00NzQxLTlmMmItNmJkODU0ZWI2ODVjL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.uPiv2kdR-bdQeW3LsE79NKlHOs-pvmE_hbuBAyyhanU | /stream/m3u8/eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjM3MjIwNCwiZXhwIjoxNzk2MzcyNTA0LCJpZCI6MzUxMDI2LCJwYXRoIjoiL3ZpZGVvcy8yMDI2MDUvMjIvNjdkOTJjMTgtODUxOC00NzQxLTlmMmItNmJkODU0ZWI2ODVjL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.uPiv2kdR-bdQeW3LsE79NKlHOs-pvmE_hbuBAyyhanU | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-897d5dd4fc25b037 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjM3MjIzNCwiZXhwIjoxNzk2MzcyNTM0LCJpZCI6MzY5Njk5LCJwYXRoIjoiL3ZpZGVvcy8yMDI2MDgvMDIvNzA3ZGZiZWUtZWRiOS00ZjdiLWFiMTItZTk1MDkzMzViODc1L2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.pWnEQH28Mf4skOztrhWldVTDYwpHtbl7XMezLQf99g8 | /stream/m3u8/eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjM3MjIzNCwiZXhwIjoxNzk2MzcyNTM0LCJpZCI6MzY5Njk5LCJwYXRoIjoiL3ZpZGVvcy8yMDI2MDgvMDIvNzA3ZGZiZWUtZWRiOS00ZjdiLWFiMTItZTk1MDkzMzViODc1L2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.pWnEQH28Mf4skOztrhWldVTDYwpHtbl7XMezLQf99g8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-d56fbb40115cdb40 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjM3MjIzOSwiZXhwIjoxNzk2MzcyNTM5LCJpZCI6MzY4NTUxLCJwYXRoIjoiL3ZpZGVvcy8yMDI2MDcvMjYvNmQ1NDYzODEtYzZjYi00YTVhLWJiY2UtMjIxNGQyZDMyNWMxL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.vmx61aVp5_zwBMmf1SFrMst6DFp_OXGRnLcvn-Xq_aQ | /stream/m3u8/eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjM3MjIzOSwiZXhwIjoxNzk2MzcyNTM5LCJpZCI6MzY4NTUxLCJwYXRoIjoiL3ZpZGVvcy8yMDI2MDcvMjYvNmQ1NDYzODEtYzZjYi00YTVhLWJiY2UtMjIxNGQyZDMyNWMxL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.vmx61aVp5_zwBMmf1SFrMst6DFp_OXGRnLcvn-Xq_aQ | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-488204b2838ef65c | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjM3MjI1MCwiZXhwIjoxNzk2MzcyNTUwLCJpZCI6MzY0NzgwLCJwYXRoIjoiL3ZpZGVvcy8yMDI2MDcvMTIvYzBkMmQ5YWQtMjEzOS00YzQwLWI5ZWEtYTJmZDdiYmNkNTEyL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.sG3qISLDVwyg4XVhJoVmVbKEYe51R-d1I6W5gqo9wAU | /stream/m3u8/eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjM3MjI1MCwiZXhwIjoxNzk2MzcyNTUwLCJpZCI6MzY0NzgwLCJwYXRoIjoiL3ZpZGVvcy8yMDI2MDcvMTIvYzBkMmQ5YWQtMjEzOS00YzQwLWI5ZWEtYTJmZDdiYmNkNTEyL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.sG3qISLDVwyg4XVhJoVmVbKEYe51R-d1I6W5gqo9wAU | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-80c820f3eb6f3e81 | MANIFEST_CANDIDATE | NOT_PERFORMED |

### 오류 및 확인 필요 사항

- **MEDIUM / REQUEST_WITHOUT_RESPONSE**: 요청은 기록됐지만 응답이 연결되지 않음; 다음 확인: 실패 이벤트, 타임아웃, 탭 종료 및 수집 경계 이벤트 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조

### 추가 분석이 필요한 내용 및 다음에 필요한 데이터

#### 1. 우선순위 HIGH
- 현재 근거: Manifest가 수집/파싱됨
- 미확인/부족: Manifest 선언 리소스 3514개 중 미관측 3436개; 응답 MIME은 바이트 서명 검증이 아님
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
| `events_0001.jsonl` | READ | 1.89 KB (1,933 bytes) | 8 |
| `sites\tvroom51.org\root__c4423893a8\events_0001.jsonl` | READ | 46.20 KB (47,311 bytes) | 18 |
| `sites\tvroom51.org\video_-2026_-260725__78859ba86f\events_0001.jsonl` | READ | 503.35 KB (515,426 bytes) | 325 |
| `sites\tvroom51.org\video_-2026_-260725__78859ba86f\events_0002.jsonl` | READ | 508.45 KB (520,649 bytes) | 134 |
| `sites\tvroom51.org\video_-2026_-_e02__be2798f10e\events_0001.jsonl` | READ | 497.50 KB (509,439 bytes) | 307 |
| `sites\tvroom51.org\video_-2026_-_e02__be2798f10e\events_0002.jsonl` | READ | 247.15 KB (253,081 bytes) | 53 |
| `sites\tvroom51.org\video_-2026_6_-260711__51fd897dcd\events_0001.jsonl` | READ | 586.80 KB (600,883 bytes) | 308 |
| `sites\tvroom51.org\video_-2026_6_-260711__51fd897dcd\events_0002.jsonl` | READ | 376.87 KB (385,915 bytes) | 140 |
| `sites\tvroom51.org\video_-2026__464d1dceb2\events_0001.jsonl` | READ | 429.80 KB (440,111 bytes) | 294 |
| `sites\tvroom51.org\video_-2026__464d1dceb2\events_0002.jsonl` | READ | 585.57 KB (599,619 bytes) | 173 |
| `sites\tvroom51.org\video_-2026__464d1dceb2\events_0003.jsonl` | READ | 129.97 KB (133,086 bytes) | 42 |
| `sites\tvroom51.org\video__2e5e9d4311\events_0001.jsonl` | READ | 599.75 KB (614,144 bytes) | 404 |
| `sites\tvroom51.org\video__2e5e9d4311\events_0002.jsonl` | READ | 34.48 KB (35,305 bytes) | 22 |
| `sites\tvroom51.org\video__440722c554\events_0001.jsonl` | READ | 492.70 KB (504,526 bytes) | 327 |
| `sites\tvroom51.org\video__4d2f1e8794\events_0001.jsonl` | READ | 530.39 KB (543,123 bytes) | 343 |
| `sites\tvroom51.org\video__be6369fbd6\events_0001.jsonl` | READ | 398.94 KB (408,512 bytes) | 263 |
| `sites\tvroom51.org\video__e24ed46b4d\events_0001.jsonl` | READ | 439.71 KB (450,261 bytes) | 327 |
| `sites\tvroom51.org\video__f5b8ebcf95\events_0001.jsonl` | READ | 574.46 KB (588,249 bytes) | 377 |


## V23 실제 재생 영상 추적 및 다운로드 가능성 진단

실제 다운로드 및 파일 무결성 검증을 수행하지 않았다면 다운로드 성공으로 단정하지 않습니다.

- 확인된 외부 사이트: 1개\n- 탭(Page 객체): 1개\n- 고유 HTTP 페이지 URL: 1개\n- 브라우저 내부 페이지: 0개\n- 알려진 플레이어 placeholder: 0개 (본 영상 후보에서 제외)\n- 플레이어 연결 미디어 후보: 4개\n- `player_source_trace.json`에서 blank 자산 이후 같은 플레이어/프레임의 실제 미디어 요청을 확인하세요.\n\n### STREAM_CANDIDATE_VALIDATION_REQUIRED — 짱구 (2026) - 본편 - 티비룸

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 김부장 (2026) - 더 유니버스.E02 - 티비룸

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 김부장 (2026) - 최종회 260725 - 티비룸

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 김부장 (2026) - 제6회 260711 - 티비룸

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

## V23 썸네일 및 광고/탭 분석

- 썸네일/이미지/트랙 참조: 448개
- 플레이어 내부 광고/스킵/소스 전환 후보: 0개
- 탭/광고 흐름 이벤트: 43개
- 주의: 이미지 요청 관측은 이미지 바이트 저장 완료를 뜻하지 않으며, VTT cue 및 sprite 좌표 파싱 여부는 개별 증거로 확인해야 합니다.
