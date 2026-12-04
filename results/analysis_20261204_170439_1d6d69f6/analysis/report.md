# VideoInspector V3 분석 보고서

- 이벤트: 4009
- 사이트: 1
- 페이지/탭: 1
- 프레임: 7
- Player: 5
- 관측 리소스 인벤토리: 1249
- 리소스 유형: {'TEXT_RESOURCE': 36, 'STYLE': 113, 'SCRIPT': 159, 'IMAGE': 383, 'FONT': 520, 'UNKNOWN': 21, 'MEDIA_MANIFEST': 5, 'MEDIA_SEGMENT': 12}
- 미디어 후보 요청: 17
- 응답 단독 미디어 후보: 0
- 실패 요청: 6
- 수집 품질: REVIEW
- Manifest 분석: {'manifest_count': 5, 'parsed_manifest_count': 5, 'player_linked_manifest_count': 5, 'media_mime_supported_resource_count': 11, 'non_media_resource_count': 47, 'byte_signature_verified_count': 0, 'note': 'V16 records browser-observed response metadata; it does not capture media segment bodies or claim byte-signature verification.'}
- 감사 경고: ['REQUESTS_WITHOUT_TERMINAL_EVENT', 'TRANSIENT_PLAYER_NAVIGATION_SKIPS']
- PlayerObserver hard errors: 0
- Navigation-skip events: 1

## 사이트

- `mvking19.org`

## 미디어 요청 상위 후보

