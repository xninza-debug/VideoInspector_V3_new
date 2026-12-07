# VideoInspector V3 분석 보고서

- 이벤트: 1444
- 사이트: 2
- 페이지/탭: 6
- 프레임: 9
- Player: 42
- 관측 리소스 인벤토리: 356
- 리소스 유형: {'TEXT_RESOURCE': 18, 'SCRIPT': 80, 'STYLE': 32, 'API_OR_JSON': 12, 'UNKNOWN': 15, 'MEDIA_MANIFEST': 5, 'PLAYER_PLACEHOLDER': 3, 'FONT': 15, 'IMAGE': 163, 'SUBTITLE': 10, 'MEDIA_DATA': 3}
- 미디어 후보 요청: 14
- 응답 단독 미디어 후보: 0
- 실패 요청: 21
- 수집 품질: REVIEW
- Manifest 분석: {'manifest_count': 3, 'parsed_manifest_count': 3, 'player_linked_manifest_count': 3, 'media_mime_supported_resource_count': 0, 'non_media_resource_count': 44, 'byte_signature_verified_count': 0, 'note': 'V16 records browser-observed response metadata; it does not capture media segment bodies or claim byte-signature verification.'}
- 감사 경고: ['REQUESTS_WITHOUT_TERMINAL_EVENT', 'TRANSIENT_PLAYER_NAVIGATION_SKIPS']
- PlayerObserver hard errors: 0
- Navigation-skip events: 2

## 사이트

- `av19t.com`
- `p.nnvivi.site`

## 미디어 요청 상위 후보

