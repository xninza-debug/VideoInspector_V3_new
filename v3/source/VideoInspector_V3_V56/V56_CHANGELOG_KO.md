# V56 변경 기록

## 실제 반영
- 콕콕티비 등 확장자 없는 CDN 영상 URL을 브라우저 `resource_type=media/video/audio`와 HTTP 성공·크기·MIME 증거가 함께 있을 때 후보로 수집하도록 보완.
- 후보 추출 감사에 네트워크 요청/응답/실패, 미디어 리소스, MIME, 확장자 없는 미디어 URL, 페이지 사이트별 집계를 추가.
- 분석 세션 종료 후 원본 JSONL을 유지하면서 HAR 1.2 메타데이터 파일을 자동 생성. 기본값으로 Query string 및 인증·쿠키 헤더를 마스킹.
- HAR 엔트리에 요청 단위 trace/span 상관관계 식별자를 추가(OpenTelemetry식 상관관계 보조 필드이며 완전한 OTLP exporter는 아님).
- WebSocket 생성/종료/오류 및 송수신 프레임 메타데이터를 수집. 프레임 payload는 저장하지 않음.
- 플레이어 관찰에 `getVideoPlaybackQuality()`의 total/dropped/corrupted frame 지표 추가.
- 일반 분석 세션에 Python/OS/브라우저/CDP 실행환경 요약을 `environment.json`으로 저장. 쿠키·토큰 값은 저장하지 않음.
- SmartMerge 진단: 세그먼트 시그니처·크기·SHA256·HTML 오류 응답 식별, FFprobe/FFmpeg 구조 검사, copy-remux, 로컬 비암호화 HLS manifest 조립 도구 추가. 원본 세그먼트는 자동 삭제하지 않음.
- 직접 다운로드 성공 결과에 FFprobe 구조 검사를 자동 첨부(FFprobe가 설치된 경우).
- 기존 회차 스캔·PIA HYBRID 상관분석·TVMON 분리 탭·다운로드 메뉴는 유지.

## 안전·정확성
- DRM/암호화 키 취득, 인증 우회, 401/403/451 등 접근 제한 우회 기능 없음.
- HAR는 요청/응답 본문을 새로 수집하지 않고 기존 이벤트 메타데이터만 변환.
- SmartMerge의 파일 시그니처 판정은 사전 진단이며 완전한 디코딩 검증과 구분.
- HAR trace/span은 요청 ID 기반 파생 식별자이며 실제 OpenTelemetry SDK/collector 연결은 아님.

## 검증
- compileall: PASS
- pytest: 157 passed
- 실사이트 콕콕티비/TVMON/MIMITV 다운로드는 이 빌드 환경에서 실행하지 않았으므로 실사이트 성공 여부는 미검증.
