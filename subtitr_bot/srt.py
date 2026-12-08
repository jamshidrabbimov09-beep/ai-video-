"""SRT o'qish/yozish va subtitr qatorlari bilan ishlash."""
import re
from dataclasses import dataclass, field


@dataclass
class Cue:
    start: float
    end: float
    text: str                 # asosiy matn (MKV subtitri yoki ovozdan olingan matn)
    zh: str = ""              # asl ovozdan eshitilgan matn (agar bor bo'lsa)
    uz: str = ""              # tarjima
    extra: dict = field(default_factory=dict)


def _ts(t: str) -> float:
    h, m, s = t.replace(",", ".").split(":")
    return int(h) * 3600 + int(m) * 60 + float(s)


def fmt_ts(sec: float) -> str:
    sec = max(0.0, sec)
    ms = int(round(sec * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


_TAG = re.compile(r"\{[^}]*\}|<[^>]+>")


def clean(text: str) -> str:
    t = _TAG.sub("", text).replace("\\N", "\n").replace("\\n", "\n").replace("\\h", " ")
    lines = [re.sub(r"\s+", " ", ln).strip() for ln in t.splitlines()]
    return "\n".join(ln for ln in lines if ln)


def parse_srt(data: str) -> list[Cue]:
    data = data.replace("\r\n", "\n").replace("\r", "\n").lstrip("﻿")
    cues = []
    for block in re.split(r"\n\s*\n", data.strip()):
        lines = block.strip().split("\n")
        for i, ln in enumerate(lines[:3]):
            m = re.match(r"\s*(\d+:\d+:\d+[,.]\d+)\s*-->\s*(\d+:\d+:\d+[,.]\d+)", ln)
            if m:
                text = clean("\n".join(lines[i + 1:]))
                if text:
                    cues.append(Cue(_ts(m.group(1)), _ts(m.group(2)), text))
                break
    cues.sort(key=lambda c: c.start)
    return merge_same(cues)


def merge_same(cues: list[Cue]) -> list[Cue]:
    """ASS'dan o'tganda bir xil vaqtli bir nechta qator bo'lib qolsa, birlashtiradi."""
    out: list[Cue] = []
    for c in cues:
        if out and abs(out[-1].start - c.start) < 0.01 and abs(out[-1].end - c.end) < 0.01:
            if c.text not in out[-1].text:
                out[-1].text += "\n" + c.text
        else:
            out.append(c)
    return out


def wrap(text: str, width: int = 42) -> str:
    """Bitta qatorni ekranga sig'adigan 1-2 qatorga bo'ladi."""
    text = re.sub(r"\s+", " ", text.replace("\n", " ")).strip()
    if len(text) <= width:
        return text
    words = text.split(" ")
    best, best_diff = None, 10**9
    for i in range(1, len(words)):
        a, b = " ".join(words[:i]), " ".join(words[i:])
        diff = abs(len(a) - len(b)) + (0 if len(a) <= width and len(b) <= width else 1000)
        if diff < best_diff:
            best, best_diff = a + "\n" + b, diff
    return best or text


def write_srt(cues: list[Cue], path, use_uz=True):
    out = []
    n = 0
    for c in cues:
        text = (c.uz if use_uz else c.text).strip()
        if not text:
            continue
        n += 1
        if "\n" not in text or max(len(x) for x in text.split("\n")) > 46:
            text = wrap(text)
        out.append(f"{n}\n{fmt_ts(c.start)} --> {fmt_ts(c.end)}\n{text}\n")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(out))
    return n
