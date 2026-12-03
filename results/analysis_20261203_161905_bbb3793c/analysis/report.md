# VideoInspector V3 분석 보고서

- 이벤트: 3813
- 사이트: 1
- 페이지/탭: 3
- 프레임: 8
- Player: 41
- 관측 리소스 인벤토리: 1094
- 리소스 유형: {'TEXT_RESOURCE': 33, 'STYLE': 84, 'IMAGE': 679, 'FONT': 42, 'SCRIPT': 158, 'API_OR_JSON': 40, 'UNKNOWN': 18, 'MEDIA_MANIFEST': 5, 'MEDIA_DATA': 9, 'SUBTITLE': 26}
- 미디어 후보 요청: 19
- 응답 단독 미디어 후보: 0
- 실패 요청: 65
- 수집 품질: GOOD
- Manifest 분석: {'manifest_count': 5, 'parsed_manifest_count': 5, 'player_linked_manifest_count': 5, 'media_mime_supported_resource_count': 0, 'non_media_resource_count': 84, 'byte_signature_verified_count': 0, 'note': 'V16 records browser-observed response metadata; it does not capture media segment bodies or claim byte-signature verification.'}
- 감사 경고: ['TRANSIENT_PLAYER_NAVIGATION_SKIPS']
- PlayerObserver hard errors: 0
- Navigation-skip events: 4

## 사이트

- `av19t.com`

## 미디어 요청 상위 후보

