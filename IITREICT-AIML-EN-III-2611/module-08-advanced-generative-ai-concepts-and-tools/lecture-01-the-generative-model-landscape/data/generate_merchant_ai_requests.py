#!/usr/bin/env python3
"""Generate razorpay_merchant_ai_requests.csv — 120 rows, seed 2611."""
import csv
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parent
random.seed(2611)

TASKS = [
    ("predict_settlement_delay", "predictive_ml", "sklearn_pipeline", "tabular", "closed_api", 1),
    ("predict_fraud_score", "predictive_ml", "sklearn_pipeline", "tabular", "closed_api", 1),
    ("draft_support_reply", "generative", "gpt", "text", "closed_api", 0),
    ("draft_support_reply", "generative", "gemini", "text", "closed_api", 0),
    ("summarize_dispute", "generative", "gpt", "text", "closed_api", 0),
    ("summarize_dispute", "generative", "llama", "text", "open_weights", 0),
    ("draft_policy_faq", "generative", "gemini", "text", "closed_api", 0),
    ("draft_policy_faq", "generative", "llama", "text", "open_weights", 0),
    ("image_kyc_hint", "generative", "gpt", "image_text", "closed_api", 0),
    ("image_kyc_hint", "generative", "gemini", "image_text", "closed_api", 0),
]

TIERS = ["starter", "growth", "enterprise"]
FITS = ["strong_fit", "caution", "wrong_tool"]

rows = []
for i in range(1, 121):
    task, kind, vendor, modality, access, needs_exact = random.choice(TASKS)
    tier = random.choice(TIERS)
    if kind == "predictive_ml" and needs_exact:
        fit = "strong_fit"
    elif kind == "generative" and needs_exact:
        fit = "wrong_tool"
    elif kind == "generative" and task in ("draft_support_reply", "summarize_dispute"):
        fit = random.choice(["strong_fit", "strong_fit", "caution"])
    elif kind == "generative" and task == "draft_policy_faq":
        fit = random.choice(["strong_fit", "caution", "caution"])
    elif task == "image_kyc_hint":
        fit = random.choice(["strong_fit", "caution"])
    else:
        fit = random.choice(FITS)
    rows.append(
        {
            "request_id": f"RZP-{i:04d}",
            "merchant_tier": tier,
            "task_type": task,
            "model_kind": kind,
            "vendor_tag": vendor,
            "modality": modality,
            "access_tier": access,
            "needs_exact_count": needs_exact,
            "analyst_fit": fit,
        }
    )

out = ROOT / "razorpay_merchant_ai_requests.csv"
with out.open("w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader()
    w.writerows(rows)

print("wrote", out.name, len(rows))