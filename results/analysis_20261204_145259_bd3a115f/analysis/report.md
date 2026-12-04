# VideoInspector V3 분석 보고서

- 이벤트: 1282
- 사이트: 1
- 페이지/탭: 3
- 프레임: 6
- Player: 39
- 관측 리소스 인벤토리: 322
- 리소스 유형: {'TEXT_RESOURCE': 12, 'PLAYER_PLACEHOLDER': 1, 'STYLE': 28, 'FONT': 16, 'SCRIPT': 57, 'IMAGE': 185, 'API_OR_JSON': 10, 'MEDIA_MANIFEST': 2, 'MEDIA_DATA': 2, 'UNKNOWN': 4, 'SUBTITLE': 5}
- 미디어 후보 요청: 7
- 응답 단독 미디어 후보: 0
- 실패 요청: 17
- 수집 품질: GOOD
- Manifest 분석: {'manifest_count': 2, 'parsed_manifest_count': 2, 'player_linked_manifest_count': 2, 'media_mime_supported_resource_count': 0, 'non_media_resource_count': 24, 'byte_signature_verified_count': 0, 'note': 'V16 records browser-observed response metadata; it does not capture media segment bodies or claim byte-signature verification.'}
- 감사 경고: []
- PlayerObserver hard errors: 0
- Navigation-skip events: 0

## 사이트

- `av19t.com`

## 미디어 요청 상위 후보

- `PLAYER_PLACEHOLDER` `206` `https://cdn.plyr.io/static/blank.mp4` — CONFIRMED / file_name=blank.mp4 / size=1.74 KB (1,777 bytes) / page_title=Loading https://av19t.com/bbs/search.php?sfl=wr_subject%7C%7Cwr_content&sop=and&rows=24&onetable=&page=1&stx=%EB%AF%B8%EC%8B%9C / page_site=av19t.com / source_host=cdn.plyr.io / player_context_duration=4:46 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-fa53800feae8f39a
- `MEDIA_MANIFEST` `200` `https://k.vdnext.com/n6/make/8cfaab7ec89091faf75b4dc56308d2ea/script.html?tok=1JE4u8Ib2zhQ-dpoutbYsg&exp=1796378001` — PROBABLE / file_name=script.html / size=UNKNOWN / page_title=한국야동 - 83년생미시 / page_site=av19t.com / source_host=k.vdnext.com / player_context_duration=17:09 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-403b2d3127e7e746
- `MEDIA_DATA` `None` `blob:https://p.nnvivi.site/ccaa28eb-d920-4f8d-b813-3eb96c42b859` — INFERRED / file_name=ccaa28eb-d920-4f8d-b813-3eb96c42b859 / size=UNKNOWN / page_title=한국야동 - 83년생미시 / page_site=av19t.com / source_host= / player_context_duration=17:09 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-403b2d3127e7e746
- `SCRIPT` `200` `blob:https://p.nnvivi.site/f907844a-9e93-45ce-8dd5-3216429dfe43` — PROBABLE / file_name=f907844a-9e93-45ce-8dd5-3216429dfe43 / size=539.82 KB (552,777 bytes) / page_title=한국야동 - 83년생미시 / page_site=av19t.com / source_host= / player_context_duration=17:09 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-403b2d3127e7e746
- `MEDIA_MANIFEST` `200` `https://k.vdnext.com/n6/make/d8de31a435449582708601962eb1ef36/script.html?tok=gKpLNQ0ZgR92e2IHFR4IsQ&exp=1796378021` — PROBABLE / file_name=script.html / size=UNKNOWN / page_title=한국야동 - 부산 사투리 미시녀 초록팬티녀 / page_site=av19t.com / source_host=k.vdnext.com / player_context_duration=40:57 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-9b0cd5764f9c6db0
- `MEDIA_DATA` `None` `blob:https://p.nnvivi.site/5d815e9d-bb9b-46a4-ad08-d618818a40f0` — INFERRED / file_name=5d815e9d-bb9b-46a4-ad08-d618818a40f0 / size=UNKNOWN / page_title=한국야동 - 부산 사투리 미시녀 초록팬티녀 / page_site=av19t.com / source_host= / player_context_duration=40:57 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-9b0cd5764f9c6db0
- `SCRIPT` `200` `blob:https://p.nnvivi.site/f732f062-b6d3-4ed8-a2d1-75821b240fb2` — PROBABLE / file_name=f732f062-b6d3-4ed8-a2d1-75821b240fb2 / size=539.82 KB (552,777 bytes) / page_title=한국야동 - 부산 사투리 미시녀 초록팬티녀 / page_site=av19t.com / source_host= / player_context_duration=40:57 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-9b0cd5764f9c6db0

