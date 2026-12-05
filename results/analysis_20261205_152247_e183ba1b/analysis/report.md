# VideoInspector V3 분석 보고서

- 이벤트: 1006
- 사이트: 1
- 페이지/탭: 3
- 프레임: 5
- Player: 26
- 관측 리소스 인벤토리: 261
- 리소스 유형: {'STYLE': 22, 'FONT': 13, 'SCRIPT': 47, 'IMAGE': 123, 'TEXT_RESOURCE': 8, 'API_OR_JSON': 17, 'UNKNOWN': 11, 'MEDIA_MANIFEST': 2, 'SUBTITLE': 12, 'MEDIA_DATA': 4, 'PLAYER_PLACEHOLDER': 2}
- 미디어 후보 요청: 10
- 응답 단독 미디어 후보: 0
- 실패 요청: 27
- 수집 품질: REVIEW
- Manifest 분석: {'manifest_count': 2, 'parsed_manifest_count': 2, 'player_linked_manifest_count': 2, 'media_mime_supported_resource_count': 0, 'non_media_resource_count': 44, 'byte_signature_verified_count': 0, 'note': 'V16 records browser-observed response metadata; it does not capture media segment bodies or claim byte-signature verification.'}
- 감사 경고: ['REQUESTS_WITHOUT_TERMINAL_EVENT']
- PlayerObserver hard errors: 0
- Navigation-skip events: 0

## 사이트

- `av19t.com`

## 미디어 요청 상위 후보

- `MEDIA_MANIFEST` `200` `https://k.vdnext.com/cast2/4a492253925e79b377c4c30f847e2358/v.html?tok=I393zGUnLSPE8eacx2K6og&exp=1796452077` — PROBABLE / file_name=v.html / size=UNKNOWN / page_title=소장) 색밝기보정 음량200%업 – MZ의 썸타는 방식 / page_site=av19t.com / source_host=k.vdnext.com / player_context_duration=20:25 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-7364ddbd3b68274f
- `MEDIA_DATA` `None` `blob:https://p.nnvivi.site/458d8620-5ab1-44c9-9df8-cf35c223ca28` — INFERRED / file_name=458d8620-5ab1-44c9-9df8-cf35c223ca28 / size=UNKNOWN / page_title=소장) 색밝기보정 음량200%업 – MZ의 썸타는 방식 / page_site=av19t.com / source_host= / player_context_duration=20:25 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-7364ddbd3b68274f
- `SCRIPT` `200` `blob:https://p.nnvivi.site/eb92bec4-a307-43a9-a7e7-49086b137ca3` — PROBABLE / file_name=eb92bec4-a307-43a9-a7e7-49086b137ca3 / size=404.30 KB (414,002 bytes) / page_title=소장) 색밝기보정 음량200%업 – MZ의 썸타는 방식 / page_site=av19t.com / source_host= / player_context_duration=20:25 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-7364ddbd3b68274f
- `MEDIA_DATA` `206` `https://hazelhaven847.site/s/cast2/4a492253925e79b377c4c30f847e2358/ODkwYS12MDA2NTI.xml` — PROBABLE / file_name=ODkwYS12MDA2NTI.xml / size=375.00 KB (384,000 bytes) / page_title=소장) 색밝기보정 음량200%업 – MZ의 썸타는 방식 / page_site=av19t.com / source_host=hazelhaven847.site / player_context_duration=20:25 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=STRONG_DIRECT_CANDIDATE / player=player-7364ddbd3b68274f
- `MEDIA_DATA` `206` `https://mapleglade323.site/s/cast2/4a492253925e79b377c4c30f847e2358/ODkwYS12MDA5OTM.xml` — PROBABLE / file_name=ODkwYS12MDA5OTM.xml / size=375.00 KB (384,000 bytes) / page_title=소장) 색밝기보정 음량200%업 – MZ의 썸타는 방식 / page_site=av19t.com / source_host=mapleglade323.site / player_context_duration=20:25 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=STRONG_DIRECT_CANDIDATE / player=player-7364ddbd3b68274f
- `PLAYER_PLACEHOLDER` `None` `https://cdn.plyr.io/static/blank.mp4` — INFERRED / file_name=blank.mp4 / size=UNKNOWN / page_title=UNKNOWN / page_site=av19t.com / source_host=cdn.plyr.io / player_context_duration=20:25 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-7364ddbd3b68274f
- `MEDIA_MANIFEST` `200` `https://k.vdnext.com/cast2/59d74f6e06258a9d2d23e7312bca7e47/v.html?tok=uZjdggLIyWX1HWJ3z27TmQ&exp=1796452098` — PROBABLE / file_name=v.html / size=UNKNOWN / page_title=MZ의 썸타는 방식 4K 업스케일링 / page_site=av19t.com / source_host=k.vdnext.com / player_context_duration=20:25 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-24c73ac8d3bbaf95
- `MEDIA_DATA` `None` `blob:https://p.nnvivi.site/c60acdd0-3496-47e6-9b75-f50fea155b26` — INFERRED / file_name=c60acdd0-3496-47e6-9b75-f50fea155b26 / size=UNKNOWN / page_title=MZ의 썸타는 방식 4K 업스케일링 / page_site=av19t.com / source_host= / player_context_duration=20:25 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-24c73ac8d3bbaf95
- `SCRIPT` `200` `blob:https://p.nnvivi.site/d191f081-a9ed-4164-9eeb-fd41ac8724bb` — PROBABLE / file_name=d191f081-a9ed-4164-9eeb-fd41ac8724bb / size=404.30 KB (414,002 bytes) / page_title=MZ의 썸타는 방식 4K 업스케일링 / page_site=av19t.com / source_host= / player_context_duration=20:25 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-24c73ac8d3bbaf95
- `PLAYER_PLACEHOLDER` `None` `https://cdn.plyr.io/static/blank.mp4` — INFERRED / file_name=blank.mp4 / size=UNKNOWN / page_title=UNKNOWN / page_site=av19t.com / source_host=cdn.plyr.io / player_context_duration=20:25 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-24c73ac8d3bbaf95