- `MEDIA_MANIFEST` `200` `https://player.pongping.top/stream/m3u8/eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjM3MTQ5NCwiZXhwIjoxNzk2MzcxNzk0LCJpZCI6MjA4NTg5LCJwYXRoIjoiL3ZpZGVvcy8yMDI1MDIvMjcvOTRiYTY3NTEtMTQwZi00M2M5LTliYTQtZTQzN2I1NGI5MWZjL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.-uGSl6rItzcnVX5vbFP_sLJUhR7PY4mIAPe4pcNpYeI` — PROBABLE / file_name=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjM3MTQ5NCwiZXhwIjoxNzk2MzcxNzk0LCJpZCI6MjA4NTg5LCJwYXRoIjoiL3ZpZGVvcy8yMDI1MDIvMjcvOTRiYTY3NTEtMTQwZi00M2M5LTliYTQtZTQzN2I1NGI5MWZjL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.-uGSl6rItzcnVX5vbFP_sLJUhR7PY4mIAPe4pcNpYeI / size=UNKNOWN / page_title=히트맨2 (2025) - 본편 - 무비킹 / page_site=mvking19.org / source_host=player.pongping.top / player_context_duration=118:00 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-897d5dd4fc25b037
- `MEDIA_MANIFEST` `200` `https://player.pongping.top/stream/m3u8/eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjM3MTUxNSwiZXhwIjoxNzk2MzcxODE1LCJpZCI6MzYsInBhdGgiOiIvdmlkZW9zLzIwMjMwNy8xOS82NGI3NjI5NmEzM2JhNDc4YzhhNWIyNzEvNjFnZTUzL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.LkkxKPPj3FaIOXMx66MyG0ypDn6ISmUdK62dNN-YCEM` — PROBABLE / file_name=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjM3MTUxNSwiZXhwIjoxNzk2MzcxODE1LCJpZCI6MzYsInBhdGgiOiIvdmlkZW9zLzIwMjMwNy8xOS82NGI3NjI5NmEzM2JhNDc4YzhhNWIyNzEvNjFnZTUzL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.LkkxKPPj3FaIOXMx66MyG0ypDn6ISmUdK62dNN-YCEM / size=UNKNOWN / page_title=메이즈 러너 (2014) - 본편 - 무비킹 / page_site=mvking19.org / source_host=player.pongping.top / player_context_duration=113:26 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-d56fbb40115cdb40
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202307/19/64b76296a33ba478c8a5b271/61ge53/index4Bd1bcCbD40B783E.ts` — PROBABLE / file_name=index4Bd1bcCbD40B783E.ts / size=UNKNOWN / page_title=메이즈 러너 (2014) - 본편 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=113:26 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=DIRECT_CANDIDATE / player=player-d56fbb40115cdb40
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202307/19/64b76296a33ba478c8a5b271/61ge53/index1a4D2de3E977GG5a.ts` — PROBABLE / file_name=index1a4D2de3E977GG5a.ts / size=UNKNOWN / page_title=메이즈 러너 (2014) - 본편 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=113:26 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=DIRECT_CANDIDATE / player=player-d56fbb40115cdb40
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202307/19/64b76296a33ba478c8a5b271/61ge53/indexCaaf1C0bcdDG1bGE.ts` — PROBABLE / file_name=indexCaaf1C0bcdDG1bGE.ts / size=UNKNOWN / page_title=메이즈 러너 (2014) - 본편 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=113:26 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=DIRECT_CANDIDATE / player=player-d56fbb40115cdb40
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202307/19/64b76296a33ba478c8a5b271/61ge53/index20ga8fC4g1dBgDD4.ts` — PROBABLE / file_name=index20ga8fC4g1dBgDD4.ts / size=UNKNOWN / page_title=메이즈 러너 (2014) - 본편 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=113:26 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=DIRECT_CANDIDATE / player=player-d56fbb40115cdb40
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202307/19/64b76296a33ba478c8a5b271/61ge53/indexD155e6a918265Eac.ts` — PROBABLE / file_name=indexD155e6a918265Eac.ts / size=UNKNOWN / page_title=메이즈 러너 (2014) - 본편 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=113:26 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=DIRECT_CANDIDATE / player=player-d56fbb40115cdb40
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202307/19/64b76296a33ba478c8a5b271/61ge53/index6fAe77BeD61F55gG.ts` — PROBABLE / file_name=index6fAe77BeD61F55gG.ts / size=UNKNOWN / page_title=메이즈 러너 (2014) - 본편 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=113:26 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=DIRECT_CANDIDATE / player=player-d56fbb40115cdb40
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202307/19/64b76296a33ba478c8a5b271/61ge53/indexf95ec9Gd974bACc9.ts` — PROBABLE / file_name=indexf95ec9Gd974bACc9.ts / size=UNKNOWN / page_title=메이즈 러너 (2014) - 본편 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=113:26 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=DIRECT_CANDIDATE / player=player-d56fbb40115cdb40
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202307/19/64b76296a33ba478c8a5b271/61ge53/indexaE490C4Fb0FG8EEG.ts` — PROBABLE / file_name=indexaE490C4Fb0FG8EEG.ts / size=UNKNOWN / page_title=메이즈 러너 (2014) - 본편 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=113:26 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=DIRECT_CANDIDATE / player=player-d56fbb40115cdb40
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202307/19/64b76296a33ba478c8a5b271/61ge53/index551a8DCE63Ef58Ac.ts` — PROBABLE / file_name=index551a8DCE63Ef58Ac.ts / size=UNKNOWN / page_title=메이즈 러너 (2014) - 본편 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=113:26 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=DIRECT_CANDIDATE / player=player-d56fbb40115cdb40
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202307/19/64b76296a33ba478c8a5b271/61ge53/index80d8a96Ga3bA06c0.ts` — PROBABLE / file_name=index80d8a96Ga3bA06c0.ts / size=UNKNOWN / page_title=메이즈 러너 (2014) - 본편 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=113:26 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=DIRECT_CANDIDATE / player=player-d56fbb40115cdb40
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202307/19/64b76296a33ba478c8a5b271/61ge53/indexaF6eg8CGB194B8Dc.ts` — PROBABLE / file_name=indexaF6eg8CGB194B8Dc.ts / size=UNKNOWN / page_title=메이즈 러너 (2014) - 본편 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=113:26 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=DIRECT_CANDIDATE / player=player-d56fbb40115cdb40
- `MEDIA_SEGMENT` `None` `https://cdn-bm.pongping.top/videos/202307/19/64b76296a33ba478c8a5b271/61ge53/indexb0E2b2E66B4bBBBG.ts` — INFERRED / file_name=indexb0E2b2E66B4bBBBG.ts / size=UNKNOWN / page_title=메이즈 러너 (2014) - 본편 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=113:26 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-d56fbb40115cdb40
- `MEDIA_MANIFEST` `200` `https://player.pongping.top/stream/m3u8/eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjM3MTUzOCwiZXhwIjoxNzk2MzcxODM4LCJpZCI6NDEwNzE0LCJwYXRoIjoiL3ZpZGVvcy8yMDI2MTIvMDMvNjQxNmY2YjQtNjU5Zi00YWYzLTk2YzAtYjg2NDBkMTk4ZTA1L2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.ry2nre8XrtX5eB0ACG8V_QNjIYPgbAMQ_WuJrK7nc0M` — PROBABLE / file_name=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjM3MTUzOCwiZXhwIjoxNzk2MzcxODM4LCJpZCI6NDEwNzE0LCJwYXRoIjoiL3ZpZGVvcy8yMDI2MTIvMDMvNjQxNmY2YjQtNjU5Zi00YWYzLTk2YzAtYjg2NDBkMTk4ZTA1L2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.ry2nre8XrtX5eB0ACG8V_QNjIYPgbAMQ_WuJrK7nc0M / size=UNKNOWN / page_title=욕망의 덫 (2026) - 제71회 261203 - 무비킹 / page_site=mvking19.org / source_host=player.pongping.top / player_context_duration=35:24 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-488204b2838ef65c
- `MEDIA_MANIFEST` `200` `https://player.pongping.top/stream/m3u8/eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjM3MTU0MywiZXhwIjoxNzk2MzcxODQzLCJpZCI6NDA4MDM3LCJwYXRoIjoiL3ZpZGVvcy8yMDI2MTEvMjUvNTgzN2YyNWMtMGM0MC00MjIxLWI1NWEtMGNiNGQzOTVmYjZlL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.ZStqDEJ3ma6iib9Ux8Yj8WLIqG4IttVmfFF5BIja3E4` — PROBABLE / file_name=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjM3MTU0MywiZXhwIjoxNzk2MzcxODQzLCJpZCI6NDA4MDM3LCJwYXRoIjoiL3ZpZGVvcy8yMDI2MTEvMjUvNTgzN2YyNWMtMGM0MC00MjIxLWI1NWEtMGNiNGQzOTVmYjZlL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.ZStqDEJ3ma6iib9Ux8Yj8WLIqG4IttVmfFF5BIja3E4 / size=UNKNOWN / page_title=욕망의 덫 (2026) - 제65회 261125 - 무비킹 / page_site=mvking19.org / source_host=player.pongping.top / player_context_duration=33:54 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-80c820f3eb6f3e81
- `MEDIA_MANIFEST` `200` `https://player.pongping.top/stream/m3u8/eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjM3MTU1MywiZXhwIjoxNzk2MzcxODUzLCJpZCI6NDA1Nzk3LCJwYXRoIjoiL3ZpZGVvcy8yMDI2MTEvMTgvNjk2MTU0YTYtODk3Yi00YmY2LWI5MDktOWVkYjI3NjlhYjJjL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.jj0mstQIEgwEEx9JBYJlV-UEy9bRBTLIzbFr4nVgXx8` — PROBABLE / file_name=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjM3MTU1MywiZXhwIjoxNzk2MzcxODUzLCJpZCI6NDA1Nzk3LCJwYXRoIjoiL3ZpZGVvcy8yMDI2MTEvMTgvNjk2MTU0YTYtODk3Yi00YmY2LWI5MDktOWVkYjI3NjlhYjJjL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.jj0mstQIEgwEEx9JBYJlV-UEy9bRBTLIzbFr4nVgXx8 / size=UNKNOWN / page_title=욕망의 덫 (2026) - 제60회 261118 - 무비킹 / page_site=mvking19.org / source_host=player.pongping.top / player_context_duration=35:40 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-d17b525e88ee1da2

