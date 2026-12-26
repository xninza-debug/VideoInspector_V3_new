# VideoInspector V3 분석 보고서

- 이벤트: 80
- 사이트: 1
- 페이지/탭: 1
- 프레임: 3
- Player: 13
- 관측 리소스 인벤토리: 15
- 리소스 유형: {'IMAGE': 14, 'TEXT_RESOURCE': 1}
- 미디어 후보 요청: 0
- 응답 단독 미디어 후보: 0
- 실패 요청: 0
- 수집 품질: GOOD
- Manifest 분석: {'manifest_count': 0, 'parsed_manifest_count': 0, 'player_linked_manifest_count': 0, 'media_mime_supported_resource_count': 0, 'non_media_resource_count': 0, 'byte_signature_verified_count': 0, 'note': 'V16 records browser-observed response metadata; it does not capture media segment bodies or claim byte-signature verification.'}
- 감사 경고: ['TRANSIENT_PLAYER_NAVIGATION_SKIPS']
- PlayerObserver hard errors: 0
- Navigation-skip events: 2

## 사이트

- `av19c.com`

## 미디어 요청 상위 후보

- 없음

## Player

- `player-7f866c8894a04a57` frame=frame-000001 src=`https://k.vdnext.com/cast2/1c6e7ac82b05c0c918adc87f87d9f9a5/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-dd8b47e09f4f0fcf` frame=frame-000001 src=`https://k.vdnext.com/cast2/5ec6205fd3ffee261eab3bbcac6ddcc6/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-2cf6edc2b51bb568` frame=frame-000001 src=`https://k.vdnext.com/cast2/32115df99c9019b67d5d7525ca351d2a/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-568288acbe320e81` frame=frame-000001 src=`https://k.vdnext.com/cast2/820822a49363c36730030f4079a80fef/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-49c73d271ffd7e8c` frame=frame-000001 src=`https://k.vdnext.com/cast2/1238fb80c10dbe52a7105840c598a1d6/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-94f2e120340caf2c` frame=frame-000001 src=`https://k.vdnext.com/cast2/8cb88eaac7a6e79c9cd9c636bc9f1621/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-4a341cfec1cf7a8f` frame=frame-000001 src=`https://k.vdnext.com/cast2/fe1d7b27fcfb4495d65f7402dc59f106/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-eb22bbe718a4adc8` frame=frame-000001 src=`https://k.vdnext.com/cast2/d4aa2b0d1a286edb7bf84d9dac012479/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-ec98c9cbca8f0111` frame=frame-000001 src=`https://k.vdnext.com/cast2/93552ef69280ded5e4dc40970f823a8a/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-9b26877165929e56` frame=frame-000001 src=`https://k.vdnext.com/cast2/2e0250396811bec0828d97770460154a/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-358e10566bd96e95` frame=frame-000001 src=`https://k.vdnext.com/cast2/67053c9cefca1a8b5915bb282a6a1c0f/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-f387e8c05dffc6f5` frame=frame-000001 src=`https://k.vdnext.com/cast2/2aaa74e3401cf4c32ce7bf339bbcc23a/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-6b19ceff1be4365e` frame=frame-000003 src=`blob:https://p.nnvivi.site/b2d111fb-0175-46bb-8475-54d29aa31b40` duration=279.2 currentTime=69.542838 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['Hls.js', 'Plyr']

## 팝업/새 페이지 관계

- 없음

## 패턴

- 반복 URL: 15
- 연속 번호 후보: 2
- MIME 종류: 3

## 수집 감사

- request=15 response=15
- request without response=0
- response without request=0
- request states={'RESPONSE_RECEIVED_NO_FINISH_EVENT': 12, 'FINISHED': 3}
- sequence gaps=0
- parse errors=0
- PlayerObserver hard errors=0
- navigation skips=2


## 분석 범위 및 완료 상태

