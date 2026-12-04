# VideoInspector V3 분석 보고서

- 이벤트: 1045
- 사이트: 1
- 페이지/탭: 3
- 프레임: 5
- Player: 26
- 관측 리소스 인벤토리: 281
- 리소스 유형: {'STYLE': 21, 'FONT': 19, 'SCRIPT': 47, 'IMAGE': 137, 'TEXT_RESOURCE': 10, 'API_OR_JSON': 20, 'UNKNOWN': 12, 'MEDIA_MANIFEST': 2, 'SUBTITLE': 9, 'MEDIA_DATA': 2, 'PLAYER_PLACEHOLDER': 2}
- 미디어 후보 요청: 8
- 응답 단독 미디어 후보: 0
- 실패 요청: 25
- 수집 품질: REVIEW
- Manifest 분석: {'manifest_count': 2, 'parsed_manifest_count': 2, 'player_linked_manifest_count': 2, 'media_mime_supported_resource_count': 0, 'non_media_resource_count': 50, 'byte_signature_verified_count': 0, 'note': 'V16 records browser-observed response metadata; it does not capture media segment bodies or claim byte-signature verification.'}
- 감사 경고: ['REQUESTS_WITHOUT_TERMINAL_EVENT']
- PlayerObserver hard errors: 0
- Navigation-skip events: 0

## 사이트

- `av19t.com`

## 미디어 요청 상위 후보

- `MEDIA_MANIFEST` `200` `https://k.vdnext.com/cast2/676742bade39a243483d3688f92a7dba/v.html?tok=hj59yF0Lys_Wqzs5PWcR-Q&exp=1796371572` — PROBABLE / file_name=v.html / size=UNKNOWN / page_title=부평에서 만난 충청도 사투리녀 / page_site=av19t.com / source_host=k.vdnext.com / player_context_duration=40:59 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-7364ddbd3b68274f
- `MEDIA_DATA` `None` `blob:https://p.nnvivi.site/d3b51393-9973-4a31-ad74-7b07a084f238` — INFERRED / file_name=d3b51393-9973-4a31-ad74-7b07a084f238 / size=UNKNOWN / page_title=부평에서 만난 충청도 사투리녀 / page_site=av19t.com / source_host= / player_context_duration=40:59 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-7364ddbd3b68274f
- `SCRIPT` `200` `blob:https://p.nnvivi.site/9fbf7f7d-ad64-4144-a1e6-d73babbbb7ab` — PROBABLE / file_name=9fbf7f7d-ad64-4144-a1e6-d73babbbb7ab / size=404.30 KB (414,002 bytes) / page_title=부평에서 만난 충청도 사투리녀 / page_site=av19t.com / source_host= / player_context_duration=40:59 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-7364ddbd3b68274f
- `PLAYER_PLACEHOLDER` `None` `https://cdn.plyr.io/static/blank.mp4` — INFERRED / file_name=blank.mp4 / size=UNKNOWN / page_title=UNKNOWN / page_site=av19t.com / source_host=cdn.plyr.io / player_context_duration=40:59 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-7364ddbd3b68274f
- `MEDIA_MANIFEST` `200` `https://k.vdnext.com/cast2/2b5a0c30236487ea79562c7d5b16c17c/v.html?tok=M1RS32UJVcMht2XjNw2YsA&exp=1796371595` — PROBABLE / file_name=v.html / size=UNKNOWN / page_title=부평에서 만난 충청도 사투리녀 / page_site=av19t.com / source_host=k.vdnext.com / player_context_duration=40:59 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-24c73ac8d3bbaf95
- `MEDIA_DATA` `None` `blob:https://p.nnvivi.site/a72d7790-065b-455e-80ad-81c95578fd08` — INFERRED / file_name=a72d7790-065b-455e-80ad-81c95578fd08 / size=UNKNOWN / page_title=부평에서 만난 충청도 사투리녀 / page_site=av19t.com / source_host= / player_context_duration=40:59 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-24c73ac8d3bbaf95
- `SCRIPT` `200` `blob:https://p.nnvivi.site/9c35d7a6-48fd-449e-938f-13844292b551` — PROBABLE / file_name=9c35d7a6-48fd-449e-938f-13844292b551 / size=404.30 KB (414,002 bytes) / page_title=부평에서 만난 충청도 사투리녀 / page_site=av19t.com / source_host= / player_context_duration=40:59 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-24c73ac8d3bbaf95
- `PLAYER_PLACEHOLDER` `None` `https://cdn.plyr.io/static/blank.mp4` — INFERRED / file_name=blank.mp4 / size=UNKNOWN / page_title=UNKNOWN / page_site=av19t.com / source_host=cdn.plyr.io / player_context_duration=40:59 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-24c73ac8d3bbaf95

