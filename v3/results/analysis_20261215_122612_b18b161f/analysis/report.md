# VideoInspector V3 분석 보고서

- 이벤트: 6409
- 사이트: 3
- 페이지/탭: 4
- 프레임: 14
- Player: 12
- 관측 리소스 인벤토리: 1703
- 리소스 유형: {'TEXT_RESOURCE': 44, 'SCRIPT': 261, 'STYLE': 157, 'IMAGE': 537, 'FONT': 615, 'MEDIA_MANIFEST': 8, 'UNKNOWN': 42, 'MEDIA_SEGMENT': 38, 'API_OR_JSON': 1}
- 미디어 후보 요청: 46
- 응답 단독 미디어 후보: 0
- 실패 요청: 5
- 수집 품질: REVIEW
- Manifest 분석: {'manifest_count': 8, 'parsed_manifest_count': 8, 'player_linked_manifest_count': 8, 'media_mime_supported_resource_count': 0, 'non_media_resource_count': 150, 'byte_signature_verified_count': 0, 'note': 'V16 records browser-observed response metadata; it does not capture media segment bodies or claim byte-signature verification.'}
- 감사 경고: ['REQUESTS_WITHOUT_TERMINAL_EVENT', 'TRANSIENT_PLAYER_NAVIGATION_SKIPS']
- PlayerObserver hard errors: 0
- Navigation-skip events: 17

## 사이트

- `cokcok33.com`
- `mvking19.org`
- `player-v2.pongping.top`

## 미디어 요청 상위 후보

