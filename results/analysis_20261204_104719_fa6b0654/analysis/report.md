# VideoInspector V3 분석 보고서

- 이벤트: 3625
- 사이트: 2
- 페이지/탭: 4
- 프레임: 11
- Player: 41
- 관측 리소스 인벤토리: 990
- 리소스 유형: {'TEXT_RESOURCE': 34, 'STYLE': 87, 'IMAGE': 556, 'FONT': 36, 'SCRIPT': 202, 'API_OR_JSON': 29, 'UNKNOWN': 15, 'MEDIA_MANIFEST': 5, 'SUBTITLE': 19, 'MEDIA_DATA': 7}
- 미디어 후보 요청: 17
- 응답 단독 미디어 후보: 0
- 실패 요청: 43
- 수집 품질: GOOD
- Manifest 분석: {'manifest_count': 5, 'parsed_manifest_count': 5, 'player_linked_manifest_count': 5, 'media_mime_supported_resource_count': 0, 'non_media_resource_count': 69, 'byte_signature_verified_count': 0, 'note': 'V16 records browser-observed response metadata; it does not capture media segment bodies or claim byte-signature verification.'}
- 감사 경고: ['TRANSIENT_PLAYER_NAVIGATION_SKIPS']
- PlayerObserver hard errors: 0
- Navigation-skip events: 1

## 사이트

- `av19t.com`
- `new-tab-page`

## 미디어 요청 상위 후보