## Player

- `player-897d5dd4fc25b037` frame=frame-000003 src=`blob:https://player-v2.pongping.top/bf777b73-3515-496e-b944-3d20960372f0` duration=7080.783441000057 currentTime=4856.320012 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['DPlayer', 'Hls.js']
- `player-d56fbb40115cdb40` frame=frame-000004 src=`blob:https://player-v2.pongping.top/0da52e00-84e2-4a74-9314-adf2536120a9` duration=6806.7164269999885 currentTime=4442.907822 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['DPlayer', 'Hls.js']
- `player-488204b2838ef65c` frame=frame-000005 src=`blob:https://player-v2.pongping.top/2d98e970-e2c8-4e4f-8e2e-6160fa49057e` duration=2124 currentTime=0 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['DPlayer', 'Hls.js']
- `player-80c820f3eb6f3e81` frame=frame-000006 src=`blob:https://player-v2.pongping.top/b8ea20c1-37ab-4d8b-b970-f5a2f4168492` duration=2034 currentTime=1521.403881 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['DPlayer', 'Hls.js']
- `player-d17b525e88ee1da2` frame=frame-000007 src=`blob:https://player-v2.pongping.top/48e0bb23-d61b-494c-93a9-b165931d58b8` duration=2140 currentTime=1352.994613 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['DPlayer', 'Hls.js']