- `MEDIA_MANIFEST` `200` `https://player.pongping.top/stream/m3u8/eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NzMwNTIyMiwiZXhwIjoxNzk3MzA1NTIyLCJpZCI6NDA0MzA4LCJwYXRoIjoiL3ZpZGVvcy8yMDI2MTEvMTUvMTE5ZTE4ZDYtOTkyYy00YWU3LThmYjktOTI3NjM0NjQ3ZjBlL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.wCZ0wuEVxJXTUrtQr-6a0IrLFuLoimUWh2Vcpye4FmI` — PROBABLE / file_name=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NzMwNTIyMiwiZXhwIjoxNzk3MzA1NTIyLCJpZCI6NDA0MzA4LCJwYXRoIjoiL3ZpZGVvcy8yMDI2MTEvMTUvMTE5ZTE4ZDYtOTkyYy00YWU3LThmYjktOTI3NjM0NjQ3ZjBlL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.wCZ0wuEVxJXTUrtQr-6a0IrLFuLoimUWh2Vcpye4FmI / size=UNKNOWN / page_title=휴머노이드 러브 (2025) - 본편 - 무비킹 / page_site=mvking19.org / source_host=player.pongping.top / player_context_duration=97:19 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-d56fbb40115cdb40
- `MEDIA_MANIFEST` `200` `https://player.pongping.top/stream/m3u8/eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NzMwNTI0NCwiZXhwIjoxNzk3MzA1NTQ0LCJpZCI6MjkwMywicGF0aCI6Ii92aWRlb3MvMjAyMzA3LzI4LzY0YzNiMDM0OTU3MzI4NzhlZWE4NDNlZS9iYjlnZmMvaW5kZXgubTN1OCIsImlwIjoiMS4yMzkuMjQ0LjE0NCIsInVhIjoiQ2hyb21lKDE2MC4wLjAuMCkifQ.WM_YtxKTYgDzPkZixwrgH6xlEc9q6Nk6OQTjZ-GDvSk` — PROBABLE / file_name=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NzMwNTI0NCwiZXhwIjoxNzk3MzA1NTQ0LCJpZCI6MjkwMywicGF0aCI6Ii92aWRlb3MvMjAyMzA3LzI4LzY0YzNiMDM0OTU3MzI4NzhlZWE4NDNlZS9iYjlnZmMvaW5kZXgubTN1OCIsImlwIjoiMS4yMzkuMjQ0LjE0NCIsInVhIjoiQ2hyb21lKDE2MC4wLjAuMCkifQ.WM_YtxKTYgDzPkZixwrgH6xlEc9q6Nk6OQTjZ-GDvSk / size=UNKNOWN / page_title=365일 (2020) - 본편 - 무비킹 / page_site=mvking19.org / source_host=player.pongping.top / player_context_duration=113:57 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-488204b2838ef65c
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202307/28/64c3b03495732878eea843ee/bb9gfc/indexBFe2dd508fAfEBFC.ts` — PROBABLE / file_name=indexBFe2dd508fAfEBFC.ts / size=UNKNOWN / page_title=365일 (2020) - 본편 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=113:57 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-488204b2838ef65c
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202307/28/64c3b03495732878eea843ee/bb9gfc/indexf5g3Gdg7E20b4CG2.ts` — PROBABLE / file_name=indexf5g3Gdg7E20b4CG2.ts / size=UNKNOWN / page_title=365일 (2020) - 본편 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=113:57 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-488204b2838ef65c
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202307/28/64c3b03495732878eea843ee/bb9gfc/index214f29EE8fba4cGG.ts` — PROBABLE / file_name=index214f29EE8fba4cGG.ts / size=UNKNOWN / page_title=365일 (2020) - 본편 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=113:57 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-488204b2838ef65c
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202307/28/64c3b03495732878eea843ee/bb9gfc/indexAe090C4dGFF5F659.ts` — PROBABLE / file_name=indexAe090C4dGFF5F659.ts / size=UNKNOWN / page_title=365일 (2020) - 본편 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=113:57 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-488204b2838ef65c
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202307/28/64c3b03495732878eea843ee/bb9gfc/indexC47fc94DA09490bG.ts` — PROBABLE / file_name=indexC47fc94DA09490bG.ts / size=UNKNOWN / page_title=365일 (2020) - 본편 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=113:57 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-488204b2838ef65c
- `MEDIA_MANIFEST` `200` `https://player.pongping.top/stream/m3u8/eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NzMwNTI0NiwiZXhwIjoxNzk3MzA1NTQ2LCJpZCI6MjkwMywicGF0aCI6Ii92aWRlb3MvMjAyMzA3LzI4LzY0YzNiMDM0OTU3MzI4NzhlZWE4NDNlZS9iYjlnZmMvaW5kZXgubTN1OCIsImlwIjoiMS4yMzkuMjQ0LjE0NCIsInVhIjoiQ2hyb21lKDE2MC4wLjAuMCkifQ.X5Iw3hBJtS7AX2ujfe98ifjS70Ccd4cVvcxeQT2tDSA` — PROBABLE / file_name=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NzMwNTI0NiwiZXhwIjoxNzk3MzA1NTQ2LCJpZCI6MjkwMywicGF0aCI6Ii92aWRlb3MvMjAyMzA3LzI4LzY0YzNiMDM0OTU3MzI4NzhlZWE4NDNlZS9iYjlnZmMvaW5kZXgubTN1OCIsImlwIjoiMS4yMzkuMjQ0LjE0NCIsInVhIjoiQ2hyb21lKDE2MC4wLjAuMCkifQ.X5Iw3hBJtS7AX2ujfe98ifjS70Ccd4cVvcxeQT2tDSA / size=UNKNOWN / page_title=UNKNOWN / page_site=player-v2.pongping.top / source_host=player.pongping.top / player_context_duration=113:57 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-83060fea7047991e
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202307/28/64c3b03495732878eea843ee/bb9gfc/indexBFe2dd508fAfEBFC.ts` — PROBABLE / file_name=indexBFe2dd508fAfEBFC.ts / size=UNKNOWN / page_title=UNKNOWN / page_site=player-v2.pongping.top / source_host=cdn-bm.pongping.top / player_context_duration=113:57 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-83060fea7047991e
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202307/28/64c3b03495732878eea843ee/bb9gfc/indexf5g3Gdg7E20b4CG2.ts` — PROBABLE / file_name=indexf5g3Gdg7E20b4CG2.ts / size=UNKNOWN / page_title=UNKNOWN / page_site=player-v2.pongping.top / source_host=cdn-bm.pongping.top / player_context_duration=113:57 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-83060fea7047991e
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202307/28/64c3b03495732878eea843ee/bb9gfc/index214f29EE8fba4cGG.ts` — PROBABLE / file_name=index214f29EE8fba4cGG.ts / size=UNKNOWN / page_title=UNKNOWN / page_site=player-v2.pongping.top / source_host=cdn-bm.pongping.top / player_context_duration=113:57 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-83060fea7047991e
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202307/28/64c3b03495732878eea843ee/bb9gfc/indexAe090C4dGFF5F659.ts` — PROBABLE / file_name=indexAe090C4dGFF5F659.ts / size=UNKNOWN / page_title=UNKNOWN / page_site=player-v2.pongping.top / source_host=cdn-bm.pongping.top / player_context_duration=113:57 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-83060fea7047991e
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202307/28/64c3b03495732878eea843ee/bb9gfc/indexC47fc94DA09490bG.ts` — PROBABLE / file_name=indexC47fc94DA09490bG.ts / size=UNKNOWN / page_title=UNKNOWN / page_site=player-v2.pongping.top / source_host=cdn-bm.pongping.top / player_context_duration=113:57 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-83060fea7047991e
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202307/28/64c3b03495732878eea843ee/bb9gfc/indexEGA450174603Ee4B.ts` — PROBABLE / file_name=indexEGA450174603Ee4B.ts / size=UNKNOWN / page_title=UNKNOWN / page_site=player-v2.pongping.top / source_host=cdn-bm.pongping.top / player_context_duration=113:57 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-83060fea7047991e
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202307/28/64c3b03495732878eea843ee/bb9gfc/indexB4E9A67DGBCd95FA.ts` — PROBABLE / file_name=indexB4E9A67DGBCd95FA.ts / size=UNKNOWN / page_title=UNKNOWN / page_site=player-v2.pongping.top / source_host=cdn-bm.pongping.top / player_context_duration=113:57 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-83060fea7047991e
- `MEDIA_SEGMENT` `None` `https://cdn-bm.pongping.top/videos/202307/28/64c3b03495732878eea843ee/bb9gfc/indexEGA450174603Ee4B.ts` — INFERRED / file_name=indexEGA450174603Ee4B.ts / size=UNKNOWN / page_title=365일 (2020) - 본편 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=113:57 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-488204b2838ef65c
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202307/28/64c3b03495732878eea843ee/bb9gfc/indexE3be8CEBdE156092.ts` — PROBABLE / file_name=indexE3be8CEBdE156092.ts / size=UNKNOWN / page_title=365일 (2020) - 본편 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=113:57 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-488204b2838ef65c
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202307/28/64c3b03495732878eea843ee/bb9gfc/index649F4E2bF8ceBcCc.ts` — PROBABLE / file_name=index649F4E2bF8ceBcCc.ts / size=UNKNOWN / page_title=365일 (2020) - 본편 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=113:57 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-488204b2838ef65c
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202307/28/64c3b03495732878eea843ee/bb9gfc/indexEDG504Da638G78ae.ts` — PROBABLE / file_name=indexEDG504Da638G78ae.ts / size=UNKNOWN / page_title=365일 (2020) - 본편 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=113:57 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-488204b2838ef65c
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202307/28/64c3b03495732878eea843ee/bb9gfc/indexGFCDCB39384FEG63.ts` — PROBABLE / file_name=indexGFCDCB39384FEG63.ts / size=UNKNOWN / page_title=365일 (2020) - 본편 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=113:57 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-488204b2838ef65c
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202307/28/64c3b03495732878eea843ee/bb9gfc/index8g13C4061169e6dB.ts` — PROBABLE / file_name=index8g13C4061169e6dB.ts / size=UNKNOWN / page_title=365일 (2020) - 본편 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=113:57 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-488204b2838ef65c
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202307/28/64c3b03495732878eea843ee/bb9gfc/indexcdECgeA3C2b2eDF3.ts` — PROBABLE / file_name=indexcdECgeA3C2b2eDF3.ts / size=UNKNOWN / page_title=365일 (2020) - 본편 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=113:57 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-488204b2838ef65c
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202307/28/64c3b03495732878eea843ee/bb9gfc/indexff37G20cEAg5eg1c.ts` — PROBABLE / file_name=indexff37G20cEAg5eg1c.ts / size=UNKNOWN / page_title=365일 (2020) - 본편 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=113:57 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-488204b2838ef65c
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202307/28/64c3b03495732878eea843ee/bb9gfc/index761Gea8A8A35a4D5.ts` — PROBABLE / file_name=index761Gea8A8A35a4D5.ts / size=UNKNOWN / page_title=365일 (2020) - 본편 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=113:57 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-488204b2838ef65c
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202307/28/64c3b03495732878eea843ee/bb9gfc/index7d580dB06e91d9D1.ts` — PROBABLE / file_name=index7d580dB06e91d9D1.ts / size=UNKNOWN / page_title=365일 (2020) - 본편 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=113:57 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-488204b2838ef65c
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202307/28/64c3b03495732878eea843ee/bb9gfc/index97CG7GA1CBaF4D60.ts` — PROBABLE / file_name=index97CG7GA1CBaF4D60.ts / size=UNKNOWN / page_title=365일 (2020) - 본편 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=113:57 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-488204b2838ef65c
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202307/28/64c3b03495732878eea843ee/bb9gfc/index34c5DACC3CE0FeBg.ts` — PROBABLE / file_name=index34c5DACC3CE0FeBg.ts / size=UNKNOWN / page_title=365일 (2020) - 본편 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=113:57 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-488204b2838ef65c
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202307/28/64c3b03495732878eea843ee/bb9gfc/indexfCGEggC8a3A977af.ts` — PROBABLE / file_name=indexfCGEggC8a3A977af.ts / size=UNKNOWN / page_title=365일 (2020) - 본편 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=113:57 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-488204b2838ef65c
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202307/28/64c3b03495732878eea843ee/bb9gfc/index0FFAeAa3EaE18eB4.ts` — PROBABLE / file_name=index0FFAeAa3EaE18eB4.ts / size=UNKNOWN / page_title=365일 (2020) - 본편 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=113:57 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-488204b2838ef65c
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202307/28/64c3b03495732878eea843ee/bb9gfc/index1fc06eadBDa8bf97.ts` — PROBABLE / file_name=index1fc06eadBDa8bf97.ts / size=UNKNOWN / page_title=365일 (2020) - 본편 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=113:57 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-488204b2838ef65c
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202307/28/64c3b03495732878eea843ee/bb9gfc/indexcbe5F8DB6ABCC5c4.ts` — PROBABLE / file_name=indexcbe5F8DB6ABCC5c4.ts / size=UNKNOWN / page_title=365일 (2020) - 본편 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=113:57 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-488204b2838ef65c
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202307/28/64c3b03495732878eea843ee/bb9gfc/index4ggcdg2Cc9GdEA70.ts` — PROBABLE / file_name=index4ggcdg2Cc9GdEA70.ts / size=UNKNOWN / page_title=365일 (2020) - 본편 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=113:57 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-488204b2838ef65c
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202307/28/64c3b03495732878eea843ee/bb9gfc/index65g7D5C1d5598910.ts` — PROBABLE / file_name=index65g7D5C1d5598910.ts / size=UNKNOWN / page_title=365일 (2020) - 본편 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=113:57 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-488204b2838ef65c
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202307/28/64c3b03495732878eea843ee/bb9gfc/index19C68C5efEAdGaEB.ts` — PROBABLE / file_name=index19C68C5efEAdGaEB.ts / size=UNKNOWN / page_title=365일 (2020) - 본편 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=113:57 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-488204b2838ef65c
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202307/28/64c3b03495732878eea843ee/bb9gfc/indexe2b4F4GDFBfd9C2c.ts` — PROBABLE / file_name=indexe2b4F4GDFBfd9C2c.ts / size=UNKNOWN / page_title=365일 (2020) - 본편 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=113:57 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-488204b2838ef65c
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202307/28/64c3b03495732878eea843ee/bb9gfc/indexA1fA8ea3AfA97fC0.ts` — PROBABLE / file_name=indexA1fA8ea3AfA97fC0.ts / size=UNKNOWN / page_title=365일 (2020) - 본편 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=113:57 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-488204b2838ef65c
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202307/28/64c3b03495732878eea843ee/bb9gfc/index28ff8cD442C6cgb4.ts` — PROBABLE / file_name=index28ff8cD442C6cgb4.ts / size=UNKNOWN / page_title=365일 (2020) - 본편 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=113:57 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-488204b2838ef65c
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202307/28/64c3b03495732878eea843ee/bb9gfc/index48BfEG86Ged65a1D.ts` — PROBABLE / file_name=index48BfEG86Ged65a1D.ts / size=UNKNOWN / page_title=365일 (2020) - 본편 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=113:57 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-488204b2838ef65c
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202307/28/64c3b03495732878eea843ee/bb9gfc/indexEca82F6922ba180E.ts` — PROBABLE / file_name=indexEca82F6922ba180E.ts / size=UNKNOWN / page_title=365일 (2020) - 본편 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=113:57 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-488204b2838ef65c
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202307/28/64c3b03495732878eea843ee/bb9gfc/index32dcCa3aD03gcCGD.ts` — PROBABLE / file_name=index32dcCa3aD03gcCGD.ts / size=UNKNOWN / page_title=365일 (2020) - 본편 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=113:57 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-488204b2838ef65c
- `MEDIA_SEGMENT` `200` `https://cdn-bm.pongping.top/videos/202307/28/64c3b03495732878eea843ee/bb9gfc/indexFg288B5DbbDE74a4.ts` — PROBABLE / file_name=indexFg288B5DbbDE74a4.ts / size=UNKNOWN / page_title=365일 (2020) - 본편 - 무비킹 / page_site=mvking19.org / source_host=cdn-bm.pongping.top / player_context_duration=113:57 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-488204b2838ef65c
- `MEDIA_MANIFEST` `200` `https://player.pongping.top/stream/m3u8/eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NzMwNTMxMSwiZXhwIjoxNzk3MzA1NjExLCJpZCI6MjEzNDExLCJwYXRoIjoiL3ZpZGVvcy8yMDI1MDMvMTUvOGQ1YzAyOGQtZmYzYS00Mzc5LTlkNTEtZjgwY2EzNmJhYWMyL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.GcOMeI-QnUIQjcnHfAZYTy9S1J_0AofNeyjaa5BmEM0` — PROBABLE / file_name=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NzMwNTMxMSwiZXhwIjoxNzk3MzA1NjExLCJpZCI6MjEzNDExLCJwYXRoIjoiL3ZpZGVvcy8yMDI1MDMvMTUvOGQ1YzAyOGQtZmYzYS00Mzc5LTlkNTEtZjgwY2EzNmJhYWMyL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.GcOMeI-QnUIQjcnHfAZYTy9S1J_0AofNeyjaa5BmEM0 / size=UNKNOWN / page_title=차라리 죽여 (2025) - 본편 - 무비킹 / page_site=mvking19.org / source_host=player.pongping.top / player_context_duration=104:19 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-d17b525e88ee1da2
- `MEDIA_MANIFEST` `200` `https://player.pongping.top/stream/m3u8/eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NzMwNTMxMywiZXhwIjoxNzk3MzA1NjEzLCJpZCI6MjEzNDExLCJwYXRoIjoiL3ZpZGVvcy8yMDI1MDMvMTUvOGQ1YzAyOGQtZmYzYS00Mzc5LTlkNTEtZjgwY2EzNmJhYWMyL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.KIL76sxPnMNanBZ0hrilAzWvEheSKpKOkDl2OHRcdXc` — PROBABLE / file_name=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NzMwNTMxMywiZXhwIjoxNzk3MzA1NjEzLCJpZCI6MjEzNDExLCJwYXRoIjoiL3ZpZGVvcy8yMDI1MDMvMTUvOGQ1YzAyOGQtZmYzYS00Mzc5LTlkNTEtZjgwY2EzNmJhYWMyL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.KIL76sxPnMNanBZ0hrilAzWvEheSKpKOkDl2OHRcdXc / size=UNKNOWN / page_title=UNKNOWN / page_site=player-v2.pongping.top / source_host=player.pongping.top / player_context_duration=104:19 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-cb26ce1aeee57997
- `MEDIA_MANIFEST` `200` `https://player.pongping.top/stream/m3u8/eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NzMwNTM4MywiZXhwIjoxNzk3MzA1NjgzLCJpZCI6NDE1MzQzLCJwYXRoIjoiL3ZpZGVvcy8yMDI2MTIvMTUvMWM2NTI2ZTctNDBiZC00M2FjLWFjMDEtZDdjZWM3ZTA2NTkxL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.vpOoiXaQWlIcRgHJNdKXBg1vxqETiFCGqz-ihP0lda0` — PROBABLE / file_name=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NzMwNTM4MywiZXhwIjoxNzk3MzA1NjgzLCJpZCI6NDE1MzQzLCJwYXRoIjoiL3ZpZGVvcy8yMDI2MTIvMTUvMWM2NTI2ZTctNDBiZC00M2FjLWFjMDEtZDdjZWM3ZTA2NTkxL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.vpOoiXaQWlIcRgHJNdKXBg1vxqETiFCGqz-ihP0lda0 / size=UNKNOWN / page_title=두번째 시그널 (2026) - 제4회 261214 - 무비킹 / page_site=mvking19.org / source_host=player.pongping.top / player_context_duration=62:14 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-0a64e267e8c60b8a
- `MEDIA_MANIFEST` `200` `https://player.pongping.top/stream/m3u8/eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NzMwNTQwOSwiZXhwIjoxNzk3MzA1NzA5LCJpZCI6NDEzMDY5LCJwYXRoIjoiL3ZpZGVvcy8yMDI2MTIvMDgvNDQ0ZjRiMGQtMzNjNi00ZGVhLWI4NTItOGU2NGI4ZWFkMzY2L2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.em3jTTN53uYvtpJA6GoPLmxBHamC97s-sUkAxghnv1k` — PROBABLE / file_name=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NzMwNTQwOSwiZXhwIjoxNzk3MzA1NzA5LCJpZCI6NDEzMDY5LCJwYXRoIjoiL3ZpZGVvcy8yMDI2MTIvMDgvNDQ0ZjRiMGQtMzNjNi00ZGVhLWI4NTItOGU2NGI4ZWFkMzY2L2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.em3jTTN53uYvtpJA6GoPLmxBHamC97s-sUkAxghnv1k / size=UNKNOWN / page_title=두번째 시그널 (2026) - 제2회 261207 - 무비킹 / page_site=mvking19.org / source_host=player.pongping.top / player_context_duration=69:28 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-647e28b29a38285c
- `MEDIA_MANIFEST` `200` `https://player.pongping.top/stream/m3u8/eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NzMwNTQ1NiwiZXhwIjoxNzk3MzA1NzU2LCJpZCI6NDE0MTgyLCJwYXRoIjoiL3ZpZGVvcy8yMDI2MTIvMTEvMDNjYmRhNTAtNDVhZC00OTVhLTg1OTMtMGMxMWI1NWNkY2NiL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.LO3Ntq2NWIfyn0iUXSl6YGMDp8l5llxnBmQob66kzK8` — PROBABLE / file_name=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NzMwNTQ1NiwiZXhwIjoxNzk3MzA1NzU2LCJpZCI6NDE0MTgyLCJwYXRoIjoiL3ZpZGVvcy8yMDI2MTIvMTEvMDNjYmRhNTAtNDVhZC00OTVhLTg1OTMtMGMxMWI1NWNkY2NiL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.LO3Ntq2NWIfyn0iUXSl6YGMDp8l5llxnBmQob66kzK8 / size=UNKNOWN / page_title=동절기 (2026) - 제06회 - 무비킹 / page_site=mvking19.org / source_host=player.pongping.top / player_context_duration=23:34 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-b3d2ea20f66c566f