## Player

- `player-ce67e94bf06a8cfa` frame=frame-000002 src=`https://k.vdnext.com/cast2/5568d36a65ffdfe44e1c4125abd95d07/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-fd8068ddd2a91625` frame=frame-000002 src=`https://k.vdnext.com/cast2/81de388410e244462ae92fb8c37f1e9f/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-4b989d8decc5ac07` frame=frame-000002 src=`https://k.vdnext.com/cast2/935aeacff1ca906edb5d7ae65041e471/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-0b5f4ade8e34cce1` frame=frame-000002 src=`https://k.vdnext.com/cast2/e256812f16c9c6bac5a3b5d06a350e8f/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-67f0f1afdd16323b` frame=frame-000002 src=`https://k.vdnext.com/cast2/7627c669c83335bf759daf6b55f0f588/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-9f96c129604d13ff` frame=frame-000002 src=`https://k.vdnext.com/cast2/cf5df34c4addc32e68ac060911534833/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-19149a0402f2f759` frame=frame-000002 src=`https://k.vdnext.com/cast2/cb4891a37884426cf72b84becbcccf48/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-c5ca2002a3c14af4` frame=frame-000002 src=`https://k.vdnext.com/cast2/88dc752b7cd3ee15296dda9a89e06473/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-2d0c2c825c0218d8` frame=frame-000002 src=`https://k.vdnext.com/cast2/4627e1917840788b3fdb53d02804535e/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-2a4109b636397cda` frame=frame-000002 src=`https://k.vdnext.com/cast2/bf206353691b987060d1526c5fd9e054/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-057c1da3ed125dde` frame=frame-000002 src=`https://k.vdnext.com/cast2/df4126a56f386e477e1e2ce276fcac0e/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-5b3af324a9f7b105` frame=frame-000002 src=`https://k.vdnext.com/cast2/65213d7ec593175444fe49615f0f7390/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-7364ddbd3b68274f` frame=frame-000003 src=`blob:https://p.nnvivi.site/458d8620-5ab1-44c9-9df8-cf35c223ca28` duration=1225.733333 currentTime=999.194099 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['Hls.js', 'Plyr']
- `player-b4ec0d1bdebd7f03` frame=frame-000004 src=`https://k.vdnext.com/cast2/70ddd902c7b2e4e87471e92818ff8ffa/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-6b2558ed1b21bad0` frame=frame-000004 src=`https://k.vdnext.com/cast2/b22abd6c9b9523049febc8c7dfdd9fae/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-782aa6c2f0d16520` frame=frame-000004 src=`https://k.vdnext.com/cast2/6a8b2162930a9b4eba785fbd41fde45e/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-0ce94de48d9d4c4c` frame=frame-000004 src=`https://k.vdnext.com/cast2/a0eb94b58d2f991a8e42ceb1400885cc/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-fd62458b63adf84e` frame=frame-000004 src=`https://k.vdnext.com/cast2/da8a86eda3c97e5b43a34003e77024ed/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-9eacad70ed5ba102` frame=frame-000004 src=`https://k.vdnext.com/cast2/61857ca0a0067d95c569f97bd11120c2/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-7cc50abc0b5365d8` frame=frame-000004 src=`https://k.vdnext.com/cast2/6b1292290fec7ff1d0b3011b01c8e34b/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-88e16df4fe506610` frame=frame-000004 src=`https://k.vdnext.com/cast2/c7e42166474501b1daa0e8299aa9e3a2/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-361178367dc6dbf2` frame=frame-000004 src=`https://k.vdnext.com/cast2/8252d7274653dffd919b4578be2acdbe/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-814a12a6fafc9f2a` frame=frame-000004 src=`https://k.vdnext.com/cast2/22144c10ecf4fcbd5b8530dca3eab1a3/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-9994996de1b7fe7c` frame=frame-000004 src=`https://k.vdnext.com/cast2/57c088504dce8e113b819aa76685d84d/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-472cab88da28cc81` frame=frame-000004 src=`https://k.vdnext.com/cast2/92283f4a20caecee177cfc98baaa4e64/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-24c73ac8d3bbaf95` frame=frame-000005 src=`blob:https://p.nnvivi.site/c60acdd0-3496-47e6-9b75-f50fea155b26` duration=1225.7097300000094 currentTime=1104.616835 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['Hls.js', 'Plyr']