- `MEDIA_MANIFEST` `200` `https://k.vdnext.com/cast2/067ba40fe2a1ee76f95a93791c63707e/v.html?tok=xe6g7Bq25hhYS2kU9_odMw&exp=1796624787` — PROBABLE / file_name=v.html / size=UNKNOWN / page_title=남친도 아니면서 점점 더 / page_site=p.nnvivi.site / source_host=k.vdnext.com / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-7364ddbd3b68274f
- `PLAYER_PLACEHOLDER` `206` `https://cdn.plyr.io/static/blank.mp4` — CONFIRMED / file_name=blank.mp4 / size=1.74 KB (1,777 bytes) / page_title=Loading https://av19t.com/bbs/search.php?sfl=wr_subject%7C%7Cwr_content&sop=and&rows=24&onetable=&page=1&stx=%EC%8D%B8%ED%83%80%EB%8A%94 / page_site=av19t.com / source_host=cdn.plyr.io / player_context_duration=6:33 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-fa53800feae8f39a
- `MEDIA_MANIFEST` `200` `https://k.vdnext.com/cast2/4a492253925e79b377c4c30f847e2358/v.html?tok=cTeTdik7SMdmaFeWzINrgg&exp=1796624807` — PROBABLE / file_name=v.html / size=UNKNOWN / page_title=소장) 색밝기보정 음량200%업 – MZ의 썸타는 방식 / page_site=av19t.com / source_host=k.vdnext.com / player_context_duration=20:25 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-24c73ac8d3bbaf95
- `MEDIA_DATA` `None` `blob:https://p.nnvivi.site/9192ee34-50c7-4796-95c0-b07948b233d1` — INFERRED / file_name=9192ee34-50c7-4796-95c0-b07948b233d1 / size=UNKNOWN / page_title=소장) 색밝기보정 음량200%업 – MZ의 썸타는 방식 / page_site=av19t.com / source_host= / player_context_duration=20:25 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-24c73ac8d3bbaf95
- `SCRIPT` `200` `blob:https://p.nnvivi.site/cb7d345d-723e-43b3-b287-9c971825ebfc` — PROBABLE / file_name=cb7d345d-723e-43b3-b287-9c971825ebfc / size=404.30 KB (414,002 bytes) / page_title=소장) 색밝기보정 음량200%업 – MZ의 썸타는 방식 / page_site=av19t.com / source_host= / player_context_duration=20:25 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-24c73ac8d3bbaf95
- `MEDIA_MANIFEST` `200` `https://k.vdnext.com/cast2/4a492253925e79b377c4c30f847e2358/v.html?tok=W-lnEc064OYLB_sUZIAjlg&exp=1796624812` — PROBABLE / file_name=v.html / size=UNKNOWN / page_title=소장) 색밝기보정 음량200%업 – MZ의 썸타는 방식 / page_site=p.nnvivi.site / source_host=k.vdnext.com / player_context_duration=20:25 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-da37de4b52f3a905
- `PLAYER_PLACEHOLDER` `206` `https://cdn.plyr.io/static/blank.mp4` — CONFIRMED / file_name=blank.mp4 / size=1.74 KB (1,777 bytes) / page_title=소장) 색밝기보정 음량200%업 – MZ의 썸타는 방식 / page_site=av19t.com / source_host=cdn.plyr.io / player_context_duration=20:25 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-24c73ac8d3bbaf95
- `MEDIA_MANIFEST` `200` `https://k.vdnext.com/cast2/59d74f6e06258a9d2d23e7312bca7e47/v.html?tok=IGUcL43kSuaJk-7EjC9KlA&exp=1796624822` — PROBABLE / file_name=v.html / size=UNKNOWN / page_title=MZ의 썸타는 방식 4K 업스케일링 / page_site=av19t.com / source_host=k.vdnext.com / player_context_duration=20:25 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-d30e0e1faf7e1247
- `MEDIA_DATA` `None` `blob:https://p.nnvivi.site/fbb6640e-dd7f-4fea-b6b1-f1afa62eb0d9` — INFERRED / file_name=fbb6640e-dd7f-4fea-b6b1-f1afa62eb0d9 / size=UNKNOWN / page_title=MZ의 썸타는 방식 4K 업스케일링 / page_site=av19t.com / source_host= / player_context_duration=20:25 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-d30e0e1faf7e1247
- `SCRIPT` `200` `blob:https://p.nnvivi.site/4ce0070a-5b4c-4664-bd87-945822a33153` — PROBABLE / file_name=4ce0070a-5b4c-4664-bd87-945822a33153 / size=404.30 KB (414,002 bytes) / page_title=MZ의 썸타는 방식 4K 업스케일링 / page_site=av19t.com / source_host= / player_context_duration=20:25 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-d30e0e1faf7e1247
- `MEDIA_MANIFEST` `200` `https://k.vdnext.com/cast2/59d74f6e06258a9d2d23e7312bca7e47/v.html?tok=5fVW9vzULM2ZfhEeGBMvxQ&exp=1796624828` — PROBABLE / file_name=v.html / size=UNKNOWN / page_title=MZ의 썸타는 방식 4K 업스케일링 / page_site=p.nnvivi.site / source_host=k.vdnext.com / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-96ed1e0df4e72ee0
- `MEDIA_DATA` `None` `blob:https://p.nnvivi.site/13261159-e321-4be2-8fc3-11a11aa150ca` — INFERRED / file_name=13261159-e321-4be2-8fc3-11a11aa150ca / size=UNKNOWN / page_title=MZ의 썸타는 방식 4K 업스케일링 / page_site=p.nnvivi.site / source_host= / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-96ed1e0df4e72ee0
- `SCRIPT` `None` `blob:https://p.nnvivi.site/c3b913d9-666c-426d-bff4-42d2ca580a73` — INFERRED / file_name=c3b913d9-666c-426d-bff4-42d2ca580a73 / size=UNKNOWN / page_title=UNKNOWN / page_site= / source_host= / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-96ed1e0df4e72ee0
- `PLAYER_PLACEHOLDER` `206` `https://cdn.plyr.io/static/blank.mp4` — CONFIRMED / file_name=blank.mp4 / size=1.74 KB (1,777 bytes) / page_title=MZ의 썸타는 방식 4K 업스케일링 / page_site=av19t.com / source_host=cdn.plyr.io / player_context_duration=20:25 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-d30e0e1faf7e1247

## Player

