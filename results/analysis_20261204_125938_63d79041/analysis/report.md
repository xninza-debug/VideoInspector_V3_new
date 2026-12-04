# VideoInspector V3 분석 보고서

- 이벤트: 6826
- 사이트: 2
- 페이지/탭: 1
- 프레임: 9
- Player: 5
- 관측 리소스 인벤토리: 2125
- 리소스 유형: {'TEXT_RESOURCE': 56, 'STYLE': 224, 'SCRIPT': 283, 'IMAGE': 723, 'FONT': 755, 'UNKNOWN': 38, 'MEDIA_MANIFEST': 5, 'MEDIA_SEGMENT': 41}
- 미디어 후보 요청: 46
- 응답 단독 미디어 후보: 0
- 실패 요청: 7
- 수집 품질: GOOD
- Manifest 분석: {'manifest_count': 5, 'parsed_manifest_count': 5, 'player_linked_manifest_count': 5, 'media_mime_supported_resource_count': 41, 'non_media_resource_count': 63, 'byte_signature_verified_count': 0, 'note': 'V16 records browser-observed response metadata; it does not capture media segment bodies or claim byte-signature verification.'}
- 감사 경고: ['TRANSIENT_PLAYER_NAVIGATION_SKIPS']
- PlayerObserver hard errors: 0
- Navigation-skip events: 2

## 사이트

- `mvking19.org`
- `tvroom51.org`

## 미디어 요청 상위 후보

