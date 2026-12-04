# VideoInspector V3 분석 보고서

- 이벤트: 1323
- 사이트: 4
- 페이지/탭: 4
- 프레임: 4
- Player: 0
- 관측 리소스 인벤토리: 368
- 리소스 유형: {'TEXT_RESOURCE': 20, 'STYLE': 75, 'SCRIPT': 65, 'IMAGE': 161, 'FONT': 42, 'API_OR_JSON': 4, 'UNKNOWN': 1}
- 미디어 후보 요청: 0
- 응답 단독 미디어 후보: 0
- 실패 요청: 5
- 수집 품질: GOOD
- Manifest 분석: {'manifest_count': 0, 'parsed_manifest_count': 0, 'player_linked_manifest_count': 0, 'media_mime_supported_resource_count': 0, 'non_media_resource_count': 0, 'byte_signature_verified_count': 0, 'note': 'V16 records browser-observed response metadata; it does not capture media segment bodies or claim byte-signature verification.'}
- 감사 경고: []
- PlayerObserver hard errors: 0
- Navigation-skip events: 0

## 사이트

- `t.me`
- `tvchak.org`
- `tvchak208.com`
- `tvpang.live`

## 미디어 요청 상위 후보

- 없음

## Player

- native media/player 관찰 없음

## 팝업/새 페이지 관계

- `page-00001` → `page-00002` `https://tvchak.org/` (CONFIRMED)
- `page-00001` → `page-00002` `https://tvchak.org/` (CONFIRMED)
- `page-00002` → `page-00003` `https://tvchak208.com/` (CONFIRMED)
- `page-00002` → `page-00003` `https://tvchak208.com/` (CONFIRMED)
- `page-00001` → `page-00004` `https://t.me/juso33` (CONFIRMED)
- `page-00001` → `page-00004` `https://t.me/juso33` (CONFIRMED)

## 패턴

- 반복 URL: 185
- 연속 번호 후보: 99
- MIME 종류: 13

## 수집 감사

- request=368 response=364
- request without response=4
- response without request=0
- request states={'FINISHED': 363, 'FAILED': 5}
- sequence gaps=0
- parse errors=0
- PlayerObserver hard errors=0
- navigation skips=0


## 분석 범위 및 완료 상태

- 전체 상태: **REVIEW_REQUIRED**
- 원본 JSONL: 11/11개 읽음
- 파싱 이벤트: 1,323개
- 원본 파일 용량: 1.78 MB (1,863,865 bytes)
- JSON 파싱 오류: 0개
- Sequence 누락/중복/공백: 0 / 0 / 0

### 분석 항목별 상태

- **COMPLETE** — 원본 JSONL 파일 읽기: {"files_found": 11, "files_read": 11, "events_parsed": 1323, "bytes_read_from_files": 1863865, "line_count_including_blank": 1323}
- **COMPLETE** — JSON 파싱: {"errors": 0}
- **COMPLETE** — 이벤트 순서/중복 검증: {"sequence_gaps": 0, "duplicate_sequence_values": 0, "events_without_sequence": 0}
- **PARTIAL** — 네트워크 요청·응답 상관관계: {"requests": 368, "responses": 364}
- **NO_EVIDENCE** — 플레이어 및 Manifest 분석: {"players": 0, "manifest_count": 0, "parsed_manifests": 0}
- **NOT_PERFORMED** — 실제 파일 바이트/무결성 검증: {"reason": "V19/V20 관찰 데이터에는 미디어 세그먼트 본문 및 완성 파일 바이트 검증이 포함되지 않음"}
- **NOT_PERFORMED** — 실제 다운로드 실행: {"reason": "분석 단계에서는 다운로드 실행 여부를 검증하지 않음"}

### 실제 영상/미디어 파일 정보

| 구분 | 파일명 | URL 경로 | 크기 | MIME | 코덱 | 해상도 | HTTP | 플레이어 | 후보 판정 | 실제 다운로드 테스트 |
|---|---|---|---:|---|---|---|---:|---|---|---|
| 미디어 후보 없음 | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | NOT_FOUND | NOT_PERFORMED |

### 오류 및 확인 필요 사항

- **MEDIUM / REQUEST_WITHOUT_RESPONSE**: 요청은 기록됐지만 응답이 연결되지 않음; 다음 확인: 실패 이벤트, 타임아웃, 탭 종료 및 수집 경계 이벤트 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조

### 추가 분석이 필요한 내용 및 다음에 필요한 데이터

#### 1. 우선순위 HIGH
- 현재 근거: 직접 파일형 MEDIA_FILE 후보가 관측되지 않음
- 미확인/부족: Manifest/세그먼트/확장자 없는 미디어 요청 형태일 수 있어 직접 파일명과 전체 크기 확정 불가
- 필요한 데이터:
  - Manifest 하위 리소스 관측
  - 응답 MIME 및 길이/범위 정보
  - 플레이어 currentSrc와 네트워크 요청의 시간·프레임 연결
