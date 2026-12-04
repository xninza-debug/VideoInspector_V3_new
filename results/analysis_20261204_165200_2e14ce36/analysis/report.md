# VideoInspector V3 분석 보고서

- 이벤트: 2526
- 사이트: 1
- 페이지/탭: 4
- 프레임: 7
- Player: 39
- 관측 리소스 인벤토리: 649
- 리소스 유형: {'TEXT_RESOURCE': 22, 'STYLE': 54, 'FONT': 31, 'SCRIPT': 102, 'IMAGE': 386, 'API_OR_JSON': 22, 'UNKNOWN': 8, 'MEDIA_MANIFEST': 3, 'SUBTITLE': 16, 'MEDIA_DATA': 3, 'PLAYER_PLACEHOLDER': 2}
- 미디어 후보 요청: 11
- 응답 단독 미디어 후보: 0
- 실패 요청: 32
- 수집 품질: REVIEW
- Manifest 분석: {'manifest_count': 3, 'parsed_manifest_count': 3, 'player_linked_manifest_count': 3, 'media_mime_supported_resource_count': 0, 'non_media_resource_count': 45, 'byte_signature_verified_count': 0, 'note': 'V16 records browser-observed response metadata; it does not capture media segment bodies or claim byte-signature verification.'}
- 감사 경고: ['REQUESTS_WITHOUT_TERMINAL_EVENT', 'TRANSIENT_PLAYER_NAVIGATION_SKIPS']
- PlayerObserver hard errors: 0
- Navigation-skip events: 3

## 사이트

- `av19t.com`

## 미디어 요청 상위 후보

- `MEDIA_MANIFEST` `200` `https://k.vdnext.com/cast2/6b58cf83827ea6c19f9190ca4e1498c7/v.html?tok=jUnc4w64cI1_ONHKbpLp7w&exp=1796371161` — PROBABLE / file_name=v.html / size=UNKNOWN / page_title=부평에서 만난 충청도 사투리녀 / page_site=av19t.com / source_host=k.vdnext.com / player_context_duration=40:58 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-7364ddbd3b68274f
- `MEDIA_DATA` `None` `blob:https://p.nnvivi.site/211c7893-87c8-4588-be67-9e9fa0e7c54f` — INFERRED / file_name=211c7893-87c8-4588-be67-9e9fa0e7c54f / size=UNKNOWN / page_title=부평에서 만난 충청도 사투리녀 / page_site=av19t.com / source_host= / player_context_duration=40:58 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-7364ddbd3b68274f
- `SCRIPT` `200` `blob:https://p.nnvivi.site/a428927d-160b-4323-a2ef-c23d1ba578be` — PROBABLE / file_name=a428927d-160b-4323-a2ef-c23d1ba578be / size=404.30 KB (414,002 bytes) / page_title=부평에서 만난 충청도 사투리녀 / page_site=av19t.com / source_host= / player_context_duration=40:58 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-7364ddbd3b68274f
- `PLAYER_PLACEHOLDER` `None` `https://cdn.plyr.io/static/blank.mp4` — INFERRED / file_name=blank.mp4 / size=UNKNOWN / page_title=UNKNOWN / page_site=av19t.com / source_host=cdn.plyr.io / player_context_duration=40:58 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-7364ddbd3b68274f
- `MEDIA_MANIFEST` `200` `https://k.vdnext.com/n6/jg/v/fb7ecfb7b3gogo/script.html?tok=1deLmrxyFp1vW1ef9XDS5w&exp=1796385383` — PROBABLE / file_name=script.html / size=UNKNOWN / page_title=[4K다운가능] 최윤영 워트마크없는 원본 / page_site=av19t.com / source_host=k.vdnext.com / player_context_duration=15:55 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-b9cf5c2ead664349
- `MEDIA_DATA` `None` `blob:https://p.nnvivi.site/ec0abd7e-8525-421f-aade-c9698ef53e7f` — INFERRED / file_name=ec0abd7e-8525-421f-aade-c9698ef53e7f / size=UNKNOWN / page_title=[4K다운가능] 최윤영 워트마크없는 원본 / page_site=av19t.com / source_host= / player_context_duration=15:55 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-b9cf5c2ead664349
- `SCRIPT` `200` `blob:https://p.nnvivi.site/b8af3d13-62c1-4801-9709-bfdd7031e2fa` — PROBABLE / file_name=b8af3d13-62c1-4801-9709-bfdd7031e2fa / size=539.82 KB (552,777 bytes) / page_title=[4K다운가능] 최윤영 워트마크없는 원본 / page_site=av19t.com / source_host= / player_context_duration=15:55 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-b9cf5c2ead664349
- `MEDIA_MANIFEST` `200` `https://k.vdnext.com/cast2/9b65d0481b6d022f4dd6d7dae62c4a86/v.html?tok=I_6nHYHnN7ALOmifgO6Yhg&exp=1796371301` — PROBABLE / file_name=v.html / size=UNKNOWN / page_title=윤드로저 최윤영 헬린이97 풀 / page_site=av19t.com / source_host=k.vdnext.com / player_context_duration=15:46 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-b9d2347f989ec604
- `MEDIA_DATA` `None` `blob:https://p.nnvivi.site/d1ba04cd-e3c0-4f06-a25c-b268082f2583` — INFERRED / file_name=d1ba04cd-e3c0-4f06-a25c-b268082f2583 / size=UNKNOWN / page_title=윤드로저 최윤영 헬린이97 풀 / page_site=av19t.com / source_host= / player_context_duration=15:46 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-b9d2347f989ec604
- `SCRIPT` `200` `blob:https://p.nnvivi.site/1563670b-dbcd-4c82-8c59-eb41487b093e` — PROBABLE / file_name=1563670b-dbcd-4c82-8c59-eb41487b093e / size=404.30 KB (414,002 bytes) / page_title=윤드로저 최윤영 헬린이97 풀 / page_site=av19t.com / source_host= / player_context_duration=15:46 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-b9d2347f989ec604
- `PLAYER_PLACEHOLDER` `None` `https://cdn.plyr.io/static/blank.mp4` — INFERRED / file_name=blank.mp4 / size=UNKNOWN / page_title=UNKNOWN / page_site=av19t.com / source_host=cdn.plyr.io / player_context_duration=15:46 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-b9d2347f989ec604

