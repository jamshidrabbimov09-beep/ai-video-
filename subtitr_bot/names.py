"""Video nomlarini tahlil qilish: serial nomi, fasl, qism raqami va o'xshash nomlarni topish."""
import re
from rapidfuzz import fuzz, process

_CYR = {
    "а": "a", "б": "b", "в": "v", "г": "g", "д": "d", "е": "e", "ё": "yo", "ж": "j", "з": "z",
    "и": "i", "й": "y", "к": "k", "л": "l", "м": "m", "н": "n", "о": "o", "п": "p", "р": "r",
    "с": "s", "т": "t", "у": "u", "ф": "f", "х": "x", "ц": "ts", "ч": "ch", "ш": "sh", "щ": "sh",
    "ъ": "", "ы": "i", "ь": "", "э": "e", "ю": "yu", "я": "ya", "ў": "o", "қ": "q", "ғ": "g", "ҳ": "h",
}

_JUNK = re.compile(
    r"\b(2160p|1080p|720p|480p|360p|4k|uhd|hd|fhd|web[- ]?dl|web[- ]?rip|webrip|bluray|blu[- ]?ray|bdrip|"
    r"hdrip|dvdrip|x264|x265|h\.?264|h\.?265|hevc|avc|aac\d?(\.\d)?|ddp?\d?(\.\d)?|10bit|8bit|"
    r"multi[- ]?sub|eng[- ]?sub|raw|uncensored|end|final)\b",
    re.I,
)

# Qism raqamini topish uchun naqshlar (birinchi mos kelgani olinadi)
_EP_PATTERNS = [
    re.compile(r"\bs(?P<s>\d{1,2})\s*e(?P<e>\d{1,4})\b", re.I),
    re.compile(r"\b(?P<s>\d{1,2})\s*x\s*(?P<e>\d{1,4})\b", re.I),
    re.compile(r"\b(?:ep|eps|episode|epizod|серия|seriya)\.?\s*(?P<e>\d{1,4})\b", re.I),
    re.compile(r"\b(?P<e>\d{1,4})\s*[- ]?\s*(?:qism|qismi|seriya|серия|ep|epizod)\b", re.I),
    re.compile(r"\b(?:qism|qismi)\s*(?P<e>\d{1,4})\b", re.I),
    re.compile(r"\s-\s(?P<e>\d{1,4})(?:v\d)?\b"),
    re.compile(r"\b(?P<e>\d{1,4})(?:v\d)?\s*$"),
]
_SEASON = re.compile(r"\b(?:season|sezon|fasl)\s*(?P<s>\d{1,2})\b|\b(?P<s2>\d{1,2})\s*[- ]?(?:fasl|sezon|season)\b", re.I)


def norm(text: str) -> str:
    """Taqqoslash uchun: kichik harf, lotin, tutuq belgilarsiz, ortiqcha bo'shliqsiz."""
    t = (text or "").lower()
    t = "".join(_CYR.get(ch, ch) for ch in t)
    t = re.sub(r"[ʻʼ'`‘’´]", "", t)
    t = re.sub(r"[^0-9a-z一-鿿]+", " ", t)
    return re.sub(r"\s+", " ", t).strip()


def parse(text: str):
    """'Renegade.Immortal.S01E15.1080p.mkv' -> ('Renegade Immortal', 1, 15).
    Fasl topilmasa None, qism topilmasa None."""
    if not text:
        return "", None, None
    t = text.strip().splitlines()[0]
    t = re.sub(r"\.(mkv|mp4|avi|webm|mov|ts|m4v)$", "", t, flags=re.I)
    t = re.sub(r"\[[^\]]*\]|\([^)]*\)|\{[^}]*\}|【[^】]*】", " ", t)
    t = re.sub(r"[._]+", " ", t)
    t = _JUNK.sub(" ", t)
    t = re.sub(r"\s+", " ", t).strip()

    season = episode = None
    cut = len(t)
    m = _SEASON.search(t)
    if m:
        season = int(m.group("s") or m.group("s2"))
        cut = min(cut, m.start())
    for pat in _EP_PATTERNS:
        m = pat.search(t)
        if m:
            episode = int(m.group("e"))
            if "s" in m.groupdict() and m.group("s"):
                season = int(m.group("s"))
            cut = min(cut, m.start())
            break
    title = t[:cut].strip(" -–—:|")
    if not title:
        title = t
    return title, season, episode


def best_titles(query_title: str, titles: list[str], limit: int = 3):
    """Normallashtirilgan nomlar ro'yxatidan eng o'xshashlarini qaytaradi: [(title, score)]."""
    q = norm(query_title)
    if not q or not titles:
        return []
    res = process.extract(q, titles, scorer=fuzz.WRatio, limit=limit)
    return [(r[0], r[1]) for r in res]
