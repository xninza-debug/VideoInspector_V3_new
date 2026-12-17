# Technical Analysis Report

- Run ID: `analysis_20261217_164111_a012fd8c`
- Project version: `51.0.0`
- Analyzer version: `2.2`
- Analysis version: `R001`
- Analysis status: `COMPLETED`

## 1. 확인된 수집 사실
- Event count: 8404
- RAW files: 39
- RAW size: 18587912 bytes

## 2. 분석 결과 요약
- Sites: 1
- Pages / Frames / Targets: 1 / 9 / 11
- Players: 8
- Media candidates: 8
- Player-linked media candidates: 8
- Unlinked media candidates: 0
- Manifest candidates: 8
- Episode link candidates: 0
- Failed requests: 6

## 3. 결과 해석
- 플레이어와 연결된 미디어 후보가 확인됐습니다. 개별 후보의 연결 신뢰도와 응답/세그먼트 검증은 `media_analysis.json` 및 `download_diagnostics.json`에서 확인해야 합니다.
- CDP Target과 Page의 URL 기반 연결 후보가 있습니다. Target ID와 Page ID의 동일성이 입증된 것은 아닙니다.
- 네트워크 후보/Manifest 관측은 실제 다운로드 성공이나 완성 영상 재생을 의미하지 않습니다.

## 4. 추가 확인 및 개발 과제
- 실패 요청은 URL/HTTP 상태/요청 맥락을 확인하되, 현재 근거만으로 원인을 단정하지 않습니다.

## 5. 근거 파일
- `../RAW/index.json` (when present)
- `../analysis/summary.json`
- `../analysis/target_analysis.json`
- `../analysis/media_analysis.json`
- `../analysis/download_diagnostics.json`
- `../analysis/separate_tab_analysis.json`
- `../analysis/report.md`

## 6. 판정 원칙
- 확인된 사실과 해석/추정은 구분합니다.
- 수치가 누락된 경우 0으로 추정하지 않습니다.
- 다운로드 성공은 별도 파일 무결성 및 최종 결과 검증으로 판단합니다.
