"""Generate 120 invented Groww-style investor query rows (seed 2611)."""
from __future__ import annotations

import csv
import random
from pathlib import Path

BASE = Path(__file__).resolve().parent
OUT = BASE / "groww_investor_queries.csv"
SEED = 2611
N = 120

ROUTES = ("tax", "redeem", "sip_change", "kyc")
TIERS = ("beginner", "active", "premium")
PRODUCTS = ("ELSS", "index", "debt", "flexi_cap", "sip")

QUERY_BANK = {
    "tax": [
        "ELSS lock-in ends next month—how much tax on gains?",
        "Show tax on flexi cap redemption this year",
        "80C proof for ELSS SIP paused in March",
    ],
    "redeem": [
        "Redeem index fund units to pay hostel fees",
        "Withdraw debt fund after 3-year completion",
        "Sell flexi cap partial units tonight",
    ],
    "sip_change": [
        "SIP paused but EMI still debited",
        "Increase monthly SIP from 500 to 2000",
        "Stop sip on index fund but keep ELSS running",
    ],
    "kyc": [
        "PAN photo rejected on KYC screen",
        "Aadhaar mismatch blocks new folio",
        "Nominee update pending since last week",
    ],
}

SNIPPETS = {
    "tax": "Policy: ELSS gains taxed at slab after lock-in; LTCG rules apply post 2024 budget.",
    "redeem": "Policy: Redeem only after cut-off 3pm; units settle T+1 for index funds.",
    "sip_change": "Policy: SIP pause stops future debits within 2 working days.",
    "kyc": "Policy: KYC must match PAN and Aadhaar name within one character gap.",
    "": "",
}


def main() -> None:
    rng = random.Random(SEED)
    rows = []
    for i in range(1, N + 1):
        route = rng.choice(ROUTES)
        tier = rng.choices(TIERS, weights=[4, 5, 2], k=1)[0]
        product = rng.choice(PRODUCTS)
        text = rng.choice(QUERY_BANK[route])
        if i == 7:
            text = "   elss   tax   slip   missing   "
        if i == 19:
            text = (
                "Need help understanding switch from debt to index, pause sip, and redeem partial "
                "units while kyc nominee field still shows pending"
            )
        if i == 44:
            route = "sip_change"
            text = QUERY_BANK["sip_change"][0]
        snippet = SNIPPETS[route]
        if i in {12, 33, 91}:
            snippet = "-"
        if i == 88:
            snippet = SNIPPETS["kyc"]
            route = "kyc"
        rows.append(
            {
                "query_id": f"G{i:04d}",
                "investor_tier": tier,
                "query_text": text,
                "product_tag": product,
                "policy_snippet": snippet,
                "true_route": route,
            }
        )
    with OUT.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(
            f,
            fieldnames=[
                "query_id",
                "investor_tier",
                "query_text",
                "product_tag",
                "policy_snippet",
                "true_route",
            ],
        )
        w.writeheader()
        w.writerows(rows)
    print("wrote", OUT, "rows", len(rows))


if __name__ == "__main__":
    main()