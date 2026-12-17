# Technical Analysis Report

- Run ID: `analysis_20261217_163958_b5f6005b`
- Project version: `51.0.0`
- Analyzer version: `2.2`
- Analysis version: `R001`
- Analysis status: `COMPLETED`

## 1. 확인된 수집 사실
- Event count: 1571
- RAW files: 12
- RAW size: 2485038 bytes

## 2. 분석 결과 요약
- Sites: 3
- Pages / Frames / Targets: 1 / 4 / 6
- Players: 1
- Media candidates: 0
- Player-linked media candidates: 0
- Unlinked media candidates: 0
- Manifest candidates: 0
- Episode link candidates: 0
- Failed requests: 2

## 3. 결과 해석
- 현재 분석 결과에서 플레이어와 연결된 미디어 후보가 확인되지 않았거나 연결 근거가 부족합니다.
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