- `MEDIA_MANIFEST` `200` `https://k.vdnext.com/cast2/11696f29835857d842fb10c7d6d16e13/v.html?tok=cptkY7_xE9UveDZ660QYFg&exp=1796349159` — PROBABLE / file_name=v.html / size=UNKNOWN / page_title=지가 더 좋아하는 육덕녀 / page_site=av19t.com / source_host=k.vdnext.com / player_context_duration=4:58 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-fa53800feae8f39a
- `MEDIA_DATA` `None` `blob:https://p.nnvivi.site/a65b0a9c-4da2-4d19-ba13-9df2248a6d01` — INFERRED / file_name=a65b0a9c-4da2-4d19-ba13-9df2248a6d01 / size=UNKNOWN / page_title=지가 더 좋아하는 육덕녀 / page_site=av19t.com / source_host= / player_context_duration=4:58 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-fa53800feae8f39a
- `SCRIPT` `200` `blob:https://p.nnvivi.site/96819390-59fc-405b-8d10-c27ef6d3d799` — PROBABLE / file_name=96819390-59fc-405b-8d10-c27ef6d3d799 / size=404.30 KB (414,002 bytes) / page_title=지가 더 좋아하는 육덕녀 / page_site=av19t.com / source_host= / player_context_duration=4:58 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-fa53800feae8f39a
- `MEDIA_DATA` `206` `https://cdn.plyr.io/static/blank.mp4` — CONFIRMED / file_name=blank.mp4 / size=1.74 KB (1,777 bytes) / page_title=Loading https://av19t.com/korea / page_site=av19t.com / source_host=cdn.plyr.io / player_context_duration=4:58 / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-fa53800feae8f39a
- `MEDIA_MANIFEST` `200` `https://k.vdnext.com/cast2/31a717c497c61d43633c1033d693163d/v.html?tok=yF7X-yUuVVRgz0ht-XGs-w&exp=1796349218` — PROBABLE / file_name=v.html / size=UNKNOWN / page_title=사육 당하는 노예 여친 02 / page_site=av19t.com / source_host=k.vdnext.com / player_context_duration=10:15 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-6b19ceff1be4365e
- `MEDIA_DATA` `None` `blob:https://p.nnvivi.site/c4bf0785-0f31-42da-b4df-36d2008f7c65` — INFERRED / file_name=c4bf0785-0f31-42da-b4df-36d2008f7c65 / size=UNKNOWN / page_title=사육 당하는 노예 여친 02 / page_site=av19t.com / source_host= / player_context_duration=10:15 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-6b19ceff1be4365e
- `SCRIPT` `200` `blob:https://p.nnvivi.site/8cc61368-6759-407d-84f5-1e77abd835a4` — PROBABLE / file_name=8cc61368-6759-407d-84f5-1e77abd835a4 / size=404.30 KB (414,002 bytes) / page_title=사육 당하는 노예 여친 02 / page_site=av19t.com / source_host= / player_context_duration=10:15 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-6b19ceff1be4365e
- `MEDIA_DATA` `206` `https://cdn.plyr.io/static/blank.mp4` — CONFIRMED / file_name=blank.mp4 / size=1.74 KB (1,777 bytes) / page_title=Loading https://av19t.com/bbs/best.php / page_site=av19t.com / source_host=cdn.plyr.io / player_context_duration=10:15 / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-6b19ceff1be4365e
- `MEDIA_MANIFEST` `200` `https://k.vdnext.com/cast/03dd91d66ff4299e62a1a222270770e9/v.html?tok=wLX1wd_5tvd0JvhV4fYhIQ&exp=1796363344` — PROBABLE / file_name=v.html / size=UNKNOWN / page_title=직장상사 상견녀 ☆ 풀버젼 / page_site=av19t.com / source_host=k.vdnext.com / player_context_duration=31:56 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-d3fd92f4df08e8c4
- `MEDIA_DATA` `None` `blob:https://p.nnvivi.site/af47bad6-f82b-4054-a013-6eed3fcbdba4` — INFERRED / file_name=af47bad6-f82b-4054-a013-6eed3fcbdba4 / size=UNKNOWN / page_title=직장상사 상견녀 ☆ 풀버젼 / page_site=av19t.com / source_host= / player_context_duration=31:56 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-d3fd92f4df08e8c4
- `SCRIPT` `200` `blob:https://p.nnvivi.site/49434a6b-efa7-4233-9511-ff88e1e867be` — PROBABLE / file_name=49434a6b-efa7-4233-9511-ff88e1e867be / size=539.82 KB (552,777 bytes) / page_title=직장상사 상견녀 ☆ 풀버젼 / page_site=av19t.com / source_host= / player_context_duration=31:56 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-d3fd92f4df08e8c4
- `MEDIA_MANIFEST` `200` `https://k.vdnext.com/n6/make/84f889bdc509d1b548ea1f9cdd21aa65/script.html?tok=rOanLdOV9MXaeL4Zz47udQ&exp=1796363390` — PROBABLE / file_name=script.html / size=UNKNOWN / page_title=남친있는 육덕섹파 뒷치기 1 - 7탄 / page_site=av19t.com / source_host=k.vdnext.com / player_context_duration=17:28 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-fd42b33ca770d031
- `MEDIA_DATA` `None` `blob:https://p.nnvivi.site/e0b0a0e5-f70c-4907-92ba-800f094cf824` — INFERRED / file_name=e0b0a0e5-f70c-4907-92ba-800f094cf824 / size=UNKNOWN / page_title=남친있는 육덕섹파 뒷치기 1 - 7탄 / page_site=av19t.com / source_host= / player_context_duration=17:28 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-fd42b33ca770d031
- `SCRIPT` `200` `blob:https://p.nnvivi.site/53e84d88-f234-426c-bd63-6d2e626764a3` — PROBABLE / file_name=53e84d88-f234-426c-bd63-6d2e626764a3 / size=539.82 KB (552,777 bytes) / page_title=남친있는 육덕섹파 뒷치기 1 - 7탄 / page_site=av19t.com / source_host= / player_context_duration=17:28 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-fd42b33ca770d031
- `MEDIA_MANIFEST` `200` `https://k.vdnext.com/n6/make/8f311423261d8d8f910238bd233904ac/script.html?tok=tQgnYLSVZ3wHXoZVBkSGdg&exp=1796363424` — PROBABLE / file_name=script.html / size=UNKNOWN / page_title=한국야동 - 남친있는 육덕년 왁싱 시키고 섹스하기 / page_site=av19t.com / source_host=k.vdnext.com / player_context_duration=5:33 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-bcc88f627722038e
- `MEDIA_DATA` `None` `blob:https://p.nnvivi.site/0e831fc1-1e2a-43ab-a6fb-d66354b26ea5` — INFERRED / file_name=0e831fc1-1e2a-43ab-a6fb-d66354b26ea5 / size=UNKNOWN / page_title=한국야동 - 남친있는 육덕년 왁싱 시키고 섹스하기 / page_site=av19t.com / source_host= / player_context_duration=5:33 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-bcc88f627722038e
- `SCRIPT` `200` `blob:https://p.nnvivi.site/8cbe85a3-c389-47cc-b9e5-78f3ec85c210` — PROBABLE / file_name=8cbe85a3-c389-47cc-b9e5-78f3ec85c210 / size=539.82 KB (552,777 bytes) / page_title=한국야동 - 남친있는 육덕년 왁싱 시키고 섹스하기 / page_site=av19t.com / source_host= / player_context_duration=5:33 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-bcc88f627722038e

