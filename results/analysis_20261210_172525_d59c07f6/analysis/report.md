# VideoInspector V3 분석 보고서

- 이벤트: 1535
- 사이트: 2
- 페이지/탭: 2
- 프레임: 8
- Player: 6
- 관측 리소스 인벤토리: 328
- 리소스 유형: {'SCRIPT': 58, 'MEDIA_MANIFEST': 50, 'MEDIA_DATA': 92, 'IMAGE': 80, 'TEXT_RESOURCE': 11, 'STYLE': 14, 'FONT': 10, 'UNKNOWN': 4, 'API_OR_JSON': 9}
- 미디어 후보 요청: 152
- 응답 단독 미디어 후보: 0
- 실패 요청: 3
- 수집 품질: GOOD
- Manifest 분석: {'manifest_count': 50, 'parsed_manifest_count': 50, 'player_linked_manifest_count': 50, 'media_mime_supported_resource_count': 210, 'non_media_resource_count': 0, 'byte_signature_verified_count': 0, 'note': 'V16 records browser-observed response metadata; it does not capture media segment bodies or claim byte-signature verification.'}
- 감사 경고: []
- PlayerObserver hard errors: 0
- Navigation-skip events: 0

## 사이트

- `cokcok.stream`
- `cokcok33.com`

## 미디어 요청 상위 후보

