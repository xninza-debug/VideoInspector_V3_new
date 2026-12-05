# VideoInspector V3 분석 보고서

- 이벤트: 4161
- 사이트: 2
- 페이지/탭: 5
- 프레임: 11
- Player: 39
- 관측 리소스 인벤토리: 1173
- 리소스 유형: {'TEXT_RESOURCE': 29, 'STYLE': 85, 'FONT': 43, 'SCRIPT': 145, 'IMAGE': 808, 'API_OR_JSON': 31, 'UNKNOWN': 11, 'MEDIA_MANIFEST': 3, 'SUBTITLE': 12, 'MEDIA_DATA': 3, 'PLAYER_PLACEHOLDER': 3}
- 미디어 후보 요청: 13
- 응답 단독 미디어 후보: 0
- 실패 요청: 39
- 수집 품질: REVIEW
- Manifest 분석: {'manifest_count': 3, 'parsed_manifest_count': 3, 'player_linked_manifest_count': 3, 'media_mime_supported_resource_count': 0, 'non_media_resource_count': 56, 'byte_signature_verified_count': 0, 'note': 'V16 records browser-observed response metadata; it does not capture media segment bodies or claim byte-signature verification.'}
- 감사 경고: ['REQUESTS_WITHOUT_TERMINAL_EVENT', 'TRANSIENT_PLAYER_NAVIGATION_SKIPS']
- PlayerObserver hard errors: 0
- Navigation-skip events: 6

## 사이트

- `av19t.com`
- `cba-111.com`

## 미디어 요청 상위 후보

