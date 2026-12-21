# VideoInspector V3 분석 보고서

- 이벤트: 484
- 사이트: 2
- 페이지/탭: 2
- 프레임: 2
- Player: 1
- 관측 리소스 인벤토리: 83
- 리소스 유형: {'UNKNOWN': 6, 'SUBTITLE': 12, 'SCRIPT': 17, 'STYLE': 6, 'IMAGE': 13, 'MEDIA_DATA': 5, 'API_OR_JSON': 6, 'FONT': 10, 'TEXT_RESOURCE': 7, 'MEDIA_MANIFEST': 1}
- 미디어 후보 요청: 7
- 응답 단독 미디어 후보: 0
- 실패 요청: 1
- 수집 품질: REVIEW
- Manifest 분석: {'manifest_count': 1, 'parsed_manifest_count': 1, 'player_linked_manifest_count': 1, 'media_mime_supported_resource_count': 0, 'non_media_resource_count': 42, 'byte_signature_verified_count': 0, 'note': 'V16 records browser-observed response metadata; it does not capture media segment bodies or claim byte-signature verification.'}
- 감사 경고: ['REQUESTS_WITHOUT_TERMINAL_EVENT']
- PlayerObserver hard errors: 0
- Navigation-skip events: 0

## 사이트

- `bunny-video.com`
- `theajack.github.io`

## 미디어 요청 상위 후보

- `MEDIA_DATA` `200` `https://c5.fernbay526.space/v/s/b21d5e82aa44d9a12da97f4d039c1efc/KgihzVJB4J3slH60.xml` — PROBABLE / file_name=KgihzVJB4J3slH60.xml / size=380.59 KB (389,728 bytes) / page_title=악녀: 킬링 게임 / page_site=bunny-video.com / source_host=c5.fernbay526.space / player_context_duration=92:02 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=STRONG_DIRECT_CANDIDATE / player=player-844ad109d8637d57
- `MEDIA_MANIFEST` `200` `https://every5.poorcdn.com/v/e/b21d5e82aa44d9a12da97f4d039c1efc/c.html?token=bc83dee6a66f90f7.-EkAywdPYMBjQItqu7tVofyqLhw=&expires=1797831924&sid=mxwuljbl625zjqkslgu` — PROBABLE / file_name=c.html / size=UNKNOWN / page_title=악녀: 킬링 게임 / page_site=bunny-video.com / source_host=every5.poorcdn.com / player_context_duration=92:02 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-844ad109d8637d57
- `MEDIA_DATA` `200` `https://c5.fernbay526.space/v/s/b21d5e82aa44d9a12da97f4d039c1efc/KgihzVJB4J3slH60.xml` — PROBABLE / file_name=KgihzVJB4J3slH60.xml / size=380.59 KB (389,728 bytes) / page_title=악녀: 킬링 게임 / page_site=bunny-video.com / source_host=c5.fernbay526.space / player_context_duration=92:02 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=STRONG_DIRECT_CANDIDATE / player=player-844ad109d8637d57
- `SCRIPT` `200` `blob:https://bunny-video.com/6391d965-c8b7-4204-b057-d9f0cf8a400b` — PROBABLE / file_name=6391d965-c8b7-4204-b057-d9f0cf8a400b / size=529.22 KB (541,920 bytes) / page_title=악녀: 킬링 게임 / page_site=bunny-video.com / source_host= / player_context_duration=92:02 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-844ad109d8637d57
- `MEDIA_DATA` `200` `https://c5.fernbay526.space/v/s/b21d5e82aa44d9a12da97f4d039c1efc/8KUjacb1R8QdyUHZ.xml` — PROBABLE / file_name=8KUjacb1R8QdyUHZ.xml / size=623.50 KB (638,464 bytes) / page_title=악녀: 킬링 게임 / page_site=bunny-video.com / source_host=c5.fernbay526.space / player_context_duration=92:02 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=STRONG_DIRECT_CANDIDATE / player=player-844ad109d8637d57
- `MEDIA_DATA` `200` `https://c5.fernbay526.space/v/s/b21d5e82aa44d9a12da97f4d039c1efc/DorHy_p44U7GEl5q.xml` — PROBABLE / file_name=DorHy_p44U7GEl5q.xml / size=604.77 KB (619,280 bytes) / page_title=악녀: 킬링 게임 / page_site=bunny-video.com / source_host=c5.fernbay526.space / player_context_duration=92:02 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=STRONG_DIRECT_CANDIDATE / player=player-844ad109d8637d57
- `MEDIA_DATA` `200` `https://c5.fernbay526.space/v/s/b21d5e82aa44d9a12da97f4d039c1efc/4UrATQPey9FVHzWt.xml` — PROBABLE / file_name=4UrATQPey9FVHzWt.xml / size=564.19 KB (577,728 bytes) / page_title=악녀: 킬링 게임 / page_site=bunny-video.com / source_host=c5.fernbay526.space / player_context_duration=92:02 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=STRONG_DIRECT_CANDIDATE / player=player-844ad109d8637d57

