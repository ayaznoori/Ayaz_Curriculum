"""Offline Gemini-style helper for Colab teaching cells."""
from __future__ import annotations
import json, re, hashlib, os
VALID = "ixigo-campus-demo-2610"

def chat(model, messages, temperature=0.2, response_schema=None):
    key = os.environ.get("GEMINI_KEY", VALID)
    if key != VALID:
        return {"error": "bad_key", "text": ""}
    user = next((m["content"] for m in reversed(messages) if m["role"] == "user"), "")
    low = user.lower()
    if response_schema:
        payload = {"intent": "billing" if "refund" in low else "travel", "confidence": 0.9}
        return {"text": json.dumps(payload)}
    if "step by step" in low:
        return {"text": "First read dates. Then sum fares. Answer: 1840"}
    if "json only" in low or "return json" in low:
        return {"text": '{"city":"delhi","fare_rupees":499}'}
    if "action:" in low:
        return {"text": "ACTION lookup_pnr ARGS AB12CD"}
    if "tools:" in low or "pick one tool" in low:
        if "price" in low or "nifty" in low:
            return {"text": "TOOL price"}
        if "glossary" in low or "faq" in low:
            return {"text": "TOOL glossary"}
        return {"text": "TOOL glossary"}

    return {"text": "Short desk answer."}

def embed(text: str) -> list[float]:
    words = re.findall(r"[a-z0-9]+", text.lower())
    base = hashlib.sha256(" ".join(words).encode()).digest()
    return [round(b / 255, 4) for b in base[:12]]

def cosine(a, b):
    import math
    dot = sum(x * y for x, y in zip(a, b))
    na = math.sqrt(sum(x * x for x in a))
    nb = math.sqrt(sum(x * x for x in b))
    return round(dot / (na * nb + 1e-9), 4)

def chunk(text, size=40, overlap=8):
    out = []
    i = 0
    while i < len(text):
        out.append(text[i:i+size])
        i += max(1, size - overlap)
    return out
