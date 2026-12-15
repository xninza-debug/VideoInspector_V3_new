# VideoInspector V3 분석 보고서

- 이벤트: 1952
- 사이트: 2
- 페이지/탭: 1
- 프레임: 12
- Player: 2
- 관측 리소스 인벤토리: 571
- 리소스 유형: {'UNKNOWN': 7, 'TEXT_RESOURCE': 18, 'STYLE': 30, 'IMAGE': 379, 'SCRIPT': 121, 'FONT': 12, 'API_OR_JSON': 2, 'MEDIA_MANIFEST': 2}
- 미디어 후보 요청: 4
- 응답 단독 미디어 후보: 0
- 실패 요청: 3
- 수집 품질: REVIEW
- Manifest 분석: {'manifest_count': 2, 'parsed_manifest_count': 2, 'player_linked_manifest_count': 1, 'media_mime_supported_resource_count': 0, 'non_media_resource_count': 67, 'byte_signature_verified_count': 0, 'note': 'V16 records browser-observed response metadata; it does not capture media segment bodies or claim byte-signature verification.'}
- 감사 경고: ['REQUESTS_WITHOUT_TERMINAL_EVENT', 'TRANSIENT_PLAYER_NAVIGATION_SKIPS']
- PlayerObserver hard errors: 0
- Navigation-skip events: 3

## 사이트

- `127.0.0.1`
- `mimitv20.com`

## 미디어 요청 상위 후보

- `MEDIA_MANIFEST` `200` `https://wiselife.blog/hls/6b1fbd739c8ee3aae5880610.m3u8?t=6b20daa8&n=tMVQEb7Xt6Ntjd1hFkWlIVzIjYM8vZpk&s=909eea39505ca61cc703eb4b0231e9a5` — PROBABLE / file_name=6b1fbd739c8ee3aae5880610.m3u8 / size=113.32 KB (116,041 bytes) / page_title=바람난 아내 - 무료 영화 드라마 예능 애니 OTT 다시보기 사이트 | 미미티비 - 티비 다시보기, 영화 다시보기, 드라마 다시보기 / page_site=mimitv20.com / source_host=wiselife.blog / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-22e16f123e166bb4
- `SCRIPT` `200` `blob:https://xiaoca.top/cb7d13a0-f2bb-490e-a0bd-a061399f66af` — PROBABLE / file_name=cb7d13a0-f2bb-490e-a0bd-a061399f66af / size=60.57 KB (62,028 bytes) / page_title=바람난 아내 - 무료 영화 드라마 예능 애니 OTT 다시보기 사이트 | 미미티비 - 티비 다시보기, 영화 다시보기, 드라마 다시보기 / page_site=mimitv20.com / source_host= / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-22e16f123e166bb4
- `MEDIA_MANIFEST` `200` `https://wiselife.blog/hls/6b1d359e9c8ee3aae5880571.m3u8?t=6b20db0c&n=dtOmB3LrpugS2STpFUWX26EJbgZTXvTl&s=a8278f0f554376cc1a38bd2c2f08b116` — PROBABLE / file_name=6b1d359e9c8ee3aae5880571.m3u8 / size=143.42 KB (146,857 bytes) / page_title=사촌누나와 동거 (2017) - 무료 영화 드라마 예능 애니 OTT 다시보기 사이트 | 미미티비 - 티비 다시보기, 영화 다시보기, 드라마 다시보기 / page_site=mimitv20.com / source_host=wiselife.blog / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=None
- `SCRIPT` `200` `blob:https://xiaoca.top/1422267e-0f83-4300-b68d-648d21e5fd41` — PROBABLE / file_name=1422267e-0f83-4300-b68d-648d21e5fd41 / size=60.57 KB (62,028 bytes) / page_title=사촌누나와 동거 (2017) - 무료 영화 드라마 예능 애니 OTT 다시보기 사이트 | 미미티비 - 티비 다시보기, 영화 다시보기, 드라마 다시보기 / page_site=mimitv20.com / source_host= / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=None

## Player

- `player-9c4d841f6e8d8a1c` frame=frame-000001 src=`None` duration=None currentTime=0 role=AD_VIDEO visibility=visible detected=[]
- `player-22e16f123e166bb4` frame=frame-000007 src=`blob:https://xiaoca.top/551f4960-a7b9-4b37-9e4a-e411bd8410ec` duration=None currentTime=0 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['ArtPlayer', 'Hls.js']

## 팝업/새 페이지 관계

- 없음

## 패턴

- 반복 URL: 200
- 연속 번호 후보: 94
- MIME 종류: 14

## 수집 감사

