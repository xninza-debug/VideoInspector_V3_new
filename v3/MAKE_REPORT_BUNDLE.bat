@echo off
setlocal
cd /d "%~dp0"
rem 결과 폴더에서 진단에 필요한 것만 작은 zip 1개로 묶습니다(읽기 전용, 토큰/쿠키 마스킹).
rem 예) MAKE_REPORT_BUNDLE.bat            -> 최근 2개 세션
rem     MAKE_REPORT_BUNDLE.bat --last 1
rem     MAKE_REPORT_BUNDLE.bat --site tvroom
py -3.13 "make_report_bundle.py" %*
pause
