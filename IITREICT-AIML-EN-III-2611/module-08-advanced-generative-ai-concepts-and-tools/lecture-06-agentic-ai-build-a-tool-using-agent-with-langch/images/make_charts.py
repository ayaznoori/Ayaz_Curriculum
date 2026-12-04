"""Charts from paytm_merchant_escalations.csv (dpi 200)."""
from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "paytm_merchant_escalations.csv"
OUT = Path(__file__).resolve().parent

df = pd.read_csv(DATA)


def save_bar(labels, values, title, fname, ylabel="Count"):
    fig, ax = plt.subplots(figsize=(9, 4.5))
    ax.bar(labels, values, color=["#2563eb", "#16a34a", "#d97706", "#7c3aed"][: len(labels)])
    ax.set_title(title, fontsize=12)
    ax.set_ylabel(ylabel)
    plt.xticks(rotation=15, ha="right")
    fig.tight_layout()
    fig.savefig(OUT / fname, dpi=200)
    plt.close(fig)


tool_counts = df["true_tool"].value_counts().reindex(["settlement_lookup", "refund_lookup", "none"]).fillna(0)
save_bar(
    ["Settlement tool", "Refund tool", "Single prompt"],
    tool_counts.tolist(),
    "True tool mix on 120 merchant tickets",
    "01_true_tool_mix_bar.png",
)

tier = df["merchant_tier"].value_counts().reindex(["gold", "silver", "bronze"])
save_bar(tier.index.tolist(), tier.tolist(), "Tickets by merchant tier", "02_tier_counts_bar.png")

fail_n = int(df["plan_fail_flag"].sum())
save_bar(
    ["Correct tool path", "Forced wrong tool demo"],
    [len(df) - fail_n, fail_n],
    "Plan failure demo rows in CSV",
    "03_plan_fail_bar.png",
)

status = df["ledger_status"].value_counts().reindex(["settled", "pending", "failed"]).fillna(0)
save_bar(status.index.tolist(), status.tolist(), "Ledger status on invented rows", "04_ledger_status_bar.png")

plt.figure(figsize=(9, 4.5))
plt.hist(df["days_pending"], bins=8, color="#2563eb", edgecolor="white")
plt.title("Days pending distribution")
plt.xlabel("Days pending")
plt.ylabel("Tickets")
plt.tight_layout()
plt.savefig(OUT / "05_days_pending_hist.png", dpi=200)
plt.close()

agent_n = (df["true_tool"] != "none").sum()
single_n = (df["true_tool"] == "none").sum()
save_bar(
    ["Needs agent loop", "Single prompt enough"],
    [int(agent_n), int(single_n)],
    "Agent versus single-prompt ticket counts",
    "06_agent_vs_single_bar.png",
)

print("saved charts to", OUT)