## Player

- `player-70cafb7d436602f0` frame=frame-000001 src=`blob:https://cokcok33.com/4807fe63-3012-4e65-b8f8-182b16a34fdb` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-0465f0493ab80db8` frame=frame-000001 src=`blob:https://cokcok33.com/45fbb61c-4aed-4c18-aac0-017748182c3c` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-9756178b224867d6` frame=frame-000001 src=`None` duration=None currentTime=0 role=UNKNOWN visibility=visible detected=[]
- `player-08e1ada1bf718f86` frame=frame-000003 src=`blob:https://cokcok.stream/de79d002-66fb-46d4-bd33-703a406d77bf` duration=3704.746425999969 currentTime=1646.007698 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['Hls.js']
- `player-d56fbb40115cdb40` frame=frame-000004 src=`blob:https://player-v2.pongping.top/989b8700-ea6c-426d-b92e-73e0357c3900` duration=5839.792520999945 currentTime=0 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['DPlayer', 'Hls.js']
- `player-488204b2838ef65c` frame=frame-000005 src=`blob:https://player-v2.pongping.top/20e54d5b-67bf-4ad6-b8c1-d47c29ca4105` duration=6837.791718000042 currentTime=3029.799239 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['DPlayer', 'Hls.js']
- `player-83060fea7047991e` frame=frame-000006 src=`blob:https://player-v2.pongping.top/c9efcc5f-a558-44c1-8dbb-6596165e9c8f` duration=6837.791718000042 currentTime=5.746532 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['DPlayer', 'Hls.js']
- `player-d17b525e88ee1da2` frame=frame-000007 src=`blob:https://player-v2.pongping.top/495b2682-84f6-44b6-91a1-7d32399d8325` duration=6259.253200000113 currentTime=2870.671994 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['DPlayer', 'Hls.js']
- `player-cb26ce1aeee57997` frame=frame-000008 src=`blob:https://player-v2.pongping.top/b17627e4-2681-4bf9-90ab-8f515ae04f76` duration=6259.253200000113 currentTime=0 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['DPlayer', 'Hls.js']
- `player-0a64e267e8c60b8a` frame=frame-000009 src=`blob:https://player-v2.pongping.top/7387d2a2-e669-425f-942f-5fcb0e6159b2` duration=3734.333171000028 currentTime=1778.80554 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['DPlayer', 'Hls.js']
- `player-647e28b29a38285c` frame=frame-000010 src=`blob:https://player-v2.pongping.top/53d9c76c-ec4e-4c1b-87f7-6c193a4e995d` duration=4168.599999999999 currentTime=2021.664353 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['DPlayer', 'Hls.js']
- `player-b3d2ea20f66c566f` frame=frame-000011 src=`blob:https://player-v2.pongping.top/5b80287b-e6ec-4059-aa79-a77cd21e3b98` duration=1414.8719809999982 currentTime=554.866214 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['DPlayer', 'Hls.js']