## Player

- `player-7f866c8894a04a57` frame=frame-000001 src=`https://k.vdnext.com/cast2/b970f55ab8a80e9f0665588850062fbf/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-dd8b47e09f4f0fcf` frame=frame-000001 src=`https://k.vdnext.com/cast2/c20b69b7e3fc482db15129365d8988c3/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-2cf6edc2b51bb568` frame=frame-000001 src=`https://k.vdnext.com/cast2/fd011dd0e516dc988bfb1f88a6c6819d/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-568288acbe320e81` frame=frame-000001 src=`https://k.vdnext.com/cast2/4559df22186e759cafdb0d2c40b9dc8b/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-49c73d271ffd7e8c` frame=frame-000001 src=`https://k.vdnext.com/cast2/d0f7e7d8e8c3f4c6f4f94b8ca8268dc9/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-94f2e120340caf2c` frame=frame-000001 src=`https://k.vdnext.com/cast2/01f952b6a075191fb3ce2af22833e058/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-4a341cfec1cf7a8f` frame=frame-000001 src=`https://k.vdnext.com/cast2/6c30914cd94e1ba1e77f30589258cb48/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-eb22bbe718a4adc8` frame=frame-000001 src=`https://k.vdnext.com/cast2/3e8bdedfee82c4e9b8c6f8776e5387b7/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-ec98c9cbca8f0111` frame=frame-000001 src=`https://k.vdnext.com/cast2/ab43652c90fd0aa8744eca2a8df7dccc/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-9b26877165929e56` frame=frame-000001 src=`https://k.vdnext.com/cast2/3c7afa65b24490da055a85c520bfb6b5/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-358e10566bd96e95` frame=frame-000001 src=`https://k.vdnext.com/cast2/ce9bcb019bc725f4ce5c6663467dbd3d/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-f387e8c05dffc6f5` frame=frame-000001 src=`https://k.vdnext.com/cast2/9ca10d4123553303bf3209424d90980c/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-fa53800feae8f39a` frame=frame-000002 src=`blob:https://p.nnvivi.site/37f61019-11df-42a1-8ce0-b06193b75047` duration=286.708333 currentTime=253.007169 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['Hls.js', 'Plyr']
- `player-793568213188b20b` frame=frame-000003 src=`https://k.vdnext.com/cast2/65694d6ea892153c88d2c8ba0aee5975/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-7d0ea02d2152552e` frame=frame-000003 src=`https://k.vdnext.com/cast2/5565965effa9b8b0c7444fe94e07f149/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-53007a873c3b48f9` frame=frame-000003 src=`https://k.vdnext.com/cast2/c45c2a39940810b9025f64794564ec82/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-9b72f1fb3a39d625` frame=frame-000003 src=`https://k.vdnext.com/cast2/4559df22186e759cafdb0d2c40b9dc8b/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-537eae19e06f9e49` frame=frame-000003 src=`https://k.vdnext.com/cast2/af7c643fe414764708133b7317928f72/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-613bfae70c603c0c` frame=frame-000003 src=`https://k.vdnext.com/cast2/d2b5140b9dfd579f6832f8b629f69ced/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-035d879effd53981` frame=frame-000003 src=`https://k.vdnext.com/cast2/a4bad6e824c5330ced7cb74de6134cf5/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-2e3f2d0ff29e47e5` frame=frame-000003 src=`https://k.vdnext.com/cast2/3d76ee1d5a9f29bf2848722e91b2a758/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-d1de770e831e4b9d` frame=frame-000003 src=`https://k.vdnext.com/cast2/433f1c01b24d4d9c1ecd981424ca4818/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-1d141367bf35d58b` frame=frame-000003 src=`https://k.vdnext.com/cast2/d6e75b7c1d85f62a1c2af74e38ea694c/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-777ceac457c5a457` frame=frame-000003 src=`https://k.vdnext.com/cast2/d7135ffa766cc9ad2fec424130e4eec1/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-c68e9f6826cbcf29` frame=frame-000003 src=`https://k.vdnext.com/cast2/19719adb95f3456c3f4af66e7d1ce956/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-403b2d3127e7e746` frame=frame-000004 src=`blob:https://p.nnvivi.site/ccaa28eb-d920-4f8d-b813-3eb96c42b859` duration=1029.4666510000009 currentTime=927.77526 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['Hls.js', 'Plyr']
- `player-1bf10e11f905d0cc` frame=frame-000005 src=`https://k.vdnext.com/cast2/79a1e3ede0721bc93b10438b721c2fd3/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-c8640e804dd48ada` frame=frame-000005 src=`https://k.vdnext.com/cast2/f938c298cf8f2ada5d01d8dd4f88def8/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-567c7f8d42c862ef` frame=frame-000005 src=`https://k.vdnext.com/cast2/954508e096459bbc00924f5ec9673131/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-f225ce5184770fd8` frame=frame-000005 src=`https://k.vdnext.com/cast2/4559df22186e759cafdb0d2c40b9dc8b/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-a8b56cdffbe0a535` frame=frame-000005 src=`https://k.vdnext.com/cast2/f44c1f29588881b1f86870ff76e828bb/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-ce68cd5a85911f99` frame=frame-000005 src=`https://k.vdnext.com/cast2/af7c643fe414764708133b7317928f72/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-1e9c249584c24edc` frame=frame-000005 src=`https://k.vdnext.com/cast2/fa6a92ca0339c6aa5faebc8c56a9d99d/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-4e5d4c170e202626` frame=frame-000005 src=`https://k.vdnext.com/cast2/530c2cbe165cc5d4a3a7409301832a8b/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-f62d841b24b4b19a` frame=frame-000005 src=`https://k.vdnext.com/cast2/81017d565c954b9c62aa8ebb9dee41b4/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-c46d10a00273b9ec` frame=frame-000005 src=`https://k.vdnext.com/cast2/4491e7ad0a4c6e7f62846df4fd9b4234/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-a08249f69f917032` frame=frame-000005 src=`https://k.vdnext.com/cast2/a3a64b1f26d98ff028d865b6041e9a1c/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-a1f1c32add8b62b1` frame=frame-000005 src=`https://k.vdnext.com/cast2/5db22fbc1b2e11914f758a44f70563f7/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-9b0cd5764f9c6db0` frame=frame-000006 src=`blob:https://p.nnvivi.site/5d815e9d-bb9b-46a4-ad08-d618818a40f0` duration=2457.785562000005 currentTime=1188.343992 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['Hls.js', 'Plyr']

