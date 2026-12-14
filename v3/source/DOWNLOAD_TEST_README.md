# VideoInspector V3 다운로드 테스트 안내 — V43

- 동일한 매니페스트/미디어 URL은 원본 페이지와 CDN 추적에서 중복 발견되어도 한 번만 표시·다운로드합니다.
- 저장 폴더는 미디어 CDN이 아니라 원본 페이지 사이트 기준입니다.
- CMD에는 영상 제목의 출처(영상 메타데이터/페이지 제목/미확인)를 표시합니다.
- `download_batch_summary.json`에는 `site`, `source_page_urls`, `media_host`가 별도로 기록됩니다.
- 실행 화면은 `results/cmd 분석 결과값 YYMMDD_HHMM_사이트명.txt`로 자동 저장됩니다.

---

# VideoInspector V3 — Download Test V7

## V43 request-context and cancellation corrections
- DASH reuses observed non-secret User-Agent, Accept, Referer and Origin values; Cookie/Authorization remain excluded.
- HLS uses only URL-matched browser cookies in memory and observed non-secret headers.
- HLS separate-audio cancellation is not downgraded to an ordinary rendition error; local assembly checks cancellation.
- V43 retains the V42 persistent candidate menu, multiple exclusions, cooperative cancellation and batch-summary synchronization.
- See `V43_UPDATE_NOTES.txt` for the full analyzer/downloader integration changes.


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


## V23 HLS download support
- Selecting an HLS manifest now resolves the highest-bandwidth variant in a master playlist and downloads the referenced media segments in playlist order.
- An unencrypted VOD playlist can be concatenated to an output `.ts` file; a playlist with `EXT-X-MAP` is written as `.mp4` (container compatibility still requires playback verification).
- Encrypted/keyed playlists, DRM, `EXT-X-BYTERANGE`, unavailable segments, and access-control failures are not bypassed. The tool does not send browser cookies or Authorization headers.
- A successful segment transfer is not the same as confirmed playable output. Check the saved file in a media player.


## V24 download validation

V24 prioritizes confirmed/probable player-linked candidates and also reads
`analysis/player_source_trace.json` primary candidates.

HLS VOD download is handled by `hls_downloader.py`:
- Selects the highest-bandwidth variant from a master playlist.
- Requires `#EXT-X-ENDLIST` for a complete VOD snapshot.
- Downloads initialization segments and media segments in order.
- Supports explicit/implicit `EXT-X-BYTERANGE` only when the server returns a matching HTTP 206 `Content-Range`.
- Validates MPEG-TS sync bytes or fMP4 box signatures after assembly.
- Keeps a per-segment log in `download_result.json`.

The following are reported but not bypassed:
- Encryption/key tags and DRM.
- HTTP 401/403/429 or unavailable segments.
- Live/incomplete playlists.
- Separate audio renditions (no silent video-only output).
- DASH download/assembly (not implemented in V24).

`DOWNLOAD_SUCCESS` means the assembled output passed the applicable container
signature check. It does not mean a full media decoder/playback test passed.
Open the output file in a media player for final verification.


## V25 — site/title-aware batch mode
Run:
```bat
python download_test.py
```
The candidate list displays the source site, event-time page title, original page URL, media host, player relation and HTTP/MIME details. Choose:
- `[1]` one candidate by number
- `[2]` all eligible direct-media/HLS/other-video candidates in this captured session, processed sequentially
- `[Q]` exit

Batch mode continues after a candidate fails or returns HTTP 403. It writes `downloads/<session>/download_batch_summary.json`. Individual files are stored under `downloads/<session>/<site>/<page-title>__NNN/`. A title is based on event-time page title when available; missing titles are clearly labelled as candidate numbers, not guessed from a CDN URL.

The batch only includes media candidates actually observed in this session. It does not automatically visit every page or discover videos that were not played/observed. Cookie/Authorization forwarding, token extraction, access-control bypass and DRM bypass remain disabled.


## V27: multiple analysis sessions