## Player

- `player-ce67e94bf06a8cfa` frame=frame-000002 src=`https://k.vdnext.com/cast2/08966f2cf703f13f5624368cf9f326be/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-fd8068ddd2a91625` frame=frame-000002 src=`https://k.vdnext.com/cast2/367bfd9416a0bb45babeb5ba5a4a7862/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-4b989d8decc5ac07` frame=frame-000002 src=`https://k.vdnext.com/cast2/335a97c85f2dbde68c2e4bfb7cfbded9/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-0b5f4ade8e34cce1` frame=frame-000002 src=`https://k.vdnext.com/cast2/196c3df1cac364c1bd969093fd381d45/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-67f0f1afdd16323b` frame=frame-000002 src=`https://k.vdnext.com/cast2/2e237fb6b6d1d49ea711b2de8ce3c74c/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-9f96c129604d13ff` frame=frame-000002 src=`https://k.vdnext.com/cast2/9be68868c4eb8b10fa540f290ce3a5aa/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-19149a0402f2f759` frame=frame-000002 src=`https://k.vdnext.com/cast2/1ef39f5c1c802497359dde991a951632/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-c5ca2002a3c14af4` frame=frame-000002 src=`https://k.vdnext.com/cast2/433f1c01b24d4d9c1ecd981424ca4818/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-2d0c2c825c0218d8` frame=frame-000002 src=`https://k.vdnext.com/cast2/acaa6dbfef5d73a924b63e09393ae202/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-2a4109b636397cda` frame=frame-000002 src=`https://k.vdnext.com/cast2/5f5f03bf9a39a8ac1486a18bd62b321e/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-057c1da3ed125dde` frame=frame-000002 src=`https://k.vdnext.com/cast2/4305ce87bae10cd4e3dae39733c173af/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-5b3af324a9f7b105` frame=frame-000002 src=`https://k.vdnext.com/cast2/a31d680489a6716a256b8b2f69c5dad2/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-7364ddbd3b68274f` frame=frame-000003 src=`blob:https://p.nnvivi.site/d3b51393-9973-4a31-ad74-7b07a084f238` duration=2459.9241330000427 currentTime=2113.257387 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['Hls.js', 'Plyr']
- `player-b4ec0d1bdebd7f03` frame=frame-000004 src=`https://k.vdnext.com/cast2/dba30f45af184251703cc4f646832b94/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-6b2558ed1b21bad0` frame=frame-000004 src=`https://k.vdnext.com/cast2/6466631dac22748944285ed453c03a5e/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-782aa6c2f0d16520` frame=frame-000004 src=`https://k.vdnext.com/cast2/81de388410e244462ae92fb8c37f1e9f/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-0ce94de48d9d4c4c` frame=frame-000004 src=`https://k.vdnext.com/cast2/dda9209d1b8d396738e484fb8cec12fb/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-fd62458b63adf84e` frame=frame-000004 src=`https://k.vdnext.com/cast2/0cda26dcfb0c03d69382c85352a0821b/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-9eacad70ed5ba102` frame=frame-000004 src=`https://k.vdnext.com/cast2/74fdbc888996748253673bdcb57d1b12/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-7cc50abc0b5365d8` frame=frame-000004 src=`https://k.vdnext.com/cast2/d1ae73f3d853eb50be0e2803ad3cd9a3/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-88e16df4fe506610` frame=frame-000004 src=`https://k.vdnext.com/cast2/83e4931f2fcb053008378b411e0edc59/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-361178367dc6dbf2` frame=frame-000004 src=`https://k.vdnext.com/cast2/ce9bcb019bc725f4ce5c6663467dbd3d/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-814a12a6fafc9f2a` frame=frame-000004 src=`https://k.vdnext.com/cast2/b22abd6c9b9523049febc8c7dfdd9fae/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-9994996de1b7fe7c` frame=frame-000004 src=`https://k.vdnext.com/cast2/d82fc4ca47b6943c803f902611767dfb/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-472cab88da28cc81` frame=frame-000004 src=`https://k.vdnext.com/cast2/a0eb94b58d2f991a8e42ceb1400885cc/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-24c73ac8d3bbaf95` frame=frame-000005 src=`blob:https://p.nnvivi.site/a72d7790-065b-455e-80ad-81c95578fd08` duration=2459.8574000000426 currentTime=2302.221785 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['Hls.js', 'Plyr']