## 팝업/새 페이지 관계

- 없음

## 패턴

- 반복 URL: 200
- 연속 번호 후보: 348
- MIME 종류: 15

## 수집 감사

- request=1703 response=1701
- request without response=2
- response without request=0
- request states={'FINISHED': 1697, 'FAILED': 5, 'NO_RESPONSE_OR_TERMINAL_EVENT': 1}
- sequence gaps=0
- parse errors=0
- PlayerObserver hard errors=0
- navigation skips=17


## 분석 범위 및 완료 상태

- 전체 상태: **REVIEW_REQUIRED**
- 원본 JSONL: 30/30개 읽음
- 파싱 이벤트: 6,409개
- 원본 파일 용량: 13.87 MB (14,547,674 bytes)
- JSON 파싱 오류: 0개
- Sequence 누락/중복/공백: 0 / 0 / 0

### 분석 항목별 상태

- **COMPLETE** — 원본 JSONL 파일 읽기: {"files_found": 30, "files_read": 30, "events_parsed": 6409, "bytes_read_from_files": 14547674, "line_count_including_blank": 6409}
- **COMPLETE** — JSON 파싱: {"errors": 0}
- **COMPLETE** — 이벤트 순서/중복 검증: {"sequence_gaps": 0, "duplicate_sequence_values": 0, "events_without_sequence": 0}
- **PARTIAL** — 네트워크 요청·응답 상관관계: {"requests": 1703, "responses": 1701}
- **COMPLETE** — 플레이어 및 Manifest 분석: {"players": 12, "manifest_count": 8, "parsed_manifests": 8}
- **NOT_PERFORMED** — 실제 파일 바이트/무결성 검증: {"reason": "V19/V20 관찰 데이터에는 미디어 세그먼트 본문 및 완성 파일 바이트 검증이 포함되지 않음"}
- **NOT_PERFORMED** — 실제 다운로드 실행: {"reason": "분석 단계에서는 다운로드 실행 여부를 검증하지 않음"}

### 실제 영상/미디어 파일 정보