## Player

- `player-7f866c8894a04a57` frame=frame-000001 src=`https://k.vdnext.com/cast2/bc576cd93954e0f31f066ec59a277449/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-dd8b47e09f4f0fcf` frame=frame-000001 src=`https://k.vdnext.com/cast2/870a6227746287b78c53c442f7cb393f/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-2cf6edc2b51bb568` frame=frame-000001 src=`https://k.vdnext.com/cast2/0cfb7fc0ef1ba77a5fdc065483d0f5b5/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-568288acbe320e81` frame=frame-000001 src=`https://k.vdnext.com/cast2/829090a724b3884e6522739feec42705/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-49c73d271ffd7e8c` frame=frame-000001 src=`https://k.vdnext.com/cast2/d0f7e7d8e8c3f4c6f4f94b8ca8268dc9/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-94f2e120340caf2c` frame=frame-000001 src=`https://k.vdnext.com/cast2/fd0fb9dcba11302c26f063a7884e9bcd/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-4a341cfec1cf7a8f` frame=frame-000001 src=`https://k.vdnext.com/cast2/3b2b05e478ddd5ff0d143346a07ac8c4/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-eb22bbe718a4adc8` frame=frame-000001 src=`https://k.vdnext.com/cast2/0cda26dcfb0c03d69382c85352a0821b/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-ec98c9cbca8f0111` frame=frame-000001 src=`https://k.vdnext.com/cast2/2c28b6b844c2c5eada96de63762a4fc7/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-9b26877165929e56` frame=frame-000001 src=`https://k.vdnext.com/cast2/0d7cd7d2995ff10bf0b6be9bbeb4cb10/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-358e10566bd96e95` frame=frame-000001 src=`https://k.vdnext.com/cast2/3d76ee1d5a9f29bf2848722e91b2a758/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-f387e8c05dffc6f5` frame=frame-000001 src=`https://k.vdnext.com/cast2/5000878c445646feae3787c2870dd496/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-fa53800feae8f39a` frame=frame-000002 src=`blob:https://p.nnvivi.site/a65b0a9c-4da2-4d19-ba13-9df2248a6d01` duration=None currentTime=0 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['Hls.js', 'Plyr']
- `player-6b19ceff1be4365e` frame=frame-000003 src=`blob:https://p.nnvivi.site/c4bf0785-0f31-42da-b4df-36d2008f7c65` duration=615.64 currentTime=517.156837 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['Hls.js', 'Plyr']
- `player-d3fd92f4df08e8c4` frame=frame-000004 src=`blob:https://p.nnvivi.site/af47bad6-f82b-4054-a013-6eed3fcbdba4` duration=1916.666667 currentTime=1841.040326 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['Hls.js', 'Plyr']
- `player-0d4b75650c383d4e` frame=frame-000005 src=`https://k.vdnext.com/cast2/cd0318e8ed553657fc45546694bd4631/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-57f3d9f776fa5b45` frame=frame-000005 src=`https://k.vdnext.com/cast2/7ebf2a20ec64bde396d85687918c4a02/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-a53f9f62c22bc16b` frame=frame-000005 src=`https://k.vdnext.com/cast2/bd3ac808ba754531e95c6096a8b22b13/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-c28edbb393995f6f` frame=frame-000005 src=`https://k.vdnext.com/cast2/14eb3c5d163af0ad26f2596f5c4f3423/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-7a5469e9e7db0ec8` frame=frame-000005 src=`https://k.vdnext.com/cast2/3b2b05e478ddd5ff0d143346a07ac8c4/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-1d7aa7bb0a062b93` frame=frame-000005 src=`https://k.vdnext.com/cast2/af7c643fe414764708133b7317928f72/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-10be3a5e849a28df` frame=frame-000005 src=`https://k.vdnext.com/cast2/bb43654b99aad1bacba554a64efd9f86/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-d72f389cd7429f13` frame=frame-000005 src=`https://k.vdnext.com/cast2/8cb968cc3c41f844e4fdc7b452a2d9c3/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-95136445b418d1f2` frame=frame-000005 src=`https://k.vdnext.com/cast2/0a99269c2efa7601540f203623b6ab44/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-51156845dba833e0` frame=frame-000005 src=`https://k.vdnext.com/cast2/b175a42c5fa5deb1123f73230e9c9367/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-86cb4de6bcee70ac` frame=frame-000005 src=`https://k.vdnext.com/cast2/dc2037d86881a7f710fff934412a6adf/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-43b529b65797284a` frame=frame-000005 src=`https://k.vdnext.com/cast2/8a062b5a4b61a4eb511948158152d1ac/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-fd42b33ca770d031` frame=frame-000006 src=`blob:https://p.nnvivi.site/e0b0a0e5-f70c-4907-92ba-800f094cf824` duration=1048.623181000002 currentTime=968.54167 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['Hls.js', 'Plyr']
- `player-24bcdfeafb25f9f6` frame=frame-000007 src=`https://k.vdnext.com/cast2/9cae9ba4a312353e8cbcd0613d63ccb8/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-0ddadf109cb5d21c` frame=frame-000007 src=`https://k.vdnext.com/cast2/b72b3956f8c326d42279a01c32115ab4/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-afe6496b3cb6a0f8` frame=frame-000007 src=`https://k.vdnext.com/cast2/6edbb102d459107a52136c6824c5f41a/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-7177c583c0be499b` frame=frame-000007 src=`https://k.vdnext.com/cast2/4559df22186e759cafdb0d2c40b9dc8b/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-769e43424d560c3e` frame=frame-000007 src=`https://k.vdnext.com/cast2/f44c1f29588881b1f86870ff76e828bb/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-f672fb12c8e99772` frame=frame-000007 src=`https://k.vdnext.com/cast2/57b9ca2dc43fbb6285915cc90eabf7d8/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-d25c5642d0b7dc7f` frame=frame-000007 src=`https://k.vdnext.com/cast2/2f378e08fbba174a54915f37cc46594b/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-22009f56a0b8feba` frame=frame-000007 src=`https://k.vdnext.com/cast2/ab4fb4b0e3318071a25a6150516731bf/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-8cc8f93167af968c` frame=frame-000007 src=`https://k.vdnext.com/cast2/ac1bb6391a5bc745dd60ce467f5212c7/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-3e75b0a0dabd28ea` frame=frame-000007 src=`https://k.vdnext.com/cast2/196c3df1cac364c1bd969093fd381d45/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-75fd829b2fc2b329` frame=frame-000007 src=`https://k.vdnext.com/cast2/2c28b6b844c2c5eada96de63762a4fc7/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-f9ffc8877ec6aad5` frame=frame-000007 src=`https://k.vdnext.com/cast2/af906c46b2011a2505d4c731e3288988/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-bcc88f627722038e` frame=frame-000008 src=`blob:https://p.nnvivi.site/0e831fc1-1e2a-43ab-a6fb-d66354b26ea5` duration=333.83332099999996 currentTime=298.441406 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['Hls.js', 'Plyr']