- `player-7f866c8894a04a57` frame=frame-000001 src=`https://k.vdnext.com/cast2/87602833e04c4faf91776ce7579398c7/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-dd8b47e09f4f0fcf` frame=frame-000001 src=`https://k.vdnext.com/cast2/b0cc53210b7da1cd834df09ebfe2b71b/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-2cf6edc2b51bb568` frame=frame-000001 src=`https://k.vdnext.com/cast2/ac18fb063bcbffc03274af13f0a0e87f/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-568288acbe320e81` frame=frame-000001 src=`https://k.vdnext.com/cast2/d37e3b912d604c7dc64d5ec9b525d704/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-49c73d271ffd7e8c` frame=frame-000001 src=`https://k.vdnext.com/cast2/ecbb1c95cc257305a981ef3fb14c06f5/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-94f2e120340caf2c` frame=frame-000001 src=`https://k.vdnext.com/cast2/c832a00d7bc15c7c6a7630b509c410fc/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-4a341cfec1cf7a8f` frame=frame-000001 src=`https://k.vdnext.com/cast2/c7dd997041f6e1531f2f017bb6e9a44c/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-eb22bbe718a4adc8` frame=frame-000001 src=`https://k.vdnext.com/cast2/31488e887f672b6fff771ce429aada41/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-ec98c9cbca8f0111` frame=frame-000001 src=`https://k.vdnext.com/cast2/184176c8680e89b83c08d89f275106d7/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-9b26877165929e56` frame=frame-000001 src=`https://k.vdnext.com/cast2/603150789d872862c484165cee1eaa4e/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-358e10566bd96e95` frame=frame-000001 src=`https://k.vdnext.com/cast2/d047794364ffaf6342934450b74d5a85/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-f387e8c05dffc6f5` frame=frame-000001 src=`https://k.vdnext.com/cast2/01f0bc1f1573941b20d9edfef4b5ae78/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-fa53800feae8f39a` frame=frame-000002 src=`blob:https://p.nnvivi.site/3ba763d1-4d12-41c3-8a76-0daee3417d0f` duration=393.233333 currentTime=188.671112 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['Hls.js', 'Plyr']
- `player-7364ddbd3b68274f` frame=frame-000003 src=`blob:https://p.nnvivi.site/2f11d9fa-5899-4139-9792-65fb5c1e2319` duration=None currentTime=0 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['Hls.js', 'Plyr']
- `player-b4ec0d1bdebd7f03` frame=frame-000004 src=`https://k.vdnext.com/cast2/488c8a30d9250c78c637fcbf34f7c799/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-6b2558ed1b21bad0` frame=frame-000004 src=`https://k.vdnext.com/cast2/9df07469191417a0a2ba3f5eaaa44f1c/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-782aa6c2f0d16520` frame=frame-000004 src=`https://k.vdnext.com/cast2/bee2a7032fa7936a967e9d6499751489/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-0ce94de48d9d4c4c` frame=frame-000004 src=`https://k.vdnext.com/cast2/e65387abf0fffb1f41848185c2973936/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-fd62458b63adf84e` frame=frame-000004 src=`https://k.vdnext.com/cast2/3be0758798b353db1a15aec21f4c7ca2/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-9eacad70ed5ba102` frame=frame-000004 src=`https://k.vdnext.com/cast2/c262285466f4eeebbad4f2c2798ab810/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-7cc50abc0b5365d8` frame=frame-000004 src=`https://k.vdnext.com/cast2/c32d17d7738b52c5bb18a1f5c8556ae8/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-88e16df4fe506610` frame=frame-000004 src=`https://k.vdnext.com/cast2/76fcf94913ed8e0682228db1ae873f4d/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-361178367dc6dbf2` frame=frame-000004 src=`https://k.vdnext.com/cast2/c54a103176ef7ff29c0ab6aacd45baf2/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-814a12a6fafc9f2a` frame=frame-000004 src=`https://k.vdnext.com/cast2/b85228f8e612fbc7017d4ef5503cfd24/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-9994996de1b7fe7c` frame=frame-000004 src=`https://k.vdnext.com/cast2/6ed5cebbf0bf7353b7412bc2be6fef70/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-472cab88da28cc81` frame=frame-000004 src=`https://k.vdnext.com/cast2/b6198bb57328f957b0147c1e727242bc/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-24c73ac8d3bbaf95` frame=frame-000005 src=`blob:https://p.nnvivi.site/9192ee34-50c7-4796-95c0-b07948b233d1` duration=1225.733333 currentTime=677.788967 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['Hls.js', 'Plyr']
- `player-da37de4b52f3a905` frame=frame-000006 src=`blob:https://p.nnvivi.site/0828b988-8875-43d1-82a8-6ca78981286e` duration=1225.733333 currentTime=0 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['Hls.js', 'Plyr']
- `player-8bb026b5b920b58b` frame=frame-000007 src=`https://k.vdnext.com/cast2/9d4d4425b87ef8afef19bdffe8fe1d93/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-f69bdbaa814ad03a` frame=frame-000007 src=`https://k.vdnext.com/cast2/c51c86a54b699c60ee50b4265ce7a69f/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-fd6a12c69fcb60f7` frame=frame-000007 src=`https://k.vdnext.com/cast2/e0c80ee79f217587d81dab5f5b79e87b/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-48155f0d5a671598` frame=frame-000007 src=`https://k.vdnext.com/cast2/5eb0a7a69022ebb96537caabecad1fd9/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-095e5d0ae67bad6f` frame=frame-000007 src=`https://k.vdnext.com/cast2/39009f0602988ca7991aaeb01f732f7f/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-df0c9f018a8c8313` frame=frame-000007 src=`https://k.vdnext.com/cast2/bf32461305f3530d1cc0d983ca17978a/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-d8b0700a0ed10fa9` frame=frame-000007 src=`https://k.vdnext.com/cast2/926b945d892440bc0dec0d409c1c89e1/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-96760f9755a9b7a7` frame=frame-000007 src=`https://k.vdnext.com/cast2/c3ca4247c7b867591250dabaf2492c08/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-fd04f1a985374ec2` frame=frame-000007 src=`https://k.vdnext.com/cast2/1bc45d4196dabcce2939bf531832ca86/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-1ff3bf6f5ff2b744` frame=frame-000007 src=`https://k.vdnext.com/cast2/81528dc776ee58e2919dce8811b1b6e2/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-b2a2a8b01ae5b04c` frame=frame-000007 src=`https://k.vdnext.com/cast2/502edba1e37bbe4b854890c66e87cc46/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-74e4e25ea659612b` frame=frame-000007 src=`https://k.vdnext.com/cast2/8edf1397cf2cce5eec3dbbc6e019773c/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-d30e0e1faf7e1247` frame=frame-000008 src=`blob:https://p.nnvivi.site/fbb6640e-dd7f-4fea-b6b1-f1afa62eb0d9` duration=1225.7097300000094 currentTime=7.63719 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['Hls.js', 'Plyr']
- `player-96ed1e0df4e72ee0` frame=frame-000009 src=`blob:https://p.nnvivi.site/13261159-e321-4be2-8fc3-11a11aa150ca` duration=None currentTime=0 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['Hls.js', 'Plyr']