## Player

- `player-844ad109d8637d57` frame=frame-000001 src=`blob:https://bunny-video.com/548b9a60-e13b-4a47-878e-371cd006ed3e` duration=5522.75 currentTime=2672.62999 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['Hls.js']

## 팝업/새 페이지 관계

- 없음

## 패턴

- 반복 URL: 69
- 연속 번호 후보: 12
- MIME 종류: 14

## 수집 감사

- request=83 response=81
- request without response=2
- response without request=0
- request states={'FINISHED': 80, 'NO_RESPONSE_OR_TERMINAL_EVENT': 1, 'RESPONSE_RECEIVED_NO_FINISH_EVENT': 1, 'FAILED': 1}
- sequence gaps=0
- parse errors=0
- PlayerObserver hard errors=0
- navigation skips=0


## 분석 범위 및 완료 상태

- 전체 상태: **REVIEW_REQUIRED**
- 원본 JSONL: 12/12개 읽음
- 파싱 이벤트: 484개
- 원본 파일 용량: 4.78 MB (5,010,675 bytes)
- JSON 파싱 오류: 0개
- Sequence 누락/중복/공백: 0 / 0 / 0

### 분석 항목별 상태

- **COMPLETE** — 원본 JSONL 파일 읽기: {"files_found": 12, "files_read": 12, "events_parsed": 484, "bytes_read_from_files": 5010675, "line_count_including_blank": 484}
- **COMPLETE** — JSON 파싱: {"errors": 0}
- **COMPLETE** — 이벤트 순서/중복 검증: {"sequence_gaps": 0, "duplicate_sequence_values": 0, "events_without_sequence": 0}
- **PARTIAL** — 네트워크 요청·응답 상관관계: {"requests": 83, "responses": 81}
- **COMPLETE** — 플레이어 및 Manifest 분석: {"players": 1, "manifest_count": 1, "parsed_manifests": 1}
- **NOT_PERFORMED** — 실제 파일 바이트/무결성 검증: {"reason": "V19/V20 관찰 데이터에는 미디어 세그먼트 본문 및 완성 파일 바이트 검증이 포함되지 않음"}
- **NOT_PERFORMED** — 실제 다운로드 실행: {"reason": "분석 단계에서는 다운로드 실행 여부를 검증하지 않음"}

### 사이트 보호/접근 제한 징후

- 관측 문자열: disable-devtool, not allowed
- 관련 이벤트 수: 79
- 주의: 보호 기능의 존재 정황이며, 자동화 감지 또는 차단 원인을 단정하지 않습니다. 우회/비활성화는 수행하지 않습니다.

### 실제 영상/미디어 파일 정보