- `MEDIA_MANIFEST` `200` `https://player.pongping.top/stream/m3u8/eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjM1NjkyMiwiZXhwIjoxNzk2MzU3MjIyLCJpZCI6MTgyNjI2LCJwYXRoIjoiL3ZpZGVvcy8yMDI0MTEvMTUvODI3ZTQ3OGMtNTMzOS00YmExLThkMDItODRkNTJlMDFmODVmL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.8MYif65dU7o9tzXta-b6Xvq_q9pENK31I0lszBzW4vM` — PROBABLE / file_name=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjM1NjkyMiwiZXhwIjoxNzk2MzU3MjIyLCJpZCI6MTgyNjI2LCJwYXRoIjoiL3ZpZGVvcy8yMDI0MTEvMTUvODI3ZTQ3OGMtNTMzOS00YmExLThkMDItODRkNTJlMDFmODVmL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.8MYif65dU7o9tzXta-b6Xvq_q9pENK31I0lszBzW4vM / size=UNKNOWN / page_title=베테랑2 (2024) - 본편 - 티비룸 / page_site=tvroom51.org / source_host=player.pongping.top / player_context_duration=118:18 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-488204b2838ef65c
- `MEDIA_MANIFEST` `200` `https://player.pongping.top/stream/m3u8/eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjM1Njk1NCwiZXhwIjoxNzk2MzU3MjU0LCJpZCI6MTY1MjA4LCJwYXRoIjoiL3ZpZGVvcy8yMDI0MDgvMjYvZTA4YTc2ZmUtNmUwMi00ZDhmLWFmZjYtZTU5MDdlMGMyZmFkL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.R5B91a0-ovN5icgh91Vlo9dOdLfLoERMeaPCWo_hP0I` — PROBABLE / file_name=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjM1Njk1NCwiZXhwIjoxNzk2MzU3MjU0LCJpZCI6MTY1MjA4LCJwYXRoIjoiL3ZpZGVvcy8yMDI0MDgvMjYvZTA4YTc2ZmUtNmUwMi00ZDhmLWFmZjYtZTU5MDdlMGMyZmFkL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.R5B91a0-ovN5icgh91Vlo9dOdLfLoERMeaPCWo_hP0I / size=UNKNOWN / page_title=탈주 (2024) - 본편 - 무비킹 / page_site=mvking19.org / source_host=player.pongping.top / player_context_duration=94:15 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-80c820f3eb6f3e81
- `MEDIA_MANIFEST` `200` `https://player.pongping.top/stream/m3u8/eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjM1Njk3NiwiZXhwIjoxNzk2MzU3Mjc2LCJpZCI6MTIzMzc2LCJwYXRoIjoiL3ZpZGVvcy8yMDIzMTAvMjUvNjUzOGU5NzFiYWI1ZGUwOTZkYTJkNTI2LzlkMGdmZC9pbmRleC5tM3U4IiwiaXAiOiIxLjIzOS4yNDQuMTQ0IiwidWEiOiJDaHJvbWUoMTYwLjAuMC4wKSJ9.ZJfSdIKCHlgz2QDxrSvOFirjKY9QhvXn4ywB6EAXI9A` — PROBABLE / file_name=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjM1Njk3NiwiZXhwIjoxNzk2MzU3Mjc2LCJpZCI6MTIzMzc2LCJwYXRoIjoiL3ZpZGVvcy8yMDIzMTAvMjUvNjUzOGU5NzFiYWI1ZGUwOTZkYTJkNTI2LzlkMGdmZC9pbmRleC5tM3U4IiwiaXAiOiIxLjIzOS4yNDQuMTQ0IiwidWEiOiJDaHJvbWUoMTYwLjAuMC4wKSJ9.ZJfSdIKCHlgz2QDxrSvOFirjKY9QhvXn4ywB6EAXI9A / size=UNKNOWN / page_title=최악의 악 (2023) - 최종회 - 무비킹 / page_site=mvking19.org / source_host=player.pongping.top / player_context_duration=65:53 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-d17b525e88ee1da2
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202310/25/6538e971bab5de096da2d526/9d0gfd/index0.ts` — PROBABLE / file_name=index0.ts / size=UNKNOWN / page_title=최악의 악 (2023) - 최종회 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=65:53 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=DIRECT_CANDIDATE / player=player-d17b525e88ee1da2
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202310/25/6538e971bab5de096da2d526/9d0gfd/index1.ts` — PROBABLE / file_name=index1.ts / size=UNKNOWN / page_title=최악의 악 (2023) - 최종회 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=65:53 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=DIRECT_CANDIDATE / player=player-d17b525e88ee1da2
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202310/25/6538e971bab5de096da2d526/9d0gfd/index2.ts` — PROBABLE / file_name=index2.ts / size=UNKNOWN / page_title=최악의 악 (2023) - 최종회 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=65:53 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=DIRECT_CANDIDATE / player=player-d17b525e88ee1da2
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202310/25/6538e971bab5de096da2d526/9d0gfd/index3.ts` — PROBABLE / file_name=index3.ts / size=UNKNOWN / page_title=최악의 악 (2023) - 최종회 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=65:53 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=DIRECT_CANDIDATE / player=player-d17b525e88ee1da2
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202310/25/6538e971bab5de096da2d526/9d0gfd/index4.ts` — PROBABLE / file_name=index4.ts / size=UNKNOWN / page_title=최악의 악 (2023) - 최종회 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=65:53 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=DIRECT_CANDIDATE / player=player-d17b525e88ee1da2
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202310/25/6538e971bab5de096da2d526/9d0gfd/index5.ts` — PROBABLE / file_name=index5.ts / size=UNKNOWN / page_title=최악의 악 (2023) - 최종회 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=65:53 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=DIRECT_CANDIDATE / player=player-d17b525e88ee1da2
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202310/25/6538e971bab5de096da2d526/9d0gfd/index6.ts` — PROBABLE / file_name=index6.ts / size=UNKNOWN / page_title=최악의 악 (2023) - 최종회 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=65:53 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=DIRECT_CANDIDATE / player=player-d17b525e88ee1da2
- `MEDIA_MANIFEST` `200` `https://player.pongping.top/stream/m3u8/eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjM1Njk4MSwiZXhwIjoxNzk2MzU3MjgxLCJpZCI6MjQ1NDM3LCJwYXRoIjoiL3ZpZGVvcy8yMDI1MDcvMTMvNTAyNGQxZjktYWQxMS00MTgwLWFhYjItNzk2NTE0MjFhMGRmL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.-A8nYjgUx7yLkE8y0LxL_BNaKt5SSmm0vnqUaw6hMFY` — PROBABLE / file_name=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjM1Njk4MSwiZXhwIjoxNzk2MzU3MjgxLCJpZCI6MjQ1NDM3LCJwYXRoIjoiL3ZpZGVvcy8yMDI1MDcvMTMvNTAyNGQxZjktYWQxMS00MTgwLWFhYjItNzk2NTE0MjFhMGRmL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.-A8nYjgUx7yLkE8y0LxL_BNaKt5SSmm0vnqUaw6hMFY / size=UNKNOWN / page_title=최악의 악 (2023) - 제02회 - 무비킹 / page_site=mvking19.org / source_host=player.pongping.top / player_context_duration=52:21 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-5e8ba50b40729acf
- `MEDIA_MANIFEST` `200` `https://player.pongping.top/stream/m3u8/eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjM1Njk5MywiZXhwIjoxNzk2MzU3MjkzLCJpZCI6MTIxODMxLCJwYXRoIjoiL3ZpZGVvcy8yMDIzMTAvMTgvNjUyZmIwZmQ1MDg1YTAwOTVhNGRhYWFjL2dhY2c5Zi9pbmRleC5tM3U4IiwiaXAiOiIxLjIzOS4yNDQuMTQ0IiwidWEiOiJDaHJvbWUoMTYwLjAuMC4wKSJ9.uolHCjcKnRNj7-erkt48q6sP3ytuQv_8JqeyhKLX-pE` — PROBABLE / file_name=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjM1Njk5MywiZXhwIjoxNzk2MzU3MjkzLCJpZCI6MTIxODMxLCJwYXRoIjoiL3ZpZGVvcy8yMDIzMTAvMTgvNjUyZmIwZmQ1MDg1YTAwOTVhNGRhYWFjL2dhY2c5Zi9pbmRleC5tM3U4IiwiaXAiOiIxLjIzOS4yNDQuMTQ0IiwidWEiOiJDaHJvbWUoMTYwLjAuMC4wKSJ9.uolHCjcKnRNj7-erkt48q6sP3ytuQv_8JqeyhKLX-pE / size=UNKNOWN / page_title=최악의 악 (2023) - 제08회 - 무비킹 / page_site=mvking19.org / source_host=player.pongping.top / player_context_duration=59:42 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-0a64e267e8c60b8a
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202310/18/652fb0fd5085a0095a4daaac/gacg9f/index0.ts` — PROBABLE / file_name=index0.ts / size=UNKNOWN / page_title=최악의 악 (2023) - 제08회 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=59:42 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=DIRECT_CANDIDATE / player=player-0a64e267e8c60b8a
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202310/18/652fb0fd5085a0095a4daaac/gacg9f/index1.ts` — PROBABLE / file_name=index1.ts / size=UNKNOWN / page_title=최악의 악 (2023) - 제08회 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=59:42 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=DIRECT_CANDIDATE / player=player-0a64e267e8c60b8a
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202310/18/652fb0fd5085a0095a4daaac/gacg9f/index2.ts` — PROBABLE / file_name=index2.ts / size=UNKNOWN / page_title=최악의 악 (2023) - 제08회 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=59:42 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=DIRECT_CANDIDATE / player=player-0a64e267e8c60b8a
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202310/18/652fb0fd5085a0095a4daaac/gacg9f/index3.ts` — PROBABLE / file_name=index3.ts / size=UNKNOWN / page_title=최악의 악 (2023) - 제08회 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=59:42 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=DIRECT_CANDIDATE / player=player-0a64e267e8c60b8a
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202310/18/652fb0fd5085a0095a4daaac/gacg9f/index4.ts` — PROBABLE / file_name=index4.ts / size=UNKNOWN / page_title=최악의 악 (2023) - 제08회 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=59:42 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=DIRECT_CANDIDATE / player=player-0a64e267e8c60b8a
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202310/18/652fb0fd5085a0095a4daaac/gacg9f/index92.ts` — PROBABLE / file_name=index92.ts / size=UNKNOWN / page_title=최악의 악 (2023) - 제08회 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=59:42 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=DIRECT_CANDIDATE / player=player-0a64e267e8c60b8a
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202310/18/652fb0fd5085a0095a4daaac/gacg9f/index93.ts` — PROBABLE / file_name=index93.ts / size=UNKNOWN / page_title=최악의 악 (2023) - 제08회 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=59:42 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=DIRECT_CANDIDATE / player=player-0a64e267e8c60b8a
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202310/18/652fb0fd5085a0095a4daaac/gacg9f/index94.ts` — PROBABLE / file_name=index94.ts / size=UNKNOWN / page_title=최악의 악 (2023) - 제08회 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=59:42 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=DIRECT_CANDIDATE / player=player-0a64e267e8c60b8a
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202310/18/652fb0fd5085a0095a4daaac/gacg9f/index95.ts` — PROBABLE / file_name=index95.ts / size=UNKNOWN / page_title=최악의 악 (2023) - 제08회 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=59:42 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=DIRECT_CANDIDATE / player=player-0a64e267e8c60b8a
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202310/18/652fb0fd5085a0095a4daaac/gacg9f/index96.ts` — PROBABLE / file_name=index96.ts / size=UNKNOWN / page_title=최악의 악 (2023) - 제08회 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=59:42 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=DIRECT_CANDIDATE / player=player-0a64e267e8c60b8a
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202310/18/652fb0fd5085a0095a4daaac/gacg9f/index97.ts` — PROBABLE / file_name=index97.ts / size=UNKNOWN / page_title=최악의 악 (2023) - 제08회 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=59:42 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=DIRECT_CANDIDATE / player=player-0a64e267e8c60b8a
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202310/18/652fb0fd5085a0095a4daaac/gacg9f/index98.ts` — PROBABLE / file_name=index98.ts / size=UNKNOWN / page_title=최악의 악 (2023) - 제08회 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=59:42 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=DIRECT_CANDIDATE / player=player-0a64e267e8c60b8a
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202310/18/652fb0fd5085a0095a4daaac/gacg9f/index99.ts` — PROBABLE / file_name=index99.ts / size=UNKNOWN / page_title=최악의 악 (2023) - 제08회 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=59:42 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=DIRECT_CANDIDATE / player=player-0a64e267e8c60b8a
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202310/18/652fb0fd5085a0095a4daaac/gacg9f/index100.ts` — PROBABLE / file_name=index100.ts / size=UNKNOWN / page_title=최악의 악 (2023) - 제08회 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=59:42 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=DIRECT_CANDIDATE / player=player-0a64e267e8c60b8a
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202310/18/652fb0fd5085a0095a4daaac/gacg9f/index294.ts` — PROBABLE / file_name=index294.ts / size=UNKNOWN / page_title=최악의 악 (2023) - 제08회 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=59:42 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=DIRECT_CANDIDATE / player=player-0a64e267e8c60b8a
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202310/18/652fb0fd5085a0095a4daaac/gacg9f/index295.ts` — PROBABLE / file_name=index295.ts / size=UNKNOWN / page_title=최악의 악 (2023) - 제08회 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=59:42 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=DIRECT_CANDIDATE / player=player-0a64e267e8c60b8a
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202310/18/652fb0fd5085a0095a4daaac/gacg9f/index296.ts` — PROBABLE / file_name=index296.ts / size=UNKNOWN / page_title=최악의 악 (2023) - 제08회 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=59:42 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=DIRECT_CANDIDATE / player=player-0a64e267e8c60b8a
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202310/18/652fb0fd5085a0095a4daaac/gacg9f/index297.ts` — PROBABLE / file_name=index297.ts / size=UNKNOWN / page_title=최악의 악 (2023) - 제08회 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=59:42 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=DIRECT_CANDIDATE / player=player-0a64e267e8c60b8a
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202310/18/652fb0fd5085a0095a4daaac/gacg9f/index298.ts` — PROBABLE / file_name=index298.ts / size=UNKNOWN / page_title=최악의 악 (2023) - 제08회 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=59:42 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=DIRECT_CANDIDATE / player=player-0a64e267e8c60b8a
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202310/18/652fb0fd5085a0095a4daaac/gacg9f/index299.ts` — PROBABLE / file_name=index299.ts / size=UNKNOWN / page_title=최악의 악 (2023) - 제08회 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=59:42 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=DIRECT_CANDIDATE / player=player-0a64e267e8c60b8a
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202310/18/652fb0fd5085a0095a4daaac/gacg9f/index300.ts` — PROBABLE / file_name=index300.ts / size=UNKNOWN / page_title=최악의 악 (2023) - 제08회 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=59:42 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=DIRECT_CANDIDATE / player=player-0a64e267e8c60b8a
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202310/18/652fb0fd5085a0095a4daaac/gacg9f/index301.ts` — PROBABLE / file_name=index301.ts / size=UNKNOWN / page_title=최악의 악 (2023) - 제08회 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=59:42 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=DIRECT_CANDIDATE / player=player-0a64e267e8c60b8a
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202310/18/652fb0fd5085a0095a4daaac/gacg9f/index302.ts` — PROBABLE / file_name=index302.ts / size=UNKNOWN / page_title=최악의 악 (2023) - 제08회 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=59:42 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=DIRECT_CANDIDATE / player=player-0a64e267e8c60b8a
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202310/18/652fb0fd5085a0095a4daaac/gacg9f/index303.ts` — PROBABLE / file_name=index303.ts / size=UNKNOWN / page_title=최악의 악 (2023) - 제08회 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=59:42 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=DIRECT_CANDIDATE / player=player-0a64e267e8c60b8a
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202310/18/652fb0fd5085a0095a4daaac/gacg9f/index304.ts` — PROBABLE / file_name=index304.ts / size=UNKNOWN / page_title=최악의 악 (2023) - 제08회 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=59:42 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=DIRECT_CANDIDATE / player=player-0a64e267e8c60b8a
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202310/18/652fb0fd5085a0095a4daaac/gacg9f/index591.ts` — PROBABLE / file_name=index591.ts / size=UNKNOWN / page_title=최악의 악 (2023) - 제08회 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=59:42 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=DIRECT_CANDIDATE / player=player-0a64e267e8c60b8a
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202310/18/652fb0fd5085a0095a4daaac/gacg9f/index592.ts` — PROBABLE / file_name=index592.ts / size=UNKNOWN / page_title=최악의 악 (2023) - 제08회 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=59:42 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=DIRECT_CANDIDATE / player=player-0a64e267e8c60b8a
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202310/18/652fb0fd5085a0095a4daaac/gacg9f/index593.ts` — PROBABLE / file_name=index593.ts / size=UNKNOWN / page_title=최악의 악 (2023) - 제08회 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=59:42 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=DIRECT_CANDIDATE / player=player-0a64e267e8c60b8a
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202310/18/652fb0fd5085a0095a4daaac/gacg9f/index594.ts` — PROBABLE / file_name=index594.ts / size=UNKNOWN / page_title=최악의 악 (2023) - 제08회 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=59:42 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=DIRECT_CANDIDATE / player=player-0a64e267e8c60b8a
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202310/18/652fb0fd5085a0095a4daaac/gacg9f/index595.ts` — PROBABLE / file_name=index595.ts / size=UNKNOWN / page_title=최악의 악 (2023) - 제08회 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=59:42 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=DIRECT_CANDIDATE / player=player-0a64e267e8c60b8a
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202310/18/652fb0fd5085a0095a4daaac/gacg9f/index596.ts` — PROBABLE / file_name=index596.ts / size=UNKNOWN / page_title=최악의 악 (2023) - 제08회 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=59:42 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=DIRECT_CANDIDATE / player=player-0a64e267e8c60b8a
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202310/18/652fb0fd5085a0095a4daaac/gacg9f/index597.ts` — PROBABLE / file_name=index597.ts / size=UNKNOWN / page_title=최악의 악 (2023) - 제08회 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=59:42 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=DIRECT_CANDIDATE / player=player-0a64e267e8c60b8a
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202310/18/652fb0fd5085a0095a4daaac/gacg9f/index598.ts` — PROBABLE / file_name=index598.ts / size=UNKNOWN / page_title=최악의 악 (2023) - 제08회 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=59:42 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=DIRECT_CANDIDATE / player=player-0a64e267e8c60b8a
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202310/18/652fb0fd5085a0095a4daaac/gacg9f/index599.ts` — PROBABLE / file_name=index599.ts / size=UNKNOWN / page_title=최악의 악 (2023) - 제08회 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=59:42 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=DIRECT_CANDIDATE / player=player-0a64e267e8c60b8a