## Player

- `player-ce67e94bf06a8cfa` frame=frame-000002 src=`https://k.vdnext.com/cast2/954508e096459bbc00924f5ec9673131/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-fd8068ddd2a91625` frame=frame-000002 src=`https://k.vdnext.com/cast2/1bda0312e142494ba14177a8a8011d67/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-4b989d8decc5ac07` frame=frame-000002 src=`https://k.vdnext.com/cast2/4559df22186e759cafdb0d2c40b9dc8b/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-0b5f4ade8e34cce1` frame=frame-000002 src=`https://k.vdnext.com/cast2/335a97c85f2dbde68c2e4bfb7cfbded9/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-67f0f1afdd16323b` frame=frame-000002 src=`https://k.vdnext.com/cast2/4b6eb2ef652ec340a95b6e6932df6585/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-9f96c129604d13ff` frame=frame-000002 src=`https://k.vdnext.com/cast2/d57fe135564658422a0e499f6fdf7b84/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-19149a0402f2f759` frame=frame-000002 src=`https://k.vdnext.com/cast2/acb1e833311147cac5cc02199b97da2b/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-c5ca2002a3c14af4` frame=frame-000002 src=`https://k.vdnext.com/cast2/461e93e79979b63452c562fbba55d2b8/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-2d0c2c825c0218d8` frame=frame-000002 src=`https://k.vdnext.com/cast2/b175a42c5fa5deb1123f73230e9c9367/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-2a4109b636397cda` frame=frame-000002 src=`https://k.vdnext.com/cast2/1147450f6d7e09aeda5fe17e007580c5/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-057c1da3ed125dde` frame=frame-000002 src=`https://k.vdnext.com/cast2/def560cf4f8f0ff4a5554fccf759535a/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-5b3af324a9f7b105` frame=frame-000002 src=`https://k.vdnext.com/cast2/e1a81c4d246fa69fa4340ce36cb20052/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-7364ddbd3b68274f` frame=frame-000003 src=`blob:https://p.nnvivi.site/211c7893-87c8-4588-be67-9e9fa0e7c54f` duration=2458.52 currentTime=2373.290635 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['Hls.js', 'Plyr']
- `player-b4ec0d1bdebd7f03` frame=frame-000004 src=`https://k.vdnext.com/cast2/151dcfc3db53b372ce0c035968620646/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-6b2558ed1b21bad0` frame=frame-000004 src=`https://k.vdnext.com/cast2/60b0aaf55d3de9d8a2326c09a2f3d2b9/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-782aa6c2f0d16520` frame=frame-000004 src=`https://k.vdnext.com/cast2/c45c2a39940810b9025f64794564ec82/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-0ce94de48d9d4c4c` frame=frame-000004 src=`https://k.vdnext.com/cast2/c95c5bebf15d6a930e12466dc1a6a91e/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-fd62458b63adf84e` frame=frame-000004 src=`https://k.vdnext.com/cast2/6139352f348ff95d20779f9a676ed819/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-9eacad70ed5ba102` frame=frame-000004 src=`https://k.vdnext.com/cast2/734e70232dfb65a206856c30c0a2ca5d/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-7cc50abc0b5365d8` frame=frame-000004 src=`https://k.vdnext.com/cast2/4a492253925e79b377c4c30f847e2358/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-88e16df4fe506610` frame=frame-000004 src=`https://k.vdnext.com/cast2/a4f958b2453b56f3f4ae5118bedc781a/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-361178367dc6dbf2` frame=frame-000004 src=`https://k.vdnext.com/cast2/16522fc88a118231bacce4ba59074b98/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-814a12a6fafc9f2a` frame=frame-000004 src=`https://k.vdnext.com/cast2/b388eb53036e26c78d5c870606404c39/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-9994996de1b7fe7c` frame=frame-000004 src=`https://k.vdnext.com/cast2/5e05e610a46d435659a82e06062e1477/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-472cab88da28cc81` frame=frame-000004 src=`https://k.vdnext.com/cast2/a31d680489a6716a256b8b2f69c5dad2/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-b9cf5c2ead664349` frame=frame-000005 src=`blob:https://p.nnvivi.site/ec0abd7e-8525-421f-aade-c9698ef53e7f` duration=955.72 currentTime=883.173317 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['Hls.js', 'Plyr']
- `player-96d02c25c38ffe52` frame=frame-000006 src=`https://k.vdnext.com/cast2/367bfd9416a0bb45babeb5ba5a4a7862/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-007fb7542332e227` frame=frame-000006 src=`https://k.vdnext.com/cast2/ab4fb4b0e3318071a25a6150516731bf/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-c052fa7fa9b12436` frame=frame-000006 src=`https://k.vdnext.com/cast2/b87c2801716d835241e0aa56e6f6660c/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-82627ce28ab467eb` frame=frame-000006 src=`https://k.vdnext.com/cast2/d57fe135564658422a0e499f6fdf7b84/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-10c5aecfc90ab5fe` frame=frame-000006 src=`https://k.vdnext.com/cast2/913a5474e2e0363c5ce152bb07fa61a0/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-a303ea6d9e3685ad` frame=frame-000006 src=`https://k.vdnext.com/cast2/1202fdcdb16e8d90d7c3cc19f5499043/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-9583fdb870c5b36d` frame=frame-000006 src=`https://k.vdnext.com/cast2/f617729d86580c3b86ef8c4be2fef686/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-af23747ccd48e199` frame=frame-000006 src=`https://k.vdnext.com/cast2/8a062b5a4b61a4eb511948158152d1ac/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-a9d5dc632c930b31` frame=frame-000006 src=`https://k.vdnext.com/cast2/5e05e610a46d435659a82e06062e1477/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-fb0598a4fff4ef07` frame=frame-000006 src=`https://k.vdnext.com/cast2/57c9a9ff266d2411867fe0df3ea50dba/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-3ec5b88b9e9eeaa0` frame=frame-000006 src=`https://k.vdnext.com/cast2/1ff52674c05c07bb21a89e65aca3638a/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-8d20de184ae80f77` frame=frame-000006 src=`https://k.vdnext.com/cast2/9d4d4425b87ef8afef19bdffe8fe1d93/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-b9d2347f989ec604` frame=frame-000007 src=`blob:https://p.nnvivi.site/d1ba04cd-e3c0-4f06-a25c-b268082f2583` duration=946.8792669999846 currentTime=765.794654 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['Hls.js', 'Plyr']

