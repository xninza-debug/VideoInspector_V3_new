# VideoInspector V3 분석 보고서

- 이벤트: 3667
- 사이트: 2
- 페이지/탭: 7
- 프레임: 11
- Player: 43
- 관측 리소스 인벤토리: 942
- 리소스 유형: {'TEXT_RESOURCE': 32, 'STYLE': 71, 'FONT': 26, 'SCRIPT': 160, 'IMAGE': 572, 'API_OR_JSON': 35, 'UNKNOWN': 15, 'MEDIA_MANIFEST': 8, 'SUBTITLE': 15, 'MEDIA_DATA': 6, 'PLAYER_PLACEHOLDER': 2}
- 미디어 후보 요청: 22
- 응답 단독 미디어 후보: 0
- 실패 요청: 43
- 수집 품질: REVIEW
- Manifest 분석: {'manifest_count': 6, 'parsed_manifest_count': 6, 'player_linked_manifest_count': 6, 'media_mime_supported_resource_count': 0, 'non_media_resource_count': 45, 'byte_signature_verified_count': 0, 'note': 'V16 records browser-observed response metadata; it does not capture media segment bodies or claim byte-signature verification.'}
- 감사 경고: ['REQUESTS_WITHOUT_TERMINAL_EVENT', 'TRANSIENT_PLAYER_NAVIGATION_SKIPS']
- PlayerObserver hard errors: 0
- Navigation-skip events: 1

## 사이트

- `av19t.com`
- `p.nnvivi.site`

## 미디어 요청 상위 후보

