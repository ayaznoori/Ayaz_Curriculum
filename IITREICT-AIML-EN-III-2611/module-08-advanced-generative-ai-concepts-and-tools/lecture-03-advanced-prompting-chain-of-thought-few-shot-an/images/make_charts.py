"""Charts from groww_investor_queries.csv + mock_llm (dpi 200)."""
from __future__ import annotations

import sys
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
sys.path.insert(0, str(DATA))
from mock_llm import cot_route, direct_route, format_from_examples  # noqa: E402

OUT = Path(__file__).resolve().parent
CSV = DATA / "groww_investor_queries.csv"
df = pd.read_csv(CSV)

subs = df.head(40)
ok_cot = sum(
    cot_route(t).split("Answer:")[-1].strip() == r
    for t, r in zip(subs["query_text"], subs["true_route"])
)
ok_dir = sum(direct_route(t) == r for t, r in zip(subs["query_text"], subs["true_route"]))

fig, ax = plt.subplots(figsize=(7, 4), dpi=200)
ax.bar(["direct", "chain-of-thought"], [ok_dir, ok_cot], color=["#94a3b8", "#2563eb"])
ax.set_ylabel("matches on first 40 rows")
ax.set_title("Route match: direct vs chain-of-thought")
fig.tight_layout()
fig.savefig(OUT / "01_cot_vs_direct_accuracy_bar.png")
plt.close(fig)

fig, ax = plt.subplots(figsize=(7, 4), dpi=200)
counts = df["true_route"].value_counts().reindex(["tax", "redeem", "sip_change", "kyc"])
ax.bar(counts.index.astype(str), counts.values, color="#16a34a")
ax.set_ylabel("query count")
ax.set_title("True routes across 120 Groww-style rows")
fig.tight_layout()
fig.savefig(OUT / "02_route_mix_bar.png")
plt.close(fig)

missing = int((df["policy_snippet"] == "-").sum())
fig, ax = plt.subplots(figsize=(5, 4), dpi=200)
ax.bar(["with policy text", "missing policy"], [120 - missing, missing], color=["#d97706", "#dc2626"])
ax.set_ylabel("rows")
ax.set_title("Policy snippets available for context injection")
fig.tight_layout()
fig.savefig(OUT / "03_policy_snippet_availability_bar.png")
plt.close(fig)

sample = df.sample(20, random_state=2611)
fmt_ok = sum(
    str(format_from_examples("Input: a\nRoute: tax", t)).startswith("Route:")
    for t in sample["query_text"]
)
fig, ax = plt.subplots(figsize=(6, 4), dpi=200)
ax.bar(["Route: prefix"], [fmt_ok], color="#7c3aed")
ax.set_ylim(0, 20)
ax.set_ylabel("rows out of 20")
ax.set_title("Few-shot format copies Route: prefix")
fig.tight_layout()
fig.savefig(OUT / "04_few_shot_format_compliance_bar.png")
plt.close(fig)

tiers = df.groupby("investor_tier")["query_id"].count().reindex(["beginner", "active", "premium"])
fig, ax = plt.subplots(figsize=(7, 4), dpi=200)
ax.bar(tiers.index.astype(str), tiers.values, color="#0ea5e9")
ax.set_ylabel("queries")
ax.set_title("Investor tiers in the query log")
fig.tight_layout()
fig.savefig(OUT / "05_investor_tier_counts_bar.png")
plt.close(fig)

stages = ["load CSV", "add CoT", "add few-shot", "inject policy", "log final route"]
fig, ax = plt.subplots(figsize=(8, 3), dpi=200)
ax.barh(stages, [1, 1, 1, 1, 1], color="#2563eb")
ax.set_xlim(0, 1.2)
ax.set_title("Prompting workflow stages")
ax.set_xticks([])
fig.tight_layout()
fig.savefig(OUT / "06_workflow_stages_bar.png")
plt.close(fig)

print("saved charts in", OUT)