## 팝업/새 페이지 관계

- `page-00001` → `page-00002` `https://av19t.com/korea/704` (CONFIRMED)
- `page-00001` → `page-00002` `https://av19t.com/korea/704` (CONFIRMED)
- `page-00001` → `page-00003` `https://av19t.com/korea/742` (CONFIRMED)
- `page-00001` → `page-00003` `https://av19t.com/korea/742` (CONFIRMED)

## 패턴

- 반복 URL: 196
- 연속 번호 후보: 57
- MIME 종류: 17

## 수집 감사

- request=322 response=319
- request without response=3
- response without request=0
- request states={'FINISHED': 305, 'FAILED': 17}
- sequence gaps=0
- parse errors=0
- PlayerObserver hard errors=0
- navigation skips=0


## 분석 범위 및 완료 상태

- 전체 상태: **REVIEW_REQUIRED**
- 원본 JSONL: 10/10개 읽음
- 파싱 이벤트: 1,282개
- 원본 파일 용량: 2.33 MB (2,440,649 bytes)
- JSON 파싱 오류: 0개
- Sequence 누락/중복/공백: 0 / 0 / 0

### 분석 항목별 상태

- **COMPLETE** — 원본 JSONL 파일 읽기: {"files_found": 10, "files_read": 10, "events_parsed": 1282, "bytes_read_from_files": 2440649, "line_count_including_blank": 1282}
- **COMPLETE** — JSON 파싱: {"errors": 0}
- **COMPLETE** — 이벤트 순서/중복 검증: {"sequence_gaps": 0, "duplicate_sequence_values": 0, "events_without_sequence": 0}
- **PARTIAL** — 네트워크 요청·응답 상관관계: {"requests": 322, "responses": 319}
- **COMPLETE** — 플레이어 및 Manifest 분석: {"players": 39, "manifest_count": 2, "parsed_manifests": 2}
- **NOT_PERFORMED** — 실제 파일 바이트/무결성 검증: {"reason": "V19/V20 관찰 데이터에는 미디어 세그먼트 본문 및 완성 파일 바이트 검증이 포함되지 않음"}
- **NOT_PERFORMED** — 실제 다운로드 실행: {"reason": "분석 단계에서는 다운로드 실행 여부를 검증하지 않음"}