- `MEDIA_MANIFEST` `200` `https://k.vdnext.com/cast2/d0f7e7d8e8c3f4c6f4f94b8ca8268dc9/v.html?tok=XH9a7Uiu02Arf6fOWvIsog&exp=1796625697` — PROBABLE / file_name=v.html / size=UNKNOWN / page_title=윤서준 / page_site=av19t.com / source_host=k.vdnext.com / player_context_duration=31:58 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-fa53800feae8f39a
- `MEDIA_MANIFEST` `200` `https://k.vdnext.com/cast2/d0f7e7d8e8c3f4c6f4f94b8ca8268dc9/v.html?tok=WhFyltloPqrYAGZRkiz8gg&exp=1796625700` — PROBABLE / file_name=v.html / size=UNKNOWN / page_title=윤서준 / page_site=p.nnvivi.site / source_host=k.vdnext.com / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=None
- `MEDIA_DATA` `None` `blob:https://p.nnvivi.site/81f141ee-8b4c-490d-849c-b61b0d203f35` — INFERRED / file_name=81f141ee-8b4c-490d-849c-b61b0d203f35 / size=UNKNOWN / page_title=윤서준 / page_site=av19t.com / source_host= / player_context_duration=31:58 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-fa53800feae8f39a
- `SCRIPT` `200` `blob:https://p.nnvivi.site/1edcf1f7-5fe1-4a99-b162-cbca310fd068` — PROBABLE / file_name=1edcf1f7-5fe1-4a99-b162-cbca310fd068 / size=404.30 KB (414,002 bytes) / page_title=윤서준 / page_site=av19t.com / source_host= / player_context_duration=31:58 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-fa53800feae8f39a
- `PLAYER_PLACEHOLDER` `206` `https://cdn.plyr.io/static/blank.mp4` — CONFIRMED / file_name=blank.mp4 / size=1.74 KB (1,777 bytes) / page_title=Loading https://av19t.com/bbs/best.php / page_site=av19t.com / source_host=cdn.plyr.io / player_context_duration=31:58 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-fa53800feae8f39a
- `MEDIA_MANIFEST` `200` `https://k.vdnext.com/cast2/6ff25351c6f12cdbab7141db0500b0a5/v.html?tok=6UCLLC5JHx0mlBe33s8NYg&exp=1796625749` — PROBABLE / file_name=v.html / size=UNKNOWN / page_title=우리 둘만 보자던 놈 / page_site=av19t.com / source_host=k.vdnext.com / player_context_duration=3:13 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-1bae09640f9070a7
- `MEDIA_DATA` `None` `blob:https://p.nnvivi.site/91fe4373-02d8-4b2f-b1ae-103a30ca8205` — INFERRED / file_name=91fe4373-02d8-4b2f-b1ae-103a30ca8205 / size=UNKNOWN / page_title=우리 둘만 보자던 놈 / page_site=av19t.com / source_host= / player_context_duration=3:13 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-1bae09640f9070a7
- `SCRIPT` `200` `blob:https://p.nnvivi.site/6a638cb9-059a-4012-b507-680c319fa63a` — PROBABLE / file_name=6a638cb9-059a-4012-b507-680c319fa63a / size=404.30 KB (414,002 bytes) / page_title=우리 둘만 보자던 놈 / page_site=av19t.com / source_host= / player_context_duration=3:13 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-1bae09640f9070a7
- `MEDIA_MANIFEST` `200` `https://k.vdnext.com/cast2/6ff25351c6f12cdbab7141db0500b0a5/v.html?tok=avlBW7pHdp9VRKnCoLy06Q&exp=1796625756` — PROBABLE / file_name=v.html / size=UNKNOWN / page_title=우리 둘만 보자던 놈 / page_site=p.nnvivi.site / source_host=k.vdnext.com / player_context_duration=3:13 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-24c73ac8d3bbaf95
- `PLAYER_PLACEHOLDER` `206` `https://cdn.plyr.io/static/blank.mp4` — CONFIRMED / file_name=blank.mp4 / size=1.74 KB (1,777 bytes) / page_title=Loading https://av19t.com/bbs/search.php?sfl=wr_subject%7C%7Cwr_content&sop=and&rows=24&onetable=&page=1&stx=%EC%B9%B4%EC%82%AC%EB%B3%B4%EB%82%98 / page_site=av19t.com / source_host=cdn.plyr.io / player_context_duration=3:13 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-1bae09640f9070a7
- `MEDIA_MANIFEST` `200` `https://k.vdnext.com/n6/vod/ab9501484e9508a65c5ea97ab63efa73/ming.html?tok=LFngrXIdWgZ2rwpXuatg8g&exp=1796639890` — PROBABLE / file_name=ming.html / size=UNKNOWN / page_title=온동네방네 여자들을 후리고 다니는 카사노바 남-276 / page_site=av19t.com / source_host=k.vdnext.com / player_context_duration=10:30 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-c65b4c6f414c788a
- `MEDIA_DATA` `None` `blob:https://p.nnvivi.site/9f321a2c-fe30-437f-a52f-bd0376b083f2` — INFERRED / file_name=9f321a2c-fe30-437f-a52f-bd0376b083f2 / size=UNKNOWN / page_title=온동네방네 여자들을 후리고 다니는 카사노바 남-276 / page_site=av19t.com / source_host= / player_context_duration=10:30 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-c65b4c6f414c788a
- `MEDIA_MANIFEST` `200` `https://k.vdnext.com/n6/vod/ab9501484e9508a65c5ea97ab63efa73/ming.html?tok=LFngrXIdWgZ2rwpXuatg8g&exp=1796639890` — PROBABLE / file_name=ming.html / size=UNKNOWN / page_title=온동네방네 여자들을 후리고 다니는 카사노바 남-276 / page_site=p.nnvivi.site / source_host=k.vdnext.com / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-b27597853bf9fd0e
- `SCRIPT` `200` `blob:https://p.nnvivi.site/860d899d-3bfd-45b3-bfbe-46b265222eec` — PROBABLE / file_name=860d899d-3bfd-45b3-bfbe-46b265222eec / size=539.82 KB (552,777 bytes) / page_title=온동네방네 여자들을 후리고 다니는 카사노바 남-276 / page_site=av19t.com / source_host= / player_context_duration=10:30 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-c65b4c6f414c788a
- `MEDIA_DATA` `None` `blob:https://p.nnvivi.site/35f5eed4-0a46-43ab-8d4e-184c8b5381d6` — INFERRED / file_name=35f5eed4-0a46-43ab-8d4e-184c8b5381d6 / size=UNKNOWN / page_title=온동네방네 여자들을 후리고 다니는 카사노바 남-276 / page_site=p.nnvivi.site / source_host= / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-b27597853bf9fd0e
- `SCRIPT` `None` `blob:https://p.nnvivi.site/c4d194c1-16bf-43f5-94a3-6440050d685d` — INFERRED / file_name=c4d194c1-16bf-43f5-94a3-6440050d685d / size=UNKNOWN / page_title=UNKNOWN / page_site= / source_host= / player_context_duration=UNKNOWN / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-b27597853bf9fd0e
- `MEDIA_MANIFEST` `200` `https://k.vdnext.com/n6/jm/v/cf0313e0eagogo/script.html?tok=zdcPoBksI4yZYpShujeX4A&exp=1796639937` — PROBABLE / file_name=script.html / size=UNKNOWN / page_title=온동네방네 여자들을 후리고 다니는 카사노바 남-362 / page_site=av19t.com / source_host=k.vdnext.com / player_context_duration=15:41 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-f269edc4dd1be911
- `MEDIA_DATA` `None` `blob:https://p.nnvivi.site/736fbc85-533e-48b9-9790-d992b39cc8ff` — INFERRED / file_name=736fbc85-533e-48b9-9790-d992b39cc8ff / size=UNKNOWN / page_title=온동네방네 여자들을 후리고 다니는 카사노바 남-362 / page_site=av19t.com / source_host= / player_context_duration=15:41 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-f269edc4dd1be911
- `SCRIPT` `200` `blob:https://p.nnvivi.site/324a743a-23ec-4a78-aee9-48ebd83186d5` — PROBABLE / file_name=324a743a-23ec-4a78-aee9-48ebd83186d5 / size=539.82 KB (552,777 bytes) / page_title=온동네방네 여자들을 후리고 다니는 카사노바 남-362 / page_site=av19t.com / source_host= / player_context_duration=15:41 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-f269edc4dd1be911
- `MEDIA_MANIFEST` `200` `https://k.vdnext.com/n6/jm/v/cf0313e0eagogo/script.html?tok=6B5FOpPQk7toN0e0VKtgnQ&exp=1796639938` — PROBABLE / file_name=script.html / size=UNKNOWN / page_title=온동네방네 여자들을 후리고 다니는 카사노바 남-362 / page_site=p.nnvivi.site / source_host=k.vdnext.com / player_context_duration=15:41 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=MANIFEST_CANDIDATE / player=player-4741fe01cd0241cd
- `MEDIA_DATA` `None` `blob:https://p.nnvivi.site/7de94681-398e-4d43-9cf6-efc2034bfe73` — INFERRED / file_name=7de94681-398e-4d43-9cf6-efc2034bfe73 / size=UNKNOWN / page_title=온동네방네 여자들을 후리고 다니는 카사노바 남-362 / page_site=p.nnvivi.site / source_host= / player_context_duration=15:41 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=WEAK_CANDIDATE / player=player-4741fe01cd0241cd
- `SCRIPT` `200` `blob:https://p.nnvivi.site/85c2084e-af93-438f-a77f-9500bb77c1ac` — PROBABLE / file_name=85c2084e-af93-438f-a77f-9500bb77c1ac / size=539.82 KB (552,777 bytes) / page_title=온동네방네 여자들을 후리고 다니는 카사노바 남-362 / page_site=p.nnvivi.site / source_host= / player_context_duration=15:41 / ad_review=NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION / download=NOT_CANDIDATE / player=player-4741fe01cd0241cd

