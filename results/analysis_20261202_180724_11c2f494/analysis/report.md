# VideoInspector V3 분석 보고서

- 이벤트: 8668
- 사이트: 2
- 페이지/탭: 4
- 프레임: 14
- Player: 57
- 관측 리소스 인벤토리: 2572
- 리소스 유형: {'UNKNOWN': 44, 'TEXT_RESOURCE': 75, 'STYLE': 208, 'SCRIPT': 334, 'IMAGE': 1338, 'FONT': 475, 'MEDIA_MANIFEST': 9, 'API_OR_JSON': 53, 'MEDIA_DATA': 9, 'SUBTITLE': 27}
- 미디어 후보 요청: 24
- 응답 단독 미디어 후보: 0
- 실패 요청: 100
- 수집 품질: GOOD
- Manifest 분석: {'manifest_count': 9, 'parsed_manifest_count': 9, 'player_linked_manifest_count': 9, 'media_mime_supported_resource_count': 0, 'non_media_resource_count': 252, 'byte_signature_verified_count': 0, 'note': 'V16 records browser-observed response metadata; it does not capture media segment bodies or claim byte-signature verification.'}
- 감사 경고: ['TRANSIENT_PLAYER_NAVIGATION_SKIPS']
- PlayerObserver hard errors: 0
- Navigation-skip events: 8

## 사이트

- `av19t.com`
- `mvking19.org`

## 미디어 요청 상위 후보