- `SCRIPT` `200` `blob:https://cokcok33.com/a711966a-8313-424d-a1de-c68377a99a27` — PROBABLE / file_name=a711966a-8313-424d-a1de-c68377a99a27 / size=3.64 KB (3,732 bytes) / page_title=콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트 / page_site=cokcok33.com / source_host= / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-172421268fd4c3a0
- `SCRIPT` `200` `blob:https://cokcok33.com/6ecbcf46-2f55-466e-958b-c37477dbab3b` — PROBABLE / file_name=6ecbcf46-2f55-466e-958b-c37477dbab3b / size=3.64 KB (3,732 bytes) / page_title=콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트 / page_site=cokcok33.com / source_host= / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_MANIFEST` `200` `https://edge-hls.growcdnssedge.com/hls/84833542/master/84833542_240p.m3u8` — PROBABLE / file_name=84833542_240p.m3u8 / size=UNKNOWN / page_title=콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트 / page_site=cokcok33.com / source_host=edge-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_MANIFEST` `200` `https://edge-hls.growcdnssedge.com/hls/131766698/master/131766698_240p.m3u8` — PROBABLE / file_name=131766698_240p.m3u8 / size=UNKNOWN / page_title=콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트 / page_site=cokcok33.com / source_host=edge-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_MANIFEST` `200` `https://media-hls.growcdnssedge.com/b-hls-26/84833542/84833542_240p.m3u8?playlistType=standard&preferredVideoCodec=h264` — PROBABLE / file_name=84833542_240p.m3u8 / size=UNKNOWN / page_title=콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_MANIFEST` `200` `https://media-hls.growcdnssedge.com/b-hls-24/131766698/131766698_240p.m3u8?playlistType=standard&preferredVideoCodec=h264` — PROBABLE / file_name=131766698_240p.m3u8 / size=UNKNOWN / page_title=콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-26/84833542/84833542_240p_h264_init_OzfEVEBrClygGkLr.mp4` — CONFIRMED / file_name=84833542_240p_h264_init_OzfEVEBrClygGkLr.mp4 / size=1.21 KB (1,238 bytes) / page_title=콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-26/84833542/84833542_240p_h264_328_hBfW75oMig4sAm5F_1796891129.mp4` — CONFIRMED / file_name=84833542_240p_h264_328_hBfW75oMig4sAm5F_1796891129.mp4 / size=143.83 KB (147,286 bytes) / page_title=콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-26/84833542/84833542_240p_h264_329_U9vYkcVSZ2Hdi2r7_1796891131.mp4` — CONFIRMED / file_name=84833542_240p_h264_329_U9vYkcVSZ2Hdi2r7_1796891131.mp4 / size=133.64 KB (136,847 bytes) / page_title=콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-26/84833542/84833542_240p_h264_330_8dcYGg8x6lQt43To_1796891133.mp4` — CONFIRMED / file_name=84833542_240p_h264_330_8dcYGg8x6lQt43To_1796891133.mp4 / size=143.04 KB (146,473 bytes) / page_title=콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-24/131766698/131766698_240p_h264_init_80ydQYuWZyifmSsn.mp4` — CONFIRMED / file_name=131766698_240p_h264_init_80ydQYuWZyifmSsn.mp4 / size=1.21 KB (1,234 bytes) / page_title=콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-24/131766698/131766698_240p_h264_2453_mImEUEbK88JSRM6f_1796891128.mp4` — CONFIRMED / file_name=131766698_240p_h264_2453_mImEUEbK88JSRM6f_1796891128.mp4 / size=141.96 KB (145,363 bytes) / page_title=콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-24/131766698/131766698_240p_h264_2454_C9Zca2HZVWwrQ1Yn_1796891130.mp4` — CONFIRMED / file_name=131766698_240p_h264_2454_C9Zca2HZVWwrQ1Yn_1796891130.mp4 / size=137.42 KB (140,715 bytes) / page_title=콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-24/131766698/131766698_240p_h264_2455_DyE3R7z3rrk2GNZF_1796891132.mp4` — CONFIRMED / file_name=131766698_240p_h264_2455_DyE3R7z3rrk2GNZF_1796891132.mp4 / size=142.41 KB (145,829 bytes) / page_title=콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_MANIFEST` `200` `https://media-hls.growcdnssedge.com/b-hls-26/84833542/84833542_240p.m3u8?playlistType=standard&preferredVideoCodec=h264` — PROBABLE / file_name=84833542_240p.m3u8 / size=UNKNOWN / page_title=콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_MANIFEST` `200` `https://media-hls.growcdnssedge.com/b-hls-24/131766698/131766698_240p.m3u8?playlistType=standard&preferredVideoCodec=h264` — PROBABLE / file_name=131766698_240p.m3u8 / size=UNKNOWN / page_title=콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-26/84833542/84833542_240p_h264_331_W2C7MECf22SSSIcX_1796891135.mp4` — CONFIRMED / file_name=84833542_240p_h264_331_W2C7MECf22SSSIcX_1796891135.mp4 / size=141.20 KB (144,590 bytes) / page_title=콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-24/131766698/131766698_240p_h264_2456_YBuWQ9J45NbAs3st_1796891134.mp4` — CONFIRMED / file_name=131766698_240p_h264_2456_YBuWQ9J45NbAs3st_1796891134.mp4 / size=136.16 KB (139,426 bytes) / page_title=콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-24/131766698/131766698_240p_h264_2457_syhZ7moQUy0QOBLC_1796891136.mp4` — CONFIRMED / file_name=131766698_240p_h264_2457_syhZ7moQUy0QOBLC_1796891136.mp4 / size=129.94 KB (133,061 bytes) / page_title=콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_MANIFEST` `200` `https://media-hls.growcdnssedge.com/b-hls-26/84833542/84833542_240p.m3u8?playlistType=standard&preferredVideoCodec=h264` — PROBABLE / file_name=84833542_240p.m3u8 / size=UNKNOWN / page_title=콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_MANIFEST` `200` `https://media-hls.growcdnssedge.com/b-hls-24/131766698/131766698_240p.m3u8?playlistType=standard&preferredVideoCodec=h264` — PROBABLE / file_name=131766698_240p.m3u8 / size=UNKNOWN / page_title=콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-26/84833542/84833542_240p_h264_332_jpMt1n7FSjGybBwa_1796891137.mp4` — CONFIRMED / file_name=84833542_240p_h264_332_jpMt1n7FSjGybBwa_1796891137.mp4 / size=137.15 KB (140,439 bytes) / page_title=콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-24/131766698/131766698_240p_h264_2458_m4PkAp79zCteiSUz_1796891138.mp4` — CONFIRMED / file_name=131766698_240p_h264_2458_m4PkAp79zCteiSUz_1796891138.mp4 / size=141.83 KB (145,235 bytes) / page_title=콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_MANIFEST` `200` `https://media-hls.growcdnssedge.com/b-hls-26/84833542/84833542_240p.m3u8?playlistType=standard&preferredVideoCodec=h264` — PROBABLE / file_name=84833542_240p.m3u8 / size=UNKNOWN / page_title=콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_MANIFEST` `200` `https://media-hls.growcdnssedge.com/b-hls-24/131766698/131766698_240p.m3u8?playlistType=standard&preferredVideoCodec=h264` — PROBABLE / file_name=131766698_240p.m3u8 / size=UNKNOWN / page_title=콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-26/84833542/84833542_240p_h264_333_eYCzhiWCz1uYinfb_1796891139.mp4` — CONFIRMED / file_name=84833542_240p_h264_333_eYCzhiWCz1uYinfb_1796891139.mp4 / size=137.19 KB (140,478 bytes) / page_title=콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-24/131766698/131766698_240p_h264_2459_kguLAe6ERkGVekuC_1796891139.mp4` — CONFIRMED / file_name=131766698_240p_h264_2459_kguLAe6ERkGVekuC_1796891139.mp4 / size=142.58 KB (145,998 bytes) / page_title=콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_MANIFEST` `200` `https://media-hls.growcdnssedge.com/b-hls-26/84833542/84833542_240p.m3u8?playlistType=standard&preferredVideoCodec=h264` — PROBABLE / file_name=84833542_240p.m3u8 / size=UNKNOWN / page_title=콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_MANIFEST` `200` `https://media-hls.growcdnssedge.com/b-hls-24/131766698/131766698_240p.m3u8?playlistType=standard&preferredVideoCodec=h264` — PROBABLE / file_name=131766698_240p.m3u8 / size=UNKNOWN / page_title=콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-24/131766698/131766698_240p_h264_2460_hVo8fFSkkuZEVhY6_1796891141.mp4` — CONFIRMED / file_name=131766698_240p_h264_2460_hVo8fFSkkuZEVhY6_1796891141.mp4 / size=140.24 KB (143,609 bytes) / page_title=콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-26/84833542/84833542_240p_h264_334_oSea2pkbtCh6v4Ac_1796891141.mp4` — CONFIRMED / file_name=84833542_240p_h264_334_oSea2pkbtCh6v4Ac_1796891141.mp4 / size=144.01 KB (147,462 bytes) / page_title=콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-26/84833542/84833542_240p_h264_335_mgaNtqz0FU2Gce46_1796891142.mp4` — CONFIRMED / file_name=84833542_240p_h264_335_mgaNtqz0FU2Gce46_1796891142.mp4 / size=137.98 KB (141,292 bytes) / page_title=콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_MANIFEST` `200` `https://media-hls.growcdnssedge.com/b-hls-24/131766698/131766698_240p.m3u8?playlistType=standard&preferredVideoCodec=h264` — PROBABLE / file_name=131766698_240p.m3u8 / size=UNKNOWN / page_title=콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-24/131766698/131766698_240p_h264_2461_Bw5I8GSZYo5ACgDH_1796891143.mp4` — CONFIRMED / file_name=131766698_240p_h264_2461_Bw5I8GSZYo5ACgDH_1796891143.mp4 / size=147.31 KB (150,847 bytes) / page_title=콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_MANIFEST` `200` `https://media-hls.growcdnssedge.com/b-hls-26/84833542/84833542_240p.m3u8?playlistType=standard&preferredVideoCodec=h264` — PROBABLE / file_name=84833542_240p.m3u8 / size=UNKNOWN / page_title=콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-26/84833542/84833542_240p_h264_336_F8t2FXZPImvgvit2_1796891144.mp4` — CONFIRMED / file_name=84833542_240p_h264_336_F8t2FXZPImvgvit2_1796891144.mp4 / size=140.15 KB (143,511 bytes) / page_title=콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-172421268fd4c3a0
- `SCRIPT` `200` `blob:https://cokcok33.com/3dbfc43b-7e47-4869-98c3-85d08278c5d5` — PROBABLE / file_name=3dbfc43b-7e47-4869-98c3-85d08278c5d5 / size=341 B / page_title=France 작품들 - 콕콕티비 / page_site=cokcok33.com / source_host= / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-172421268fd4c3a0
- `SCRIPT` `200` `blob:https://cokcok33.com/f8a008e4-6513-441d-a597-ae0d3a0e9672` — PROBABLE / file_name=f8a008e4-6513-441d-a597-ae0d3a0e9672 / size=3.64 KB (3,732 bytes) / page_title=France 작품들 - 콕콕티비 / page_site=cokcok33.com / source_host= / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-172421268fd4c3a0
- `SCRIPT` `200` `blob:https://cokcok33.com/16c170af-777f-4a4d-a2ea-149aa258cd58` — PROBABLE / file_name=16c170af-777f-4a4d-a2ea-149aa258cd58 / size=3.64 KB (3,732 bytes) / page_title=France 작품들 - 콕콕티비 / page_site=cokcok33.com / source_host= / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_MANIFEST` `200` `https://edge-hls.growcdnssedge.com/hls/84833542/master/84833542_240p.m3u8` — PROBABLE / file_name=84833542_240p.m3u8 / size=UNKNOWN / page_title=France 작품들 - 콕콕티비 / page_site=cokcok33.com / source_host=edge-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_MANIFEST` `200` `https://edge-hls.growcdnssedge.com/hls/131766698/master/131766698_240p.m3u8` — PROBABLE / file_name=131766698_240p.m3u8 / size=UNKNOWN / page_title=France 작품들 - 콕콕티비 / page_site=cokcok33.com / source_host=edge-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_MANIFEST` `200` `https://media-hls.growcdnssedge.com/b-hls-26/84833542/84833542_240p.m3u8?playlistType=standard&preferredVideoCodec=h264` — PROBABLE / file_name=84833542_240p.m3u8 / size=UNKNOWN / page_title=France 작품들 - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_MANIFEST` `200` `https://media-hls.growcdnssedge.com/b-hls-24/131766698/131766698_240p.m3u8?playlistType=standard&preferredVideoCodec=h264` — PROBABLE / file_name=131766698_240p.m3u8 / size=UNKNOWN / page_title=France 작품들 - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-26/84833542/84833542_240p_h264_init_OzfEVEBrClygGkLr.mp4` — CONFIRMED / file_name=84833542_240p_h264_init_OzfEVEBrClygGkLr.mp4 / size=1.21 KB (1,238 bytes) / page_title=France 작품들 - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-24/131766698/131766698_240p_h264_init_80ydQYuWZyifmSsn.mp4` — CONFIRMED / file_name=131766698_240p_h264_init_80ydQYuWZyifmSsn.mp4 / size=1.21 KB (1,234 bytes) / page_title=France 작품들 - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-26/84833542/84833542_240p_h264_336_F8t2FXZPImvgvit2_1796891144.mp4` — CONFIRMED / file_name=84833542_240p_h264_336_F8t2FXZPImvgvit2_1796891144.mp4 / size=140.15 KB (143,511 bytes) / page_title=France 작품들 - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-24/131766698/131766698_240p_h264_2461_Bw5I8GSZYo5ACgDH_1796891143.mp4` — CONFIRMED / file_name=131766698_240p_h264_2461_Bw5I8GSZYo5ACgDH_1796891143.mp4 / size=147.31 KB (150,847 bytes) / page_title=France 작품들 - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-26/84833542/84833542_240p_h264_337_sRA1qwLCd5yefkor_1796891146.mp4` — CONFIRMED / file_name=84833542_240p_h264_337_sRA1qwLCd5yefkor_1796891146.mp4 / size=138.97 KB (142,302 bytes) / page_title=France 작품들 - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-24/131766698/131766698_240p_h264_2462_wJg6NLVyXUhUyeri_1796891145.mp4` — CONFIRMED / file_name=131766698_240p_h264_2462_wJg6NLVyXUhUyeri_1796891145.mp4 / size=135.22 KB (138,467 bytes) / page_title=France 작품들 - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-26/84833542/84833542_240p_h264_338_WjeYrNdFSl73mpoE_1796891148.mp4` — CONFIRMED / file_name=84833542_240p_h264_338_WjeYrNdFSl73mpoE_1796891148.mp4 / size=139.33 KB (142,673 bytes) / page_title=France 작품들 - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-24/131766698/131766698_240p_h264_2463_fgxz5xZ1Q9uxuDQn_1796891147.mp4` — CONFIRMED / file_name=131766698_240p_h264_2463_fgxz5xZ1Q9uxuDQn_1796891147.mp4 / size=137.19 KB (140,482 bytes) / page_title=France 작품들 - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_MANIFEST` `200` `https://media-hls.growcdnssedge.com/b-hls-26/84833542/84833542_240p.m3u8?playlistType=standard&preferredVideoCodec=h264` — PROBABLE / file_name=84833542_240p.m3u8 / size=UNKNOWN / page_title=France 작품들 - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_MANIFEST` `200` `https://media-hls.growcdnssedge.com/b-hls-24/131766698/131766698_240p.m3u8?playlistType=standard&preferredVideoCodec=h264` — PROBABLE / file_name=131766698_240p.m3u8 / size=UNKNOWN / page_title=France 작품들 - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-26/84833542/84833542_240p_h264_339_efXYdqzYoiwrpCDu_1796891150.mp4` — CONFIRMED / file_name=84833542_240p_h264_339_efXYdqzYoiwrpCDu_1796891150.mp4 / size=139.58 KB (142,926 bytes) / page_title=France 작품들 - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-24/131766698/131766698_240p_h264_2464_Yo4UG3384ZiQromY_1796891149.mp4` — CONFIRMED / file_name=131766698_240p_h264_2464_Yo4UG3384ZiQromY_1796891149.mp4 / size=141.69 KB (145,092 bytes) / page_title=France 작품들 - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_MANIFEST` `200` `https://media-hls.growcdnssedge.com/b-hls-26/84833542/84833542_240p.m3u8?playlistType=standard&preferredVideoCodec=h264` — PROBABLE / file_name=84833542_240p.m3u8 / size=UNKNOWN / page_title=France 작품들 - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_MANIFEST` `200` `https://media-hls.growcdnssedge.com/b-hls-24/131766698/131766698_240p.m3u8?playlistType=standard&preferredVideoCodec=h264` — PROBABLE / file_name=131766698_240p.m3u8 / size=UNKNOWN / page_title=France 작품들 - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-24/131766698/131766698_240p_h264_2465_vzkNPGuYN48PCQQ7_1796891151.mp4` — CONFIRMED / file_name=131766698_240p_h264_2465_vzkNPGuYN48PCQQ7_1796891151.mp4 / size=133.92 KB (137,132 bytes) / page_title=France 작품들 - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-26/84833542/84833542_240p_h264_340_r6N4lPPlcd8BkNzu_1796891152.mp4` — CONFIRMED / file_name=84833542_240p_h264_340_r6N4lPPlcd8BkNzu_1796891152.mp4 / size=141.88 KB (145,281 bytes) / page_title=France 작품들 - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_MANIFEST` `200` `https://media-hls.growcdnssedge.com/b-hls-24/131766698/131766698_240p.m3u8?playlistType=standard&preferredVideoCodec=h264` — PROBABLE / file_name=131766698_240p.m3u8 / size=UNKNOWN / page_title=France 작품들 - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_MANIFEST` `200` `https://media-hls.growcdnssedge.com/b-hls-26/84833542/84833542_240p.m3u8?playlistType=standard&preferredVideoCodec=h264` — PROBABLE / file_name=84833542_240p.m3u8 / size=UNKNOWN / page_title=France 작품들 - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-26/84833542/84833542_240p_h264_341_T3XgMORbGLwxReSW_1796891154.mp4` — CONFIRMED / file_name=84833542_240p_h264_341_T3XgMORbGLwxReSW_1796891154.mp4 / size=134.04 KB (137,256 bytes) / page_title=France 작품들 - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-24/131766698/131766698_240p_h264_2466_BSKvhmU7z7M0H5nC_1796891153.mp4` — CONFIRMED / file_name=131766698_240p_h264_2466_BSKvhmU7z7M0H5nC_1796891153.mp4 / size=144.17 KB (147,632 bytes) / page_title=France 작품들 - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_MANIFEST` `200` `https://media-hls.growcdnssedge.com/b-hls-26/84833542/84833542_240p.m3u8?playlistType=standard&preferredVideoCodec=h264` — PROBABLE / file_name=84833542_240p.m3u8 / size=UNKNOWN / page_title=France 작품들 - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_MANIFEST` `200` `https://media-hls.growcdnssedge.com/b-hls-24/131766698/131766698_240p.m3u8?playlistType=standard&preferredVideoCodec=h264` — PROBABLE / file_name=131766698_240p.m3u8 / size=UNKNOWN / page_title=France 작품들 - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-24/131766698/131766698_240p_h264_2467_o7HRnAguAbmtuDrF_1796891155.mp4` — CONFIRMED / file_name=131766698_240p_h264_2467_o7HRnAguAbmtuDrF_1796891155.mp4 / size=139.38 KB (142,730 bytes) / page_title=France 작품들 - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-26/84833542/84833542_240p_h264_342_adZMuoD5NwRCP1bC_1796891156.mp4` — CONFIRMED / file_name=84833542_240p_h264_342_adZMuoD5NwRCP1bC_1796891156.mp4 / size=143.53 KB (146,970 bytes) / page_title=France 작품들 - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-172421268fd4c3a0
- `SCRIPT` `200` `blob:https://cokcok33.com/22f29c50-7fed-4419-95d4-1cc8c4a5ac7b` — PROBABLE / file_name=22f29c50-7fed-4419-95d4-1cc8c4a5ac7b / size=341 B / page_title=데드 서퍼 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host= / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-172421268fd4c3a0
- `SCRIPT` `200` `blob:https://cokcok33.com/29e005da-61d7-4147-bc4e-f3c99ce391e7` — PROBABLE / file_name=29e005da-61d7-4147-bc4e-f3c99ce391e7 / size=3.64 KB (3,732 bytes) / page_title=데드 서퍼 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host= / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-172421268fd4c3a0
- `SCRIPT` `200` `blob:https://cokcok33.com/c2846193-d51c-4b96-9b33-8d46d874ef49` — PROBABLE / file_name=c2846193-d51c-4b96-9b33-8d46d874ef49 / size=3.64 KB (3,732 bytes) / page_title=데드 서퍼 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host= / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_MANIFEST` `200` `https://edge-hls.growcdnssedge.com/hls/84833542/master/84833542_240p.m3u8` — PROBABLE / file_name=84833542_240p.m3u8 / size=UNKNOWN / page_title=데드 서퍼 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=edge-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_MANIFEST` `200` `https://edge-hls.growcdnssedge.com/hls/131766698/master/131766698_240p.m3u8` — PROBABLE / file_name=131766698_240p.m3u8 / size=UNKNOWN / page_title=데드 서퍼 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=edge-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_MANIFEST` `200` `https://media-hls.growcdnssedge.com/b-hls-26/84833542/84833542_240p.m3u8?playlistType=standard&preferredVideoCodec=h264` — PROBABLE / file_name=84833542_240p.m3u8 / size=UNKNOWN / page_title=데드 서퍼 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_MANIFEST` `200` `https://media-hls.growcdnssedge.com/b-hls-24/131766698/131766698_240p.m3u8?playlistType=standard&preferredVideoCodec=h264` — PROBABLE / file_name=131766698_240p.m3u8 / size=UNKNOWN / page_title=데드 서퍼 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-26/84833542/84833542_240p_h264_init_OzfEVEBrClygGkLr.mp4` — CONFIRMED / file_name=84833542_240p_h264_init_OzfEVEBrClygGkLr.mp4 / size=1.21 KB (1,238 bytes) / page_title=데드 서퍼 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-26/84833542/84833542_240p_h264_342_adZMuoD5NwRCP1bC_1796891156.mp4` — CONFIRMED / file_name=84833542_240p_h264_342_adZMuoD5NwRCP1bC_1796891156.mp4 / size=143.53 KB (146,970 bytes) / page_title=데드 서퍼 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-26/84833542/84833542_240p_h264_343_AM2gh7rIlARuBch9_1796891158.mp4` — CONFIRMED / file_name=84833542_240p_h264_343_AM2gh7rIlARuBch9_1796891158.mp4 / size=140.38 KB (143,750 bytes) / page_title=데드 서퍼 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-26/84833542/84833542_240p_h264_344_tVwUB0QhyKtqwCoq_1796891160.mp4` — CONFIRMED / file_name=84833542_240p_h264_344_tVwUB0QhyKtqwCoq_1796891160.mp4 / size=140.15 KB (143,511 bytes) / page_title=데드 서퍼 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-24/131766698/131766698_240p_h264_init_80ydQYuWZyifmSsn.mp4` — CONFIRMED / file_name=131766698_240p_h264_init_80ydQYuWZyifmSsn.mp4 / size=1.21 KB (1,234 bytes) / page_title=데드 서퍼 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-24/131766698/131766698_240p_h264_2467_o7HRnAguAbmtuDrF_1796891155.mp4` — CONFIRMED / file_name=131766698_240p_h264_2467_o7HRnAguAbmtuDrF_1796891155.mp4 / size=139.38 KB (142,730 bytes) / page_title=데드 서퍼 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-24/131766698/131766698_240p_h264_2468_o8GfUMyJ9fUyO9ou_1796891157.mp4` — CONFIRMED / file_name=131766698_240p_h264_2468_o8GfUMyJ9fUyO9ou_1796891157.mp4 / size=138.36 KB (141,684 bytes) / page_title=데드 서퍼 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-24/131766698/131766698_240p_h264_2469_V1OLZPWX6nMIoHZH_1796891159.mp4` — CONFIRMED / file_name=131766698_240p_h264_2469_V1OLZPWX6nMIoHZH_1796891159.mp4 / size=140.98 KB (144,359 bytes) / page_title=데드 서퍼 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_MANIFEST` `200` `https://media-hls.growcdnssedge.com/b-hls-24/131766698/131766698_240p.m3u8?playlistType=standard&preferredVideoCodec=h264` — PROBABLE / file_name=131766698_240p.m3u8 / size=UNKNOWN / page_title=데드 서퍼 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_MANIFEST` `200` `https://media-hls.growcdnssedge.com/b-hls-26/84833542/84833542_240p.m3u8?playlistType=standard&preferredVideoCodec=h264` — PROBABLE / file_name=84833542_240p.m3u8 / size=UNKNOWN / page_title=데드 서퍼 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_DATA` `206` `https://cdn1.cokcok.vip/assets/videos/btyomp8219.mp4` — CONFIRMED / file_name=btyomp8219.mp4 / size=14.68 MB (15,397,553 bytes) / page_title=데드 서퍼 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=cdn1.cokcok.vip / player_context_duration=89:03 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=STRONG_DIRECT_CANDIDATE / player=player-51e0d3892a031c60
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-24/131766698/131766698_240p_h264_2470_XXFGgaAur0qIYP0e_1796891161.mp4` — CONFIRMED / file_name=131766698_240p_h264_2470_XXFGgaAur0qIYP0e_1796891161.mp4 / size=139.47 KB (142,822 bytes) / page_title=데드 서퍼 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-26/84833542/84833542_240p_h264_345_XYGLg5YP0ivCJcfQ_1796891162.mp4` — CONFIRMED / file_name=84833542_240p_h264_345_XYGLg5YP0ivCJcfQ_1796891162.mp4 / size=138.49 KB (141,815 bytes) / page_title=데드 서퍼 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_MANIFEST` `200` `https://media-hls.growcdnssedge.com/b-hls-26/84833542/84833542_240p.m3u8?playlistType=standard&preferredVideoCodec=h264` — PROBABLE / file_name=84833542_240p.m3u8 / size=UNKNOWN / page_title=데드 서퍼 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_MANIFEST` `200` `https://media-hls.growcdnssedge.com/b-hls-24/131766698/131766698_240p.m3u8?playlistType=standard&preferredVideoCodec=h264` — PROBABLE / file_name=131766698_240p.m3u8 / size=UNKNOWN / page_title=데드 서퍼 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-26/84833542/84833542_240p_h264_346_RFS1QoT3iMEWGfLI_1796891164.mp4` — CONFIRMED / file_name=84833542_240p_h264_346_RFS1QoT3iMEWGfLI_1796891164.mp4 / size=142.12 KB (145,527 bytes) / page_title=데드 서퍼 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-24/131766698/131766698_240p_h264_2471_SbxLX2WLul4cLHRx_1796891163.mp4` — CONFIRMED / file_name=131766698_240p_h264_2471_SbxLX2WLul4cLHRx_1796891163.mp4 / size=135.33 KB (138,577 bytes) / page_title=데드 서퍼 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_DATA` `206` `https://cdn1.cokcok.vip/assets/videos/btyomp8219.mp4` — CONFIRMED / file_name=btyomp8219.mp4 / size=14.68 MB (15,397,553 bytes) / page_title=데드 서퍼 / page_site=cokcok.stream / source_host=cdn1.cokcok.vip / player_context_duration=89:03 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=STRONG_DIRECT_CANDIDATE / player=player-816cb803d8b7115a
- `MEDIA_MANIFEST` `200` `https://media-hls.growcdnssedge.com/b-hls-26/84833542/84833542_240p.m3u8?playlistType=standard&preferredVideoCodec=h264` — PROBABLE / file_name=84833542_240p.m3u8 / size=UNKNOWN / page_title=데드 서퍼 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_MANIFEST` `200` `https://media-hls.growcdnssedge.com/b-hls-24/131766698/131766698_240p.m3u8?playlistType=standard&preferredVideoCodec=h264` — PROBABLE / file_name=131766698_240p.m3u8 / size=UNKNOWN / page_title=데드 서퍼 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-26/84833542/84833542_240p_h264_347_07EOW4Nkq1nHpncR_1796891166.mp4` — CONFIRMED / file_name=84833542_240p_h264_347_07EOW4Nkq1nHpncR_1796891166.mp4 / size=141.54 KB (144,942 bytes) / page_title=데드 서퍼 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-24/131766698/131766698_240p_h264_2472_ZG1sPnLyiSGbzfBE_1796891165.mp4` — CONFIRMED / file_name=131766698_240p_h264_2472_ZG1sPnLyiSGbzfBE_1796891165.mp4 / size=139.93 KB (143,291 bytes) / page_title=데드 서퍼 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-172421268fd4c3a0
- `MEDIA_MANIFEST` `200` `https://pangcdn6.xyz/e0577660-0cb5-440b-951e-973c0ad87281/playlist.txt` — PROBABLE / file_name=playlist.txt / size=UNKNOWN / page_title=데드 서퍼 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=pangcdn6.xyz / player_context_duration=89:03 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-51e0d3892a031c60
- `MEDIA_MANIFEST` `200` `https://pangcdn6.xyz/e0577660-0cb5-440b-951e-973c0ad87281/480p/video.txt` — PROBABLE / file_name=video.txt / size=UNKNOWN / page_title=데드 서퍼 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=pangcdn6.xyz / player_context_duration=89:03 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-51e0d3892a031c60
- `MEDIA_DATA` `200` `https://pangcdn6.xyz/e0577660-0cb5-440b-951e-973c0ad87281/480p/video0.bin` — CONFIRMED / file_name=video0.bin / size=88.86 KB (90,992 bytes) / page_title=데드 서퍼 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=pangcdn6.xyz / player_context_duration=89:03 / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-51e0d3892a031c60
- `MEDIA_DATA` `200` `https://pangcdn6.xyz/e0577660-0cb5-440b-951e-973c0ad87281/480p/video1.bin` — CONFIRMED / file_name=video1.bin / size=270.25 KB (276,736 bytes) / page_title=데드 서퍼 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=pangcdn6.xyz / player_context_duration=89:03 / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-51e0d3892a031c60