- `MEDIA_MANIFEST` `200` `https://k.vdnext.com/cast2/bfbe850abd9c004fea6e3e03e851d9df/v.html?tok=HgHWJnEN8neSombZ80OzsA&exp=1796282655` — PROBABLE / file_name=v.html / size=UNKNOWN / page_title=후장을 처음 맛보는 서울형님 / page_site=av19t.com / source_host=k.vdnext.com / player_context_duration=40:02 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-fa53800feae8f39a
- `MEDIA_DATA` `None` `blob:https://p.nnvivi.site/4d700bb3-8a09-4baa-bfe2-18e62aae3fd1` — INFERRED / file_name=4d700bb3-8a09-4baa-bfe2-18e62aae3fd1 / size=UNKNOWN / page_title=후장을 처음 맛보는 서울형님 / page_site=av19t.com / source_host= / player_context_duration=40:02 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-fa53800feae8f39a
- `SCRIPT` `200` `blob:https://p.nnvivi.site/ee1bb7b1-90db-4179-8756-7b6f152c92ca` — PROBABLE / file_name=ee1bb7b1-90db-4179-8756-7b6f152c92ca / size=404.30 KB (414,002 bytes) / page_title=후장을 처음 맛보는 서울형님 / page_site=av19t.com / source_host= / player_context_duration=40:02 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-fa53800feae8f39a
- `MEDIA_DATA` `206` `https://cdn.plyr.io/static/blank.mp4` — CONFIRMED / file_name=blank.mp4 / size=1.74 KB (1,777 bytes) / page_title=Loading https://av19t.com/korea / page_site=av19t.com / source_host=cdn.plyr.io / player_context_duration=40:02 / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-fa53800feae8f39a
- `MEDIA_MANIFEST` `200` `https://k.vdnext.com/cast2/4a492253925e79b377c4c30f847e2358/v.html?tok=PcY1MCMogK-JSLNZCKfCCw&exp=1796282692` — PROBABLE / file_name=v.html / size=UNKNOWN / page_title=소장) 색밝기보정 음량200%업 – MZ의 썸타는 방식 / page_site=av19t.com / source_host=k.vdnext.com / player_context_duration=20:25 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-6b19ceff1be4365e
- `MEDIA_DATA` `None` `blob:https://p.nnvivi.site/4a68f7a7-3df5-418d-a8ab-2a1b620acd49` — INFERRED / file_name=4a68f7a7-3df5-418d-a8ab-2a1b620acd49 / size=UNKNOWN / page_title=소장) 색밝기보정 음량200%업 – MZ의 썸타는 방식 / page_site=av19t.com / source_host= / player_context_duration=20:25 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-6b19ceff1be4365e
- `SCRIPT` `200` `blob:https://p.nnvivi.site/bf1e227d-c51f-4ab8-bcd3-23da099b0b7d` — PROBABLE / file_name=bf1e227d-c51f-4ab8-bcd3-23da099b0b7d / size=404.30 KB (414,002 bytes) / page_title=소장) 색밝기보정 음량200%업 – MZ의 썸타는 방식 / page_site=av19t.com / source_host= / player_context_duration=20:25 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-6b19ceff1be4365e
- `MEDIA_DATA` `206` `https://linencove681.site/s/cast2/4a492253925e79b377c4c30f847e2358/ODkwYS12MDA1NDI.xml` — PROBABLE / file_name=ODkwYS12MDA1NDI.xml / size=312.50 KB (320,000 bytes) / page_title=소장) 색밝기보정 음량200%업 – MZ의 썸타는 방식 / page_site=av19t.com / source_host=linencove681.site / player_context_duration=20:25 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=STRONG_DIRECT_CANDIDATE / player=player-6b19ceff1be4365e
- `MEDIA_DATA` `206` `https://cdn.plyr.io/static/blank.mp4` — CONFIRMED / file_name=blank.mp4 / size=1.74 KB (1,777 bytes) / page_title=Loading https://av19t.com/bbs/best.php / page_site=av19t.com / source_host=cdn.plyr.io / player_context_duration=20:25 / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-6b19ceff1be4365e
- `MEDIA_MANIFEST` `200` `https://k.vdnext.com/cast2/550aa38d25a157b2b2ee95508178ab84/v.html?tok=y4j6K7XaCI6Ekc5wfGxMCw&exp=1796282733` — PROBABLE / file_name=v.html / size=UNKNOWN / page_title=윤드로저 26호 강혜림 2편 / page_site=av19t.com / source_host=k.vdnext.com / player_context_duration=24:06 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-1bae09640f9070a7
- `MEDIA_DATA` `None` `blob:https://p.nnvivi.site/8a560704-ca7a-478b-b25e-59271845044b` — INFERRED / file_name=8a560704-ca7a-478b-b25e-59271845044b / size=UNKNOWN / page_title=윤드로저 26호 강혜림 2편 / page_site=av19t.com / source_host= / player_context_duration=24:06 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-1bae09640f9070a7
- `SCRIPT` `200` `blob:https://p.nnvivi.site/1ab57392-a1ba-4b82-82d8-862a8543ea78` — PROBABLE / file_name=1ab57392-a1ba-4b82-82d8-862a8543ea78 / size=404.30 KB (414,002 bytes) / page_title=윤드로저 26호 강혜림 2편 / page_site=av19t.com / source_host= / player_context_duration=24:06 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-1bae09640f9070a7
- `MEDIA_DATA` `206` `https://cdn.plyr.io/static/blank.mp4` — CONFIRMED / file_name=blank.mp4 / size=1.74 KB (1,777 bytes) / page_title=Loading https://av19t.com/bbs/search.php?sfl=wr_subject%7C%7Cwr_content&sop=and&rows=24&onetable=&page=1&stx=%EC%B9%B4%EC%82%AC%EB%85%B8%EB%B0%94 / page_site=av19t.com / source_host=cdn.plyr.io / player_context_duration=24:06 / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-1bae09640f9070a7
- `MEDIA_MANIFEST` `200` `https://k.vdnext.com/n6/jm/v/eb2684213dgogo/script.html?tok=yAP5_czclsgbcgNriDMYXw&exp=1796296865` — PROBABLE / file_name=script.html / size=UNKNOWN / page_title=온동네방네 여자들을 후리고 다니는 카사노바 남-335 / page_site=av19t.com / source_host=k.vdnext.com / player_context_duration=8:41 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-fd42b33ca770d031
- `MEDIA_DATA` `None` `blob:https://p.nnvivi.site/792aef77-5006-484a-b968-4f78fea632ec` — INFERRED / file_name=792aef77-5006-484a-b968-4f78fea632ec / size=UNKNOWN / page_title=온동네방네 여자들을 후리고 다니는 카사노바 남-335 / page_site=av19t.com / source_host= / player_context_duration=8:41 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-fd42b33ca770d031
- `SCRIPT` `200` `blob:https://p.nnvivi.site/1dcd1cf3-2325-4aea-955a-4eee8c77b9b1` — PROBABLE / file_name=1dcd1cf3-2325-4aea-955a-4eee8c77b9b1 / size=539.82 KB (552,777 bytes) / page_title=온동네방네 여자들을 후리고 다니는 카사노바 남-335 / page_site=av19t.com / source_host= / player_context_duration=8:41 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-fd42b33ca770d031
- `MEDIA_MANIFEST` `200` `https://k.vdnext.com/n6/make/12aa70ede1d4bb1dcebf28ac60b36c47/script.html?tok=gsQJ2GkPckRwkhNsTnDp-w&exp=1796296891` — PROBABLE / file_name=script.html / size=UNKNOWN / page_title=한국야동 - 돌싱미시 / page_site=av19t.com / source_host=k.vdnext.com / player_context_duration=2:47 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-bcc88f627722038e
- `MEDIA_DATA` `None` `blob:https://p.nnvivi.site/06cd9184-2208-470d-8049-1740314c22d3` — INFERRED / file_name=06cd9184-2208-470d-8049-1740314c22d3 / size=UNKNOWN / page_title=한국야동 - 돌싱미시 / page_site=av19t.com / source_host= / player_context_duration=2:47 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-bcc88f627722038e
- `SCRIPT` `200` `blob:https://p.nnvivi.site/973f34a9-9672-452e-bd37-1915c747632a` — PROBABLE / file_name=973f34a9-9672-452e-bd37-1915c747632a / size=539.82 KB (552,777 bytes) / page_title=한국야동 - 돌싱미시 / page_site=av19t.com / source_host= / player_context_duration=2:47 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-bcc88f627722038e

