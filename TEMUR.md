# Amir Temur seriyasi: loyiha xotirasi (faqat Temur)

Temur bo'yicha har bir chat shu faylni o'qiydi (CLAUDE.md dagi umumiy qismdan keyin). "Tasavvur qil" seriyasi bu yerda yo'q:
u CLAUDE.md da alohida turadi, Temur ishida unga tegilmaydi va uning qoidalari Temurga qo'llanilmaydi.

- Holat (2026-11-17): 1-5-qismlar tayyor va Instagramga qo'yilgan. 1-8-qismlar TAYYOR (8-qism "Asir sulton" 2026-11-21, branch `claude/amir-temur-part-6-kuhisy`).
  SERIAL PAUZADA (foydalanuvchi, 2026-11-21). Davom etsa: 9-qism ssenariysi `prompts/9-seriya_ssenariy.md` (tasdiqlanmagan; boshini
  8-qism oxirgi kadri, Samarqand darvozasidagi elchi p32 dan boshlanadigan qilib qayta yozish kerak), keyin 10 Oxirgi yurish, 11 Shohruh va
  Ulug'bek (11 yoki 13 qism: foydalanuvchi hali tanlamagan). 8-qism montaji `edit/edit_p8.py`, `src/Part8.tsx` (FORMAT v2 + serial ulanishi). Batafsil pastda: "Part 5 status" bo'limining oxiridagi NEXT.