## 팝업/새 페이지 관계

- `page-00001` → `page-00003` `https://av19t.com/korea/109759` (CONFIRMED)
- `page-00001` → `page-00003` `https://av19t.com/korea/109759` (CONFIRMED)
- `page-00001` → `page-00005` `https://av19t.com/korea/106176` (CONFIRMED)
- `page-00001` → `page-00005` `https://av19t.com/korea/106176` (CONFIRMED)

## 패턴

- 반복 URL: 183
- 연속 번호 후보: 62
- MIME 종류: 18

## 수집 감사

- request=356 response=342
- request without response=14
- response without request=0
- request states={'FINISHED': 325, 'RESPONSE_RECEIVED_NO_FINISH_EVENT': 3, 'FAILED': 21, 'NO_RESPONSE_OR_TERMINAL_EVENT': 7}
- sequence gaps=0
- parse errors=0
- PlayerObserver hard errors=0
- navigation skips=2


## 분석 범위 및 완료 상태

- 전체 상태: **REVIEW_REQUIRED**
- 원본 JSONL: 14/14개 읽음
- 파싱 이벤트: 1,444개
- 원본 파일 용량: 3.79 MB (3,970,143 bytes)
- JSON 파싱 오류: 0개
- Sequence 누락/중복/공백: 0 / 0 / 0