| 구분 | 파일명 | URL 경로 | 크기 | MIME | 코덱 | 해상도 | HTTP | 플레이어 | 후보 판정 | 실제 다운로드 테스트 |
|---|---|---|---:|---|---|---|---:|---|---|---|
| MEDIA_MANIFEST | eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NzMwNTIyMiwiZXhwIjoxNzk3MzA1NTIyLCJpZCI6NDA0MzA4LCJwYXRoIjoiL3ZpZGVvcy8yMDI2MTEvMTUvMTE5ZTE4ZDYtOTkyYy00YWU3LThmYjktOTI3NjM0NjQ3ZjBlL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.wCZ0wuEVxJXTUrtQr-6a0IrLFuLoimUWh2Vcpye4FmI | /stream/m3u8/eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NzMwNTIyMiwiZXhwIjoxNzk3MzA1NTIyLCJpZCI6NDA0MzA4LCJwYXRoIjoiL3ZpZGVvcy8yMDI2MTEvMTUvMTE5ZTE4ZDYtOTkyYy00YWU3LThmYjktOTI3NjM0NjQ3ZjBlL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.wCZ0wuEVxJXTUrtQr-6a0IrLFuLoimUWh2Vcpye4FmI | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-d56fbb40115cdb40 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NzMwNTI0NCwiZXhwIjoxNzk3MzA1NTQ0LCJpZCI6MjkwMywicGF0aCI6Ii92aWRlb3MvMjAyMzA3LzI4LzY0YzNiMDM0OTU3MzI4NzhlZWE4NDNlZS9iYjlnZmMvaW5kZXgubTN1OCIsImlwIjoiMS4yMzkuMjQ0LjE0NCIsInVhIjoiQ2hyb21lKDE2MC4wLjAuMCkifQ.WM_YtxKTYgDzPkZixwrgH6xlEc9q6Nk6OQTjZ-GDvSk | /stream/m3u8/eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NzMwNTI0NCwiZXhwIjoxNzk3MzA1NTQ0LCJpZCI6MjkwMywicGF0aCI6Ii92aWRlb3MvMjAyMzA3LzI4LzY0YzNiMDM0OTU3MzI4NzhlZWE4NDNlZS9iYjlnZmMvaW5kZXgubTN1OCIsImlwIjoiMS4yMzkuMjQ0LjE0NCIsInVhIjoiQ2hyb21lKDE2MC4wLjAuMCkifQ.WM_YtxKTYgDzPkZixwrgH6xlEc9q6Nk6OQTjZ-GDvSk | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-488204b2838ef65c | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | indexBFe2dd508fAfEBFC.ts | /videos/202307/28/64c3b03495732878eea843ee/bb9gfc/indexBFe2dd508fAfEBFC.ts | UNKNOWN | application/octet-stream | UNKNOWN | UNKNOWN | 200 | player-488204b2838ef65c | WEAK_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | indexf5g3Gdg7E20b4CG2.ts | /videos/202307/28/64c3b03495732878eea843ee/bb9gfc/indexf5g3Gdg7E20b4CG2.ts | UNKNOWN | application/octet-stream | UNKNOWN | UNKNOWN | 200 | player-488204b2838ef65c | WEAK_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | index214f29EE8fba4cGG.ts | /videos/202307/28/64c3b03495732878eea843ee/bb9gfc/index214f29EE8fba4cGG.ts | UNKNOWN | application/octet-stream | UNKNOWN | UNKNOWN | 200 | player-488204b2838ef65c | WEAK_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | indexAe090C4dGFF5F659.ts | /videos/202307/28/64c3b03495732878eea843ee/bb9gfc/indexAe090C4dGFF5F659.ts | UNKNOWN | application/octet-stream | UNKNOWN | UNKNOWN | 200 | player-488204b2838ef65c | WEAK_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | indexC47fc94DA09490bG.ts | /videos/202307/28/64c3b03495732878eea843ee/bb9gfc/indexC47fc94DA09490bG.ts | UNKNOWN | application/octet-stream | UNKNOWN | UNKNOWN | 200 | player-488204b2838ef65c | WEAK_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NzMwNTI0NiwiZXhwIjoxNzk3MzA1NTQ2LCJpZCI6MjkwMywicGF0aCI6Ii92aWRlb3MvMjAyMzA3LzI4LzY0YzNiMDM0OTU3MzI4NzhlZWE4NDNlZS9iYjlnZmMvaW5kZXgubTN1OCIsImlwIjoiMS4yMzkuMjQ0LjE0NCIsInVhIjoiQ2hyb21lKDE2MC4wLjAuMCkifQ.X5Iw3hBJtS7AX2ujfe98ifjS70Ccd4cVvcxeQT2tDSA | /stream/m3u8/eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NzMwNTI0NiwiZXhwIjoxNzk3MzA1NTQ2LCJpZCI6MjkwMywicGF0aCI6Ii92aWRlb3MvMjAyMzA3LzI4LzY0YzNiMDM0OTU3MzI4NzhlZWE4NDNlZS9iYjlnZmMvaW5kZXgubTN1OCIsImlwIjoiMS4yMzkuMjQ0LjE0NCIsInVhIjoiQ2hyb21lKDE2MC4wLjAuMCkifQ.X5Iw3hBJtS7AX2ujfe98ifjS70Ccd4cVvcxeQT2tDSA | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-83060fea7047991e | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | indexBFe2dd508fAfEBFC.ts | /videos/202307/28/64c3b03495732878eea843ee/bb9gfc/indexBFe2dd508fAfEBFC.ts | UNKNOWN | application/octet-stream | UNKNOWN | UNKNOWN | 200 | player-83060fea7047991e | WEAK_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | indexf5g3Gdg7E20b4CG2.ts | /videos/202307/28/64c3b03495732878eea843ee/bb9gfc/indexf5g3Gdg7E20b4CG2.ts | UNKNOWN | application/octet-stream | UNKNOWN | UNKNOWN | 200 | player-83060fea7047991e | WEAK_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | index214f29EE8fba4cGG.ts | /videos/202307/28/64c3b03495732878eea843ee/bb9gfc/index214f29EE8fba4cGG.ts | UNKNOWN | application/octet-stream | UNKNOWN | UNKNOWN | 200 | player-83060fea7047991e | WEAK_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | indexAe090C4dGFF5F659.ts | /videos/202307/28/64c3b03495732878eea843ee/bb9gfc/indexAe090C4dGFF5F659.ts | UNKNOWN | application/octet-stream | UNKNOWN | UNKNOWN | 200 | player-83060fea7047991e | WEAK_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | indexC47fc94DA09490bG.ts | /videos/202307/28/64c3b03495732878eea843ee/bb9gfc/indexC47fc94DA09490bG.ts | UNKNOWN | application/octet-stream | UNKNOWN | UNKNOWN | 200 | player-83060fea7047991e | WEAK_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | indexEGA450174603Ee4B.ts | /videos/202307/28/64c3b03495732878eea843ee/bb9gfc/indexEGA450174603Ee4B.ts | UNKNOWN | application/octet-stream | UNKNOWN | UNKNOWN | 200 | player-83060fea7047991e | WEAK_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | indexB4E9A67DGBCd95FA.ts | /videos/202307/28/64c3b03495732878eea843ee/bb9gfc/indexB4E9A67DGBCd95FA.ts | UNKNOWN | application/octet-stream | UNKNOWN | UNKNOWN | 200 | player-83060fea7047991e | WEAK_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | indexEGA450174603Ee4B.ts | /videos/202307/28/64c3b03495732878eea843ee/bb9gfc/indexEGA450174603Ee4B.ts | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | player-488204b2838ef65c | WEAK_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | indexE3be8CEBdE156092.ts | /videos/202307/28/64c3b03495732878eea843ee/bb9gfc/indexE3be8CEBdE156092.ts | UNKNOWN | application/octet-stream | UNKNOWN | UNKNOWN | 200 | player-488204b2838ef65c | WEAK_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | index649F4E2bF8ceBcCc.ts | /videos/202307/28/64c3b03495732878eea843ee/bb9gfc/index649F4E2bF8ceBcCc.ts | UNKNOWN | application/octet-stream | UNKNOWN | UNKNOWN | 200 | player-488204b2838ef65c | WEAK_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | indexEDG504Da638G78ae.ts | /videos/202307/28/64c3b03495732878eea843ee/bb9gfc/indexEDG504Da638G78ae.ts | UNKNOWN | application/octet-stream | UNKNOWN | UNKNOWN | 200 | player-488204b2838ef65c | WEAK_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | indexGFCDCB39384FEG63.ts | /videos/202307/28/64c3b03495732878eea843ee/bb9gfc/indexGFCDCB39384FEG63.ts | UNKNOWN | application/octet-stream | UNKNOWN | UNKNOWN | 200 | player-488204b2838ef65c | WEAK_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | index8g13C4061169e6dB.ts | /videos/202307/28/64c3b03495732878eea843ee/bb9gfc/index8g13C4061169e6dB.ts | UNKNOWN | application/octet-stream | UNKNOWN | UNKNOWN | 200 | player-488204b2838ef65c | WEAK_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | indexcdECgeA3C2b2eDF3.ts | /videos/202307/28/64c3b03495732878eea843ee/bb9gfc/indexcdECgeA3C2b2eDF3.ts | UNKNOWN | application/octet-stream | UNKNOWN | UNKNOWN | 200 | player-488204b2838ef65c | WEAK_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | indexff37G20cEAg5eg1c.ts | /videos/202307/28/64c3b03495732878eea843ee/bb9gfc/indexff37G20cEAg5eg1c.ts | UNKNOWN | application/octet-stream | UNKNOWN | UNKNOWN | 200 | player-488204b2838ef65c | WEAK_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | index761Gea8A8A35a4D5.ts | /videos/202307/28/64c3b03495732878eea843ee/bb9gfc/index761Gea8A8A35a4D5.ts | UNKNOWN | application/octet-stream | UNKNOWN | UNKNOWN | 200 | player-488204b2838ef65c | WEAK_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | index7d580dB06e91d9D1.ts | /videos/202307/28/64c3b03495732878eea843ee/bb9gfc/index7d580dB06e91d9D1.ts | UNKNOWN | application/octet-stream | UNKNOWN | UNKNOWN | 200 | player-488204b2838ef65c | WEAK_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | index97CG7GA1CBaF4D60.ts | /videos/202307/28/64c3b03495732878eea843ee/bb9gfc/index97CG7GA1CBaF4D60.ts | UNKNOWN | application/octet-stream | UNKNOWN | UNKNOWN | 200 | player-488204b2838ef65c | WEAK_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | index34c5DACC3CE0FeBg.ts | /videos/202307/28/64c3b03495732878eea843ee/bb9gfc/index34c5DACC3CE0FeBg.ts | UNKNOWN | application/octet-stream | UNKNOWN | UNKNOWN | 200 | player-488204b2838ef65c | WEAK_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | indexfCGEggC8a3A977af.ts | /videos/202307/28/64c3b03495732878eea843ee/bb9gfc/indexfCGEggC8a3A977af.ts | UNKNOWN | application/octet-stream | UNKNOWN | UNKNOWN | 200 | player-488204b2838ef65c | WEAK_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | index0FFAeAa3EaE18eB4.ts | /videos/202307/28/64c3b03495732878eea843ee/bb9gfc/index0FFAeAa3EaE18eB4.ts | UNKNOWN | application/octet-stream | UNKNOWN | UNKNOWN | 200 | player-488204b2838ef65c | WEAK_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | index1fc06eadBDa8bf97.ts | /videos/202307/28/64c3b03495732878eea843ee/bb9gfc/index1fc06eadBDa8bf97.ts | UNKNOWN | application/octet-stream | UNKNOWN | UNKNOWN | 200 | player-488204b2838ef65c | WEAK_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | indexcbe5F8DB6ABCC5c4.ts | /videos/202307/28/64c3b03495732878eea843ee/bb9gfc/indexcbe5F8DB6ABCC5c4.ts | UNKNOWN | application/octet-stream | UNKNOWN | UNKNOWN | 200 | player-488204b2838ef65c | WEAK_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | index4ggcdg2Cc9GdEA70.ts | /videos/202307/28/64c3b03495732878eea843ee/bb9gfc/index4ggcdg2Cc9GdEA70.ts | UNKNOWN | application/octet-stream | UNKNOWN | UNKNOWN | 200 | player-488204b2838ef65c | WEAK_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | index65g7D5C1d5598910.ts | /videos/202307/28/64c3b03495732878eea843ee/bb9gfc/index65g7D5C1d5598910.ts | UNKNOWN | application/octet-stream | UNKNOWN | UNKNOWN | 200 | player-488204b2838ef65c | WEAK_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | index19C68C5efEAdGaEB.ts | /videos/202307/28/64c3b03495732878eea843ee/bb9gfc/index19C68C5efEAdGaEB.ts | UNKNOWN | application/octet-stream | UNKNOWN | UNKNOWN | 200 | player-488204b2838ef65c | WEAK_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | indexe2b4F4GDFBfd9C2c.ts | /videos/202307/28/64c3b03495732878eea843ee/bb9gfc/indexe2b4F4GDFBfd9C2c.ts | UNKNOWN | application/octet-stream | UNKNOWN | UNKNOWN | 200 | player-488204b2838ef65c | WEAK_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | indexA1fA8ea3AfA97fC0.ts | /videos/202307/28/64c3b03495732878eea843ee/bb9gfc/indexA1fA8ea3AfA97fC0.ts | UNKNOWN | application/octet-stream | UNKNOWN | UNKNOWN | 200 | player-488204b2838ef65c | WEAK_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | index28ff8cD442C6cgb4.ts | /videos/202307/28/64c3b03495732878eea843ee/bb9gfc/index28ff8cD442C6cgb4.ts | UNKNOWN | application/octet-stream | UNKNOWN | UNKNOWN | 200 | player-488204b2838ef65c | WEAK_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | index48BfEG86Ged65a1D.ts | /videos/202307/28/64c3b03495732878eea843ee/bb9gfc/index48BfEG86Ged65a1D.ts | UNKNOWN | application/octet-stream | UNKNOWN | UNKNOWN | 200 | player-488204b2838ef65c | WEAK_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | indexEca82F6922ba180E.ts | /videos/202307/28/64c3b03495732878eea843ee/bb9gfc/indexEca82F6922ba180E.ts | UNKNOWN | application/octet-stream | UNKNOWN | UNKNOWN | 200 | player-488204b2838ef65c | WEAK_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | index32dcCa3aD03gcCGD.ts | /videos/202307/28/64c3b03495732878eea843ee/bb9gfc/index32dcCa3aD03gcCGD.ts | UNKNOWN | application/octet-stream | UNKNOWN | UNKNOWN | 200 | player-488204b2838ef65c | WEAK_CANDIDATE | NOT_PERFORMED |
| MEDIA_SEGMENT | indexFg288B5DbbDE74a4.ts | /videos/202307/28/64c3b03495732878eea843ee/bb9gfc/indexFg288B5DbbDE74a4.ts | UNKNOWN | application/octet-stream | UNKNOWN | UNKNOWN | 200 | player-488204b2838ef65c | WEAK_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NzMwNTMxMSwiZXhwIjoxNzk3MzA1NjExLCJpZCI6MjEzNDExLCJwYXRoIjoiL3ZpZGVvcy8yMDI1MDMvMTUvOGQ1YzAyOGQtZmYzYS00Mzc5LTlkNTEtZjgwY2EzNmJhYWMyL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.GcOMeI-QnUIQjcnHfAZYTy9S1J_0AofNeyjaa5BmEM0 | /stream/m3u8/eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NzMwNTMxMSwiZXhwIjoxNzk3MzA1NjExLCJpZCI6MjEzNDExLCJwYXRoIjoiL3ZpZGVvcy8yMDI1MDMvMTUvOGQ1YzAyOGQtZmYzYS00Mzc5LTlkNTEtZjgwY2EzNmJhYWMyL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.GcOMeI-QnUIQjcnHfAZYTy9S1J_0AofNeyjaa5BmEM0 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-d17b525e88ee1da2 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NzMwNTMxMywiZXhwIjoxNzk3MzA1NjEzLCJpZCI6MjEzNDExLCJwYXRoIjoiL3ZpZGVvcy8yMDI1MDMvMTUvOGQ1YzAyOGQtZmYzYS00Mzc5LTlkNTEtZjgwY2EzNmJhYWMyL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.KIL76sxPnMNanBZ0hrilAzWvEheSKpKOkDl2OHRcdXc | /stream/m3u8/eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NzMwNTMxMywiZXhwIjoxNzk3MzA1NjEzLCJpZCI6MjEzNDExLCJwYXRoIjoiL3ZpZGVvcy8yMDI1MDMvMTUvOGQ1YzAyOGQtZmYzYS00Mzc5LTlkNTEtZjgwY2EzNmJhYWMyL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.KIL76sxPnMNanBZ0hrilAzWvEheSKpKOkDl2OHRcdXc | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-cb26ce1aeee57997 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NzMwNTM4MywiZXhwIjoxNzk3MzA1NjgzLCJpZCI6NDE1MzQzLCJwYXRoIjoiL3ZpZGVvcy8yMDI2MTIvMTUvMWM2NTI2ZTctNDBiZC00M2FjLWFjMDEtZDdjZWM3ZTA2NTkxL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.vpOoiXaQWlIcRgHJNdKXBg1vxqETiFCGqz-ihP0lda0 | /stream/m3u8/eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NzMwNTM4MywiZXhwIjoxNzk3MzA1NjgzLCJpZCI6NDE1MzQzLCJwYXRoIjoiL3ZpZGVvcy8yMDI2MTIvMTUvMWM2NTI2ZTctNDBiZC00M2FjLWFjMDEtZDdjZWM3ZTA2NTkxL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.vpOoiXaQWlIcRgHJNdKXBg1vxqETiFCGqz-ihP0lda0 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-0a64e267e8c60b8a | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NzMwNTQwOSwiZXhwIjoxNzk3MzA1NzA5LCJpZCI6NDEzMDY5LCJwYXRoIjoiL3ZpZGVvcy8yMDI2MTIvMDgvNDQ0ZjRiMGQtMzNjNi00ZGVhLWI4NTItOGU2NGI4ZWFkMzY2L2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.em3jTTN53uYvtpJA6GoPLmxBHamC97s-sUkAxghnv1k | /stream/m3u8/eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NzMwNTQwOSwiZXhwIjoxNzk3MzA1NzA5LCJpZCI6NDEzMDY5LCJwYXRoIjoiL3ZpZGVvcy8yMDI2MTIvMDgvNDQ0ZjRiMGQtMzNjNi00ZGVhLWI4NTItOGU2NGI4ZWFkMzY2L2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.em3jTTN53uYvtpJA6GoPLmxBHamC97s-sUkAxghnv1k | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-647e28b29a38285c | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NzMwNTQ1NiwiZXhwIjoxNzk3MzA1NzU2LCJpZCI6NDE0MTgyLCJwYXRoIjoiL3ZpZGVvcy8yMDI2MTIvMTEvMDNjYmRhNTAtNDVhZC00OTVhLTg1OTMtMGMxMWI1NWNkY2NiL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.LO3Ntq2NWIfyn0iUXSl6YGMDp8l5llxnBmQob66kzK8 | /stream/m3u8/eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NzMwNTQ1NiwiZXhwIjoxNzk3MzA1NzU2LCJpZCI6NDE0MTgyLCJwYXRoIjoiL3ZpZGVvcy8yMDI2MTIvMTEvMDNjYmRhNTAtNDVhZC00OTVhLTg1OTMtMGMxMWI1NWNkY2NiL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNjAuMC4wLjApIn0.LO3Ntq2NWIfyn0iUXSl6YGMDp8l5llxnBmQob66kzK8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-b3d2ea20f66c566f | MANIFEST_CANDIDATE | NOT_PERFORMED |

