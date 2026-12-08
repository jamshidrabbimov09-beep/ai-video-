"""Tarjima: 1) qahramonlar va murojaat lug'ati, 2) bo'laklab tarjima, 3) muharrir tekshiruvi."""
import json
import re
from pathlib import Path

import srt
from llm import LLM

RULES = """You are a professional subtitle translator into UZBEK (Latin script: o', g', sh, ch, ng; use the plain apostrophe ').
The show is usually a Chinese animated series (donghua: xianxia/wuxia/cultivation fantasy), sometimes other shows.

SOURCES. Each line may have:
- "zh": what was actually said in the original audio (machine speech recognition: it can contain wrong characters, guess from context),
- "src": an existing subtitle line (usually English, itself a translation; it has the correct timing and usually the right meaning).
The ORIGINAL audio ("zh") decides tone, politeness and who is speaking; "src" helps with meaning. If they disagree, think which is right.
If only one of them exists, translate from that one.

QUALITY RULES
1. Translate the meaning, not word by word. It must sound like natural spoken Uzbek a native speaker would say, but keep the
   style of the scene (a sect elder speaks formally, a street thug speaks rudely).
2. SIZ / SEN is decided by the relationship and must stay consistent:
   - "siz" (and verb forms -siz, -ingiz, -ng (polite imperative "-ing")): to elders, masters, teachers, parents (usually), superiors, rulers,
     strangers, people one respects or fears; a disciple to his master ("Ustoz"), a servant to a lord.
   - "sen" (and -san, -ing/-ng, bare imperative): to close friends of the same age, younger siblings, children, disciples (from the master),
     servants, and to enemies when insulting or threatening. Couples and close lovers: "sen" unless the scene is formal.
   - "sizlar" for a group. Honorific 3rd person for a respected absent elder: "u kishi", "janoblari", "ular" where natural.
   - If the relationship changes in the scene (respect turns into hatred), the form may change: that is intentional, keep it.
   - Verb endings must match the chosen pronoun in every line (never "siz ... qilasan").
3. Names: keep Chinese names in pinyin as given in the glossary (Wang Lin, Li Muwan), never translate names. Titles: Ustoz, Ota, Ona,
   Aka, Opa, Uka, Singil, Janob, Xonim, Hukmdor, Shogird, Akaxon (sect "senior brother" = "aka" / "katta aka"), etc., as fits.
4. Terms (cultivation realms, sects, techniques, artefacts) must follow the glossary EXACTLY every time.
5. Subtitle limits: short and readable, at most about 42 characters per line and 2 lines; drop filler words but never drop meaning.
6. Do not add explanations, notes, brackets or the speaker's name. Keep the line count: one Uzbek line per input id.
7. Songs (opening/ending lyrics) and on-screen signs: translate briefly; keep them poetic for songs.
8. No profanity stronger than the original; keep insults as insulting as the original."""

GLOSSARY_TASK = """Read the whole episode below and build a translation glossary in JSON with these keys:
"summary": 3-6 sentences in Uzbek about what happens and who talks to whom,
"characters": list of {"name": pinyin or original name, "uz": name as written in Uzbek subtitles, "gender": "m"/"f"/"?", "role": short Uzbek description (age, status, relation)},
"address": list of {"from": name, "to": name, "form": "siz" or "sen", "why": short reason},
"terms": list of {"src": original term (Chinese and/or English), "uz": Uzbek term to use every time}.
Include only what really appears in this episode. If an EXISTING GLOSSARY is given, keep its entries unchanged (the user may have
edited them) and only add new ones."""

TRANSLATE_TASK = """Translate the lines in "lines" into Uzbek following all rules, the glossary and the episode summary.
"before" and "after" are neighbouring lines for context only (do not translate them).
First silently decide for each line who is speaking to whom, then choose siz/sen from the glossary.
Return JSON: {"t": [{"id": <id>, "uz": "<Uzbek subtitle text>"}]} with exactly one item per input id."""

REVIEW_TASK = """You are the EDITOR. Check this draft Uzbek translation against the source lines and the glossary:
meaning errors, unnatural Uzbek, wrong or inconsistent siz/sen (and verb endings), names/terms not as in the glossary,
lines too long for a subtitle, lines that do not connect logically with the previous/next line.
Return JSON: {"fix": [{"id": <id>, "uz": "<corrected line>"}]} with ONLY the lines that need a change (empty list if all good)."""


def _glossary_path(gdir: Path, series: str) -> Path:
    slug = re.sub(r"[^0-9a-z]+", "_", series.lower()).strip("_") or "serial"
    return gdir / f"{slug}.json"


def load_glossary(gdir: Path, series: str) -> dict:
    p = _glossary_path(gdir, series)
    if p.exists():
        try:
            return json.loads(p.read_text(encoding="utf-8"))
        except Exception:
            pass
    return {"characters": [], "address": [], "terms": []}