- request=571 response=565
- request without response=6
- response without request=0
- request states={'FINISHED': 565, 'FAILED': 3, 'NO_RESPONSE_OR_TERMINAL_EVENT': 3}
- sequence gaps=0
- parse errors=0
- PlayerObserver hard errors=0
- navigation skips=3


## 분석 범위 및 완료 상태

- 전체 상태: **REVIEW_REQUIRED**
- 원본 JSONL: 12/12개 읽음
- 파싱 이벤트: 1,952개
- 원본 파일 용량: 4.31 MB (4,524,487 bytes)
- JSON 파싱 오류: 0개
- Sequence 누락/중복/공백: 0 / 0 / 0

### 분석 항목별 상태

- **COMPLETE** — 원본 JSONL 파일 읽기: {"files_found": 12, "files_read": 12, "events_parsed": 1952, "bytes_read_from_files": 4524487, "line_count_including_blank": 1952}
- **COMPLETE** — JSON 파싱: {"errors": 0}
- **COMPLETE** — 이벤트 순서/중복 검증: {"sequence_gaps": 0, "duplicate_sequence_values": 0, "events_without_sequence": 0}
- **PARTIAL** — 네트워크 요청·응답 상관관계: {"requests": 571, "responses": 565}
- **COMPLETE** — 플레이어 및 Manifest 분석: {"players": 2, "manifest_count": 2, "parsed_manifests": 2}
- **NOT_PERFORMED** — 실제 파일 바이트/무결성 검증: {"reason": "V19/V20 관찰 데이터에는 미디어 세그먼트 본문 및 완성 파일 바이트 검증이 포함되지 않음"}
- **NOT_PERFORMED** — 실제 다운로드 실행: {"reason": "분석 단계에서는 다운로드 실행 여부를 검증하지 않음"}

### 사이트 보호/접근 제한 징후

- 관측 문자열: disable-devtool
- 관련 이벤트 수: 6
- 주의: 보호 기능의 존재 정황이며, 자동화 감지 또는 차단 원인을 단정하지 않습니다. 우회/비활성화는 수행하지 않습니다.

### 실제 영상/미디어 파일 정보

| 구분 | 파일명 | URL 경로 | 크기 | MIME | 코덱 | 해상도 | HTTP | 플레이어 | 후보 판정 | 실제 다운로드 테스트 |
|---|---|---|---:|---|---|---|---:|---|---|---|
| MEDIA_MANIFEST | 6b1fbd739c8ee3aae5880610.m3u8 | /hls/6b1fbd739c8ee3aae5880610.m3u8 | 113.32 KB (116,041 bytes) | application/x-mpegURL | UNKNOWN | UNKNOWN | 200 | player-22e16f123e166bb4 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 6b1d359e9c8ee3aae5880571.m3u8 | /hls/6b1d359e9c8ee3aae5880571.m3u8 | 143.42 KB (146,857 bytes) | application/x-mpegURL | UNKNOWN | UNKNOWN | 200 | UNLINKED | MANIFEST_CANDIDATE | NOT_PERFORMED |

### 오류 및 확인 필요 사항

- **MEDIUM / SITE_PROTECTION_INTERSTITIAL_INDICATED**: 페이지 이벤트에 anti-devtool/protection interstitial 관련 문자열이 관측됨. 이것만으로 차단 원인이나 자동화 감지 여부를 확정하지 않음.; 다음 확인: 사이트가 정상 페이지 접근을 허용하는지 수동 확인. 보호 기능 우회나 비활성화는 수행하지 않음.
- **MEDIUM / REQUEST_WITHOUT_RESPONSE**: 요청은 기록됐지만 응답이 연결되지 않음; 다음 확인: 실패 이벤트, 타임아웃, 탭 종료 및 수집 경계 이벤트 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조

### 추가 분석이 필요한 내용 및 다음에 필요한 데이터

#### 1. 우선순위 HIGH
- 현재 근거: Manifest가 수집/파싱됨
- 미확인/부족: Manifest 선언 리소스 1006개 중 미관측 939개; 응답 MIME은 바이트 서명 검증이 아님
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
| `events_0001.jsonl` | READ | 2.61 KB (2,677 bytes) | 10 |
| `sites\127.0.0.1\json_version__852c815466\events_0001.jsonl` | READ | 21.26 KB (21,773 bytes) | 31 |
| `sites\chromewebdata\root__88e810ee83\events_0001.jsonl` | READ | 390 B | 1 |
| `sites\mimitv20.com\root__7450af0eb2\events_0001.jsonl` | READ | 570.58 KB (584,279 bytes) | 265 |
| `sites\mimitv20.com\root__7450af0eb2\events_0002.jsonl` | READ | 598.26 KB (612,621 bytes) | 195 |
| `sites\mimitv20.com\root__7450af0eb2\events_0003.jsonl` | READ | 519.61 KB (532,083 bytes) | 194 |
| `sites\mimitv20.com\show.php__96547bba67\events_0001.jsonl` | READ | 600.01 KB (614,414 bytes) | 333 |
| `sites\mimitv20.com\show.php__96547bba67\events_0002.jsonl` | READ | 69.42 KB (71,090 bytes) | 36 |
| `sites\mimitv20.com\shplay.php__4290ddfdc1\events_0001.jsonl` | READ | 493.62 KB (505,462 bytes) | 274 |
| `sites\mimitv20.com\shplay.php__4290ddfdc1\events_0002.jsonl` | READ | 427.76 KB (438,031 bytes) | 114 |
| `sites\mimitv20.com\shplay.php__e7f0ed5c72\events_0001.jsonl` | READ | 554.59 KB (567,896 bytes) | 302 |
| `sites\mimitv20.com\shplay.php__e7f0ed5c72\events_0002.jsonl` | READ | 560.32 KB (573,771 bytes) | 197 |


