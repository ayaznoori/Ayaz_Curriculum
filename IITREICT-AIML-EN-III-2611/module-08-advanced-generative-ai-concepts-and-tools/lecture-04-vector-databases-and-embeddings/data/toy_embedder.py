"""Deterministic toy embedder for teaching — maps text to 6-D unit vectors."""
from __future__ import annotations

import re

import numpy as np

THEME_WORDS: list[tuple[str, int]] = [
    ("claim", 0),
    ("settle", 0),
    ("hospital", 0),
    ("cashless", 0),
    ("renew", 1),
    ("premium", 1),
    ("due", 1),
    ("nominee", 2),
    ("kyc", 2),
    ("pan", 2),
    ("aadhaar", 2),
    ("travel", 3),
    ("flight", 3),
    ("cancel", 3),
    ("refund", 3),
    ("motor", 4),
    ("vehicle", 4),
    ("garage", 4),
    ("accident", 4),
    ("life", 5),
    ("term", 5),
    ("maturity", 5),
]


def _tokenise(text: str) -> str:
    return re.sub(r"\s+", " ", (text or "").strip().lower())


def embed_text(text: str) -> np.ndarray:
    t = _tokenise(text)
    vec = np.zeros(6, dtype=float)
    for word, idx in THEME_WORDS:
        vec[idx] += t.count(word)
    if vec.sum() == 0:
        vec[5] = 1.0
    norm = float(np.linalg.norm(vec))
    return vec / norm if norm else vec


def cosine_similarity(a: np.ndarray, b: np.ndarray) -> float:
    return float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b) + 1e-12))


def vector_from_row(row) -> np.ndarray:
    return np.array([row[f"emb_{i}"] for i in range(6)], dtype=float)


def top_k_similar(query: str, df, k: int = 3, id_col: str = "doc_id"):
    qv = embed_text(query)
    scores = []
    for _, row in df.iterrows():
        dv = vector_from_row(row)
        scores.append((row[id_col], cosine_similarity(qv, dv), row["title"]))
    scores.sort(key=lambda x: (-x[1], x[0]))
    return scores[:k]


def keyword_hits(query: str, df) -> int:
    words = [w for w in _tokenise(query).split() if len(w) > 3]
    if not words:
        return 0
    hits = 0
    for _, row in df.iterrows():
        body = row["body_text"]
        if body is None or (isinstance(body, float) and np.isnan(body)):
            body = ""
        blob = _tokenise(f"{row['title']} {body}")
        if any(w in blob for w in words):
            hits += 1
    return hits