- `MEDIA_MANIFEST` `200` `https://k.vdnext.com/cast2/59d74f6e06258a9d2d23e7312bca7e47/v.html?tok=DtEwy6S1X697X2ZiMuWb6A&exp=1796444834` — PROBABLE / file_name=v.html / size=UNKNOWN / page_title=MZ의 썸타는 방식 4K 업스케일링 / page_site=av19t.com / source_host=k.vdnext.com / player_context_duration=20:25 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-7364ddbd3b68274f
- `MEDIA_DATA` `None` `blob:https://p.nnvivi.site/702c5736-2c71-4add-adac-816095023e09` — INFERRED / file_name=702c5736-2c71-4add-adac-816095023e09 / size=UNKNOWN / page_title=MZ의 썸타는 방식 4K 업스케일링 / page_site=av19t.com / source_host= / player_context_duration=20:25 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-7364ddbd3b68274f
- `SCRIPT` `200` `blob:https://p.nnvivi.site/34eabb3f-04a3-4a85-8beb-f5564e1c3eea` — PROBABLE / file_name=34eabb3f-04a3-4a85-8beb-f5564e1c3eea / size=404.30 KB (414,002 bytes) / page_title=MZ의 썸타는 방식 4K 업스케일링 / page_site=av19t.com / source_host= / player_context_duration=20:25 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-7364ddbd3b68274f
- `SCRIPT` `None` `blob:https://challenges.cloudflare.com/a1437669-c40b-45eb-b823-11dff3f05376` — INFERRED / file_name=a1437669-c40b-45eb-b823-11dff3f05376 / size=UNKNOWN / page_title=UNKNOWN / page_site=cba-111.com / source_host= / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=None
- `PLAYER_PLACEHOLDER` `206` `https://cdn.plyr.io/static/blank.mp4` — CONFIRMED / file_name=blank.mp4 / size=1.74 KB (1,777 bytes) / page_title=Loading https://av19t.com/bbs/search.php?sfl=wr_subject%7C%7Cwr_content&sop=and&rows=24&onetable=&page=1&stx=%EC%8D%B8%ED%83%80%EB%8A%94 / page_site=av19t.com / source_host=cdn.plyr.io / player_context_duration=20:25 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-7364ddbd3b68274f
- `MEDIA_MANIFEST` `200` `https://k.vdnext.com/cast2/4a492253925e79b377c4c30f847e2358/v.html?tok=3iqgrsxQqmiaaSlc2piAkA&exp=1796444872` — PROBABLE / file_name=v.html / size=UNKNOWN / page_title=소장) 색밝기보정 음량200%업 – MZ의 썸타는 방식 / page_site=av19t.com / source_host=k.vdnext.com / player_context_duration=20:25 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-ed28985a54156137
- `MEDIA_DATA` `None` `blob:https://p.nnvivi.site/f1cce91b-c149-4a5c-9cf6-662e69d7f062` — INFERRED / file_name=f1cce91b-c149-4a5c-9cf6-662e69d7f062 / size=UNKNOWN / page_title=소장) 색밝기보정 음량200%업 – MZ의 썸타는 방식 / page_site=av19t.com / source_host= / player_context_duration=20:25 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-ed28985a54156137
- `SCRIPT` `200` `blob:https://p.nnvivi.site/9a0c4034-a947-4e38-815b-253b7524af3e` — PROBABLE / file_name=9a0c4034-a947-4e38-815b-253b7524af3e / size=404.30 KB (414,002 bytes) / page_title=소장) 색밝기보정 음량200%업 – MZ의 썸타는 방식 / page_site=av19t.com / source_host= / player_context_duration=20:25 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-ed28985a54156137
- `MEDIA_MANIFEST` `200` `https://k.vdnext.com/cast2/59d74f6e06258a9d2d23e7312bca7e47/v.html?tok=vbLWkjGYA_dMjvPjgUtXXg&exp=1796444875` — PROBABLE / file_name=v.html / size=UNKNOWN / page_title=MZ의 썸타는 방식 4K 업스케일링 / page_site=av19t.com / source_host=k.vdnext.com / player_context_duration=20:25 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-c7b3b4f04c4d2f60
- `MEDIA_DATA` `None` `blob:https://p.nnvivi.site/796ed82f-6173-4e0c-83b1-f9f8cd49eff2` — INFERRED / file_name=796ed82f-6173-4e0c-83b1-f9f8cd49eff2 / size=UNKNOWN / page_title=MZ의 썸타는 방식 4K 업스케일링 / page_site=av19t.com / source_host= / player_context_duration=20:25 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-c7b3b4f04c4d2f60
- `SCRIPT` `200` `blob:https://p.nnvivi.site/4f01016e-5320-41c5-b855-0efb95928f24` — PROBABLE / file_name=4f01016e-5320-41c5-b855-0efb95928f24 / size=404.30 KB (414,002 bytes) / page_title=MZ의 썸타는 방식 4K 업스케일링 / page_site=av19t.com / source_host= / player_context_duration=20:25 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-c7b3b4f04c4d2f60
- `PLAYER_PLACEHOLDER` `206` `https://cdn.plyr.io/static/blank.mp4` — CONFIRMED / file_name=blank.mp4 / size=1.74 KB (1,777 bytes) / page_title=UNKNOWN / page_site=av19t.com / source_host=cdn.plyr.io / player_context_duration=20:25 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-ed28985a54156137
- `PLAYER_PLACEHOLDER` `206` `https://cdn.plyr.io/static/blank.mp4` — CONFIRMED / file_name=blank.mp4 / size=1.74 KB (1,777 bytes) / page_title=UNKNOWN / page_site=av19t.com / source_host=cdn.plyr.io / player_context_duration=20:25 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-c7b3b4f04c4d2f60

## Player