- 전체 상태: **REVIEW_REQUIRED**
- 원본 JSONL: 3/3개 읽음
- 파싱 이벤트: 80개
- 원본 파일 용량: 133.61 KB (136,813 bytes)
- JSON 파싱 오류: 0개
- Sequence 누락/중복/공백: 0 / 0 / 0

### 분석 항목별 상태

- **COMPLETE** — 원본 JSONL 파일 읽기: {"files_found": 3, "files_read": 3, "events_parsed": 80, "bytes_read_from_files": 136813, "line_count_including_blank": 80}
- **COMPLETE** — JSON 파싱: {"errors": 0}
- **COMPLETE** — 이벤트 순서/중복 검증: {"sequence_gaps": 0, "duplicate_sequence_values": 0, "events_without_sequence": 0}
- **COMPLETE** — 네트워크 요청·응답 상관관계: {"requests": 15, "responses": 15}
- **COMPLETE** — 플레이어 및 Manifest 분석: {"players": 13, "manifest_count": 0, "parsed_manifests": 0}
- **NOT_PERFORMED** — 실제 파일 바이트/무결성 검증: {"reason": "V19/V20 관찰 데이터에는 미디어 세그먼트 본문 및 완성 파일 바이트 검증이 포함되지 않음"}
- **NOT_PERFORMED** — 실제 다운로드 실행: {"reason": "분석 단계에서는 다운로드 실행 여부를 검증하지 않음"}

### 실제 영상/미디어 파일 정보

| 구분 | 파일명 | URL 경로 | 크기 | MIME | 코덱 | 해상도 | HTTP | 플레이어 | 후보 판정 | 실제 다운로드 테스트 |
|---|---|---|---:|---|---|---|---:|---|---|---|
| 미디어 후보 없음 | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | NOT_FOUND | NOT_PERFORMED |

### 오류 및 확인 필요 사항

- 현재 자동 검사에서 명시적 무결성 오류가 발견되지 않음.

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
| `events_0001.jsonl` | READ | 2.36 KB (2,412 bytes) | 9 |
| `sites\av19c.com\dg.html__b7e7cc74f6\events_0001.jsonl` | READ | 15.13 KB (15,491 bytes) | 19 |
| `sites\av19c.com\korea_112095__2d081c7bfd\events_0001.jsonl` | READ | 116.12 KB (118,910 bytes) | 52 |


## 자동 이슈 인덱스 (V29)

- 감지 이슈: 12개\n- 원본 JSONL 파일 인덱스: 3개\n- 이슈 상세: `analysis/issues/issues.jsonl`\n- 파일 지문: `analysis/issues/file_inventory.json`\n- 이슈는 조사 시작점을 제공하며, 원인 확정이나 원본 이벤트 대체 자료가 아닙니다.\n

## V23 실제 재생 영상 추적 및 다운로드 가능성 진단

실제 다운로드 및 파일 무결성 검증을 수행하지 않았다면 다운로드 성공으로 단정하지 않습니다.

- 확인된 외부 사이트: 1개\n- 탭(Page 객체): 1개\n- 고유 HTTP 페이지 URL: 1개\n- 브라우저 내부 페이지: 0개\n- 알려진 플레이어 placeholder: 0개 (본 영상 후보에서 제외)\n- 플레이어 연결 미디어 후보: 0개\n- `player_source_trace.json`에서 blank 자산 이후 같은 플레이어/프레임의 실제 미디어 요청을 확인하세요.\n\n## V23 썸네일 및 광고/탭 분석

- 썸네일/이미지/트랙 참조: 62개
- 플레이어 내부 광고/스킵/소스 전환 후보: 4개
- 탭/광고 흐름 이벤트: 8개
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
- **AV19**: 페이지 이벤트 3, 플레이어 26, 미디어 후보 0, 회차 링크 후보 0
  - 영화: `PLAYER_OBSERVED_MEDIA_NOT_MAPPED` / 드라마: `NO_EVIDENCE_IN_SESSION` / 다운로드: `NOT_TESTED_BY_ANALYZER`
