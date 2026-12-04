#!/usr/bin/env python3
"""Charts from razorpay_merchant_ai_requests.csv — dpi 200."""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent / "data"
OUT = Path(__file__).resolve().parent
df = pd.read_csv(ROOT / "razorpay_merchant_ai_requests.csv")
gen = df[df["model_kind"] == "generative"]

plt.rcParams.update({"font.size": 11})


def bar_h(labels, values, title, fname, xlab="Count"):
    fig, ax = plt.subplots(figsize=(9, 4.5))
    y = range(len(labels))
    ax.barh(list(y), values, color="#2563eb")
    ax.set_yticks(list(y))
    ax.set_yticklabels(labels)
    ax.set_xlabel(xlab)
    ax.set_title(title)
    for i, v in enumerate(values):
        ax.text(v + 0.5, i, str(v), va="center")
    fig.tight_layout()
    fig.savefig(OUT / fname, dpi=200)
    plt.close(fig)


bar_h(
    ["Generative requests", "Predictive ML requests"],
    [98, 22],
    "Model kind mix on 120 merchant AI routes",
    "01_model_kind_mix.png",
)

bar_h(
    ["Gemini family", "GPT family", "Llama family"],
    [40, 32, 26],
    "Foundation vendor tags among 98 generative routes",
    "02_foundation_vendor_mix.png",
)

mod = gen["modality"].value_counts()
bar_h(
    list(mod.index),
    mod.tolist(),
    "Modality on generative routes",
    "03_generative_modality.png",
)

fit = df["analyst_fit"].value_counts().reindex(
    ["strong_fit", "caution", "wrong_tool"], fill_value=0
)
bar_h(
    ["Strong fit", "Use with caution", "Wrong tool"],
    fit.tolist(),
    "Analyst fit labels across 120 routes",
    "04_analyst_fit_counts.png",
)

open_n = int((gen["access_tier"] == "open_weights").sum())
closed_n = len(gen) - open_n
bar_h(
    ["Open weights (Llama)", "Closed API (GPT/Gemini)"],
    [open_n, closed_n],
    "Open versus closed among generative routes",
    "05_open_vs_closed_generative.png",
)

print("saved charts to", OUT)