# Subtitr bot: o'rnatish qo'llanmasi

Bot baza kanalingizdagi videolarni topadi, subtitrini yoki asl ovozini oladi, o'zbekchaga tarjima qiladi
(siz/sen, ismlar, atamalar bir xil bo'lishiga qarab) va tayyor `.srt` faylni yuboradi.
Bot kompyuteringizda ishlaydi: kompyuter yoniq va `ishga_tushirish.bat` ochiq turganda javob beradi.

## 1. Bot yaratish (Telegram)
1. Telegramda **@BotFather** ga yozing: `/newbot`.
2. Botga nom va username bering (masalan `meni_subtitr_bot`).
3. BotFather bergan **token**ni saqlab qo'ying (`123456:ABC...` ko'rinishida).

## 2. api_id va api_hash olish (katta videolarni yuklash uchun kerak)
1. Brauzerda **my.telegram.org** ga kiring, telefon raqamingizni yozing (kod Telegramga keladi).
2. **API development tools** ni bosing.
3. App title: `subtitr`, Short name: `subtitr`, Platform: Desktop. **Create application**.
4. Chiqqan **api_id** (raqam) va **api_hash** (uzun harf-raqam) ni saqlab qo'ying.

## 3. Bepul AI kalitlari
- **Gemini (tarjima):** aistudio.google.com/apikey -> **Create API key** -> kalitni nusxalang.
- **Groq (ovozni eshitish, MP4 lar uchun):** console.groq.com/keys -> Google bilan kiring -> **Create API Key**.

## 4. Ikkita kanal
1. **Baza** kanal: videolar shu yerga tashlanadi. Har bir video izohiga nomini yozing:
   `O'lmas renegade 15-qism` (izoh bo'lmasa, fayl nomidan o'qiydi).
2. **SRT** kanal: tayyor subtitrlar shu yerga tushadi.
3. Ikkala kanalga ham botni **admin** qilib qo'shing (Kanal -> Administratorlar -> botni qidiring).

## 5. Kompyuterga o'rnatish
1. `subtitr_bot.zip` ni yuklab oling va papkaga chiqaring (masalan `C:\subtitr_bot`).
2. `ornatish.bat` ni ikki marta bosing. U Python va ffmpeg ni (yo'q bo'lsa) va kerakli kutubxonalarni o'rnatadi.
   Python yoki ffmpeg yangi o'rnatilgan bo'lsa, oynani yopib, `ornatish.bat` ni yana bir marta bosing.
3. `sozlamalar.ini` ni (bo'lmasa, `sozlamalar_namuna.ini` dan nusxa olib) Bloknot bilan oching va to'ldiring:
   - `api_id`, `api_hash`, `bot_token`
   - `baza_kanal` va `srt_kanal`: kanal ochiq bo'lsa `@username`; yopiq bo'lsa ID (-100 bilan boshlanadi).
     ID ni bilmasangiz: bo'sh qoldiring, botni ishga tushirib, baza kanaldan bitta postni botga **forward** qiling,
     bot ID ni aytadi.
   - `gemini_api_key`, `groq_api_key`
4. Saqlang va `ishga_tushirish.bat` ni bosing. Oyna ochiq tursin.

## 6. Ishlatish
- Botga `/start` yozing (birinchi yozgan odam botning egasi bo'ladi).
- `/yangilash`: kanalda oldin tashlangan videolarni bazaga qo'shadi (bir marta bosish kifoya, yangilarini o'zi qo'shadi).
- Serial nomi va qismni yozing: `olmas renegade 15`. Nom biroz xato bo'lsa, bot "Shuni nazarda tutdingizmi?" deb so'raydi.
- Bir xil nomli ikkita video bo'lsa, bot ikkalasini ko'rsatadi va qaysi birini olishni so'raydi.
  Kanalga takror video tashlansa, bot darrov ogohlantiradi.
- `/royxat`: bazadagi seriallar. `/lugat O'lmas renegade`: qahramonlar va siz/sen lug'ati.
  Lug'atdagi xatoni tuzatib, faylni botga qaytarib yuborsangiz, keyingi qismlar shu bo'yicha tarjima qilinadi.
- Videoni botga to'g'ridan-to'g'ri yuborsangiz ham bo'ladi (izohiga serial nomini yozing).

## Tarjima qanday qilinadi
- **MKV** (ichida subtitr bor): subtitr vaqtlari va ma'nosi olinadi, asl xitoycha ovoz ham eshitiladi;
  AI ikkalasini solishtiradi (ohang, kim kimga gapiryapti, siz/sen).
- **MP4** (subtitrsiz): asl ovoz eshitiladi va tarjima qilinadi.
- Avval butun qism o'qilib, qahramonlar, ularning munosabati (kim kimga "siz", kim kimga "sen") va atamalar lug'ati tuziladi.
  Bu lug'at serial bo'yicha saqlanadi, shuning uchun 1-qismda ham, 100-qismda ham ismlar va atamalar bir xil chiqadi.
- So'ng bo'laklab tarjima qilinadi va "muharrir" ikkinchi marta tekshiradi.

## Limitlar va pul
- Gemini va Groq bepul limit bilan ishlaydi. Limit tugasa, bot kutib, yana davom etadi.
  `gemini-2.5-pro` limiti tugasa, o'zi `gemini-2.5-flash` ga o'tadi.
- Sifat yetmasa, `provider = claude` yoki `provider = openai` qilib, pullik API kalitini yozish mumkin.
  Diqqat: Claude Pro, Gemini Pro yoki ChatGPT Plus obunasi bu yerda ishlamaydi, faqat API kaliti ishlaydi.

## Muammo bo'lsa
- Xatolar `data\bot.log` faylida yoziladi. O'sha fayl yoki ekran rasmini yuboring.