## Player

- `player-7f866c8894a04a57` frame=frame-000001 src=`https://k.vdnext.com/cast2/6684369c21cd57d9509aa9cc67769b80/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-dd8b47e09f4f0fcf` frame=frame-000001 src=`https://k.vdnext.com/cast2/3308a1234b60e896cf36fdb4a3e6468e/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-2cf6edc2b51bb568` frame=frame-000001 src=`https://k.vdnext.com/cast2/0d9b34fe6776dcce2eeddce60460575f/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-568288acbe320e81` frame=frame-000001 src=`https://k.vdnext.com/cast2/d37e3b912d604c7dc64d5ec9b525d704/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-49c73d271ffd7e8c` frame=frame-000001 src=`https://k.vdnext.com/cast2/8b5050b5fc93793f2e6dcc0f47b8fc70/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-94f2e120340caf2c` frame=frame-000001 src=`https://k.vdnext.com/cast2/ecbb1c95cc257305a981ef3fb14c06f5/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-4a341cfec1cf7a8f` frame=frame-000001 src=`https://k.vdnext.com/cast2/4cfd90559a8d2e1bead42f00437ad9e8/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-eb22bbe718a4adc8` frame=frame-000001 src=`https://k.vdnext.com/cast2/3c6cec061dc26da9da95ed5763a596e7/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-ec98c9cbca8f0111` frame=frame-000001 src=`https://k.vdnext.com/cast2/4c52a2a7c13e41cd9d2a7669599291f9/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-9b26877165929e56` frame=frame-000001 src=`https://k.vdnext.com/cast2/a52948a942feedf25c245318593ad279/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-358e10566bd96e95` frame=frame-000001 src=`https://k.vdnext.com/cast2/c9c19b381311f932bd885cd61b367605/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-f387e8c05dffc6f5` frame=frame-000001 src=`https://k.vdnext.com/cast2/0879a3313d909c7eb9776ef601ed5915/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-fa53800feae8f39a` frame=frame-000002 src=`blob:https://p.nnvivi.site/81f141ee-8b4c-490d-849c-b61b0d203f35` duration=None currentTime=0 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['Hls.js', 'Plyr']
- `player-1bae09640f9070a7` frame=frame-000004 src=`blob:https://p.nnvivi.site/91fe4373-02d8-4b2f-b1ae-103a30ca8205` duration=193.6 currentTime=121.829286 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['Hls.js', 'Plyr']
- `player-24c73ac8d3bbaf95` frame=frame-000005 src=`blob:https://p.nnvivi.site/dc7061d7-591c-4327-80b9-ca8475bc191e` duration=193.6 currentTime=0 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['Hls.js', 'Plyr']
- `player-96d02c25c38ffe52` frame=frame-000006 src=`https://k.vdnext.com/cast2/12cb5c1428f68e5d5070c04654ba9ad7/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-007fb7542332e227` frame=frame-000006 src=`https://k.vdnext.com/cast2/62d306e3bc2a676f767f94e0bb7b5a3d/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-c052fa7fa9b12436` frame=frame-000006 src=`https://k.vdnext.com/cast2/9ec6c8d32675b6cd3ddb2ee7e999f2de/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-82627ce28ab467eb` frame=frame-000006 src=`https://k.vdnext.com/cast2/b3eef71f21b185a961a317a9eaea677a/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-10c5aecfc90ab5fe` frame=frame-000006 src=`https://k.vdnext.com/cast2/ad416c028eac63ad6cccd35e87d33756/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-a303ea6d9e3685ad` frame=frame-000006 src=`https://k.vdnext.com/cast2/c54a103176ef7ff29c0ab6aacd45baf2/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-9583fdb870c5b36d` frame=frame-000006 src=`https://k.vdnext.com/cast2/1951364304505d4c3222a3bc7e36ba46/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-af23747ccd48e199` frame=frame-000006 src=`https://k.vdnext.com/cast2/2e37ed131eeaf380e5976e6323c82880/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-a9d5dc632c930b31` frame=frame-000006 src=`https://k.vdnext.com/cast2/fea6158aa5e9ffc8725a7b0fa0d2d4c5/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-fb0598a4fff4ef07` frame=frame-000006 src=`https://k.vdnext.com/cast2/ca66396797cbf97a2d932b1adb50588b/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-3ec5b88b9e9eeaa0` frame=frame-000006 src=`https://k.vdnext.com/cast2/92939c81c8e2fb37aa606391cbba9d5a/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-8d20de184ae80f77` frame=frame-000006 src=`https://k.vdnext.com/cast2/01f0bc1f1573941b20d9edfef4b5ae78/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-c65b4c6f414c788a` frame=frame-000007 src=`blob:https://p.nnvivi.site/9f321a2c-fe30-437f-a52f-bd0376b083f2` duration=630.52 currentTime=498.765507 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['Hls.js', 'Plyr']
- `player-b27597853bf9fd0e` frame=frame-000008 src=`blob:https://p.nnvivi.site/35f5eed4-0a46-43ab-8d4e-184c8b5381d6` duration=None currentTime=0 role=UNKNOWN visibility=visible detected=['Hls.js', 'Plyr']
- `player-9c6e94f5a145f9f3` frame=frame-000009 src=`https://k.vdnext.com/cast2/6950fbca910cbb2b956dc164c04543e8/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-439893309ae2b411` frame=frame-000009 src=`https://k.vdnext.com/cast2/847e66219ece2ce4742101e6e7608bae/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-4befe7c45b036e40` frame=frame-000009 src=`https://k.vdnext.com/cast2/23da5d681780fef33b9ba02c2dd502cd/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-2363020bb474a374` frame=frame-000009 src=`https://k.vdnext.com/cast2/fe521f1730098fae688573089d0404ad/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-a4ff5ea053b5f574` frame=frame-000009 src=`https://k.vdnext.com/cast2/570b817b1dfdf533680602914e56059e/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-d74690b78ce23e3e` frame=frame-000009 src=`https://k.vdnext.com/cast2/65692aa755f080c0f2773f81d50f801e/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-54d3dd0793089b49` frame=frame-000009 src=`https://k.vdnext.com/cast2/2225dad711978675ccfc287bd66c9150/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-bf4d99ce573fb5ef` frame=frame-000009 src=`https://k.vdnext.com/cast2/028afdcb4f178e4c6711a6d88d21c0d7/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-87ef8a59fc5f9452` frame=frame-000009 src=`https://k.vdnext.com/cast2/c2c85f4df25d8bbaffef2cfe218b4a2f/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-c23106f741bc33c8` frame=frame-000009 src=`https://k.vdnext.com/cast2/2aa74f551a80bff7e680a064597d5768/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-b4830f10bb17ea46` frame=frame-000009 src=`https://k.vdnext.com/cast2/f1b1763b77820d3967441483a9e699f0/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-a2bf51f90e65f6dc` frame=frame-000009 src=`https://k.vdnext.com/cast2/fe79ff670b45346061859b489fce4379/preview.gif` duration=None currentTime=0 role=PREVIEW visibility=visible detected=[]
- `player-f269edc4dd1be911` frame=frame-000010 src=`blob:https://p.nnvivi.site/736fbc85-533e-48b9-9790-d992b39cc8ff` duration=941.6666969999987 currentTime=652.524368 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['Hls.js', 'Plyr']
- `player-4741fe01cd0241cd` frame=frame-000011 src=`blob:https://p.nnvivi.site/7de94681-398e-4d43-9cf6-efc2034bfe73` duration=941.6666969999987 currentTime=0 role=MAIN_VIDEO_CANDIDATE visibility=visible detected=['Hls.js', 'Plyr']