### 실제 영상/미디어 파일 정보

| 구분 | 파일명 | URL 경로 | 크기 | MIME | 코덱 | 해상도 | HTTP | 플레이어 | 후보 판정 | 실제 다운로드 테스트 |
|---|---|---|---:|---|---|---|---:|---|---|---|
| MEDIA_MANIFEST | script.html | /n6/make/8cfaab7ec89091faf75b4dc56308d2ea/script.html | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-403b2d3127e7e746 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | ccaa28eb-d920-4f8d-b813-3eb96c42b859 | https://p.nnvivi.site/ccaa28eb-d920-4f8d-b813-3eb96c42b859 | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | player-403b2d3127e7e746 | WEAK_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | script.html | /n6/make/d8de31a435449582708601962eb1ef36/script.html | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-9b0cd5764f9c6db0 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 5d815e9d-bb9b-46a4-ad08-d618818a40f0 | https://p.nnvivi.site/5d815e9d-bb9b-46a4-ad08-d618818a40f0 | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | player-9b0cd5764f9c6db0 | WEAK_CANDIDATE | NOT_PERFORMED |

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

### 추가 분석이 필요한 내용 및 다음에 필요한 데이터

#### 1. 우선순위 HIGH
- 현재 근거: Manifest가 수집/파싱됨
- 미확인/부족: Manifest 선언 리소스 692개 중 미관측 661개; 응답 MIME은 바이트 서명 검증이 아님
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
| `events_0001.jsonl` | READ | 3.57 KB (3,659 bytes) | 12 |
| `sites\av19t.com\bbs_search.php__176765acf7\events_0001.jsonl` | READ | 150.12 KB (153,725 bytes) | 88 |
| `sites\av19t.com\bbs_search.php__3762134997\events_0001.jsonl` | READ | 82.07 KB (84,044 bytes) | 77 |
| `sites\av19t.com\bbs_search.php__ad57232ac7\events_0001.jsonl` | READ | 243.75 KB (249,605 bytes) | 160 |
| `sites\av19t.com\bbs_search.php__bcabbfbcd3\events_0001.jsonl` | READ | 135.71 KB (138,972 bytes) | 63 |
| `sites\av19t.com\korea_109749__f9e1f8e533\events_0001.jsonl` | READ | 139.09 KB (142,433 bytes) | 57 |
| `sites\av19t.com\korea_704__ed2f3df86a\events_0001.jsonl` | READ | 592.95 KB (607,183 bytes) | 338 |
| `sites\av19t.com\korea_704__ed2f3df86a\events_0002.jsonl` | READ | 120.82 KB (123,722 bytes) | 44 |
| `sites\av19t.com\korea_742__58b57cc299\events_0001.jsonl` | READ | 599.25 KB (613,628 bytes) | 344 |
| `sites\av19t.com\korea_742__58b57cc299\events_0002.jsonl` | READ | 316.09 KB (323,678 bytes) | 99 |


