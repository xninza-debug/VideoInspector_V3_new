# VideoInspector V3 분석 보고서

- 이벤트: 5789
- 사이트: 1
- 페이지/탭: 1
- 프레임: 6
- Player: 5
- 관측 리소스 인벤토리: 1809
- 리소스 유형: {'IMAGE': 550, 'UNKNOWN': 22, 'TEXT_RESOURCE': 31, 'SCRIPT': 217, 'STYLE': 161, 'FONT': 823, 'MEDIA_MANIFEST': 5}
- 미디어 후보 요청: 5
- 응답 단독 미디어 후보: 0
- 실패 요청: 12
- 수집 품질: REVIEW
- Manifest 분석: {'manifest_count': 5, 'parsed_manifest_count': 5, 'player_linked_manifest_count': 5, 'media_mime_supported_resource_count': 0, 'non_media_resource_count': 93, 'byte_signature_verified_count': 0, 'note': 'V16 records browser-observed response metadata; it does not capture media segment bodies or claim byte-signature verification.'}
- 감사 경고: ['REQUESTS_WITHOUT_TERMINAL_EVENT', 'TRANSIENT_PLAYER_NAVIGATION_SKIPS']
- PlayerObserver hard errors: 0
- Navigation-skip events: 15

## 사이트

- `mvking19.org`

## 미디어 요청 상위 후보

