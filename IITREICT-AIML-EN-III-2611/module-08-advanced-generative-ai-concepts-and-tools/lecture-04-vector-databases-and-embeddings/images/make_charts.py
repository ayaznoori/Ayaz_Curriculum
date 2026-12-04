"""PNG charts from the same numbers as lecture-script.md (dpi 200)."""
from __future__ import annotations

import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
sys.path.insert(0, str(DATA))
from toy_embedder import embed_text, keyword_hits, top_k_similar, vector_from_row  # noqa: E402

plt.rcParams.update({"font.size": 11})


def save(fig, name: str) -> None:
    out = Path(__file__).resolve().parent / name
    fig.tight_layout()
    fig.savefig(out, dpi=200)
    plt.close(fig)


def chart_emb_components() -> None:
    df = pd.read_csv(DATA / "policy_help_docs.csv")
    row = df.loc[df["doc_id"] == "H0009"].iloc[0]
    v = vector_from_row(row)
    fig, ax = plt.subplots(figsize=(9, 4.5))
    labels = [f"emb_{i}" for i in range(6)]
    ax.bar(labels, v, color="#2563eb")
    ax.set_ylim(0, 1.05)
    ax.set_title("H0009 embedding components (nominee/KYC theme)")
    ax.set_ylabel("Component value")
    save(fig, "01_h0009_embedding_bar.png")


def chart_top3_scores() -> None:
    df = pd.read_csv(DATA / "policy_help_docs.csv")
    query = "nominee KYC mismatch for cashless hospital"
    top3 = top_k_similar(query, df, k=3)
    fig, ax = plt.subplots(figsize=(9, 4.5))
    names = [f"{did}\n{title[:22]}..." for did, _, title in top3]
    scores = [s for _, s, _ in top3]
    ax.bar(names, scores, color="#16a34a")
    ax.set_ylim(0, 1.05)
    ax.set_title("Top-3 cosine scores for the desk query")
    ax.set_ylabel("Cosine similarity")
    save(fig, "02_top3_cosine_bar.png")


def chart_keyword_vs_vector() -> None:
    df = pd.read_csv(DATA / "policy_help_docs.csv")
    query = "nominee KYC mismatch for cashless hospital"
    kw = keyword_hits(query, df)
    top = top_k_similar(query, df, k=1)[0][1]
    fig, ax = plt.subplots(figsize=(7, 4.5))
    ax.bar(["Keyword hit rows", "Best cosine score x100"], [kw, top * 100], color=["#d97706", "#7c3aed"])
    ax.set_title("Keyword scan breadth versus best vector match")
    save(fig, "03_keyword_vs_vector_bar.png")


def chart_lane_counts() -> None:
    df = pd.read_csv(DATA / "policy_help_docs.csv")
    counts = df["product_lane"].value_counts().sort_index()
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.bar(counts.index, counts.values, color="#0ea5e9")
    ax.set_title("Help articles by product lane (120 rows)")
    ax.set_ylabel("Document count")
    save(fig, "04_lane_counts_bar.png")


def chart_motor_query() -> None:
    df = pd.read_csv(DATA / "policy_help_docs.csv")
    user_q = "Can I file a motor claim without garage photos?"
    hits = top_k_similar(user_q, df, k=5)
    fig, ax = plt.subplots(figsize=(9, 4.5))
    labels = [h[0] for h in hits]
    scores = [h[1] for h in hits]
    ax.bar(labels, scores, color="#dc2626")
    ax.set_ylim(0, 1.05)
    ax.set_title("Top-5 matches for motor garage photo question")
    ax.set_ylabel("Cosine similarity")
    save(fig, "05_motor_top5_bar.png")


def chart_vdb_landscape() -> None:
    names = ["FAISS", "Chroma", "pgvector", "Pinecone", "Weaviate"]
    focus = [5, 4, 4, 3, 3]
    fig, ax = plt.subplots(figsize=(9, 4.5))
    ax.barh(names, focus, color="#4b5563")
    ax.set_xlabel("Awareness score (1–5, teaching scale)")
    ax.set_title("Vector store options — awareness-only sketch")
    save(fig, "06_vdb_landscape_bar.png")


def main() -> None:
    chart_emb_components()
    chart_top3_scores()
    chart_keyword_vs_vector()
    chart_lane_counts()
    chart_motor_query()
    chart_vdb_landscape()
    print("wrote 6 charts")


if __name__ == "__main__":
    main()