## 팝업/새 페이지 관계

- `page-00001` → `page-00004` `https://av19t.com/korea/54134` (CONFIRMED)
- `page-00001` → `page-00004` `https://av19t.com/korea/54134` (CONFIRMED)
- `page-00001` → `page-00006` `https://av19t.com/korea/17492` (CONFIRMED)
- `page-00001` → `page-00006` `https://av19t.com/korea/17492` (CONFIRMED)

## 패턴

- 반복 URL: 200
- 연속 번호 후보: 135
- MIME 종류: 18

## 수집 감사

- request=942 response=903
- request without response=39
- response without request=0
- request states={'FINISHED': 885, 'NO_RESPONSE_OR_TERMINAL_EVENT': 11, 'FAILED': 43, 'RESPONSE_RECEIVED_NO_FINISH_EVENT': 3}
- sequence gaps=0
- parse errors=0
- PlayerObserver hard errors=0
- navigation skips=1


## 분석 범위 및 완료 상태

- 전체 상태: **REVIEW_REQUIRED**
- 원본 JSONL: 31/31개 읽음
- 파싱 이벤트: 3,667개
- 원본 파일 용량: 7.72 MB (8,099,682 bytes)
- JSON 파싱 오류: 0개
- Sequence 누락/중복/공백: 0 / 0 / 0

