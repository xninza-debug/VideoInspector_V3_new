# VideoInspector V3 분석 보고서

- 이벤트: 1735
- 사이트: 1
- 페이지/탭: 1
- 프레임: 3
- Player: 14
- 관측 리소스 인벤토리: 506
- 리소스 유형: {'TEXT_RESOURCE': 17, 'STYLE': 42, 'FONT': 21, 'SCRIPT': 77, 'IMAGE': 327, 'API_OR_JSON': 8, 'MEDIA_MANIFEST': 2, 'MEDIA_DATA': 2, 'UNKNOWN': 4, 'SUBTITLE': 5, 'PLAYER_PLACEHOLDER': 1}
- 미디어 후보 요청: 7
- 응답 단독 미디어 후보: 0
- 실패 요청: 17
- 수집 품질: GOOD
- Manifest 분석: {'manifest_count': 2, 'parsed_manifest_count': 2, 'player_linked_manifest_count': 2, 'media_mime_supported_resource_count': 0, 'non_media_resource_count': 15, 'byte_signature_verified_count': 0, 'note': 'V16 records browser-observed response metadata; it does not capture media segment bodies or claim byte-signature verification.'}
- 감사 경고: ['TRANSIENT_PLAYER_NAVIGATION_SKIPS']
- PlayerObserver hard errors: 0
- Navigation-skip events: 2

## 사이트

- `av19t.com`

## 미디어 요청 상위 후보

- `MEDIA_MANIFEST` `200` `https://k.vdnext.com/n6/vd2/d435a9ecdedc6fb288b453a79f6e164d/ming.html?tok=QYsqs8TcLGPLCMv5QY-L3g&exp=1796381436` — PROBABLE / file_name=ming.html / size=UNKNOWN / page_title=[자막]남사친과 연습 / page_site=av19t.com / source_host=k.vdnext.com / player_context_duration=39:43 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-481393daf2fe6942
- `MEDIA_DATA` `None` `blob:https://p.nnvivi.site/b1d5e190-b746-4df2-9389-3d3a6ed66932` — INFERRED / file_name=b1d5e190-b746-4df2-9389-3d3a6ed66932 / size=UNKNOWN / page_title=[자막]남사친과 연습 / page_site=av19t.com / source_host= / player_context_duration=39:43 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-481393daf2fe6942
- `SCRIPT` `200` `blob:https://p.nnvivi.site/544c0504-bcbb-4150-87a5-77dec3acef7b` — PROBABLE / file_name=544c0504-bcbb-4150-87a5-77dec3acef7b / size=539.82 KB (552,777 bytes) / page_title=[자막]남사친과 연습 / page_site=av19t.com / source_host= / player_context_duration=39:43 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-481393daf2fe6942
- `MEDIA_MANIFEST` `200` `https://k.vdnext.com/cast2/de30f05ee917060f8269ce292cbd8062/v.html?tok=NZqn8QTBTFDZ9_1sGfWqrg&exp=1796367363` — PROBABLE / file_name=v.html / size=UNKNOWN / page_title=신작 ✨맛있는 유부녀 5V 합본 / page_site=av19t.com / source_host=k.vdnext.com / player_context_duration=3:26 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-6b19ceff1be4365e
- `MEDIA_DATA` `None` `blob:https://p.nnvivi.site/82c5e5ef-004e-4cf9-80c2-2748d75f9552` — INFERRED / file_name=82c5e5ef-004e-4cf9-80c2-2748d75f9552 / size=UNKNOWN / page_title=신작 ✨맛있는 유부녀 5V 합본 / page_site=av19t.com / source_host= / player_context_duration=3:26 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-6b19ceff1be4365e
- `SCRIPT` `200` `blob:https://p.nnvivi.site/86a4d072-9c21-49ec-aaec-062e4d6b4b94` — PROBABLE / file_name=86a4d072-9c21-49ec-aaec-062e4d6b4b94 / size=404.30 KB (414,002 bytes) / page_title=신작 ✨맛있는 유부녀 5V 합본 / page_site=av19t.com / source_host= / player_context_duration=3:26 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-6b19ceff1be4365e
- `PLAYER_PLACEHOLDER` `206` `https://cdn.plyr.io/static/blank.mp4` — CONFIRMED / file_name=blank.mp4 / size=1.74 KB (1,777 bytes) / page_title=Loading https://av19t.com/korea / page_site=av19t.com / source_host=cdn.plyr.io / player_context_duration=3:26 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-6b19ceff1be4365e

## Player

