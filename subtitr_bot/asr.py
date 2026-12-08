"""Ovozni matnga o'girish: Groq Whisper API (bepul limit bilan)."""
import re
import time

import requests

import srt

GROQ_URL = "https://api.groq.com/openai/v1/audio/transcriptions"

# Whisper jim joylarda o'ylab topadigan "xayoliy" gaplar
_HALLU = re.compile(r"(字幕|订阅|點贊|点赞|明镜|打赏|感谢观看|謝謝觀看|请不吝|subscribe|amara\.org)", re.I)


def transcribe(parts, api_key: str, model: str = "whisper-large-v3", language: str = "zh", log=print):
    cues: list[srt.Cue] = []
    for path, offset in parts:
        last_err = "limit tugagan bo'lishi mumkin"
        for attempt in range(6):
            try:
              with open(path, "rb") as f:
                r = requests.post(
                    GROQ_URL,
                    headers={"Authorization": f"Bearer {api_key}"},
                    files={"file": (path.name, f, "audio/ogg")},
                    data={"model": model, "response_format": "verbose_json", "language": language,
                          "temperature": "0"},
                    timeout=600,
                )
            except requests.exceptions.RequestException as e:
                log(f"Groq bilan ulanish uzildi ({e}), qayta urinyapman...")
                time.sleep(10 * (attempt + 1))
                last_err = e
                continue
            if r.status_code == 429 or r.status_code >= 500:
                wait = float(r.headers.get("retry-after", 20 * (attempt + 1)))
                log(f"Groq band, {int(wait)} s kutyapman...")
                time.sleep(min(wait, 120))
                continue
            if r.status_code != 200:
                raise RuntimeError(f"Groq xato {r.status_code}: {r.text[:300]}")
            break
        else:
            raise RuntimeError(f"Groq (ovozni eshitish) javob bermadi: {last_err}")
        for seg in r.json().get("segments", []):
            text = (seg.get("text") or "").strip()
            if not text or _HALLU.search(text):
                continue
            if seg.get("no_speech_prob", 0) > 0.7 and seg.get("avg_logprob", 0) < -0.8:
                continue
            cues.extend(_split(srt.Cue(offset + seg["start"], offset + seg["end"], text)))
    return cues


def _split(c: srt.Cue, max_len: float = 6.5):
    """Uzun segmentni tinish belgilari bo'yicha bo'ladi (vaqtni harf soniga qarab taqsimlaydi)."""
    if c.end - c.start <= max_len:
        return [c]
    pieces = [p for p in re.split(r"(?<=[，。！？；,.!?;])", c.text) if p.strip()]
    if len(pieces) < 2:
        return [c]
    total = sum(len(p) for p in pieces)
    out, t = [], c.start
    for p in pieces:
        d = (c.end - c.start) * len(p) / total
        out.append(srt.Cue(t, t + d, p.strip()))
        t += d
    return out