- `player-ce67e94bf06a8cfa` frame=frame-000002 src=`https://k.vdnext.com/cast2/196c3df1cac364c1bd969093fd381d45/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-fd8068ddd2a91625` frame=frame-000002 src=`https://k.vdnext.com/cast2/dda9209d1b8d396738e484fb8cec12fb/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-4b989d8decc5ac07` frame=frame-000002 src=`https://k.vdnext.com/cast2/0a99269c2efa7601540f203623b6ab44/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-0b5f4ade8e34cce1` frame=frame-000002 src=`https://k.vdnext.com/cast2/913a5474e2e0363c5ce152bb07fa61a0/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-67f0f1afdd16323b` frame=frame-000002 src=`https://k.vdnext.com/cast2/b175a42c5fa5deb1123f73230e9c9367/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-9f96c129604d13ff` frame=frame-000002 src=`https://k.vdnext.com/cast2/612ca6eec2193ffad251458fc32a78a2/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-19149a0402f2f759` frame=frame-000002 src=`https://k.vdnext.com/cast2/fbbe097ba454810f9799599340fd3da9/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-c5ca2002a3c14af4` frame=frame-000002 src=`https://k.vdnext.com/cast2/acaa6dbfef5d73a924b63e09393ae202/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-2d0c2c825c0218d8` frame=frame-000002 src=`https://k.vdnext.com/cast2/a31d680489a6716a256b8b2f69c5dad2/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-2a4109b636397cda` frame=frame-000002 src=`https://k.vdnext.com/cast2/87602833e04c4faf91776ce7579398c7/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-057c1da3ed125dde` frame=frame-000002 src=`https://k.vdnext.com/cast2/4627e1917840788b3fdb53d02804535e/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-5b3af324a9f7b105` frame=frame-000002 src=`https://k.vdnext.com/cast2/cd0b190ab6b4f5b60102e8d1d7afb898/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-7364ddbd3b68274f` frame=frame-000003 src=`blob:https://p.nnvivi.site/702c5736-2c71-4add-adac-816095023e09` duration=1225.7097300000094 currentTime=0 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['Hls.js', 'Plyr']
- `player-376dfa219ff57911` frame=frame-000008 src=`https://k.vdnext.com/cast2/57b9ca2dc43fbb6285915cc90eabf7d8/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-d86c787d86ec58e3` frame=frame-000008 src=`https://k.vdnext.com/cast2/e506b9515f4933b4e3c53d0296dad483/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-be38a4c6c46948f7` frame=frame-000008 src=`https://k.vdnext.com/cast2/d2b5140b9dfd579f6832f8b629f69ced/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-e9bdbd49297e7b43` frame=frame-000008 src=`https://k.vdnext.com/cast2/899bfc53f427afdc107f8b1286dfb5c5/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-ae307f5aea3afd45` frame=frame-000008 src=`https://k.vdnext.com/cast2/9ca14f228bc4115930fc65bdde3c6900/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-ee87520ec0aef939` frame=frame-000008 src=`https://k.vdnext.com/cast2/17accf100bc610fc45f5d0cd3a42d263/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-9aae5e97c0b35da4` frame=frame-000008 src=`https://k.vdnext.com/cast2/acb1e833311147cac5cc02199b97da2b/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-8e54bc0bfd0584d0` frame=frame-000008 src=`https://k.vdnext.com/cast2/4ecf9b7bfd3ee85f70f11a6a40af1f12/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-389436f7cfda5e94` frame=frame-000008 src=`https://k.vdnext.com/cast2/acaa6dbfef5d73a924b63e09393ae202/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-67770c6091eadd0c` frame=frame-000008 src=`https://k.vdnext.com/cast2/e0c80ee79f217587d81dab5f5b79e87b/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-c92a14f98093616d` frame=frame-000008 src=`https://k.vdnext.com/cast2/62d306e3bc2a676f767f94e0bb7b5a3d/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-beff1d9a3c667624` frame=frame-000008 src=`https://k.vdnext.com/cast2/8c590b7b612ec87cc4f610844ab62e7c/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-ed28985a54156137` frame=frame-000009 src=`blob:https://p.nnvivi.site/f1cce91b-c149-4a5c-9cf6-662e69d7f062` duration=1225.733333 currentTime=955.953309 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['Hls.js', 'Plyr']
- `player-ac38a17cf2a36daf` frame=frame-000010 src=`https://k.vdnext.com/cast2/baea17db79b8a68a75837fbb44cf510c/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-4b131b7583b43828` frame=frame-000010 src=`https://k.vdnext.com/cast2/2e237fb6b6d1d49ea711b2de8ce3c74c/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-2716df016fd46efe` frame=frame-000010 src=`https://k.vdnext.com/cast2/cfe6c3ae5ad5fd4a89592264015238dc/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-5ec92953f3e8db4b` frame=frame-000010 src=`https://k.vdnext.com/cast2/acb1e833311147cac5cc02199b97da2b/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-0352aac61f1f9688` frame=frame-000010 src=`https://k.vdnext.com/cast2/44637e980be39e786e9b546f3e8336a2/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-a02db8e85760562e` frame=frame-000010 src=`https://k.vdnext.com/cast2/a379bdfe1b6c8f9455b2718dacfea033/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-28386231b352037d` frame=frame-000010 src=`https://k.vdnext.com/cast2/f5f9bb049bb94d86b3ef7c9273c3e537/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-93925d7431eed227` frame=frame-000010 src=`https://k.vdnext.com/cast2/d6e75b7c1d85f62a1c2af74e38ea694c/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-9bcc7a94158ad98d` frame=frame-000010 src=`https://k.vdnext.com/cast2/d7135ffa766cc9ad2fec424130e4eec1/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-0de466e80678f43a` frame=frame-000010 src=`https://k.vdnext.com/cast2/54044f5234443d75a16db744013868e7/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-b3ddad08a48ca563` frame=frame-000010 src=`https://k.vdnext.com/cast2/b013e1c9c45d05ea56c074d41d8bc345/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-dae4c93c9553e0ff` frame=frame-000010 src=`https://k.vdnext.com/cast2/f52fce0ef9964ec025562a4a7c3e3c0d/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-c7b3b4f04c4d2f60` frame=frame-000011 src=`blob:https://p.nnvivi.site/796ed82f-6173-4e0c-83b1-f9f8cd49eff2` duration=1225.7097300000094 currentTime=1055.808366 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['Hls.js', 'Plyr']