- `MEDIA_MANIFEST` `200` `https://player.pongping.top/stream/m3u8/eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NzY2NDY4NSwiZXhwIjoxNzk3NjY0OTg1LCJpZCI6MTkzNjY4LCJwYXRoIjoiL3ZpZGVvcy8yMDI1MDEvMDcvNmQ5N2NmNTktNDc3OS00NTkxLTgyYzEtMmJjZWY2M2VlZWM4L2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjEuMC4wLjApIn0.i3oueuA4OIlVyfq93_nBJKI5FdohIdb0v9747FmXwdc` — PROBABLE / file_name=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NzY2NDY4NSwiZXhwIjoxNzk3NjY0OTg1LCJpZCI6MTkzNjY4LCJwYXRoIjoiL3ZpZGVvcy8yMDI1MDEvMDcvNmQ5N2NmNTktNDc3OS00NTkxLTgyYzEtMmJjZWY2M2VlZWM4L2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjEuMC4wLjApIn0.i3oueuA4OIlVyfq93_nBJKI5FdohIdb0v9747FmXwdc / size=UNKNOWN / page_title=히든페이스 (2024) - 본편 - 무비킹 / page_site=mvking19.org / source_host=player.pongping.top / player_context_duration=115:34 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-2d992a39b31fb0e5
- `MEDIA_MANIFEST` `200` `https://player.pongping.top/stream/m3u8/eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NzY2NDcxNSwiZXhwIjoxNzk3NjY1MDE1LCJpZCI6MjU4NjMwLCJwYXRoIjoiL3ZpZGVvcy8yMDI1MDgvMTgvOTA1MGRjZDUtZWQ3ZC00ZDEwLTgwZWItNTc2YTI0NWM4ODdmL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjEuMC4wLjApIn0.eNtiaxJwmRihqt9SGzfUR-74gxmZ0r0OHGgwQ8ll8v4` — PROBABLE / file_name=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NzY2NDcxNSwiZXhwIjoxNzk3NjY1MDE1LCJpZCI6MjU4NjMwLCJwYXRoIjoiL3ZpZGVvcy8yMDI1MDgvMTgvOTA1MGRjZDUtZWQ3ZC00ZDEwLTgwZWItNTc2YTI0NWM4ODdmL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjEuMC4wLjApIn0.eNtiaxJwmRihqt9SGzfUR-74gxmZ0r0OHGgwQ8ll8v4 / size=UNKNOWN / page_title=여교수와 남제자 (2022) - 본편 - 무비킹 / page_site=mvking19.org / source_host=player.pongping.top / player_context_duration=84:52 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-897d5dd4fc25b037
- `MEDIA_MANIFEST` `200` `https://player.pongping.top/stream/m3u8/eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NzY2NDc0MiwiZXhwIjoxNzk3NjY1MDQyLCJpZCI6MzA0OTcxLCJwYXRoIjoiL3ZpZGVvcy8yMDI2MDIvMTQvZWQ3NjhlN2EtNDQyZi00OTM1LWIwYWEtZjgxZGQ2Y2YzMmUyL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjEuMC4wLjApIn0.i72wEVezKhusqoAgoomqeEklr-efJw-6chr7JVYk1kg` — PROBABLE / file_name=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NzY2NDc0MiwiZXhwIjoxNzk3NjY1MDQyLCJpZCI6MzA0OTcxLCJwYXRoIjoiL3ZpZGVvcy8yMDI2MDIvMTQvZWQ3NjhlN2EtNDQyZi00OTM1LWIwYWEtZjgxZGQ2Y2YzMmUyL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjEuMC4wLjApIn0.i72wEVezKhusqoAgoomqeEklr-efJw-6chr7JVYk1kg / size=UNKNOWN / page_title=판사 이한영 (2026) - 제14회 260214 - 무비킹 / page_site=mvking19.org / source_host=player.pongping.top / player_context_duration=75:20 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-d56fbb40115cdb40
- `MEDIA_MANIFEST` `200` `https://player.pongping.top/stream/m3u8/eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NzY2NDc1MiwiZXhwIjoxNzk3NjY1MDUyLCJpZCI6MzAxMTM1LCJwYXRoIjoiL3ZpZGVvcy8yMDI2MDEvMzAvNzYyY2IxNWMtNDAxZi00MTllLWFmZTMtNmE1OThlODgxNzFhL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjEuMC4wLjApIn0.IJe_aTfARXXBYRE3XNe78Mdw58ZCenULcLRUY2bycSQ` — PROBABLE / file_name=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NzY2NDc1MiwiZXhwIjoxNzk3NjY1MDUyLCJpZCI6MzAxMTM1LCJwYXRoIjoiL3ZpZGVvcy8yMDI2MDEvMzAvNzYyY2IxNWMtNDAxZi00MTllLWFmZTMtNmE1OThlODgxNzFhL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjEuMC4wLjApIn0.IJe_aTfARXXBYRE3XNe78Mdw58ZCenULcLRUY2bycSQ / size=UNKNOWN / page_title=판사 이한영 (2026) - 제09회 260130 - 무비킹 / page_site=mvking19.org / source_host=player.pongping.top / player_context_duration=68:26 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-488204b2838ef65c
- `MEDIA_MANIFEST` `200` `https://player.pongping.top/stream/m3u8/eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NzY2NDc3NywiZXhwIjoxNzk3NjY1MDc3LCJpZCI6MzAzNDEyLCJwYXRoIjoiL3ZpZGVvcy8yMDI2MDIvMDgvYmJkODQ1NGUtNTViZS00OTQ1LTgxMzktYmY4ZDRiNDE0MWJiL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjEuMC4wLjApIn0.gXww7UvqQMZTGnxSfy2gj2ONvFSGtbVez-8pAK1jAcU` — PROBABLE / file_name=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NzY2NDc3NywiZXhwIjoxNzk3NjY1MDc3LCJpZCI6MzAzNDEyLCJwYXRoIjoiL3ZpZGVvcy8yMDI2MDIvMDgvYmJkODQ1NGUtNTViZS00OTQ1LTgxMzktYmY4ZDRiNDE0MWJiL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjEuMC4wLjApIn0.gXww7UvqQMZTGnxSfy2gj2ONvFSGtbVez-8pAK1jAcU / size=UNKNOWN / page_title=판사 이한영 (2026) - 제12회 260207 - 무비킹 / page_site=mvking19.org / source_host=player.pongping.top / player_context_duration=66:35 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-80c820f3eb6f3e81

## Player