## V23 실제 재생 영상 추적 및 다운로드 가능성 진단

실제 다운로드 및 파일 무결성 검증을 수행하지 않았다면 다운로드 성공으로 단정하지 않습니다.

- 확인된 외부 사이트: 1개\n- 탭(Page 객체): 3개\n- 고유 HTTP 페이지 URL: 3개\n- 브라우저 내부 페이지: 0개\n- 알려진 플레이어 placeholder: 1개 (본 영상 후보에서 제외)\n- 플레이어 연결 미디어 후보: 4개\n- `player_source_trace.json`에서 blank 자산 이후 같은 플레이어/프레임의 실제 미디어 요청을 확인하세요.\n\n### PLAYER_PLACEHOLDER_NOT_TITLE_VIDEO — Loading https://av19t.com/bbs/search.php?sfl=wr_subject%7C%7Cwr_content&sop=and&rows=24&onetable=&page=1&stx=%EB%AF%B8%EC%8B%9C

- 유형/HTTP: `PLAYER_PLACEHOLDER` / `206`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 알려진 Plyr blank 초기화/빈 상태용 자산으로 분류됨
- 다음에 필요한 확인: 동일 플레이어의 이후 HLS/DASH/MP4 요청을 player_source_trace.json에서 확인

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 한국야동 - 83년생미시

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 한국야동 - 83년생미시

- 유형/HTTP: `MEDIA_DATA` / `None`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님; 성공한 2xx 응답이 확인되지 않았거나 응답 상태가 없음
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증; 요청 실패 원인, 리다이렉트, 접근 제한 및 인증 상태 확인

### BLOB_SOURCE_UNRESOLVED — 한국야동 - 83년생미시

- 유형/HTTP: `SCRIPT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: Blob URL은 브라우저 내부 참조이며 원본 네트워크 미디어 주소를 대신하지 않음
- 다음에 필요한 확인: 동일 페이지·프레임·재생 시간대의 HLS/DASH/MP4 요청과 연결; MediaSource/SourceBuffer 및 세그먼트 관계 확인

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 한국야동 - 부산 사투리 미시녀 초록팬티녀

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 한국야동 - 부산 사투리 미시녀 초록팬티녀

- 유형/HTTP: `MEDIA_DATA` / `None`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님; 성공한 2xx 응답이 확인되지 않았거나 응답 상태가 없음
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증; 요청 실패 원인, 리다이렉트, 접근 제한 및 인증 상태 확인

### BLOB_SOURCE_UNRESOLVED — 한국야동 - 부산 사투리 미시녀 초록팬티녀

- 유형/HTTP: `SCRIPT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: Blob URL은 브라우저 내부 참조이며 원본 네트워크 미디어 주소를 대신하지 않음
- 다음에 필요한 확인: 동일 페이지·프레임·재생 시간대의 HLS/DASH/MP4 요청과 연결; MediaSource/SourceBuffer 및 세그먼트 관계 확인

## V23 썸네일 및 광고/탭 분석

- 썸네일/이미지/트랙 참조: 390개
- 플레이어 내부 광고/스킵/소스 전환 후보: 0개
- 탭/광고 흐름 이벤트: 90개
- 주의: 이미지 요청 관측은 이미지 바이트 저장 완료를 뜻하지 않으며, VTT cue 및 sprite 좌표 파싱 여부는 개별 증거로 확인해야 합니다.