## 팝업/새 페이지 관계

- `page-00001` → `page-00002` `https://av19t.com/korea/108160` (CONFIRMED)
- `page-00001` → `page-00002` `https://av19t.com/korea/108160` (CONFIRMED)
- `page-00001` → `page-00003` `` (CONFIRMED)
- `page-00001` → `page-00003` `` (CONFIRMED)
- `page-00001` → `page-00004` `https://av19t.com/korea/84421` (CONFIRMED)
- `page-00001` → `page-00004` `https://av19t.com/korea/84421` (CONFIRMED)

## 패턴

- 반복 URL: 200
- 연속 번호 후보: 139
- MIME 종류: 18

## 수집 감사

- request=649 response=637
- request without response=12
- response without request=0
- request states={'FINISHED': 614, 'FAILED': 32, 'NO_RESPONSE_OR_TERMINAL_EVENT': 2, 'RESPONSE_RECEIVED_NO_FINISH_EVENT': 1}
- sequence gaps=0
- parse errors=0
- PlayerObserver hard errors=0
- navigation skips=3


## 분석 범위 및 완료 상태

- 전체 상태: **REVIEW_REQUIRED**
- 원본 JSONL: 18/18개 읽음
- 파싱 이벤트: 2,526개
- 원본 파일 용량: 4.94 MB (5,182,609 bytes)
- JSON 파싱 오류: 0개
- Sequence 누락/중복/공백: 0 / 0 / 0