- `player-2d992a39b31fb0e5` frame=frame-000002 src=`blob:https://player-v2.pongping.top/14e26e6e-67e6-42c5-8277-4eecc715fc21` duration=6934.34422199993 currentTime=4926.93389 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['DPlayer', 'Hls.js']
- `player-897d5dd4fc25b037` frame=frame-000003 src=`blob:https://player-v2.pongping.top/6bde5ca6-ce65-410d-b5e9-218520b0ab3d` duration=5092.466650999999 currentTime=4684.882999 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['DPlayer', 'Hls.js']
- `player-d56fbb40115cdb40` frame=frame-000004 src=`blob:https://player-v2.pongping.top/65a6df8b-f224-4650-80a4-f4198c77431a` duration=4520.516000000074 currentTime=0 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['DPlayer', 'Hls.js']
- `player-488204b2838ef65c` frame=frame-000005 src=`blob:https://player-v2.pongping.top/4499ab14-072f-4347-bf73-bce1449b69c1` duration=4106 currentTime=3270.376179 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['DPlayer', 'Hls.js']
- `player-80c820f3eb6f3e81` frame=frame-000006 src=`blob:https://player-v2.pongping.top/e68fb35c-75be-48cd-a58e-b023ce257a4d` duration=3995.8919000000633 currentTime=3501.586452 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['DPlayer', 'Hls.js']

## 팝업/새 페이지 관계

- 없음

## 패턴

- 반복 URL: 200
- 연속 번호 후보: 326
- MIME 종류: 12

## 수집 감사

- request=1809 response=1804
- request without response=5
- response without request=0
- request states={'FINISHED': 1796, 'FAILED': 12, 'NO_RESPONSE_OR_TERMINAL_EVENT': 1}
- sequence gaps=0
- parse errors=0
- PlayerObserver hard errors=0
- navigation skips=15


## 분석 범위 및 완료 상태

- 전체 상태: **REVIEW_REQUIRED**
- 원본 JSONL: 29/29개 읽음
- 파싱 이벤트: 5,789개
- 원본 파일 용량: 11.37 MB (11,926,289 bytes)
- JSON 파싱 오류: 0개
- Sequence 누락/중복/공백: 0 / 0 / 0

### 분석 항목별 상태

- **COMPLETE** — 원본 JSONL 파일 읽기: {"files_found": 29, "files_read": 29, "events_parsed": 5789, "bytes_read_from_files": 11926289, "line_count_including_blank": 5789}
- **COMPLETE** — JSON 파싱: {"errors": 0}
- **COMPLETE** — 이벤트 순서/중복 검증: {"sequence_gaps": 0, "duplicate_sequence_values": 0, "events_without_sequence": 0}
- **PARTIAL** — 네트워크 요청·응답 상관관계: {"requests": 1809, "responses": 1804}
- **COMPLETE** — 플레이어 및 Manifest 분석: {"players": 5, "manifest_count": 5, "parsed_manifests": 5}
- **NOT_PERFORMED** — 실제 파일 바이트/무결성 검증: {"reason": "V19/V20 관찰 데이터에는 미디어 세그먼트 본문 및 완성 파일 바이트 검증이 포함되지 않음"}
- **NOT_PERFORMED** — 실제 다운로드 실행: {"reason": "분석 단계에서는 다운로드 실행 여부를 검증하지 않음"}

### 실제 영상/미디어 파일 정보