- `player-7f866c8894a04a57` frame=frame-000001 src=`https://k.vdnext.com/cast2/0cfb7fc0ef1ba77a5fdc065483d0f5b5/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-dd8b47e09f4f0fcf` frame=frame-000001 src=`https://k.vdnext.com/cast2/556c903b21c06e39d11c6da5a889e9f0/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-2cf6edc2b51bb568` frame=frame-000001 src=`https://k.vdnext.com/cast2/57259d4000dd0854bfa2924167352c75/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-568288acbe320e81` frame=frame-000001 src=`https://k.vdnext.com/cast2/15feae36678e0877ebd30e4e967af10d/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-49c73d271ffd7e8c` frame=frame-000001 src=`https://k.vdnext.com/cast2/05ae29034bc0493b30d7522be001fb0f/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-94f2e120340caf2c` frame=frame-000001 src=`https://k.vdnext.com/cast2/f34df8fe24ea54bd28674ce8fcf4a299/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-4a341cfec1cf7a8f` frame=frame-000001 src=`https://k.vdnext.com/cast2/dda9209d1b8d396738e484fb8cec12fb/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-eb22bbe718a4adc8` frame=frame-000001 src=`https://k.vdnext.com/cast2/d624c72c5a2870647383b45331ef3349/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-ec98c9cbca8f0111` frame=frame-000001 src=`https://k.vdnext.com/cast2/8e748f9c42bafc0b762d248551975567/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-9b26877165929e56` frame=frame-000001 src=`https://k.vdnext.com/cast2/9ca10d4123553303bf3209424d90980c/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-358e10566bd96e95` frame=frame-000001 src=`https://k.vdnext.com/cast2/0b9f7d289bfd58980c1e8bd1554460c4/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-f387e8c05dffc6f5` frame=frame-000001 src=`https://k.vdnext.com/cast2/b0551f5a9fdbf013ab8af52d9a1d1ebb/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-481393daf2fe6942` frame=frame-000002 src=`blob:https://p.nnvivi.site/b1d5e190-b746-4df2-9389-3d3a6ed66932` duration=2383.5812829999977 currentTime=1940.188045 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['Hls.js', 'Plyr']
- `player-6b19ceff1be4365e` frame=frame-000003 src=`blob:https://p.nnvivi.site/82c5e5ef-004e-4cf9-80c2-2748d75f9552` duration=206.8 currentTime=183.129374 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['Hls.js', 'Plyr']

## 팝업/새 페이지 관계

- 없음

## 패턴

- 반복 URL: 200
- 연속 번호 후보: 77
- MIME 종류: 19

## 수집 감사

- request=506 response=504
- request without response=2
- response without request=0
- request states={'FINISHED': 489, 'FAILED': 17}
- sequence gaps=0
- parse errors=0
- PlayerObserver hard errors=0
- navigation skips=2


## 분석 범위 및 완료 상태

- 전체 상태: **REVIEW_REQUIRED**
- 원본 JSONL: 11/11개 읽음
- 파싱 이벤트: 1,735개
- 원본 파일 용량: 4.09 MB (4,292,196 bytes)
- JSON 파싱 오류: 0개
- Sequence 누락/중복/공백: 0 / 0 / 0

### 분석 항목별 상태

- **COMPLETE** — 원본 JSONL 파일 읽기: {"files_found": 11, "files_read": 11, "events_parsed": 1735, "bytes_read_from_files": 4292196, "line_count_including_blank": 1735}
- **COMPLETE** — JSON 파싱: {"errors": 0}
- **COMPLETE** — 이벤트 순서/중복 검증: {"sequence_gaps": 0, "duplicate_sequence_values": 0, "events_without_sequence": 0}
- **PARTIAL** — 네트워크 요청·응답 상관관계: {"requests": 506, "responses": 504}
- **COMPLETE** — 플레이어 및 Manifest 분석: {"players": 14, "manifest_count": 2, "parsed_manifests": 2}
- **NOT_PERFORMED** — 실제 파일 바이트/무결성 검증: {"reason": "V19/V20 관찰 데이터에는 미디어 세그먼트 본문 및 완성 파일 바이트 검증이 포함되지 않음"}
- **NOT_PERFORMED** — 실제 다운로드 실행: {"reason": "분석 단계에서는 다운로드 실행 여부를 검증하지 않음"}

### 실제 영상/미디어 파일 정보

