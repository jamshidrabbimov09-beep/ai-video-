"""Bitta videodan o'zbekcha SRT tayyorlash. Botsiz ham ishlaydi:
    python pipeline.py "video.mkv" "O'lmas renegade"
"""
import configparser
import shutil
import sys
from pathlib import Path

import asr
import media
import srt
import translate
from llm import LLM

HERE = Path(__file__).resolve().parent


def load_cfg():
    ini = HERE / "sozlamalar.ini"
    if not ini.exists() and (HERE / "sozlamalar_namuna.ini").exists():
        shutil.copy(HERE / "sozlamalar_namuna.ini", ini)
    cfg = configparser.ConfigParser()
    cfg.read(HERE / "sozlamalar.ini", encoding="utf-8")
    return cfg


def make_srt(video: Path, series: str, out_path: Path, cfg, progress=lambda pct, msg: None, log=print):
    """Natija: (yozilgan qatorlar soni, manba haqida izoh)."""
    work = out_path.parent / (out_path.stem + "_ish")
    work.mkdir(parents=True, exist_ok=True)
    try:
        mode = cfg.get("tarjima", "manba", fallback="auto").strip().lower()  # auto / subtitr / ovoz
        groq_key = cfg.get("ai", "groq_api_key", fallback="").strip()
        main = zh = None
        notes = []

        if mode in ("auto", "subtitr"):
            progress(2, "Videodagi subtitr tekshirilmoqda")
            main, zh, note = media.extract_subs(video, work)
            notes.append(note)

        need_audio = (zh is None) and groq_key and mode in ("auto", "ovoz")
        if main is None and not groq_key:
            raise RuntimeError("Videoda subtitr yo'q, ovozni eshitish uchun esa sozlamalar.ini da groq_api_key yozilmagan")
        if need_audio:
            progress(3, "Ovoz ajratilmoqda")
            parts = media.extract_audio(video, work)
            progress(4, "Asl ovoz matnga o'girilmoqda (Whisper)")
            lang = cfg.get("tarjima", "asl_til", fallback="zh").strip() or None
            heard = asr.transcribe(parts, groq_key, language=lang, log=log)
            notes.append(f"Asl ovozdan {len(heard)} ta gap eshitildi")
            if main is None:
                main = heard
                for c in main:
                    c.zh, c.text = c.text, ""
            else:
                zh = heard
        if main is None or not main:
            raise RuntimeError("Tarjima qilish uchun matn topilmadi")
        if zh:
            translate.attach_zh(main, zh)

        llm = LLM(cfg, log=log)
        notes.append(f"Tarjimon: {llm.name}")
        translate.translate(
            main, series, HERE / "data" / "lugat", llm,
            batch=cfg.getint("tarjima", "bolak", fallback=80),
            review=cfg.getboolean("tarjima", "muharrir", fallback=True),
            progress=progress,
        )
        n = srt.write_srt(main, out_path)
        progress(100, "Tayyor")
        return n, "; ".join(x for x in notes if x)
    finally:
        if not cfg.getboolean("tarjima", "ish_fayllarini_saqlash", fallback=False):
            shutil.rmtree(work, ignore_errors=True)


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print('Ishlatish: python pipeline.py "video.mkv" "Serial nomi"')
        sys.exit(1)
    v = Path(sys.argv[1])
    out = v.with_suffix(".uz.srt")
    n, note = make_srt(v, sys.argv[2], out, load_cfg(), progress=lambda p, m: print(f"{p:3d}% {m}"))
    print(f"Tayyor: {out} ({n} qator). {note}")