- Temur chatlari (`suhbat/`): `1-chat_amir-temur-1-qism.md`, `3-chat_amir-temur-2-qism.md`, `4-chat_amir-temur-3-qism.md`,
  `5-chat_amir-temur-4-qism.md`, `7-chat_amir-temur-5-qism-render.md` (5-qismning ovoz/rasm/montaj chati foydalanuvchining
  kompyuterida bo'lgan, eksport qilinmagan). Fayl raqamlari "Tasavvur qil" chatlari bilan aralashgan; Temurnikilarida "amir-temur" bor.
- Har Temur chati oxirida: suhbatni `video/edit/export_chat.py` bilan `suhbat/N-chat_amir-temur-...md` ga eksport qilish va
  SHU faylni yangilash (CLAUDE.md ni emas).

## FORMAT v2 (foydalanuvchi, 2026-11-20, 8-qismdan) — "YANGI FORMAT"dan USTUN

- Maqsad: har qism ko'proq odamga yetsin, ko'rganlar obuna bo'lsin (Temurda obuna ~2.5% barqaror, obuna soni ko'rishlarga bog'liq).
  Har kuni 1 qism, 17:30. Raqamlarga qarab har kuni to'g'rilanadi. Eng yaxshisi 4-qism (21K ko'rish, 538 obuna): unda odam xavfda edi.
  6- va 7-qism bir xil hook ("120 fil") bilan ochilgan, 7-qism ~2K oldi; 7-8-soniyadagi xotirjam kadr ustidagi "Oldingi qismda" yomon.
- 0-3 s: odam xavfda yoki katta qaror oldida, yuz yoki aniq harakat, ekranda bitta kuchli gap; oldingi hookni takrorlama; "N-QISM" nishoni birinchi kadrdan.
- Har rasmda sekin zoom/parallax; statik kadr 4 s dan oshmasin, har 3-4 s kadr almashadi.
- Ovoz: hissiyotli (pastdan baqiriqqacha), musiqa, 2-3 effekt (qilich, ot, shamol). Ovoz rasmdan muhim.
- Hikoya: bitta odam, bitta qaror, bitta bosh savol, javob faqat oxirida. Uzunlik 1:30-2:30, har 15-20 s burilish, zerikarli joy kesiladi.
- "Oldingi qismda" eng erta 12-soniyadan keyin, bitta qator, harakatli kadr ustida.
- Qorong'i sahnalar telefonda ko'rinsin; sarlavha va subtitr ustma-ust tushmasin.
- Oxiri: keyingi qismdan 1 kadr + bitta gap; "Ertaga N+1-qism" faqat rost bo'lsa; obuna tugmasi qoladi.
- Muqova va taglavha, pin izoh, izohlarga javob: "YANGI FORMAT"dagidek (shablon `edit/insta_cover_temur.py`).
- SERIAL ULANISHI (foydalanuvchi, 2026-11-21: qismlar alohida film bo'lib qolmasin): (1) har qism oldingi qism tugagan kadrdan / oxirgi
  gapdan davom etadi (8-qism: 7-qismning oxirgi kadri o18 "G'arbda Boyazid kuchayib borardi" ustida); (2) ESLATMA OVOZ BILAN EMAS, VIDEO BILAN (foydalanuvchi,
  2026-12-05): oldingi qism eksport videosidan 2-3 ta haqiqiy bo'lak (jami 4-6 s) o'z ovozi bilan, sepiya, tepada "N-1-QISMDA";
  hikoyachi "Oldingi qismda..." demaydi. 12-soniyadan keyin; har qismda shunday; (3) boshida doimiy vaqt chizig'i 1336 —●— 1405 (overlay 'timeline', year);
  (4) oxirida "TEMURNING UMRIGA ... QOLGAN EDI" hisobi (overlay 'countdown'; Temur 17/18 fevral 1405 vafot, Manz 73);
  (5) taglavhada "N-1-qism «...»ning davomi" qatori. Komponentlar `src/Part8.tsx` (Timeline, Countdown, Hook).
- VIDEO USLUBI (foydalanuvchi, 2026-12-05, 9-qismdan): @historyofuzb kabi HAMMA kadr video (Veo 3, Gemini obunasi). Tartib:
  Flow'da rasm (Nano Banana, referenslar bilan) -> Veo 3 "rasmdan video" 8 s, Veo'ning o'z tovushi bilan (jang, olomon, shamol; nutq va musiqasiz) -> Claude montaj (3-4 s dan kesadi), dublyaj,
  subtitr, musiqa, effektlar. Promptlar `prompts/N-seriya_veo.md`. Statik rasm faqat zarurat bo'lsa.
- HAR YAKSHANBA: oxirgi 7 qismdan eng yaxshi 2 tasi nimasi bilan ajralganini yozish, keyingi haftada takrorlash.
- Qismlar tartibi (Claude taklifi, 2026-11-20): 8 Anqara 1402 (Boyazid asirligi), 9 Klavixo Samarqandda 1404, 10 Samarqand qurilishi,
  11 shaxsiy qarorlar (shaxmat, ilm davralari: Yazdiy/Manzda tekshirish kerak), 12 oxirgi yurish 1404-1405 (Manz 73: kuz 1404 O'trorga,
  17/18 fevral 1405 vafot), 13 Temurdan keyin: Shohruh va Ulug'bek. To'xtamish (Qunduzcha 1391 / Terek 1395) 4-5-qismlarda aytilgan:
  takrorlamaslikni taklif qildim, foydalanuvchi qarori kutilmoqda.

## YANGI FORMAT (foydalanuvchi, 2026-11-18, 6-qismdan boshlab) — avvalgi uzunlik/ochilish qoidalaridan ustun

- Maqsad: ko'rganlar obuna bo'lsin (~2.6% obuna), reach oshsin. Uzunlik 45-60 s (oldin ~2.5 daqiqa edi).
- Tuzilish: 0-2 s zarba/natija (qism raqami bilan BOSHLAMA), shu gap ekranda katta matn ham bo'ladi -> 2-10 s bitta gap
  "Oldingi qismda: ..." -> asosiy voqea -> oxirgi 5 s keyingi qism siri -> bitta YOPIQ savol (Ha / Yo'q yoki "Temur / Husayn") ->
  end card "Obuna bo'l, ertaga N-qism". Ochiq savol ("nega deb o'ylaysiz?") ishlatilmaydi.
- Nom: "Amir Temur #N: <Voqea nomi>" (to'qnashuv sezilsin). Muqova: kinematik AI rasm, bitta odam, yuzida kuchli his; katta oltin
  yozuv 3-4 so'z ("FILLAR HUJUMI"), tepada kichik nishon "N-QISM"; HAMMA qismlarda bir xil shablon, gridda telefonda o'qilsin.
- Taglavha tartibi: 1) kancha gap (videodagi bilan bir xil) 2) "Amir Temur hikoyasi, N-qism: «...»" + yil 3) manbalar (Yazdiy
  "Zafarnoma", Manz) 4) "N+1-qismda: ..." teaser 5) yopiq savol 6) "Obuna bo'ling 🔔" 7) 5 tagacha hashtag
  (#amirtemur #sohibqiron #temuriylar #tarix #uzbekistan).
- Pin izoh o'zidan: "Boshlash uchun 1-qism profilda pinda 📌. Ertaga N+1-qism." Birinchi soatda 10 izohga javob, har birida yangi
  savol ("Nega aynan Yo'q?"). Doim bir xil kunlarda, bir xil vaqtda chiqarish.
- 6-qism shu formatda: `prompts/6-seriya_ssenariy.md` v2 (Hindiston ikki qismga: 6 = fillar qarshisiga yo'l, 7 = jang va Dehli).

## Video style the user approved (Part 1, version 4)

- Images only, no AI video clips (they tried clips and chose stills). Slow zoom/pan on each image, soft cross-dissolves
  only: whip, zoom-punch, glitch and flash transitions were rejected.
- Pacing: no shot under about 2.3 s, average about 3.8 s. An earlier cut at 2.3 s average was "too fast".
- Full subtitles of what is spoken, 2-5 words per chunk, appearing exactly when spoken, key names and years in gold.
  Keyword-only captions were rejected, and so was text that appears before the voice.
- Accent titles: big gold title/date/name cards at key moments, "RIVOYAT" tag plus sepia grade for legend passages,
  animated schematic map, letterbox bars on dramatic passages.
- No "AI yordamida yaratilgan" text inside the video. (Instagram's own AI label is a separate setting: advise enabling
  it when posting, since the images are AI-generated.)
- Sound: narration on top with a light hall reverb; the music track `video/edit/music.mp3` (80 BPM; the user likes the
  song that enters at 36 s) ducked gently under the voice; only a few soft low booms and heartbeat passages. Noise beds
  and stacked effects were rejected. Sentences are placed on the music's half-beat grid with 0.4-0.8 s pauses.
- Animated "UQ" logo top right in the published file; a logo-free file is kept for other platforms.

## How Part 1 is built

Everything needed is in the repo; `video/edit/build_part1.sh` rebuilds it (stages: `prep`, `audio`, `render`, `final`).
The `prep` and `audio` stages reproduce the published timeline and mix exactly.

1. Narration: six ElevenLabs mp3 blocks `video/public/audio/A..F.mp3`; joined with long pauses trimmed into
   `video/public/voice/all.mp3`.
2. Word timings: `all.mp3` transcribed with the Creative Claw `transcribe` tool (ElevenLabs Scribe, language `uz`),
   saved as `video/edit/transcript.json` (sentences) and `video/src/words.json` (words).
3. `video/edit/edit4.py`: re-times sentences to the beat grid (writes `public/voice/voice4.wav`), defines shots,
   overlays and subtitle chunks (writes `src/edit4.json`), plus the sound accent plan.
4. `video/edit/bake.sh`: bakes colour grades into `public/p1g/` (git-ignored). CSS filters in Remotion made the render
   several times slower, so grades are baked instead.
5. `video/src/Part1V4.tsx`: Remotion composition `Part1V4`, picture only.
6. Audio mix and final encode with ffmpeg, logo overlay from `video/instagram/logo_*.png`.

Older iterations (`Part1Rough`, `Part1V2`, `Part1V3`, `edit.py`, `edit2.py`) are kept for reference only.

For a new part: copy `edit4.py` and `Part1V4.tsx`, keep the same style, and plan about one image per 3.5 s of narration.

## History accuracy

See `prompts/1-seriya_ssenariy.md` for the recorded script and the fact check. Some details in the recorded Part 1
narration were not confirmed by the sources consulted (the arrow, the night battle, the exact year 1363). For later
parts: verify the script before the user records it, say "atrofida" for uncertain dates, label legends as RIVOYAT.
Check generated images for anachronisms (cannons, European manuscript motifs, brimmed hats were found and redone).
**Script wording rule (user's correction, 2026-11-12):** before giving a script to record, read every sentence as a listener
would HEAR it, not as text. (1) No words a listener could take as modern: "o'q" alone sounds like a bullet, "o'q uzildi" like a
gunshot; write "kamon o'qi", "kamondan o'q otildi" (same for weapons, titles, places). (2) Avoid words whose meaning changes
if the voice drops the apostrophe (o'q / oq, so'z / soz, to'r / tor): rephrase. (3) Every sentence must be literally true to the
books (e.g. "to'rt marta yengilib" was wrong: the first flight was not after a defeat). Do this check once, fully, before
sending: the user cannot re-record many times.
(4) Pronunciation check for ElevenLabs, ALWAYS (user, 2026-11-15): before sending any voice text, rewrite words the voice may
misread: split long agglutinative or compound words ("yenga olmay", "Saroy Mulk xonim"), prefer the simpler verb form, numbers as
words, and list the hard names for the user to listen for.

## Repository

- Part 1 is in `main` (PR #2, merged). Part 2 work is on branch `claude/ecstatic-hamilton-v1cpx7`, pull request #3 into `main`
  (opened 2026-11-11, the user was asked to merge it). If `main` lacks `video/src/Part2.tsx`, the merge has not happened: base
  the work on that branch instead. (PR #1 belongs to an unrelated earlier chat.)
- This file is the project's memory: it loads automatically in every new chat opened on this repository, so the user does not
  need to upload a knowledge file. (They asked about the third-party claude-mem plugin: not useful in cloud sessions.)
- `suhbat/`: exported conversation logs, one file per chat.
- `prompts/`: script, image prompts, clip prompts for Part 1. `video/`: the Remotion project and all media.
- The Russian files at the repo root (`ИНСТРУКЦИЯ.md`, `СТИЛЬ.md`, `СТРУКТУРА.md`, `ИСТОЧНИКИ.md`,
  `Семейные драмы.txt`) belong to an unrelated earlier project (family-drama stories) and are not used here.

## Part 2 "Do'st va dushman" (finished 2026-11-11, chat 3)

- Files: script `prompts/2-seriya_ssenariy.md` (fact check inside), ElevenLabs text `prompts/2-seriya_elevenlabs.md`, image prompts
  `prompts/2-seriya_rasm_promptlari.md` (38) and `prompts/2-seriya_flow_paketlar.md` (5 per message for the Flow agent), images
  `video/public/p2img/j01..j38.jpg` (768x1376, upscaled in `edit/bake_p2.sh`), narration `video/public/audio2/` and
  `public/voice2/all.mp3`, timeline `edit/edit_p2.py`, composition `src/Part2.tsx`, build `edit/build_part2.sh`
  (prep, audio, render, final), exports `video/exports/part2_dost_va_dushman_1080p*.mp4` (146 s, about 97 MiB each: GitHub accepts
  files under 100 MiB), cover `instagram/cover_part2.png`, captions and comment texts `instagram/post_part2.md`.
- The recorded narration kept two sentences the fact check wanted changed (the user chose not to re-record): "Qarshilik qilish esa
  o'limni anglatardi" (no source) and "U Temurning buyrug'ini ham ado etmay qo'ydi" (Husayn was the senior amir). From Part 3 on,
  get the final text confirmed BEFORE the user records. Part 2 ends on the hook for Part 3: Temur was not a Chingizid and could not
  be khan, so how did he rule?
- Amir Husayn's look is fixed by Part 1: young, lean, short dark beard, dark blue silk robe, grey fur-brimmed felt cap. Reference
  portrait: `video/public/p2img/j04.jpg` (and `public/husayn_ref.jpg`). Temur reference stays `public/p1img/i04.jpg`.
- Flow: several prompts in one message only work with the agent switched on (PC); plain numbered prompts with no shared header,
  both reference images attached. The Nano Banana Pro daily quota ran out; 2.1 was used.
- Changes to the approved style, all asked for or accepted by the user: louder, clearer mix (-14 LUFS, presence lift on the voice,
  less music bass); music extended on the bar grid (song section repeated); subtitles split into balanced 2-5 word chunks with a
  dark outline; a top card never repeats what the subtitle says at the same moment (the user found text at top and bottom
  confusing); opening shot is a face, the voice starts at 0.4 s, short end card.
- Part 1 Reel after one day: 3,249 views, average watch time 53 s of 2:01, about 30% reached the end, likes 9.2%, shares 0.6%,
  1 comment, 89 followers, 99.5% non-followers, 90% from the Reels tab, mostly aged 25-44. Losses: about 30% in the first 3-5 s
  and a drop on the end card; views stopped growing after 6-8 hours. Weak points: comments and shares.
- YouTube channel `@unutilgan_qissalar` opened 2026-11-11 (banner `video/youtube/banner2_cinzel.jpg`, script
  `edit/youtube_banner2.py`); Part 1 uploaded as a Short with the altered-content label on.
- The user cannot use the phone between 18:00 and 22:00: post about 17:15-17:45. Large files do not download from the chat on
  the phone: always deliver through a GitHub link.
- Creative Claw: 27 credits left.

## Part 4 "O'zi qutqargan dushman" (chat 5, 2026-11-12, branch `claude/wizardly-ritchie-icpsyq`)

- Script checked against Yazdi (71a-74a, 94a, 97b-98b, 105a-106a) and Manz (69-71), confirmed by the user: `prompts/4-seriya_ssenariy.md`;
  ElevenLabs text (one block, tags) `prompts/4-seriya_elevenlabs.md`; 37 image prompts and Flow packets `prompts/4-seriya_rasm_promptlari.md`,
  `4-seriya_flow_paketlar.md`. Covers 1376-1387 (rescue to the 1387 invasion); the 1391/1395 steppe battles are left for the next part
  (proposed Part 5 "Dasht yurishi", series table not yet changed).
- Voice: `public/audio4/all_raw.mp3` (ElevenLabs v4, Stability Robust, one take, used uncut, 146.6 s), transcript `edit/transcript4*.json`,
  words `src/words4.json`. Images `public/p4img/l01..l37.jpg` (refs: Temur `p1img/i04.jpg`, To'xtamish `p3img/k34.jpg`; Flow kept
  making the khan To'xtamish old: say "at age 35, smooth skin, jet-black hair, no grey").
- Timeline `edit/edit_p4.py`, composition `src/Part4.tsx`, motion scenes `src/p4motion.tsx` (Chinggis line, O'tror/Sig'noq lands,
  "4 marta" counter, Jo'chi ulus spread, line callback, Darband-Tabriz, invasion of Movarounnahr), SFX `edit/sfx_p4.py`, build
  `edit/build_part4.sh`, exports `video/exports/part4_ozi_qutqargan_dushman_1080p*.mp4` (148 s, ~96 MiB).
- Maps (user's wish): a REAL Earth map, with 14th-century uluses instead of today's states, so viewers see Temur's lands.
  `edit/maps_p4.py` builds `public/maps/relief_p4.jpg` + `src/borders_p4.json` (today's borders faint, real rivers, Caspian) from
  the PyPI package basemap-data; ulus polygons are hand-drawn after the books in `p4motion.tsx` (aourednik historical-basemaps
  put Sig'noq in the Chagatai khanate and Balx in the Ilkhanate for 1300: wrong for the 1370s, not used). Reuse for later parts.
- Creative Claw: 19 credits left.

## Chat 5 additions (2026-11-13/14), read before Part 5

- **Outro for every part from now on (user's wish):** after the last sentence the user records one engagement question in ElevenLabs
  (Part 4: `public/audio4/ask_raw.mp3`, "Siz-chi? Temurning o'rnida bo'lganingizda... To'xtamishni yana kechirarmidingiz? Javobingizni
  izohda yozing."), then a subscribe card. Code: `src/p4outro.tsx` (QuestionCard variant **C** = dark glass bar with gold frame, HA | YO'Q,
  just above the subtitles; SubscribeEnd = round channel avatar `public/maps/uq_avatar_c.png`, "UNUTILGAN QISSALAR", a hand taps the gold
  "OBUNA BO'LING" button -> grey "OBUNA BO'LINDI" with tick, bell rings; synthesized click + bell in `edit/sfx_p4.py`). `edit/edit_p4.py`
  appends the question audio after the last sentence and splits its subtitles at pauses; `edit/build_part4.sh` fades the corner logo out
  0.9 s before the subscribe card. Design notes from the user: no title above the HA/YO'Q card (it repeated the subtitle), no extra ring
  around the avatar (the avatar has its own), YouTube logo/sounds not used. Instagram poll sticker: the user does not want it.
- Part 4 final: 158 s, exports ~95 MiB (encode maxrate 5000k: the 5500k file was 103 MB and GitHub refused it). For a small late change,
  render only the changed frames (`--frames=a-b`) and splice into `out/video_p4_raw.mp4`, then run `final` (minutes, not 15).
- Cover `instagram/cover_part4.png` (`edit/insta_cover_p4.py`; use the high-resolution 1116x2000 image the user sent in chat, the zip copy
  was 768x1376 and looked blurry), captions `instagram/post_part4.md`. Part 4 posted 2026-11-14 ~13:15 with location Buxoro, AI label,
  highest quality, Trial off.
- Instagram: the user's other format "Tasavvur qil" (part 2) reached 67.5k views, 55k viewers, 41 s average watch, 59 follows, skip rate
  19.9% within ~19 h and was still growing: a big success; learn from it (direct "imagine" address to the viewer, question). Pin a comment
  there pointing to the Temur series. Posting several reels a day apart does not hurt each other.
- **Google Flow account: 50 free credits per day** (refresh 11:39). Images cost nothing; a video costs credits, so a fully video part is not
  possible in one day. Agreed plan for Part 5: stills + Claude's motion design (maps etc.) + 2-4 Flow image-to-video clips at key moments.
- **KM Studio Pro** (`kmstudiopro.pages.dev`, Chrome extension by Olimov Behzod, Chrome Web Store id pgfmoapcmhbpfigcgfplkhldopdfdlmp):
  checked 2026-11-14. It does NOT generate anything itself; it automates Google Flow in the user's own account and credits: queue of
  100+ prompts from a .md/.txt/.csv/.xlsx file, 6 modes (text->image, character->image, image->image, text->video, image->video,
  character), files saved as `1-IMAGE-...jpeg`, start frame by number (`7.jpg` -> prompt 7), Flow characters attached by `refs:` ID.
  Free tier: unlimited prompts, 1K images, 720p video; Pro 29 000 so'm/month (2K/4K images, parallel, ZIP, auto-retry), 3-day free Pro on
  first Google login, no card, no auto-renew; asks Google only for openid/email/profile. PC Chrome only. Useful for batch images; offered
  to the user as optional. The host was added to the `ai-video-` environment allowlist.
- Never start a full render without asking (see "The user"). Show stills/variants first.
- Creative Claw: 19 credits left.

## Working on the user's Windows PC (from Part 5 on, the user's wish)

- From Part 5 the user works in Claude Code on their own PC, in a local clone of this repository, not in a cloud session. Everything a new
  chat needs is in the repo: this file plus the conversation logs of every Temur chat in `suhbat/` (1, 3, 4, 5; chat 2 was unrelated).
- PC: Windows, GTX-class 6 GB VRAM, 8 GB RAM. Cloud-only details in this file do not apply there: no `/opt/pw-browsers/chromium`
  (let Remotion fetch its own browser: `npx remotion browser ensure`, and drop `--browser-executable` from the build scripts), no agent
  proxy, no scratchpad path, files the user sends are plain paths on the PC. Needed: Git, Node.js LTS, ffmpeg (`winget install ffmpeg`),
  Python 3 with numpy and Pillow, the Liberation Serif font (or change `font` in the .tsx files). Renders are slower with 8 GB RAM:
  use `--concurrency=2`. The `.sh` build scripts need Git Bash. Ask the user before installing anything.
- Image prompts: ALWAYS also give the Flow packet file (5 prompts per packet, refs per packet, `N-seriya_flow_paketlar.md`), unasked.
- Every part ends with a teaser for the next part ("... Keyingi qismda.") before the outro question: put it in the script yourself,
  the user should not have to remind (user, 2026-11-15).
- Never open a Temur part with "Tasavvur qiling" / "Tasavvur qil" (user, 2026-11-16: that phrase belongs to their separate
  "Tasavvur qil" format). Open with the event itself, a date, a striking fact or a question.
- Every part from now on: a hook that holds the viewer in the first 3 seconds (Part 1 lost ~30% there), and the Part 4 style outro
  (recorded question + HA/YO'Q card C + subscribe card).

## Part 5 "Dasht yurishi" (script proposed 2026-11-14, chat 5)

- `prompts/5-seriya_ssenariy.md`: 1391 campaign against To'xtamish (envoys with 9 horses and a falcon and Temur's answer, 3 weeks without
  water, famine: a ram's head 500 tanga, the great hunt, stone tower on Ulug' tog', 18 June 1391 Qunduzcha: seven divisions, the army
  dismounts and pitches tents, To'xtamish goes round to the rear, flees on seeing Temur; pursuit to the Itil/Volga) and a short 1395 Terek
  epilogue (Golden Horde never recovered, Manz 72). Fact table inside (Yazdi 118b-127b, Manz 71-72). Waiting for the user's confirmation;
  then: ElevenLabs text with tags in ONE copyable block, the outro question line, image prompts (+ KM Studio file format), 2-4 video
  prompts for Flow image-to-video, maps (route with a day counter, battle scheme, pursuit, Terek), outro as in Part 4.
- The Temur series table should change: Part 5 = steppe campaign (1391-1395); Iran/India moves later.
- Part 2 Reel after ~15 h: 2,126 views, 1,735 reached, average watch 54 s of 2:26, skip rate 30.9% (above average), likes 6.5%,
  shares 11, saves 7, 2 comments, 32 follows. Retention falls to about 40% in the first 15 s; views stopped growing after ~6 h.

## Part 5 status (chat 6, 2026-11-15, on the user's PC; the user then went back to cloud sessions)

- Script confirmed with edits (`prompts/5-seriya_ssenariy.md`), checked again in Yazdi (envoy quote, tower quote, "deyarli" for the
  short nights). Voice text `prompts/5-seriya_elevenlabs.md`; ends with a teaser for Part 6 (Iran/India, war elephants) and the question
  "Olti oy suvsiz dashtda Temurning ortidan borarmidingiz?".
- Voice: `public/audio5/all_raw.mp3` (main, 136 s) + `extra_raw.mp3` (re-recorded "cho'chimaydimi" sentence, teaser, question).
  `edit/voice5.py` splices the fix into `public/voice5/all.wav` and cuts `hook.wav`, `ask.wav`; words `src/words5*.json`
  (Scribe, `edit/transcript5_*.json`). Creative Claw: 14 credits left. On the PC, curl to R2/CDN needed `--ssl-no-revoke`.
- Images `public/p5img/m01..m35.jpg` (Flow, 768x1376), `m40.jpg` = Part 4 l03 (callback). Prompts `prompts/5-seriya_rasm_promptlari.md`,
  packets `5-seriya_flow_paketlar.md`, KM Studio `5-seriya_kmstudio.txt` (generator `edit/prompts_p5.py`). Unused: m03, m24, m25.
  Flow image-to-video clips were NOT made (user: Claude makes the video); Temur prompts now say "rounded brimless black felt cap".
- Montage: `edit/edit_p5.py` (voice uncut + teaser + question, 41 shots; v3 2026-11-16: "Tasavvur qiling" cut, voice starts on "Olti oy", 158 s; a cold open with the ram sentence was tried and rejected, COLD flag) -> `src/edit_p5.json`, `public/voice5/voice_p5.wav`,
  `edit/music_p5.wav`, `edit/sfx_plan_p5.json`; `edit/sfx_p5.py`; `edit/bake_p5.sh` (grades into git-ignored `public/p5g/`);
  composition `src/Part5.tsx` (registered in Root.tsx), motion scenes `src/p5motion.tsx` (route 21 kun, full march 117 kun to Qunduzcha,
  flank scheme, pursuit to the Itil, Terek 1395, Golden Horde cracks, south to Iran/India; helpers now exported from p4motion.tsx).
- DONE (chat 7): `edit/build_part5.sh`; day counter of route6 moved to the top right (it covered Samarqand). Final encode uses
  `-preset slow -maxrate 5000k` (the user asked not to lower quality; medium preset gave 101 MB): ~95.7 MiB each, 160 s.
  v2 the same day after the user's review: captions without punctuation (. , : ; ? ! and quotes dropped, apostrophes kept as letters),
  subscribe card centred (`SubscribeEnd centered`, button + bell row compact, clear of the Reels icons), per-shot `LIFT` in Part5.tsx
  (zoom 2L, move up L) for shots whose key detail sat under the subtitle band (m12 coins, m13, m27 banner, m32, m33 cap, m34 map, m40),
  pursuit map tighter (arrows from Qunduzcha to the Itil, label below the node), OLTIN O'RDA label on a dark plate.
  Design rule from this: check every still for key details in the subtitle band (y 1395-1560) before rendering.
  Cover: `instagram/cover_part5.png` (m16, Temur on the hill over the steppe; the user chose A), alternative
  `cover_part5_m05.png`; script `edit/insta_cover_p5.py` (uses `public/p5img/m16_x4.jpg`: Real-ESRGAN x4plus 4x upscale run with onnxruntime on CPU, ONNX model from the Hugging Face repo OwlMaster/AllFilesRope, tiles of 192 px, about 2.5 min; reuse this for every cover: the user found the plain upscale blurry).
  Voice fixes pending: the user will re-record 0:22 "lochin olib kelishgan", 0:33 "Uni yarador holda olib kelishdi. Men uni
  o'g'limdek qabul qildim." and 0:58 "Ulug' tog'" (said as "to'g'"); then splice, render only the changed frames, run `final`.
  Captions done: `instagram/post_part5.md` (fixed: "Oltin O'rdaga berilgan eng og'ir zarba", not "qulashi"; Qunduzcha = river in
  Samara oblast near the Volga). Part 5 v3 POSTED on Instagram 2026-11-16 with the old voice (the 3 voice fixes were never recorded;
  drop them unless the user asks).
- NEXT (chat 8): Part 6 (teaser promised Iran and India, war elephants). Start with the script, checked against Yazdi and Manz,
  confirmed before recording; no "Tasavvur qiling" opening; teaser + question + subscribe outro; Flow packets of 5; covers via
  `edit/upscale_onnx.py` (Real-ESRGAN). Ask for Part 5 Instagram stats after a day and compare with Parts 1 and 4.
- Rules from this chat (also above): pronunciation check for ElevenLabs; always a next-part teaser; always Flow packets of 5.

## Open items

- **Part 4 (To'xtamish), the user's two wishes (2026-11-12):** (1) voice intonation: the narration must sound alive, not flat:
  write the ElevenLabs text with delivery in mind (v3-style audio tags such as [whispers], [dramatic], pauses, short punchy
  sentences, questions) and tell the user which settings to try; (2) more motion design INSIDE the part: not only slow zoom on
  stills, but animated maps, moving army markers, counters, animated titles. The tilted battlefield with moving horsemen from
  `src/LoyJangi.tsx` can be reused as short inserts (keep zoom <= 2 and the ground layer small: close-ups made renders time out).
  Script first, checked against Yazdi and Manz, confirmed by the user before recording. Manz pp. 69-71 on To'xtamish are in the notes.
- **Part 3 v2 DONE (2026-11-12), the version to post on Instagram:** expressive re-recorded voice `public/audio3/all_v2_raw.mp3`
  (ElevenLabs v4, Stability "Robust": the user always uses Robust, Creative/Natural did not suit them; text with tags `prompts/3-seriya_elevenlabs_v2.md`), used UNCUT; timeline `edit/edit_p3v2.py`,
  composition `src/Part3V2.tsx`, motion scenes `src/p3motion.tsx` (amirs gather at Balx, Chinggisid tree that Temur cannot join,
  puppet khan, Ko'ragon marriage link, road Balx-Kesh-Samarqand with walls rising), soft synthesized SFX `edit/sfx_p3v2.py`,
  build `edit/build_part3v2.sh`, exports `video/exports/part3v2_xon_emas_hukmdor_1080p*.mp4` (117 s). User feedback applied:
  no text in a motion scene that repeats the subtitle, nothing near the subtitle band (y >= 1380), the drawn lone-rider scene looked
  odd (replaced by a still), never leave the last sentence on a black frame (the end card fades in only after the voice).
  Posting plan: Instagram today 17:15-17:45 (user may try the logo-free file; a small own logo does not hurt reach).
- Openverse: search works (api.openverse.org allowed in the `ai-video-` environment), but freesound.org files return 403 to
  downloads and must not be worked around; Wikimedia results are mostly word pronunciations. Earshot / RealSFX are not in the
  connector directory. So sound effects are synthesized in numpy.
- The separate "battle breakdown" format is DROPPED: the user watched Loy jangi v2 and said this work is not needed
  ("bu ish kerak emas ekan"). Files stay in the repo (`LoyJangi.tsx`, `edit_loy.py`, exports) only as a source of techniques.

- Sources: the user distrusts Wikipedia and wants scripts checked against books. They uploaded Yazdi's "Zafar-name" (Russian, 2008) as
  `zafar.pdf` and Manz's "The Rise and Rule of Tamerlane" as `the riser .pdf` (scan, needs OCR) on `main` (not merged into work
  branches). The user's rule from now on: every script is checked against these two books, Manz wins where they differ. Notes with
  page references are in `prompts/manbalar_konspekt.md`: read them first, add to them when reading new chapters.
- Part 3 "Xon emas, hukmdor" (chat 4, 2026-11-11): script confirmed and checked against Yazdi and Manz (`prompts/3-seriya_ssenariy.md`),
  ElevenLabs text, 36 image prompts and Flow packets in `prompts/3-seriya_*`. Narration recorded as one file `public/audio3/all_raw.mp3`;
  block E was re-recorded (`audio3/E_fix.mp3`, "Saroy Mulk xonim" written apart so the k is spoken) and spliced into
  `public/voice3/all.mp3`; word times for E are interpolated (see `edit/transcript3.json` note). 35 images `public/p3img/k01..k36`
  (k09 missing, k07 and k15 unused). Timeline `edit/edit_p3.py`, composition `src/Part3.tsx`, build `edit/build_part3.sh`
  (130 s). Exports `video/exports/part3_xon_emas_hukmdor_1080p*.mp4`.
- New format asked for by the user (chat 4): the parts feel "dry", so between parts make spin-off "battle breakdown" videos tied
  to a part but watchable alone (how the battle went, numbers, details the part skipped), built ENTIRELY by Claude as motion
  design in Remotion (map, moving units, counters; no Flow images); the user only records the voice. First topic proposed:
  Loy jangi 1365 (notes in `prompts/manbalar_konspekt.md`). Use only numbers the books give; army totals are often absent.
  DONE 2026-11-11: "Loy jangi" (81 s): script `prompts/loy_jangi_ssenariy.md`, timing `edit/edit_loy.py` (aligns the script to the
  transcript words, voice is used uncut), composition `src/LoyJangi.tsx` (units as moving soldier icons, rain, arrows, counters),
  build `edit/build_loy.sh`, exports `video/exports/loy_jangi_1080p*.mp4`. Reuse this as the template for the next battle videos.
  Creative Claw: 23 credits left.
- Lessons from Part 3 fixes: never cut the voice where there is no real pause (check added in `edit_p3.py`); name cards must
  appear at the moment the name is spoken, one line only; the end card comes after the last subtitle.
- Compare the Part 2 Reel statistics with Part 1 once the user sends screenshots.
- Offered, not yet decided: a 60-second cut of Part 1; cross-posting the logo-free file to YouTube Shorts and TikTok.
- Instagram: profile set up (avatar, name "Unutilgan Qissalar | Tarix", bio, creator account, category "Образование").
  Part 1 Reel posted with the cover, caption, Samarqand location, AI label and high-quality upload. Suggested pinned
  first comments are in the conversation log.

## Parts 6-7 (chat 8, 2026-11-17/18, cloud, branch `claude/amir-temur-part-6-kuhisy`)

- New 45-60 s format (see "YANGI FORMAT"). India split in two: 6 = road to the elephants (cliffhanger at the battle start),
  7 = battle, Delhi, elephants in Samarqand. Shah Mansur (1393, two sword blows at Temur, Yazdi 140b-141a) was cut: a possible later part.
  Scripts/fact tables `prompts/6-seriya_ssenariy.md` (v1 long + v2), `7-seriya_ssenariy.md`; voice texts `6-/7-seriya_elevenlabs.md`
  (Latin, tags; both takes used uncut, question in the same file). Not told on purpose: the ~100,000 prisoners killed before the battle (Yazdi 204a).
- Images: `public/p6img/n01..n21` (Flow 1116x2000; n21 = cover image, also used as a shot), `public/p7img/o01..o19` (768x1376), prompts and
  Flow packets `prompts/6-/7-seriya_rasm_promptlari.md`, `_flow_paketlar.md`, `_kmstudio.txt` (generator `edit/prompts_p67.py`).
- Build: `edit/edit_p6.py`/`edit_p7.py` (voice uncut from 0.4 s, hook text card, "Oldingi qismda" callback image, date cards, Q card C,
  subscribe card with "ERTAGA 7-QISM"/"TEZ ORADA 8-QISM"), `src/Part6.tsx`/`Part7.tsx` (copies of Part5.tsx + Hook + NextPart),
  `src/p6motion.tsx` (India route, Spread of elephants), `edit/bake_p6.sh`/`bake_p7.sh`, `edit/build_part6.sh`/`build_part7.sh`
  (concurrency 3). Exports `video/exports/part6_fillar_hujumi_1080p*.mp4` (74 s), `part7_dehli_qulaydi_1080p*.mp4` (80 s).
- Covers: ONE template for all parts `edit/insta_cover_temur.py <img> <N> "<TITLE>" <out> [focus_y]` (2160x3840, "N-QISM" badge,
  "AMIR TEMUR", big gold title). `instagram/cover_part6.png`, `cover_part7.png` (o19 upscaled with Real-ESRGAN: model
  RealESRGAN_x4plus.fp16.onnx from HF OwlMaster/AllFilesRope, `edit/upscale_onnx.py`, ~3 min). Captions `instagram/post_part6.md`, `post_part7.md`.
- Lessons: images sent while Claude is mid-turn are NOT saved to disk: ask the user to send images only after a reply, or as a ZIP.
  A missing image file makes the Remotion render fail late (check every shot file exists before rendering).
- Creative Claw: 5 credits left.

## Part 9 "Elchi va to'y" (2026-12-05, cloud) — FIRST ALL-VIDEO PART
- Veo 3 clips by the user (Flow Pro): `public/v9/N.mp4`, N = the user's image number (0 = bridge from Part 8 p32). Prompts one per file
  `prompts/9-veo/N.txt`; images `public/p9img/` (cover r07). Temur face: new reference from Gerasimov's reconstruction (`prompts/temur_yuz_reference.md`,
  user's "Older man wearing..." portrait), envoy portrait from p32.
- Voice `public/audio9/all_raw.mp3` (116 s; text `prompts/9-seriya_elevenlabs_v2.md`, all g' words replaced). Creative Claw credits gone: sentence
  times from local faster-whisper medium (`edit/whisper9_words.json`, Uzbek spelling unusable, times good), script text spread inside segments.
- `edit/edit_p9.py`: trims + scales clips (lanczos 720->1080 + unsharp: looked better than Real-ESRGAN from 360), recap = 3 real pieces of the
  Part 8 export with their own sound, sepia, voice gap inserted; Veo sound on its own track `edit/veo9.wav` (ducked under the voice);
  `src/Part9.tsx` (OffthreadVideo shots, Bridge, RecapTag, Timeline, Countdown "5 OY"); `edit/build_part9.sh` (more voice reverb, as asked).
- Export `video/exports/part9_elchi_va_toy_1080p*.mp4` (128 s, ~82 MB, -14 LUFS). Cover `instagram/cover_part9.png` ("BUZING!"), caption `instagram/post_part9.md`.
- Next: Part 10 "Oxirgi yurish" (winter 1404-05, Otrar, death 17/18 Feb 1405), then 11 Shohruh and Ulug'bek. Same all-video workflow.
- v2 (2026-12-06, user's review): no subtitles (film style), "OLDINGI QISMDA" recap moved to the very start (Part 8 re-rendered with
  `nosub` prop + Part 8 narrator raw voice, no old song), title card "AMIR TEMUR / 9-QISM", "BUZING!" and "1404 SAMARQAND" on black,
  every Veo clip used once, Temur's pointing (clip 4 at 2.3 s) lands on the shout, clip 1 only 0-6 s (Veo made the horse walk backwards later).
  OLD SERIES SONG DROPPED: new score synthesized in numpy `edit/music9_synth.py` -> `edit/music9_new.wav` (dutar pluck, nay, doira, pads,
  sections follow the timeline). ElevenLabs Music via Composio needs the user's own ElevenLabs connection (not set up).