## Player

- `player-172421268fd4c3a0` frame=frame-000001 src=`blob:https://cokcok33.com/54682831-9d1b-4e65-bbc0-d18ceb193865` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-6fc2ba4e8ec9fc95` frame=frame-000001 src=`blob:https://cokcok33.com/aabbb60f-03d5-4569-b09b-7ce13e8e5335` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-0a14dd68f827078f` frame=frame-000001 src=`None` duration=None currentTime=0 role=UNKNOWN visibility=visible detected=[]
- `player-9756178b224867d6` frame=frame-000001 src=`None` duration=None currentTime=0 role=UNKNOWN visibility=visible detected=[]
- `player-51e0d3892a031c60` frame=frame-000002 src=`blob:https://cokcok.stream/eb402240-e7ed-42e9-84d7-a40202c84818` duration=5343.583333 currentTime=10.128812 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['Hls.js']
- `player-816cb803d8b7115a` frame=frame-000006 src=`blob:https://cokcok.stream/4d7c0bec-0ae5-4277-aa76-91975dea84fb` duration=5343.583333 currentTime=3405.13567 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['Hls.js']

## 팝업/새 페이지 관계

- 없음

## 패턴

- 반복 URL: 200
- 연속 번호 후보: 124
- MIME 종류: 14

## 수집 감사