def _merge(old: dict, new: dict) -> dict:
    out = {"characters": list(old.get("characters", [])), "address": list(old.get("address", [])),
           "terms": list(old.get("terms", []))}
    keys = {"characters": lambda x: (x.get("name") or "").lower(),
            "address": lambda x: ((x.get("from") or "").lower(), (x.get("to") or "").lower()),
            "terms": lambda x: (x.get("src") or "").lower()}
    for k, keyf in keys.items():
        have = {keyf(x) for x in out[k]}
        for item in new.get(k, []) or []:
            if isinstance(item, dict) and keyf(item) not in have:
                out[k].append(item)
                have.add(keyf(item))
    return out


def _line(i, c: srt.Cue):
    d = {"id": i}
    if c.zh:
        d["zh"] = c.zh
    if c.text and c.text != c.zh:
        d["src"] = c.text
    return d


def attach_zh(cues: list[srt.Cue], zh_cues: list[srt.Cue], tol: float = 0.25):
    """Asl ovoz matnini (yoki xitoycha subtitrni) vaqt bo'yicha asosiy qatorlarga biriktiradi."""
    j = 0
    for c in cues:
        while j < len(zh_cues) and zh_cues[j].end < c.start - tol:
            j += 1
        parts = []
        k = j
        while k < len(zh_cues) and zh_cues[k].start <= c.end + tol:
            z = zh_cues[k]
            overlap = min(c.end, z.end) - max(c.start, z.start)
            if overlap > 0 or (z.end - z.start) < 0.6:
                parts.append(z.text)
            k += 1
        c.zh = " ".join(dict.fromkeys(parts))


def translate(cues: list[srt.Cue], series: str, gdir: Path, llm: LLM, batch: int = 80,
              review: bool = True, progress=lambda pct, msg: None):
    gdir.mkdir(parents=True, exist_ok=True)
    lines = [_line(i, c) for i, c in enumerate(cues)]
    old = load_glossary(gdir, series)

    progress(5, "Qahramonlar va murojaat (siz/sen) lug'ati tuzilmoqda")
    g = llm.json(RULES, GLOSSARY_TASK + "\n\nSERIES: " + series +
                 "\n\nEXISTING GLOSSARY:\n" + json.dumps(old, ensure_ascii=False) +
                 "\n\nEPISODE:\n" + json.dumps(lines, ensure_ascii=False))
    glossary = _merge(old, g if isinstance(g, dict) else {})
    _glossary_path(gdir, series).write_text(json.dumps(glossary, ensure_ascii=False, indent=2), encoding="utf-8")
    summary = (g or {}).get("summary", "") if isinstance(g, dict) else ""
    ctx = ("SERIES: " + series + "\nEPISODE SUMMARY: " + summary +
           "\nGLOSSARY:\n" + json.dumps(glossary, ensure_ascii=False))

    chunks = [list(range(a, min(a + batch, len(lines)))) for a in range(0, len(lines), batch)]
    steps = len(chunks) * (2 if review else 1)
    done = 0
    for ids in chunks:
        a, b = ids[0], ids[-1]
        before = [{"id": i, **{k: v for k, v in lines[i].items() if k != "id"}, "uz": cues[i].uz}
                  for i in range(max(0, a - 8), a)]
        after = lines[b + 1:b + 6]
        payload = {"before": before, "lines": [lines[i] for i in ids], "after": after}
        res = llm.json(RULES, ctx + "\n\n" + TRANSLATE_TASK + "\n\n" + json.dumps(payload, ensure_ascii=False))
        for it in (res or {}).get("t", []):
            try:
                i = int(it["id"])
            except (KeyError, ValueError, TypeError):
                continue
            if a <= i <= b:
                cues[i].uz = (it.get("uz") or "").strip()
        missing = [i for i in ids if not cues[i].uz]
        if missing:  # tushib qolgan qatorlarni alohida so'raymiz
            res = llm.json(RULES, ctx + "\n\n" + TRANSLATE_TASK + "\n\n" +
                           json.dumps({"lines": [lines[i] for i in missing]}, ensure_ascii=False))
            for it in (res or {}).get("t", []):
                try:
                    i = int(it["id"])
                    if i in missing:
                        cues[i].uz = (it.get("uz") or "").strip()
                except (KeyError, ValueError, TypeError):
                    pass
        done += 1
        progress(10 + int(85 * done / steps), f"Tarjima: {b + 1}/{len(lines)} qator")

        if review:
            draft = [{**lines[i], "uz": cues[i].uz} for i in range(max(0, a - 3), min(len(lines), b + 4))]
            res = llm.json(RULES, ctx + "\n\n" + REVIEW_TASK + "\n\n" + json.dumps(draft, ensure_ascii=False))
            nfix = 0
            for it in (res or {}).get("fix", []) or []:
                try:
                    i = int(it["id"])
                except (KeyError, ValueError, TypeError):
                    continue
                if a <= i <= b and (it.get("uz") or "").strip():
                    cues[i].uz = it["uz"].strip()
                    nfix += 1
            done += 1
            progress(10 + int(85 * done / steps), f"Muharrir tekshirdi: {nfix} ta tuzatish")
    return glossary