## Player

- `player-7f866c8894a04a57` frame=frame-000001 src=`https://k.vdnext.com/cast2/81f7a168ec6102900e5c4041a55a1876/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-dd8b47e09f4f0fcf` frame=frame-000001 src=`https://k.vdnext.com/cast2/bdb2da9f56c210017cc3f131acfd541b/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-2cf6edc2b51bb568` frame=frame-000001 src=`https://k.vdnext.com/cast2/9251206a7a64eb24e3a6f3e80d77aaec/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-568288acbe320e81` frame=frame-000001 src=`https://k.vdnext.com/cast2/731df30a8d05289e71e1b926bb56f044/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-49c73d271ffd7e8c` frame=frame-000001 src=`https://k.vdnext.com/cast2/72d1d2d00281023e6cd3a1a935f3308d/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-94f2e120340caf2c` frame=frame-000001 src=`https://k.vdnext.com/cast2/8241845baa823f7f51f0cd9d76d4fc2c/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-4a341cfec1cf7a8f` frame=frame-000001 src=`https://k.vdnext.com/cast2/870a6227746287b78c53c442f7cb393f/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-eb22bbe718a4adc8` frame=frame-000001 src=`https://k.vdnext.com/cast2/0764be870d441f91234e53fefb810e3e/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-ec98c9cbca8f0111` frame=frame-000001 src=`https://k.vdnext.com/cast2/65694d6ea892153c88d2c8ba0aee5975/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-9b26877165929e56` frame=frame-000001 src=`https://k.vdnext.com/cast2/367bfd9416a0bb45babeb5ba5a4a7862/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-358e10566bd96e95` frame=frame-000001 src=`https://k.vdnext.com/cast2/4cb9f6c9e8b960dfe48ff46642def96d/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-f387e8c05dffc6f5` frame=frame-000001 src=`https://k.vdnext.com/cast2/2613cb0723a6ed50096189be0cadb3a2/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-fa53800feae8f39a` frame=frame-000002 src=`blob:https://p.nnvivi.site/4d700bb3-8a09-4baa-bfe2-18e62aae3fd1` duration=2402.166667 currentTime=1901.28459 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['Hls.js', 'Plyr']
- `player-6b19ceff1be4365e` frame=frame-000003 src=`blob:https://p.nnvivi.site/4a68f7a7-3df5-418d-a8ab-2a1b620acd49` duration=1225.733333 currentTime=999.348059 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['Hls.js', 'Plyr']
- `player-1bae09640f9070a7` frame=frame-000004 src=`blob:https://p.nnvivi.site/8a560704-ca7a-478b-b25e-59271845044b` duration=1446.2114329999729 currentTime=1299.952626 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['Hls.js', 'Plyr']
- `player-0d4b75650c383d4e` frame=frame-000005 src=`https://k.vdnext.com/cast2/e8e3e3879b9ee72b3b5d4de40d2ed517/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-57f3d9f776fa5b45` frame=frame-000005 src=`https://k.vdnext.com/cast2/7f91ee3555f95633a8f1e491cd8fd0a8/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-a53f9f62c22bc16b` frame=frame-000005 src=`https://k.vdnext.com/cast2/b6504ff6392847b52364f04653ecb73f/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-c28edbb393995f6f` frame=frame-000005 src=`https://k.vdnext.com/cast2/14c7267a0ecf47c67a76bbef460b2b93/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-7a5469e9e7db0ec8` frame=frame-000005 src=`https://k.vdnext.com/cast2/f97c29cd847096311b1d09d9f57a1302/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-1d7aa7bb0a062b93` frame=frame-000005 src=`https://k.vdnext.com/cast2/db67c67ca18054706d559f06938b45ba/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-10be3a5e849a28df` frame=frame-000005 src=`https://k.vdnext.com/cast2/aa3fd310a07e97bbdaedb6f8a52dab55/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-d72f389cd7429f13` frame=frame-000005 src=`https://k.vdnext.com/cast2/5568d36a65ffdfe44e1c4125abd95d07/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-95136445b418d1f2` frame=frame-000005 src=`https://k.vdnext.com/cast2/e506b9515f4933b4e3c53d0296dad483/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-51156845dba833e0` frame=frame-000005 src=`https://k.vdnext.com/cast2/6639804120580736a655856766929a39/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-86cb4de6bcee70ac` frame=frame-000005 src=`https://k.vdnext.com/cast2/196c3df1cac364c1bd969093fd381d45/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-43b529b65797284a` frame=frame-000005 src=`https://k.vdnext.com/cast2/ad7830cc449b5d57147595db380b3451/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-fd42b33ca770d031` frame=frame-000006 src=`blob:https://p.nnvivi.site/792aef77-5006-484a-b968-4f78fea632ec` duration=521.7916820000003 currentTime=480.077703 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['Hls.js', 'Plyr']
- `player-24bcdfeafb25f9f6` frame=frame-000007 src=`https://k.vdnext.com/cast2/72ad11e9415c30ffb3147987634d7029/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-0ddadf109cb5d21c` frame=frame-000007 src=`https://k.vdnext.com/cast2/34ad2d0deba15251824967ce14d8df8e/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-afe6496b3cb6a0f8` frame=frame-000007 src=`https://k.vdnext.com/cast2/09dc99ac840b172b4461cf38443483b4/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-7177c583c0be499b` frame=frame-000007 src=`https://k.vdnext.com/cast2/63ba1f0180a532845ddfefc3ccf0c472/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-769e43424d560c3e` frame=frame-000007 src=`https://k.vdnext.com/cast2/1995e99de53f9ba1cb9d72f94acb7262/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-f672fb12c8e99772` frame=frame-000007 src=`https://k.vdnext.com/cast2/57259d4000dd0854bfa2924167352c75/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-d25c5642d0b7dc7f` frame=frame-000007 src=`https://k.vdnext.com/cast2/58280695b0c8435ea6342c173438c088/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-22009f56a0b8feba` frame=frame-000007 src=`https://k.vdnext.com/cast2/273988484a1b96d46e25f754d6686728/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-8cc8f93167af968c` frame=frame-000007 src=`https://k.vdnext.com/cast2/ab016f033d78ba06632298fe6add10bd/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-3e75b0a0dabd28ea` frame=frame-000007 src=`https://k.vdnext.com/cast2/57b9ca2dc43fbb6285915cc90eabf7d8/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-75fd829b2fc2b329` frame=frame-000007 src=`https://k.vdnext.com/cast2/38afcc675516ca173a56f88b0003017b/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-f9ffc8877ec6aad5` frame=frame-000007 src=`https://k.vdnext.com/cast2/514d99e7d4ca0f6ea71b31f726f63df7/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-bcc88f627722038e` frame=frame-000008 src=`blob:https://p.nnvivi.site/06cd9184-2208-470d-8049-1740314c22d3` duration=167.021333 currentTime=162.672564 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['Hls.js', 'Plyr']