## 팝업/새 페이지 관계

- `page-00001` → `page-00002` `https://av19t.com/korea/107413` (CONFIRMED)
- `page-00001` → `page-00002` `https://av19t.com/korea/107413` (CONFIRMED)
- `page-00001` → `page-00003` `https://av19t.com/korea/107018` (CONFIRMED)
- `page-00001` → `page-00003` `https://av19t.com/korea/107018` (CONFIRMED)

## 패턴

- 반복 URL: 200
- 연속 번호 후보: 73
- MIME 종류: 17

## 수집 감사

- request=281 response=276
- request without response=5
- response without request=0
- request states={'FINISHED': 254, 'FAILED': 25, 'NO_RESPONSE_OR_TERMINAL_EVENT': 2}
- sequence gaps=0
- parse errors=0
- PlayerObserver hard errors=0
- navigation skips=0


## 분석 범위 및 완료 상태

- 전체 상태: **REVIEW_REQUIRED**
- 원본 JSONL: 8/8개 읽음
- 파싱 이벤트: 1,045개
- 원본 파일 용량: 2.61 MB (2,740,653 bytes)
- JSON 파싱 오류: 0개
- Sequence 누락/중복/공백: 0 / 0 / 0

### 분석 항목별 상태

- **COMPLETE** — 원본 JSONL 파일 읽기: {"files_found": 8, "files_read": 8, "events_parsed": 1045, "bytes_read_from_files": 2740653, "line_count_including_blank": 1045}
- **COMPLETE** — JSON 파싱: {"errors": 0}
- **COMPLETE** — 이벤트 순서/중복 검증: {"sequence_gaps": 0, "duplicate_sequence_values": 0, "events_without_sequence": 0}
- **PARTIAL** — 네트워크 요청·응답 상관관계: {"requests": 281, "responses": 276}
- **COMPLETE** — 플레이어 및 Manifest 분석: {"players": 26, "manifest_count": 2, "parsed_manifests": 2}
- **NOT_PERFORMED** — 실제 파일 바이트/무결성 검증: {"reason": "V19/V20 관찰 데이터에는 미디어 세그먼트 본문 및 완성 파일 바이트 검증이 포함되지 않음"}
- **NOT_PERFORMED** — 실제 다운로드 실행: {"reason": "분석 단계에서는 다운로드 실행 여부를 검증하지 않음"}

### 사이트 보호/접근 제한 징후

- 관측 문자열: disable-devtool
- 관련 이벤트 수: 6
- 주의: 보호 기능의 존재 정황이며, 자동화 감지 또는 차단 원인을 단정하지 않습니다. 우회/비활성화는 수행하지 않습니다.