### 분석 항목별 상태

- **COMPLETE** — 원본 JSONL 파일 읽기: {"files_found": 18, "files_read": 18, "events_parsed": 2526, "bytes_read_from_files": 5182609, "line_count_including_blank": 2526}
- **COMPLETE** — JSON 파싱: {"errors": 0}
- **COMPLETE** — 이벤트 순서/중복 검증: {"sequence_gaps": 0, "duplicate_sequence_values": 0, "events_without_sequence": 0}
- **PARTIAL** — 네트워크 요청·응답 상관관계: {"requests": 649, "responses": 637}
- **COMPLETE** — 플레이어 및 Manifest 분석: {"players": 39, "manifest_count": 3, "parsed_manifests": 3}
- **NOT_PERFORMED** — 실제 파일 바이트/무결성 검증: {"reason": "V19/V20 관찰 데이터에는 미디어 세그먼트 본문 및 완성 파일 바이트 검증이 포함되지 않음"}
- **NOT_PERFORMED** — 실제 다운로드 실행: {"reason": "분석 단계에서는 다운로드 실행 여부를 검증하지 않음"}

### 사이트 보호/접근 제한 징후

- 관측 문자열: disable-devtool
- 관련 이벤트 수: 9
- 주의: 보호 기능의 존재 정황이며, 자동화 감지 또는 차단 원인을 단정하지 않습니다. 우회/비활성화는 수행하지 않습니다.

### 실제 영상/미디어 파일 정보