## 팝업/새 페이지 관계

- `page-00001` → `page-00002` `https://av19t.com/korea/14917` (CONFIRMED)
- `page-00001` → `page-00002` `https://av19t.com/korea/14917` (CONFIRMED)
- `page-00001` → `page-00003` `https://av19t.com/korea/1175` (CONFIRMED)
- `page-00001` → `page-00003` `https://av19t.com/korea/1175` (CONFIRMED)

## 패턴

- 반복 URL: 200
- 연속 번호 후보: 173
- MIME 종류: 19

## 수집 감사

- request=1094 response=1076
- request without response=18
- response without request=0
- request states={'FINISHED': 1027, 'RESPONSE_RECEIVED_NO_FINISH_EVENT': 2, 'FAILED': 65}
- sequence gaps=0
- parse errors=0
- PlayerObserver hard errors=0
- navigation skips=4


## 분석 범위 및 완료 상태

- 전체 상태: **REVIEW_REQUIRED**
- 원본 JSONL: 25/25개 읽음
- 파싱 이벤트: 3,813개
- 원본 파일 용량: 6.54 MB (6,861,311 bytes)
- JSON 파싱 오류: 0개
- Sequence 누락/중복/공백: 0 / 0 / 0

### 분석 항목별 상태

- **COMPLETE** — 원본 JSONL 파일 읽기: {"files_found": 25, "files_read": 25, "events_parsed": 3813, "bytes_read_from_files": 6861311, "line_count_including_blank": 3813}
- **COMPLETE** — JSON 파싱: {"errors": 0}
- **COMPLETE** — 이벤트 순서/중복 검증: {"sequence_gaps": 0, "duplicate_sequence_values": 0, "events_without_sequence": 0}
- **PARTIAL** — 네트워크 요청·응답 상관관계: {"requests": 1094, "responses": 1076}
- **COMPLETE** — 플레이어 및 Manifest 분석: {"players": 41, "manifest_count": 5, "parsed_manifests": 5}
- **NOT_PERFORMED** — 실제 파일 바이트/무결성 검증: {"reason": "V19/V20 관찰 데이터에는 미디어 세그먼트 본문 및 완성 파일 바이트 검증이 포함되지 않음"}
- **NOT_PERFORMED** — 실제 다운로드 실행: {"reason": "분석 단계에서는 다운로드 실행 여부를 검증하지 않음"}