## 팝업/새 페이지 관계

- 없음

## 패턴

- 반복 URL: 200
- 연속 번호 후보: 284
- MIME 종류: 13

## 수집 감사

- request=1249 response=1242
- request without response=7
- response without request=0
- request states={'FINISHED': 1239, 'NO_RESPONSE_OR_TERMINAL_EVENT': 4, 'FAILED': 6}
- sequence gaps=0
- parse errors=0
- PlayerObserver hard errors=0
- navigation skips=1


## 분석 범위 및 완료 상태

- 전체 상태: **REVIEW_REQUIRED**
- 원본 JSONL: 18/18개 읽음
- 파싱 이벤트: 4,009개
- 원본 파일 용량: 7.54 MB (7,906,751 bytes)
- JSON 파싱 오류: 0개
- Sequence 누락/중복/공백: 0 / 0 / 0

### 분석 항목별 상태

- **COMPLETE** — 원본 JSONL 파일 읽기: {"files_found": 18, "files_read": 18, "events_parsed": 4009, "bytes_read_from_files": 7906751, "line_count_including_blank": 4009}
- **COMPLETE** — JSON 파싱: {"errors": 0}
- **COMPLETE** — 이벤트 순서/중복 검증: {"sequence_gaps": 0, "duplicate_sequence_values": 0, "events_without_sequence": 0}
- **PARTIAL** — 네트워크 요청·응답 상관관계: {"requests": 1249, "responses": 1242}
- **COMPLETE** — 플레이어 및 Manifest 분석: {"players": 5, "manifest_count": 5, "parsed_manifests": 5}
- **NOT_PERFORMED** — 실제 파일 바이트/무결성 검증: {"reason": "V19/V20 관찰 데이터에는 미디어 세그먼트 본문 및 완성 파일 바이트 검증이 포함되지 않음"}
- **NOT_PERFORMED** — 실제 다운로드 실행: {"reason": "분석 단계에서는 다운로드 실행 여부를 검증하지 않음"}

### 실제 영상/미디어 파일 정보

