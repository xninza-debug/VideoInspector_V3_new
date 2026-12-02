# VideoInspector V3 — Download Test V5

## 목적

`main.py`와 `analyze_results.py`는 변경하지 않고, 분석 결과에서 다운로드 테스트 후보를 사람이 고르기 쉽게 정리하는 별도 테스트 프로그램입니다.

현재 프로젝트 구조에 맞춰 `download_test.py`를 프로젝트 루트에 둡니다.

```text
G:\VideoInspector_V3
├─download_test.py
├─results\
│  └─analysis_...
│     └─analysis\
│        └─media_analysis.json
└─downloads\
```

## V5 변경점

- 후보를 사이트/호스트 기준으로 보기 쉽게 표시
- 실제 MP4를 최우선으로 정렬
- HLS manifest (`.m3u8`) 분리
- HLS TS segment (`.ts`) 분리
- `blank.mp4` / Plyr 같은 플레이어 자산을 별도 분류
- 한 화면에 최대 30개의 우선 후보만 표시
- 다운로드 테스트 방식은 기존의 보수적인 방식 유지
  - 연결 1개
  - 자동 재시도 0회
  - Cookie 미전송
  - Authorization 미전송
  - VPN/Proxy 제어 없음
  - 403/429 즉시 기록
  - 500/502/503/504 재시도 없이 기록
- 테스트 결과는 기존처럼 `downloads\analysis_<session>\...`에 저장

## 실행

```bat
cd /d G:\VideoInspector_V3
python download_test.py
```

## 중요한 점

`video/mp4` 다운로드 성공은 실제 파일을 받은 것까지 의미합니다.

`.ts` 하나의 다운로드 성공은 HLS 전체 영상 다운로드 성공을 의미하지 않습니다. 전체 HLS는 나중에 `.m3u8`을 기준으로 별도 테스트해야 합니다.

`.vid`는 현재 V5에서 강제로 특별 처리하지 않습니다. 실제 응답/파일 특성을 확인하기 위한 후보로 남겨 둡니다.

## 결과

각 테스트 폴더에는 다음과 같이 저장됩니다.

```text
downloads\
└─analysis_20261130_181306_f16337de\
   └─MEDIA-0001-4f9947e087\
      ├─24520.mp4
      └─download_result.json
```

기존에 생성된 다운로드 파일은 삭제하지 않아도 됩니다.
