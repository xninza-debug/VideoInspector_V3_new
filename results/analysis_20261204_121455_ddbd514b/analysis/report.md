# VideoInspector V3 분석 보고서

- 이벤트: 2479
- 사이트: 1
- 페이지/탭: 2
- 프레임: 5
- Player: 27
- 관측 리소스 인벤토리: 706
- 리소스 유형: {'TEXT_RESOURCE': 21, 'STYLE': 53, 'FONT': 31, 'SCRIPT': 98, 'IMAGE': 449, 'API_OR_JSON': 26, 'UNKNOWN': 13, 'MEDIA_MANIFEST': 3, 'MEDIA_DATA': 3, 'SUBTITLE': 7, 'PLAYER_PLACEHOLDER': 2}
- 미디어 후보 요청: 11
- 응답 단독 미디어 후보: 0
- 실패 요청: 37
- 수집 품질: GOOD
- Manifest 분석: {'manifest_count': 3, 'parsed_manifest_count': 3, 'player_linked_manifest_count': 3, 'media_mime_supported_resource_count': 0, 'non_media_resource_count': 42, 'byte_signature_verified_count': 0, 'note': 'V16 records browser-observed response metadata; it does not capture media segment bodies or claim byte-signature verification.'}
- 감사 경고: ['TRANSIENT_PLAYER_NAVIGATION_SKIPS']
- PlayerObserver hard errors: 0
- Navigation-skip events: 3

## 사이트

- `av19t.com`

## 미디어 요청 상위 후보

- `MEDIA_MANIFEST` `200` `https://k.vdnext.com/cast2/2cd3c89822263414bfb3f3ce8ae43057/v.html?tok=GEGfcLETjIn2mqoTsrBLPQ&exp=1796354411` — PROBABLE / file_name=v.html / size=UNKNOWN / page_title=한빛 261202 / page_site=av19t.com / source_host=k.vdnext.com / player_context_duration=20:36 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-fa53800feae8f39a
- `MEDIA_DATA` `None` `blob:https://p.nnvivi.site/445630af-a7d2-4b6e-90cf-926b9c57e89f` — INFERRED / file_name=445630af-a7d2-4b6e-90cf-926b9c57e89f / size=UNKNOWN / page_title=한빛 261202 / page_site=av19t.com / source_host= / player_context_duration=20:36 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-fa53800feae8f39a
- `SCRIPT` `200` `blob:https://p.nnvivi.site/b3ab5817-53d9-428a-aa60-f7b18e5f429f` — PROBABLE / file_name=b3ab5817-53d9-428a-aa60-f7b18e5f429f / size=404.30 KB (414,002 bytes) / page_title=한빛 261202 / page_site=av19t.com / source_host= / player_context_duration=20:36 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-fa53800feae8f39a
- `PLAYER_PLACEHOLDER` `206` `https://cdn.plyr.io/static/blank.mp4` — CONFIRMED / file_name=blank.mp4 / size=1.74 KB (1,777 bytes) / page_title=Loading https://av19t.com/bbs/best.php / page_site=av19t.com / source_host=cdn.plyr.io / player_context_duration=20:36 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-fa53800feae8f39a
- `MEDIA_MANIFEST` `200` `https://k.vdnext.com/cast2/1202fdcdb16e8d90d7c3cc19f5499043/v.html?tok=nzKBLzgl_e7vcSqrsJrrdw&exp=1796354444` — PROBABLE / file_name=v.html / size=UNKNOWN / page_title=일하는중이에요 / page_site=av19t.com / source_host=k.vdnext.com / player_context_duration=26:11 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-6b19ceff1be4365e
- `MEDIA_DATA` `None` `blob:https://p.nnvivi.site/42f5b248-65ec-4967-9a8e-5d54407373d0` — INFERRED / file_name=42f5b248-65ec-4967-9a8e-5d54407373d0 / size=UNKNOWN / page_title=일하는중이에요 / page_site=av19t.com / source_host= / player_context_duration=26:11 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-6b19ceff1be4365e
- `SCRIPT` `200` `blob:https://p.nnvivi.site/a477aa60-2c27-4083-9e20-a1b3a204ce65` — PROBABLE / file_name=a477aa60-2c27-4083-9e20-a1b3a204ce65 / size=404.30 KB (414,002 bytes) / page_title=일하는중이에요 / page_site=av19t.com / source_host= / player_context_duration=26:11 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-6b19ceff1be4365e
- `PLAYER_PLACEHOLDER` `206` `https://cdn.plyr.io/static/blank.mp4` — CONFIRMED / file_name=blank.mp4 / size=1.74 KB (1,777 bytes) / page_title=Loading https://av19t.com/bbs/search.php?sfl=wr_subject%7C%7Cwr_content&sop=and&rows=24&onetable=&page=1&stx=%EC%B9%B4%EC%82%AC%EB%85%B8%EB%B0%94 / page_site=av19t.com / source_host=cdn.plyr.io / player_context_duration=26:11 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-6b19ceff1be4365e
- `MEDIA_MANIFEST` `200` `https://k.vdnext.com/n6/jm/v/66951a62d3gogo/script.html?tok=D2ibcd1bOI1e9vCi7tWYKg&exp=1796368585` — PROBABLE / file_name=script.html / size=UNKNOWN / page_title=온동네방네 여자들을 후리고 다니는 카사노바 남-331 / page_site=av19t.com / source_host=k.vdnext.com / player_context_duration=10:28 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-57777bc3d1210c01
- `MEDIA_DATA` `None` `blob:https://p.nnvivi.site/b127050b-dba7-4fef-9c68-00525b2b0224` — INFERRED / file_name=b127050b-dba7-4fef-9c68-00525b2b0224 / size=UNKNOWN / page_title=온동네방네 여자들을 후리고 다니는 카사노바 남-331 / page_site=av19t.com / source_host= / player_context_duration=10:28 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-57777bc3d1210c01
- `SCRIPT` `200` `blob:https://p.nnvivi.site/ff1c885b-8308-442d-8084-2b3db13540a4` — PROBABLE / file_name=ff1c885b-8308-442d-8084-2b3db13540a4 / size=539.82 KB (552,777 bytes) / page_title=온동네방네 여자들을 후리고 다니는 카사노바 남-331 / page_site=av19t.com / source_host= / player_context_duration=10:28 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-57777bc3d1210c01