### 분석 항목별 상태

- **COMPLETE** — 원본 JSONL 파일 읽기: {"files_found": 14, "files_read": 14, "events_parsed": 1444, "bytes_read_from_files": 3970143, "line_count_including_blank": 1444}
- **COMPLETE** — JSON 파싱: {"errors": 0}
- **COMPLETE** — 이벤트 순서/중복 검증: {"sequence_gaps": 0, "duplicate_sequence_values": 0, "events_without_sequence": 0}
- **PARTIAL** — 네트워크 요청·응답 상관관계: {"requests": 356, "responses": 342}
- **COMPLETE** — 플레이어 및 Manifest 분석: {"players": 42, "manifest_count": 3, "parsed_manifests": 3}
- **NOT_PERFORMED** — 실제 파일 바이트/무결성 검증: {"reason": "V19/V20 관찰 데이터에는 미디어 세그먼트 본문 및 완성 파일 바이트 검증이 포함되지 않음"}
- **NOT_PERFORMED** — 실제 다운로드 실행: {"reason": "분석 단계에서는 다운로드 실행 여부를 검증하지 않음"}

### 사이트 보호/접근 제한 징후

- 관측 문자열: disable-devtool
- 관련 이벤트 수: 15
- 주의: 보호 기능의 존재 정황이며, 자동화 감지 또는 차단 원인을 단정하지 않습니다. 우회/비활성화는 수행하지 않습니다.

### 실제 영상/미디어 파일 정보

| 구분 | 파일명 | URL 경로 | 크기 | MIME | 코덱 | 해상도 | HTTP | 플레이어 | 후보 판정 | 실제 다운로드 테스트 |
|---|---|---|---:|---|---|---|---:|---|---|---|
| MEDIA_MANIFEST | v.html | /cast2/067ba40fe2a1ee76f95a93791c63707e/v.html | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-7364ddbd3b68274f | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | v.html | /cast2/4a492253925e79b377c4c30f847e2358/v.html | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-24c73ac8d3bbaf95 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 9192ee34-50c7-4796-95c0-b07948b233d1 | https://p.nnvivi.site/9192ee34-50c7-4796-95c0-b07948b233d1 | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | player-24c73ac8d3bbaf95 | WEAK_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | v.html | /cast2/4a492253925e79b377c4c30f847e2358/v.html | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-da37de4b52f3a905 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | v.html | /cast2/59d74f6e06258a9d2d23e7312bca7e47/v.html | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-d30e0e1faf7e1247 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | fbb6640e-dd7f-4fea-b6b1-f1afa62eb0d9 | https://p.nnvivi.site/fbb6640e-dd7f-4fea-b6b1-f1afa62eb0d9 | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | player-d30e0e1faf7e1247 | WEAK_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | v.html | /cast2/59d74f6e06258a9d2d23e7312bca7e47/v.html | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-96ed1e0df4e72ee0 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 13261159-e321-4be2-8fc3-11a11aa150ca | https://p.nnvivi.site/13261159-e321-4be2-8fc3-11a11aa150ca | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | player-96ed1e0df4e72ee0 | WEAK_CANDIDATE | NOT_PERFORMED |

### 오류 및 확인 필요 사항

- **MEDIUM / SITE_PROTECTION_INTERSTITIAL_INDICATED**: 페이지 이벤트에 anti-devtool/protection interstitial 관련 문자열이 관측됨. 이것만으로 차단 원인이나 자동화 감지 여부를 확정하지 않음.; 다음 확인: 사이트가 정상 페이지 접근을 허용하는지 수동 확인. 보호 기능 우회나 비활성화는 수행하지 않음.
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

### 추가 분석이 필요한 내용 및 다음에 필요한 데이터

