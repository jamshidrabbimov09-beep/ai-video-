"""Telegram bot: baza kanalidagi videolarni topadi va o'zbekcha SRT tayyorlab beradi.
Ishga tushirish: python bot.py  (yoki ishga_tushirish.bat)
"""
import asyncio
import json
import logging
import secrets
import time
from datetime import datetime
from pathlib import Path

from telethon import Button, TelegramClient, events, utils

import names
import pipeline
from store import Store

HERE = Path(__file__).resolve().parent
DATA = HERE / "data"
DATA.mkdir(exist_ok=True)
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s",
                    handlers=[logging.FileHandler(DATA / "bot.log", encoding="utf-8"), logging.StreamHandler()])
log = logging.getLogger("bot").info

cfg = pipeline.load_cfg()
_aid = cfg.get("telegram", "api_id", fallback="").strip()
API_ID = int(_aid) if _aid.isdigit() else 0
API_HASH = cfg.get("telegram", "api_hash", fallback="").strip()
TOKEN = cfg.get("telegram", "bot_token", fallback="").strip()
BAZA = cfg.get("telegram", "baza_kanal", fallback="").strip()
SRT_KANAL = cfg.get("telegram", "srt_kanal", fallback="").strip()
STATE_FILE = DATA / "state.json"
VIDEO_EXT = (".mkv", ".mp4", ".avi", ".webm", ".mov", ".ts", ".m4v")

store = Store(DATA / "baza.sqlite")
if not (API_ID and API_HASH and TOKEN):
    input("sozlamalar.ini da api_id, api_hash va bot_token yozilmagan (QOLLANMA.md, 1-2-qadam). Enter bosing...")
    raise SystemExit(1)
client = TelegramClient(str(DATA / "bot_sessiya"), API_ID, API_HASH,
                        request_retries=10, connection_retries=None, retry_delay=3, timeout=60)
pending: dict[str, dict] = {}       # tugmalar uchun vaqtinchalik ma'lumot
queue: asyncio.Queue = asyncio.Queue()
baza_id = None
srt_id = None


def state():
    try:
        return json.loads(STATE_FILE.read_text(encoding="utf-8"))
    except Exception:
        return {}


def save_state(s):
    STATE_FILE.write_text(json.dumps(s, ensure_ascii=False, indent=1), encoding="utf-8")


def admins() -> set[int]:
    ids = {int(x) for x in cfg.get("telegram", "admin_ids", fallback="").replace(" ", "").split(",") if x.strip().lstrip("-").isdigit()}
    if state().get("owner"):
        ids.add(state()["owner"])
    return ids


def is_video(msg) -> bool:
    if not msg or not msg.file:
        return False
    name = (msg.file.name or "").lower()
    mime = (msg.file.mime_type or "").lower()
    return bool(msg.video) or mime.startswith("video/") or name.endswith(VIDEO_EXT)


def post_link(chat_id, msg_id):
    s = str(chat_id)
    if s.startswith("-100"):
        return f"https://t.me/c/{s[4:]}/{msg_id}"
    return ""


def mb(size):
    return f"{(size or 0) / 1048576:.0f} MB"


def row_label(r):
    d = datetime.fromtimestamp(r["date"]).strftime("%d.%m") if r["date"] else ""
    fn = (r["file_name"] or r["caption"] or "")[:28]
    return f"{r['ext'].upper()} · {mb(r['size'])} · {d} · {fn}"


def ep_name(r):
    s = f"{r['season']}-fasl " if r["season"] else ""
    return f"{r['title']} {s}{r['episode']}-qism"


# ---------------- Bazani yig'ish ----------------

async def index_message(msg, warn=True):
    if not is_video(msg):
        return None
    row = store.add_video(baza_id, msg.id, msg.file.name or "", msg.message or "", msg.file.size or 0,
                          int(msg.date.timestamp()) if msg.date else 0)
    if warn:
        if row["episode"] is None:
            await notify(f"⚠️ Qism raqamini tushunmadim: «{(msg.message or msg.file.name or '')[:80]}»\n"
                         f"Izohni masalan «O'lmas renegade 15-qism» qilib tahrirlang.\n{post_link(baza_id, msg.id)}")
        else:
            dups = store.duplicates_of(row)
            if dups:
                links = "\n".join(f"• {row_label(d)}\n  {post_link(d['chat_id'], d['msg_id'])}" for d in [row] + dups)
                await notify(f"⚠️ Bazada bir xil nomli video bor: {ep_name(row)}\n{links}\n\n"
                             "Keraksizini o'chiring yoki izohini o'zgartiring (masalan «... 15-qism v2»). "
                             "O'zgartirmasangiz ham bo'ladi: so'raganingizda qaysi birini olishni tanlaysiz.")
    return row