### 실제 영상/미디어 파일 정보

| 구분 | 파일명 | URL 경로 | 크기 | MIME | 코덱 | 해상도 | HTTP | 플레이어 | 후보 판정 | 실제 다운로드 테스트 |
|---|---|---|---:|---|---|---|---:|---|---|---|
| MEDIA_MANIFEST | v.html | /cast2/676742bade39a243483d3688f92a7dba/v.html | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-7364ddbd3b68274f | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | d3b51393-9973-4a31-ad74-7b07a084f238 | https://p.nnvivi.site/d3b51393-9973-4a31-ad74-7b07a084f238 | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | player-7364ddbd3b68274f | WEAK_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | v.html | /cast2/2b5a0c30236487ea79562c7d5b16c17c/v.html | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-24c73ac8d3bbaf95 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | a72d7790-065b-455e-80ad-81c95578fd08 | https://p.nnvivi.site/a72d7790-065b-455e-80ad-81c95578fd08 | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | player-24c73ac8d3bbaf95 | WEAK_CANDIDATE | NOT_PERFORMED |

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

### 추가 분석이 필요한 내용 및 다음에 필요한 데이터

#### 1. 우선순위 HIGH
- 현재 근거: Manifest가 수집/파싱됨
- 미확인/부족: Manifest 선언 리소스 4916개 중 미관측 4852개; 응답 MIME은 바이트 서명 검증이 아님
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
| `events_0001.jsonl` | READ | 3.95 KB (4,044 bytes) | 12 |
| `sites\av19t.com\bbs_search.php__d9a9284da5\events_0001.jsonl` | READ | 76.46 KB (78,291 bytes) | 53 |
| `sites\av19t.com\korea_107018__b3d6d079ef\events_0001.jsonl` | READ | 443.15 KB (453,783 bytes) | 289 |
| `sites\av19t.com\korea_107018__b3d6d079ef\events_0002.jsonl` | READ | 599.33 KB (613,712 bytes) | 83 |
| `sites\av19t.com\korea_107018__b3d6d079ef\events_0003.jsonl` | READ | 239.38 KB (245,127 bytes) | 105 |
| `sites\av19t.com\korea_107413__84616366af\events_0001.jsonl` | READ | 325.62 KB (333,435 bytes) | 242 |
| `sites\av19t.com\korea_107413__84616366af\events_0002.jsonl` | READ | 577.24 KB (591,097 bytes) | 68 |
| `sites\av19t.com\korea_107413__84616366af\events_0003.jsonl` | READ | 411.29 KB (421,164 bytes) | 193 |


## V23 실제 재생 영상 추적 및 다운로드 가능성 진단

실제 다운로드 및 파일 무결성 검증을 수행하지 않았다면 다운로드 성공으로 단정하지 않습니다.

- 확인된 외부 사이트: 1개\n- 탭(Page 객체): 3개\n- 고유 HTTP 페이지 URL: 3개\n- 브라우저 내부 페이지: 0개\n- 알려진 플레이어 placeholder: 2개 (본 영상 후보에서 제외)\n- 플레이어 연결 미디어 후보: 4개\n- `player_source_trace.json`에서 blank 자산 이후 같은 플레이어/프레임의 실제 미디어 요청을 확인하세요.\n\n### STREAM_CANDIDATE_VALIDATION_REQUIRED — 부평에서 만난 충청도 사투리녀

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

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 부평에서 만난 충청도 사투리녀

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

## V23 썸네일 및 광고/탭 분석

- 썸네일/이미지/트랙 참조: 2745개
- 플레이어 내부 광고/스킵/소스 전환 후보: 0개
- 탭/광고 흐름 이벤트: 46개
- 주의: 이미지 요청 관측은 이미지 바이트 저장 완료를 뜻하지 않으며, VTT cue 및 sprite 좌표 파싱 여부는 개별 증거로 확인해야 합니다.