### 분석 항목별 상태

- **COMPLETE** — 원본 JSONL 파일 읽기: {"files_found": 31, "files_read": 31, "events_parsed": 3667, "bytes_read_from_files": 8099682, "line_count_including_blank": 3667}
- **COMPLETE** — JSON 파싱: {"errors": 0}
- **COMPLETE** — 이벤트 순서/중복 검증: {"sequence_gaps": 0, "duplicate_sequence_values": 0, "events_without_sequence": 0}
- **PARTIAL** — 네트워크 요청·응답 상관관계: {"requests": 942, "responses": 903}
- **COMPLETE** — 플레이어 및 Manifest 분석: {"players": 43, "manifest_count": 6, "parsed_manifests": 6}
- **NOT_PERFORMED** — 실제 파일 바이트/무결성 검증: {"reason": "V19/V20 관찰 데이터에는 미디어 세그먼트 본문 및 완성 파일 바이트 검증이 포함되지 않음"}
- **NOT_PERFORMED** — 실제 다운로드 실행: {"reason": "분석 단계에서는 다운로드 실행 여부를 검증하지 않음"}

### 사이트 보호/접근 제한 징후

- 관측 문자열: disable-devtool
- 관련 이벤트 수: 24
- 주의: 보호 기능의 존재 정황이며, 자동화 감지 또는 차단 원인을 단정하지 않습니다. 우회/비활성화는 수행하지 않습니다.

### 실제 영상/미디어 파일 정보

| 구분 | 파일명 | URL 경로 | 크기 | MIME | 코덱 | 해상도 | HTTP | 플레이어 | 후보 판정 | 실제 다운로드 테스트 |
|---|---|---|---:|---|---|---|---:|---|---|---|
| MEDIA_MANIFEST | v.html | /cast2/d0f7e7d8e8c3f4c6f4f94b8ca8268dc9/v.html | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-fa53800feae8f39a | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | v.html | /cast2/d0f7e7d8e8c3f4c6f4f94b8ca8268dc9/v.html | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | UNLINKED | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 81f141ee-8b4c-490d-849c-b61b0d203f35 | https://p.nnvivi.site/81f141ee-8b4c-490d-849c-b61b0d203f35 | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | player-fa53800feae8f39a | WEAK_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | v.html | /cast2/6ff25351c6f12cdbab7141db0500b0a5/v.html | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-1bae09640f9070a7 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 91fe4373-02d8-4b2f-b1ae-103a30ca8205 | https://p.nnvivi.site/91fe4373-02d8-4b2f-b1ae-103a30ca8205 | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | player-1bae09640f9070a7 | WEAK_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | v.html | /cast2/6ff25351c6f12cdbab7141db0500b0a5/v.html | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-24c73ac8d3bbaf95 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | ming.html | /n6/vod/ab9501484e9508a65c5ea97ab63efa73/ming.html | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-c65b4c6f414c788a | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 9f321a2c-fe30-437f-a52f-bd0376b083f2 | https://p.nnvivi.site/9f321a2c-fe30-437f-a52f-bd0376b083f2 | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | player-c65b4c6f414c788a | WEAK_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | ming.html | /n6/vod/ab9501484e9508a65c5ea97ab63efa73/ming.html | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-b27597853bf9fd0e | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 35f5eed4-0a46-43ab-8d4e-184c8b5381d6 | https://p.nnvivi.site/35f5eed4-0a46-43ab-8d4e-184c8b5381d6 | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | player-b27597853bf9fd0e | WEAK_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | script.html | /n6/jm/v/cf0313e0eagogo/script.html | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-f269edc4dd1be911 | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 736fbc85-533e-48b9-9790-d992b39cc8ff | https://p.nnvivi.site/736fbc85-533e-48b9-9790-d992b39cc8ff | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | player-f269edc4dd1be911 | WEAK_CANDIDATE | NOT_PERFORMED |
| MEDIA_MANIFEST | script.html | /n6/jm/v/cf0313e0eagogo/script.html | UNKNOWN | application/vnd.apple.mpegurl | UNKNOWN | UNKNOWN | 200 | player-4741fe01cd0241cd | MANIFEST_CANDIDATE | NOT_PERFORMED |
| MEDIA_DATA | 7de94681-398e-4d43-9cf6-efc2034bfe73 | https://p.nnvivi.site/7de94681-398e-4d43-9cf6-efc2034bfe73 | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | player-4741fe01cd0241cd | WEAK_CANDIDATE | NOT_PERFORMED |

