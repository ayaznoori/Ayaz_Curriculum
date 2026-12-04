"""Run all lecture-script Python blocks in cumulative order (mentor check)."""
from __future__ import annotations

import pandas as pd

from mock_llm import (
    cot_route,
    direct_route,
    few_shot_route,
    format_from_examples,
    grounded_route,
    workflow_reply,
)

q = "Withdraw after nominee KYC still pending"
print(cot_route(q).split("Answer:")[-1].strip())
print(direct_route(q))

subs = pd.read_csv("groww_investor_queries.csv").head(40)
ok_cot = sum(
    cot_route(t).split("Answer:")[-1].strip() == r
    for t, r in zip(subs["query_text"], subs["true_route"])
)
ok_dir = sum(direct_route(t) == r for t, r in zip(subs["query_text"], subs["true_route"]))
print(ok_cot, ok_dir)

ex = "Input: ELSS tax slip\nRoute: tax\nInput: redeem index units\nRoute: redeem"
print(format_from_examples(ex, "pause SIP on debt fund"))

examples = [("ELSS tax on gains", "tax"), ("redeem flexi cap units", "redeem")]
print(few_shot_route("Need tax proof for ELSS", examples))

df = pd.read_csv("groww_investor_queries.csv")
print(int(df.shape[0]), int((df["policy_snippet"] == "-").sum()))

ctx_q = "Sell units same day form mentions nominee mismatch"
pol = "Policy: KYC must match PAN and Aadhaar name within one character gap."
print(grounded_route(ctx_q, "-"), grounded_route(ctx_q, pol))

row = df.loc[df["query_id"] == "G0001"].iloc[0]
wr = workflow_reply(row["query_text"], row["policy_snippet"], examples)
print(wr["final_route"], wr["format"])

snippet = row["policy_snippet"]
prompt = f"Policy: {snippet}\nQuery: {row['query_text']}\nThink step by step."
print(len(prompt), "step" in prompt.lower())