## 팝업/새 페이지 관계

- `page-00001` → `page-00002` `https://av19t.com/korea/13` (CONFIRMED)
- `page-00001` → `page-00002` `https://av19t.com/korea/13` (CONFIRMED)
- `page-00001` → `page-00003` `https://av19t.com/korea/644` (CONFIRMED)
- `page-00001` → `page-00003` `https://av19t.com/korea/644` (CONFIRMED)

## 패턴

- 반복 URL: 200
- 연속 번호 후보: 99
- MIME 종류: 20

## 수집 감사

- request=990 response=982
- request without response=8
- response without request=0
- request states={'FINISHED': 947, 'FAILED': 43}
- sequence gaps=0
- parse errors=0
- PlayerObserver hard errors=0
- navigation skips=1


## 분석 범위 및 완료 상태

- 전체 상태: **REVIEW_REQUIRED**
- 원본 JSONL: 23/23개 읽음
- 파싱 이벤트: 3,625개
- 원본 파일 용량: 6.61 MB (6,927,194 bytes)
- JSON 파싱 오류: 0개
- Sequence 누락/중복/공백: 0 / 0 / 0

### 분석 항목별 상태

- **COMPLETE** — 원본 JSONL 파일 읽기: {"files_found": 23, "files_read": 23, "events_parsed": 3625, "bytes_read_from_files": 6927194, "line_count_including_blank": 3625}
- **COMPLETE** — JSON 파싱: {"errors": 0}
- **COMPLETE** — 이벤트 순서/중복 검증: {"sequence_gaps": 0, "duplicate_sequence_values": 0, "events_without_sequence": 0}
- **PARTIAL** — 네트워크 요청·응답 상관관계: {"requests": 990, "responses": 982}
- **COMPLETE** — 플레이어 및 Manifest 분석: {"players": 41, "manifest_count": 5, "parsed_manifests": 5}
- **NOT_PERFORMED** — 실제 파일 바이트/무결성 검증: {"reason": "V19/V20 관찰 데이터에는 미디어 세그먼트 본문 및 완성 파일 바이트 검증이 포함되지 않음"}
- **NOT_PERFORMED** — 실제 다운로드 실행: {"reason": "분석 단계에서는 다운로드 실행 여부를 검증하지 않음"}

