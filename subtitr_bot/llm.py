"""Tarjima uchun AI: Gemini (bepul limit), Claude yoki ChatGPT. Sozlamada qaysi biri tanlansa, o'sha ishlaydi."""
import json
import re
import time

import requests


class LLMError(RuntimeError):
    pass


def _parse_json(text: str):
    text = text.strip()
    m = re.search(r"```(?:json)?\s*(.*?)```", text, re.S)
    if m:
        text = m.group(1)
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        a, b = text.find("{"), text.rfind("}")
        if a >= 0 and b > a:
            return json.loads(text[a:b + 1])
        raise


class LLM:
    def __init__(self, cfg, log=print):
        self.provider = cfg.get("ai", "provider", fallback="gemini").strip().lower()
        self.cfg = cfg
        self.log = log
        if self.provider == "gemini":
            self.key = cfg.get("ai", "gemini_api_key", fallback="").strip()
            self.model = cfg.get("ai", "gemini_model", fallback="gemini-3.8-flash").strip()
        elif self.provider == "claude":
            self.key = cfg.get("ai", "claude_api_key", fallback="").strip()
            self.model = cfg.get("ai", "claude_model", fallback="claude-opus-5-5").strip()
        elif self.provider in ("openai", "chatgpt"):
            self.provider = "openai"
            self.key = cfg.get("ai", "openai_api_key", fallback="").strip()
            self.model = cfg.get("ai", "openai_model", fallback="gpt-4.1").strip()
        else:
            raise LLMError(f"Noma'lum AI: {self.provider}")
        if not self.key:
            raise LLMError(f"sozlamalar.ini da {self.provider} kaliti yozilmagan")

    @property
    def name(self):
        return f"{self.provider}/{self.model}"

    def json(self, system: str, user: str):
        """AI ga so'rov yuboradi va JSON javobni qaytaradi (xato bo'lsa qayta urinadi)."""
        last = None
        for attempt in range(6):
            try:
                try:
                    text = getattr(self, "_" + self.provider)(system, user)
                except requests.exceptions.RequestException as e:
                    raise _Retry(10 * (attempt + 1), f"{self.provider} bilan ulanish uzildi: {e}")
                return _parse_json(text)
            except _Retry as e:
                fb = self.cfg.get("ai", "gemini_fallback_model", fallback="").strip()
                if self.provider == "gemini" and attempt == 2 and fb and fb != self.model:
                    self.log(f"{self.model} limiti tugadi, {fb} ga o'tyapman")
                    self.model = fb
                    continue
                wait = min(e.wait or 15 * (attempt + 1), 120)
                self.log(f"AI band yoki limit ({e.info[:120]}): {int(wait)} s kutyapman...")
                time.sleep(wait)
                last = e
            except (json.JSONDecodeError, ValueError) as e:
                self.log("AI javobi buzuq chiqdi, qayta so'rayapman...")
                last = e
        raise LLMError(f"Tarjimon AI ({self.provider}) javob bermadi: {last}")

    # --- Gemini (Google AI Studio kaliti, bepul limit) ---
    def _gemini(self, system, user):
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{self.model}:generateContent"
        body = {
            "systemInstruction": {"parts": [{"text": system}]},
            "contents": [{"role": "user", "parts": [{"text": user}]}],
            "generationConfig": {"responseMimeType": "application/json", "temperature": 0.4},
        }
        r = requests.post(url, headers={"x-goog-api-key": self.key}, json=body, timeout=600)
        if r.status_code in (429, 500, 502, 503, 504):
            wait = None
            try:
                for d in r.json()["error"].get("details", []):
                    if "retryDelay" in d:
                        wait = float(d["retryDelay"].rstrip("s"))
            except Exception:
                pass
            try:
                msg = r.json()["error"].get("message", "")
            except Exception:
                msg = r.text[:300]
            if r.status_code == 429 and "limit: 0" in msg:
                raise LLMError(f"{self.model} modeli bepul limitda yo'q (limit 0). /modellar buyrug'i bilan "
                               f"boshqa model tanlang. Google javobi: {msg[:300]}")
            raise _Retry(wait, f"{r.status_code}: {msg[:300]}")
        if r.status_code != 200:
            raise LLMError(f"Gemini xato {r.status_code}: {r.text[:400]}")
        data = r.json()
        try:
            return "".join(p.get("text", "") for p in data["candidates"][0]["content"]["parts"])
        except (KeyError, IndexError):
            raise LLMError(f"Gemini bo'sh javob qaytardi: {str(data)[:300]}")

    # --- Claude (Anthropic API kaliti, pullik) ---
    def _claude(self, system, user):
        import anthropic
        if not hasattr(self, "_client"):
            self._client = anthropic.Anthropic(api_key=self.key, max_retries=4)
        try:
            with self._client.messages.stream(
                model=self.model,
                max_tokens=64000,
                system=system,
                messages=[{"role": "user", "content": user + "\n\nFaqat JSON qaytaring."}],
                output_config={"effort": self.cfg.get("ai", "claude_effort", fallback="medium")},
                extra_headers={"anthropic-beta": "server-side-fallback-2026-07-01"},
                extra_body={"fallbacks": "default"},
            ) as stream:
                msg = stream.get_final_message()
        except anthropic.RateLimitError:
            raise _Retry(60)
        except anthropic.APIConnectionError:
            raise _Retry(20)
        if msg.stop_reason == "refusal":
            raise LLMError("Claude bu qismni tarjima qilishdan bosh tortdi")
        return "".join(b.text for b in msg.content if b.type == "text")

    # --- ChatGPT (OpenAI API kaliti, pullik) ---
    def _openai(self, system, user):
        r = requests.post(
            "https://api.openai.com/v1/chat/completions",
            headers={"Authorization": f"Bearer {self.key}"},
            json={"model": self.model, "response_format": {"type": "json_object"},
                  "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}]},
            timeout=600,
        )
        if r.status_code in (429, 500, 502, 503):
            raise _Retry(None)
        if r.status_code != 200:
            raise LLMError(f"OpenAI xato {r.status_code}: {r.text[:400]}")
        return r.json()["choices"][0]["message"]["content"]


class _Retry(Exception):
    def __init__(self, wait, info=""):
        super().__init__(info or f"retry {wait}")
        self.wait = wait
        self.info = info or "band"


def gemini_models(key: str):
    """Kalit bilan ishlaydigan Gemini modellari ro'yxati (matn yozadiganlari)."""
    r = requests.get("https://generativelanguage.googleapis.com/v1beta/models", params={"pageSize": 200},
                     headers={"x-goog-api-key": key}, timeout=60)
    r.raise_for_status()
    out = []
    for m in r.json().get("models", []):
        if "generateContent" in m.get("supportedGenerationMethods", []):
            out.append(m["name"].split("/", 1)[-1])
    return out