- request=328 response=325
- request without response=3
- response without request=0
- request states={'FINISHED': 325, 'FAILED': 3}
- sequence gaps=0
- parse errors=0
- PlayerObserver hard errors=0
- navigation skips=0


## 분석 범위 및 완료 상태

- 전체 상태: **REVIEW_REQUIRED**
- 원본 JSONL: 9/9개 읽음
- 파싱 이벤트: 1,535개
- 원본 파일 용량: 3.38 MB (3,549,328 bytes)
- JSON 파싱 오류: 0개
- Sequence 누락/중복/공백: 0 / 0 / 0

### 분석 항목별 상태

- **COMPLETE** — 원본 JSONL 파일 읽기: {"files_found": 9, "files_read": 9, "events_parsed": 1535, "bytes_read_from_files": 3549328, "line_count_including_blank": 1535}
- **COMPLETE** — JSON 파싱: {"errors": 0}
- **COMPLETE** — 이벤트 순서/중복 검증: {"sequence_gaps": 0, "duplicate_sequence_values": 0, "events_without_sequence": 0}
- **PARTIAL** — 네트워크 요청·응답 상관관계: {"requests": 328, "responses": 325}
- **COMPLETE** — 플레이어 및 Manifest 분석: {"players": 6, "manifest_count": 50, "parsed_manifests": 50}
- **NOT_PERFORMED** — 실제 파일 바이트/무결성 검증: {"reason": "V19/V20 관찰 데이터에는 미디어 세그먼트 본문 및 완성 파일 바이트 검증이 포함되지 않음"}
- **NOT_PERFORMED** — 실제 다운로드 실행: {"reason": "분석 단계에서는 다운로드 실행 여부를 검증하지 않음"}

### 실제 영상/미디어 파일 정보