- 다음 연쇄 확인:
  - 개별 리소스가 영상 본체인지 보조 데이터인지 분류
  - 세그먼트 전체 집합과 총량 추정 가능 여부 검증
#### 2. 우선순위 HIGH
- 현재 근거: 미디어 파일/데이터/세그먼트/Manifest 후보가 분석 결과에 없음
- 미확인/부족: 현재 이벤트에서 미디어 요청의 식별 근거를 확보하지 못함
- 필요한 데이터:
  - 재생 시작 전후 네트워크 이벤트
  - 플레이어 src/currentSrc 및 frame_id/page_id
  - Manifest 응답 본문 또는 메타데이터
- 다음 연쇄 확인:
  - 미디어 요청이 worker/service worker 등 관측 범위 밖인지 확인
  - 플레이어가 blob URL을 사용하는 경우 생성 원천 추적

### 해석 시 주의사항

- 다운로드 후보 점수/HTTP 응답 성공은 완전한 파일 다운로드 성공을 의미하지 않음.
- Content-Length는 해당 응답의 크기이며 전체 영상 크기와 동일하다고 단정하지 않음.
- HLS/DASH 세그먼트 크기의 합은 미관측 세그먼트·중복·암호화·컨테이너 오버헤드 때문에 전체 영상 크기와 다를 수 있음.
- 코덱·해상도·프레임레이트는 실제 미디어 바이트나 신뢰할 수 있는 메타데이터가 없으면 UNKNOWN으로 둠.
- GOOD 수집 품질은 기본 이벤트 무결성만 뜻하며 모든 미디어 경로의 관측 완전성을 보장하지 않음.

### 원본 JSONL 파일별 읽기 현황

| 파일 | 상태 | 크기 | 줄 수 |
|---|---|---:|---:|
| `events_0001.jsonl` | READ | 3.86 KB (3,956 bytes) | 14 |
| `sites\t.me\juso33__506d4fd8db\events_0001.jsonl` | READ | 30.95 KB (31,696 bytes) | 37 |
| `sites\tvchak.org\main.html__a02ff70d11\events_0001.jsonl` | READ | 97.01 KB (99,342 bytes) | 93 |
| `sites\tvchak.org\root__1957b5020a\events_0001.jsonl` | READ | 21.29 KB (21,806 bytes) | 25 |
| `sites\tvchak208.com\index.php_vod_detail_id_123997.html__8df6cc9e70\events_0001.jsonl` | READ | 153.25 KB (156,930 bytes) | 111 |
| `sites\tvchak208.com\index.php_vod_type_id_1.html__c979b8530e\events_0001.jsonl` | READ | 193.03 KB (197,659 bytes) | 144 |
| `sites\tvchak208.com\root__d9453011fa\events_0001.jsonl` | READ | 270.72 KB (277,213 bytes) | 204 |
| `sites\tvpang.live\root__89022c8919\events_0001.jsonl` | READ | 28.44 KB (29,122 bytes) | 9 |
| `sites\tvpang.live\vodlist.php__4872b38233\events_0001.jsonl` | READ | 401.34 KB (410,976 bytes) | 250 |
| `sites\tvpang.live\vodview.php__9ae1bf2eb5\events_0001.jsonl` | READ | 322.93 KB (330,682 bytes) | 232 |
| `sites\tvpang.live\vodview.php__cd5f75e06d\events_0001.jsonl` | READ | 297.35 KB (304,483 bytes) | 204 |


## V23 실제 재생 영상 추적 및 다운로드 가능성 진단

실제 다운로드 및 파일 무결성 검증을 수행하지 않았다면 다운로드 성공으로 단정하지 않습니다.

- 확인된 외부 사이트: 4개\n- 탭(Page 객체): 4개\n- 고유 HTTP 페이지 URL: 4개\n- 브라우저 내부 페이지: 0개\n- 알려진 플레이어 placeholder: 0개 (본 영상 후보에서 제외)\n- 플레이어 연결 미디어 후보: 0개\n- `player_source_trace.json`에서 blank 자산 이후 같은 플레이어/프레임의 실제 미디어 요청을 확인하세요.\n\n## V23 썸네일 및 광고/탭 분석

- 썸네일/이미지/트랙 참조: 209개
- 플레이어 내부 광고/스킵/소스 전환 후보: 52개
- 탭/광고 흐름 이벤트: 83개
- 주의: 이미지 요청 관측은 이미지 바이트 저장 완료를 뜻하지 않으며, VTT cue 및 sprite 좌표 파싱 여부는 개별 증거로 확인해야 합니다.
