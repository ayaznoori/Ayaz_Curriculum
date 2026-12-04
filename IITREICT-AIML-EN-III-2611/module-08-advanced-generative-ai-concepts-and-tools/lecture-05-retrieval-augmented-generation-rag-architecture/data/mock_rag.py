"""Offline mock RAG stack for PhonePe-style merchant support (stdlib + numpy)."""
from __future__ import annotations

import re
from pathlib import Path

import numpy as np
import pandas as pd

WORDS = (
    "settlement refund kyc chargeback webhook merchant payout dispute gst tds "
    "pan bank npci upi limit fee settle hold release verify api settlement_cycle"
).split()

STAGES = ("ingest", "chunk", "embed", "retrieve", "generate")


def embed(text: str) -> np.ndarray:
    low = re.sub(r"[^a-z0-9 ]", " ", str(text).lower())
    vec = np.zeros(8)
    for i, w in enumerate(WORDS):
        if w in low:
            vec[i % 8] += 1.0
    norm = np.linalg.norm(vec)
    return vec / norm if norm else vec


def chunk_frame(path: str | Path = "phonepe_merchant_kb_chunks.csv") -> pd.DataFrame:
    df = pd.read_csv(path)
    df["embedding"] = df["chunk_text"].map(embed)
    return df


def retrieve(query: str, df: pd.DataFrame, k: int = 1) -> pd.DataFrame:
    qv = embed(query)
    mats = np.vstack(df["embedding"].to_list())
    scores = mats @ qv
    order = np.argsort(-scores)
    return df.iloc[order[:k]].assign(score=scores[order[:k]])


def prompt_only_answer(query: str) -> str:
    low = query.lower()
    if "refund" in low:
        return "Refunds usually take 5–7 days (generic web FAQ)."
    if "settlement" in low or "payout" in low:
        return "Settlements follow standard banking hours (generic)."
    if "kyc" in low or "pan" in low:
        return "Complete KYC on the app profile page (generic)."
    return "Contact support@example.com (generic)."


def rag_answer(query: str, hit: pd.Series) -> str:
    cite = hit["chunk_id"]
    text = hit["chunk_text"]
    stale = " STALE" if int(hit.get("is_stale", 0)) else ""
    return f"[{cite}]{stale} {text}"


def trace_flow(query: str, df: pd.DataFrame) -> list[tuple[str, str]]:
    ingest_n = int(df["doc_id"].nunique())
    chunk_n = len(df)
    hits = retrieve(query, df, k=1)
    hit = hits.iloc[0]
    gen = rag_answer(query, hit)
    tail = "..." if len(gen) > 72 else ""
    return [
        ("ingest", f"docs={ingest_n}"),
        ("chunk", f"chunks={chunk_n}"),
        ("embed", f"dim=8"),
        ("retrieve", f"{hit['chunk_id']} score={hit['score']:.2f}"),
        ("generate", gen[:72] + tail),
    ]


def retrieval_hit(query: str, gold_id: str, df: pd.DataFrame, k: int = 1) -> bool:
    hits = retrieve(query, df, k=k)
    return gold_id in set(hits["chunk_id"])


def cited_rag_answer(query: str, df: pd.DataFrame) -> str:
    hit = retrieve(query, df, k=1).iloc[0]
    return rag_answer(query, hit)


def grounding_wins(query: str, gold_id: str, df: pd.DataFrame) -> bool:
    if not retrieval_hit(query, gold_id, df):
        return False
    rag = cited_rag_answer(query, df)
    plain = prompt_only_answer(query)
    return gold_id in rag and "generic" in plain.lower()


def failure_counts(tickets: pd.DataFrame) -> pd.Series:
    return tickets["annotated_failure"].value_counts()