## Player

- `player-7f866c8894a04a57` frame=frame-000001 src=`https://k.vdnext.com/cast2/eb90e8960858584ffa492f7d5ddea7cb/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-dd8b47e09f4f0fcf` frame=frame-000001 src=`https://k.vdnext.com/cast2/1b92dff53800c9b7d4a1f94507e5653f/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-2cf6edc2b51bb568` frame=frame-000001 src=`https://k.vdnext.com/cast2/60c3663587199f35e16798dcd79c341f/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-568288acbe320e81` frame=frame-000001 src=`https://k.vdnext.com/cast2/af7c643fe414764708133b7317928f72/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-49c73d271ffd7e8c` frame=frame-000001 src=`https://k.vdnext.com/cast2/ac1bb6391a5bc745dd60ce467f5212c7/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-94f2e120340caf2c` frame=frame-000001 src=`https://k.vdnext.com/cast2/69e9f135b85e5fe6eb97cad823ba54a7/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-4a341cfec1cf7a8f` frame=frame-000001 src=`https://k.vdnext.com/cast2/0f7f1438eb4b7b78b03b28fc3bc5e47a/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-eb22bbe718a4adc8` frame=frame-000001 src=`https://k.vdnext.com/cast2/0de438d554dec81140edb98419dffecb/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-ec98c9cbca8f0111` frame=frame-000001 src=`https://k.vdnext.com/cast2/81017d565c954b9c62aa8ebb9dee41b4/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-9b26877165929e56` frame=frame-000001 src=`https://k.vdnext.com/cast2/17accf100bc610fc45f5d0cd3a42d263/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-358e10566bd96e95` frame=frame-000001 src=`https://k.vdnext.com/cast2/d624c72c5a2870647383b45331ef3349/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-f387e8c05dffc6f5` frame=frame-000001 src=`https://k.vdnext.com/cast2/561d65e9b89fe9a712bb387ac28f68fa/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-fa53800feae8f39a` frame=frame-000002 src=`blob:https://p.nnvivi.site/445630af-a7d2-4b6e-90cf-926b9c57e89f` duration=1236.24 currentTime=885.65493 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['Hls.js', 'Plyr']
- `player-6b19ceff1be4365e` frame=frame-000003 src=`blob:https://p.nnvivi.site/42f5b248-65ec-4967-9a8e-5d54407373d0` duration=1571.30306699997 currentTime=1250.998882 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['Hls.js', 'Plyr']
- `player-076365adf1803bbf` frame=frame-000004 src=`https://k.vdnext.com/cast2/4e72f9a6be1e18cf50d17b3eea82d1c2/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-1324dad80601aca9` frame=frame-000004 src=`https://k.vdnext.com/cast2/1fde977adff923e76e958bb62e4ec357/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-0e3bc1b8aa19b486` frame=frame-000004 src=`https://k.vdnext.com/cast2/14eb3c5d163af0ad26f2596f5c4f3423/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-78ebb20941fd52b5` frame=frame-000004 src=`https://k.vdnext.com/cast2/367bfd9416a0bb45babeb5ba5a4a7862/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-976cbc202e95dda3` frame=frame-000004 src=`https://k.vdnext.com/cast2/ab016f033d78ba06632298fe6add10bd/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-5dd2896f41d296c0` frame=frame-000004 src=`https://k.vdnext.com/cast2/0e19db6e915adb1e47d5741d43465887/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-435e8e86a35502f3` frame=frame-000004 src=`https://k.vdnext.com/cast2/12b37eda9e898a3c02f390c358ba8813/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-b0fd64e077420fb6` frame=frame-000004 src=`https://k.vdnext.com/cast2/899bfc53f427afdc107f8b1286dfb5c5/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-eaa1041fc6657339` frame=frame-000004 src=`https://k.vdnext.com/cast2/860c8c7b0eb942a8db52fa2f901573c8/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-9c80302e733f0560` frame=frame-000004 src=`https://k.vdnext.com/cast2/74fdbc888996748253673bdcb57d1b12/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-70854c50649208aa` frame=frame-000004 src=`https://k.vdnext.com/cast2/def560cf4f8f0ff4a5554fccf759535a/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-0183dd7122d40ba0` frame=frame-000004 src=`https://k.vdnext.com/cast2/35f5a1159bba6c1f3572e002443e2329/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-57777bc3d1210c01` frame=frame-000005 src=`blob:https://p.nnvivi.site/b127050b-dba7-4fef-9c68-00525b2b0224` duration=628.50002 currentTime=494.557944 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['Hls.js', 'Plyr']