#### 1. 우선순위 HIGH
- 현재 근거: Manifest가 수집/파싱됨
- 미확인/부족: Manifest 선언 리소스 3664개 중 미관측 3610개; 응답 MIME은 바이트 서명 검증이 아님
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
| `events_0001.jsonl` | READ | 38.61 KB (39,537 bytes) | 55 |
| `sites\av19t.com\bbs_search.php__163976a48b\events_0001.jsonl` | READ | 172.80 KB (176,947 bytes) | 113 |
| `sites\av19t.com\bbs_search.php__7034993d9e\events_0001.jsonl` | READ | 205.32 KB (210,252 bytes) | 117 |
| `sites\av19t.com\korea_106176__373c268406\events_0001.jsonl` | READ | 434.30 KB (444,722 bytes) | 275 |
| `sites\av19t.com\korea_106176__373c268406\events_0002.jsonl` | READ | 599.41 KB (613,792 bytes) | 170 |
| `sites\av19t.com\korea_106176__373c268406\events_0003.jsonl` | READ | 28.67 KB (29,353 bytes) | 14 |
| `sites\av19t.com\korea_109759__fed11519c0\events_0001.jsonl` | READ | 445.70 KB (456,399 bytes) | 275 |
| `sites\av19t.com\korea_109759__fed11519c0\events_0002.jsonl` | READ | 503.30 KB (515,383 bytes) | 136 |
| `sites\av19t.com\korea_109759__fed11519c0\events_0003.jsonl` | READ | 786.07 KB (804,939 bytes) | 1 |
| `sites\av19t.com\korea_109759__fed11519c0\events_0004.jsonl` | READ | 25.06 KB (25,659 bytes) | 13 |
| `sites\av19t.com\korea_109784__8282c37f84\events_0001.jsonl` | READ | 215.15 KB (220,318 bytes) | 113 |
| `sites\p.nnvivi.site\player.php__6de2ae0bbd\events_0001.jsonl` | READ | 71.75 KB (73,475 bytes) | 49 |
| `sites\p.nnvivi.site\player.php__8c54b633b6\events_0001.jsonl` | READ | 78.57 KB (80,457 bytes) | 47 |
| `sites\p.nnvivi.site\player.php__af3070e358\events_0001.jsonl` | READ | 272.37 KB (278,910 bytes) | 66 |


## 자동 이슈 인덱스 (V29)

- 감지 이슈: 211개\n- 원본 JSONL 파일 인덱스: 14개\n- 이슈 상세: `analysis/issues/issues.jsonl`\n- 파일 지문: `analysis/issues/file_inventory.json`\n- 이슈는 조사 시작점을 제공하며, 원인 확정이나 원본 이벤트 대체 자료가 아닙니다.\n

## V23 실제 재생 영상 추적 및 다운로드 가능성 진단

실제 다운로드 및 파일 무결성 검증을 수행하지 않았다면 다운로드 성공으로 단정하지 않습니다.

- 확인된 외부 사이트: 2개\n- 탭(Page 객체): 6개\n- 고유 HTTP 페이지 URL: 3개\n- 브라우저 내부 페이지: 3개\n- 알려진 플레이어 placeholder: 3개 (본 영상 후보에서 제외)\n- 플레이어 연결 미디어 후보: 8개\n- `player_source_trace.json`에서 blank 자산 이후 같은 플레이어/프레임의 실제 미디어 요청을 확인하세요.\n\n### STREAM_CANDIDATE_VALIDATION_REQUIRED — 남친도 아니면서 점점 더

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### PLAYER_PLACEHOLDER_NOT_TITLE_VIDEO — Loading https://av19t.com/bbs/search.php?sfl=wr_subject%7C%7Cwr_content&sop=and&rows=24&onetable=&page=1&stx=%EC%8D%B8%ED%83%80%EB%8A%94

- 유형/HTTP: `PLAYER_PLACEHOLDER` / `206`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 알려진 Plyr blank 초기화/빈 상태용 자산으로 분류됨
- 다음에 필요한 확인: 동일 플레이어의 이후 HLS/DASH/MP4 요청을 player_source_trace.json에서 확인

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 소장) 색밝기보정 음량200%업 – MZ의 썸타는 방식

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 소장) 색밝기보정 음량200%업 – MZ의 썸타는 방식