### 실제 영상/미디어 파일 정보

| 구분 | 파일명 | URL 경로 | 크기 | MIME | 코덱 | 해상도 | HTTP | 플레이어 | 후보 판정 | 실제 다운로드 테스트 |
|---|---|---|---:|---|---|---|---:|---|---|---|
| MEDIA_MANIFEST | v.html | /cast2/bfbe850abd9c004fea6e3e03e851d9df/v.html | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-fa53800feae8f39a | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 4d700bb3-8a09-4baa-bfe2-18e62aae3fd1 | https://p.nnvivi.site/4d700bb3-8a09-4baa-bfe2-18e62aae3fd1 | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | player-fa53800feae8f39a | WEAK_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | blank.mp4 | /static/blank.mp4 | 1.74 KB (1,777 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 206 | player-fa53800feae8f39a | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | v.html | /cast2/4a492253925e79b377c4c30f847e2358/v.html | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-6b19ceff1be4365e | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 4a68f7a7-3df5-418d-a8ab-2a1b620acd49 | https://p.nnvivi.site/4a68f7a7-3df5-418d-a8ab-2a1b620acd49 | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | player-6b19ceff1be4365e | WEAK_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | ODkwYS12MDA1NDI.xml | /s/cast2/4a492253925e79b377c4c30f847e2358/ODkwYS12MDA1NDI.xml | 312.50 KB (320,000 bytes) | application/xml | UNKNOWN | UNKNOWN | 206 | player-6b19ceff1be4365e | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | blank.mp4 | /static/blank.mp4 | 1.74 KB (1,777 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 206 | player-6b19ceff1be4365e | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | v.html | /cast2/550aa38d25a157b2b2ee95508178ab84/v.html | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-1bae09640f9070a7 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 8a560704-ca7a-478b-b25e-59271845044b | https://p.nnvivi.site/8a560704-ca7a-478b-b25e-59271845044b | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | player-1bae09640f9070a7 | WEAK_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | blank.mp4 | /static/blank.mp4 | 1.74 KB (1,777 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 206 | player-1bae09640f9070a7 | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | script.html | /n6/jm/v/eb2684213dgogo/script.html | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-fd42b33ca770d031 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 792aef77-5006-484a-b968-4f78fea632ec | https://p.nnvivi.site/792aef77-5006-484a-b968-4f78fea632ec | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | player-fd42b33ca770d031 | WEAK_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | script.html | /n6/make/12aa70ede1d4bb1dcebf28ac60b36c47/script.html | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-bcc88f627722038e | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 06cd9184-2208-470d-8049-1740314c22d3 | https://p.nnvivi.site/06cd9184-2208-470d-8049-1740314c22d3 | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | player-bcc88f627722038e | WEAK_CANDIDATE | NOT_PERFORMED |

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
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조

