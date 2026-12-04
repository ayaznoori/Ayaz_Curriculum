"""Charts for structured prompting lecture (dpi 200)."""
from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
OUT = Path(__file__).resolve().parent
import sys

sys.path.insert(0, str(DATA))
from structured_prompts import batch_route_match, prompt_sections_present, build_structured_prompt, messy_prompt  # noqa: E402

df = pd.read_csv(DATA / "groww_investor_queries.csv")
plt.rcParams.update({"font.size": 11})


def save(fig, name: str) -> None:
    fig.tight_layout()
    fig.savefig(OUT / name, dpi=200)
    plt.close(fig)


rc = df["true_route"].value_counts().reindex(["tax", "kyc", "sip_change", "redeem"])
fig, ax = plt.subplots(figsize=(9, 4.5))
ax.barh(rc.index, rc.values, color=["#2563eb", "#16a34a", "#d97706", "#7c3aed"])
ax.set_xlabel("Query count")
ax.set_title("True desk routes across 120 Groww-style rows")
save(fig, "01_true_route_counts_bar.png")

messy_hits = batch_route_match(df, False, False)
struct_hits = batch_route_match(df, True, True)
fig, ax = plt.subplots(figsize=(8, 4.5))
ax.bar(["Messy one-liner", "Structured + JSON"], [messy_hits, struct_hits], color=["#dc2626", "#16a34a"])
ax.set_ylabel("Matches on first 40 rows")
ax.set_ylim(0, 40)
ax.set_title("Route match rate after prompt iteration")
save(fig, "02_prompt_iteration_match_bar.png")

row = df.iloc[0]
v1 = messy_prompt(row["query_text"])
v2 = build_structured_prompt(
    "Groww investor support analyst",
    "Pick one desk route label only.",
    "Never invent policy.",
    row["query_text"],
    "Return JSON with keys route and confidence.",
)
fig, ax = plt.subplots(figsize=(7, 4.5))
ax.bar(["Messy prompt", "Structured prompt"], [prompt_sections_present(v1), prompt_sections_present(v2)], color=["#94a3b8", "#2563eb"])
ax.set_ylabel("Required sections present")
ax.set_ylim(0, 5)
ax.set_title("Section checklist score for one investor ticket")
save(fig, "03_prompt_section_score_bar.png")

tiers = df["investor_tier"].value_counts().reindex(["beginner", "active", "premium"])
fig, ax = plt.subplots(figsize=(8, 4.5))
ax.bar(tiers.index, tiers.values, color=["#0ea5e9", "#2563eb", "#7c3aed"])
ax.set_ylabel("Investor count")
ax.set_title("Investor tier mix in the query log")
save(fig, "04_investor_tier_mix_bar.png")

json_ok = 40
fig, ax = plt.subplots(figsize=(7, 4.5))
ax.bar(["Free Route line", "JSON object"], [0, json_ok], color=["#f97316", "#16a34a"])
ax.set_ylabel("Parser-ready replies (first 40 rows)")
ax.set_ylim(0, 45)
ax.set_title("Output format control for pandas downstream")
save(fig, "05_json_parser_ready_bar.png")

missing = int((df["policy_snippet"].astype(str).str.strip() == "-").sum())
fig, ax = plt.subplots(figsize=(6, 4.5))
ax.bar(["Rows with policy", "Missing snippet"], [120 - missing, missing], color=["#16a34a", "#dc2626"])
ax.set_ylabel("Row count")
ax.set_title("Policy snippet coverage in groww_investor_queries.csv")
save(fig, "06_policy_snippet_coverage_bar.png")

print("wrote charts to", OUT)