### 오류 및 확인 필요 사항

- **MEDIUM / REQUEST_WITHOUT_RESPONSE**: 요청은 기록됐지만 응답이 연결되지 않음; 다음 확인: 실패 이벤트, 타임아웃, 탭 종료 및 수집 경계 이벤트 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조

### 추가 분석이 필요한 내용 및 다음에 필요한 데이터

#### 1. 우선순위 HIGH
- 현재 근거: Manifest가 수집/파싱됨
- 미확인/부족: Manifest 선언 리소스 8485개 중 미관측 8271개; 응답 MIME은 바이트 서명 검증이 아님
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
| `events_0001.jsonl` | READ | 19.49 KB (19,960 bytes) | 20 |
| `sites\cokcok33.com\s2-e5__a3b98c2b97\events_0001.jsonl` | READ | 100.58 KB (102,993 bytes) | 143 |
| `sites\mvking19.org\video_-2026_06__82877b250c\events_0001.jsonl` | READ | 600.13 KB (614,530 bytes) | 356 |
| `sites\mvking19.org\video_-2026_06__82877b250c\events_0002.jsonl` | READ | 570.98 KB (584,684 bytes) | 240 |
| `sites\mvking19.org\video_-_-2025__59d29d6365\events_0001.jsonl` | READ | 598.70 KB (613,073 bytes) | 353 |
| `sites\mvking19.org\video_-_-2025__59d29d6365\events_0002.jsonl` | READ | 595.34 KB (609,625 bytes) | 171 |
| `sites\mvking19.org\video_-_-2025__59d29d6365\events_0003.jsonl` | READ | 593.98 KB (608,237 bytes) | 172 |
| `sites\mvking19.org\video_-_-2025__59d29d6365\events_0004.jsonl` | READ | 256.62 KB (262,784 bytes) | 91 |
| `sites\mvking19.org\video_-_-2025__6a884b5d78\events_0001.jsonl` | READ | 599.97 KB (614,368 bytes) | 314 |
| `sites\mvking19.org\video_-_-2025__6a884b5d78\events_0002.jsonl` | READ | 425.49 KB (435,698 bytes) | 100 |
| `sites\mvking19.org\video_-_-2026_2_-261207__02ab27dc99\events_0001.jsonl` | READ | 598.40 KB (612,764 bytes) | 331 |
| `sites\mvking19.org\video_-_-2026_2_-261207__02ab27dc99\events_0002.jsonl` | READ | 599.98 KB (614,383 bytes) | 162 |
| `sites\mvking19.org\video_-_-2026_2_-261207__02ab27dc99\events_0003.jsonl` | READ | 373.42 KB (382,385 bytes) | 91 |
| `sites\mvking19.org\video_-_-2026_4_-261214__28062a07a4\events_0001.jsonl` | READ | 600.26 KB (614,667 bytes) | 345 |
| `sites\mvking19.org\video_-_-2026_4_-261214__28062a07a4\events_0002.jsonl` | READ | 597.85 KB (612,200 bytes) | 147 |
| `sites\mvking19.org\video_-_-2026_4_-261214__28062a07a4\events_0003.jsonl` | READ | 352.34 KB (360,799 bytes) | 86 |
| `sites\mvking19.org\video_365_-2020__e3f6fa5c32\events_0001.jsonl` | READ | 532.30 KB (545,072 bytes) | 339 |
| `sites\mvking19.org\video_365_-2020__e3f6fa5c32\events_0002.jsonl` | READ | 585.54 KB (599,596 bytes) | 160 |
| `sites\mvking19.org\video_365_-2020__e3f6fa5c32\events_0003.jsonl` | READ | 595.79 KB (610,086 bytes) | 128 |
| `sites\mvking19.org\video_365_-2020__e3f6fa5c32\events_0004.jsonl` | READ | 296.74 KB (303,862 bytes) | 123 |
| `sites\mvking19.org\video__5608fd2440\events_0001.jsonl` | READ | 600.25 KB (614,655 bytes) | 357 |
| `sites\mvking19.org\video__5608fd2440\events_0002.jsonl` | READ | 561.65 KB (575,134 bytes) | 340 |
| `sites\mvking19.org\video__d54a0c20f3\events_0001.jsonl` | READ | 599.04 KB (613,418 bytes) | 400 |
| `sites\mvking19.org\video__d54a0c20f3\events_0002.jsonl` | READ | 444.27 KB (454,936 bytes) | 277 |
| `sites\mvking19.org\video__e60c132c0c\events_0001.jsonl` | READ | 594.91 KB (609,186 bytes) | 376 |
| `sites\mvking19.org\video__f93a1c7cf2\events_0001.jsonl` | READ | 598.50 KB (612,863 bytes) | 352 |
| `sites\mvking19.org\video__f93a1c7cf2\events_0002.jsonl` | READ | 114.56 KB (117,308 bytes) | 64 |
| `sites\new-tab-page\root__fa3357e8b4\events_0001.jsonl` | READ | 277.89 KB (284,564 bytes) | 240 |
| `sites\player-v2.pongping.top\player_v3_eyJhbGciOiJkaXIiLCJlbmMiOiJBMjU2R0NNIn0..bl-Ztft8KO9IRMTL.IgF_8Hv8lHN3__3eed231ebf\events_0001.jsonl` | READ | 390.97 KB (400,353 bytes) | 58 |
| `sites\player-v2.pongping.top\player_v3_eyJhbGciOiJkaXIiLCJlbmMiOiJBMjU2R0NNIn0..cg5QhVMZwc2UkA04.hbbnaQBNEulg__682d54d750\events_0001.jsonl` | READ | 530.75 KB (543,491 bytes) | 73 |