## 자동 이슈 인덱스 (V29)

- 감지 이슈: 157개\n- 원본 JSONL 파일 인덱스: 12개\n- 이슈 상세: `analysis/issues/issues.jsonl`\n- 파일 지문: `analysis/issues/file_inventory.json`\n- 이슈는 조사 시작점을 제공하며, 원인 확정이나 원본 이벤트 대체 자료가 아닙니다.\n

## V23 실제 재생 영상 추적 및 다운로드 가능성 진단

실제 다운로드 및 파일 무결성 검증을 수행하지 않았다면 다운로드 성공으로 단정하지 않습니다.

- 확인된 외부 사이트: 2개\n- 탭(Page 객체): 1개\n- 고유 HTTP 페이지 URL: 0개\n- 브라우저 내부 페이지: 1개\n- 알려진 플레이어 placeholder: 0개 (본 영상 후보에서 제외)\n- 플레이어 연결 미디어 후보: 1개\n- `player_source_trace.json`에서 blank 자산 이후 같은 플레이어/프레임의 실제 미디어 요청을 확인하세요.\n\n### STREAM_CANDIDATE_VALIDATION_REQUIRED — 바람난 아내 - 무료 영화 드라마 예능 애니 OTT 다시보기 사이트 | 미미티비 - 티비 다시보기, 영화 다시보기, 드라마 다시보기

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### BLOB_SOURCE_UNRESOLVED — 바람난 아내 - 무료 영화 드라마 예능 애니 OTT 다시보기 사이트 | 미미티비 - 티비 다시보기, 영화 다시보기, 드라마 다시보기

- 유형/HTTP: `SCRIPT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: Blob URL은 브라우저 내부 참조이며 원본 네트워크 미디어 주소를 대신하지 않음
- 다음에 필요한 확인: 동일 페이지·프레임·재생 시간대의 HLS/DASH/MP4 요청과 연결; MediaSource/SourceBuffer 및 세그먼트 관계 확인

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 사촌누나와 동거 (2017) - 무료 영화 드라마 예능 애니 OTT 다시보기 사이트 | 미미티비 - 티비 다시보기, 영화 다시보기, 드라마 다시보기

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `UNKNOWN`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨; 플레이어와 미디어 요청의 연결 신뢰도가 낮거나 확인되지 않음
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증; 페이지·프레임·플레이어 ID와 요청 시각을 대조해 연결 근거 확보

### BLOB_SOURCE_UNRESOLVED — 사촌누나와 동거 (2017) - 무료 영화 드라마 예능 애니 OTT 다시보기 사이트 | 미미티비 - 티비 다시보기, 영화 다시보기, 드라마 다시보기

- 유형/HTTP: `SCRIPT` / `200`
- 플레이어 연결: `UNKNOWN`
- 확인된 사항: Blob URL은 브라우저 내부 참조이며 원본 네트워크 미디어 주소를 대신하지 않음; 플레이어와 미디어 요청의 연결 신뢰도가 낮거나 확인되지 않음
- 다음에 필요한 확인: 동일 페이지·프레임·재생 시간대의 HLS/DASH/MP4 요청과 연결; MediaSource/SourceBuffer 및 세그먼트 관계 확인; 페이지·프레임·플레이어 ID와 요청 시각을 대조해 연결 근거 확보

## V23 썸네일 및 광고/탭 분석

- 썸네일/이미지/트랙 참조: 362개
- 플레이어 내부 광고/스킵/소스 전환 후보: 0개
- 탭/광고 흐름 이벤트: 1021개
- 주의: 이미지 요청 관측은 이미지 바이트 저장 완료를 뜻하지 않으며, VTT cue 및 sprite 좌표 파싱 여부는 개별 증거로 확인해야 합니다.