| 구분 | 파일명 | URL 경로 | 크기 | MIME | 코덱 | 해상도 | HTTP | 플레이어 | 후보 판정 | 실제 다운로드 테스트 |
|---|---|---|---:|---|---|---|---:|---|---|---|
| MEDIA_MANIFEST | eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjM3MTQ5NCwiZXhwIjoxNzk2MzcxNzk0LCJpZCI6MjA4NTg5LCJwYXRoIjoiL3ZpZGVvcy8yMDI1MDIvMjcvOTRiYTY3NTEtMTQwZi00M2M5LTliYTQtZTQzN2I1NGI5MWZjL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.-uGSl6rItzcnVX5vbFP_sLJUhR7PY4mIAPe4pcNpYeI | /stream/m3u8/eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjM3MTQ5NCwiZXhwIjoxNzk2MzcxNzk0LCJpZCI6MjA4NTg5LCJwYXRoIjoiL3ZpZGVvcy8yMDI1MDIvMjcvOTRiYTY3NTEtMTQwZi00M2M5LTliYTQtZTQzN2I1NGI5MWZjL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.-uGSl6rItzcnVX5vbFP_sLJUhR7PY4mIAPe4pcNpYeI | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-897d5dd4fc25b037 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjM3MTUxNSwiZXhwIjoxNzk2MzcxODE1LCJpZCI6MzYsInBhdGgiOiIvdmlkZW9zLzIwMjMwNy8xOS82NGI3NjI5NmEzM2JhNDc4YzhhNWIyNzEvNjFnZTUzL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.LkkxKPPj3FaIOXMx66MyG0ypDn6ISmUdK62dNN-YCEM | /stream/m3u8/eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjM3MTUxNSwiZXhwIjoxNzk2MzcxODE1LCJpZCI6MzYsInBhdGgiOiIvdmlkZW9zLzIwMjMwNy8xOS82NGI3NjI5NmEzM2JhNDc4YzhhNWIyNzEvNjFnZTUzL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.LkkxKPPj3FaIOXMx66MyG0ypDn6ISmUdK62dNN-YCEM | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-d56fbb40115cdb40 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | index4Bd1bcCbD40B783E.ts | /videos/202307/19/64b76296a33ba478c8a5b271/61ge53/index4Bd1bcCbD40B783E.ts | UNKNOWN | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-d56fbb40115cdb40 | DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | index1a4D2de3E977GG5a.ts | /videos/202307/19/64b76296a33ba478c8a5b271/61ge53/index1a4D2de3E977GG5a.ts | UNKNOWN | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-d56fbb40115cdb40 | DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | indexCaaf1C0bcdDG1bGE.ts | /videos/202307/19/64b76296a33ba478c8a5b271/61ge53/indexCaaf1C0bcdDG1bGE.ts | UNKNOWN | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-d56fbb40115cdb40 | DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | index20ga8fC4g1dBgDD4.ts | /videos/202307/19/64b76296a33ba478c8a5b271/61ge53/index20ga8fC4g1dBgDD4.ts | UNKNOWN | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-d56fbb40115cdb40 | DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | indexD155e6a918265Eac.ts | /videos/202307/19/64b76296a33ba478c8a5b271/61ge53/indexD155e6a918265Eac.ts | UNKNOWN | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-d56fbb40115cdb40 | DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | index6fAe77BeD61F55gG.ts | /videos/202307/19/64b76296a33ba478c8a5b271/61ge53/index6fAe77BeD61F55gG.ts | UNKNOWN | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-d56fbb40115cdb40 | DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | indexf95ec9Gd974bACc9.ts | /videos/202307/19/64b76296a33ba478c8a5b271/61ge53/indexf95ec9Gd974bACc9.ts | UNKNOWN | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-d56fbb40115cdb40 | DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | indexaE490C4Fb0FG8EEG.ts | /videos/202307/19/64b76296a33ba478c8a5b271/61ge53/indexaE490C4Fb0FG8EEG.ts | UNKNOWN | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-d56fbb40115cdb40 | DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | index551a8DCE63Ef58Ac.ts | /videos/202307/19/64b76296a33ba478c8a5b271/61ge53/index551a8DCE63Ef58Ac.ts | UNKNOWN | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-d56fbb40115cdb40 | DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | index80d8a96Ga3bA06c0.ts | /videos/202307/19/64b76296a33ba478c8a5b271/61ge53/index80d8a96Ga3bA06c0.ts | UNKNOWN | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-d56fbb40115cdb40 | DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | indexaF6eg8CGB194B8Dc.ts | /videos/202307/19/64b76296a33ba478c8a5b271/61ge53/indexaF6eg8CGB194B8Dc.ts | UNKNOWN | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-d56fbb40115cdb40 | DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | indexb0E2b2E66B4bBBBG.ts | /videos/202307/19/64b76296a33ba478c8a5b271/61ge53/indexb0E2b2E66B4bBBBG.ts | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | player-d56fbb40115cdb40 | WEAK_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjM3MTUzOCwiZXhwIjoxNzk2MzcxODM4LCJpZCI6NDEwNzE0LCJwYXRoIjoiL3ZpZGVvcy8yMDI2MTIvMDMvNjQxNmY2YjQtNjU5Zi00YWYzLTk2YzAtYjg2NDBkMTk4ZTA1L2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.ry2nre8XrtX5eB0ACG8V_QNjIYPgbAMQ_WuJrK7nc0M | /stream/m3u8/eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjM3MTUzOCwiZXhwIjoxNzk2MzcxODM4LCJpZCI6NDEwNzE0LCJwYXRoIjoiL3ZpZGVvcy8yMDI2MTIvMDMvNjQxNmY2YjQtNjU5Zi00YWYzLTk2YzAtYjg2NDBkMTk4ZTA1L2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.ry2nre8XrtX5eB0ACG8V_QNjIYPgbAMQ_WuJrK7nc0M | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-488204b2838ef65c | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjM3MTU0MywiZXhwIjoxNzk2MzcxODQzLCJpZCI6NDA4MDM3LCJwYXRoIjoiL3ZpZGVvcy8yMDI2MTEvMjUvNTgzN2YyNWMtMGM0MC00MjIxLWI1NWEtMGNiNGQzOTVmYjZlL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.ZStqDEJ3ma6iib9Ux8Yj8WLIqG4IttVmfFF5BIja3E4 | /stream/m3u8/eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjM3MTU0MywiZXhwIjoxNzk2MzcxODQzLCJpZCI6NDA4MDM3LCJwYXRoIjoiL3ZpZGVvcy8yMDI2MTEvMjUvNTgzN2YyNWMtMGM0MC00MjIxLWI1NWEtMGNiNGQzOTVmYjZlL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.ZStqDEJ3ma6iib9Ux8Yj8WLIqG4IttVmfFF5BIja3E4 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-80c820f3eb6f3e81 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjM3MTU1MywiZXhwIjoxNzk2MzcxODUzLCJpZCI6NDA1Nzk3LCJwYXRoIjoiL3ZpZGVvcy8yMDI2MTEvMTgvNjk2MTU0YTYtODk3Yi00YmY2LWI5MDktOWVkYjI3NjlhYjJjL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.jj0mstQIEgwEEx9JBYJlV-UEy9bRBTLIzbFr4nVgXx8 | /stream/m3u8/eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjM3MTU1MywiZXhwIjoxNzk2MzcxODUzLCJpZCI6NDA1Nzk3LCJwYXRoIjoiL3ZpZGVvcy8yMDI2MTEvMTgvNjk2MTU0YTYtODk3Yi00YmY2LWI5MDktOWVkYjI3NjlhYjJjL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.jj0mstQIEgwEEx9JBYJlV-UEy9bRBTLIzbFr4nVgXx8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-d17b525e88ee1da2 | MANIFEST_CANDIDATE | NOT_PERFORMED |