| 구분 | 파일명 | URL 경로 | 크기 | MIME | 코덱 | 해상도 | HTTP | 플레이어 | 후보 판정 | 실제 다운로드 테스트 |
|---|---|---|---:|---|---|---|---:|---|---|---|
| MEDIA_DATA | KgihzVJB4J3slH60.xml | /v/s/b21d5e82aa44d9a12da97f4d039c1efc/KgihzVJB4J3slH60.xml | 380.59 KB (389,728 bytes) | application/xml | UNKNOWN | UNKNOWN | 200 | player-844ad109d8637d57 | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | c.html | /v/e/b21d5e82aa44d9a12da97f4d039c1efc/c.html | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-844ad109d8637d57 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | KgihzVJB4J3slH60.xml | /v/s/b21d5e82aa44d9a12da97f4d039c1efc/KgihzVJB4J3slH60.xml | 380.59 KB (389,728 bytes) | application/xml | UNKNOWN | UNKNOWN | 200 | player-844ad109d8637d57 | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 8KUjacb1R8QdyUHZ.xml | /v/s/b21d5e82aa44d9a12da97f4d039c1efc/8KUjacb1R8QdyUHZ.xml | 623.50 KB (638,464 bytes) | application/xml | UNKNOWN | UNKNOWN | 200 | player-844ad109d8637d57 | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | DorHy_p44U7GEl5q.xml | /v/s/b21d5e82aa44d9a12da97f4d039c1efc/DorHy_p44U7GEl5q.xml | 604.77 KB (619,280 bytes) | application/xml | UNKNOWN | UNKNOWN | 200 | player-844ad109d8637d57 | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 4UrATQPey9FVHzWt.xml | /v/s/b21d5e82aa44d9a12da97f4d039c1efc/4UrATQPey9FVHzWt.xml | 564.19 KB (577,728 bytes) | application/xml | UNKNOWN | UNKNOWN | 200 | player-844ad109d8637d57 | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |

### 오류 및 확인 필요 사항

- **MEDIUM / SITE_PROTECTION_INTERSTITIAL_INDICATED**: 페이지 이벤트에 anti-devtool/protection interstitial 관련 문자열이 관측됨. 이것만으로 차단 원인이나 자동화 감지 여부를 확정하지 않음.; 다음 확인: 사이트가 정상 페이지 접근을 허용하는지 수동 확인. 보호 기능 우회나 비활성화는 수행하지 않음.
- **MEDIUM / REQUEST_WITHOUT_RESPONSE**: 요청은 기록됐지만 응답이 연결되지 않음; 다음 확인: 실패 이벤트, 타임아웃, 탭 종료 및 수집 경계 이벤트 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조

### 추가 분석이 필요한 내용 및 다음에 필요한 데이터

#### 1. 우선순위 HIGH
- 현재 근거: Manifest가 수집/파싱됨
- 미확인/부족: Manifest 선언 리소스 2762개 중 미관측 2712개; 응답 MIME은 바이트 서명 검증이 아님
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
| `events_0001.jsonl` | READ | 2.36 KB (2,420 bytes) | 9 |
| `sites\bunny-video.com\v_XNiJMoX__199712dd1b\events_0001.jsonl` | READ | 395.11 KB (404,594 bytes) | 115 |
| `sites\bunny-video.com\v_XNiJMoX__199712dd1b\events_0002.jsonl` | READ | 422.51 KB (432,652 bytes) | 27 |
| `sites\bunny-video.com\v_XNiJMoX__199712dd1b\events_0003.jsonl` | READ | 1.10 MB (1,157,721 bytes) | 1 |
| `sites\bunny-video.com\v_XNiJMoX__199712dd1b\events_0004.jsonl` | READ | 123.90 KB (126,878 bytes) | 75 |
| `sites\bunny-video.com\v_XNiJMoX__199712dd1b\events_0005.jsonl` | READ | 845.89 KB (866,188 bytes) | 1 |
| `sites\bunny-video.com\v_XNiJMoX__199712dd1b\events_0006.jsonl` | READ | 116.51 KB (119,303 bytes) | 69 |
| `sites\bunny-video.com\v_XNiJMoX__199712dd1b\events_0007.jsonl` | READ | 817.23 KB (836,840 bytes) | 1 |
| `sites\bunny-video.com\v_XNiJMoX__199712dd1b\events_0008.jsonl` | READ | 127.58 KB (130,641 bytes) | 74 |
| `sites\bunny-video.com\v_XNiJMoX__199712dd1b\events_0009.jsonl` | READ | 817.68 KB (837,302 bytes) | 1 |
| `sites\bunny-video.com\v_XNiJMoX__199712dd1b\events_0010.jsonl` | READ | 54.07 KB (55,367 bytes) | 32 |
| `sites\theajack.github.io\disable-devtool_404.html__5ea107219c\events_0001.jsonl` | READ | 39.81 KB (40,769 bytes) | 79 |