### 추가 분석이 필요한 내용 및 다음에 필요한 데이터

#### 1. 우선순위 HIGH
- 현재 근거: Manifest가 수집/파싱됨
- 미확인/부족: Manifest 선언 리소스 5150개 중 미관측 5051개; 응답 MIME은 바이트 서명 검증이 아님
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
| `events_0001.jsonl` | READ | 3.63 KB (3,722 bytes) | 12 |
| `sites\av19t.com\bbs_best.php__0a9d9106c7\events_0001.jsonl` | READ | 132.19 KB (135,367 bytes) | 80 |
| `sites\av19t.com\bbs_best.php__30fa16b8a8\events_0001.jsonl` | READ | 187.28 KB (191,770 bytes) | 135 |
| `sites\av19t.com\bbs_best.php__335fae254f\events_0001.jsonl` | READ | 142.70 KB (146,122 bytes) | 113 |
| `sites\av19t.com\bbs_best.php__4e8b648b9f\events_0001.jsonl` | READ | 23.16 KB (23,718 bytes) | 16 |
| `sites\av19t.com\bbs_best.php__defa6732cc\events_0001.jsonl` | READ | 139.34 KB (142,686 bytes) | 87 |
| `sites\av19t.com\bbs_search.php__176765acf7\events_0001.jsonl` | READ | 165.09 KB (169,049 bytes) | 100 |
| `sites\av19t.com\bbs_search.php__3762134997\events_0001.jsonl` | READ | 57.43 KB (58,809 bytes) | 48 |
| `sites\av19t.com\bbs_search.php__419144c881\events_0001.jsonl` | READ | 182.25 KB (186,625 bytes) | 118 |
| `sites\av19t.com\bbs_search.php__5a280d6c3d\events_0001.jsonl` | READ | 37.11 KB (38,005 bytes) | 31 |
| `sites\av19t.com\bbs_search.php__bcabbfbcd3\events_0001.jsonl` | READ | 84.37 KB (86,398 bytes) | 52 |
| `sites\av19t.com\bbs_search.php__c3492f95d5\events_0001.jsonl` | READ | 71.77 KB (73,489 bytes) | 43 |
| `sites\av19t.com\bbs_search.php__ec93ef0854\events_0001.jsonl` | READ | 219.94 KB (225,222 bytes) | 142 |
| `sites\av19t.com\korea_109759__fed11519c0\events_0001.jsonl` | READ | 587.32 KB (601,411 bytes) | 299 |
| `sites\av19t.com\korea_109759__fed11519c0\events_0002.jsonl` | READ | 467.02 KB (478,229 bytes) | 197 |
| `sites\av19t.com\korea_109760__86cf8f4eca\events_0001.jsonl` | READ | 362.59 KB (371,293 bytes) | 277 |
| `sites\av19t.com\korea_109760__86cf8f4eca\events_0002.jsonl` | READ | 592.18 KB (606,395 bytes) | 128 |
| `sites\av19t.com\korea_109760__86cf8f4eca\events_0003.jsonl` | READ | 370.21 KB (379,093 bytes) | 162 |
| `sites\av19t.com\korea_1175__5c5c37ec02\events_0001.jsonl` | READ | 576.18 KB (590,009 bytes) | 352 |
| `sites\av19t.com\korea_14917__d46d3a9e36\events_0001.jsonl` | READ | 547.47 KB (560,605 bytes) | 328 |
| `sites\av19t.com\korea_84574__bbe33ef4fb\events_0001.jsonl` | READ | 598.68 KB (613,047 bytes) | 292 |
| `sites\av19t.com\korea_84574__bbe33ef4fb\events_0002.jsonl` | READ | 475.67 KB (487,090 bytes) | 243 |
| `sites\av19t.com\korea__d3d58068fd\events_0001.jsonl` | READ | 599.53 KB (613,918 bytes) | 491 |
| `sites\av19t.com\korea__d3d58068fd\events_0002.jsonl` | READ | 70.45 KB (72,143 bytes) | 57 |
| `sites\av19t.com\root__cfc9cc12e2\events_0001.jsonl` | READ | 6.93 KB (7,096 bytes) | 10 |