## 팝업/새 페이지 관계

- `page-00001` → `page-00002` `https://av19t.com/korea/14921` (CONFIRMED)
- `page-00001` → `page-00002` `https://av19t.com/korea/14921` (CONFIRMED)

## 패턴

- 반복 URL: 200
- 연속 번호 후보: 133
- MIME 종류: 19

## 수집 감사

- request=706 response=692
- request without response=14
- response without request=0
- request states={'FINISHED': 669, 'FAILED': 37}
- sequence gaps=0
- parse errors=0
- PlayerObserver hard errors=0
- navigation skips=3


## 분석 범위 및 완료 상태

- 전체 상태: **REVIEW_REQUIRED**
- 원본 JSONL: 19/19개 읽음
- 파싱 이벤트: 2,479개
- 원본 파일 용량: 4.93 MB (5,169,812 bytes)
- JSON 파싱 오류: 0개
- Sequence 누락/중복/공백: 0 / 0 / 0

### 분석 항목별 상태

- **COMPLETE** — 원본 JSONL 파일 읽기: {"files_found": 19, "files_read": 19, "events_parsed": 2479, "bytes_read_from_files": 5169812, "line_count_including_blank": 2479}
- **COMPLETE** — JSON 파싱: {"errors": 0}
- **COMPLETE** — 이벤트 순서/중복 검증: {"sequence_gaps": 0, "duplicate_sequence_values": 0, "events_without_sequence": 0}
- **PARTIAL** — 네트워크 요청·응답 상관관계: {"requests": 706, "responses": 692}
- **COMPLETE** — 플레이어 및 Manifest 분석: {"players": 27, "manifest_count": 3, "parsed_manifests": 3}
- **NOT_PERFORMED** — 실제 파일 바이트/무결성 검증: {"reason": "V19/V20 관찰 데이터에는 미디어 세그먼트 본문 및 완성 파일 바이트 검증이 포함되지 않음"}
- **NOT_PERFORMED** — 실제 다운로드 실행: {"reason": "분석 단계에서는 다운로드 실행 여부를 검증하지 않음"}

### 실제 영상/미디어 파일 정보