### 실제 영상/미디어 파일 정보

| 구분 | 파일명 | URL 경로 | 크기 | MIME | 코덱 | 해상도 | HTTP | 플레이어 | 후보 판정 | 실제 다운로드 테스트 |
|---|---|---|---:|---|---|---|---:|---|---|---|
| MEDIA_MANIFEST | v.html | /cast2/11696f29835857d842fb10c7d6d16e13/v.html | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-fa53800feae8f39a | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | a65b0a9c-4da2-4d19-ba13-9df2248a6d01 | https://p.nnvivi.site/a65b0a9c-4da2-4d19-ba13-9df2248a6d01 | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | player-fa53800feae8f39a | WEAK_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | blank.mp4 | /static/blank.mp4 | 1.74 KB (1,777 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 206 | player-fa53800feae8f39a | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | v.html | /cast2/31a717c497c61d43633c1033d693163d/v.html | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-6b19ceff1be4365e | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | c4bf0785-0f31-42da-b4df-36d2008f7c65 | https://p.nnvivi.site/c4bf0785-0f31-42da-b4df-36d2008f7c65 | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | player-6b19ceff1be4365e | WEAK_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | blank.mp4 | /static/blank.mp4 | 1.74 KB (1,777 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 206 | player-6b19ceff1be4365e | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | v.html | /cast/03dd91d66ff4299e62a1a222270770e9/v.html | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-d3fd92f4df08e8c4 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | af47bad6-f82b-4054-a013-6eed3fcbdba4 | https://p.nnvivi.site/af47bad6-f82b-4054-a013-6eed3fcbdba4 | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | player-d3fd92f4df08e8c4 | WEAK_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | script.html | /n6/make/84f889bdc509d1b548ea1f9cdd21aa65/script.html | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-fd42b33ca770d031 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | e0b0a0e5-f70c-4907-92ba-800f094cf824 | https://p.nnvivi.site/e0b0a0e5-f70c-4907-92ba-800f094cf824 | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | player-fd42b33ca770d031 | WEAK_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | script.html | /n6/make/8f311423261d8d8f910238bd233904ac/script.html | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-bcc88f627722038e | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 0e831fc1-1e2a-43ab-a6fb-d66354b26ea5 | https://p.nnvivi.site/0e831fc1-1e2a-43ab-a6fb-d66354b26ea5 | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | player-bcc88f627722038e | WEAK_CANDIDATE | NOT_PERFORMED |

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

### 추가 분석이 필요한 내용 및 다음에 필요한 데이터

