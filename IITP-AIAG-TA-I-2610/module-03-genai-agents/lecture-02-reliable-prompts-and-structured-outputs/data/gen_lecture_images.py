#!/usr/bin/env python3
"""Offline matplotlib charts for lecture-02 (mentors only)."""
from pathlib import Path

import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent.parent / "images"
ROOT.mkdir(parents=True, exist_ok=True)
DPI = 200


def bar(title, labels, values, colors, fname):
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.bar(labels, values, color=colors)
    ax.set_title(title, fontsize=13)
    ax.set_ylabel("Count")
    for i, v in enumerate(values):
        ax.text(i, v + max(values) * 0.02, str(v), ha="center", fontsize=11)
    fig.tight_layout()
    fig.savefig(ROOT / fname, dpi=DPI)
    plt.close(fig)


bar(
    "Seller A SHOP-A: 18 prose-parser zero fees vs 102 structured rows of 120 quotes",
    ["Prose parse ₹0", "Structured OK"],
    [18, 102],
    ["#dc2626", "#16a34a"],
    "01_seller_a_prose_vs_structured_quotes.png",
)
bar(
    "Seller A SHOP-A: relative token units for direct reply versus step-by-step on 4-zone sum",
    ["Direct", "Step-by-step"],
    [1, 3],
    ["#2563eb", "#d97706"],
    "02_seller_a_cot_vs_direct_tokens.png",
)
bar(
    "Seller A SHOP-A: json.loads success on 3 JSON-only mock calls versus 1 prose wrap",
    ["JSON-only OK", "Prose wrap"],
    [3, 1],
    ["#16a34a", "#dc2626"],
    "03_seller_a_json_only_parse_bar.png",
)
bar(
    "Seller A SHOP-A: schema call returns express_quote versus cod_hold intent counts in demo",
    ["express_quote", "cod_hold"],
    [2, 1],
    ["#7c3aed", "#0d9488"],
    "04_seller_a_schema_intent_bar.png",
)
bar(
    "Seller A SHOP-A: contract stages ready after JSON schema and fallback dict",
    ["JSON-only", "Schema call", "Fallback dict"],
    [1, 1, 1],
    ["#2563eb", "#d97706", "#16a34a"],
    "05_seller_a_closing_structured_ready.png",
)

print("wrote 5 PNGs to", ROOT)