- `MEDIA_MANIFEST` `200` `https://player.pongping.top/stream/m3u8/eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjIwMjQ1NywiZXhwIjoxNzk2MjAyNzU3LCJpZCI6NDEwMTk5LCJwYXRoIjoiL3ZpZGVvcy8yMDI2MTIvMDIvZTRlY2EyYjYtOTU5NC00Y2JlLWFkYjQtZjQ3MTU3OWFlNmZmL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNTkuMC4wLjApIn0.1gq1knMuF3um6GFJqgIoV5aZ5j9_Qk9ZJDjejVbeB6c` — PROBABLE / file_name=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjIwMjQ1NywiZXhwIjoxNzk2MjAyNzU3LCJpZCI6NDEwMTk5LCJwYXRoIjoiL3ZpZGVvcy8yMDI2MTIvMDIvZTRlY2EyYjYtOTU5NC00Y2JlLWFkYjQtZjQ3MTU3OWFlNmZmL2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNTkuMC4wLjApIn0.1gq1knMuF3um6GFJqgIoV5aZ5j9_Qk9ZJDjejVbeB6c / size=UNKNOWN / page_title=웨일폴- 고래에 먹힌 남자 (2026) - 본편 - 무비킹 / page_site=mvking19.org / source_host=player.pongping.top / player_context_duration=106:16 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-897d5dd4fc25b037
- `MEDIA_MANIFEST` `200` `https://player.pongping.top/stream/m3u8/eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjIwMjUwNSwiZXhwIjoxNzk2MjAyODA1LCJpZCI6Mjg4NTM2LCJwYXRoIjoiL3ZpZGVvcy8yMDI1MTIvMDMvN2IxOTQxNjQtNDMzNi00ZjcxLWJkNzItNzg0NmE3YjYxOWI5L2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNTkuMC4wLjApIn0.URI4hmaEvqT5KiGSd6lJBrC4qblt4R7nwqELLPxH5r4` — PROBABLE / file_name=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjIwMjUwNSwiZXhwIjoxNzk2MjAyODA1LCJpZCI6Mjg4NTM2LCJwYXRoIjoiL3ZpZGVvcy8yMDI1MTIvMDMvN2IxOTQxNjQtNDMzNi00ZjcxLWJkNzItNzg0NmE3YjYxOWI5L2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNTkuMC4wLjApIn0.URI4hmaEvqT5KiGSd6lJBrC4qblt4R7nwqELLPxH5r4 / size=UNKNOWN / page_title=조각도시 (2025) - 제12회 251203 - 무비킹 / page_site=mvking19.org / source_host=player.pongping.top / player_context_duration=46:51 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-d56fbb40115cdb40
- `MEDIA_MANIFEST` `200` `https://player.pongping.top/stream/m3u8/eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjIwMjUyNywiZXhwIjoxNzk2MjAyODI3LCJpZCI6MjgzNzg3LCJwYXRoIjoiL3ZpZGVvcy8yMDI1MTEvMDUvMmYyZmMyYWMtYTUzYi00OTk1LWJjZjItNTRhNDgwNmNhNmE3L2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNTkuMC4wLjApIn0.CosprB6msGazD1eTsO7ELITHQqHYwzb9DCC_xplApXc` — PROBABLE / file_name=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWZlcnJlciI6InBsYXllcl92MS5iY2JjLnJlZCIsImlhdCI6MTc5NjIwMjUyNywiZXhwIjoxNzk2MjAyODI3LCJpZCI6MjgzNzg3LCJwYXRoIjoiL3ZpZGVvcy8yMDI1MTEvMDUvMmYyZmMyYWMtYTUzYi00OTk1LWJjZjItNTRhNDgwNmNhNmE3L2luZGV4Lm0zdTgiLCJpcCI6IjEuMjM5LjI0NC4xNDQiLCJ1YSI6IkNocm9tZSgxNTkuMC4wLjApIn0.CosprB6msGazD1eTsO7ELITHQqHYwzb9DCC_xplApXc / size=UNKNOWN / page_title=조각도시 (2025) - 제03회 251105 - 무비킹 / page_site=mvking19.org / source_host=player.pongping.top / player_context_duration=49:54 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-488204b2838ef65c
- `MEDIA_MANIFEST` `200` `https://k.vdnext.com/cast2/f34df8fe24ea54bd28674ce8fcf4a299/v.html?tok=W-O6LMFORofZqVycfh-VEg&exp=1796202876` — PROBABLE / file_name=v.html / size=UNKNOWN / page_title=사과 드링크 커플 다른거 / page_site=av19t.com / source_host=k.vdnext.com / player_context_duration=25:42 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-650dd47eb8cfee7d
- `MEDIA_DATA` `None` `blob:https://p.nnvivi.site/29f11481-6149-413b-a58f-01c304958a4f` — INFERRED / file_name=29f11481-6149-413b-a58f-01c304958a4f / size=UNKNOWN / page_title=사과 드링크 커플 다른거 / page_site=av19t.com / source_host= / player_context_duration=25:42 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-650dd47eb8cfee7d
- `SCRIPT` `200` `blob:https://p.nnvivi.site/63de6783-a708-43ec-a96c-6cdcb68eadbd` — PROBABLE / file_name=63de6783-a708-43ec-a96c-6cdcb68eadbd / size=404.30 KB (414,002 bytes) / page_title=사과 드링크 커플 다른거 / page_site=av19t.com / source_host= / player_context_duration=25:42 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-650dd47eb8cfee7d
- `MEDIA_DATA` `206` `https://cdn.plyr.io/static/blank.mp4` — CONFIRMED / file_name=blank.mp4 / size=1.74 KB (1,777 bytes) / page_title=Loading https://av19t.com/korea / page_site=av19t.com / source_host=cdn.plyr.io / player_context_duration=25:42 / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-650dd47eb8cfee7d
- `MEDIA_MANIFEST` `200` `https://k.vdnext.com/cast2/d62aab4356f732ca7302c2e6687d629a/v.html?tok=6ZSc7IIcmkQh_A54P7Gppg&exp=1796202906` — PROBABLE / file_name=v.html / size=UNKNOWN / page_title=남친인줄알고 가만있는중 / page_site=av19t.com / source_host=k.vdnext.com / player_context_duration=11:30 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-28b6ce6ef7c80b55
- `MEDIA_DATA` `None` `blob:https://p.nnvivi.site/7aa6573d-e163-4b4f-984e-234e5c81a2c6` — INFERRED / file_name=7aa6573d-e163-4b4f-984e-234e5c81a2c6 / size=UNKNOWN / page_title=남친인줄알고 가만있는중 / page_site=av19t.com / source_host= / player_context_duration=11:30 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-28b6ce6ef7c80b55
- `SCRIPT` `200` `blob:https://p.nnvivi.site/083b7320-fcd0-4e4c-8e9a-3d820e01b7ab` — PROBABLE / file_name=083b7320-fcd0-4e4c-8e9a-3d820e01b7ab / size=404.30 KB (414,002 bytes) / page_title=남친인줄알고 가만있는중 / page_site=av19t.com / source_host= / player_context_duration=11:30 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-28b6ce6ef7c80b55
- `MEDIA_DATA` `206` `https://cdn.plyr.io/static/blank.mp4` — CONFIRMED / file_name=blank.mp4 / size=1.74 KB (1,777 bytes) / page_title=Loading https://av19t.com/korea / page_site=av19t.com / source_host=cdn.plyr.io / player_context_duration=11:30 / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-28b6ce6ef7c80b55
- `MEDIA_MANIFEST` `200` `https://k.vdnext.com/cast2/1a00cfb5c02e786c856a810d3c53c428/v.html?tok=Me3b6frOgvyvEE03tRVhZw&exp=1796202937` — PROBABLE / file_name=v.html / size=UNKNOWN / page_title=교회에서 만난 존예 후배녀 / page_site=av19t.com / source_host=k.vdnext.com / player_context_duration=12:15 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-24a2ecc4444cd8ac
- `MEDIA_DATA` `None` `blob:https://p.nnvivi.site/956292f4-7c11-4cf3-ab73-4f0abf88b6c7` — INFERRED / file_name=956292f4-7c11-4cf3-ab73-4f0abf88b6c7 / size=UNKNOWN / page_title=교회에서 만난 존예 후배녀 / page_site=av19t.com / source_host= / player_context_duration=12:15 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-24a2ecc4444cd8ac
- `SCRIPT` `200` `blob:https://p.nnvivi.site/d09bc3d9-03f9-4565-bf35-0be1bd4b6358` — PROBABLE / file_name=d09bc3d9-03f9-4565-bf35-0be1bd4b6358 / size=404.30 KB (414,002 bytes) / page_title=교회에서 만난 존예 후배녀 / page_site=av19t.com / source_host= / player_context_duration=12:15 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-24a2ecc4444cd8ac
- `MEDIA_DATA` `206` `https://cdn.plyr.io/static/blank.mp4` — CONFIRMED / file_name=blank.mp4 / size=1.74 KB (1,777 bytes) / page_title=Loading https://av19t.com/bbs/best.php?onetable=&period=7d&page=1&rows=24 / page_site=av19t.com / source_host=cdn.plyr.io / player_context_duration=12:15 / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-24a2ecc4444cd8ac
- `MEDIA_MANIFEST` `200` `https://k.vdnext.com/make/1d7e0358d6545ce919a6a048063bc558/script.html?tok=G_DclAjLFMXg5HlFWAmVRQ&exp=1796217095` — PROBABLE / file_name=script.html / size=UNKNOWN / page_title=몸매가 좋은 한국미녀 / page_site=av19t.com / source_host=k.vdnext.com / player_context_duration=5:00 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-03fde024c4ea1452
- `MEDIA_DATA` `None` `blob:https://p.nnvivi.site/60572a0f-5b33-44b3-8078-92618caa78ff` — INFERRED / file_name=60572a0f-5b33-44b3-8078-92618caa78ff / size=UNKNOWN / page_title=몸매가 좋은 한국미녀 / page_site=av19t.com / source_host= / player_context_duration=5:00 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-03fde024c4ea1452
- `SCRIPT` `200` `blob:https://p.nnvivi.site/09785bfd-5af5-4438-ac13-59a94ed51f9f` — PROBABLE / file_name=09785bfd-5af5-4438-ac13-59a94ed51f9f / size=539.82 KB (552,777 bytes) / page_title=몸매가 좋은 한국미녀 / page_site=av19t.com / source_host= / player_context_duration=5:00 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-03fde024c4ea1452
- `MEDIA_MANIFEST` `200` `https://k.vdnext.com/make/4330ccdc620e67d8cbf3c622fdb6f711/script.html?tok=ajjuGMMr9PDNOKyQYWWsXg&exp=1796217141` — PROBABLE / file_name=script.html / size=UNKNOWN / page_title=온리팬스 싱풀디드 금발미녀대딸 / page_site=av19t.com / source_host=k.vdnext.com / player_context_duration=24:27 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-b97541d47e8c27d0
- `MEDIA_DATA` `None` `blob:https://p.nnvivi.site/2a031460-649f-4ddd-993a-0493397321e1` — INFERRED / file_name=2a031460-649f-4ddd-993a-0493397321e1 / size=UNKNOWN / page_title=온리팬스 싱풀디드 금발미녀대딸 / page_site=av19t.com / source_host= / player_context_duration=24:27 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-b97541d47e8c27d0
- `SCRIPT` `200` `blob:https://p.nnvivi.site/0b545ec0-c1eb-4f88-8bf8-913df0765448` — PROBABLE / file_name=0b545ec0-c1eb-4f88-8bf8-913df0765448 / size=539.82 KB (552,777 bytes) / page_title=온리팬스 싱풀디드 금발미녀대딸 / page_site=av19t.com / source_host= / player_context_duration=24:27 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-b97541d47e8c27d0
- `MEDIA_MANIFEST` `200` `https://k.vdnext.com/n6/make/12aa70ede1d4bb1dcebf28ac60b36c47/script.html?tok=F-_48jaOHD9-qWk96f-BeA&exp=1796217166` — PROBABLE / file_name=script.html / size=UNKNOWN / page_title=한국야동 - 돌싱미시 / page_site=av19t.com / source_host=k.vdnext.com / player_context_duration=2:46 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-7100e701d5b9fe67
- `MEDIA_DATA` `None` `blob:https://p.nnvivi.site/c79df96d-43aa-46c9-b88b-f13175f5e705` — INFERRED / file_name=c79df96d-43aa-46c9-b88b-f13175f5e705 / size=UNKNOWN / page_title=한국야동 - 돌싱미시 / page_site=av19t.com / source_host= / player_context_duration=2:46 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-7100e701d5b9fe67
- `SCRIPT` `200` `blob:https://p.nnvivi.site/dd4a83eb-e98d-4a5a-99fd-1b964de05592` — PROBABLE / file_name=dd4a83eb-e98d-4a5a-99fd-1b964de05592 / size=539.82 KB (552,777 bytes) / page_title=한국야동 - 돌싱미시 / page_site=av19t.com / source_host= / player_context_duration=2:46 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-7100e701d5b9fe67