### 오류 및 확인 필요 사항

- **MEDIUM / REQUEST_WITHOUT_RESPONSE**: 요청은 기록됐지만 응답이 연결되지 않음; 다음 확인: 실패 이벤트, 타임아웃, 탭 종료 및 수집 경계 이벤트 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조

### 추가 분석이 필요한 내용 및 다음에 필요한 데이터

#### 1. 우선순위 HIGH
- 현재 근거: Manifest가 수집/파싱됨
- 미확인/부족: Manifest 선언 리소스 5232개 중 미관측 5135개; 응답 MIME은 바이트 서명 검증이 아님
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
| `sites\mvking19.org\root__ba8c6d76fd\events_0001.jsonl` | READ | 47.17 KB (48,302 bytes) | 20 |
| `sites\mvking19.org\video_-_-2014__66a8e872f8\events_0001.jsonl` | READ | 404.81 KB (414,530 bytes) | 262 |
| `sites\mvking19.org\video_-_-2014__66a8e872f8\events_0002.jsonl` | READ | 590.37 KB (604,534 bytes) | 175 |
| `sites\mvking19.org\video_-_-2014__66a8e872f8\events_0003.jsonl` | READ | 205.33 KB (210,261 bytes) | 49 |
| `sites\mvking19.org\video_-_-2026_60_-261118__eeedf803ff\events_0001.jsonl` | READ | 598.79 KB (613,166 bytes) | 395 |
| `sites\mvking19.org\video_-_-2026_60_-261118__eeedf803ff\events_0002.jsonl` | READ | 376.67 KB (385,711 bytes) | 95 |
| `sites\mvking19.org\video_-_-2026_65_-261125__d9a4ee7b92\events_0001.jsonl` | READ | 594.52 KB (608,788 bytes) | 389 |
| `sites\mvking19.org\video_-_-2026_65_-261125__d9a4ee7b92\events_0002.jsonl` | READ | 481.73 KB (493,287 bytes) | 147 |
| `sites\mvking19.org\video_-_-2026_71_-261203__2d9453b9db\events_0001.jsonl` | READ | 598.37 KB (612,726 bytes) | 341 |
| `sites\mvking19.org\video_-_-2026_71_-261203__2d9453b9db\events_0002.jsonl` | READ | 223.56 KB (228,921 bytes) | 111 |
| `sites\mvking19.org\video_2-2025__f82687224c\events_0001.jsonl` | READ | 583.56 KB (597,569 bytes) | 387 |
| `sites\mvking19.org\video_2-2025__f82687224c\events_0002.jsonl` | READ | 598.29 KB (612,646 bytes) | 56 |
| `sites\mvking19.org\video_2-2025__f82687224c\events_0003.jsonl` | READ | 415.09 KB (425,053 bytes) | 130 |
| `sites\mvking19.org\video__050204cf1a\events_0001.jsonl` | READ | 490.24 KB (502,009 bytes) | 334 |
| `sites\mvking19.org\video__c467e7bd8c\events_0001.jsonl` | READ | 533.07 KB (545,864 bytes) | 362 |
| `sites\mvking19.org\video__d54a0c20f3\events_0001.jsonl` | READ | 438.63 KB (449,158 bytes) | 345 |
| `sites\mvking19.org\video__e60c132c0c\events_0001.jsonl` | READ | 539.35 KB (552,293 bytes) | 403 |