| 구분 | 파일명 | URL 경로 | 크기 | MIME | 코덱 | 해상도 | HTTP | 플레이어 | 후보 판정 | 실제 다운로드 테스트 |
|---|---|---|---:|---|---|---|---:|---|---|---|
| MEDIA_MANIFEST | v.html | /cast2/2cd3c89822263414bfb3f3ce8ae43057/v.html | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-fa53800feae8f39a | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 445630af-a7d2-4b6e-90cf-926b9c57e89f | https://p.nnvivi.site/445630af-a7d2-4b6e-90cf-926b9c57e89f | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | player-fa53800feae8f39a | WEAK_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | v.html | /cast2/1202fdcdb16e8d90d7c3cc19f5499043/v.html | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-6b19ceff1be4365e | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 42f5b248-65ec-4967-9a8e-5d54407373d0 | https://p.nnvivi.site/42f5b248-65ec-4967-9a8e-5d54407373d0 | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | player-6b19ceff1be4365e | WEAK_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | script.html | /n6/jm/v/66951a62d3gogo/script.html | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-57777bc3d1210c01 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | b127050b-dba7-4fef-9c68-00525b2b0224 | https://p.nnvivi.site/b127050b-dba7-4fef-9c68-00525b2b0224 | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | player-57777bc3d1210c01 | WEAK_CANDIDATE | NOT_PERFORMED |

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

### 추가 분석이 필요한 내용 및 다음에 필요한 데이터

#### 1. 우선순위 HIGH
- 현재 근거: Manifest가 수집/파싱됨
- 미확인/부족: Manifest 선언 리소스 2869개 중 미관측 2816개; 응답 MIME은 바이트 서명 검증이 아님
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
| `events_0001.jsonl` | READ | 3.10 KB (3,175 bytes) | 11 |
| `sites\av19t.com\bbs_best.php__30fa16b8a8\events_0001.jsonl` | READ | 245.32 KB (251,208 bytes) | 135 |
| `sites\av19t.com\bbs_best.php__335fae254f\events_0001.jsonl` | READ | 141.01 KB (144,398 bytes) | 113 |
| `sites\av19t.com\bbs_best.php__480629722a\events_0001.jsonl` | READ | 192.76 KB (197,387 bytes) | 88 |
| `sites\av19t.com\bbs_best.php__ae1d8c6dc0\events_0001.jsonl` | READ | 141.16 KB (144,548 bytes) | 78 |
| `sites\av19t.com\bbs_search.php__419144c881\events_0001.jsonl` | READ | 267.31 KB (273,721 bytes) | 168 |
| `sites\av19t.com\bbs_search.php__5a280d6c3d\events_0001.jsonl` | READ | 30.88 KB (31,617 bytes) | 13 |
| `sites\av19t.com\bbs_search.php__befe7175cf\events_0001.jsonl` | READ | 210.35 KB (215,402 bytes) | 111 |
| `sites\av19t.com\bbs_search.php__c3492f95d5\events_0001.jsonl` | READ | 103.81 KB (106,305 bytes) | 39 |
| `sites\av19t.com\bbs_search.php__ec93ef0854\events_0001.jsonl` | READ | 215.40 KB (220,571 bytes) | 105 |
| `sites\av19t.com\korea_109797__2d1cde097e\events_0001.jsonl` | READ | 599.75 KB (614,143 bytes) | 280 |
| `sites\av19t.com\korea_109797__2d1cde097e\events_0002.jsonl` | READ | 538.23 KB (551,149 bytes) | 203 |
| `sites\av19t.com\korea_109850__ae2af623a2\events_0001.jsonl` | READ | 428.11 KB (438,385 bytes) | 294 |
| `sites\av19t.com\korea_109850__ae2af623a2\events_0002.jsonl` | READ | 600.02 KB (614,421 bytes) | 153 |
| `sites\av19t.com\korea_109850__ae2af623a2\events_0003.jsonl` | READ | 36.66 KB (37,537 bytes) | 22 |
| `sites\av19t.com\korea_14921__e2edc59cf8\events_0001.jsonl` | READ | 595.36 KB (609,648 bytes) | 328 |
| `sites\av19t.com\korea_14921__e2edc59cf8\events_0002.jsonl` | READ | 218.99 KB (224,245 bytes) | 55 |
| `sites\av19t.com\korea__d3d58068fd\events_0001.jsonl` | READ | 412.51 KB (422,413 bytes) | 272 |
| `sites\av19t.com\root__cfc9cc12e2\events_0001.jsonl` | READ | 67.91 KB (69,539 bytes) | 11 |


## V23 실제 재생 영상 추적 및 다운로드 가능성 진단

실제 다운로드 및 파일 무결성 검증을 수행하지 않았다면 다운로드 성공으로 단정하지 않습니다.