## Player

- `player-488204b2838ef65c` frame=frame-000005 src=`blob:https://player-v2.pongping.top/e0a1d7e9-766f-4e5c-8375-cb4c4cee7903` duration=7098.467023999926 currentTime=6072.128844 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['DPlayer', 'Hls.js']
- `player-80c820f3eb6f3e81` frame=frame-000006 src=`blob:https://player-v2.pongping.top/3860bbdc-9d57-4a0d-a011-a89148def777` duration=5655.320000000007 currentTime=844.875656 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['DPlayer', 'Hls.js']
- `player-d17b525e88ee1da2` frame=frame-000007 src=`blob:https://player-v2.pongping.top/e650897a-f0b9-4ad1-8265-22589513006e` duration=3953.6161059999986 currentTime=0 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['DPlayer', 'Hls.js']
- `player-5e8ba50b40729acf` frame=frame-000008 src=`blob:https://player-v2.pongping.top/c97270b3-0ed3-4b16-bd57-430df4fd9fa5` duration=3141.972449999998 currentTime=2060.73471 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['DPlayer', 'Hls.js']
- `player-0a64e267e8c60b8a` frame=frame-000009 src=`blob:https://player-v2.pongping.top/f07607d2-9c47-4b79-82d3-8a5455d0d1ab` duration=3582.620467000001 currentTime=2371.191844 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['DPlayer', 'Hls.js']