## V23 실제 재생 영상 추적 및 다운로드 가능성 진단

실제 다운로드 및 파일 무결성 검증을 수행하지 않았다면 다운로드 성공으로 단정하지 않습니다.

- 확인된 외부 사이트: 1개\n- 탭(Page 객체): 1개\n- 고유 HTTP 페이지 URL: 1개\n- 브라우저 내부 페이지: 0개\n- 알려진 플레이어 placeholder: 0개 (본 영상 후보에서 제외)\n- 플레이어 연결 미디어 후보: 17개\n- `player_source_trace.json`에서 blank 자산 이후 같은 플레이어/프레임의 실제 미디어 요청을 확인하세요.\n\n### STREAM_CANDIDATE_VALIDATION_REQUIRED — 히트맨2 (2025) - 본편 - 무비킹

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 메이즈 러너 (2014) - 본편 - 무비킹

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 메이즈 러너 (2014) - 본편 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 메이즈 러너 (2014) - 본편 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 메이즈 러너 (2014) - 본편 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 메이즈 러너 (2014) - 본편 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 메이즈 러너 (2014) - 본편 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 메이즈 러너 (2014) - 본편 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 메이즈 러너 (2014) - 본편 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 메이즈 러너 (2014) - 본편 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 메이즈 러너 (2014) - 본편 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 메이즈 러너 (2014) - 본편 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 메이즈 러너 (2014) - 본편 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 메이즈 러너 (2014) - 본편 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `None`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님; 성공한 2xx 응답이 확인되지 않았거나 응답 상태가 없음
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증; 요청 실패 원인, 리다이렉트, 접근 제한 및 인증 상태 확인

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 욕망의 덫 (2026) - 제71회 261203 - 무비킹

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 욕망의 덫 (2026) - 제65회 261125 - 무비킹

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 욕망의 덫 (2026) - 제60회 261118 - 무비킹

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

## V23 썸네일 및 광고/탭 분석

- 썸네일/이미지/트랙 참조: 481개
- 플레이어 내부 광고/스킵/소스 전환 후보: 0개
- 탭/광고 흐름 이벤트: 43개
- 주의: 이미지 요청 관측은 이미지 바이트 저장 완료를 뜻하지 않으며, VTT cue 및 sprite 좌표 파싱 여부는 개별 증거로 확인해야 합니다.