| 구분 | 파일명 | URL 경로 | 크기 | MIME | 코덱 | 해상도 | HTTP | 플레이어 | 후보 판정 | 실제 다운로드 테스트 |
|---|---|---|---:|---|---|---|---:|---|---|---|
| MEDIA_MANIFEST | 84833542_240p.m3u8 | /hls/84833542/master/84833542_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 131766698_240p.m3u8 | /hls/131766698/master/131766698_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 84833542_240p.m3u8 | /b-hls-26/84833542/84833542_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 131766698_240p.m3u8 | /b-hls-24/131766698/131766698_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 84833542_240p_h264_init_OzfEVEBrClygGkLr.mp4 | /b-hls-26/84833542/84833542_240p_h264_init_OzfEVEBrClygGkLr.mp4 | 1.21 KB (1,238 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 84833542_240p_h264_328_hBfW75oMig4sAm5F_1796891129.mp4 | /b-hls-26/84833542/84833542_240p_h264_328_hBfW75oMig4sAm5F_1796891129.mp4 | 143.83 KB (147,286 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 84833542_240p_h264_329_U9vYkcVSZ2Hdi2r7_1796891131.mp4 | /b-hls-26/84833542/84833542_240p_h264_329_U9vYkcVSZ2Hdi2r7_1796891131.mp4 | 133.64 KB (136,847 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 84833542_240p_h264_330_8dcYGg8x6lQt43To_1796891133.mp4 | /b-hls-26/84833542/84833542_240p_h264_330_8dcYGg8x6lQt43To_1796891133.mp4 | 143.04 KB (146,473 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 131766698_240p_h264_init_80ydQYuWZyifmSsn.mp4 | /b-hls-24/131766698/131766698_240p_h264_init_80ydQYuWZyifmSsn.mp4 | 1.21 KB (1,234 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 131766698_240p_h264_2453_mImEUEbK88JSRM6f_1796891128.mp4 | /b-hls-24/131766698/131766698_240p_h264_2453_mImEUEbK88JSRM6f_1796891128.mp4 | 141.96 KB (145,363 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 131766698_240p_h264_2454_C9Zca2HZVWwrQ1Yn_1796891130.mp4 | /b-hls-24/131766698/131766698_240p_h264_2454_C9Zca2HZVWwrQ1Yn_1796891130.mp4 | 137.42 KB (140,715 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 131766698_240p_h264_2455_DyE3R7z3rrk2GNZF_1796891132.mp4 | /b-hls-24/131766698/131766698_240p_h264_2455_DyE3R7z3rrk2GNZF_1796891132.mp4 | 142.41 KB (145,829 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 84833542_240p.m3u8 | /b-hls-26/84833542/84833542_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 131766698_240p.m3u8 | /b-hls-24/131766698/131766698_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 84833542_240p_h264_331_W2C7MECf22SSSIcX_1796891135.mp4 | /b-hls-26/84833542/84833542_240p_h264_331_W2C7MECf22SSSIcX_1796891135.mp4 | 141.20 KB (144,590 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 131766698_240p_h264_2456_YBuWQ9J45NbAs3st_1796891134.mp4 | /b-hls-24/131766698/131766698_240p_h264_2456_YBuWQ9J45NbAs3st_1796891134.mp4 | 136.16 KB (139,426 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 131766698_240p_h264_2457_syhZ7moQUy0QOBLC_1796891136.mp4 | /b-hls-24/131766698/131766698_240p_h264_2457_syhZ7moQUy0QOBLC_1796891136.mp4 | 129.94 KB (133,061 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 84833542_240p.m3u8 | /b-hls-26/84833542/84833542_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 131766698_240p.m3u8 | /b-hls-24/131766698/131766698_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 84833542_240p_h264_332_jpMt1n7FSjGybBwa_1796891137.mp4 | /b-hls-26/84833542/84833542_240p_h264_332_jpMt1n7FSjGybBwa_1796891137.mp4 | 137.15 KB (140,439 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 131766698_240p_h264_2458_m4PkAp79zCteiSUz_1796891138.mp4 | /b-hls-24/131766698/131766698_240p_h264_2458_m4PkAp79zCteiSUz_1796891138.mp4 | 141.83 KB (145,235 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 84833542_240p.m3u8 | /b-hls-26/84833542/84833542_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 131766698_240p.m3u8 | /b-hls-24/131766698/131766698_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 84833542_240p_h264_333_eYCzhiWCz1uYinfb_1796891139.mp4 | /b-hls-26/84833542/84833542_240p_h264_333_eYCzhiWCz1uYinfb_1796891139.mp4 | 137.19 KB (140,478 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 131766698_240p_h264_2459_kguLAe6ERkGVekuC_1796891139.mp4 | /b-hls-24/131766698/131766698_240p_h264_2459_kguLAe6ERkGVekuC_1796891139.mp4 | 142.58 KB (145,998 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 84833542_240p.m3u8 | /b-hls-26/84833542/84833542_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 131766698_240p.m3u8 | /b-hls-24/131766698/131766698_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 131766698_240p_h264_2460_hVo8fFSkkuZEVhY6_1796891141.mp4 | /b-hls-24/131766698/131766698_240p_h264_2460_hVo8fFSkkuZEVhY6_1796891141.mp4 | 140.24 KB (143,609 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 84833542_240p_h264_334_oSea2pkbtCh6v4Ac_1796891141.mp4 | /b-hls-26/84833542/84833542_240p_h264_334_oSea2pkbtCh6v4Ac_1796891141.mp4 | 144.01 KB (147,462 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 84833542_240p_h264_335_mgaNtqz0FU2Gce46_1796891142.mp4 | /b-hls-26/84833542/84833542_240p_h264_335_mgaNtqz0FU2Gce46_1796891142.mp4 | 137.98 KB (141,292 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 131766698_240p.m3u8 | /b-hls-24/131766698/131766698_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 131766698_240p_h264_2461_Bw5I8GSZYo5ACgDH_1796891143.mp4 | /b-hls-24/131766698/131766698_240p_h264_2461_Bw5I8GSZYo5ACgDH_1796891143.mp4 | 147.31 KB (150,847 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 84833542_240p.m3u8 | /b-hls-26/84833542/84833542_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 84833542_240p_h264_336_F8t2FXZPImvgvit2_1796891144.mp4 | /b-hls-26/84833542/84833542_240p_h264_336_F8t2FXZPImvgvit2_1796891144.mp4 | 140.15 KB (143,511 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 84833542_240p.m3u8 | /hls/84833542/master/84833542_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 131766698_240p.m3u8 | /hls/131766698/master/131766698_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 84833542_240p.m3u8 | /b-hls-26/84833542/84833542_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 131766698_240p.m3u8 | /b-hls-24/131766698/131766698_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 84833542_240p_h264_init_OzfEVEBrClygGkLr.mp4 | /b-hls-26/84833542/84833542_240p_h264_init_OzfEVEBrClygGkLr.mp4 | 1.21 KB (1,238 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 131766698_240p_h264_init_80ydQYuWZyifmSsn.mp4 | /b-hls-24/131766698/131766698_240p_h264_init_80ydQYuWZyifmSsn.mp4 | 1.21 KB (1,234 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 84833542_240p_h264_336_F8t2FXZPImvgvit2_1796891144.mp4 | /b-hls-26/84833542/84833542_240p_h264_336_F8t2FXZPImvgvit2_1796891144.mp4 | 140.15 KB (143,511 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 131766698_240p_h264_2461_Bw5I8GSZYo5ACgDH_1796891143.mp4 | /b-hls-24/131766698/131766698_240p_h264_2461_Bw5I8GSZYo5ACgDH_1796891143.mp4 | 147.31 KB (150,847 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 84833542_240p_h264_337_sRA1qwLCd5yefkor_1796891146.mp4 | /b-hls-26/84833542/84833542_240p_h264_337_sRA1qwLCd5yefkor_1796891146.mp4 | 138.97 KB (142,302 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 131766698_240p_h264_2462_wJg6NLVyXUhUyeri_1796891145.mp4 | /b-hls-24/131766698/131766698_240p_h264_2462_wJg6NLVyXUhUyeri_1796891145.mp4 | 135.22 KB (138,467 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 84833542_240p_h264_338_WjeYrNdFSl73mpoE_1796891148.mp4 | /b-hls-26/84833542/84833542_240p_h264_338_WjeYrNdFSl73mpoE_1796891148.mp4 | 139.33 KB (142,673 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 131766698_240p_h264_2463_fgxz5xZ1Q9uxuDQn_1796891147.mp4 | /b-hls-24/131766698/131766698_240p_h264_2463_fgxz5xZ1Q9uxuDQn_1796891147.mp4 | 137.19 KB (140,482 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 84833542_240p.m3u8 | /b-hls-26/84833542/84833542_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 131766698_240p.m3u8 | /b-hls-24/131766698/131766698_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 84833542_240p_h264_339_efXYdqzYoiwrpCDu_1796891150.mp4 | /b-hls-26/84833542/84833542_240p_h264_339_efXYdqzYoiwrpCDu_1796891150.mp4 | 139.58 KB (142,926 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 131766698_240p_h264_2464_Yo4UG3384ZiQromY_1796891149.mp4 | /b-hls-24/131766698/131766698_240p_h264_2464_Yo4UG3384ZiQromY_1796891149.mp4 | 141.69 KB (145,092 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 84833542_240p.m3u8 | /b-hls-26/84833542/84833542_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 131766698_240p.m3u8 | /b-hls-24/131766698/131766698_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 131766698_240p_h264_2465_vzkNPGuYN48PCQQ7_1796891151.mp4 | /b-hls-24/131766698/131766698_240p_h264_2465_vzkNPGuYN48PCQQ7_1796891151.mp4 | 133.92 KB (137,132 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 84833542_240p_h264_340_r6N4lPPlcd8BkNzu_1796891152.mp4 | /b-hls-26/84833542/84833542_240p_h264_340_r6N4lPPlcd8BkNzu_1796891152.mp4 | 141.88 KB (145,281 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 131766698_240p.m3u8 | /b-hls-24/131766698/131766698_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 84833542_240p.m3u8 | /b-hls-26/84833542/84833542_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 84833542_240p_h264_341_T3XgMORbGLwxReSW_1796891154.mp4 | /b-hls-26/84833542/84833542_240p_h264_341_T3XgMORbGLwxReSW_1796891154.mp4 | 134.04 KB (137,256 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 131766698_240p_h264_2466_BSKvhmU7z7M0H5nC_1796891153.mp4 | /b-hls-24/131766698/131766698_240p_h264_2466_BSKvhmU7z7M0H5nC_1796891153.mp4 | 144.17 KB (147,632 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 84833542_240p.m3u8 | /b-hls-26/84833542/84833542_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 131766698_240p.m3u8 | /b-hls-24/131766698/131766698_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 131766698_240p_h264_2467_o7HRnAguAbmtuDrF_1796891155.mp4 | /b-hls-24/131766698/131766698_240p_h264_2467_o7HRnAguAbmtuDrF_1796891155.mp4 | 139.38 KB (142,730 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 84833542_240p_h264_342_adZMuoD5NwRCP1bC_1796891156.mp4 | /b-hls-26/84833542/84833542_240p_h264_342_adZMuoD5NwRCP1bC_1796891156.mp4 | 143.53 KB (146,970 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 84833542_240p.m3u8 | /hls/84833542/master/84833542_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 131766698_240p.m3u8 | /hls/131766698/master/131766698_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 84833542_240p.m3u8 | /b-hls-26/84833542/84833542_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 131766698_240p.m3u8 | /b-hls-24/131766698/131766698_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 84833542_240p_h264_init_OzfEVEBrClygGkLr.mp4 | /b-hls-26/84833542/84833542_240p_h264_init_OzfEVEBrClygGkLr.mp4 | 1.21 KB (1,238 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 84833542_240p_h264_342_adZMuoD5NwRCP1bC_1796891156.mp4 | /b-hls-26/84833542/84833542_240p_h264_342_adZMuoD5NwRCP1bC_1796891156.mp4 | 143.53 KB (146,970 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 84833542_240p_h264_343_AM2gh7rIlARuBch9_1796891158.mp4 | /b-hls-26/84833542/84833542_240p_h264_343_AM2gh7rIlARuBch9_1796891158.mp4 | 140.38 KB (143,750 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 84833542_240p_h264_344_tVwUB0QhyKtqwCoq_1796891160.mp4 | /b-hls-26/84833542/84833542_240p_h264_344_tVwUB0QhyKtqwCoq_1796891160.mp4 | 140.15 KB (143,511 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 131766698_240p_h264_init_80ydQYuWZyifmSsn.mp4 | /b-hls-24/131766698/131766698_240p_h264_init_80ydQYuWZyifmSsn.mp4 | 1.21 KB (1,234 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 131766698_240p_h264_2467_o7HRnAguAbmtuDrF_1796891155.mp4 | /b-hls-24/131766698/131766698_240p_h264_2467_o7HRnAguAbmtuDrF_1796891155.mp4 | 139.38 KB (142,730 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 131766698_240p_h264_2468_o8GfUMyJ9fUyO9ou_1796891157.mp4 | /b-hls-24/131766698/131766698_240p_h264_2468_o8GfUMyJ9fUyO9ou_1796891157.mp4 | 138.36 KB (141,684 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 131766698_240p_h264_2469_V1OLZPWX6nMIoHZH_1796891159.mp4 | /b-hls-24/131766698/131766698_240p_h264_2469_V1OLZPWX6nMIoHZH_1796891159.mp4 | 140.98 KB (144,359 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 131766698_240p.m3u8 | /b-hls-24/131766698/131766698_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 84833542_240p.m3u8 | /b-hls-26/84833542/84833542_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | btyomp8219.mp4 | /assets/videos/btyomp8219.mp4 | 14.68 MB (15,397,553 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 206 | player-51e0d3892a031c60 | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 131766698_240p_h264_2470_XXFGgaAur0qIYP0e_1796891161.mp4 | /b-hls-24/131766698/131766698_240p_h264_2470_XXFGgaAur0qIYP0e_1796891161.mp4 | 139.47 KB (142,822 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 84833542_240p_h264_345_XYGLg5YP0ivCJcfQ_1796891162.mp4 | /b-hls-26/84833542/84833542_240p_h264_345_XYGLg5YP0ivCJcfQ_1796891162.mp4 | 138.49 KB (141,815 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 84833542_240p.m3u8 | /b-hls-26/84833542/84833542_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 131766698_240p.m3u8 | /b-hls-24/131766698/131766698_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 84833542_240p_h264_346_RFS1QoT3iMEWGfLI_1796891164.mp4 | /b-hls-26/84833542/84833542_240p_h264_346_RFS1QoT3iMEWGfLI_1796891164.mp4 | 142.12 KB (145,527 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 131766698_240p_h264_2471_SbxLX2WLul4cLHRx_1796891163.mp4 | /b-hls-24/131766698/131766698_240p_h264_2471_SbxLX2WLul4cLHRx_1796891163.mp4 | 135.33 KB (138,577 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | btyomp8219.mp4 | /assets/videos/btyomp8219.mp4 | 14.68 MB (15,397,553 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 206 | player-816cb803d8b7115a | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 84833542_240p.m3u8 | /b-hls-26/84833542/84833542_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 131766698_240p.m3u8 | /b-hls-24/131766698/131766698_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 84833542_240p_h264_347_07EOW4Nkq1nHpncR_1796891166.mp4 | /b-hls-26/84833542/84833542_240p_h264_347_07EOW4Nkq1nHpncR_1796891166.mp4 | 141.54 KB (144,942 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 131766698_240p_h264_2472_ZG1sPnLyiSGbzfBE_1796891165.mp4 | /b-hls-24/131766698/131766698_240p_h264_2472_ZG1sPnLyiSGbzfBE_1796891165.mp4 | 139.93 KB (143,291 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | playlist.txt | /e0577660-0cb5-440b-951e-973c0ad87281/playlist.txt | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-51e0d3892a031c60 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | video.txt | /e0577660-0cb5-440b-951e-973c0ad87281/480p/video.txt | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-51e0d3892a031c60 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | video0.bin | /e0577660-0cb5-440b-951e-973c0ad87281/480p/video0.bin | 88.86 KB (90,992 bytes) | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-51e0d3892a031c60 | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | video1.bin | /e0577660-0cb5-440b-951e-973c0ad87281/480p/video1.bin | 270.25 KB (276,736 bytes) | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-51e0d3892a031c60 | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | video2.bin | /e0577660-0cb5-440b-951e-973c0ad87281/480p/video2.bin | 354.34 KB (362,840 bytes) | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-51e0d3892a031c60 | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | video3.bin | /e0577660-0cb5-440b-951e-973c0ad87281/480p/video3.bin | 549.68 KB (562,872 bytes) | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-51e0d3892a031c60 | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 84833542_240p.m3u8 | /b-hls-26/84833542/84833542_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 131766698_240p.m3u8 | /b-hls-24/131766698/131766698_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 131766698_240p_h264_2473_I9CtTecnD6UCjm5e_1796891167.mp4 | /b-hls-24/131766698/131766698_240p_h264_2473_I9CtTecnD6UCjm5e_1796891167.mp4 | 142.30 KB (145,716 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 84833542_240p_h264_348_BrKnkdUK3bkp7V7h_1796891168.mp4 | /b-hls-26/84833542/84833542_240p_h264_348_BrKnkdUK3bkp7V7h_1796891168.mp4 | 138.65 KB (141,973 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 84833542_240p.m3u8 | /b-hls-26/84833542/84833542_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 131766698_240p.m3u8 | /b-hls-24/131766698/131766698_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | playlist.txt | /e0577660-0cb5-440b-951e-973c0ad87281/playlist.txt | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-816cb803d8b7115a | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 131766698_240p_h264_2474_g8xaWf8XCllV13BB_1796891169.mp4 | /b-hls-24/131766698/131766698_240p_h264_2474_g8xaWf8XCllV13BB_1796891169.mp4 | 139.95 KB (143,309 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 84833542_240p_h264_349_1EZpqaLK0GgU5EqD_1796891170.mp4 | /b-hls-26/84833542/84833542_240p_h264_349_1EZpqaLK0GgU5EqD_1796891170.mp4 | 141.12 KB (144,506 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 131766698_240p_h264_2475_BsVqOV4BtHBS9Jru_1796891171.mp4 | /b-hls-24/131766698/131766698_240p_h264_2475_BsVqOV4BtHBS9Jru_1796891171.mp4 | 137.62 KB (140,918 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | video.txt | /e0577660-0cb5-440b-951e-973c0ad87281/480p/video.txt | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-816cb803d8b7115a | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | video0.bin | /e0577660-0cb5-440b-951e-973c0ad87281/480p/video0.bin | 88.86 KB (90,992 bytes) | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-816cb803d8b7115a | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | video1.bin | /e0577660-0cb5-440b-951e-973c0ad87281/480p/video1.bin | 270.25 KB (276,736 bytes) | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-816cb803d8b7115a | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | video2.bin | /e0577660-0cb5-440b-951e-973c0ad87281/480p/video2.bin | 354.34 KB (362,840 bytes) | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-816cb803d8b7115a | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | video3.bin | /e0577660-0cb5-440b-951e-973c0ad87281/480p/video3.bin | 549.68 KB (562,872 bytes) | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-816cb803d8b7115a | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | video6.bin | /e0577660-0cb5-440b-951e-973c0ad87281/480p/video6.bin | 142.84 KB (146,264 bytes) | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-51e0d3892a031c60 | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | video4.bin | /e0577660-0cb5-440b-951e-973c0ad87281/480p/video4.bin | 439.89 KB (450,448 bytes) | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-816cb803d8b7115a | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 131766698_240p.m3u8 | /b-hls-24/131766698/131766698_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 84833542_240p.m3u8 | /b-hls-26/84833542/84833542_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 131766698_240p_h264_2476_3gdc7ZIvJ52eli7r_1796891173.mp4 | /b-hls-24/131766698/131766698_240p_h264_2476_3gdc7ZIvJ52eli7r_1796891173.mp4 | 141.04 KB (144,421 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | video37.bin | /e0577660-0cb5-440b-951e-973c0ad87281/480p/video37.bin | 704.45 KB (721,356 bytes) | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-816cb803d8b7115a | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | video42.bin | /e0577660-0cb5-440b-951e-973c0ad87281/480p/video42.bin | 654.14 KB (669,844 bytes) | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-816cb803d8b7115a | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 84833542_240p_h264_350_JgGuSf3YfayYrha7_1796891172.mp4 | /b-hls-26/84833542/84833542_240p_h264_350_JgGuSf3YfayYrha7_1796891172.mp4 | 138.35 KB (141,673 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 131766698_240p.m3u8 | /b-hls-24/131766698/131766698_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 131766698_240p_h264_2477_6esPsON0akO5aWya_1796891175.mp4 | /b-hls-24/131766698/131766698_240p_h264_2477_6esPsON0akO5aWya_1796891175.mp4 | 135.10 KB (138,347 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 84833542_240p.m3u8 | /b-hls-26/84833542/84833542_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 84833542_240p_h264_351_jLXgdqOWUmlKp7QI_1796891174.mp4 | /b-hls-26/84833542/84833542_240p_h264_351_jLXgdqOWUmlKp7QI_1796891174.mp4 | 141.29 KB (144,678 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | video107.bin | /e0577660-0cb5-440b-951e-973c0ad87281/480p/video107.bin | 744.84 KB (762,716 bytes) | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-816cb803d8b7115a | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | video108.bin | /e0577660-0cb5-440b-951e-973c0ad87281/480p/video108.bin | 698.94 KB (715,716 bytes) | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-816cb803d8b7115a | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | video109.bin | /e0577660-0cb5-440b-951e-973c0ad87281/480p/video109.bin | 150.34 KB (153,947 bytes) | video/mp2t | UNKNOWN | UNKNOWN | 206 | player-816cb803d8b7115a | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | video110.bin | /e0577660-0cb5-440b-951e-973c0ad87281/480p/video110.bin | 731.80 KB (749,368 bytes) | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-816cb803d8b7115a | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | video111.bin | /e0577660-0cb5-440b-951e-973c0ad87281/480p/video111.bin | 580.16 KB (594,080 bytes) | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-816cb803d8b7115a | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 131766698_240p.m3u8 | /b-hls-24/131766698/131766698_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 131766698_240p_h264_2478_Ij3HbnooxRn1RPdM_1796891177.mp4 | /b-hls-24/131766698/131766698_240p_h264_2478_Ij3HbnooxRn1RPdM_1796891177.mp4 | 149.04 KB (152,615 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 84833542_240p.m3u8 | /b-hls-26/84833542/84833542_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 84833542_240p_h264_352_1HuqaVa1COkIPecy_1796891176.mp4 | /b-hls-26/84833542/84833542_240p_h264_352_1HuqaVa1COkIPecy_1796891176.mp4 | 138.17 KB (141,482 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-172421268fd4c3a0 | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | video312.bin | /e0577660-0cb5-440b-951e-973c0ad87281/480p/video312.bin | 593.01 KB (607,240 bytes) | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-816cb803d8b7115a | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | video313.bin | /e0577660-0cb5-440b-951e-973c0ad87281/480p/video313.bin | 585.30 KB (599,344 bytes) | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-816cb803d8b7115a | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | video315.bin | /e0577660-0cb5-440b-951e-973c0ad87281/480p/video315.bin | 680.58 KB (696,916 bytes) | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-816cb803d8b7115a | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | video316.bin | /e0577660-0cb5-440b-951e-973c0ad87281/480p/video316.bin | 658.37 KB (674,168 bytes) | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-816cb803d8b7115a | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | video642.bin | /e0577660-0cb5-440b-951e-973c0ad87281/480p/video642.bin | 742.27 KB (760,084 bytes) | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-816cb803d8b7115a | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | video643.bin | /e0577660-0cb5-440b-951e-973c0ad87281/480p/video643.bin | 546.38 KB (559,488 bytes) | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-816cb803d8b7115a | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | video645.bin | /e0577660-0cb5-440b-951e-973c0ad87281/480p/video645.bin | 429.03 KB (439,322 bytes) | video/mp2t | UNKNOWN | UNKNOWN | 206 | player-816cb803d8b7115a | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | video850.bin | /e0577660-0cb5-440b-951e-973c0ad87281/480p/video850.bin | 462.66 KB (473,760 bytes) | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-816cb803d8b7115a | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | video851.bin | /e0577660-0cb5-440b-951e-973c0ad87281/480p/video851.bin | 443.75 KB (454,396 bytes) | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-816cb803d8b7115a | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | video852.bin | /e0577660-0cb5-440b-951e-973c0ad87281/480p/video852.bin | 36.33 KB (37,199 bytes) | video/mp2t | UNKNOWN | UNKNOWN | 206 | player-816cb803d8b7115a | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | video853.bin | /e0577660-0cb5-440b-951e-973c0ad87281/480p/video853.bin | 573.73 KB (587,500 bytes) | video/mp2t | UNKNOWN | UNKNOWN | 200 | player-816cb803d8b7115a | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | video854.bin | /e0577660-0cb5-440b-951e-973c0ad87281/480p/video854.bin | 426.38 KB (436,613 bytes) | video/mp2t | UNKNOWN | UNKNOWN | 206 | player-816cb803d8b7115a | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |

### 오류 및 확인 필요 사항

- **MEDIUM / REQUEST_WITHOUT_RESPONSE**: 요청은 기록됐지만 응답이 연결되지 않음; 다음 확인: 실패 이벤트, 타임아웃, 탭 종료 및 수집 경계 이벤트 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조

### 추가 분석이 필요한 내용 및 다음에 필요한 데이터

#### 1. 우선순위 HIGH
- 현재 근거: Manifest가 수집/파싱됨
- 미확인/부족: Manifest 선언 리소스 2840개 중 미관측 2622개; 응답 MIME은 바이트 서명 검증이 아님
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
| `events_0001.jsonl` | READ | 7.87 KB (8,062 bytes) | 14 |
| `sites\cokcok.stream\play_ZTA1Nzc2NjAtMGNiNS00NDBiLTk1MWUtOTczYzBhZDg3Mjgx__3d125617ec\events_0001.jsonl` | READ | 385.49 KB (394,739 bytes) | 275 |
| `sites\cokcok33.com\country_france__71e431d1e3\events_0001.jsonl` | READ | 588.22 KB (602,336 bytes) | 311 |
| `sites\cokcok33.com\country_france__71e431d1e3\events_0002.jsonl` | READ | 67.06 KB (68,671 bytes) | 23 |
| `sites\cokcok33.com\root__9a7c761055\events_0001.jsonl` | READ | 563.24 KB (576,753 bytes) | 113 |
| `sites\cokcok33.com\root__9a7c761055\events_0002.jsonl` | READ | 351.29 KB (359,720 bytes) | 44 |
| `sites\cokcok33.com\root__e21351d666\events_0001.jsonl` | READ | 598.84 KB (613,214 bytes) | 335 |
| `sites\cokcok33.com\root__e21351d666\events_0002.jsonl` | READ | 599.76 KB (614,153 bytes) | 233 |
| `sites\cokcok33.com\root__e21351d666\events_0003.jsonl` | READ | 304.38 KB (311,680 bytes) | 187 |


## 자동 이슈 인덱스 (V29)

- 감지 이슈: 87개\n- 원본 JSONL 파일 인덱스: 9개\n- 이슈 상세: `analysis/issues/issues.jsonl`\n- 파일 지문: `analysis/issues/file_inventory.json`\n- 이슈는 조사 시작점을 제공하며, 원인 확정이나 원본 이벤트 대체 자료가 아닙니다.\n

## V23 실제 재생 영상 추적 및 다운로드 가능성 진단

실제 다운로드 및 파일 무결성 검증을 수행하지 않았다면 다운로드 성공으로 단정하지 않습니다.

- 확인된 외부 사이트: 2개\n- 탭(Page 객체): 2개\n- 고유 HTTP 페이지 URL: 2개\n- 브라우저 내부 페이지: 0개\n- 알려진 플레이어 placeholder: 0개 (본 영상 후보에서 제외)\n- 플레이어 연결 미디어 후보: 142개\n- `player_source_trace.json`에서 blank 자산 이후 같은 플레이어/프레임의 실제 미디어 요청을 확인하세요.\n\n### BLOB_SOURCE_UNRESOLVED — 콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트

- 유형/HTTP: `SCRIPT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: Blob URL은 브라우저 내부 참조이며 원본 네트워크 미디어 주소를 대신하지 않음
- 다음에 필요한 확인: 동일 페이지·프레임·재생 시간대의 HLS/DASH/MP4 요청과 연결; MediaSource/SourceBuffer 및 세그먼트 관계 확인

### BLOB_SOURCE_UNRESOLVED — 콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트

- 유형/HTTP: `SCRIPT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: Blob URL은 브라우저 내부 참조이며 원본 네트워크 미디어 주소를 대신하지 않음
- 다음에 필요한 확인: 동일 페이지·프레임·재생 시간대의 HLS/DASH/MP4 요청과 연결; MediaSource/SourceBuffer 및 세그먼트 관계 확인

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### BLOB_SOURCE_UNRESOLVED — France 작품들 - 콕콕티비

- 유형/HTTP: `SCRIPT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: Blob URL은 브라우저 내부 참조이며 원본 네트워크 미디어 주소를 대신하지 않음
- 다음에 필요한 확인: 동일 페이지·프레임·재생 시간대의 HLS/DASH/MP4 요청과 연결; MediaSource/SourceBuffer 및 세그먼트 관계 확인

### BLOB_SOURCE_UNRESOLVED — France 작품들 - 콕콕티비

- 유형/HTTP: `SCRIPT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: Blob URL은 브라우저 내부 참조이며 원본 네트워크 미디어 주소를 대신하지 않음
- 다음에 필요한 확인: 동일 페이지·프레임·재생 시간대의 HLS/DASH/MP4 요청과 연결; MediaSource/SourceBuffer 및 세그먼트 관계 확인

### BLOB_SOURCE_UNRESOLVED — France 작품들 - 콕콕티비

- 유형/HTTP: `SCRIPT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: Blob URL은 브라우저 내부 참조이며 원본 네트워크 미디어 주소를 대신하지 않음
- 다음에 필요한 확인: 동일 페이지·프레임·재생 시간대의 HLS/DASH/MP4 요청과 연결; MediaSource/SourceBuffer 및 세그먼트 관계 확인

### STREAM_CANDIDATE_VALIDATION_REQUIRED — France 작품들 - 콕콕티비

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — France 작품들 - 콕콕티비

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — France 작품들 - 콕콕티비

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — France 작품들 - 콕콕티비

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — France 작품들 - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — France 작품들 - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — France 작품들 - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — France 작품들 - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — France 작품들 - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — France 작품들 - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — France 작품들 - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — France 작품들 - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — France 작품들 - 콕콕티비

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — France 작품들 - 콕콕티비

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — France 작품들 - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — France 작품들 - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — France 작품들 - 콕콕티비

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — France 작품들 - 콕콕티비

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — France 작품들 - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — France 작품들 - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — France 작품들 - 콕콕티비

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — France 작품들 - 콕콕티비

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — France 작품들 - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — France 작품들 - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — France 작품들 - 콕콕티비

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — France 작품들 - 콕콕티비

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — France 작품들 - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — France 작품들 - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### BLOB_SOURCE_UNRESOLVED — 데드 서퍼 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `SCRIPT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: Blob URL은 브라우저 내부 참조이며 원본 네트워크 미디어 주소를 대신하지 않음
- 다음에 필요한 확인: 동일 페이지·프레임·재생 시간대의 HLS/DASH/MP4 요청과 연결; MediaSource/SourceBuffer 및 세그먼트 관계 확인

### BLOB_SOURCE_UNRESOLVED — 데드 서퍼 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `SCRIPT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: Blob URL은 브라우저 내부 참조이며 원본 네트워크 미디어 주소를 대신하지 않음
- 다음에 필요한 확인: 동일 페이지·프레임·재생 시간대의 HLS/DASH/MP4 요청과 연결; MediaSource/SourceBuffer 및 세그먼트 관계 확인

### BLOB_SOURCE_UNRESOLVED — 데드 서퍼 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `SCRIPT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: Blob URL은 브라우저 내부 참조이며 원본 네트워크 미디어 주소를 대신하지 않음
- 다음에 필요한 확인: 동일 페이지·프레임·재생 시간대의 HLS/DASH/MP4 요청과 연결; MediaSource/SourceBuffer 및 세그먼트 관계 확인

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 데드 서퍼 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 데드 서퍼 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 데드 서퍼 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 데드 서퍼 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 데드 서퍼 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 데드 서퍼 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 데드 서퍼 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 데드 서퍼 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 데드 서퍼 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 데드 서퍼 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 데드 서퍼 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 데드 서퍼 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 데드 서퍼 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 데드 서퍼 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 데드 서퍼 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `206`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 데드 서퍼 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 데드 서퍼 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 데드 서퍼 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 데드 서퍼 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 데드 서퍼 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 데드 서퍼 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 데드 서퍼

- 유형/HTTP: `MEDIA_DATA` / `206`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 데드 서퍼 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 데드 서퍼 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 데드 서퍼 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 데드 서퍼 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 데드 서퍼 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 데드 서퍼 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 데드 서퍼 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 데드 서퍼 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### BLOB_SOURCE_UNRESOLVED — 데드 서퍼 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `SCRIPT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: Blob URL은 브라우저 내부 참조이며 원본 네트워크 미디어 주소를 대신하지 않음
- 다음에 필요한 확인: 동일 페이지·프레임·재생 시간대의 HLS/DASH/MP4 요청과 연결; MediaSource/SourceBuffer 및 세그먼트 관계 확인

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 데드 서퍼 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 데드 서퍼 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 데드 서퍼 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 데드 서퍼 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 데드 서퍼 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 데드 서퍼 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 데드 서퍼 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 데드 서퍼 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 데드 서퍼

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 데드 서퍼 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 데드 서퍼 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 데드 서퍼 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 데드 서퍼

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 데드 서퍼

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 데드 서퍼

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### BLOB_SOURCE_UNRESOLVED — 데드 서퍼

- 유형/HTTP: `SCRIPT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: Blob URL은 브라우저 내부 참조이며 원본 네트워크 미디어 주소를 대신하지 않음
- 다음에 필요한 확인: 동일 페이지·프레임·재생 시간대의 HLS/DASH/MP4 요청과 연결; MediaSource/SourceBuffer 및 세그먼트 관계 확인

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 데드 서퍼

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 데드 서퍼

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 데드 서퍼 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 데드 서퍼

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 데드 서퍼 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 데드 서퍼 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 데드 서퍼 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 데드 서퍼

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 데드 서퍼

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 데드 서퍼 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 데드 서퍼 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 데드 서퍼 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 데드 서퍼 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 데드 서퍼 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 데드 서퍼

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 데드 서퍼

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 데드 서퍼

- 유형/HTTP: `MEDIA_DATA` / `206`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 데드 서퍼

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 데드 서퍼

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 데드 서퍼 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 데드 서퍼 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 데드 서퍼 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 데드 서퍼 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 데드 서퍼

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 데드 서퍼

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 데드 서퍼

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 데드 서퍼

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 데드 서퍼

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 데드 서퍼

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 데드 서퍼

- 유형/HTTP: `MEDIA_DATA` / `206`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 데드 서퍼

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 데드 서퍼

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 데드 서퍼

- 유형/HTTP: `MEDIA_DATA` / `206`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

## V23 썸네일 및 광고/탭 분석

- 썸네일/이미지/트랙 참조: 235개
- 플레이어 내부 광고/스킵/소스 전환 후보: 0개
- 탭/광고 흐름 이벤트: 1159개
- 주의: 이미지 요청 관측은 이미지 바이트 저장 완료를 뜻하지 않으며, VTT cue 및 sprite 좌표 파싱 여부는 개별 증거로 확인해야 합니다.