## 팝업/새 페이지 관계

- `page-00002` → `page-00003` `https://cba-111.com/?code=yd` (CONFIRMED)
- `page-00002` → `page-00003` `https://cba-111.com/?code=yd` (CONFIRMED)

## 패턴

- 반복 URL: 200
- 연속 번호 후보: 145
- MIME 종류: 20

## 수집 감사

- request=1173 response=1166
- request without response=7
- response without request=0
- request states={'FINISHED': 1130, 'FAILED': 39, 'RESPONSE_RECEIVED_NO_FINISH_EVENT': 3, 'NO_RESPONSE_OR_TERMINAL_EVENT': 1}
- sequence gaps=0
- parse errors=0
- PlayerObserver hard errors=0
- navigation skips=6


## 분석 범위 및 완료 상태

- 전체 상태: **REVIEW_REQUIRED**
- 원본 JSONL: 30/30개 읽음
- 파싱 이벤트: 4,161개
- 원본 파일 용량: 7.37 MB (7,731,061 bytes)
- JSON 파싱 오류: 0개
- Sequence 누락/중복/공백: 0 / 0 / 0

### 분석 항목별 상태

- **COMPLETE** — 원본 JSONL 파일 읽기: {"files_found": 30, "files_read": 30, "events_parsed": 4161, "bytes_read_from_files": 7731061, "line_count_including_blank": 4161}
- **COMPLETE** — JSON 파싱: {"errors": 0}
- **COMPLETE** — 이벤트 순서/중복 검증: {"sequence_gaps": 0, "duplicate_sequence_values": 0, "events_without_sequence": 0}
- **PARTIAL** — 네트워크 요청·응답 상관관계: {"requests": 1173, "responses": 1166}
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
| MEDIA_MANIFEST | v.html | /cast2/59d74f6e06258a9d2d23e7312bca7e47/v.html | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-7364ddbd3b68274f | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 702c5736-2c71-4add-adac-816095023e09 | https://p.nnvivi.site/702c5736-2c71-4add-adac-816095023e09 | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | player-7364ddbd3b68274f | WEAK_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | v.html | /cast2/4a492253925e79b377c4c30f847e2358/v.html | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-ed28985a54156137 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | f1cce91b-c149-4a5c-9cf6-662e69d7f062 | https://p.nnvivi.site/f1cce91b-c149-4a5c-9cf6-662e69d7f062 | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | player-ed28985a54156137 | WEAK_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | v.html | /cast2/59d74f6e06258a9d2d23e7312bca7e47/v.html | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-c7b3b4f04c4d2f60 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 796ed82f-6173-4e0c-83b1-f9f8cd49eff2 | https://p.nnvivi.site/796ed82f-6173-4e0c-83b1-f9f8cd49eff2 | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | player-c7b3b4f04c4d2f60 | WEAK_CANDIDATE | NOT_PERFORMED |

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
- 미확인/부족: Manifest 선언 리소스 3664개 중 미관측 3595개; 응답 MIME은 바이트 서명 검증이 아님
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
| `events_0001.jsonl` | READ | 5.17 KB (5,292 bytes) | 19 |
| `sites\av19t.com\bbs_best.php__042d4a9485\events_0001.jsonl` | READ | 433.85 KB (444,259 bytes) | 124 |
| `sites\av19t.com\bbs_best.php__1500b5937f\events_0001.jsonl` | READ | 247.41 KB (253,348 bytes) | 140 |
| `sites\av19t.com\bbs_best.php__1d5d825910\events_0001.jsonl` | READ | 156.31 KB (160,064 bytes) | 112 |
| `sites\av19t.com\bbs_best.php__30fa16b8a8\events_0001.jsonl` | READ | 164.75 KB (168,707 bytes) | 92 |
| `sites\av19t.com\bbs_best.php__335fae254f\events_0001.jsonl` | READ | 185.12 KB (189,562 bytes) | 155 |
| `sites\av19t.com\bbs_best.php__429b51fe16\events_0001.jsonl` | READ | 195.01 KB (199,694 bytes) | 86 |
| `sites\av19t.com\bbs_best.php__5af011ad20\events_0001.jsonl` | READ | 192.07 KB (196,679 bytes) | 97 |
| `sites\av19t.com\bbs_best.php__618955c8ba\events_0001.jsonl` | READ | 292.47 KB (299,493 bytes) | 117 |
| `sites\av19t.com\bbs_best.php__63d88df178\events_0001.jsonl` | READ | 153.97 KB (157,661 bytes) | 88 |
| `sites\av19t.com\bbs_best.php__6af5bb7c59\events_0001.jsonl` | READ | 110.01 KB (112,655 bytes) | 66 |
| `sites\av19t.com\bbs_best.php__9d6c1d026f\events_0001.jsonl` | READ | 155.64 KB (159,376 bytes) | 112 |
| `sites\av19t.com\bbs_best.php__b65a28eaa1\events_0001.jsonl` | READ | 179.95 KB (184,264 bytes) | 137 |
| `sites\av19t.com\bbs_best.php__cc590f06dd\events_0001.jsonl` | READ | 267.92 KB (274,354 bytes) | 162 |
| `sites\av19t.com\bbs_best.php__d881432c80\events_0001.jsonl` | READ | 133.24 KB (136,436 bytes) | 80 |
| `sites\av19t.com\bbs_best.php__dd24714afb\events_0001.jsonl` | READ | 153.41 KB (157,092 bytes) | 81 |
| `sites\av19t.com\bbs_best.php__dd75c94f14\events_0001.jsonl` | READ | 168.50 KB (172,540 bytes) | 114 |
| `sites\av19t.com\bbs_best.php__e66590fcfa\events_0001.jsonl` | READ | 124.89 KB (127,892 bytes) | 73 |
| `sites\av19t.com\bbs_search.php__163976a48b\events_0001.jsonl` | READ | 172.85 KB (177,001 bytes) | 113 |
| `sites\av19t.com\bbs_search.php__7034993d9e\events_0001.jsonl` | READ | 166.95 KB (170,955 bytes) | 94 |
| `sites\av19t.com\bbs_search.php__96c094b65c\events_0001.jsonl` | READ | 35.26 KB (36,108 bytes) | 38 |
| `sites\av19t.com\korea_106176__373c268406\events_0001.jsonl` | READ | 576.49 KB (590,322 bytes) | 291 |
| `sites\av19t.com\korea_106176__373c268406\events_0002.jsonl` | READ | 599.79 KB (614,190 bytes) | 357 |
| `sites\av19t.com\korea_106176__373c268406\events_0003.jsonl` | READ | 599.26 KB (613,647 bytes) | 223 |
| `sites\av19t.com\korea_106176__373c268406\events_0004.jsonl` | READ | 79.54 KB (81,447 bytes) | 37 |
| `sites\av19t.com\korea_109759__fed11519c0\events_0001.jsonl` | READ | 599.92 KB (614,320 bytes) | 293 |
| `sites\av19t.com\korea_109759__fed11519c0\events_0002.jsonl` | READ | 416.29 KB (426,280 bytes) | 160 |
| `sites\av19t.com\korea__d3d58068fd\events_0001.jsonl` | READ | 425.50 KB (435,713 bytes) | 268 |
| `sites\av19t.com\root__cfc9cc12e2\events_0001.jsonl` | READ | 27.30 KB (27,959 bytes) | 11 |
| `sites\cba-111.com\root__5ea15e925a\events_0001.jsonl` | READ | 531.01 KB (543,751 bytes) | 421 |