| 구분 | 파일명 | URL 경로 | 크기 | MIME | 코덱 | 해상도 | HTTP | 플레이어 | 후보 판정 | 실제 다운로드 테스트 |
|---|---|---|---:|---|---|---|---:|---|---|---|
| MEDIA_MANIFEST | v.html | /cast2/6b58cf83827ea6c19f9190ca4e1498c7/v.html | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-7364ddbd3b68274f | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 211c7893-87c8-4588-be67-9e9fa0e7c54f | https://p.nnvivi.site/211c7893-87c8-4588-be67-9e9fa0e7c54f | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | player-7364ddbd3b68274f | WEAK_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | script.html | /n6/jg/v/fb7ecfb7b3gogo/script.html | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-b9cf5c2ead664349 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | ec0abd7e-8525-421f-aade-c9698ef53e7f | https://p.nnvivi.site/ec0abd7e-8525-421f-aade-c9698ef53e7f | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | player-b9cf5c2ead664349 | WEAK_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | v.html | /cast2/9b65d0481b6d022f4dd6d7dae62c4a86/v.html | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-b9d2347f989ec604 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | d1ba04cd-e3c0-4f06-a25c-b268082f2583 | https://p.nnvivi.site/d1ba04cd-e3c0-4f06-a25c-b268082f2583 | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | player-b9d2347f989ec604 | WEAK_CANDIDATE | NOT_PERFORMED |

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
- 미확인/부족: Manifest 선언 리소스 3501개 중 미관측 3442개; 응답 MIME은 바이트 서명 검증이 아님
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
| `events_0001.jsonl` | READ | 5.82 KB (5,955 bytes) | 17 |
| `sites\av19t.com\bbs_search.php__419144c881\events_0001.jsonl` | READ | 212.38 KB (217,479 bytes) | 137 |
| `sites\av19t.com\bbs_search.php__5963faf7b8\events_0001.jsonl` | READ | 310.61 KB (318,060 bytes) | 166 |
| `sites\av19t.com\bbs_search.php__7dd65926c0\events_0001.jsonl` | READ | 49.43 KB (50,620 bytes) | 54 |
| `sites\av19t.com\bbs_search.php__9e175c1b1a\events_0001.jsonl` | READ | 238.07 KB (243,779 bytes) | 168 |
| `sites\av19t.com\bbs_search.php__d9a9284da5\events_0001.jsonl` | READ | 167.74 KB (171,764 bytes) | 138 |
| `sites\av19t.com\bbs_search.php__daaab57ef7\events_0001.jsonl` | READ | 148.38 KB (151,940 bytes) | 63 |
| `sites\av19t.com\bbs_search.php__ec93ef0854\events_0001.jsonl` | READ | 285.07 KB (291,913 bytes) | 138 |
| `sites\av19t.com\korea_108160__b5518197cc\events_0001.jsonl` | READ | 496.22 KB (508,129 bytes) | 309 |
| `sites\av19t.com\korea_108160__b5518197cc\events_0002.jsonl` | READ | 599.47 KB (613,861 bytes) | 89 |
| `sites\av19t.com\korea_108160__b5518197cc\events_0003.jsonl` | READ | 244.90 KB (250,776 bytes) | 103 |
| `sites\av19t.com\korea_14510__fe762fb553\events_0001.jsonl` | READ | 591.45 KB (605,649 bytes) | 345 |
| `sites\av19t.com\korea_14510__fe762fb553\events_0002.jsonl` | READ | 88.86 KB (90,996 bytes) | 27 |
| `sites\av19t.com\korea_84421__15b9539d10\events_0001.jsonl` | READ | 600.03 KB (614,432 bytes) | 314 |
| `sites\av19t.com\korea_84421__15b9539d10\events_0002.jsonl` | READ | 352.00 KB (360,449 bytes) | 142 |
| `sites\av19t.com\korea__d3d58068fd\events_0001.jsonl` | READ | 600.26 KB (614,664 bytes) | 301 |
| `sites\av19t.com\korea__d3d58068fd\events_0002.jsonl` | READ | 456 B | 1 |
| `sites\av19t.com\root__cfc9cc12e2\events_0001.jsonl` | READ | 70.01 KB (71,687 bytes) | 14 |


## V23 실제 재생 영상 추적 및 다운로드 가능성 진단

실제 다운로드 및 파일 무결성 검증을 수행하지 않았다면 다운로드 성공으로 단정하지 않습니다.

- 확인된 외부 사이트: 1개\n- 탭(Page 객체): 4개\n- 고유 HTTP 페이지 URL: 4개\n- 브라우저 내부 페이지: 0개\n- 알려진 플레이어 placeholder: 2개 (본 영상 후보에서 제외)\n- 플레이어 연결 미디어 후보: 6개\n- `player_source_trace.json`에서 blank 자산 이후 같은 플레이어/프레임의 실제 미디어 요청을 확인하세요.\n\n### STREAM_CANDIDATE_VALIDATION_REQUIRED — 부평에서 만난 충청도 사투리녀

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 부평에서 만난 충청도 사투리녀

