# VideoInspector V3 분석 보고서

- 이벤트: 1015
- 사이트: 1
- 페이지/탭: 1
- 프레임: 6
- Player: 3
- 관측 리소스 인벤토리: 312
- 리소스 유형: {'SCRIPT': 51, 'MEDIA_MANIFEST': 34, 'MEDIA_DATA': 79, 'MEDIA_FILE': 1, 'TEXT_RESOURCE': 8, 'STYLE': 14, 'IMAGE': 101, 'FONT': 11, 'UNKNOWN': 4, 'API_OR_JSON': 9}
- 미디어 후보 요청: 123
- 응답 단독 미디어 후보: 0
- 실패 요청: 3
- 수집 품질: REVIEW
- Manifest 분석: {'manifest_count': 34, 'parsed_manifest_count': 34, 'player_linked_manifest_count': 32, 'media_mime_supported_resource_count': 139, 'non_media_resource_count': 0, 'byte_signature_verified_count': 0, 'note': 'V16 records browser-observed response metadata; it does not capture media segment bodies or claim byte-signature verification.'}
- 감사 경고: ['REQUESTS_WITHOUT_TERMINAL_EVENT']
- PlayerObserver hard errors: 0
- Navigation-skip events: 0

## 사이트

- `cokcok33.com`

## 미디어 요청 상위 후보