## 자동 이슈 인덱스 (V29)

- 감지 이슈: 1585개\n- 원본 JSONL 파일 인덱스: 30개\n- 이슈 상세: `analysis/issues/issues.jsonl`\n- 파일 지문: `analysis/issues/file_inventory.json`\n- 이슈는 조사 시작점을 제공하며, 원인 확정이나 원본 이벤트 대체 자료가 아닙니다.\n

## V23 실제 재생 영상 추적 및 다운로드 가능성 진단

실제 다운로드 및 파일 무결성 검증을 수행하지 않았다면 다운로드 성공으로 단정하지 않습니다.

- 확인된 외부 사이트: 2개\n- 탭(Page 객체): 5개\n- 고유 HTTP 페이지 URL: 5개\n- 브라우저 내부 페이지: 0개\n- 알려진 플레이어 placeholder: 3개 (본 영상 후보에서 제외)\n- 플레이어 연결 미디어 후보: 6개\n- `player_source_trace.json`에서 blank 자산 이후 같은 플레이어/프레임의 실제 미디어 요청을 확인하세요.\n\n### STREAM_CANDIDATE_VALIDATION_REQUIRED — MZ의 썸타는 방식 4K 업스케일링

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

### BLOB_SOURCE_UNRESOLVED — 페이지 제목 미확인