#### 1. 우선순위 HIGH
- 현재 근거: Manifest가 수집/파싱됨
- 미확인/부족: Manifest 선언 리소스 2041개 중 미관측 1963개; 응답 MIME은 바이트 서명 검증이 아님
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
| `events_0001.jsonl` | READ | 3.62 KB (3,712 bytes) | 12 |
| `sites\av19t.com\bbs_best.php__30fa16b8a8\events_0001.jsonl` | READ | 186.23 KB (190,700 bytes) | 121 |
| `sites\av19t.com\bbs_best.php__335fae254f\events_0001.jsonl` | READ | 142.50 KB (145,920 bytes) | 113 |
| `sites\av19t.com\bbs_best.php__4e8b648b9f\events_0001.jsonl` | READ | 126.96 KB (130,003 bytes) | 32 |
| `sites\av19t.com\bbs_best.php__defa6732cc\events_0001.jsonl` | READ | 137.27 KB (140,564 bytes) | 70 |
| `sites\av19t.com\bbs_search.php__185234ebe0\events_0001.jsonl` | READ | 96.03 KB (98,337 bytes) | 85 |
| `sites\av19t.com\bbs_search.php__abe3069c20\events_0001.jsonl` | READ | 115.78 KB (118,562 bytes) | 47 |
| `sites\av19t.com\bbs_search.php__d4171caccc\events_0001.jsonl` | READ | 205.59 KB (210,523 bytes) | 112 |
| `sites\av19t.com\bbs_search.php__d8002bdc11\events_0001.jsonl` | READ | 194.38 KB (199,049 bytes) | 124 |
| `sites\av19t.com\korea_109843__81575d8775\events_0001.jsonl` | READ | 582.48 KB (596,456 bytes) | 317 |
| `sites\av19t.com\korea_109843__81575d8775\events_0002.jsonl` | READ | 356.10 KB (364,649 bytes) | 126 |
| `sites\av19t.com\korea_109846__a35c4b96c6\events_0001.jsonl` | READ | 599.07 KB (613,446 bytes) | 351 |
| `sites\av19t.com\korea_109846__a35c4b96c6\events_0002.jsonl` | READ | 205.38 KB (210,304 bytes) | 62 |
| `sites\av19t.com\korea_13__4f63b447b2\events_0001.jsonl` | READ | 599.39 KB (613,774 bytes) | 340 |
| `sites\av19t.com\korea_13__4f63b447b2\events_0002.jsonl` | READ | 167.98 KB (172,010 bytes) | 49 |
| `sites\av19t.com\korea_644__2d91422428\events_0001.jsonl` | READ | 590.82 KB (604,997 bytes) | 337 |
| `sites\av19t.com\korea_644__2d91422428\events_0002.jsonl` | READ | 137.99 KB (141,304 bytes) | 36 |
| `sites\av19t.com\korea_80759__722693bde6\events_0001.jsonl` | READ | 600.07 KB (614,468 bytes) | 316 |
| `sites\av19t.com\korea_80759__722693bde6\events_0002.jsonl` | READ | 502.19 KB (514,238 bytes) | 196 |
| `sites\av19t.com\korea__d3d58068fd\events_0001.jsonl` | READ | 599.86 KB (614,260 bytes) | 379 |
| `sites\av19t.com\korea__d3d58068fd\events_0002.jsonl` | READ | 345.56 KB (353,852 bytes) | 183 |
| `sites\av19t.com\root__cfc9cc12e2\events_0001.jsonl` | READ | 71.79 KB (73,516 bytes) | 17 |
| `sites\new-tab-page\root__fa3357e8b4\events_0001.jsonl` | READ | 197.80 KB (202,550 bytes) | 200 |


## V22 다운로드 가능성 진단

실제 다운로드 및 파일 무결성 검증을 수행하지 않았다면 다운로드 성공으로 단정하지 않습니다.

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 지가 더 좋아하는 육덕녀

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 지가 더 좋아하는 육덕녀

- 유형/HTTP: `MEDIA_DATA` / `None`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님; 성공한 2xx 응답이 확인되지 않았거나 응답 상태가 없음
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증; 요청 실패 원인, 리다이렉트, 접근 제한 및 인증 상태 확인

### BLOB_SOURCE_UNRESOLVED — 지가 더 좋아하는 육덕녀