| 구분 | 파일명 | URL 경로 | 크기 | MIME | 코덱 | 해상도 | HTTP | 플레이어 | 후보 판정 | 실제 다운로드 테스트 |
|---|---|---|---:|---|---|---|---:|---|---|---|
| MEDIA_MANIFEST | eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NzY2NDY4NSwiZXhwIjoxNzk3NjY0OTg1LCJpZCI6MTkzNjY4LCJwYXRoIjoiL3ZpZGVvcy8yMDI1MDEvMDcvNmQ5N2NmNTktNDc3OS00NTkxLTgyYzEtMmJjZWY2M2VlZWM4L2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjEuMC4wLjApIn0.i3oueuA4OIlVyfq93_nBJKI5FdohIdb0v9747FmXwdc | /stream/m3u8/eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NzY2NDY4NSwiZXhwIjoxNzk3NjY0OTg1LCJpZCI6MTkzNjY4LCJwYXRoIjoiL3ZpZGVvcy8yMDI1MDEvMDcvNmQ5N2NmNTktNDc3OS00NTkxLTgyYzEtMmJjZWY2M2VlZWM4L2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjEuMC4wLjApIn0.i3oueuA4OIlVyfq93_nBJKI5FdohIdb0v9747FmXwdc | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-2d992a39b31fb0e5 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NzY2NDcxNSwiZXhwIjoxNzk3NjY1MDE1LCJpZCI6MjU4NjMwLCJwYXRoIjoiL3ZpZGVvcy8yMDI1MDgvMTgvOTA1MGRjZDUtZWQ3ZC00ZDEwLTgwZWItNTc2YTI0NWM4ODdmL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjEuMC4wLjApIn0.eNtiaxJwmRihqt9SGzfUR-74gxmZ0r0OHGgwQ8ll8v4 | /stream/m3u8/eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NzY2NDcxNSwiZXhwIjoxNzk3NjY1MDE1LCJpZCI6MjU4NjMwLCJwYXRoIjoiL3ZpZGVvcy8yMDI1MDgvMTgvOTA1MGRjZDUtZWQ3ZC00ZDEwLTgwZWItNTc2YTI0NWM4ODdmL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjEuMC4wLjApIn0.eNtiaxJwmRihqt9SGzfUR-74gxmZ0r0OHGgwQ8ll8v4 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-897d5dd4fc25b037 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NzY2NDc0MiwiZXhwIjoxNzk3NjY1MDQyLCJpZCI6MzA0OTcxLCJwYXRoIjoiL3ZpZGVvcy8yMDI2MDIvMTQvZWQ3NjhlN2EtNDQyZi00OTM1LWIwYWEtZjgxZGQ2Y2YzMmUyL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjEuMC4wLjApIn0.i72wEVezKhusqoAgoomqeEklr-efJw-6chr7JVYk1kg | /stream/m3u8/eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NzY2NDc0MiwiZXhwIjoxNzk3NjY1MDQyLCJpZCI6MzA0OTcxLCJwYXRoIjoiL3ZpZGVvcy8yMDI2MDIvMTQvZWQ3NjhlN2EtNDQyZi00OTM1LWIwYWEtZjgxZGQ2Y2YzMmUyL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjEuMC4wLjApIn0.i72wEVezKhusqoAgoomqeEklr-efJw-6chr7JVYk1kg | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-d56fbb40115cdb40 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NzY2NDc1MiwiZXhwIjoxNzk3NjY1MDUyLCJpZCI6MzAxMTM1LCJwYXRoIjoiL3ZpZGVvcy8yMDI2MDEvMzAvNzYyY2IxNWMtNDAxZi00MTllLWFmZTMtNmE1OThlODgxNzFhL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjEuMC4wLjApIn0.IJe_aTfARXXBYRE3XNe78Mdw58ZCenULcLRUY2bycSQ | /stream/m3u8/eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NzY2NDc1MiwiZXhwIjoxNzk3NjY1MDUyLCJpZCI6MzAxMTM1LCJwYXRoIjoiL3ZpZGVvcy8yMDI2MDEvMzAvNzYyY2IxNWMtNDAxZi00MTllLWFmZTMtNmE1OThlODgxNzFhL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjEuMC4wLjApIn0.IJe_aTfARXXBYRE3XNe78Mdw58ZCenULcLRUY2bycSQ | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-488204b2838ef65c | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NzY2NDc3NywiZXhwIjoxNzk3NjY1MDc3LCJpZCI6MzAzNDEyLCJwYXRoIjoiL3ZpZGVvcy8yMDI2MDIvMDgvYmJkODQ1NGUtNTViZS00OTQ1LTgxMzktYmY4ZDRiNDE0MWJiL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjEuMC4wLjApIn0.gXww7UvqQMZTGnxSfy2gj2ONvFSGtbVez-8pAK1jAcU | /stream/m3u8/eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NzY2NDc3NywiZXhwIjoxNzk3NjY1MDc3LCJpZCI6MzAzNDEyLCJwYXRoIjoiL3ZpZGVvcy8yMDI2MDIvMDgvYmJkODQ1NGUtNTViZS00OTQ1LTgxMzktYmY4ZDRiNDE0MWJiL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjEuMC4wLjApIn0.gXww7UvqQMZTGnxSfy2gj2ONvFSGtbVez-8pAK1jAcU | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-80c820f3eb6f3e81 | MANIFEST_CANDIDATE | NOT_PERFORMED |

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
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조

### 추가 분석이 필요한 내용 및 다음에 필요한 데이터