- `SCRIPT` `200` `blob:https://cokcok33.com/e09f4a11-1c83-4a13-8d2b-79bb4cb81983` — PROBABLE / file_name=e09f4a11-1c83-4a13-8d2b-79bb4cb81983 / size=3.64 KB (3,732 bytes) / page_title=콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트 / page_site=cokcok33.com / source_host= / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-e48e441bf1f971fc
- `SCRIPT` `200` `blob:https://cokcok33.com/b22918fe-c176-4f7a-9637-a287cf9a503f` — PROBABLE / file_name=b22918fe-c176-4f7a-9637-a287cf9a503f / size=3.64 KB (3,732 bytes) / page_title=콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트 / page_site=cokcok33.com / source_host= / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-e48e441bf1f971fc
- `MEDIA_MANIFEST` `200` `https://edge-hls.growcdnssedge.com/hls/79182041/master/79182041_240p.m3u8` — PROBABLE / file_name=79182041_240p.m3u8 / size=UNKNOWN / page_title=콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트 / page_site=cokcok33.com / source_host=edge-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-e48e441bf1f971fc
- `MEDIA_MANIFEST` `200` `https://edge-hls.growcdnssedge.com/hls/228410114/master/228410114_240p.m3u8` — PROBABLE / file_name=228410114_240p.m3u8 / size=UNKNOWN / page_title=콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트 / page_site=cokcok33.com / source_host=edge-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-e48e441bf1f971fc
- `MEDIA_MANIFEST` `200` `https://media-hls.growcdnssedge.com/b-hls-33/79182041/79182041_240p.m3u8?playlistType=standard&preferredVideoCodec=h264` — PROBABLE / file_name=79182041_240p.m3u8 / size=UNKNOWN / page_title=콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-e48e441bf1f971fc
- `MEDIA_MANIFEST` `200` `https://media-hls.growcdnssedge.com/b-hls-31/228410114/228410114_240p.m3u8?playlistType=standard&preferredVideoCodec=h264` — PROBABLE / file_name=228410114_240p.m3u8 / size=UNKNOWN / page_title=콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-e48e441bf1f971fc
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-31/228410114/228410114_240p_h264_init_vsH6M5HHI3ndFX4c.mp4` — CONFIRMED / file_name=228410114_240p_h264_init_vsH6M5HHI3ndFX4c.mp4 / size=1.21 KB (1,239 bytes) / page_title=콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-e48e441bf1f971fc
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-31/228410114/228410114_240p_h264_1687_0oZU5TmotemTbf1a_1796699058.mp4` — CONFIRMED / file_name=228410114_240p_h264_1687_0oZU5TmotemTbf1a_1796699058.mp4 / size=142.62 KB (146,047 bytes) / page_title=콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-e48e441bf1f971fc
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-31/228410114/228410114_240p_h264_1688_MWsZkgNlBSA1UuqZ_1796699060.mp4` — CONFIRMED / file_name=228410114_240p_h264_1688_MWsZkgNlBSA1UuqZ_1796699060.mp4 / size=141.95 KB (145,352 bytes) / page_title=콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-e48e441bf1f971fc
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-31/228410114/228410114_240p_h264_1689_kXihlPUor4kJiOf9_1796699062.mp4` — CONFIRMED / file_name=228410114_240p_h264_1689_kXihlPUor4kJiOf9_1796699062.mp4 / size=136.49 KB (139,764 bytes) / page_title=콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-e48e441bf1f971fc
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-33/79182041/79182041_240p_h264_init_S5XbwQtDsqdV1K4j.mp4` — CONFIRMED / file_name=79182041_240p_h264_init_S5XbwQtDsqdV1K4j.mp4 / size=1.21 KB (1,238 bytes) / page_title=콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-e48e441bf1f971fc
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-33/79182041/79182041_240p_h264_75_SYVW0FoBjtlURDWt_1796699059.mp4` — CONFIRMED / file_name=79182041_240p_h264_75_SYVW0FoBjtlURDWt_1796699059.mp4 / size=137.81 KB (141,117 bytes) / page_title=콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-e48e441bf1f971fc
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-33/79182041/79182041_240p_h264_76_c6pt8Qn90R0iWHwS_1796699061.mp4` — CONFIRMED / file_name=79182041_240p_h264_76_c6pt8Qn90R0iWHwS_1796699061.mp4 / size=145.05 KB (148,529 bytes) / page_title=콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-e48e441bf1f971fc
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-33/79182041/79182041_240p_h264_77_ZwwTytngXX9DUmsl_1796699063.mp4` — CONFIRMED / file_name=79182041_240p_h264_77_ZwwTytngXX9DUmsl_1796699063.mp4 / size=145.50 KB (148,990 bytes) / page_title=콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-e48e441bf1f971fc
- `MEDIA_MANIFEST` `200` `https://media-hls.growcdnssedge.com/b-hls-31/228410114/228410114_240p.m3u8?playlistType=standard&preferredVideoCodec=h264` — PROBABLE / file_name=228410114_240p.m3u8 / size=UNKNOWN / page_title=콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-e48e441bf1f971fc
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-31/228410114/228410114_240p_h264_1690_qxOYgcxS8ddvmzVT_1796699064.mp4` — CONFIRMED / file_name=228410114_240p_h264_1690_qxOYgcxS8ddvmzVT_1796699064.mp4 / size=144.48 KB (147,945 bytes) / page_title=콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-e48e441bf1f971fc
- `MEDIA_MANIFEST` `200` `https://media-hls.growcdnssedge.com/b-hls-33/79182041/79182041_240p.m3u8?playlistType=standard&preferredVideoCodec=h264` — PROBABLE / file_name=79182041_240p.m3u8 / size=UNKNOWN / page_title=콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-e48e441bf1f971fc
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-33/79182041/79182041_240p_h264_78_Wf4s3PG4RnvWI5sc_1796699065.mp4` — CONFIRMED / file_name=79182041_240p_h264_78_Wf4s3PG4RnvWI5sc_1796699065.mp4 / size=146.56 KB (150,075 bytes) / page_title=콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-e48e441bf1f971fc
- `MEDIA_MANIFEST` `200` `https://media-hls.growcdnssedge.com/b-hls-31/228410114/228410114_240p.m3u8?playlistType=standard&preferredVideoCodec=h264` — PROBABLE / file_name=228410114_240p.m3u8 / size=UNKNOWN / page_title=콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-e48e441bf1f971fc
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-31/228410114/228410114_240p_h264_1691_zekJubxppNjx0sTJ_1796699066.mp4` — CONFIRMED / file_name=228410114_240p_h264_1691_zekJubxppNjx0sTJ_1796699066.mp4 / size=137.36 KB (140,658 bytes) / page_title=콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-e48e441bf1f971fc
- `MEDIA_MANIFEST` `200` `https://media-hls.growcdnssedge.com/b-hls-33/79182041/79182041_240p.m3u8?playlistType=standard&preferredVideoCodec=h264` — PROBABLE / file_name=79182041_240p.m3u8 / size=UNKNOWN / page_title=콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-e48e441bf1f971fc
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-33/79182041/79182041_240p_h264_79_JNsx7vigRcX0Sh39_1796699067.mp4` — CONFIRMED / file_name=79182041_240p_h264_79_JNsx7vigRcX0Sh39_1796699067.mp4 / size=144.22 KB (147,685 bytes) / page_title=콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-e48e441bf1f971fc
- `MEDIA_MANIFEST` `200` `https://media-hls.growcdnssedge.com/b-hls-31/228410114/228410114_240p.m3u8?playlistType=standard&preferredVideoCodec=h264` — PROBABLE / file_name=228410114_240p.m3u8 / size=UNKNOWN / page_title=콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-e48e441bf1f971fc
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-31/228410114/228410114_240p_h264_1692_5dWz13XFeMH9P3IE_1796699068.mp4` — CONFIRMED / file_name=228410114_240p_h264_1692_5dWz13XFeMH9P3IE_1796699068.mp4 / size=138.22 KB (141,535 bytes) / page_title=콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-e48e441bf1f971fc
- `MEDIA_MANIFEST` `200` `https://media-hls.growcdnssedge.com/b-hls-33/79182041/79182041_240p.m3u8?playlistType=standard&preferredVideoCodec=h264` — PROBABLE / file_name=79182041_240p.m3u8 / size=UNKNOWN / page_title=콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-e48e441bf1f971fc
- `MEDIA_FILE` `None` `https://media-hls.growcdnssedge.com/b-hls-33/79182041/79182041_240p_h264_80_Ml3ZAh6xiJBHUOh6_1796699069.mp4` — INFERRED / file_name=79182041_240p_h264_80_Ml3ZAh6xiJBHUOh6_1796699069.mp4 / size=UNKNOWN / page_title=콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-e48e441bf1f971fc
- `SCRIPT` `200` `blob:https://cokcok33.com/a4bcdc8c-edbc-4c31-a1f2-23a911852177` — PROBABLE / file_name=a4bcdc8c-edbc-4c31-a1f2-23a911852177 / size=341 B / page_title=한국영화 다시보기 - 콕콕티비 / page_site=cokcok33.com / source_host= / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-e48e441bf1f971fc
- `SCRIPT` `200` `blob:https://cokcok33.com/08eb7a95-6d3e-4436-9873-5257f63371c6` — PROBABLE / file_name=08eb7a95-6d3e-4436-9873-5257f63371c6 / size=3.64 KB (3,732 bytes) / page_title=한국영화 다시보기 - 콕콕티비 / page_site=cokcok33.com / source_host= / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-e48e441bf1f971fc
- `SCRIPT` `200` `blob:https://cokcok33.com/f13c6f77-3585-4d88-9213-32234037e1f6` — PROBABLE / file_name=f13c6f77-3585-4d88-9213-32234037e1f6 / size=3.64 KB (3,732 bytes) / page_title=한국영화 다시보기 - 콕콕티비 / page_site=cokcok33.com / source_host= / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-e48e441bf1f971fc
- `MEDIA_MANIFEST` `200` `https://edge-hls.growcdnssedge.com/hls/79182041/master/79182041_240p.m3u8` — PROBABLE / file_name=79182041_240p.m3u8 / size=UNKNOWN / page_title=한국영화 다시보기 - 콕콕티비 / page_site=cokcok33.com / source_host=edge-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-e48e441bf1f971fc
- `MEDIA_MANIFEST` `200` `https://edge-hls.growcdnssedge.com/hls/228410114/master/228410114_240p.m3u8` — PROBABLE / file_name=228410114_240p.m3u8 / size=UNKNOWN / page_title=한국영화 다시보기 - 콕콕티비 / page_site=cokcok33.com / source_host=edge-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-e48e441bf1f971fc
- `MEDIA_MANIFEST` `200` `https://media-hls.growcdnssedge.com/b-hls-33/79182041/79182041_240p.m3u8?playlistType=standard&preferredVideoCodec=h264` — PROBABLE / file_name=79182041_240p.m3u8 / size=UNKNOWN / page_title=한국영화 다시보기 - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-e48e441bf1f971fc
- `MEDIA_MANIFEST` `200` `https://media-hls.growcdnssedge.com/b-hls-31/228410114/228410114_240p.m3u8?playlistType=standard&preferredVideoCodec=h264` — PROBABLE / file_name=228410114_240p.m3u8 / size=UNKNOWN / page_title=한국영화 다시보기 - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-e48e441bf1f971fc
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-33/79182041/79182041_240p_h264_init_S5XbwQtDsqdV1K4j.mp4` — CONFIRMED / file_name=79182041_240p_h264_init_S5XbwQtDsqdV1K4j.mp4 / size=1.21 KB (1,238 bytes) / page_title=한국영화 다시보기 - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-e48e441bf1f971fc
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-33/79182041/79182041_240p_h264_79_JNsx7vigRcX0Sh39_1796699067.mp4` — CONFIRMED / file_name=79182041_240p_h264_79_JNsx7vigRcX0Sh39_1796699067.mp4 / size=144.22 KB (147,685 bytes) / page_title=한국영화 다시보기 - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-e48e441bf1f971fc
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-33/79182041/79182041_240p_h264_80_Ml3ZAh6xiJBHUOh6_1796699069.mp4` — CONFIRMED / file_name=79182041_240p_h264_80_Ml3ZAh6xiJBHUOh6_1796699069.mp4 / size=141.94 KB (145,351 bytes) / page_title=한국영화 다시보기 - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-e48e441bf1f971fc
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-33/79182041/79182041_240p_h264_81_2BEfuuER4ypIihMf_1796699071.mp4` — CONFIRMED / file_name=79182041_240p_h264_81_2BEfuuER4ypIihMf_1796699071.mp4 / size=143.12 KB (146,553 bytes) / page_title=한국영화 다시보기 - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-e48e441bf1f971fc
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-31/228410114/228410114_240p_h264_init_vsH6M5HHI3ndFX4c.mp4` — CONFIRMED / file_name=228410114_240p_h264_init_vsH6M5HHI3ndFX4c.mp4 / size=1.21 KB (1,239 bytes) / page_title=한국영화 다시보기 - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-e48e441bf1f971fc
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-31/228410114/228410114_240p_h264_1692_5dWz13XFeMH9P3IE_1796699068.mp4` — CONFIRMED / file_name=228410114_240p_h264_1692_5dWz13XFeMH9P3IE_1796699068.mp4 / size=138.22 KB (141,535 bytes) / page_title=한국영화 다시보기 - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-e48e441bf1f971fc
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-31/228410114/228410114_240p_h264_1693_ssRG3LEK4JbTpSBf_1796699070.mp4` — CONFIRMED / file_name=228410114_240p_h264_1693_ssRG3LEK4JbTpSBf_1796699070.mp4 / size=141.43 KB (144,822 bytes) / page_title=한국영화 다시보기 - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-e48e441bf1f971fc
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-31/228410114/228410114_240p_h264_1694_yeXxvqbqCbkxIPKR_1796699072.mp4` — CONFIRMED / file_name=228410114_240p_h264_1694_yeXxvqbqCbkxIPKR_1796699072.mp4 / size=132.23 KB (135,400 bytes) / page_title=한국영화 다시보기 - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-e48e441bf1f971fc
- `MEDIA_MANIFEST` `200` `https://media-hls.growcdnssedge.com/b-hls-33/79182041/79182041_240p.m3u8?playlistType=standard&preferredVideoCodec=h264` — PROBABLE / file_name=79182041_240p.m3u8 / size=UNKNOWN / page_title=한국영화 다시보기 - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-e48e441bf1f971fc
- `MEDIA_MANIFEST` `200` `https://media-hls.growcdnssedge.com/b-hls-31/228410114/228410114_240p.m3u8?playlistType=standard&preferredVideoCodec=h264` — PROBABLE / file_name=228410114_240p.m3u8 / size=UNKNOWN / page_title=한국영화 다시보기 - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-e48e441bf1f971fc
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-33/79182041/79182041_240p_h264_82_QvW60TEzRnoHt8Vt_1796699073.mp4` — CONFIRMED / file_name=79182041_240p_h264_82_QvW60TEzRnoHt8Vt_1796699073.mp4 / size=143.61 KB (147,056 bytes) / page_title=한국영화 다시보기 - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-e48e441bf1f971fc
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-31/228410114/228410114_240p_h264_1695_uOTz787j987xRrzZ_1796699074.mp4` — CONFIRMED / file_name=228410114_240p_h264_1695_uOTz787j987xRrzZ_1796699074.mp4 / size=147.04 KB (150,566 bytes) / page_title=한국영화 다시보기 - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-e48e441bf1f971fc
- `SCRIPT` `200` `blob:https://cokcok33.com/670c661d-02f9-4055-87b7-bb65365c7584` — PROBABLE / file_name=670c661d-02f9-4055-87b7-bb65365c7584 / size=341 B / page_title=우상 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host= / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-e48e441bf1f971fc
- `SCRIPT` `200` `blob:https://cokcok33.com/e02171ef-6e54-4874-bea4-027b72ff5ff6` — PROBABLE / file_name=e02171ef-6e54-4874-bea4-027b72ff5ff6 / size=3.64 KB (3,732 bytes) / page_title=우상 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host= / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-0a14dd68f827078f
- `MEDIA_MANIFEST` `200` `https://edge-hls.growcdnssedge.com/hls/79182041/master/79182041_240p.m3u8` — PROBABLE / file_name=79182041_240p.m3u8 / size=UNKNOWN / page_title=우상 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=edge-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-0a14dd68f827078f
- `SCRIPT` `200` `blob:https://cokcok33.com/f543194d-4351-4dda-a800-70d825a1c043` — PROBABLE / file_name=f543194d-4351-4dda-a800-70d825a1c043 / size=3.64 KB (3,732 bytes) / page_title=우상 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host= / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-0a14dd68f827078f
- `MEDIA_MANIFEST` `200` `https://edge-hls.growcdnssedge.com/hls/228410114/master/228410114_240p.m3u8` — PROBABLE / file_name=228410114_240p.m3u8 / size=UNKNOWN / page_title=우상 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=edge-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-0a14dd68f827078f
- `MEDIA_MANIFEST` `200` `https://media-hls.growcdnssedge.com/b-hls-33/79182041/79182041_240p.m3u8?playlistType=standard&preferredVideoCodec=h264` — PROBABLE / file_name=79182041_240p.m3u8 / size=UNKNOWN / page_title=우상 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-0a14dd68f827078f
- `MEDIA_MANIFEST` `200` `https://media-hls.growcdnssedge.com/b-hls-31/228410114/228410114_240p.m3u8?playlistType=standard&preferredVideoCodec=h264` — PROBABLE / file_name=228410114_240p.m3u8 / size=UNKNOWN / page_title=우상 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-0a14dd68f827078f
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-33/79182041/79182041_240p_h264_init_S5XbwQtDsqdV1K4j.mp4` — CONFIRMED / file_name=79182041_240p_h264_init_S5XbwQtDsqdV1K4j.mp4 / size=1.21 KB (1,238 bytes) / page_title=우상 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-0a14dd68f827078f
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-33/79182041/79182041_240p_h264_82_QvW60TEzRnoHt8Vt_1796699073.mp4` — CONFIRMED / file_name=79182041_240p_h264_82_QvW60TEzRnoHt8Vt_1796699073.mp4 / size=143.61 KB (147,056 bytes) / page_title=우상 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-0a14dd68f827078f
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-33/79182041/79182041_240p_h264_83_bgxYhaiDDwojK9NS_1796699075.mp4` — CONFIRMED / file_name=79182041_240p_h264_83_bgxYhaiDDwojK9NS_1796699075.mp4 / size=145.56 KB (149,057 bytes) / page_title=우상 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-0a14dd68f827078f
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-33/79182041/79182041_240p_h264_84_Dp3LHYASKIsSnkYr_1796699077.mp4` — CONFIRMED / file_name=79182041_240p_h264_84_Dp3LHYASKIsSnkYr_1796699077.mp4 / size=140.35 KB (143,723 bytes) / page_title=우상 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-0a14dd68f827078f
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-31/228410114/228410114_240p_h264_init_vsH6M5HHI3ndFX4c.mp4` — CONFIRMED / file_name=228410114_240p_h264_init_vsH6M5HHI3ndFX4c.mp4 / size=1.21 KB (1,239 bytes) / page_title=우상 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-0a14dd68f827078f
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-31/228410114/228410114_240p_h264_1695_uOTz787j987xRrzZ_1796699074.mp4` — CONFIRMED / file_name=228410114_240p_h264_1695_uOTz787j987xRrzZ_1796699074.mp4 / size=147.04 KB (150,566 bytes) / page_title=우상 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-0a14dd68f827078f
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-31/228410114/228410114_240p_h264_1696_Aehuw9OqYe1XrnyT_1796699076.mp4` — CONFIRMED / file_name=228410114_240p_h264_1696_Aehuw9OqYe1XrnyT_1796699076.mp4 / size=141.02 KB (144,408 bytes) / page_title=우상 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-0a14dd68f827078f
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-31/228410114/228410114_240p_h264_1697_VCcjfN10rnMd5Qr5_1796699078.mp4` — CONFIRMED / file_name=228410114_240p_h264_1697_VCcjfN10rnMd5Qr5_1796699078.mp4 / size=138.50 KB (141,828 bytes) / page_title=우상 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-0a14dd68f827078f
- `MEDIA_MANIFEST` `200` `https://media-hls.growcdnssedge.com/b-hls-33/79182041/79182041_240p.m3u8?playlistType=standard&preferredVideoCodec=h264` — PROBABLE / file_name=79182041_240p.m3u8 / size=UNKNOWN / page_title=우상 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-e48e441bf1f971fc
- `MEDIA_MANIFEST` `200` `https://media-hls.growcdnssedge.com/b-hls-31/228410114/228410114_240p.m3u8?playlistType=standard&preferredVideoCodec=h264` — PROBABLE / file_name=228410114_240p.m3u8 / size=UNKNOWN / page_title=우상 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-e48e441bf1f971fc
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-33/79182041/79182041_240p_h264_85_AMkdWIdzKu4pVoWQ_1796699079.mp4` — CONFIRMED / file_name=79182041_240p_h264_85_AMkdWIdzKu4pVoWQ_1796699079.mp4 / size=146.87 KB (150,394 bytes) / page_title=우상 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-e48e441bf1f971fc
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-31/228410114/228410114_240p_h264_1698_xA9AfvBPyKuN6r5u_1796699080.mp4` — CONFIRMED / file_name=228410114_240p_h264_1698_xA9AfvBPyKuN6r5u_1796699080.mp4 / size=140.27 KB (143,637 bytes) / page_title=우상 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-e48e441bf1f971fc
- `MEDIA_DATA` `206` `https://cdn1.cokcok.vip/assets/videos/htmp.mp4` — CONFIRMED / file_name=htmp.mp4 / size=5.55 MB (5,822,505 bytes) / page_title=우상 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=cdn1.cokcok.vip / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=STRONG_DIRECT_CANDIDATE / player=None
- `MEDIA_MANIFEST` `200` `https://media-hls.growcdnssedge.com/b-hls-33/79182041/79182041_240p.m3u8?playlistType=standard&preferredVideoCodec=h264` — PROBABLE / file_name=79182041_240p.m3u8 / size=UNKNOWN / page_title=우상 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-e48e441bf1f971fc
- `MEDIA_MANIFEST` `200` `https://media-hls.growcdnssedge.com/b-hls-31/228410114/228410114_240p.m3u8?playlistType=standard&preferredVideoCodec=h264` — PROBABLE / file_name=228410114_240p.m3u8 / size=UNKNOWN / page_title=우상 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-e48e441bf1f971fc
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-33/79182041/79182041_240p_h264_86_kMPTPTekjgn5udfW_1796699081.mp4` — CONFIRMED / file_name=79182041_240p_h264_86_kMPTPTekjgn5udfW_1796699081.mp4 / size=142.10 KB (145,510 bytes) / page_title=우상 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-e48e441bf1f971fc
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-31/228410114/228410114_240p_h264_1699_v8s0hZWmCRXoeE6h_1796699082.mp4` — CONFIRMED / file_name=228410114_240p_h264_1699_v8s0hZWmCRXoeE6h_1796699082.mp4 / size=140.32 KB (143,683 bytes) / page_title=우상 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-e48e441bf1f971fc
- `MEDIA_MANIFEST` `200` `https://media-hls.growcdnssedge.com/b-hls-33/79182041/79182041_240p.m3u8?playlistType=standard&preferredVideoCodec=h264` — PROBABLE / file_name=79182041_240p.m3u8 / size=UNKNOWN / page_title=우상 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-e48e441bf1f971fc
- `MEDIA_MANIFEST` `200` `https://media-hls.growcdnssedge.com/b-hls-31/228410114/228410114_240p.m3u8?playlistType=standard&preferredVideoCodec=h264` — PROBABLE / file_name=228410114_240p.m3u8 / size=UNKNOWN / page_title=우상 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-e48e441bf1f971fc
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-33/79182041/79182041_240p_h264_87_UQowJHKKUP4G1cb5_1796699083.mp4` — CONFIRMED / file_name=79182041_240p_h264_87_UQowJHKKUP4G1cb5_1796699083.mp4 / size=141.17 KB (144,563 bytes) / page_title=우상 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-e48e441bf1f971fc
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-31/228410114/228410114_240p_h264_1700_FcuMYGPtXb8OLzkn_1796699084.mp4` — CONFIRMED / file_name=228410114_240p_h264_1700_FcuMYGPtXb8OLzkn_1796699084.mp4 / size=127.15 KB (130,198 bytes) / page_title=우상 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-e48e441bf1f971fc
- `MEDIA_MANIFEST` `200` `https://media-hls.growcdnssedge.com/b-hls-33/79182041/79182041_240p.m3u8?playlistType=standard&preferredVideoCodec=h264` — PROBABLE / file_name=79182041_240p.m3u8 / size=UNKNOWN / page_title=우상 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-0a14dd68f827078f
- `MEDIA_MANIFEST` `200` `https://media-hls.growcdnssedge.com/b-hls-31/228410114/228410114_240p.m3u8?playlistType=standard&preferredVideoCodec=h264` — PROBABLE / file_name=228410114_240p.m3u8 / size=UNKNOWN / page_title=우상 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-0a14dd68f827078f
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-33/79182041/79182041_240p_h264_88_Akp0wBHplrPKGtrc_1796699085.mp4` — CONFIRMED / file_name=79182041_240p_h264_88_Akp0wBHplrPKGtrc_1796699085.mp4 / size=139.40 KB (142,750 bytes) / page_title=우상 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-0a14dd68f827078f
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-31/228410114/228410114_240p_h264_1701_OfOINTAUN3HVM2S6_1796699086.mp4` — CONFIRMED / file_name=228410114_240p_h264_1701_OfOINTAUN3HVM2S6_1796699086.mp4 / size=140.10 KB (143,460 bytes) / page_title=우상 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-0a14dd68f827078f
- `MEDIA_MANIFEST` `200` `https://pangcdn6.xyz/5cfc24b5-f026-457a-a2f0-105112503232/playlist.txt` — PROBABLE / file_name=playlist.txt / size=UNKNOWN / page_title=우상 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=pangcdn6.xyz / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=None
- `MEDIA_MANIFEST` `200` `https://pangcdn6.xyz/5cfc24b5-f026-457a-a2f0-105112503232/1280x720/video.txt` — PROBABLE / file_name=video.txt / size=UNKNOWN / page_title=우상 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=pangcdn6.xyz / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=None
- `MEDIA_MANIFEST` `200` `https://media-hls.growcdnssedge.com/b-hls-33/79182041/79182041_240p.m3u8?playlistType=standard&preferredVideoCodec=h264` — PROBABLE / file_name=79182041_240p.m3u8 / size=UNKNOWN / page_title=우상 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-e48e441bf1f971fc
- `MEDIA_MANIFEST` `200` `https://media-hls.growcdnssedge.com/b-hls-31/228410114/228410114_240p.m3u8?playlistType=standard&preferredVideoCodec=h264` — PROBABLE / file_name=228410114_240p.m3u8 / size=UNKNOWN / page_title=우상 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-e48e441bf1f971fc
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-33/79182041/79182041_240p_h264_89_qFSLm5gQSRuwCfwT_1796699087.mp4` — CONFIRMED / file_name=79182041_240p_h264_89_qFSLm5gQSRuwCfwT_1796699087.mp4 / size=143.31 KB (146,747 bytes) / page_title=우상 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-e48e441bf1f971fc
- `MEDIA_DATA` `200` `https://pangcdn6.xyz/5cfc24b5-f026-457a-a2f0-105112503232/1280x720/video0.bin` — CONFIRMED / file_name=video0.bin / size=176.62 KB (180,856 bytes) / page_title=우상 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=pangcdn6.xyz / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=None
- `MEDIA_DATA` `200` `https://pangcdn6.xyz/5cfc24b5-f026-457a-a2f0-105112503232/1280x720/video1.bin` — CONFIRMED / file_name=video1.bin / size=76.56 KB (78,396 bytes) / page_title=우상 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=pangcdn6.xyz / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=None
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-31/228410114/228410114_240p_h264_1702_lAXNFRqfWv15nxNy_1796699088.mp4` — CONFIRMED / file_name=228410114_240p_h264_1702_lAXNFRqfWv15nxNy_1796699088.mp4 / size=153.84 KB (157,536 bytes) / page_title=우상 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-e48e441bf1f971fc
- `MEDIA_DATA` `200` `https://pangcdn6.xyz/5cfc24b5-f026-457a-a2f0-105112503232/1280x720/video2.bin` — CONFIRMED / file_name=video2.bin / size=146.14 KB (149,648 bytes) / page_title=우상 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=pangcdn6.xyz / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=None
- `SCRIPT` `200` `blob:https://cokcok.stream/e23c9b07-8af5-45f2-b83e-22d3eddbdff8` — PROBABLE / file_name=e23c9b07-8af5-45f2-b83e-22d3eddbdff8 / size=605.32 KB (619,844 bytes) / page_title=우상 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host= / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=None
- `MEDIA_DATA` `200` `https://pangcdn6.xyz/5cfc24b5-f026-457a-a2f0-105112503232/1280x720/video3.bin` — CONFIRMED / file_name=video3.bin / size=170.01 KB (174,088 bytes) / page_title=우상 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=pangcdn6.xyz / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=None
- `MEDIA_MANIFEST` `200` `https://media-hls.growcdnssedge.com/b-hls-33/79182041/79182041_240p.m3u8?playlistType=standard&preferredVideoCodec=h264` — PROBABLE / file_name=79182041_240p.m3u8 / size=UNKNOWN / page_title=우상 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-e48e441bf1f971fc
- `MEDIA_MANIFEST` `200` `https://media-hls.growcdnssedge.com/b-hls-31/228410114/228410114_240p.m3u8?playlistType=standard&preferredVideoCodec=h264` — PROBABLE / file_name=228410114_240p.m3u8 / size=UNKNOWN / page_title=우상 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-e48e441bf1f971fc
- `MEDIA_DATA` `200` `https://pangcdn6.xyz/5cfc24b5-f026-457a-a2f0-105112503232/1280x720/video8.bin` — CONFIRMED / file_name=video8.bin / size=127.05 KB (130,096 bytes) / page_title=우상 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=pangcdn6.xyz / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=None
- `MEDIA_DATA` `200` `https://pangcdn6.xyz/5cfc24b5-f026-457a-a2f0-105112503232/1280x720/video5.bin` — CONFIRMED / file_name=video5.bin / size=119.89 KB (122,764 bytes) / page_title=우상 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=pangcdn6.xyz / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=None
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-33/79182041/79182041_240p_h264_90_yrNpVlLBsNjnAz6V_1796699089.mp4` — CONFIRMED / file_name=79182041_240p_h264_90_yrNpVlLBsNjnAz6V_1796699089.mp4 / size=148.97 KB (152,548 bytes) / page_title=우상 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-e48e441bf1f971fc
- `MEDIA_DATA` `200` `https://media-hls.growcdnssedge.com/b-hls-31/228410114/228410114_240p_h264_1703_Cj0nD5T4whoOH4Az_1796699090.mp4` — CONFIRMED / file_name=228410114_240p_h264_1703_Cj0nD5T4whoOH4Az_1796699090.mp4 / size=137.99 KB (141,298 bytes) / page_title=우상 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=media-hls.growcdnssedge.com / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=player-e48e441bf1f971fc
- `MEDIA_DATA` `200` `https://pangcdn6.xyz/5cfc24b5-f026-457a-a2f0-105112503232/1280x720/video145.bin` — CONFIRMED / file_name=video145.bin / size=563.45 KB (576,972 bytes) / page_title=우상 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=pangcdn6.xyz / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=None
- `MEDIA_DATA` `200` `https://pangcdn6.xyz/5cfc24b5-f026-457a-a2f0-105112503232/1280x720/video146.bin` — CONFIRMED / file_name=video146.bin / size=546.56 KB (559,676 bytes) / page_title=우상 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=pangcdn6.xyz / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=None
- `MEDIA_DATA` `206` `https://pangcdn6.xyz/5cfc24b5-f026-457a-a2f0-105112503232/1280x720/video147.bin` — CONFIRMED / file_name=video147.bin / size=532.13 KB (544,901 bytes) / page_title=우상 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=pangcdn6.xyz / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=None
- `MEDIA_DATA` `200` `https://pangcdn6.xyz/5cfc24b5-f026-457a-a2f0-105112503232/1280x720/video148.bin` — CONFIRMED / file_name=video148.bin / size=516.82 KB (529,220 bytes) / page_title=우상 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=pangcdn6.xyz / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=None
- `MEDIA_DATA` `206` `https://pangcdn6.xyz/5cfc24b5-f026-457a-a2f0-105112503232/1280x720/video149.bin` — CONFIRMED / file_name=video149.bin / size=49.51 KB (50,701 bytes) / page_title=우상 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=pangcdn6.xyz / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=None
- `MEDIA_DATA` `200` `https://pangcdn6.xyz/5cfc24b5-f026-457a-a2f0-105112503232/1280x720/video474.bin` — CONFIRMED / file_name=video474.bin / size=381.88 KB (391,040 bytes) / page_title=우상 다시보기 (초고화질) - 콕콕티비 / page_site=cokcok33.com / source_host=pangcdn6.xyz / player_context_duration=UNKNOWN / ad_review=REVIEW_AS_POSSIBLE_AD / download=STRONG_DIRECT_CANDIDATE / player=None

