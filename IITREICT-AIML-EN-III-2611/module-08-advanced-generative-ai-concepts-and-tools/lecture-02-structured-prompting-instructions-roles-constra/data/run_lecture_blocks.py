"""Run lecture code blocks in one namespace (verification)."""
from __future__ import annotations

import json
import os
import sys

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from structured_prompts import (  # noqa: E402
    DEMO_GEMINI_KEY,
    batch_route_match,
    build_structured_prompt,
    explain_api_key,
    gemini_generate,
    mask_api_key,
    messy_prompt,
    prompt_sections_present,
    render_template,
    route_from_response,
)

os.chdir(HERE)

df = pd.read_csv("groww_investor_queries.csv")
print("BLOCK1", df.shape[0], list(df.columns))

row = df.loc[df["query_id"] == "G0001"].iloc[0]
v1 = messy_prompt(row["query_text"])
v2 = build_structured_prompt(
    "Groww investor support analyst",
    "Pick one desk route label only.",
    "Never invent policy.",
    row["query_text"],
)
print("BLOCK2", prompt_sections_present(v1), prompt_sections_present(v2))

q_iter = "Redeem units while nominee KYC still pending"
p_a = messy_prompt(q_iter)
p_b = build_structured_prompt(
    "Groww investor support analyst",
    "Pick one desk route label only.",
    "Prioritise compliance cues over cash-out verbs.",
    q_iter,
)
print(
    "BLOCK3",
    route_from_response(gemini_generate(p_a, DEMO_GEMINI_KEY)["text"]),
    route_from_response(gemini_generate(p_b, DEMO_GEMINI_KEY)["text"]),
)

fmt = "Return JSON with keys route and confidence."
prompt_json = build_structured_prompt(
    "Groww investor support analyst",
    "Pick one desk route label only.",
    "Never invent policy.",
    row["query_text"],
    fmt,
)
text = gemini_generate(prompt_json, DEMO_GEMINI_KEY)["text"]
print("BLOCK4", text, route_from_response(text))

print("BLOCK5", explain_api_key().split()[2], mask_api_key(DEMO_GEMINI_KEY))
out = gemini_generate(prompt_json, DEMO_GEMINI_KEY)
print("BLOCK6", out["status"], out["ok"], json.loads(out["text"])["route"])

bad = gemini_generate(prompt_json, "learner-leaked-key")
print("BLOCK7", bad["status"], bad.get("error"))

tpl = render_template(row["query_text"], row["policy_snippet"])
print("BLOCK8", len(tpl), "Policy:" in tpl)

messy_hits = batch_route_match(df, False, False)
struct_hits = batch_route_match(df, True, True)
print("BLOCK9", messy_hits, struct_hits)

wr = gemini_generate(tpl, DEMO_GEMINI_KEY)
print("BLOCK10", wr["final_route"] if "final_route" in wr else route_from_response(wr["text"]), row["true_route"])