async def notify(text):
    for a in admins():
        try:
            await client.send_message(a, text, link_preview=False)
        except Exception as e:
            log(f"Xabar yuborilmadi {a}: {e}")


async def reindex(event):
    try:
        ent = await client.get_entity(baza_id)
    except Exception:
        await event.reply("Baza kanalni ko'ra olmayapman. Botni kanalga ADMIN qilib qo'shing, keyin kanalga istalgan "
                          "bitta xabar yozing (masalan «test») va /yangilash ni qayta bosing.")
        return
    msg = await event.reply("Baza o'qilmoqda...")
    start, empty_batches, found = 1, 0, 0
    last_known = store.max_msg_id(baza_id)
    while empty_batches < 3 or start <= last_known:
        ids = list(range(start, start + 100))
        msgs = await client.get_messages(ent, ids=ids)
        real = [m for m in msgs if m]
        empty_batches = 0 if real else empty_batches + 1
        for m in real:
            if await index_message(m, warn=False):
                found += 1
        start += 100
        if found and start % 1000 == 1:
            await msg.edit(f"Baza o'qilmoqda... {found} ta video")
    await msg.edit(f"✅ Baza yangilandi: {found} ta video. Jami bazada: {store.count()}.\n/royxat — seriallar ro'yxati")


# ---------------- Qidirish ----------------

async def ask_episode(event, title_norm, season, episode):
    titles = store.all_titles()
    rows = store.find(title_norm, episode, season)
    disp = titles.get(title_norm, title_norm)
    if not rows:
        all_eps = [r["episode"] for r in store.db.execute(
            "SELECT episode FROM videos WHERE title_norm=? OR alt_title_norm=? ORDER BY episode", (title_norm, title_norm))
            if r["episode"] is not None]
        have = f" Bazada bor qismlar: {all_eps[0]}–{all_eps[-1]} ({len(all_eps)} ta)." if all_eps else ""
        await event.respond(f"«{disp}» {episode}-qismi bazada yo'q.{have}")
        return
    if len(rows) == 1:
        await start_or_cached(event, rows[0])
        return
    btns = [[Button.inline(row_label(r)[:60], f"v:{r['msg_id']}".encode())] for r in rows]
    links = "\n".join(f"{i + 1}) {row_label(r)} {post_link(r['chat_id'], r['msg_id'])}" for i, r in enumerate(rows))
    await event.respond(f"Bazada «{disp}» {episode}-qismi {len(rows)} marta bor:\n{links}\n\n"
                        "Qaysi birini tarjima qilay? (MKV odatda subtitrli bo'ladi.) Keraksizini kanaldan o'chirib "
                        "yoki izohini o'zgartirib qo'ysangiz, keyingi safar so'ramayman.",
                        buttons=btns, link_preview=False)


async def search(event, text):
    title, season, episode = names.parse(text)
    if episode is None:
        await event.respond("Qaysi qism kerak? Masalan: «O'lmas renegade 15»")
        return
    titles = store.all_titles()
    if not titles:
        await event.respond("Baza hali bo'sh. Baza kanalga video tashlang yoki /yangilash ni bosing.")
        return
    tn = names.norm(title)
    if tn in titles:
        await ask_episode(event, tn, season, episode)
        return
    cands = [(t, s) for t, s in names.best_titles(title, list(titles.keys()), limit=4) if s >= 55]
    if not cands:
        await event.respond(f"«{title}» degan serial topilmadi. /royxat — bazadagi seriallar.")
        return
    tok = secrets.token_hex(4)
    pending[tok] = {"cands": [c[0] for c in cands], "season": season, "episode": episode}
    btns = [[Button.inline(f"✅ {titles[c[0]]}", f"c:{tok}:{i}".encode())] for i, c in enumerate(cands)]
    btns.append([Button.inline("❌ Yo'q, boshqasi", f"c:{tok}:x".encode())])
    await event.respond(f"«{title}» deb yozdingiz. Shuni nazarda tutdingizmi? ({episode}-qism)", buttons=btns)