## Player

- `player-e48e441bf1f971fc` frame=frame-000001 src=`blob:https://cokcok33.com/377fad36-f37a-4b80-8745-311474370ec7` duration=None currentTime=176.156543 role=PREVIEW visibility=visible detected=[]
- `player-98b1c6c32445bf17` frame=frame-000001 src=`blob:https://cokcok33.com/7d5decdd-dbee-4762-a330-4491884e22db` duration=None currentTime=3404.987663 role=PREVIEW visibility=visible detected=[]
- `player-0a14dd68f827078f` frame=frame-000001 src=`None` duration=None currentTime=0 role=UNKNOWN visibility=visible detected=[]

## 팝업/새 페이지 관계

- 없음

## 패턴

- 반복 URL: 200
- 연속 번호 후보: 117
- MIME 종류: 14

## 수집 감사

- request=312 response=309
- request without response=3
- response without request=0
- request states={'FINISHED': 308, 'NO_RESPONSE_OR_TERMINAL_EVENT': 1, 'FAILED': 3}
- sequence gaps=0
- parse errors=0
- PlayerObserver hard errors=0
- navigation skips=0


## 분석 범위 및 완료 상태

- 전체 상태: **REVIEW_REQUIRED**
- 원본 JSONL: 6/6개 읽음
- 파싱 이벤트: 1,015개
- 원본 파일 용량: 2.15 MB (2,249,294 bytes)
- JSON 파싱 오류: 0개
- Sequence 누락/중복/공백: 0 / 0 / 0