## 팝업/새 페이지 관계

- `page-00001` → `page-00002` `https://av19t.com/korea/109759` (CONFIRMED)
- `page-00001` → `page-00002` `https://av19t.com/korea/109759` (CONFIRMED)
- `page-00001` → `page-00003` `https://av19t.com/korea/106176` (CONFIRMED)
- `page-00001` → `page-00003` `https://av19t.com/korea/106176` (CONFIRMED)

## 패턴

- 반복 URL: 183
- 연속 번호 후보: 57
- MIME 종류: 17

## 수집 감사

- request=261 response=249
- request without response=12
- response without request=0
- request states={'FINISHED': 232, 'FAILED': 27, 'NO_RESPONSE_OR_TERMINAL_EVENT': 2}
- sequence gaps=0
- parse errors=0
- PlayerObserver hard errors=0
- navigation skips=0


## 분석 범위 및 완료 상태

- 전체 상태: **REVIEW_REQUIRED**
- 원본 JSONL: 10/10개 읽음
- 파싱 이벤트: 1,006개
- 원본 파일 용량: 3.48 MB (3,651,611 bytes)
- JSON 파싱 오류: 0개
- Sequence 누락/중복/공백: 0 / 0 / 0

### 분석 항목별 상태

- **COMPLETE** — 원본 JSONL 파일 읽기: {"files_found": 10, "files_read": 10, "events_parsed": 1006, "bytes_read_from_files": 3651611, "line_count_including_blank": 1006}
- **COMPLETE** — JSON 파싱: {"errors": 0}
- **COMPLETE** — 이벤트 순서/중복 검증: {"sequence_gaps": 0, "duplicate_sequence_values": 0, "events_without_sequence": 0}
- **PARTIAL** — 네트워크 요청·응답 상관관계: {"requests": 261, "responses": 249}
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
| MEDIA_MANIFEST | v.html | /cast2/4a492253925e79b377c4c30f847e2358/v.html | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-7364ddbd3b68274f | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 458d8620-5ab1-44c9-9df8-cf35c223ca28 | https://p.nnvivi.site/458d8620-5ab1-44c9-9df8-cf35c223ca28 | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | player-7364ddbd3b68274f | WEAK_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | ODkwYS12MDA2NTI.xml | /s/cast2/4a492253925e79b377c4c30f847e2358/ODkwYS12MDA2NTI.xml | 375.00 KB (384,000 bytes) | application/xml | UNKNOWN | UNKNOWN | 206 | player-7364ddbd3b68274f | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | ODkwYS12MDA5OTM.xml | /s/cast2/4a492253925e79b377c4c30f847e2358/ODkwYS12MDA5OTM.xml | 375.00 KB (384,000 bytes) | application/xml | UNKNOWN | UNKNOWN | 206 | player-7364ddbd3b68274f | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | v.html | /cast2/59d74f6e06258a9d2d23e7312bca7e47/v.html | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-24c73ac8d3bbaf95 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | c60acdd0-3496-47e6-9b75-f50fea155b26 | https://p.nnvivi.site/c60acdd0-3496-47e6-9b75-f50fea155b26 | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | player-24c73ac8d3bbaf95 | WEAK_CANDIDATE | NOT_PERFORMED |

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

### 추가 분석이 필요한 내용 및 다음에 필요한 데이터