#### 1. 우선순위 HIGH
- 현재 근거: Manifest가 수집/파싱됨
- 미확인/부족: Manifest 선언 리소스 4209개 중 미관측 4094개; 응답 MIME은 바이트 서명 검증이 아님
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
| `events_0001.jsonl` | READ | 2.37 KB (2,430 bytes) | 9 |
| `sites\mvking19.org\root__ba8c6d76fd\events_0001.jsonl` | READ | 57.27 KB (58,648 bytes) | 20 |
| `sites\mvking19.org\video_-2024__f60815ad6f\events_0001.jsonl` | READ | 599.49 KB (613,877 bytes) | 352 |
| `sites\mvking19.org\video_-2024__f60815ad6f\events_0002.jsonl` | READ | 599.75 KB (614,140 bytes) | 140 |
| `sites\mvking19.org\video_-2024__f60815ad6f\events_0003.jsonl` | READ | 2.96 KB (3,031 bytes) | 2 |
| `sites\mvking19.org\video_-_-2022__8d303df39a\events_0001.jsonl` | READ | 599.79 KB (614,189 bytes) | 337 |
| `sites\mvking19.org\video_-_-2022__8d303df39a\events_0002.jsonl` | READ | 583.70 KB (597,711 bytes) | 163 |
| `sites\mvking19.org\video_-_-2022__8d303df39a\events_0003.jsonl` | READ | 236.76 KB (242,438 bytes) | 64 |
| `sites\mvking19.org\video_-_-2026_09_-260130__ffc1d504a1\events_0001.jsonl` | READ | 599.81 KB (614,207 bytes) | 344 |
| `sites\mvking19.org\video_-_-2026_09_-260130__ffc1d504a1\events_0002.jsonl` | READ | 589.01 KB (603,149 bytes) | 151 |
| `sites\mvking19.org\video_-_-2026_09_-260130__ffc1d504a1\events_0003.jsonl` | READ | 361.85 KB (370,536 bytes) | 96 |
| `sites\mvking19.org\video_-_-2026_12_-260207__42cc0a813b\events_0001.jsonl` | READ | 599.40 KB (613,786 bytes) | 343 |
| `sites\mvking19.org\video_-_-2026_12_-260207__42cc0a813b\events_0002.jsonl` | READ | 583.21 KB (597,210 bytes) | 151 |
| `sites\mvking19.org\video_-_-2026_12_-260207__42cc0a813b\events_0003.jsonl` | READ | 248.79 KB (254,761 bytes) | 67 |
| `sites\mvking19.org\video_-_-2026_14_-260214__c7615e3506\events_0001.jsonl` | READ | 599.93 KB (614,328 bytes) | 342 |
| `sites\mvking19.org\video_-_-2026_14_-260214__c7615e3506\events_0002.jsonl` | READ | 430.73 KB (441,069 bytes) | 134 |
| `sites\mvking19.org\video__5608fd2440\events_0001.jsonl` | READ | 600.20 KB (614,609 bytes) | 363 |
| `sites\mvking19.org\video__5608fd2440\events_0002.jsonl` | READ | 599.69 KB (614,084 bytes) | 362 |
| `sites\mvking19.org\video__5608fd2440\events_0003.jsonl` | READ | 58.73 KB (60,138 bytes) | 31 |
| `sites\mvking19.org\video__9637c29225\events_0001.jsonl` | READ | 599.04 KB (613,417 bytes) | 357 |
| `sites\mvking19.org\video__9637c29225\events_0002.jsonl` | READ | 97.25 KB (99,581 bytes) | 53 |
| `sites\mvking19.org\video__d54a0c20f3\events_0001.jsonl` | READ | 598.54 KB (612,903 bytes) | 408 |
| `sites\mvking19.org\video__d54a0c20f3\events_0002.jsonl` | READ | 486.99 KB (498,681 bytes) | 320 |
| `sites\mvking19.org\video__e60c132c0c\events_0001.jsonl` | READ | 598.44 KB (612,804 bytes) | 387 |
| `sites\mvking19.org\video__e60c132c0c\events_0002.jsonl` | READ | 20.85 KB (21,351 bytes) | 14 |
| `sites\mvking19.org\video__f98506a309\events_0001.jsonl` | READ | 598.82 KB (613,194 bytes) | 363 |
| `sites\mvking19.org\video__f98506a309\events_0002.jsonl` | READ | 34.90 KB (35,733 bytes) | 22 |
| `sites\mvking19.org\video__fce89d115f\events_0001.jsonl` | READ | 600.32 KB (614,732 bytes) | 363 |
| `sites\mvking19.org\video__fce89d115f\events_0002.jsonl` | READ | 58.16 KB (59,552 bytes) | 31 |