### 분석 항목별 상태

- **COMPLETE** — 원본 JSONL 파일 읽기: {"files_found": 6, "files_read": 6, "events_parsed": 1015, "bytes_read_from_files": 2249294, "line_count_including_blank": 1015}
- **COMPLETE** — JSON 파싱: {"errors": 0}
- **COMPLETE** — 이벤트 순서/중복 검증: {"sequence_gaps": 0, "duplicate_sequence_values": 0, "events_without_sequence": 0}
- **PARTIAL** — 네트워크 요청·응답 상관관계: {"requests": 312, "responses": 309}
- **COMPLETE** — 플레이어 및 Manifest 분석: {"players": 3, "manifest_count": 34, "parsed_manifests": 34}
- **NOT_PERFORMED** — 실제 파일 바이트/무결성 검증: {"reason": "V19/V20 관찰 데이터에는 미디어 세그먼트 본문 및 완성 파일 바이트 검증이 포함되지 않음"}
- **NOT_PERFORMED** — 실제 다운로드 실행: {"reason": "분석 단계에서는 다운로드 실행 여부를 검증하지 않음"}

### 실제 영상/미디어 파일 정보

| 구분 | 파일명 | URL 경로 | 크기 | MIME | 코덱 | 해상도 | HTTP | 플레이어 | 후보 판정 | 실제 다운로드 테스트 |
|---|---|---|---:|---|---|---|---:|---|---|---|
| MEDIA_MANIFEST | 79182041_240p.m3u8 | /hls/79182041/master/79182041_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-e48e441bf1f971fc | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 228410114_240p.m3u8 | /hls/228410114/master/228410114_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-e48e441bf1f971fc | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 79182041_240p.m3u8 | /b-hls-33/79182041/79182041_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-e48e441bf1f971fc | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 228410114_240p.m3u8 | /b-hls-31/228410114/228410114_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-e48e441bf1f971fc | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 228410114_240p_h264_init_vsH6M5HHI3ndFX4c.mp4 | /b-hls-31/228410114/228410114_240p_h264_init_vsH6M5HHI3ndFX4c.mp4 | 1.21 KB (1,239 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-e48e441bf1f971fc | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 228410114_240p_h264_1687_0oZU5TmotemTbf1a_1796699058.mp4 | /b-hls-31/228410114/228410114_240p_h264_1687_0oZU5TmotemTbf1a_1796699058.mp4 | 142.62 KB (146,047 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-e48e441bf1f971fc | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 228410114_240p_h264_1688_MWsZkgNlBSA1UuqZ_1796699060.mp4 | /b-hls-31/228410114/228410114_240p_h264_1688_MWsZkgNlBSA1UuqZ_1796699060.mp4 | 141.95 KB (145,352 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-e48e441bf1f971fc | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 228410114_240p_h264_1689_kXihlPUor4kJiOf9_1796699062.mp4 | /b-hls-31/228410114/228410114_240p_h264_1689_kXihlPUor4kJiOf9_1796699062.mp4 | 136.49 KB (139,764 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-e48e441bf1f971fc | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 79182041_240p_h264_init_S5XbwQtDsqdV1K4j.mp4 | /b-hls-33/79182041/79182041_240p_h264_init_S5XbwQtDsqdV1K4j.mp4 | 1.21 KB (1,238 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-e48e441bf1f971fc | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 79182041_240p_h264_75_SYVW0FoBjtlURDWt_1796699059.mp4 | /b-hls-33/79182041/79182041_240p_h264_75_SYVW0FoBjtlURDWt_1796699059.mp4 | 137.81 KB (141,117 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-e48e441bf1f971fc | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 79182041_240p_h264_76_c6pt8Qn90R0iWHwS_1796699061.mp4 | /b-hls-33/79182041/79182041_240p_h264_76_c6pt8Qn90R0iWHwS_1796699061.mp4 | 145.05 KB (148,529 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-e48e441bf1f971fc | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 79182041_240p_h264_77_ZwwTytngXX9DUmsl_1796699063.mp4 | /b-hls-33/79182041/79182041_240p_h264_77_ZwwTytngXX9DUmsl_1796699063.mp4 | 145.50 KB (148,990 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-e48e441bf1f971fc | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 228410114_240p.m3u8 | /b-hls-31/228410114/228410114_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-e48e441bf1f971fc | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 228410114_240p_h264_1690_qxOYgcxS8ddvmzVT_1796699064.mp4 | /b-hls-31/228410114/228410114_240p_h264_1690_qxOYgcxS8ddvmzVT_1796699064.mp4 | 144.48 KB (147,945 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-e48e441bf1f971fc | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 79182041_240p.m3u8 | /b-hls-33/79182041/79182041_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-e48e441bf1f971fc | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 79182041_240p_h264_78_Wf4s3PG4RnvWI5sc_1796699065.mp4 | /b-hls-33/79182041/79182041_240p_h264_78_Wf4s3PG4RnvWI5sc_1796699065.mp4 | 146.56 KB (150,075 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-e48e441bf1f971fc | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 228410114_240p.m3u8 | /b-hls-31/228410114/228410114_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-e48e441bf1f971fc | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 228410114_240p_h264_1691_zekJubxppNjx0sTJ_1796699066.mp4 | /b-hls-31/228410114/228410114_240p_h264_1691_zekJubxppNjx0sTJ_1796699066.mp4 | 137.36 KB (140,658 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-e48e441bf1f971fc | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 79182041_240p.m3u8 | /b-hls-33/79182041/79182041_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-e48e441bf1f971fc | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 79182041_240p_h264_79_JNsx7vigRcX0Sh39_1796699067.mp4 | /b-hls-33/79182041/79182041_240p_h264_79_JNsx7vigRcX0Sh39_1796699067.mp4 | 144.22 KB (147,685 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-e48e441bf1f971fc | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 228410114_240p.m3u8 | /b-hls-31/228410114/228410114_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-e48e441bf1f971fc | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 228410114_240p_h264_1692_5dWz13XFeMH9P3IE_1796699068.mp4 | /b-hls-31/228410114/228410114_240p_h264_1692_5dWz13XFeMH9P3IE_1796699068.mp4 | 138.22 KB (141,535 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-e48e441bf1f971fc | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 79182041_240p.m3u8 | /b-hls-33/79182041/79182041_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-e48e441bf1f971fc | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_FILE | 79182041_240p_h264_80_Ml3ZAh6xiJBHUOh6_1796699069.mp4 | /b-hls-33/79182041/79182041_240p_h264_80_Ml3ZAh6xiJBHUOh6_1796699069.mp4 | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | player-e48e441bf1f971fc | WEAK_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 79182041_240p.m3u8 | /hls/79182041/master/79182041_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-e48e441bf1f971fc | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 228410114_240p.m3u8 | /hls/228410114/master/228410114_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-e48e441bf1f971fc | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 79182041_240p.m3u8 | /b-hls-33/79182041/79182041_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-e48e441bf1f971fc | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 228410114_240p.m3u8 | /b-hls-31/228410114/228410114_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-e48e441bf1f971fc | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 79182041_240p_h264_init_S5XbwQtDsqdV1K4j.mp4 | /b-hls-33/79182041/79182041_240p_h264_init_S5XbwQtDsqdV1K4j.mp4 | 1.21 KB (1,238 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-e48e441bf1f971fc | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 79182041_240p_h264_79_JNsx7vigRcX0Sh39_1796699067.mp4 | /b-hls-33/79182041/79182041_240p_h264_79_JNsx7vigRcX0Sh39_1796699067.mp4 | 144.22 KB (147,685 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-e48e441bf1f971fc | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 79182041_240p_h264_80_Ml3ZAh6xiJBHUOh6_1796699069.mp4 | /b-hls-33/79182041/79182041_240p_h264_80_Ml3ZAh6xiJBHUOh6_1796699069.mp4 | 141.94 KB (145,351 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-e48e441bf1f971fc | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 79182041_240p_h264_81_2BEfuuER4ypIihMf_1796699071.mp4 | /b-hls-33/79182041/79182041_240p_h264_81_2BEfuuER4ypIihMf_1796699071.mp4 | 143.12 KB (146,553 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-e48e441bf1f971fc | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 228410114_240p_h264_init_vsH6M5HHI3ndFX4c.mp4 | /b-hls-31/228410114/228410114_240p_h264_init_vsH6M5HHI3ndFX4c.mp4 | 1.21 KB (1,239 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-e48e441bf1f971fc | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 228410114_240p_h264_1692_5dWz13XFeMH9P3IE_1796699068.mp4 | /b-hls-31/228410114/228410114_240p_h264_1692_5dWz13XFeMH9P3IE_1796699068.mp4 | 138.22 KB (141,535 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-e48e441bf1f971fc | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 228410114_240p_h264_1693_ssRG3LEK4JbTpSBf_1796699070.mp4 | /b-hls-31/228410114/228410114_240p_h264_1693_ssRG3LEK4JbTpSBf_1796699070.mp4 | 141.43 KB (144,822 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-e48e441bf1f971fc | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 228410114_240p_h264_1694_yeXxvqbqCbkxIPKR_1796699072.mp4 | /b-hls-31/228410114/228410114_240p_h264_1694_yeXxvqbqCbkxIPKR_1796699072.mp4 | 132.23 KB (135,400 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-e48e441bf1f971fc | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 79182041_240p.m3u8 | /b-hls-33/79182041/79182041_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-e48e441bf1f971fc | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 228410114_240p.m3u8 | /b-hls-31/228410114/228410114_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-e48e441bf1f971fc | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 79182041_240p_h264_82_QvW60TEzRnoHt8Vt_1796699073.mp4 | /b-hls-33/79182041/79182041_240p_h264_82_QvW60TEzRnoHt8Vt_1796699073.mp4 | 143.61 KB (147,056 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-e48e441bf1f971fc | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 228410114_240p_h264_1695_uOTz787j987xRrzZ_1796699074.mp4 | /b-hls-31/228410114/228410114_240p_h264_1695_uOTz787j987xRrzZ_1796699074.mp4 | 147.04 KB (150,566 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-e48e441bf1f971fc | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 79182041_240p.m3u8 | /hls/79182041/master/79182041_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-0a14dd68f827078f | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 228410114_240p.m3u8 | /hls/228410114/master/228410114_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-0a14dd68f827078f | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 79182041_240p.m3u8 | /b-hls-33/79182041/79182041_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-0a14dd68f827078f | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 228410114_240p.m3u8 | /b-hls-31/228410114/228410114_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-0a14dd68f827078f | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 79182041_240p_h264_init_S5XbwQtDsqdV1K4j.mp4 | /b-hls-33/79182041/79182041_240p_h264_init_S5XbwQtDsqdV1K4j.mp4 | 1.21 KB (1,238 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-0a14dd68f827078f | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 79182041_240p_h264_82_QvW60TEzRnoHt8Vt_1796699073.mp4 | /b-hls-33/79182041/79182041_240p_h264_82_QvW60TEzRnoHt8Vt_1796699073.mp4 | 143.61 KB (147,056 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-0a14dd68f827078f | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 79182041_240p_h264_83_bgxYhaiDDwojK9NS_1796699075.mp4 | /b-hls-33/79182041/79182041_240p_h264_83_bgxYhaiDDwojK9NS_1796699075.mp4 | 145.56 KB (149,057 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-0a14dd68f827078f | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 79182041_240p_h264_84_Dp3LHYASKIsSnkYr_1796699077.mp4 | /b-hls-33/79182041/79182041_240p_h264_84_Dp3LHYASKIsSnkYr_1796699077.mp4 | 140.35 KB (143,723 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-0a14dd68f827078f | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 228410114_240p_h264_init_vsH6M5HHI3ndFX4c.mp4 | /b-hls-31/228410114/228410114_240p_h264_init_vsH6M5HHI3ndFX4c.mp4 | 1.21 KB (1,239 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-0a14dd68f827078f | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 228410114_240p_h264_1695_uOTz787j987xRrzZ_1796699074.mp4 | /b-hls-31/228410114/228410114_240p_h264_1695_uOTz787j987xRrzZ_1796699074.mp4 | 147.04 KB (150,566 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-0a14dd68f827078f | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 228410114_240p_h264_1696_Aehuw9OqYe1XrnyT_1796699076.mp4 | /b-hls-31/228410114/228410114_240p_h264_1696_Aehuw9OqYe1XrnyT_1796699076.mp4 | 141.02 KB (144,408 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-0a14dd68f827078f | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 228410114_240p_h264_1697_VCcjfN10rnMd5Qr5_1796699078.mp4 | /b-hls-31/228410114/228410114_240p_h264_1697_VCcjfN10rnMd5Qr5_1796699078.mp4 | 138.50 KB (141,828 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-0a14dd68f827078f | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 79182041_240p.m3u8 | /b-hls-33/79182041/79182041_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-e48e441bf1f971fc | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 228410114_240p.m3u8 | /b-hls-31/228410114/228410114_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-e48e441bf1f971fc | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 79182041_240p_h264_85_AMkdWIdzKu4pVoWQ_1796699079.mp4 | /b-hls-33/79182041/79182041_240p_h264_85_AMkdWIdzKu4pVoWQ_1796699079.mp4 | 146.87 KB (150,394 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-e48e441bf1f971fc | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 228410114_240p_h264_1698_xA9AfvBPyKuN6r5u_1796699080.mp4 | /b-hls-31/228410114/228410114_240p_h264_1698_xA9AfvBPyKuN6r5u_1796699080.mp4 | 140.27 KB (143,637 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-e48e441bf1f971fc | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | htmp.mp4 | /assets/videos/htmp.mp4 | 5.55 MB (5,822,505 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 206 | UNLINKED | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 79182041_240p.m3u8 | /b-hls-33/79182041/79182041_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-e48e441bf1f971fc | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 228410114_240p.m3u8 | /b-hls-31/228410114/228410114_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-e48e441bf1f971fc | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 79182041_240p_h264_86_kMPTPTekjgn5udfW_1796699081.mp4 | /b-hls-33/79182041/79182041_240p_h264_86_kMPTPTekjgn5udfW_1796699081.mp4 | 142.10 KB (145,510 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-e48e441bf1f971fc | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 228410114_240p_h264_1699_v8s0hZWmCRXoeE6h_1796699082.mp4 | /b-hls-31/228410114/228410114_240p_h264_1699_v8s0hZWmCRXoeE6h_1796699082.mp4 | 140.32 KB (143,683 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-e48e441bf1f971fc | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 79182041_240p.m3u8 | /b-hls-33/79182041/79182041_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-e48e441bf1f971fc | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 228410114_240p.m3u8 | /b-hls-31/228410114/228410114_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-e48e441bf1f971fc | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 79182041_240p_h264_87_UQowJHKKUP4G1cb5_1796699083.mp4 | /b-hls-33/79182041/79182041_240p_h264_87_UQowJHKKUP4G1cb5_1796699083.mp4 | 141.17 KB (144,563 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-e48e441bf1f971fc | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 228410114_240p_h264_1700_FcuMYGPtXb8OLzkn_1796699084.mp4 | /b-hls-31/228410114/228410114_240p_h264_1700_FcuMYGPtXb8OLzkn_1796699084.mp4 | 127.15 KB (130,198 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-e48e441bf1f971fc | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 79182041_240p.m3u8 | /b-hls-33/79182041/79182041_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-0a14dd68f827078f | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 228410114_240p.m3u8 | /b-hls-31/228410114/228410114_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-0a14dd68f827078f | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 79182041_240p_h264_88_Akp0wBHplrPKGtrc_1796699085.mp4 | /b-hls-33/79182041/79182041_240p_h264_88_Akp0wBHplrPKGtrc_1796699085.mp4 | 139.40 KB (142,750 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-0a14dd68f827078f | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 228410114_240p_h264_1701_OfOINTAUN3HVM2S6_1796699086.mp4 | /b-hls-31/228410114/228410114_240p_h264_1701_OfOINTAUN3HVM2S6_1796699086.mp4 | 140.10 KB (143,460 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-0a14dd68f827078f | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | playlist.txt | /5cfc24b5-f026-457a-a2f0-105112503232/playlist.txt | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | UNLINKED | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | video.txt | /5cfc24b5-f026-457a-a2f0-105112503232/1280x720/video.txt | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | UNLINKED | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 79182041_240p.m3u8 | /b-hls-33/79182041/79182041_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-e48e441bf1f971fc | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 228410114_240p.m3u8 | /b-hls-31/228410114/228410114_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-e48e441bf1f971fc | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 79182041_240p_h264_89_qFSLm5gQSRuwCfwT_1796699087.mp4 | /b-hls-33/79182041/79182041_240p_h264_89_qFSLm5gQSRuwCfwT_1796699087.mp4 | 143.31 KB (146,747 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-e48e441bf1f971fc | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | video0.bin | /5cfc24b5-f026-457a-a2f0-105112503232/1280x720/video0.bin | 176.62 KB (180,856 bytes) | video/mp2t | UNKNOWN | UNKNOWN | 200 | UNLINKED | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | video1.bin | /5cfc24b5-f026-457a-a2f0-105112503232/1280x720/video1.bin | 76.56 KB (78,396 bytes) | video/mp2t | UNKNOWN | UNKNOWN | 200 | UNLINKED | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 228410114_240p_h264_1702_lAXNFRqfWv15nxNy_1796699088.mp4 | /b-hls-31/228410114/228410114_240p_h264_1702_lAXNFRqfWv15nxNy_1796699088.mp4 | 153.84 KB (157,536 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-e48e441bf1f971fc | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | video2.bin | /5cfc24b5-f026-457a-a2f0-105112503232/1280x720/video2.bin | 146.14 KB (149,648 bytes) | video/mp2t | UNKNOWN | UNKNOWN | 200 | UNLINKED | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | video3.bin | /5cfc24b5-f026-457a-a2f0-105112503232/1280x720/video3.bin | 170.01 KB (174,088 bytes) | video/mp2t | UNKNOWN | UNKNOWN | 200 | UNLINKED | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 79182041_240p.m3u8 | /b-hls-33/79182041/79182041_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-e48e441bf1f971fc | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | 228410114_240p.m3u8 | /b-hls-31/228410114/228410114_240p.m3u8 | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-e48e441bf1f971fc | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | video8.bin | /5cfc24b5-f026-457a-a2f0-105112503232/1280x720/video8.bin | 127.05 KB (130,096 bytes) | video/mp2t | UNKNOWN | UNKNOWN | 200 | UNLINKED | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | video5.bin | /5cfc24b5-f026-457a-a2f0-105112503232/1280x720/video5.bin | 119.89 KB (122,764 bytes) | video/mp2t | UNKNOWN | UNKNOWN | 200 | UNLINKED | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 79182041_240p_h264_90_yrNpVlLBsNjnAz6V_1796699089.mp4 | /b-hls-33/79182041/79182041_240p_h264_90_yrNpVlLBsNjnAz6V_1796699089.mp4 | 148.97 KB (152,548 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-e48e441bf1f971fc | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 228410114_240p_h264_1703_Cj0nD5T4whoOH4Az_1796699090.mp4 | /b-hls-31/228410114/228410114_240p_h264_1703_Cj0nD5T4whoOH4Az_1796699090.mp4 | 137.99 KB (141,298 bytes) | video/mp4 | UNKNOWN | UNKNOWN | 200 | player-e48e441bf1f971fc | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | video145.bin | /5cfc24b5-f026-457a-a2f0-105112503232/1280x720/video145.bin | 563.45 KB (576,972 bytes) | video/mp2t | UNKNOWN | UNKNOWN | 200 | UNLINKED | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | video146.bin | /5cfc24b5-f026-457a-a2f0-105112503232/1280x720/video146.bin | 546.56 KB (559,676 bytes) | video/mp2t | UNKNOWN | UNKNOWN | 200 | UNLINKED | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | video147.bin | /5cfc24b5-f026-457a-a2f0-105112503232/1280x720/video147.bin | 532.13 KB (544,901 bytes) | video/mp2t | UNKNOWN | UNKNOWN | 206 | UNLINKED | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | video148.bin | /5cfc24b5-f026-457a-a2f0-105112503232/1280x720/video148.bin | 516.82 KB (529,220 bytes) | video/mp2t | UNKNOWN | UNKNOWN | 200 | UNLINKED | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | video149.bin | /5cfc24b5-f026-457a-a2f0-105112503232/1280x720/video149.bin | 49.51 KB (50,701 bytes) | video/mp2t | UNKNOWN | UNKNOWN | 206 | UNLINKED | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | video474.bin | /5cfc24b5-f026-457a-a2f0-105112503232/1280x720/video474.bin | 381.88 KB (391,040 bytes) | video/mp2t | UNKNOWN | UNKNOWN | 200 | UNLINKED | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | video475.bin | /5cfc24b5-f026-457a-a2f0-105112503232/1280x720/video475.bin | 398.77 KB (408,336 bytes) | video/mp2t | UNKNOWN | UNKNOWN | 200 | UNLINKED | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | video477.bin | /5cfc24b5-f026-457a-a2f0-105112503232/1280x720/video477.bin | 402.99 KB (412,660 bytes) | video/mp2t | UNKNOWN | UNKNOWN | 200 | UNLINKED | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | video478.bin | /5cfc24b5-f026-457a-a2f0-105112503232/1280x720/video478.bin | 96.40 KB (98,709 bytes) | video/mp2t | UNKNOWN | UNKNOWN | 206 | UNLINKED | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | video959.bin | /5cfc24b5-f026-457a-a2f0-105112503232/1280x720/video959.bin | 456.05 KB (466,992 bytes) | video/mp2t | UNKNOWN | UNKNOWN | 200 | UNLINKED | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | video960.bin | /5cfc24b5-f026-457a-a2f0-105112503232/1280x720/video960.bin | 994.16 KB (1,018,020 bytes) | video/mp2t | UNKNOWN | UNKNOWN | 200 | UNLINKED | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | video961.bin | /5cfc24b5-f026-457a-a2f0-105112503232/1280x720/video961.bin | 74.92 KB (76,722 bytes) | video/mp2t | UNKNOWN | UNKNOWN | 206 | UNLINKED | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | video962.bin | /5cfc24b5-f026-457a-a2f0-105112503232/1280x720/video962.bin | 755.67 KB (773,808 bytes) | video/mp2t | UNKNOWN | UNKNOWN | 200 | UNLINKED | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | video963.bin | /5cfc24b5-f026-457a-a2f0-105112503232/1280x720/video963.bin | 661.38 KB (677,253 bytes) | video/mp2t | UNKNOWN | UNKNOWN | 206 | UNLINKED | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | video1226.bin | /5cfc24b5-f026-457a-a2f0-105112503232/1280x720/video1226.bin | 457.15 KB (468,120 bytes) | video/mp2t | UNKNOWN | UNKNOWN | 200 | UNLINKED | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | video1227.bin | /5cfc24b5-f026-457a-a2f0-105112503232/1280x720/video1227.bin | 526.18 KB (538,808 bytes) | video/mp2t | UNKNOWN | UNKNOWN | 200 | UNLINKED | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | video1228.bin | /5cfc24b5-f026-457a-a2f0-105112503232/1280x720/video1228.bin | 578.69 KB (592,576 bytes) | video/mp2t | UNKNOWN | UNKNOWN | 200 | UNLINKED | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | video1229.bin | /5cfc24b5-f026-457a-a2f0-105112503232/1280x720/video1229.bin | 150.52 KB (154,135 bytes) | video/mp2t | UNKNOWN | UNKNOWN | 206 | UNLINKED | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | video1230.bin | /5cfc24b5-f026-457a-a2f0-105112503232/1280x720/video1230.bin | 443.93 KB (454,584 bytes) | video/mp2t | UNKNOWN | UNKNOWN | 200 | UNLINKED | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | video1590.bin | /5cfc24b5-f026-457a-a2f0-105112503232/1280x720/video1590.bin | 595.39 KB (609,684 bytes) | video/mp2t | UNKNOWN | UNKNOWN | 200 | UNLINKED | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | video1591.bin | /5cfc24b5-f026-457a-a2f0-105112503232/1280x720/video1591.bin | 746.86 KB (764,784 bytes) | video/mp2t | UNKNOWN | UNKNOWN | 200 | UNLINKED | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | video1592.bin | /5cfc24b5-f026-457a-a2f0-105112503232/1280x720/video1592.bin | 636.70 KB (651,984 bytes) | video/mp2t | UNKNOWN | UNKNOWN | 200 | UNLINKED | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | video1593.bin | /5cfc24b5-f026-457a-a2f0-105112503232/1280x720/video1593.bin | 650.11 KB (665,708 bytes) | video/mp2t | UNKNOWN | UNKNOWN | 200 | UNLINKED | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | video1890.bin | /5cfc24b5-f026-457a-a2f0-105112503232/1280x720/video1890.bin | 620.36 KB (635,252 bytes) | video/mp2t | UNKNOWN | UNKNOWN | 200 | UNLINKED | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | video1891.bin | /5cfc24b5-f026-457a-a2f0-105112503232/1280x720/video1891.bin | 627.52 KB (642,584 bytes) | video/mp2t | UNKNOWN | UNKNOWN | 200 | UNLINKED | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | video1892.bin | /5cfc24b5-f026-457a-a2f0-105112503232/1280x720/video1892.bin | 726.66 KB (744,104 bytes) | video/mp2t | UNKNOWN | UNKNOWN | 200 | UNLINKED | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | video1893.bin | /5cfc24b5-f026-457a-a2f0-105112503232/1280x720/video1893.bin | 865.46 KB (886,232 bytes) | video/mp2t | UNKNOWN | UNKNOWN | 200 | UNLINKED | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | video1894.bin | /5cfc24b5-f026-457a-a2f0-105112503232/1280x720/video1894.bin | 654.70 KB (670,408 bytes) | video/mp2t | UNKNOWN | UNKNOWN | 200 | UNLINKED | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | video1895.bin | /5cfc24b5-f026-457a-a2f0-105112503232/1280x720/video1895.bin | 614.20 KB (628,937 bytes) | video/mp2t | UNKNOWN | UNKNOWN | 206 | UNLINKED | STRONG_DIRECT_CANDIDATE | NOT_PERFORMED |

### 오류 및 확인 필요 사항

- **MEDIUM / REQUEST_WITHOUT_RESPONSE**: 요청은 기록됐지만 응답이 연결되지 않음; 다음 확인: 실패 이벤트, 타임아웃, 탭 종료 및 수집 경계 이벤트 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조

### 추가 분석이 필요한 내용 및 다음에 필요한 데이터

#### 1. 우선순위 HIGH
- 현재 근거: Manifest가 수집/파싱됨
- 미확인/부족: Manifest 선언 리소스 2268개 중 미관측 2122개; 응답 MIME은 바이트 서명 검증이 아님
- 필요한 데이터:
  - 선언된 하위 리소스 URL과 실제 네트워크 요청 대조
  - 각 리소스의 상태·MIME·Content-Length·Content-Range
  - 리다이렉트 및 요청 ID 연결 정보
- 다음 연쇄 확인:
  - 미관측 리소스가 수집 시간 범위 밖인지 확인
  - 세그먼트 순서와 플레이어/프레임 관계 확인
  - 초기화 세그먼트 및 변형 스트림 관계 확인

### 해석 시 주의사항

- 다운로드 후보 점수/HTTP 응답 성공은 완전한 파일 다운로드 성공을 의미하지 않음.
- Content-Length는 해당 응답의 크기이며 전체 영상 크기와 동일하다고 단정하지 않음.
- HLS/DASH 세그먼트 크기의 합은 미관측 세그먼트·중복·암호화·컨테이너 오버헤드 때문에 전체 영상 크기와 다를 수 있음.
- 코덱·해상도·프레임레이트는 실제 미디어 바이트나 신뢰할 수 있는 메타데이터가 없으면 UNKNOWN으로 둠.
- GOOD 수집 품질은 기본 이벤트 무결성만 뜻하며 모든 미디어 경로의 관측 완전성을 보장하지 않음.

### 원본 JSONL 파일별 읽기 현황

| 파일 | 상태 | 크기 | 줄 수 |
|---|---|---:|---:|
| `events_0001.jsonl` | READ | 2.35 KB (2,410 bytes) | 9 |
| `sites\cokcok33.com\root__114b99709a\events_0001.jsonl` | READ | 600.25 KB (614,654 bytes) | 390 |
| `sites\cokcok33.com\root__114b99709a\events_0002.jsonl` | READ | 351.05 KB (359,479 bytes) | 154 |
| `sites\cokcok33.com\root__7e398273d0\events_0001.jsonl` | READ | 574.71 KB (588,498 bytes) | 329 |
| `sites\cokcok33.com\root__7e398273d0\events_0002.jsonl` | READ | 121.31 KB (124,225 bytes) | 26 |
| `sites\cokcok33.com\root__9a7c761055\events_0001.jsonl` | READ | 546.90 KB (560,028 bytes) | 107 |


## 자동 이슈 인덱스 (V29)

- 감지 이슈: 12개\n- 원본 JSONL 파일 인덱스: 6개\n- 이슈 상세: `analysis/issues/issues.jsonl`\n- 파일 지문: `analysis/issues/file_inventory.json`\n- 이슈는 조사 시작점을 제공하며, 원인 확정이나 원본 이벤트 대체 자료가 아닙니다.\n

## V23 실제 재생 영상 추적 및 다운로드 가능성 진단

실제 다운로드 및 파일 무결성 검증을 수행하지 않았다면 다운로드 성공으로 단정하지 않습니다.

- 확인된 외부 사이트: 1개\n- 탭(Page 객체): 1개\n- 고유 HTTP 페이지 URL: 1개\n- 브라우저 내부 페이지: 0개\n- 알려진 플레이어 placeholder: 0개 (본 영상 후보에서 제외)\n- 플레이어 연결 미디어 후보: 76개\n- `player_source_trace.json`에서 blank 자산 이후 같은 플레이어/프레임의 실제 미디어 요청을 확인하세요.\n\n### BLOB_SOURCE_UNRESOLVED — 콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트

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

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### INSUFFICIENT_MEDIA_EVIDENCE — 콕콕티비: 영화, 드라마, 예능, 애니 무료 다시보기 사이트

- 유형/HTTP: `MEDIA_FILE` / `None`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 현재 기록만으로 다운로드 대상 본 영상임을 입증하지 못함; 성공한 2xx 응답이 확인되지 않았거나 응답 상태가 없음
- 다음에 필요한 확인: 실제 재생 시점의 네트워크 요청·응답 추가 관찰; 광고/미리보기와 본 영상 전환 이벤트 및 플레이어 연결 확인; 요청 실패 원인, 리다이렉트, 접근 제한 및 인증 상태 확인

### BLOB_SOURCE_UNRESOLVED — 한국영화 다시보기 - 콕콕티비

- 유형/HTTP: `SCRIPT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: Blob URL은 브라우저 내부 참조이며 원본 네트워크 미디어 주소를 대신하지 않음
- 다음에 필요한 확인: 동일 페이지·프레임·재생 시간대의 HLS/DASH/MP4 요청과 연결; MediaSource/SourceBuffer 및 세그먼트 관계 확인

### BLOB_SOURCE_UNRESOLVED — 한국영화 다시보기 - 콕콕티비

- 유형/HTTP: `SCRIPT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: Blob URL은 브라우저 내부 참조이며 원본 네트워크 미디어 주소를 대신하지 않음
- 다음에 필요한 확인: 동일 페이지·프레임·재생 시간대의 HLS/DASH/MP4 요청과 연결; MediaSource/SourceBuffer 및 세그먼트 관계 확인

### BLOB_SOURCE_UNRESOLVED — 한국영화 다시보기 - 콕콕티비

- 유형/HTTP: `SCRIPT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: Blob URL은 브라우저 내부 참조이며 원본 네트워크 미디어 주소를 대신하지 않음
- 다음에 필요한 확인: 동일 페이지·프레임·재생 시간대의 HLS/DASH/MP4 요청과 연결; MediaSource/SourceBuffer 및 세그먼트 관계 확인

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 한국영화 다시보기 - 콕콕티비

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 한국영화 다시보기 - 콕콕티비

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 한국영화 다시보기 - 콕콕티비

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 한국영화 다시보기 - 콕콕티비

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 한국영화 다시보기 - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 한국영화 다시보기 - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 한국영화 다시보기 - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 한국영화 다시보기 - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 한국영화 다시보기 - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 한국영화 다시보기 - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 한국영화 다시보기 - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 한국영화 다시보기 - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 한국영화 다시보기 - 콕콕티비

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 한국영화 다시보기 - 콕콕티비

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 한국영화 다시보기 - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 한국영화 다시보기 - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### BLOB_SOURCE_UNRESOLVED — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `SCRIPT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: Blob URL은 브라우저 내부 참조이며 원본 네트워크 미디어 주소를 대신하지 않음
- 다음에 필요한 확인: 동일 페이지·프레임·재생 시간대의 HLS/DASH/MP4 요청과 연결; MediaSource/SourceBuffer 및 세그먼트 관계 확인

### BLOB_SOURCE_UNRESOLVED — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `SCRIPT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: Blob URL은 브라우저 내부 참조이며 원본 네트워크 미디어 주소를 대신하지 않음
- 다음에 필요한 확인: 동일 페이지·프레임·재생 시간대의 HLS/DASH/MP4 요청과 연결; MediaSource/SourceBuffer 및 세그먼트 관계 확인

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### BLOB_SOURCE_UNRESOLVED — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `SCRIPT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: Blob URL은 브라우저 내부 참조이며 원본 네트워크 미디어 주소를 대신하지 않음
- 다음에 필요한 확인: 동일 페이지·프레임·재생 시간대의 HLS/DASH/MP4 요청과 연결; MediaSource/SourceBuffer 및 세그먼트 관계 확인

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `206`
- 플레이어 연결: `UNKNOWN`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님; 플레이어와 미디어 요청의 연결 신뢰도가 낮거나 확인되지 않음
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증; 페이지·프레임·플레이어 ID와 요청 시각을 대조해 연결 근거 확보

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `UNKNOWN`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨; 플레이어와 미디어 요청의 연결 신뢰도가 낮거나 확인되지 않음
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증; 페이지·프레임·플레이어 ID와 요청 시각을 대조해 연결 근거 확보

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `UNKNOWN`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨; 플레이어와 미디어 요청의 연결 신뢰도가 낮거나 확인되지 않음
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증; 페이지·프레임·플레이어 ID와 요청 시각을 대조해 연결 근거 확보

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `PROBABLE`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `PROBABLE`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `PROBABLE`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `UNKNOWN`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님; 플레이어와 미디어 요청의 연결 신뢰도가 낮거나 확인되지 않음
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증; 페이지·프레임·플레이어 ID와 요청 시각을 대조해 연결 근거 확보

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `UNKNOWN`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님; 플레이어와 미디어 요청의 연결 신뢰도가 낮거나 확인되지 않음
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증; 페이지·프레임·플레이어 ID와 요청 시각을 대조해 연결 근거 확보

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `PROBABLE`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `UNKNOWN`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님; 플레이어와 미디어 요청의 연결 신뢰도가 낮거나 확인되지 않음
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증; 페이지·프레임·플레이어 ID와 요청 시각을 대조해 연결 근거 확보

### BLOB_SOURCE_UNRESOLVED — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `SCRIPT` / `200`
- 플레이어 연결: `UNKNOWN`
- 확인된 사항: Blob URL은 브라우저 내부 참조이며 원본 네트워크 미디어 주소를 대신하지 않음; 플레이어와 미디어 요청의 연결 신뢰도가 낮거나 확인되지 않음
- 다음에 필요한 확인: 동일 페이지·프레임·재생 시간대의 HLS/DASH/MP4 요청과 연결; MediaSource/SourceBuffer 및 세그먼트 관계 확인; 페이지·프레임·플레이어 ID와 요청 시각을 대조해 연결 근거 확보

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `UNKNOWN`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님; 플레이어와 미디어 요청의 연결 신뢰도가 낮거나 확인되지 않음
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증; 페이지·프레임·플레이어 ID와 요청 시각을 대조해 연결 근거 확보

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `PROBABLE`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `PROBABLE`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `UNKNOWN`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님; 플레이어와 미디어 요청의 연결 신뢰도가 낮거나 확인되지 않음
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증; 페이지·프레임·플레이어 ID와 요청 시각을 대조해 연결 근거 확보

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `UNKNOWN`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님; 플레이어와 미디어 요청의 연결 신뢰도가 낮거나 확인되지 않음
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증; 페이지·프레임·플레이어 ID와 요청 시각을 대조해 연결 근거 확보

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `PROBABLE`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `PROBABLE`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `UNKNOWN`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님; 플레이어와 미디어 요청의 연결 신뢰도가 낮거나 확인되지 않음
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증; 페이지·프레임·플레이어 ID와 요청 시각을 대조해 연결 근거 확보

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `UNKNOWN`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님; 플레이어와 미디어 요청의 연결 신뢰도가 낮거나 확인되지 않음
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증; 페이지·프레임·플레이어 ID와 요청 시각을 대조해 연결 근거 확보

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `206`
- 플레이어 연결: `UNKNOWN`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님; 플레이어와 미디어 요청의 연결 신뢰도가 낮거나 확인되지 않음
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증; 페이지·프레임·플레이어 ID와 요청 시각을 대조해 연결 근거 확보

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `UNKNOWN`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님; 플레이어와 미디어 요청의 연결 신뢰도가 낮거나 확인되지 않음
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증; 페이지·프레임·플레이어 ID와 요청 시각을 대조해 연결 근거 확보

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `206`
- 플레이어 연결: `UNKNOWN`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님; 플레이어와 미디어 요청의 연결 신뢰도가 낮거나 확인되지 않음
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증; 페이지·프레임·플레이어 ID와 요청 시각을 대조해 연결 근거 확보

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `UNKNOWN`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님; 플레이어와 미디어 요청의 연결 신뢰도가 낮거나 확인되지 않음
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증; 페이지·프레임·플레이어 ID와 요청 시각을 대조해 연결 근거 확보

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `UNKNOWN`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님; 플레이어와 미디어 요청의 연결 신뢰도가 낮거나 확인되지 않음
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증; 페이지·프레임·플레이어 ID와 요청 시각을 대조해 연결 근거 확보

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `UNKNOWN`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님; 플레이어와 미디어 요청의 연결 신뢰도가 낮거나 확인되지 않음
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증; 페이지·프레임·플레이어 ID와 요청 시각을 대조해 연결 근거 확보

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `206`
- 플레이어 연결: `UNKNOWN`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님; 플레이어와 미디어 요청의 연결 신뢰도가 낮거나 확인되지 않음
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증; 페이지·프레임·플레이어 ID와 요청 시각을 대조해 연결 근거 확보

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `UNKNOWN`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님; 플레이어와 미디어 요청의 연결 신뢰도가 낮거나 확인되지 않음
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증; 페이지·프레임·플레이어 ID와 요청 시각을 대조해 연결 근거 확보

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `UNKNOWN`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님; 플레이어와 미디어 요청의 연결 신뢰도가 낮거나 확인되지 않음
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증; 페이지·프레임·플레이어 ID와 요청 시각을 대조해 연결 근거 확보

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `206`
- 플레이어 연결: `UNKNOWN`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님; 플레이어와 미디어 요청의 연결 신뢰도가 낮거나 확인되지 않음
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증; 페이지·프레임·플레이어 ID와 요청 시각을 대조해 연결 근거 확보

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `UNKNOWN`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님; 플레이어와 미디어 요청의 연결 신뢰도가 낮거나 확인되지 않음
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증; 페이지·프레임·플레이어 ID와 요청 시각을 대조해 연결 근거 확보

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `206`
- 플레이어 연결: `UNKNOWN`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님; 플레이어와 미디어 요청의 연결 신뢰도가 낮거나 확인되지 않음
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증; 페이지·프레임·플레이어 ID와 요청 시각을 대조해 연결 근거 확보

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `UNKNOWN`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님; 플레이어와 미디어 요청의 연결 신뢰도가 낮거나 확인되지 않음
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증; 페이지·프레임·플레이어 ID와 요청 시각을 대조해 연결 근거 확보

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `UNKNOWN`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님; 플레이어와 미디어 요청의 연결 신뢰도가 낮거나 확인되지 않음
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증; 페이지·프레임·플레이어 ID와 요청 시각을 대조해 연결 근거 확보

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `UNKNOWN`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님; 플레이어와 미디어 요청의 연결 신뢰도가 낮거나 확인되지 않음
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증; 페이지·프레임·플레이어 ID와 요청 시각을 대조해 연결 근거 확보

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `206`
- 플레이어 연결: `UNKNOWN`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님; 플레이어와 미디어 요청의 연결 신뢰도가 낮거나 확인되지 않음
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증; 페이지·프레임·플레이어 ID와 요청 시각을 대조해 연결 근거 확보

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `UNKNOWN`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님; 플레이어와 미디어 요청의 연결 신뢰도가 낮거나 확인되지 않음
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증; 페이지·프레임·플레이어 ID와 요청 시각을 대조해 연결 근거 확보

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `UNKNOWN`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님; 플레이어와 미디어 요청의 연결 신뢰도가 낮거나 확인되지 않음
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증; 페이지·프레임·플레이어 ID와 요청 시각을 대조해 연결 근거 확보

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `UNKNOWN`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님; 플레이어와 미디어 요청의 연결 신뢰도가 낮거나 확인되지 않음
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증; 페이지·프레임·플레이어 ID와 요청 시각을 대조해 연결 근거 확보

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `UNKNOWN`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님; 플레이어와 미디어 요청의 연결 신뢰도가 낮거나 확인되지 않음
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증; 페이지·프레임·플레이어 ID와 요청 시각을 대조해 연결 근거 확보

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `UNKNOWN`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님; 플레이어와 미디어 요청의 연결 신뢰도가 낮거나 확인되지 않음
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증; 페이지·프레임·플레이어 ID와 요청 시각을 대조해 연결 근거 확보

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `UNKNOWN`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님; 플레이어와 미디어 요청의 연결 신뢰도가 낮거나 확인되지 않음
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증; 페이지·프레임·플레이어 ID와 요청 시각을 대조해 연결 근거 확보

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `UNKNOWN`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님; 플레이어와 미디어 요청의 연결 신뢰도가 낮거나 확인되지 않음
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증; 페이지·프레임·플레이어 ID와 요청 시각을 대조해 연결 근거 확보

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `UNKNOWN`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님; 플레이어와 미디어 요청의 연결 신뢰도가 낮거나 확인되지 않음
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증; 페이지·프레임·플레이어 ID와 요청 시각을 대조해 연결 근거 확보

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `UNKNOWN`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님; 플레이어와 미디어 요청의 연결 신뢰도가 낮거나 확인되지 않음
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증; 페이지·프레임·플레이어 ID와 요청 시각을 대조해 연결 근거 확보

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `200`
- 플레이어 연결: `UNKNOWN`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님; 플레이어와 미디어 요청의 연결 신뢰도가 낮거나 확인되지 않음
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증; 페이지·프레임·플레이어 ID와 요청 시각을 대조해 연결 근거 확보

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 우상 다시보기 (초고화질) - 콕콕티비

- 유형/HTTP: `MEDIA_DATA` / `206`
- 플레이어 연결: `UNKNOWN`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님; 플레이어와 미디어 요청의 연결 신뢰도가 낮거나 확인되지 않음
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증; 페이지·프레임·플레이어 ID와 요청 시각을 대조해 연결 근거 확보

## V23 썸네일 및 광고/탭 분석

- 썸네일/이미지/트랙 참조: 208개
- 플레이어 내부 광고/스킵/소스 전환 후보: 0개
- 탭/광고 흐름 이벤트: 505개
- 주의: 이미지 요청 관측은 이미지 바이트 저장 완료를 뜻하지 않으며, VTT cue 및 sprite 좌표 파싱 여부는 개별 증거로 확인해야 합니다.