### 오류 및 확인 필요 사항

- **MEDIUM / SITE_PROTECTION_INTERSTITIAL_INDICATED**: 페이지 이벤트에 anti-devtool/protection interstitial 관련 문자열이 관측됨. 이것만으로 차단 원인이나 자동화 감지 여부를 확정하지 않음.; 다음 확인: 사이트가 정상 페이지 접근을 허용하는지 수동 확인. 보호 기능 우회나 비활성화는 수행하지 않음.
- **MEDIUM / REQUEST_WITHOUT_RESPONSE**: 요청은 기록됐지만 응답이 연결되지 않음; 다음 확인: 실패 이벤트, 타임아웃, 탭 종료 및 수집 경계 이벤트 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조
- **MEDIUM / NETWORK_REQUEST_FAILED**: 원인 세부값 미수집; 다음 확인: 동일 요청의 직전 request 이벤트와 실패 사유 필드 대조

### 추가 분석이 필요한 내용 및 다음에 필요한 데이터

#### 1. 우선순위 HIGH
- 현재 근거: Manifest가 수집/파싱됨
- 미확인/부족: Manifest 선언 리소스 2421개 중 미관측 2370개; 응답 MIME은 바이트 서명 검증이 아님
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
| `events_0001.jsonl` | READ | 55.17 KB (56,496 bytes) | 90 |
| `sites\av19t.com\bbs_best.php__0c0ffd59a8\events_0001.jsonl` | READ | 175.66 KB (179,879 bytes) | 77 |
| `sites\av19t.com\bbs_best.php__30fa16b8a8\events_0001.jsonl` | READ | 600.08 KB (614,478 bytes) | 290 |
| `sites\av19t.com\bbs_best.php__30fa16b8a8\events_0002.jsonl` | READ | 2.29 KB (2,343 bytes) | 1 |
| `sites\av19t.com\bbs_best.php__335fae254f\events_0001.jsonl` | READ | 272.51 KB (279,055 bytes) | 214 |
| `sites\av19t.com\bbs_best.php__b734f1ee85\events_0001.jsonl` | READ | 318.88 KB (326,536 bytes) | 102 |
| `sites\av19t.com\bbs_search.php__081317211f\events_0001.jsonl` | READ | 213.11 KB (218,220 bytes) | 90 |
| `sites\av19t.com\bbs_search.php__2a1a2c52a0\events_0001.jsonl` | READ | 219.75 KB (225,024 bytes) | 122 |
| `sites\av19t.com\bbs_search.php__4f078a93b5\events_0001.jsonl` | READ | 392.55 KB (401,971 bytes) | 197 |
| `sites\av19t.com\bbs_search.php__5a280d6c3d\events_0001.jsonl` | READ | 38.08 KB (38,989 bytes) | 23 |
| `sites\av19t.com\bbs_search.php__76af279edf\events_0001.jsonl` | READ | 70.75 KB (72,452 bytes) | 36 |
| `sites\av19t.com\bbs_search.php__97ae5ed00b\events_0001.jsonl` | READ | 222.13 KB (227,465 bytes) | 132 |
| `sites\av19t.com\bbs_search.php__aefed8ab98\events_0001.jsonl` | READ | 96.07 KB (98,373 bytes) | 50 |
| `sites\av19t.com\bbs_search.php__c3492f95d5\events_0001.jsonl` | READ | 116.61 KB (119,404 bytes) | 45 |
| `sites\av19t.com\bbs_search.php__ec93ef0854\events_0001.jsonl` | READ | 177.38 KB (181,638 bytes) | 92 |
| `sites\av19t.com\korea_109665__de3e6c9dbc\events_0001.jsonl` | READ | 471.39 KB (482,704 bytes) | 306 |
| `sites\av19t.com\korea_109665__de3e6c9dbc\events_0002.jsonl` | READ | 590.80 KB (604,983 bytes) | 132 |
| `sites\av19t.com\korea_109665__de3e6c9dbc\events_0003.jsonl` | READ | 435.47 KB (445,920 bytes) | 183 |
| `sites\av19t.com\korea_109837__f452ac0a1d\events_0001.jsonl` | READ | 599.31 KB (613,689 bytes) | 342 |
| `sites\av19t.com\korea_109837__f452ac0a1d\events_0002.jsonl` | READ | 48.34 KB (49,496 bytes) | 24 |
| `sites\av19t.com\korea_109837__f452ac0a1d\events_0003.jsonl` | READ | 785.84 KB (804,696 bytes) | 1 |
| `sites\av19t.com\korea_109837__f452ac0a1d\events_0004.jsonl` | READ | 231.08 KB (236,624 bytes) | 107 |
| `sites\av19t.com\korea_17492__c3acb00cb3\events_0001.jsonl` | READ | 599.14 KB (613,523 bytes) | 349 |
| `sites\av19t.com\korea_17492__c3acb00cb3\events_0002.jsonl` | READ | 108.87 KB (111,479 bytes) | 34 |
| `sites\av19t.com\korea_54134__9d78b052cc\events_0001.jsonl` | READ | 593.69 KB (607,938 bytes) | 345 |
| `sites\av19t.com\korea_54134__9d78b052cc\events_0002.jsonl` | READ | 72.78 KB (74,525 bytes) | 32 |
| `sites\av19t.com\root__cfc9cc12e2\events_0001.jsonl` | READ | 37.82 KB (38,730 bytes) | 34 |
| `sites\p.nnvivi.site\player.php__5f09f8e98a\events_0001.jsonl` | READ | 68.63 KB (70,275 bytes) | 47 |
| `sites\p.nnvivi.site\player.php__647931b311\events_0001.jsonl` | READ | 120.11 KB (122,995 bytes) | 65 |
| `sites\p.nnvivi.site\player.php__ede40a813c\events_0001.jsonl` | READ | 75.63 KB (77,448 bytes) | 47 |
| `sites\p.nnvivi.site\player.php__f170720a9e\events_0001.jsonl` | READ | 99.94 KB (102,334 bytes) | 58 |