The download manager now scans every analysis session in `results/analysis_*`.
It combines candidates into one list, identifies the originating session for
each candidate, consolidates identical media URLs while retaining provenance,
and saves each download under that candidate's originating session. Download
CMD logs are named `cmd 다운로드 결과값 YYMMDD_HHMM_<site>.txt`, separately from
`main.py` analysis logs. HLS streams marked as encrypted/keyed remain diagnosed
but are not decrypted or bypassed.


## V28 — 병렬 다운로드 및 접근 진단

- 일반 직접 파일은 1-byte Range probe에서 HTTP 206과 유효한 Content-Range를 확인한 경우에만 최대 8개 구간으로 병렬 수신합니다.
- Range를 지원하지 않는 서버는 기존 단일 연결 방식으로 수신합니다.
- 각 구간의 Content-Range와 실제 바이트 수를 검증하고, 순서대로 조립한 뒤 전체 크기를 확인합니다.
- 비암호화 HLS VOD는 플레이리스트에 명시된 세그먼트를 최대 8개 병렬로 수신하고 원래 순서로 조립합니다.
- 403/429, 암호화, DRM, 라이브/미완성 플레이리스트, 별도 오디오 트랙은 우회하지 않습니다.
- 다운로드 결과 JSON에 전송 방식과 실제 연결/구간 수가 기록됩니다.
- 보호 기능 관련 페이지 문자열(disable-devtool, cordClip, Not allowed)이 관측되면 분석 보고서에 징후로 기록합니다. 우회하거나 비활성화하지 않습니다.

## V38 — HTTP / HLS / DASH multi-path support

- HTTP direct file: if the server advertises valid byte ranges, V3 downloads up to eight parts in parallel. Completed parts are retained in a URL-and-size-bound resume folder and re-used only when their expected byte count matches. The assembled file is checked against the total length. If Range is unavailable, V3 uses a single stream and attempts to resume a `.part` file when the server returns a valid `206 Content-Range`.
- HLS: resolves nested master playlists up to five levels, downloads unencrypted VOD segments with bounded transient-error retries, and detects separate audio renditions. Separate audio is downloaded as a second track; if `ffmpeg` is installed V3 attempts stream-copy mux. The result remains marked as a separate-audio case until final playback/synchronization is independently verified.
- DASH: supports static MPD `SegmentTemplate` (duration and finite `SegmentTimeline`) and `SegmentList`. Video/audio tracks are downloaded and assembled independently; if `ffmpeg` is installed and exactly one video/audio pair is present, V3 attempts stream-copy mux. Dynamic/live MPD, `SegmentBase`/index ranges and manifests declaring `ContentProtection` are not downloaded.
- Only observed non-secret `Referer`, `Origin`, `User-Agent` and `Accept` values are reused. Cookie and Authorization values are not extracted, stored or replayed.
- No DRM decryption, key/license retrieval or access-control bypass is implemented. HTTP 401/403/429 are diagnostic outcomes, not reasons to attempt credential extraction or bypass.
- A downloaded track or successful transfer is not proof of complete playback. Check the result JSON and play the output independently.


## V42 — 중단·진행·반복 메뉴

- 실행 중 `Ctrl+C`를 누르면 직접 HTTP/HLS/DASH 전송과 FFmpeg 병합이 협력적으로 중단됩니다. 진행 중 네트워크 read는 최대 12초 timeout 경계 안에서 종료를 확인합니다.
- CMD에는 직접 파일의 수신 바이트, 전체 크기(제공되는 경우), 진행률, 속도와 대기/병합/검증 상태를 표시합니다.
- 메뉴에 `[3]`이 추가되었습니다. 예를 들어 `2,3,5`를 입력하면 해당 후보를 제외하고 나머지 다운로드 가능 후보를 처리합니다.
- 의도적으로 제외한 항목은 `SKIPPED_BY_USER`로 기록하며 실패 건수에서 분리합니다.
- 한 묶음의 처리가 끝나면 동일 후보 목록으로 돌아갑니다. 종료는 기존 `[Q]`를 사용합니다.
- 상세 동작과 제한은 `V42_UPDATE_NOTES.txt`를 참고하세요.