## 팝업/새 페이지 관계

- 없음

## 패턴

- 반복 URL: 200
- 연속 번호 후보: 356
- MIME 종류: 13

## 수집 감사

- request=2125 response=2119
- request without response=6
- response without request=0
- request states={'FINISHED': 2117, 'FAILED': 7, 'RESPONSE_RECEIVED_NO_FINISH_EVENT': 1}
- sequence gaps=0
- parse errors=0
- PlayerObserver hard errors=0
- navigation skips=2


## 분석 범위 및 완료 상태

- 전체 상태: **REVIEW_REQUIRED**
- 원본 JSONL: 29/29개 읽음
- 파싱 이벤트: 6,826개
- 원본 파일 용량: 11.85 MB (12,424,887 bytes)
- JSON 파싱 오류: 0개
- Sequence 누락/중복/공백: 0 / 0 / 0

### 분석 항목별 상태

- **COMPLETE** — 원본 JSONL 파일 읽기: {"files_found": 29, "files_read": 29, "events_parsed": 6826, "bytes_read_from_files": 12424887, "line_count_including_blank": 6826}
- **COMPLETE** — JSON 파싱: {"errors": 0}
- **COMPLETE** — 이벤트 순서/중복 검증: {"sequence_gaps": 0, "duplicate_sequence_values": 0, "events_without_sequence": 0}
- **PARTIAL** — 네트워크 요청·응답 상관관계: {"requests": 2125, "responses": 2119}
- **COMPLETE** — 플레이어 및 Manifest 분석: {"players": 5, "manifest_count": 5, "parsed_manifests": 5}
- **NOT_PERFORMED** — 실제 파일 바이트/무결성 검증: {"reason": "V19/V20 관찰 데이터에는 미디어 세그먼트 본문 및 완성 파일 바이트 검증이 포함되지 않음"}
- **NOT_PERFORMED** — 실제 다운로드 실행: {"reason": "분석 단계에서는 다운로드 실행 여부를 검증하지 않음"}