- 유형/HTTP: `SCRIPT` / `None`
- 플레이어 연결: `UNKNOWN`
- 확인된 사항: Blob URL은 브라우저 내부 참조이며 원본 네트워크 미디어 주소를 대신하지 않음; 플레이어와 미디어 요청의 연결 신뢰도가 낮거나 확인되지 않음; 성공한 2xx 응답이 확인되지 않았거나 응답 상태가 없음
- 다음에 필요한 확인: 동일 페이지·프레임·재생 시간대의 HLS/DASH/MP4 요청과 연결; MediaSource/SourceBuffer 및 세그먼트 관계 확인; 페이지·프레임·플레이어 ID와 요청 시각을 대조해 연결 근거 확보; 요청 실패 원인, 리다이렉트, 접근 제한 및 인증 상태 확인

### PLAYER_PLACEHOLDER_NOT_TITLE_VIDEO — Loading https://av19t.com/bbs/search.php?sfl=wr_subject%7C%7Cwr_content&sop=and&rows=24&onetable=&page=1&stx=%EC%8D%B8%ED%83%80%EB%8A%94

- 유형/HTTP: `PLAYER_PLACEHOLDER` / `206`
- 플레이어 연결: `PROBABLE`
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

- 유형/HTTP: `PLAYER_PLACEHOLDER` / `206`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 알려진 Plyr blank 초기화/빈 상태용 자산으로 분류됨
- 다음에 필요한 확인: 동일 플레이어의 이후 HLS/DASH/MP4 요청을 player_source_trace.json에서 확인

### PLAYER_PLACEHOLDER_NOT_TITLE_VIDEO — 페이지 제목 미확인

- 유형/HTTP: `PLAYER_PLACEHOLDER` / `206`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 알려진 Plyr blank 초기화/빈 상태용 자산으로 분류됨
- 다음에 필요한 확인: 동일 플레이어의 이후 HLS/DASH/MP4 요청을 player_source_trace.json에서 확인

## V23 썸네일 및 광고/탭 분석

- 썸네일/이미지/트랙 참조: 2920개
- 플레이어 내부 광고/스킵/소스 전환 후보: 0개
- 탭/광고 흐름 이벤트: 303개
- 주의: 이미지 요청 관측은 이미지 바이트 저장 완료를 뜻하지 않으며, VTT cue 및 sprite 좌표 파싱 여부는 개별 증거로 확인해야 합니다.