#### 1. 우선순위 HIGH
- 현재 근거: Manifest가 수집/파싱됨
- 미확인/부족: Manifest 선언 리소스 2445개 중 미관측 2394개; 응답 MIME은 바이트 서명 검증이 아님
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
| `events_0001.jsonl` | READ | 3.65 KB (3,734 bytes) | 12 |
| `sites\av19t.com\bbs_search.php__96c094b65c\events_0001.jsonl` | READ | 95.81 KB (98,113 bytes) | 54 |
| `sites\av19t.com\korea_106176__373c268406\events_0001.jsonl` | READ | 596.87 KB (611,194 bytes) | 297 |
| `sites\av19t.com\korea_106176__373c268406\events_0002.jsonl` | READ | 426.54 KB (436,776 bytes) | 157 |
| `sites\av19t.com\korea_106176__373c268406\events_0003.jsonl` | READ | 901.98 KB (923,632 bytes) | 1 |
| `sites\av19t.com\korea_106176__373c268406\events_0004.jsonl` | READ | 80.55 KB (82,484 bytes) | 31 |
| `sites\av19t.com\korea_109759__fed11519c0\events_0001.jsonl` | READ | 495.57 KB (507,462 bytes) | 307 |
| `sites\av19t.com\korea_109759__fed11519c0\events_0002.jsonl` | READ | 335.20 KB (343,241 bytes) | 57 |
| `sites\av19t.com\korea_109759__fed11519c0\events_0003.jsonl` | READ | 592.70 KB (606,922 bytes) | 81 |
| `sites\av19t.com\korea_109759__fed11519c0\events_0004.jsonl` | READ | 37.16 KB (38,053 bytes) | 9 |


## 자동 이슈 인덱스 (V29)

- 감지 이슈: 201개\n- 원본 JSONL 파일 인덱스: 10개\n- 이슈 상세: `analysis/issues/issues.jsonl`\n- 파일 지문: `analysis/issues/file_inventory.json`\n- 이슈는 조사 시작점을 제공하며, 원인 확정이나 원본 이벤트 대체 자료가 아닙니다.\n

## V23 실제 재생 영상 추적 및 다운로드 가능성 진단

실제 다운로드 및 파일 무결성 검증을 수행하지 않았다면 다운로드 성공으로 단정하지 않습니다.

- 확인된 외부 사이트: 1개\n- 탭(Page 객체): 3개\n- 고유 HTTP 페이지 URL: 3개\n- 브라우저 내부 페이지: 0개\n- 알려진 플레이어 placeholder: 2개 (본 영상 후보에서 제외)\n- 플레이어 연결 미디어 후보: 6개\n- `player_source_trace.json`에서 blank 자산 이후 같은 플레이어/프레임의 실제 미디어 요청을 확인하세요.\n\n### STREAM_CANDIDATE_VALIDATION_REQUIRED — 소장) 색밝기보정 음량200%업 – MZ의 썸타는 방식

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

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 소장) 색밝기보정 음량200%업 – MZ의 썸타는 방식

- 유형/HTTP: `MEDIA_DATA` / `206`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 소장) 색밝기보정 음량200%업 – MZ의 썸타는 방식

- 유형/HTTP: `MEDIA_DATA` / `206`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### PLAYER_PLACEHOLDER_NOT_TITLE_VIDEO — 페이지 제목 미확인

- 유형/HTTP: `PLAYER_PLACEHOLDER` / `None`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 알려진 Plyr blank 초기화/빈 상태용 자산으로 분류됨; 성공한 2xx 응답이 확인되지 않았거나 응답 상태가 없음
- 다음에 필요한 확인: 동일 플레이어의 이후 HLS/DASH/MP4 요청을 player_source_trace.json에서 확인; 요청 실패 원인, 리다이렉트, 접근 제한 및 인증 상태 확인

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

### PLAYER_PLACEHOLDER_NOT_TITLE_VIDEO — 페이지 제목 미확인

- 유형/HTTP: `PLAYER_PLACEHOLDER` / `None`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 알려진 Plyr blank 초기화/빈 상태용 자산으로 분류됨; 성공한 2xx 응답이 확인되지 않았거나 응답 상태가 없음
- 다음에 필요한 확인: 동일 플레이어의 이후 HLS/DASH/MP4 요청을 player_source_trace.json에서 확인; 요청 실패 원인, 리다이렉트, 접근 제한 및 인증 상태 확인

## V23 썸네일 및 광고/탭 분석

- 썸네일/이미지/트랙 참조: 1492개
- 플레이어 내부 광고/스킵/소스 전환 후보: 0개
- 탭/광고 흐름 이벤트: 58개
- 주의: 이미지 요청 관측은 이미지 바이트 저장 완료를 뜻하지 않으며, VTT cue 및 sprite 좌표 파싱 여부는 개별 증거로 확인해야 합니다.