## 자동 이슈 인덱스 (V29)

- 감지 이슈: 851개\n- 원본 JSONL 파일 인덱스: 31개\n- 이슈 상세: `analysis/issues/issues.jsonl`\n- 파일 지문: `analysis/issues/file_inventory.json`\n- 이슈는 조사 시작점을 제공하며, 원인 확정이나 원본 이벤트 대체 자료가 아닙니다.\n

## V23 실제 재생 영상 추적 및 다운로드 가능성 진단

실제 다운로드 및 파일 무결성 검증을 수행하지 않았다면 다운로드 성공으로 단정하지 않습니다.

- 확인된 외부 사이트: 2개\n- 탭(Page 객체): 7개\n- 고유 HTTP 페이지 URL: 3개\n- 브라우저 내부 페이지: 4개\n- 알려진 플레이어 placeholder: 2개 (본 영상 후보에서 제외)\n- 플레이어 연결 미디어 후보: 13개\n- `player_source_trace.json`에서 blank 자산 이후 같은 플레이어/프레임의 실제 미디어 요청을 확인하세요.\n\n### STREAM_CANDIDATE_VALIDATION_REQUIRED — 윤서준

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 윤서준

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `UNKNOWN`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨; 플레이어와 미디어 요청의 연결 신뢰도가 낮거나 확인되지 않음
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증; 페이지·프레임·플레이어 ID와 요청 시각을 대조해 연결 근거 확보

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 윤서준

- 유형/HTTP: `MEDIA_DATA` / `None`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님; 성공한 2xx 응답이 확인되지 않았거나 응답 상태가 없음
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증; 요청 실패 원인, 리다이렉트, 접근 제한 및 인증 상태 확인

### BLOB_SOURCE_UNRESOLVED — 윤서준

- 유형/HTTP: `SCRIPT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: Blob URL은 브라우저 내부 참조이며 원본 네트워크 미디어 주소를 대신하지 않음
- 다음에 필요한 확인: 동일 페이지·프레임·재생 시간대의 HLS/DASH/MP4 요청과 연결; MediaSource/SourceBuffer 및 세그먼트 관계 확인

### PLAYER_PLACEHOLDER_NOT_TITLE_VIDEO — Loading https://av19t.com/bbs/best.php

- 유형/HTTP: `PLAYER_PLACEHOLDER` / `206`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 알려진 Plyr blank 초기화/빈 상태용 자산으로 분류됨
- 다음에 필요한 확인: 동일 플레이어의 이후 HLS/DASH/MP4 요청을 player_source_trace.json에서 확인

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 우리 둘만 보자던 놈

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 우리 둘만 보자던 놈

- 유형/HTTP: `MEDIA_DATA` / `None`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님; 성공한 2xx 응답이 확인되지 않았거나 응답 상태가 없음
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증; 요청 실패 원인, 리다이렉트, 접근 제한 및 인증 상태 확인

### BLOB_SOURCE_UNRESOLVED — 우리 둘만 보자던 놈

- 유형/HTTP: `SCRIPT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: Blob URL은 브라우저 내부 참조이며 원본 네트워크 미디어 주소를 대신하지 않음
- 다음에 필요한 확인: 동일 페이지·프레임·재생 시간대의 HLS/DASH/MP4 요청과 연결; MediaSource/SourceBuffer 및 세그먼트 관계 확인

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 우리 둘만 보자던 놈

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### PLAYER_PLACEHOLDER_NOT_TITLE_VIDEO — Loading https://av19t.com/bbs/search.php?sfl=wr_subject%7C%7Cwr_content&sop=and&rows=24&onetable=&page=1&stx=%EC%B9%B4%EC%82%AC%EB%B3%B4%EB%82%98

