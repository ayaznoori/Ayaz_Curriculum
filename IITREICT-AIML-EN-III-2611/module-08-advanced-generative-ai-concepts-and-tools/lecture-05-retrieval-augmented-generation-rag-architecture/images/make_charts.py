"""Charts from phonepe merchant RAG lecture numbers (dpi 200)."""
from __future__ import annotations

import sys
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"
sys.path.insert(0, str(DATA))

import matplotlib.pyplot as plt
import pandas as pd

from mock_rag import chunk_frame, failure_counts, grounding_wins, retrieval_hit

OUT = Path(__file__).resolve().parent


def bar_h(labels, values, title, fname, xlabel):
    fig, ax = plt.subplots(figsize=(9, 4.5))
    y = range(len(labels))
    ax.barh(list(y), values, color="#2563eb")
    ax.set_yticks(list(y))
    ax.set_yticklabels(labels)
    ax.set_xlabel(xlabel)
    ax.set_title(title)
    fig.tight_layout()
    fig.savefig(OUT / fname, dpi=200)
    plt.close(fig)


def main() -> None:
    df = chunk_frame(DATA / "phonepe_merchant_kb_chunks.csv")
    tix = pd.read_csv(DATA / "phonepe_merchant_tickets.csv")
    subs = tix.head(40)
    rag_hits = sum(
        retrieval_hit(r.question_text, r.gold_chunk_id, df) for _, r in subs.iterrows()
    )
    ground_wins = sum(
        grounding_wins(r.question_text, r.gold_chunk_id, df) for _, r in subs.iterrows()
    )
    bar_h(
        ["Prompt-only (generic)", "RAG cites chunk"],
        [40 - ground_wins, ground_wins],
        "Grounding wins on first 40 tickets",
        "01_grounding_wins_bar.png",
        "Ticket count",
    )
    bar_h(
        ["ingest", "chunk", "embed", "retrieve", "generate"],
        [1, 1, 1, 1, 1],
        "RAG pipeline stages taught today",
        "02_pipeline_stages_bar.png",
        "Stage marker",
    )
    area_hits = []
    for area in sorted(df["policy_area"].unique()):
        sub = tix[tix["policy_area"] == area]
        area_hits.append(
            sum(
                retrieval_hit(r.question_text, r.gold_chunk_id, df)
                for _, r in sub.iterrows()
            )
        )
    bar_h(
        sorted(df["policy_area"].unique()),
        area_hits,
        "Retrieval hits by policy area",
        "03_area_hit_bar.png",
        "Hits",
    )
    fail = failure_counts(tix)
    labels = list(fail.index)
    bar_h(
        labels,
        [int(fail[l]) for l in labels],
        "Annotated failure modes in ticket log",
        "04_failure_mode_bar.png",
        "Tickets",
    )
    stale_n = int(df["is_stale"].sum())
    fresh_n = len(df) - stale_n
    bar_h(
        ["fresh chunks", "stale chunks"],
        [fresh_n, stale_n],
        "Knowledge-base freshness flags",
        "05_stale_chunk_bar.png",
        "Chunk count",
    )
    bar_h(
        ["retrieval hit (40)", "grounding win (40)"],
        [rag_hits, ground_wins],
        "Closing desk readiness on sample",
        "06_closing_hit_bar.png",
        "Count",
    )


if __name__ == "__main__":
    main()