## 자동 이슈 인덱스 (V29)

- 감지 이슈: 726개\n- 원본 JSONL 파일 인덱스: 30개\n- 이슈 상세: `analysis/issues/issues.jsonl`\n- 파일 지문: `analysis/issues/file_inventory.json`\n- 이슈는 조사 시작점을 제공하며, 원인 확정이나 원본 이벤트 대체 자료가 아닙니다.\n

## V23 실제 재생 영상 추적 및 다운로드 가능성 진단

실제 다운로드 및 파일 무결성 검증을 수행하지 않았다면 다운로드 성공으로 단정하지 않습니다.

- 확인된 외부 사이트: 3개\n- 탭(Page 객체): 4개\n- 고유 HTTP 페이지 URL: 3개\n- 브라우저 내부 페이지: 1개\n- 알려진 플레이어 placeholder: 0개 (본 영상 후보에서 제외)\n- 플레이어 연결 미디어 후보: 46개\n- `player_source_trace.json`에서 blank 자산 이후 같은 플레이어/프레임의 실제 미디어 요청을 확인하세요.\n\n### STREAM_CANDIDATE_VALIDATION_REQUIRED — 휴머노이드 러브 (2025) - 본편 - 무비킹

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 365일 (2020) - 본편 - 무비킹

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 365일 (2020) - 본편 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 365일 (2020) - 본편 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 365일 (2020) - 본편 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 365일 (2020) - 본편 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 365일 (2020) - 본편 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 페이지 제목 미확인

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 페이지 제목 미확인

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 페이지 제목 미확인

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 페이지 제목 미확인

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 페이지 제목 미확인

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 페이지 제목 미확인

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 페이지 제목 미확인

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 페이지 제목 미확인

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 365일 (2020) - 본편 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `None`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님; 성공한 2xx 응답이 확인되지 않았거나 응답 상태가 없음
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증; 요청 실패 원인, 리다이렉트, 접근 제한 및 인증 상태 확인

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 365일 (2020) - 본편 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 365일 (2020) - 본편 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 365일 (2020) - 본편 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 365일 (2020) - 본편 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 365일 (2020) - 본편 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 365일 (2020) - 본편 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 365일 (2020) - 본편 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 365일 (2020) - 본편 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 365일 (2020) - 본편 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 365일 (2020) - 본편 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 365일 (2020) - 본편 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 365일 (2020) - 본편 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 365일 (2020) - 본편 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 365일 (2020) - 본편 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 365일 (2020) - 본편 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 365일 (2020) - 본편 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 365일 (2020) - 본편 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 365일 (2020) - 본편 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 365일 (2020) - 본편 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 365일 (2020) - 본편 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 365일 (2020) - 본편 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 365일 (2020) - 본편 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 365일 (2020) - 본편 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 365일 (2020) - 본편 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 365일 (2020) - 본편 - 무비킹

- 유형/HTTP: `MEDIA_SEGMENT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 차라리 죽여 (2025) - 본편 - 무비킹

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 페이지 제목 미확인

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 두번째 시그널 (2026) - 제4회 261214 - 무비킹

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 두번째 시그널 (2026) - 제2회 261207 - 무비킹

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 동절기 (2026) - 제06회 - 무비킹

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

## V23 썸네일 및 광고/탭 분석

- 썸네일/이미지/트랙 참조: 553개
- 플레이어 내부 광고/스킵/소스 전환 후보: 0개
- 탭/광고 흐름 이벤트: 342개
- 주의: 이미지 요청 관측은 이미지 바이트 저장 완료를 뜻하지 않으며, VTT cue 및 sprite 좌표 파싱 여부는 개별 증거로 확인해야 합니다.