- 유형/HTTP: `MEDIA_DATA` / `None`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님; 성공한 2xx 응답이 확인되지 않았거나 응답 상태가 없음
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증; 요청 실패 원인, 리다이렉트, 접근 제한 및 인증 상태 확인

### BLOB_SOURCE_UNRESOLVED — 부평에서 만난 충청도 사투리녀

- 유형/HTTP: `SCRIPT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: Blob URL은 브라우저 내부 참조이며 원본 네트워크 미디어 주소를 대신하지 않음
- 다음에 필요한 확인: 동일 페이지·프레임·재생 시간대의 HLS/DASH/MP4 요청과 연결; MediaSource/SourceBuffer 및 세그먼트 관계 확인

### PLAYER_PLACEHOLDER_NOT_TITLE_VIDEO — 페이지 제목 미확인

- 유형/HTTP: `PLAYER_PLACEHOLDER` / `None`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 알려진 Plyr blank 초기화/빈 상태용 자산으로 분류됨; 성공한 2xx 응답이 확인되지 않았거나 응답 상태가 없음
- 다음에 필요한 확인: 동일 플레이어의 이후 HLS/DASH/MP4 요청을 player_source_trace.json에서 확인; 요청 실패 원인, 리다이렉트, 접근 제한 및 인증 상태 확인

### STREAM_CANDIDATE_VALIDATION_REQUIRED — [4K다운가능] 최윤영 워트마크없는 원본

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — [4K다운가능] 최윤영 워트마크없는 원본

- 유형/HTTP: `MEDIA_DATA` / `None`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님; 성공한 2xx 응답이 확인되지 않았거나 응답 상태가 없음
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증; 요청 실패 원인, 리다이렉트, 접근 제한 및 인증 상태 확인

### BLOB_SOURCE_UNRESOLVED — [4K다운가능] 최윤영 워트마크없는 원본

- 유형/HTTP: `SCRIPT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: Blob URL은 브라우저 내부 참조이며 원본 네트워크 미디어 주소를 대신하지 않음
- 다음에 필요한 확인: 동일 페이지·프레임·재생 시간대의 HLS/DASH/MP4 요청과 연결; MediaSource/SourceBuffer 및 세그먼트 관계 확인

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 윤드로저 최윤영 헬린이97 풀

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 윤드로저 최윤영 헬린이97 풀

- 유형/HTTP: `MEDIA_DATA` / `None`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님; 성공한 2xx 응답이 확인되지 않았거나 응답 상태가 없음
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증; 요청 실패 원인, 리다이렉트, 접근 제한 및 인증 상태 확인

### BLOB_SOURCE_UNRESOLVED — 윤드로저 최윤영 헬린이97 풀

- 유형/HTTP: `SCRIPT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: Blob URL은 브라우저 내부 참조이며 원본 네트워크 미디어 주소를 대신하지 않음
- 다음에 필요한 확인: 동일 페이지·프레임·재생 시간대의 HLS/DASH/MP4 요청과 연결; MediaSource/SourceBuffer 및 세그먼트 관계 확인

### PLAYER_PLACEHOLDER_NOT_TITLE_VIDEO — 페이지 제목 미확인

- 유형/HTTP: `PLAYER_PLACEHOLDER` / `None`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 알려진 Plyr blank 초기화/빈 상태용 자산으로 분류됨; 성공한 2xx 응답이 확인되지 않았거나 응답 상태가 없음
- 다음에 필요한 확인: 동일 플레이어의 이후 HLS/DASH/MP4 요청을 player_source_trace.json에서 확인; 요청 실패 원인, 리다이렉트, 접근 제한 및 인증 상태 확인

## V23 썸네일 및 광고/탭 분석

- 썸네일/이미지/트랙 참조: 2422개
- 플레이어 내부 광고/스킵/소스 전환 후보: 0개
- 탭/광고 흐름 이벤트: 135개
- 주의: 이미지 요청 관측은 이미지 바이트 저장 완료를 뜻하지 않으며, VTT cue 및 sprite 좌표 파싱 여부는 개별 증거로 확인해야 합니다.
