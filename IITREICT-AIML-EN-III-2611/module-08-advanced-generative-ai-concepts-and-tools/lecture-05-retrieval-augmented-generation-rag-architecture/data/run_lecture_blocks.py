"""Run lecture-script Python blocks in order (mentor verification)."""
from __future__ import annotations

import pandas as pd

from mock_rag import (
    STAGES,
    chunk_frame,
    cited_rag_answer,
    failure_counts,
    grounding_wins,
    prompt_only_answer,
    retrieval_hit,
    trace_flow,
)

df = chunk_frame()
tix = pd.read_csv("phonepe_merchant_tickets.csv")

q = "When does UPI settlement reach my bank after 11pm?"
print(prompt_only_answer(q))
print(cited_rag_answer(q, df).split()[0])

print(len(STAGES))

flow = trace_flow(q, df)
print(flow[-1][0], flow[-2][1][:16])

row = tix.loc[tix["ticket_id"] == "T0019"].iloc[0]
hit = retrieval_hit(row["question_text"], row["gold_chunk_id"], df)
print(hit, row["gold_chunk_id"])

subs = tix.head(40)
rag_hits = sum(
    retrieval_hit(r.question_text, r.gold_chunk_id, df) for _, r in subs.iterrows()
)
ground_wins = sum(
    grounding_wins(r.question_text, r.gold_chunk_id, df) for _, r in subs.iterrows()
)
print(rag_hits, ground_wins)

ans = cited_rag_answer(row["question_text"], df)
print(ans[:22], ans.startswith("["))

fail = failure_counts(tix)
print(int(fail.get("retrieval_miss", 0)), int(fail.get("stale_source", 0)))

stale_row = df.loc[df["chunk_id"] == "C0011"].iloc[0]
print(int(stale_row["is_stale"]), "STALE" in cited_rag_answer(row["question_text"], df))

wr = cited_rag_answer(
    "PAN name mismatch blocks payout verification.", df
).split()[0]
print(wr)

print("desk_ready", ground_wins >= 36)