- 유형/HTTP: `PLAYER_PLACEHOLDER` / `206`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 알려진 Plyr blank 초기화/빈 상태용 자산으로 분류됨
- 다음에 필요한 확인: 동일 플레이어의 이후 HLS/DASH/MP4 요청을 player_source_trace.json에서 확인

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 온동네방네 여자들을 후리고 다니는 카사노바 남-276

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 온동네방네 여자들을 후리고 다니는 카사노바 남-276

- 유형/HTTP: `MEDIA_DATA` / `None`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님; 성공한 2xx 응답이 확인되지 않았거나 응답 상태가 없음
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증; 요청 실패 원인, 리다이렉트, 접근 제한 및 인증 상태 확인

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 온동네방네 여자들을 후리고 다니는 카사노바 남-276

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### BLOB_SOURCE_UNRESOLVED — 온동네방네 여자들을 후리고 다니는 카사노바 남-276

- 유형/HTTP: `SCRIPT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: Blob URL은 브라우저 내부 참조이며 원본 네트워크 미디어 주소를 대신하지 않음
- 다음에 필요한 확인: 동일 페이지·프레임·재생 시간대의 HLS/DASH/MP4 요청과 연결; MediaSource/SourceBuffer 및 세그먼트 관계 확인

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 온동네방네 여자들을 후리고 다니는 카사노바 남-276

- 유형/HTTP: `MEDIA_DATA` / `None`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님; 성공한 2xx 응답이 확인되지 않았거나 응답 상태가 없음
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증; 요청 실패 원인, 리다이렉트, 접근 제한 및 인증 상태 확인

### BLOB_SOURCE_UNRESOLVED — 페이지 제목 미확인

- 유형/HTTP: `SCRIPT` / `None`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: Blob URL은 브라우저 내부 참조이며 원본 네트워크 미디어 주소를 대신하지 않음; 성공한 2xx 응답이 확인되지 않았거나 응답 상태가 없음
- 다음에 필요한 확인: 동일 페이지·프레임·재생 시간대의 HLS/DASH/MP4 요청과 연결; MediaSource/SourceBuffer 및 세그먼트 관계 확인; 요청 실패 원인, 리다이렉트, 접근 제한 및 인증 상태 확인

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 온동네방네 여자들을 후리고 다니는 카사노바 남-362

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 온동네방네 여자들을 후리고 다니는 카사노바 남-362

- 유형/HTTP: `MEDIA_DATA` / `None`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님; 성공한 2xx 응답이 확인되지 않았거나 응답 상태가 없음
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증; 요청 실패 원인, 리다이렉트, 접근 제한 및 인증 상태 확인

### BLOB_SOURCE_UNRESOLVED — 온동네방네 여자들을 후리고 다니는 카사노바 남-362

- 유형/HTTP: `SCRIPT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: Blob URL은 브라우저 내부 참조이며 원본 네트워크 미디어 주소를 대신하지 않음
- 다음에 필요한 확인: 동일 페이지·프레임·재생 시간대의 HLS/DASH/MP4 요청과 연결; MediaSource/SourceBuffer 및 세그먼트 관계 확인

### STREAM_CANDIDATE_VALIDATION_REQUIRED — 온동네방네 여자들을 후리고 다니는 카사노바 남-362

- 유형/HTTP: `MEDIA_MANIFEST` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: HLS/DASH 매니페스트 응답이 확인됨
- 다음에 필요한 확인: 매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인; 필요한 쿠키·헤더·토큰 및 만료 조건 확인; 모든 필수 세그먼트 접근과 재생/병합 가능성 검증

### MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE — 온동네방네 여자들을 후리고 다니는 카사노바 남-362

- 유형/HTTP: `MEDIA_DATA` / `None`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: 미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님; 성공한 2xx 응답이 확인되지 않았거나 응답 상태가 없음
- 다음에 필요한 확인: 해당 요청이 본 영상 플레이어와 연결되는지 확인; Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인; 인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증; 요청 실패 원인, 리다이렉트, 접근 제한 및 인증 상태 확인

### BLOB_SOURCE_UNRESOLVED — 온동네방네 여자들을 후리고 다니는 카사노바 남-362

- 유형/HTTP: `SCRIPT` / `200`
- 플레이어 연결: `CONFIRMED`
- 확인된 사항: Blob URL은 브라우저 내부 참조이며 원본 네트워크 미디어 주소를 대신하지 않음
- 다음에 필요한 확인: 동일 페이지·프레임·재생 시간대의 HLS/DASH/MP4 요청과 연결; MediaSource/SourceBuffer 및 세그먼트 관계 확인

## V23 썸네일 및 광고/탭 분석

- 썸네일/이미지/트랙 참조: 1776개
- 플레이어 내부 광고/스킵/소스 전환 후보: 0개
- 탭/광고 흐름 이벤트: 270개
- 주의: 이미지 요청 관측은 이미지 바이트 저장 완료를 뜻하지 않으며, VTT cue 및 sprite 좌표 파싱 여부는 개별 증거로 확인해야 합니다.