- 유형/HTTP: `MEDIA_DATA` / `None`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님; 성공한 2xx 응답이 확인되지 않았거나 응답 상태가 없음
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증; 요청 실패 원인, 리다이렉트, 접근 제한 및 인증 상태 확인

### BLOB_SOURCE_UNRESOLVED — 소장) 색밝기보정 음량200%업 – MZ의 썸타는 방식

- 유형/HTTP: `SCRIPT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: Blob URL은 브라우저 내부 참조이며 원본 네트워크 미디어 주소를 대신하지 않음
- 다음에 필요한 확인: 동일 페이지·프레임·재생 시간대의 HLS/DASH/MP4 요청과 연결; MediaSource/SourceBuffer 및 세그먼트 관계 확인

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 소장) 색밝기보정 음량200%업 – MZ의 썸타는 방식

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### PLAYER_PLACEHOLDER_NOT_TITLE_VIDEO — 소장) 색밝기보정 음량200%업 – MZ의 썸타는 방식

- 유형/HTTP: `PLAYER_PLACEHOLDER` / `206`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 알려진 Plyr blank 초기화/빈 상태용 자산으로 분류됨
- 다음에 필요한 확인: 동일 플레이어의 이후 HLS/DASH/MP4 요청을 player_source_trace.json에서 확인

### STREAM_CANDIDATE_VALIDATION_REQUIRED — MZ의 썸타는 방식 4K 업스케일링

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — MZ의 썸타는 방식 4K 업스케일링

- 유형/HTTP: `MEDIA_DATA` / `None`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님; 성공한 2xx 응답이 확인되지 않았거나 응답 상태가 없음
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증; 요청 실패 원인, 리다이렉트, 접근 제한 및 인증 상태 확인

### BLOB_SOURCE_UNRESOLVED — MZ의 썸타는 방식 4K 업스케일링

- 유형/HTTP: `SCRIPT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: Blob URL은 브라우저 내부 참조이며 원본 네트워크 미디어 주소를 대신하지 않음
- 다음에 필요한 확인: 동일 페이지·프레임·재생 시간대의 HLS/DASH/MP4 요청과 연결; MediaSource/SourceBuffer 및 세그먼트 관계 확인

### STREAM_CANDIDATE_VALIDATION_REQUIRED — MZ의 썸타는 방식 4K 업스케일링

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — MZ의 썸타는 방식 4K 업스케일링

- 유형/HTTP: `MEDIA_DATA` / `None`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님; 성공한 2xx 응답이 확인되지 않았거나 응답 상태가 없음
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증; 요청 실패 원인, 리다이렉트, 접근 제한 및 인증 상태 확인

### BLOB_SOURCE_UNRESOLVED — 페이지 제목 미확인

- 유형/HTTP: `SCRIPT` / `None`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: Blob URL은 브라우저 내부 참조이며 원본 네트워크 미디어 주소를 대신하지 않음; 성공한 2xx 응답이 확인되지 않았거나 응답 상태가 없음
- 다음에 필요한 확인: 동일 페이지·프레임·재생 시간대의 HLS/DASH/MP4 요청과 연결; MediaSource/SourceBuffer 및 세그먼트 관계 확인; 요청 실패 원인, 리다이렉트, 접근 제한 및 인증 상태 확인

### PLAYER_PLACEHOLDER_NOT_TITLE_VIDEO — MZ의 썸타는 방식 4K 업스케일링

- 유형/HTTP: `PLAYER_PLACEHOLDER` / `206`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 알려진 Plyr blank 초기화/빈 상태용 자산으로 분류됨
- 다음에 필요한 확인: 동일 플레이어의 이후 HLS/DASH/MP4 요청을 player_source_trace.json에서 확인

## V23 썸네일 및 광고/탭 분석

- 썸네일/이미지/트랙 참조: 1551개
- 플레이어 내부 광고/스킵/소스 전환 후보: 0개
- 탭/광고 흐름 이벤트: 110개
- 주의: 이미지 요청 관측은 이미지 바이트 저장 완료를 뜻하지 않으며, VTT cue 및 sprite 좌표 파싱 여부는 개별 증거로 확인해야 합니다.