async def start_or_cached(event, row):
    done = store.get_done(row["chat_id"], row["msg_id"])
    if done and Path(done["srt_path"]).exists():
        await client.send_file(event.chat_id, done["srt_path"], caption=f"{ep_name(row)} (avval tayyorlangan)",
                               buttons=[Button.inline("🔁 Qaytadan tarjima qilish", f"r:{row['msg_id']}".encode())])
        return
    await enqueue(event.chat_id, row)


async def enqueue(chat_id, row):
    pos = queue.qsize() + (1 if busy["on"] else 0)
    status = await client.send_message(chat_id, f"⏳ {ep_name(row)}: navbatga qo'yildi" + (f" (oldinda {pos} ta)" if pos else ""))
    await queue.put({"chat_id": chat_id, "row": row, "status": status})


# ---------------- Ishlovchi ----------------

CHUNK = 512 * 1024


async def download(msg, row, path, progress, parts=4):
    """Katta faylni 4 bo'lakda parallel yuklaydi; uzilsa, to'xtagan joyidan davom etadi."""
    size = msg.file.size
    n = (size + CHUNK - 1) // CHUNK
    with open(path, "wb") as f:
        f.truncate(size)
    fh = open(path, "r+b")
    got = {"b": 0}
    state = {"msg": msg}
    bounds = [(n * k // parts, n * (k + 1) // parts) for k in range(parts)]

    async def worker(a, b):
        i, fails = a, 0
        while i < b:
            try:
                async for data in client.iter_download(state["msg"].media, offset=i * CHUNK, request_size=CHUNK,
                                                       chunk_size=CHUNK, limit=b - i, file_size=size):
                    fh.seek(i * CHUNK)
                    fh.write(data)
                    got["b"] += len(data)
                    progress(got["b"], size)
                    i += 1
                    fails = 0
                    if i >= b:
                        break
            except Exception as e:
                fails += 1
                log(f"Yuklashda uzilish ({fails}): {e!r}")
                if fails > 20:
                    raise RuntimeError(f"Telegram'dan yuklab bo'lmadi: {e}")
                await asyncio.sleep(min(5 * fails, 60))
                if "FileReference" in type(e).__name__ or "reference" in str(e).lower():
                    m = await client.get_messages(row["chat_id"], ids=row["msg_id"])
                    if m and m.file:
                        state["msg"] = m

    try:
        await asyncio.gather(*(worker(a, b) for a, b in bounds if b > a))
    finally:
        fh.close()

busy = {"on": False}


async def worker():
    loop = asyncio.get_running_loop()
    while True:
        job = await queue.get()
        busy["on"] = True
        row, status, chat_id = job["row"], job["status"], job["chat_id"]
        title = ep_name(row)
        last = {"t": 0, "text": ""}

        async def show(text, force=False):
            if text == last["text"] or (not force and time.time() - last["t"] < 4):
                return
            last.update(t=time.time(), text=text)
            try:
                await status.edit(f"⏳ {title}\n{text}")
            except Exception:
                pass

        tmp = DATA / "ish"
        tmp.mkdir(exist_ok=True)
        video = tmp / (f"{row['msg_id']}." + (row["ext"] if row["ext"] != "?" else "mkv"))
        try:
            msg = await client.get_messages(row["chat_id"], ids=row["msg_id"])
            if not msg or not msg.file:
                raise RuntimeError("Video kanaldan topilmadi (o'chirilgan bo'lishi mumkin)")

            def dl_progress(cur, total):
                pct = int(cur * 100 / total) if total else 0
                loop.create_task(show(f"📥 Yuklab olinmoqda: {pct}% ({mb(cur)} / {mb(total)})"))

            await show("📥 Yuklab olinmoqda: 0%", force=True)
            await download(msg, row, video, dl_progress)

            out_dir = DATA / "srt"
            out_dir.mkdir(exist_ok=True)
            stem = Path(row["file_name"]).stem if row["file_name"] else f"{row['title']} {row['episode']}"
            out = out_dir / f"{stem}.uz.srt"

            def prog(pct, text):
                asyncio.run_coroutine_threadsafe(show(f"🧠 {pct}% — {text}"), loop)

            def plog(text):
                log(text)
                asyncio.run_coroutine_threadsafe(show(f"… {text}", force=True), loop)

            n, note = await asyncio.to_thread(pipeline.make_srt, video, row["title"], out, cfg, prog, plog)
            caption = f"🇺🇿 {title}\n{n} qator · {note}"
            sent_to = None
            if srt_id:
                try:
                    m = await client.send_file(srt_id, str(out), caption=f"🇺🇿 {title}")
                    sent_to = m.id
                except Exception as e:
                    caption += f"\n(SRT kanalga yuborilmadi: {e})"
            await client.send_file(chat_id, str(out), caption=caption[:1000])
            store.mark_done(row["chat_id"], row["msg_id"], out, srt_id, sent_to)
            await status.edit(f"✅ {title}: tayyor")
        except Exception as e:
            log(f"XATO {title}: {e!r}")
            try:
                await status.edit(f"❌ {title}\nXato: {str(e)[:500]}")
            except Exception:
                pass
        finally:
            video.unlink(missing_ok=True)
            busy["on"] = False
            queue.task_done()


# ---------------- Xabarlar ----------------

HELP = ("Salom! Men baza kanaldagi videolarga o'zbekcha subtitr (SRT) tayyorlayman.\n\n"
        "• Serial nomi va qismni yozing: «O'lmas renegade 15»\n"
        "• Yoki videoni to'g'ridan-to'g'ri menga yuboring (izohiga serial nomini yozing)\n"
        "/royxat — bazadagi seriallar\n/yangilash — kanaldagi eski videolarni bazaga qo'shish\n"
        "/lugat Serial nomi — qahramonlar va siz/sen lug'atini olish\n/modellar — ishlatsa bo'ladigan Gemini modellari")


@client.on(events.NewMessage(func=lambda e: e.is_private))
async def on_private(event):
    uid = event.sender_id
    st = state()
    if not admins():
        st["owner"] = uid
        save_state(st)
        await event.respond(f"Siz botning egasi qilib belgilandingiz (ID: {uid}).")
    if uid not in admins():
        await event.respond("Bu bot shaxsiy.")
        return
    text = (event.raw_text or "").strip()
    if event.message.forward and event.message.forward.chat_id and not baza_id:
        await event.respond(f"Bu kanal ID si: {event.message.forward.chat_id}\nUni sozlamalar.ini dagi baza_kanal ga yozing.")
        return
    if is_video(event.message):
        title, season, ep = names.parse(text or event.message.file.name or "")
        if not title:
            await event.respond("Video izohiga serial nomini yozib qayta yuboring (masalan «O'lmas renegade 15»).")
            return
        # to'g'ridan-to'g'ri yuborilgan videoni ham bazaga qo'shamiz (kanal o'rniga shaxsiy chat)
        await event.respond("Bu videoni bazaga qo'shish uchun uni baza kanalga tashlang. Hozir esa to'g'ridan-to'g'ri tarjima qilaman.")
        row = {"chat_id": event.chat_id, "msg_id": event.message.id, "title": title, "season": season,
               "episode": ep or 0, "file_name": event.message.file.name or "", "ext": (Path(event.message.file.name or 'v.mp4').suffix.lstrip('.') or 'mp4'),
               "size": event.message.file.size, "date": 0, "caption": text}
        await enqueue_direct(event, row)
        return
    if text.startswith("/start") or text.startswith("/help"):
        await event.respond(HELP)
    elif text.startswith("/yangilash"):
        await reindex(event)
    elif text.startswith("/modellar"):
        import llm as _llm
        try:
            ms = await asyncio.to_thread(_llm.gemini_models, cfg.get("ai", "gemini_api_key", fallback="").strip())
            ms = [m for m in ms if "gemini" in m and not any(k in m for k in ("tts", "image", "embedding", "audio", "live"))]
            await event.respond("Sizning kalitingiz bilan ishlaydigan Gemini modellari:\n" + "\n".join(ms[:60]) +
                                "\n\nsozlamalar.ini dagi gemini_model ga shulardan birini yozing (pro — sifatliroq, flash — tezroq).")
        except Exception as e:
            await event.respond(f"Ro'yxatni olib bo'lmadi: {e}")
    elif text.startswith("/royxat"):
        rows = store.series_list()
        if not rows:
            await event.respond("Baza bo'sh.")
        else:
            lines = [f"• {r['title']} — {r['n']} ta ({r['a']}–{r['b']})" for r in rows]
            for i in range(0, len(lines), 80):
                await event.respond("\n".join(lines[i:i + 80]))
    elif text.startswith("/lugat"):
        q = text[len("/lugat"):].strip()
        titles = store.all_titles()
        best = names.best_titles(q, list(titles.keys()), 1) if q else []
        if not best:
            await event.respond("Masalan: /lugat O'lmas renegade")
            return
        from translate import _glossary_path
        p = _glossary_path(DATA / "lugat", titles[best[0][0]])
        if p.exists():
            await client.send_file(event.chat_id, str(p), caption="Lug'atni tahrirlab, shu faylni menga qaytarib yuborsangiz, "
                                                                   "keyingi tarjimalar shu bo'yicha bo'ladi.")
        else:
            await event.respond("Bu serial uchun lug'at hali yo'q (birinchi tarjimadan keyin paydo bo'ladi).")
    elif event.message.file and (event.message.file.name or "").endswith(".json"):
        dest = DATA / "lugat" / event.message.file.name
        dest.parent.mkdir(exist_ok=True)
        await client.download_media(event.message, file=str(dest))
        try:
            json.loads(dest.read_text(encoding="utf-8"))
            await event.respond("✅ Lug'at yangilandi.")
        except Exception:
            dest.unlink(missing_ok=True)
            await event.respond("❌ Faylda xato bor (JSON buzilgan). Lug'at o'zgarmadi.")
    elif text:
        await search(event, text)


async def enqueue_direct(event, row):
    """Shaxsiy chatga yuborilgan videoni ishlash: worker kanal o'rniga shu chatdan oladi."""
    status = await event.respond(f"⏳ {row['title']}: navbatga qo'yildi")
    job_row = dict(row)
    job_row["_direct"] = True
    await queue.put({"chat_id": event.chat_id, "row": _Row(job_row), "status": status})


class _Row(dict):
    """sqlite Row ga o'xshash lug'at (worker uchun)."""
    def __getitem__(self, k):
        return dict.get(self, k)


@client.on(events.CallbackQuery)
async def on_button(event):
    if event.sender_id not in admins():
        return
    data = event.data.decode()
    kind, _, rest = data.partition(":")
    if kind == "c":
        tok, _, idx = rest.partition(":")
        p = pending.pop(tok, None)
        await event.edit(buttons=None)
        if not p:
            await event.respond("Bu so'rov eskirgan, qaytadan yozing.")
        elif idx == "x":
            await event.respond("Unda nomini aniqroq yozing yoki /royxat dan qarang.")
        else:
            await ask_episode(event, p["cands"][int(idx)], p["season"], p["episode"])
    elif kind in ("v", "r"):
        row = store.get(baza_id, int(rest))
        await event.edit(buttons=None)
        if not row:
            await event.respond("Video bazadan topilmadi.")
        elif kind == "v":
            await start_or_cached(event, row)
        else:
            await enqueue(event.chat_id, row)


async def on_channel(event):
    if event.chat_id == baza_id:
        await index_message(event.message, warn=True)


async def resolve(value):
    if not value:
        return None
    try:
        v = int(value) if value.lstrip("-").isdigit() else value
        ent = await client.get_entity(v)
        return utils.get_peer_id(ent)
    except Exception as e:
        if value.lstrip("-").isdigit():
            return int(value)
        log(f"Kanal topilmadi: {value} ({e})")
        return None


async def main():
    global baza_id, srt_id
    import socket
    lock = socket.socket()
    try:
        lock.bind(("127.0.0.1", 47391))  # ikkinchi nusxa ishga tushmasin
    except OSError:
        log("Bot allaqachon ishlab turibdi (ikkinchi nusxa yopildi).")
        return
    main.lock = lock
    if not (API_ID and API_HASH and TOKEN):
        raise SystemExit("sozlamalar.ini da api_id, api_hash va bot_token ni yozing (QOLLANMA.md ga qarang).")
    await client.start(bot_token=TOKEN)
    baza_id = await resolve(BAZA)
    srt_id = await resolve(SRT_KANAL)
    client.add_event_handler(on_channel, events.NewMessage(func=lambda e: e.chat_id == baza_id))
    client.add_event_handler(on_channel, events.MessageEdited(func=lambda e: e.chat_id == baza_id))
    me = await client.get_me()
    log(f"Bot ishga tushdi: @{me.username}. Baza: {baza_id}, SRT kanal: {srt_id}, bazada {store.count()} video.")
    asyncio.create_task(worker())
    await client.run_until_disconnected()


if __name__ == "__main__":
    asyncio.run(main())