- 유형/HTTP: `SCRIPT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: Blob URL은 브라우저 내부 참조이며 원본 네트워크 미디어 주소를 대신하지 않음
- 다음에 필요한 확인: 동일 페이지·프레임·재생 시간대의 HLS/DASH/MP4 요청과 연결; MediaSource/SourceBuffer 및 세그먼트 관계 확인

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — Loading https://av19t.com/korea

- 유형/HTTP: `MEDIA_DATA` / `206`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 사육 당하는 노예 여친 02

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 사육 당하는 노예 여친 02

- 유형/HTTP: `MEDIA_DATA` / `None`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님; 성공한 2xx 응답이 확인되지 않았거나 응답 상태가 없음
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증; 요청 실패 원인, 리다이렉트, 접근 제한 및 인증 상태 확인

### BLOB_SOURCE_UNRESOLVED — 사육 당하는 노예 여친 02

- 유형/HTTP: `SCRIPT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: Blob URL은 브라우저 내부 참조이며 원본 네트워크 미디어 주소를 대신하지 않음
- 다음에 필요한 확인: 동일 페이지·프레임·재생 시간대의 HLS/DASH/MP4 요청과 연결; MediaSource/SourceBuffer 및 세그먼트 관계 확인

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — Loading https://av19t.com/bbs/best.php

- 유형/HTTP: `MEDIA_DATA` / `206`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 직장상사 상견녀 ☆ 풀버젼

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 직장상사 상견녀 ☆ 풀버젼

- 유형/HTTP: `MEDIA_DATA` / `None`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님; 성공한 2xx 응답이 확인되지 않았거나 응답 상태가 없음
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증; 요청 실패 원인, 리다이렉트, 접근 제한 및 인증 상태 확인

### BLOB_SOURCE_UNRESOLVED — 직장상사 상견녀 ☆ 풀버젼

- 유형/HTTP: `SCRIPT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: Blob URL은 브라우저 내부 참조이며 원본 네트워크 미디어 주소를 대신하지 않음
- 다음에 필요한 확인: 동일 페이지·프레임·재생 시간대의 HLS/DASH/MP4 요청과 연결; MediaSource/SourceBuffer 및 세그먼트 관계 확인

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 남친있는 육덕섹파 뒷치기 1 - 7탄

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 남친있는 육덕섹파 뒷치기 1 - 7탄

- 유형/HTTP: `MEDIA_DATA` / `None`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님; 성공한 2xx 응답이 확인되지 않았거나 응답 상태가 없음
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증; 요청 실패 원인, 리다이렉트, 접근 제한 및 인증 상태 확인

### BLOB_SOURCE_UNRESOLVED — 남친있는 육덕섹파 뒷치기 1 - 7탄

- 유형/HTTP: `SCRIPT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: Blob URL은 브라우저 내부 참조이며 원본 네트워크 미디어 주소를 대신하지 않음
- 다음에 필요한 확인: 동일 페이지·프레임·재생 시간대의 HLS/DASH/MP4 요청과 연결; MediaSource/SourceBuffer 및 세그먼트 관계 확인

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 한국야동 - 남친있는 육덕년 왁싱 시키고 섹스하기

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 한국야동 - 남친있는 육덕년 왁싱 시키고 섹스하기

- 유형/HTTP: `MEDIA_DATA` / `None`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님; 성공한 2xx 응답이 확인되지 않았거나 응답 상태가 없음
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증; 요청 실패 원인, 리다이렉트, 접근 제한 및 인증 상태 확인

### BLOB_SOURCE_UNRESOLVED — 한국야동 - 남친있는 육덕년 왁싱 시키고 섹스하기

- 유형/HTTP: `SCRIPT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: Blob URL은 브라우저 내부 참조이며 원본 네트워크 미디어 주소를 대신하지 않음
- 다음에 필요한 확인: 동일 페이지·프레임·재생 시간대의 HLS/DASH/MP4 요청과 연결; MediaSource/SourceBuffer 및 세그먼트 관계 확인

## V22 썸네일 및 광고/탭 분석

- 썸네일/이미지/트랙 참조: 1132개
- 플레이어 내부 광고/스킵/소스 전환 후보: 134개
- 탭/광고 흐름 이벤트: 217개
- 주의: 이미지 요청 관측은 이미지 바이트 저장 완료를 뜻하지 않으며, VTT cue 및 sprite 좌표 파싱 여부는 개별 증거로 확인해야 합니다.