## 자동 이슈 인덱스 (V29)

- 감지 이슈: 421개\n- 원본 JSONL 파일 인덱스: 29개\n- 이슈 상세: `analysis/issues/issues.jsonl`\n- 파일 지문: `analysis/issues/file_inventory.json`\n- 이슈는 조사 시작점을 제공하며, 원인 확정이나 원본 이벤트 대체 자료가 아닙니다.\n

## V23 실제 재생 영상 추적 및 다운로드 가능성 진단

실제 다운로드 및 파일 무결성 검증을 수행하지 않았다면 다운로드 성공으로 단정하지 않습니다.

- 확인된 외부 사이트: 1개\n- 탭(Page 객체): 1개\n- 고유 HTTP 페이지 URL: 1개\n- 브라우저 내부 페이지: 0개\n- 알려진 플레이어 placeholder: 0개 (본 영상 후보에서 제외)\n- 플레이어 연결 미디어 후보: 5개\n- `player_source_trace.json`에서 blank 자산 이후 같은 플레이어/프레임의 실제 미디어 요청을 확인하세요.\n\n### STREAM_CANDIDATE_VALIDATION_REQUIRED — 히든페이스 (2024) - 본편 - 무비킹

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 여교수와 남제자 (2022) - 본편 - 무비킹

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 판사 이한영 (2026) - 제14회 260214 - 무비킹

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 판사 이한영 (2026) - 제09회 260130 - 무비킹

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 판사 이한영 (2026) - 제12회 260207 - 무비킹

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

## V23 썸네일 및 광고/탭 분석

- 썸네일/이미지/트랙 참조: 573개
- 플레이어 내부 광고/스킵/소스 전환 후보: 0개
- 탭/광고 흐름 이벤트: 55개
- 주의: 이미지 요청 관측은 이미지 바이트 저장 완료를 뜻하지 않으며, VTT cue 및 sprite 좌표 파싱 여부는 개별 증거로 확인해야 합니다.


## V50 사이트별 영화·드라마 수집 현황

영화와 드라마를 분리하고, 관찰·정보 확보·다운로드 가능성·실제 다운로드를 구분합니다.

- **MIMITV**: 페이지 이벤트 0, 플레이어 0, 미디어 후보 0, 회차 링크 후보 0
  - 영화: `NO_EVIDENCE_IN_SESSION` / 드라마: `NO_EVIDENCE_IN_SESSION` / 다운로드: `NOT_TESTED_BY_ANALYZER`
- **COKCOKTV**: 페이지 이벤트 0, 플레이어 0, 미디어 후보 0, 회차 링크 후보 0
  - 영화: `NO_EVIDENCE_IN_SESSION` / 드라마: `NO_EVIDENCE_IN_SESSION` / 다운로드: `NOT_TESTED_BY_ANALYZER`
- **MVKING**: 페이지 이벤트 47, 플레이어 273, 미디어 후보 5, 회차 링크 후보 0
  - 영화: `MEDIA_EVIDENCE_FOUND_REQUIRES_TITLE_TYPE_CONFIRMATION` / 드라마: `NO_EVIDENCE_IN_SESSION` / 다운로드: `NOT_TESTED_BY_ANALYZER`
- **TVMON**: 페이지 이벤트 0, 플레이어 0, 미디어 후보 0, 회차 링크 후보 0
  - 영화: `NO_EVIDENCE_IN_SESSION` / 드라마: `NO_EVIDENCE_IN_SESSION` / 다운로드: `NOT_TESTED_BY_ANALYZER`
- **AV19**: 페이지 이벤트 0, 플레이어 0, 미디어 후보 0, 회차 링크 후보 0
  - 영화: `NO_EVIDENCE_IN_SESSION` / 드라마: `NO_EVIDENCE_IN_SESSION` / 다운로드: `NOT_TESTED_BY_ANALYZER`