| 구분 | 파일명 | URL 경로 | 크기 | MIME | 코덱 | 해상도 | HTTP | 플레이어 | 후보 판정 | 실제 다운로드 테스트 |
|---|---|---|---:|---|---|---|---:|---|---|---|
| MEDIA_MANIFEST | ming.html | /n6/vd2/d435a9ecdedc6fb288b453a79f6e164d/ming.html | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-481393daf2fe6942 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | b1d5e190-b746-4df2-9389-3d3a6ed66932 | https://p.nnvivi.site/b1d5e190-b746-4df2-9389-3d3a6ed66932 | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | player-481393daf2fe6942 | WEAK_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | v.html | /cast2/de30f05ee917060f8269ce292cbd8062/v.html | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-6b19ceff1be4365e | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 82c5e5ef-004e-4cf9-80c2-2748d75f9552 | https://p.nnvivi.site/82c5e5ef-004e-4cf9-80c2-2748d75f9552 | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | player-6b19ceff1be4365e | WEAK_CANDIDATE | NOT_PERFORMED |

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
- 미확인/부족: Manifest 선언 리소스 500개 중 미관측 479개; 응답 MIME은 바이트 서명 검증이 아님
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
| `events_0001.jsonl` | READ | 1.89 KB (1,932 bytes) | 8 |
| `sites\av19t.com\korea_109857__38b93064b1\events_0001.jsonl` | READ | 596.92 KB (611,246 bytes) | 367 |
| `sites\av19t.com\korea_109857__38b93064b1\events_0002.jsonl` | READ | 68.02 KB (69,651 bytes) | 24 |
| `sites\av19t.com\korea_71251__fc1760d9ce\events_0001.jsonl` | READ | 599.83 KB (614,227 bytes) | 343 |
| `sites\av19t.com\korea_71251__fc1760d9ce\events_0002.jsonl` | READ | 13.37 KB (13,689 bytes) | 4 |
| `sites\av19t.com\korea_71251__fc1760d9ce\events_0003.jsonl` | READ | 1.02 MB (1,065,281 bytes) | 1 |
| `sites\av19t.com\korea_71251__fc1760d9ce\events_0004.jsonl` | READ | 138.72 KB (142,054 bytes) | 28 |
| `sites\av19t.com\korea__d3d58068fd\events_0001.jsonl` | READ | 599.68 KB (614,073 bytes) | 371 |
| `sites\av19t.com\korea__d3d58068fd\events_0002.jsonl` | READ | 576.84 KB (590,687 bytes) | 295 |
| `sites\av19t.com\korea__d3d58068fd\events_0003.jsonl` | READ | 464.91 KB (476,069 bytes) | 279 |
| `sites\av19t.com\root__cfc9cc12e2\events_0001.jsonl` | READ | 91.10 KB (93,287 bytes) | 15 |


## V23 실제 재생 영상 추적 및 다운로드 가능성 진단

실제 다운로드 및 파일 무결성 검증을 수행하지 않았다면 다운로드 성공으로 단정하지 않습니다.

- 확인된 외부 사이트: 1개\n- 탭(Page 객체): 1개\n- 고유 HTTP 페이지 URL: 1개\n- 브라우저 내부 페이지: 0개\n- 알려진 플레이어 placeholder: 1개 (본 영상 후보에서 제외)\n- 플레이어 연결 미디어 후보: 4개\n- `player_source_trace.json`에서 blank 자산 이후 같은 플레이어/프레임의 실제 미디어 요청을 확인하세요.\n\n### STREAM_CANDIDATE_VALIDATION_REQUIRED — [자막]남사친과 연습

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — [자막]남사친과 연습

- 유형/HTTP: `MEDIA_DATA` / `None`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님; 성공한 2xx 응답이 확인되지 않았거나 응답 상태가 없음
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증; 요청 실패 원인, 리다이렉트, 접근 제한 및 인증 상태 확인

### BLOB_SOURCE_UNRESOLVED — [자막]남사친과 연습

- 유형/HTTP: `SCRIPT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: Blob URL은 브라우저 내부 참조이며 원본 네트워크 미디어 주소를 대신하지 않음
- 다음에 필요한 확인: 동일 페이지·프레임·재생 시간대의 HLS/DASH/MP4 요청과 연결; MediaSource/SourceBuffer 및 세그먼트 관계 확인

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 신작 ✨맛있는 유부녀 5V 합본

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 신작 ✨맛있는 유부녀 5V 합본

- 유형/HTTP: `MEDIA_DATA` / `None`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님; 성공한 2xx 응답이 확인되지 않았거나 응답 상태가 없음
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증; 요청 실패 원인, 리다이렉트, 접근 제한 및 인증 상태 확인

### BLOB_SOURCE_UNRESOLVED — 신작 ✨맛있는 유부녀 5V 합본

- 유형/HTTP: `SCRIPT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: Blob URL은 브라우저 내부 참조이며 원본 네트워크 미디어 주소를 대신하지 않음
- 다음에 필요한 확인: 동일 페이지·프레임·재생 시간대의 HLS/DASH/MP4 요청과 연결; MediaSource/SourceBuffer 및 세그먼트 관계 확인

### PLAYER_PLACEHOLDER_NOT_TITLE_VIDEO — Loading https://av19t.com/korea

- 유형/HTTP: `PLAYER_PLACEHOLDER` / `206`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 알려진 Plyr blank 초기화/빈 상태용 자산으로 분류됨
- 다음에 필요한 확인: 동일 플레이어의 이후 HLS/DASH/MP4 요청을 player_source_trace.json에서 확인

## V23 썸네일 및 광고/탭 분석

- 썸네일/이미지/트랙 참조: 384개
- 플레이어 내부 광고/스킵/소스 전환 후보: 0개
- 탭/광고 흐름 이벤트: 92개
- 주의: 이미지 요청 관측은 이미지 바이트 저장 완료를 뜻하지 않으며, VTT cue 및 sprite 좌표 파싱 여부는 개별 증거로 확인해야 합니다.