### 실제 영상/미디어 파일 정보

| 구분 | 파일명 | URL 경로 | 크기 | MIME | 코덱 | 해상도 | HTTP | 플레이어 | 후보 판정 | 실제 다운로드 테스트 |
|---|---|---|---:|---|---|---|---:|---|---|---|
| MEDIA_MANIFEST | eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjM1NjkyMiwiZXhwIjoxNzk2MzU3MjIyLCJpZCI6MTgyNjI2LCJwYXRoIjoiL3ZpZGVvcy8yMDI0MTEvMTUvODI3ZTQ3OGMtNTMzOS00YmExLThkMDItODRkNTJlMDFmODVmL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.8MYif65dU7o9tzXta-b6Xvq_q9pENK31I0lszBzW4vM | /stream/m3u8/eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjM1NjkyMiwiZXhwIjoxNzk2MzU3MjIyLCJpZCI6MTgyNjI2LCJwYXRoIjoiL3ZpZGVvcy8yMDI0MTEvMTUvODI3ZTQ3OGMtNTMzOS00YmExLThkMDItODRkNTJlMDFmODVmL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.8MYif65dU7o9tzXta-b6Xvq_q9pENK31I0lszBzW4vM | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-488204b2838ef65c | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjM1Njk1NCwiZXhwIjoxNzk2MzU3MjU0LCJpZCI6MTY1MjA4LCJwYXRoIjoiL3ZpZGVvcy8yMDI0MDgvMjYvZTA4YTc2ZmUtNmUwMi00ZDhmLWFmZjYtZTU5MDdlMGMyZmFkL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.R5B91a0-ovN5icgh91Vlo9dOdLfLoERMeaPCWo_hP0I | /stream/m3u8/eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjM1Njk1NCwiZXhwIjoxNzk2MzU3MjU0LCJpZCI6MTY1MjA4LCJwYXRoIjoiL3ZpZGVvcy8yMDI0MDgvMjYvZTA4YTc2ZmUtNmUwMi00ZDhmLWFmZjYtZTU5MDdlMGMyZmFkL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.R5B91a0-ovN5icgh91Vlo9dOdLfLoERMeaPCWo_hP0I | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-80c820f3eb6f3e81 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjM1Njk3NiwiZXhwIjoxNzk2MzU3Mjc2LCJpZCI6MTIzMzc2LCJwYXRoIjoiL3ZpZGVvcy8yMDIzMTAvMjUvNjUzOGU5NzFiYWI1ZGUwOTZkYTJkNTI2LzlkMGdmZC9pbmRleC5tM3U4IiwiaXAiOiIxLjIzOS4yNDQuMTQ0IiwidWEiOiJDaHJvbWUoMTYwLjAuMC4wKSJ9.ZJfSdIKCHlgz2QDxrSvOFirjKY9QhvXn4ywB6EAXI9A | /stream/m3u8/eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjM1Njk3NiwiZXhwIjoxNzk2MzU3Mjc2LCJpZCI6MTIzMzc2LCJwYXRoIjoiL3ZpZGVvcy8yMDIzMTAvMjUvNjUzOGU5NzFiYWI1ZGUwOTZkYTJkNTI2LzlkMGdmZC9pbmRleC5tM3U4IiwiaXAiOiIxLjIzOS4yNDQuMTQ0IiwidWEiOiJDaHJvbWUoMTYwLjAuMC4wKSJ9.ZJfSdIKCHlgz2QDxrSvOFirjKY9QhvXn4ywB6EAXI9A | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-d17b525e88ee1da2 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | index0.ts | /videos/202310/25/6538e971bab5de096da2d526/9d0gfd/index0.ts | UNKNOWN | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-d17b525e88ee1da2 | DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | index1.ts | /videos/202310/25/6538e971bab5de096da2d526/9d0gfd/index1.ts | UNKNOWN | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-d17b525e88ee1da2 | DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | index2.ts | /videos/202310/25/6538e971bab5de096da2d526/9d0gfd/index2.ts | UNKNOWN | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-d17b525e88ee1da2 | DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | index3.ts | /videos/202310/25/6538e971bab5de096da2d526/9d0gfd/index3.ts | UNKNOWN | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-d17b525e88ee1da2 | DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | index4.ts | /videos/202310/25/6538e971bab5de096da2d526/9d0gfd/index4.ts | UNKNOWN | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-d17b525e88ee1da2 | DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | index5.ts | /videos/202310/25/6538e971bab5de096da2d526/9d0gfd/index5.ts | UNKNOWN | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-d17b525e88ee1da2 | DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | index6.ts | /videos/202310/25/6538e971bab5de096da2d526/9d0gfd/index6.ts | UNKNOWN | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-d17b525e88ee1da2 | DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjM1Njk4MSwiZXhwIjoxNzk2MzU3MjgxLCJpZCI6MjQ1NDM3LCJwYXRoIjoiL3ZpZGVvcy8yMDI1MDcvMTMvNTAyNGQxZjktYWQxMS00MTgwLWFhYjItNzk2NTE0MjFhMGRmL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.-A8nYjgUx7yLkE8y0LxL_BNaKt5SSmm0vnqUaw6hMFY | /stream/m3u8/eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjM1Njk4MSwiZXhwIjoxNzk2MzU3MjgxLCJpZCI6MjQ1NDM3LCJwYXRoIjoiL3ZpZGVvcy8yMDI1MDcvMTMvNTAyNGQxZjktYWQxMS00MTgwLWFhYjItNzk2NTE0MjFhMGRmL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.-A8nYjgUx7yLkE8y0LxL_BNaKt5SSmm0vnqUaw6hMFY | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-5e8ba50b40729acf | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjM1Njk5MywiZXhwIjoxNzk2MzU3MjkzLCJpZCI6MTIxODMxLCJwYXRoIjoiL3ZpZGVvcy8yMDIzMTAvMTgvNjUyZmIwZmQ1MDg1YTAwOTVhNGRhYWFjL2dhY2c5Zi9pbmRleC5tM3U4IiwiaXAiOiIxLjIzOS4yNDQuMTQ0IiwidWEiOiJDaHJvbWUoMTYwLjAuMC4wKSJ9.uolHCjcKnRNj7-erkt48q6sP3ytuQv_8JqeyhKLX-pE | /stream/m3u8/eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjM1Njk5MywiZXhwIjoxNzk2MzU3MjkzLCJpZCI6MTIxODMxLCJwYXRoIjoiL3ZpZGVvcy8yMDIzMTAvMTgvNjUyZmIwZmQ1MDg1YTAwOTVhNGRhYWFjL2dhY2c5Zi9pbmRleC5tM3U4IiwiaXAiOiIxLjIzOS4yNDQuMTQ0IiwidWEiOiJDaHJvbWUoMTYwLjAuMC4wKSJ9.uolHCjcKnRNj7-erkt48q6sP3ytuQv_8JqeyhKLX-pE | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-0a64e267e8c60b8a | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | index0.ts | /videos/202310/18/652fb0fd5085a0095a4daaac/gacg9f/index0.ts | UNKNOWN | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-0a64e267e8c60b8a | DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | index1.ts | /videos/202310/18/652fb0fd5085a0095a4daaac/gacg9f/index1.ts | UNKNOWN | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-0a64e267e8c60b8a | DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | index2.ts | /videos/202310/18/652fb0fd5085a0095a4daaac/gacg9f/index2.ts | UNKNOWN | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-0a64e267e8c60b8a | DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | index3.ts | /videos/202310/18/652fb0fd5085a0095a4daaac/gacg9f/index3.ts | UNKNOWN | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-0a64e267e8c60b8a | DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | index4.ts | /videos/202310/18/652fb0fd5085a0095a4daaac/gacg9f/index4.ts | UNKNOWN | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-0a64e267e8c60b8a | DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | index92.ts | /videos/202310/18/652fb0fd5085a0095a4daaac/gacg9f/index92.ts | UNKNOWN | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-0a64e267e8c60b8a | DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | index93.ts | /videos/202310/18/652fb0fd5085a0095a4daaac/gacg9f/index93.ts | UNKNOWN | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-0a64e267e8c60b8a | DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | index94.ts | /videos/202310/18/652fb0fd5085a0095a4daaac/gacg9f/index94.ts | UNKNOWN | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-0a64e267e8c60b8a | DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | index95.ts | /videos/202310/18/652fb0fd5085a0095a4daaac/gacg9f/index95.ts | UNKNOWN | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-0a64e267e8c60b8a | DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | index96.ts | /videos/202310/18/652fb0fd5085a0095a4daaac/gacg9f/index96.ts | UNKNOWN | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-0a64e267e8c60b8a | DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | index97.ts | /videos/202310/18/652fb0fd5085a0095a4daaac/gacg9f/index97.ts | UNKNOWN | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-0a64e267e8c60b8a | DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | index98.ts | /videos/202310/18/652fb0fd5085a0095a4daaac/gacg9f/index98.ts | UNKNOWN | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-0a64e267e8c60b8a | DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | index99.ts | /videos/202310/18/652fb0fd5085a0095a4daaac/gacg9f/index99.ts | UNKNOWN | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-0a64e267e8c60b8a | DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | index100.ts | /videos/202310/18/652fb0fd5085a0095a4daaac/gacg9f/index100.ts | UNKNOWN | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-0a64e267e8c60b8a | DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | index294.ts | /videos/202310/18/652fb0fd5085a0095a4daaac/gacg9f/index294.ts | UNKNOWN | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-0a64e267e8c60b8a | DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | index295.ts | /videos/202310/18/652fb0fd5085a0095a4daaac/gacg9f/index295.ts | UNKNOWN | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-0a64e267e8c60b8a | DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | index296.ts | /videos/202310/18/652fb0fd5085a0095a4daaac/gacg9f/index296.ts | UNKNOWN | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-0a64e267e8c60b8a | DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | index297.ts | /videos/202310/18/652fb0fd5085a0095a4daaac/gacg9f/index297.ts | UNKNOWN | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-0a64e267e8c60b8a | DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | index298.ts | /videos/202310/18/652fb0fd5085a0095a4daaac/gacg9f/index298.ts | UNKNOWN | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-0a64e267e8c60b8a | DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | index299.ts | /videos/202310/18/652fb0fd5085a0095a4daaac/gacg9f/index299.ts | UNKNOWN | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-0a64e267e8c60b8a | DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | index300.ts | /videos/202310/18/652fb0fd5085a0095a4daaac/gacg9f/index300.ts | UNKNOWN | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-0a64e267e8c60b8a | DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | index301.ts | /videos/202310/18/652fb0fd5085a0095a4daaac/gacg9f/index301.ts | UNKNOWN | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-0a64e267e8c60b8a | DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | index302.ts | /videos/202310/18/652fb0fd5085a0095a4daaac/gacg9f/index302.ts | UNKNOWN | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-0a64e267e8c60b8a | DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | index303.ts | /videos/202310/18/652fb0fd5085a0095a4daaac/gacg9f/index303.ts | UNKNOWN | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-0a64e267e8c60b8a | DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | index304.ts | /videos/202310/18/652fb0fd5085a0095a4daaac/gacg9f/index304.ts | UNKNOWN | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-0a64e267e8c60b8a | DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | index591.ts | /videos/202310/18/652fb0fd5085a0095a4daaac/gacg9f/index591.ts | UNKNOWN | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-0a64e267e8c60b8a | DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | index592.ts | /videos/202310/18/652fb0fd5085a0095a4daaac/gacg9f/index592.ts | UNKNOWN | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-0a64e267e8c60b8a | DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | index593.ts | /videos/202310/18/652fb0fd5085a0095a4daaac/gacg9f/index593.ts | UNKNOWN | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-0a64e267e8c60b8a | DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | index594.ts | /videos/202310/18/652fb0fd5085a0095a4daaac/gacg9f/index594.ts | UNKNOWN | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-0a64e267e8c60b8a | DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | index595.ts | /videos/202310/18/652fb0fd5085a0095a4daaac/gacg9f/index595.ts | UNKNOWN | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-0a64e267e8c60b8a | DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | index596.ts | /videos/202310/18/652fb0fd5085a0095a4daaac/gacg9f/index596.ts | UNKNOWN | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-0a64e267e8c60b8a | DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | index597.ts | /videos/202310/18/652fb0fd5085a0095a4daaac/gacg9f/index597.ts | UNKNOWN | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-0a64e267e8c60b8a | DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | index598.ts | /videos/202310/18/652fb0fd5085a0095a4daaac/gacg9f/index598.ts | UNKNOWN | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-0a64e267e8c60b8a | DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | index599.ts | /videos/202310/18/652fb0fd5085a0095a4daaac/gacg9f/index599.ts | UNKNOWN | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-0a64e267e8c60b8a | DIRECT_CANDIDATE | NOT_PERFORMED |