## 자동 이슈 인덱스 (V29)

- 감지 이슈: 77개\n- 원본 JSONL 파일 인덱스: 12개\n- 이슈 상세: `analysis/issues/issues.jsonl`\n- 파일 지문: `analysis/issues/file_inventory.json`\n- 이슈는 조사 시작점을 제공하며, 원인 확정이나 원본 이벤트 대체 자료가 아닙니다.\n

## V23 실제 재생 영상 추적 및 다운로드 가능성 진단

실제 다운로드 및 파일 무결성 검증을 수행하지 않았다면 다운로드 성공으로 단정하지 않습니다.

- 확인된 외부 사이트: 2개\n- 탭(Page 객체): 2개\n- 고유 HTTP 페이지 URL: 2개\n- 브라우저 내부 페이지: 0개\n- 알려진 플레이어 placeholder: 0개 (본 영상 후보에서 제외)\n- 플레이어 연결 미디어 후보: 6개\n- `player_source_trace.json`에서 blank 자산 이후 같은 플레이어/프레임의 실제 미디어 요청을 확인하세요.\n\n### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 악녀: 킬링 게임

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 악녀: 킬링 게임

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 악녀: 킬링 게임

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### BLOB_SOURCE_UNRESOLVED — 악녀: 킬링 게임

- 유형/HTTP: `SCRIPT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: Blob URL은 브라우저 내부 참조이며 원본 네트워크 미디어 주소를 대신하지 않음
- 다음에 필요한 확인: 동일 페이지·프레임·재생 시간대의 HLS/DASH/MP4 요청과 연결; MediaSource/SourceBuffer 및 세그먼트 관계 확인

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 악녀: 킬링 게임

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 악녀: 킬링 게임

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 악녀: 킬링 게임

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

## V23 썸네일 및 광고/탭 분석

- 썸네일/이미지/트랙 참조: 18개
- 플레이어 내부 광고/스킵/소스 전환 후보: 0개
- 탭/광고 흐름 이벤트: 2개
- 주의: 이미지 요청 관측은 이미지 바이트 저장 완료를 뜻하지 않으며, VTT cue 및 sprite 좌표 파싱 여부는 개별 증거로 확인해야 합니다.


## V50 사이트별 영화·드라마 수집 현황

영화와 드라마를 분리하고, 관찰·정보 확보·다운로드 가능성·실제 다운로드를 구분합니다.

- **MIMITV**: 페이지 이벤트 0, 플레이어 0, 미디어 후보 0, 회차 링크 후보 0
  - 영화: `NO_EVIDENCE_IN_SESSION` / 드라마: `NO_EVIDENCE_IN_SESSION` / 다운로드: `NOT_TESTED_BY_ANALYZER`
- **COKCOKTV**: 페이지 이벤트 0, 플레이어 0, 미디어 후보 0, 회차 링크 후보 0
  - 영화: `NO_EVIDENCE_IN_SESSION` / 드라마: `NO_EVIDENCE_IN_SESSION` / 다운로드: `NOT_TESTED_BY_ANALYZER`
- **MVKING**: 페이지 이벤트 0, 플레이어 0, 미디어 후보 0, 회차 링크 후보 0
  - 영화: `NO_EVIDENCE_IN_SESSION` / 드라마: `NO_EVIDENCE_IN_SESSION` / 다운로드: `NOT_TESTED_BY_ANALYZER`
- **TVMON**: 페이지 이벤트 0, 플레이어 0, 미디어 후보 0, 회차 링크 후보 0
  - 영화: `NO_EVIDENCE_IN_SESSION` / 드라마: `NO_EVIDENCE_IN_SESSION` / 다운로드: `NOT_TESTED_BY_ANALYZER`
- **AV19**: 페이지 이벤트 0, 플레이어 0, 미디어 후보 0, 회차 링크 후보 0
  - 영화: `NO_EVIDENCE_IN_SESSION` / 드라마: `NO_EVIDENCE_IN_SESSION` / 다운로드: `NOT_TESTED_BY_ANALYZER`