## Player

- `player-897d5dd4fc25b037` frame=frame-000003 src=`blob:https://player-v2.pongping.top/894b76bd-066b-4811-9534-de39a234be84` duration=6376.466743000042 currentTime=5468.434044 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['DPlayer', 'Hls.js']
- `player-d56fbb40115cdb40` frame=frame-000004 src=`blob:https://player-v2.pongping.top/e5a3ee79-cb08-4cfe-8f74-13601be9ea5f` duration=2811.416698999998 currentTime=2413.946692 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['DPlayer', 'Hls.js']
- `player-488204b2838ef65c` frame=frame-000005 src=`blob:https://player-v2.pongping.top/c5790886-75ee-4b01-b58c-1253f07fde3f` duration=2994.9538189999953 currentTime=2475.530114 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['DPlayer', 'Hls.js']
- `player-7f866c8894a04a57` frame=frame-000001 src=`https://k.vdnext.com/cast2/89808dde8ddb7097d421c3819bb37374/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-dd8b47e09f4f0fcf` frame=frame-000001 src=`https://k.vdnext.com/cast2/021e83f19bd51a3eaa66f894aedbb6b8/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-2cf6edc2b51bb568` frame=frame-000001 src=`https://k.vdnext.com/cast2/1a5b9312a8cb661783f108227e690a6b/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-568288acbe320e81` frame=frame-000001 src=`https://k.vdnext.com/cast2/5b6e3848fbb8874efe6df4da1a37265a/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-49c73d271ffd7e8c` frame=frame-000001 src=`https://k.vdnext.com/cast2/470cdfae215703840546aa5f10eb5d61/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-94f2e120340caf2c` frame=frame-000001 src=`https://k.vdnext.com/cast2/c9bf4f8a62c2cf9756abf67eab059546/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-4a341cfec1cf7a8f` frame=frame-000001 src=`https://k.vdnext.com/cast2/6d294c9279ba57c58efd1e62ceb40f47/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-eb22bbe718a4adc8` frame=frame-000001 src=`https://k.vdnext.com/cast2/db67c67ca18054706d559f06938b45ba/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-ec98c9cbca8f0111` frame=frame-000001 src=`https://k.vdnext.com/cast2/5a7964c958be2e3db260cfaee82de504/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-9b26877165929e56` frame=frame-000001 src=`https://k.vdnext.com/cast2/25b1947d311629cfbaa633af90c779fe/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-358e10566bd96e95` frame=frame-000001 src=`https://k.vdnext.com/cast2/f938c298cf8f2ada5d01d8dd4f88def8/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-f387e8c05dffc6f5` frame=frame-000001 src=`https://k.vdnext.com/cast2/9df077ad2a6659580dbf0734f77adb7f/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-650dd47eb8cfee7d` frame=frame-000006 src=`blob:https://p.nnvivi.site/29f11481-6149-413b-a58f-01c304958a4f` duration=1542.36 currentTime=1327.399673 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['Hls.js', 'Plyr']
- `player-28b6ce6ef7c80b55` frame=frame-000007 src=`blob:https://p.nnvivi.site/7aa6573d-e163-4b4f-984e-234e5c81a2c6` duration=690.6899999999906 currentTime=524.533979 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['Hls.js', 'Plyr']
- `player-24a2ecc4444cd8ac` frame=frame-000008 src=`blob:https://p.nnvivi.site/956292f4-7c11-4cf3-ab73-4f0abf88b6c7` duration=735.166667 currentTime=629.718645 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['Hls.js', 'Plyr']
- `player-5120bacfb2955ca7` frame=frame-000009 src=`https://k.vdnext.com/cast2/b1bb18a5d205906acf3ea5e2eb6dcd08/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-a124a61d6de7127d` frame=frame-000009 src=`https://k.vdnext.com/cast2/53e6cc240cf73c9923b9eee9cb4b9188/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-5e2658d162ecc636` frame=frame-000009 src=`https://k.vdnext.com/cast2/bc5a93cf9041c728fec817addac953b1/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-ebfa7f6b20cb6654` frame=frame-000009 src=`https://k.vdnext.com/cast2/470cdfae215703840546aa5f10eb5d61/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-5a869dbd5e0cb4ac` frame=frame-000009 src=`https://k.vdnext.com/cast2/20324356eda9d33c2f9b14e86389545e/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-4d9db520536c0a5d` frame=frame-000009 src=`https://k.vdnext.com/cast2/71226c8851ebfc0f2e6e2be6868d23f2/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-c28bfe5710f4a2f9` frame=frame-000009 src=`https://k.vdnext.com/cast2/e18baf27d5e39def41ff3aaf9fb82edf/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-bb0bb8634aabb0c3` frame=frame-000009 src=`https://k.vdnext.com/cast2/90f7237910f4ab7e523879e3162552a1/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-bbeea4e6ad6f4414` frame=frame-000009 src=`https://k.vdnext.com/cast2/870a6227746287b78c53c442f7cb393f/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-c30c84a15646f528` frame=frame-000009 src=`https://k.vdnext.com/cast2/2a7eecf6cf9022423d93f2a9a7f6ce54/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-185437a3ee545cc8` frame=frame-000009 src=`https://k.vdnext.com/cast2/b79fb98bf7f895d76780f86ba784b322/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-7c1b0e7c6b15cf76` frame=frame-000009 src=`https://k.vdnext.com/cast2/b833e884a3a90cf466e83dba17139fda/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-03fde024c4ea1452` frame=frame-000010 src=`blob:https://p.nnvivi.site/60572a0f-5b33-44b3-8078-92618caa78ff` duration=300.5832219999986 currentTime=213.838678 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['Hls.js', 'Plyr']
- `player-5b72b4f6e6d81852` frame=frame-000011 src=`https://k.vdnext.com/cast2/f880dbd476ee901f7925ad398983f192/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-05be89932433ab9c` frame=frame-000011 src=`https://k.vdnext.com/cast2/ccc8b0de581711ce028f00676bdf25b1/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-4af66508c72fa847` frame=frame-000011 src=`https://k.vdnext.com/cast2/719cce155a9b1f25f6082f7983503b02/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-090e3b5d55383713` frame=frame-000011 src=`https://k.vdnext.com/cast2/fa653ce9701645c16d25aa24fd0ecc9e/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-0f07740ab6b79d43` frame=frame-000011 src=`https://k.vdnext.com/cast2/fb65f4ca406740be7621ac97386bac52/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-dfd3154081fe6e0f` frame=frame-000011 src=`https://k.vdnext.com/cast2/d289d0dce766622905341368625fa31e/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-ff66018d410a3c72` frame=frame-000011 src=`https://k.vdnext.com/cast2/5565965effa9b8b0c7444fe94e07f149/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-bed9228c2f399b06` frame=frame-000011 src=`https://k.vdnext.com/cast2/25b1947d311629cfbaa633af90c779fe/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-4699228cb29164a0` frame=frame-000011 src=`https://k.vdnext.com/cast2/aa3fd310a07e97bbdaedb6f8a52dab55/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-1d2f569774b54c4b` frame=frame-000011 src=`https://k.vdnext.com/cast2/41e9547334f37232587c31eaba6566f6/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-1bf33da7979e082e` frame=frame-000011 src=`https://k.vdnext.com/cast2/9df077ad2a6659580dbf0734f77adb7f/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-c96247a0d790687a` frame=frame-000011 src=`https://k.vdnext.com/cast2/d0f7e7d8e8c3f4c6f4f94b8ca8268dc9/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-b97541d47e8c27d0` frame=frame-000012 src=`blob:https://p.nnvivi.site/2a031460-649f-4ddd-993a-0493397321e1` duration=1467.0565550000001 currentTime=1212.789065 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['Hls.js', 'Plyr']
- `player-62548d82a9ff53ee` frame=frame-000013 src=`https://k.vdnext.com/cast2/3efc17d83de1520d8a3aebe02b47e0dc/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-bee0629abce1cde6` frame=frame-000013 src=`https://k.vdnext.com/cast2/e9f9898bb2c0c04be65bfe3272112aef/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-758c01f513ff3d60` frame=frame-000013 src=`https://k.vdnext.com/cast2/37989c5f4ba87229d7cf72e64e657d1c/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-e9f9ffae858d6f4a` frame=frame-000013 src=`https://k.vdnext.com/cast2/ccc8b0de581711ce028f00676bdf25b1/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-0830d79a0d0d5bff` frame=frame-000013 src=`https://k.vdnext.com/cast2/78ed084773646e39702390b4f19cfbd0/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-3e3d1c3002f565b5` frame=frame-000013 src=`https://k.vdnext.com/cast2/b403457b1cb2231e85a392b3851fd81e/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-048a37d857ab168b` frame=frame-000013 src=`https://k.vdnext.com/cast2/1e8f62cf84fba23a01a7cdb0fa7ad0c5/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-efa0978690afc62f` frame=frame-000013 src=`https://k.vdnext.com/cast2/f97c29cd847096311b1d09d9f57a1302/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-f45a411ff5b85325` frame=frame-000013 src=`https://k.vdnext.com/cast2/7ebf2a20ec64bde396d85687918c4a02/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-95e3908b1f657ee7` frame=frame-000013 src=`https://k.vdnext.com/cast2/1e9b541620f63a5542ab847e1f10f3ab/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-52e37acb54b72a8d` frame=frame-000013 src=`https://k.vdnext.com/cast2/8f24cf9d03587250b6fda3d8eff395a0/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-f8cb794f2f8017bd` frame=frame-000013 src=`https://k.vdnext.com/cast2/c3bf8125116e16f5c9a6eb57680410e6/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-7100e701d5b9fe67` frame=frame-000014 src=`blob:https://p.nnvivi.site/c79df96d-43aa-46c9-b88b-f13175f5e705` duration=166.99999600000004 currentTime=145.9008 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['Hls.js', 'Plyr']

## 팝업/새 페이지 관계

- `page-00001` → `page-00002` `https://av19t.com/korea/10180` (CONFIRMED)
- `page-00001` → `page-00002` `https://av19t.com/korea/10180` (CONFIRMED)
- `page-00001` → `page-00003` `https://av19t.com/korea/12535` (CONFIRMED)
- `page-00001` → `page-00003` `https://av19t.com/korea/12535` (CONFIRMED)
- `page-00001` → `page-00004` `https://av19t.com/korea/1175` (CONFIRMED)
- `page-00001` → `page-00004` `https://av19t.com/korea/1175` (CONFIRMED)

## 패턴

- 반복 URL: 200
- 연속 번호 후보: 441
- MIME 종류: 21

## 수집 감사

- request=2572 response=2555
- request without response=17
- response without request=0
- request states={'FINISHED': 2471, 'FAILED': 100, 'RESPONSE_RECEIVED_NO_FINISH_EVENT': 1}
- sequence gaps=0
- parse errors=0
- PlayerObserver hard errors=0
- navigation skips=8