### 오류 및 확인 필요 사항

- **MEDIUM / REQUEST_WITHOUT_RESPONSE**: 요청은 기록됐지만 응답이 연결되지 않음; 다음 확인: 실패 이벤트, 타임아웃, 탭 종료 및 수집 경계 이벤트 대조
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
- 미확인/부족: Manifest 선언 리소스 4677개 중 미관측 4572개; 응답 MIME은 바이트 서명 검증이 아님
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
| `events_0001.jsonl` | READ | 2.13 KB (2,180 bytes) | 9 |
| `sites\mvking19.org\root__ba8c6d76fd\events_0001.jsonl` | READ | 49.70 KB (50,895 bytes) | 20 |
| `sites\mvking19.org\video_-2024__bc5c271050\events_0001.jsonl` | READ | 557.33 KB (570,708 bytes) | 364 |
| `sites\mvking19.org\video_-2024__bc5c271050\events_0002.jsonl` | READ | 599.92 KB (614,323 bytes) | 87 |
| `sites\mvking19.org\video_-2024__bc5c271050\events_0003.jsonl` | READ | 174.65 KB (178,837 bytes) | 38 |
| `sites\mvking19.org\video_-_-2023_02__6693f2808b\events_0001.jsonl` | READ | 589.76 KB (603,915 bytes) | 377 |
| `sites\mvking19.org\video_-_-2023_02__6693f2808b\events_0002.jsonl` | READ | 382.27 KB (391,445 bytes) | 93 |
| `sites\mvking19.org\video_-_-2023_08__3fc049831d\events_0001.jsonl` | READ | 592.19 KB (606,403 bytes) | 375 |
| `sites\mvking19.org\video_-_-2023_08__3fc049831d\events_0002.jsonl` | READ | 589.69 KB (603,846 bytes) | 157 |
| `sites\mvking19.org\video_-_-2023_08__3fc049831d\events_0003.jsonl` | READ | 111.87 KB (114,553 bytes) | 36 |
| `sites\mvking19.org\video_-_-2023__28454a924b\events_0001.jsonl` | READ | 580.98 KB (594,921 bytes) | 369 |
| `sites\mvking19.org\video_-_-2023__28454a924b\events_0002.jsonl` | READ | 254.47 KB (260,575 bytes) | 42 |
| `sites\mvking19.org\video__050204cf1a\events_0001.jsonl` | READ | 600.08 KB (614,477 bytes) | 398 |
| `sites\mvking19.org\video__050204cf1a\events_0002.jsonl` | READ | 449.05 KB (459,823 bytes) | 321 |
| `sites\mvking19.org\video__60373da1ca\events_0001.jsonl` | READ | 567.13 KB (580,744 bytes) | 365 |
| `sites\mvking19.org\video__c467e7bd8c\events_0001.jsonl` | READ | 514.33 KB (526,677 bytes) | 341 |
| `sites\mvking19.org\video__d54a0c20f3\events_0001.jsonl` | READ | 599.92 KB (614,313 bytes) | 484 |
| `sites\mvking19.org\video__d54a0c20f3\events_0002.jsonl` | READ | 600.35 KB (614,760 bytes) | 421 |
| `sites\mvking19.org\video__d54a0c20f3\events_0003.jsonl` | READ | 60.16 KB (61,603 bytes) | 47 |
| `sites\mvking19.org\video__e60c132c0c\events_0001.jsonl` | READ | 491.49 KB (503,288 bytes) | 356 |
| `sites\mvking19.org\video__f93a1c7cf2\events_0001.jsonl` | READ | 510.58 KB (522,839 bytes) | 342 |
| `sites\tvroom51.org\root__c4423893a8\events_0001.jsonl` | READ | 584.77 KB (598,807 bytes) | 326 |
| `sites\tvroom51.org\root__c4423893a8\events_0002.jsonl` | READ | 91.57 KB (93,769 bytes) | 25 |
| `sites\tvroom51.org\video_2-2024__7c63924d17\events_0001.jsonl` | READ | 531.25 KB (543,995 bytes) | 333 |
| `sites\tvroom51.org\video_2-2024__7c63924d17\events_0002.jsonl` | READ | 598.17 KB (612,526 bytes) | 135 |
| `sites\tvroom51.org\video_2-2024__7c63924d17\events_0003.jsonl` | READ | 49.14 KB (50,317 bytes) | 15 |
| `sites\tvroom51.org\video__440722c554\events_0001.jsonl` | READ | 449.21 KB (459,990 bytes) | 301 |
| `sites\tvroom51.org\video__4d2f1e8794\events_0001.jsonl` | READ | 541.39 KB (554,387 bytes) | 347 |
| `sites\tvroom51.org\video__e24ed46b4d\events_0001.jsonl` | READ | 410.13 KB (419,971 bytes) | 302 |


