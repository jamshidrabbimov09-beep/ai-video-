"""ffmpeg bilan ishlash: MKV ichidagi subtitr va ovozni ajratish."""
import json
import shutil
import subprocess
from pathlib import Path

# Kompyuterda ffmpeg bo'lmasa, static-ffmpeg paketi uni o'zi yuklab beradi (birinchi ishga tushishda)
if not (shutil.which("ffmpeg") and shutil.which("ffprobe")):
    try:
        import static_ffmpeg
        static_ffmpeg.add_paths()
    except Exception as _e:  # noqa: F841
        pass

import srt

TEXT_SUB_CODECS = {"subrip", "ass", "ssa", "webvtt", "mov_text", "text"}
ZH_LANGS = {"chi", "zho", "chs", "cht", "zh", "cn", "chn"}
EN_LANGS = {"eng", "en"}


def _run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode != 0:
        raise RuntimeError(f"{cmd[0]} xato: {r.stderr[-800:]}")
    return r.stdout


def probe(path: Path) -> dict:
    out = _run(["ffprobe", "-v", "error", "-print_format", "json", "-show_streams", "-show_format", str(path)])
    return json.loads(out)


def duration(info: dict) -> float:
    try:
        return float(info["format"]["duration"])
    except Exception:
        return 0.0


def sub_streams(info: dict):
    """Matnli subtitr oqimlari: [(index, til, nomi)]."""
    res = []
    for s in info.get("streams", []):
        if s.get("codec_type") == "subtitle" and s.get("codec_name") in TEXT_SUB_CODECS:
            tags = s.get("tags", {}) or {}
            lang = (tags.get("language") or "").lower()
            title = (tags.get("title") or "").lower()
            res.append((s["index"], lang, title))
    return res


def _is_zh(lang, title):
    return lang in ZH_LANGS or any(k in title for k in ("chinese", "中文", "简", "繁", "chs", "cht"))


def _is_en(lang, title):
    return lang in EN_LANGS or "english" in title


def _score_en(title):
    # "Signs & Songs" yoki "forced" — to'liq subtitr emas
    return -10 if any(k in title for k in ("sign", "song", "forced")) else 0


def extract_subs(path: Path, workdir: Path):
    """MKV dagi subtitrlarni olib beradi: (asosiy_cues, xitoycha_cues yoki None, izoh)."""
    info = probe(path)
    streams = sub_streams(info)
    if not streams:
        return None, None, "Videoda matnli subtitr yo'q"
    zh = [s for s in streams if _is_zh(s[1], s[2])]
    en = sorted([s for s in streams if _is_en(s[1], s[2])], key=lambda s: _score_en(s[2]), reverse=True)
    others = [s for s in streams if s not in zh and s not in en]

    def read(idx):
        out = workdir / f"sub_{idx}.srt"
        _run(["ffmpeg", "-y", "-v", "error", "-i", str(path), "-map", f"0:{idx}", "-c:s", "srt", str(out)])
        return srt.parse_srt(out.read_text(encoding="utf-8", errors="replace"))

    main = None
    note = ""
    for group, name in ((en, "inglizcha"), (others, "boshqa tildagi"), (zh, "xitoycha")):
        for s in group:
            cues = read(s[0])
            if len(cues) >= 20:
                main, note = cues, f"MKV ichidan {name} subtitr olindi ({len(cues)} qator)"
                break
        if main:
            break
    zh_cues = None
    if zh and main is not None:
        for s in zh:
            c = read(s[0])
            if len(c) >= 20:
                zh_cues = c
                break
    return main, zh_cues, note or "Subtitr juda qisqa"


def extract_audio(path: Path, workdir: Path, chunk_sec: int = 600):
    """Ovozni kichik (ovoz uchun yetarli) opus fayllarga bo'lib chiqaradi: [(fayl, boshlanish_soniyasi)]."""
    info = probe(path)
    dur = duration(info) or 0
    parts = []
    start = 0.0
    i = 0
    while True:
        out = workdir / f"audio_{i:02d}.ogg"
        cmd = ["ffmpeg", "-y", "-v", "error", "-ss", str(start), "-i", str(path)]
        if dur:
            cmd += ["-t", str(chunk_sec)]
        cmd += ["-vn", "-map", "0:a:0", "-ac", "1", "-ar", "16000", "-c:a", "libopus", "-b:a", "24k", str(out)]
        _run(cmd)
        parts.append((out, start))
        start += chunk_sec
        i += 1
        if not dur or start >= dur - 1:
            break
    return parts
