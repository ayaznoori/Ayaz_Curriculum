"""Offline mock LLM for campus GenAI lectures (stdlib only)."""
from __future__ import annotations
import json, re, hashlib, os

VALID_KEY = "hostel-genai-demo-2611"

INTENTS = [
    (r"refund|duplicate|charge|cashback", "billing"),
    (r"otp|login|password|account", "account"),
    (r"water|leak|maintenance|repair|ac", "maintenance"),
    (r"mess|food|meal", "mess"),
]


def _user_text(messages, prompt=""):
    if messages:
        return next((m.get("content", "") for m in reversed(messages) if m.get("role") == "user"), prompt)
    return prompt


def complete(prompt: str, key: str = "") -> dict:
    if key and key != VALID_KEY:
        return {"status": 401, "error": "bad_key", "text": ""}
    low = prompt.lower()
    label = "general"
    for pat, lab in INTENTS:
        if re.search(pat, low):
            label = lab
            break
    txt = f"intent={label}; summary={prompt[:40]}"
    return {"status": 200, "text": txt, "label": label}


def chat(model, messages, temperature=0.2, response_schema=None):
    key = os.environ.get("LLM_KEY", VALID_KEY)
    if key != VALID_KEY:
        return {"error": "bad_key", "text": ""}
    user = _user_text(messages, "").lower()
    if response_schema:
        label = "billing" if "refund" in user else "mess"
        return {"text": json.dumps({"intent": label, "confidence": 0.86})}
    if "json only" in user or "return json" in user:
        return {"text": '{"block":"BLOCK-A","topic":"mess_queue","severity":2}'}
    if "few-shot" in user or "example:" in user:
        return {"text": "label: maintenance"}
    if "step" in user and "step" in user:
        return {"text": "Step1 read ticket. Step2 label maintenance. Answer: maintenance"}
    return {"text": "Campus desk draft answer."}


def classify_fewshot(text: str, examples: list[tuple[str, str]]) -> str:
    low = text.lower()
    for ex_text, lab in examples:
        if any(w in low for w in ex_text.lower().split()[:2]):
            return lab
    return examples[-1][1] if examples else "general"


def embed(text: str) -> list[float]:
    words = re.findall(r"[a-z0-9]+", text.lower())
    base = hashlib.sha256(" ".join(words).encode()).digest()
    return [round(b / 255, 4) for b in base[:12]]


def cosine(a, b):
    import math
    dot = sum(x * y for x, y in zip(a, b))
    na = math.sqrt(sum(x * x for x in a)) or 1e-9
    nb = math.sqrt(sum(x * x for x in b)) or 1e-9
    return round(dot / (na * nb), 4)


def chunk(text: str, size: int = 48, overlap: int = 10) -> list[str]:
    out, i = [], 0
    while i < len(text):
        out.append(text[i : i + size])
        i += max(1, size - overlap)
    return out