## V23 실제 재생 영상 추적 및 다운로드 가능성 진단

실제 다운로드 및 파일 무결성 검증을 수행하지 않았다면 다운로드 성공으로 단정하지 않습니다.

- 확인된 외부 사이트: 2개\n- 탭(Page 객체): 1개\n- 고유 HTTP 페이지 URL: 1개\n- 브라우저 내부 페이지: 0개\n- 알려진 플레이어 placeholder: 0개 (본 영상 후보에서 제외)\n- 플레이어 연결 미디어 후보: 46개\n- `player_source_trace.json`에서 blank 자산 이후 같은 플레이어/프레임의 실제 미디어 요청을 확인하세요.\n\n### STREAM_CANDIDATE_VALIDATION_REQUIRED — 베테랑2 (2024) - 본편 - 티비룸

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 탈주 (2024) - 본편 - 무비킹

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 최악의 악 (2023) - 최종회 - 무비킹

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 최악의 악 (2023) - 최종회 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 최악의 악 (2023) - 최종회 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 최악의 악 (2023) - 최종회 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 최악의 악 (2023) - 최종회 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 최악의 악 (2023) - 최종회 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 최악의 악 (2023) - 최종회 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 최악의 악 (2023) - 최종회 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 최악의 악 (2023) - 제02회 - 무비킹

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 최악의 악 (2023) - 제08회 - 무비킹

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 최악의 악 (2023) - 제08회 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 최악의 악 (2023) - 제08회 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 최악의 악 (2023) - 제08회 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 최악의 악 (2023) - 제08회 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 최악의 악 (2023) - 제08회 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 최악의 악 (2023) - 제08회 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 최악의 악 (2023) - 제08회 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 최악의 악 (2023) - 제08회 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 최악의 악 (2023) - 제08회 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 최악의 악 (2023) - 제08회 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 최악의 악 (2023) - 제08회 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 최악의 악 (2023) - 제08회 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 최악의 악 (2023) - 제08회 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 최악의 악 (2023) - 제08회 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 최악의 악 (2023) - 제08회 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 최악의 악 (2023) - 제08회 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 최악의 악 (2023) - 제08회 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 최악의 악 (2023) - 제08회 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 최악의 악 (2023) - 제08회 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 최악의 악 (2023) - 제08회 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 최악의 악 (2023) - 제08회 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 최악의 악 (2023) - 제08회 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 최악의 악 (2023) - 제08회 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 최악의 악 (2023) - 제08회 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 최악의 악 (2023) - 제08회 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 최악의 악 (2023) - 제08회 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 최악의 악 (2023) - 제08회 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 최악의 악 (2023) - 제08회 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 최악의 악 (2023) - 제08회 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 최악의 악 (2023) - 제08회 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 최악의 악 (2023) - 제08회 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 최악의 악 (2023) - 제08회 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 최악의 악 (2023) - 제08회 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 최악의 악 (2023) - 제08회 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

## V23 썸네일 및 광고/탭 분석

- 썸네일/이미지/트랙 참조: 618개
- 플레이어 내부 광고/스킵/소스 전환 후보: 0개
- 탭/광고 흐름 이벤트: 87개
- 주의: 이미지 요청 관측은 이미지 바이트 저장 완료를 뜻하지 않으며, VTT cue 및 sprite 좌표 파싱 여부는 개별 증거로 확인해야 합니다.