- 확인된 외부 사이트: 1개\n- 탭(Page 객체): 2개\n- 고유 HTTP 페이지 URL: 2개\n- 브라우저 내부 페이지: 0개\n- 알려진 플레이어 placeholder: 2개 (본 영상 후보에서 제외)\n- 플레이어 연결 미디어 후보: 6개\n- `player_source_trace.json`에서 blank 자산 이후 같은 플레이어/프레임의 실제 미디어 요청을 확인하세요.\n\n### STREAM_CANDIDATE_VALIDATION_REQUIRED — 한빛 261202

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 한빛 261202

- 유형/HTTP: `MEDIA_DATA` / `None`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님; 성공한 2xx 응답이 확인되지 않았거나 응답 상태가 없음
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증; 요청 실패 원인, 리다이렉트, 접근 제한 및 인증 상태 확인

### BLOB_SOURCE_UNRESOLVED — 한빛 261202

- 유형/HTTP: `SCRIPT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: Blob URL은 브라우저 내부 참조이며 원본 네트워크 미디어 주소를 대신하지 않음
- 다음에 필요한 확인: 동일 페이지·프레임·재생 시간대의 HLS/DASH/MP4 요청과 연결; MediaSource/SourceBuffer 및 세그먼트 관계 확인

### PLAYER_PLACEHOLDER_NOT_TITLE_VIDEO — Loading https://av19t.com/bbs/best.php

- 유형/HTTP: `PLAYER_PLACEHOLDER` / `206`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 알려진 Plyr blank 초기화/빈 상태용 자산으로 분류됨
- 다음에 필요한 확인: 동일 플레이어의 이후 HLS/DASH/MP4 요청을 player_source_trace.json에서 확인

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 일하는중이에요

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 일하는중이에요

- 유형/HTTP: `MEDIA_DATA` / `None`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님; 성공한 2xx 응답이 확인되지 않았거나 응답 상태가 없음
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증; 요청 실패 원인, 리다이렉트, 접근 제한 및 인증 상태 확인

### BLOB_SOURCE_UNRESOLVED — 일하는중이에요

- 유형/HTTP: `SCRIPT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: Blob URL은 브라우저 내부 참조이며 원본 네트워크 미디어 주소를 대신하지 않음
- 다음에 필요한 확인: 동일 페이지·프레임·재생 시간대의 HLS/DASH/MP4 요청과 연결; MediaSource/SourceBuffer 및 세그먼트 관계 확인

### PLAYER_PLACEHOLDER_NOT_TITLE_VIDEO — Loading https://av19t.com/bbs/search.php?sfl=wr_subject%7C%7Cwr_content&sop=and&rows=24&onetable=&page=1&stx=%EC%B9%B4%EC%82%AC%EB%85%B8%EB%B0%94

- 유형/HTTP: `PLAYER_PLACEHOLDER` / `206`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 알려진 Plyr blank 초기화/빈 상태용 자산으로 분류됨
- 다음에 필요한 확인: 동일 플레이어의 이후 HLS/DASH/MP4 요청을 player_source_trace.json에서 확인

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 온동네방네 여자들을 후리고 다니는 카사노바 남-331

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 온동네방네 여자들을 후리고 다니는 카사노바 남-331

- 유형/HTTP: `MEDIA_DATA` / `None`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님; 성공한 2xx 응답이 확인되지 않았거나 응답 상태가 없음
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증; 요청 실패 원인, 리다이렉트, 접근 제한 및 인증 상태 확인

### BLOB_SOURCE_UNRESOLVED — 온동네방네 여자들을 후리고 다니는 카사노바 남-331

- 유형/HTTP: `SCRIPT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: Blob URL은 브라우저 내부 참조이며 원본 네트워크 미디어 주소를 대신하지 않음
- 다음에 필요한 확인: 동일 페이지·프레임·재생 시간대의 HLS/DASH/MP4 요청과 연결; MediaSource/SourceBuffer 및 세그먼트 관계 확인

## V23 썸네일 및 광고/탭 분석

- 썸네일/이미지/트랙 참조: 2033개
- 플레이어 내부 광고/스킵/소스 전환 후보: 0개
- 탭/광고 흐름 이벤트: 128개
- 주의: 이미지 요청 관측은 이미지 바이트 저장 완료를 뜻하지 않으며, VTT cue 및 sprite 좌표 파싱 여부는 개별 증거로 확인해야 합니다.
