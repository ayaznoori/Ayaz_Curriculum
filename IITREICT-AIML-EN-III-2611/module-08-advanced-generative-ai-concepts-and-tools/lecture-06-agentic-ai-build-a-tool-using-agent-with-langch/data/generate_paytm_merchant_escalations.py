"""Generate invented Paytm-style merchant escalation rows (seed 2611, 120 rows)."""
from __future__ import annotations

import csv
import random
from pathlib import Path

SEED = 2611
N = 120
OUT = Path(__file__).with_name("paytm_merchant_escalations.csv")

ISSUES = [
    ("settlement", "settlement_lookup", "Where is settlement {sid} for ₹{amt}?"),
    ("refund", "refund_lookup", "Refund status for order {sid} worth ₹{amt}"),
    ("faq", "none", "What is the UPI settlement window for weekends?"),
    ("combo", "settlement_lookup", "Settlement {sid} delayed {days} days, amount ₹{amt}"),
]

TIERS = ["gold", "silver", "bronze"]
STATUSES = ["settled", "pending", "failed"]


def main() -> None:
    rng = random.Random(SEED)
    rows: list[dict[str, str | int]] = []
    for i in range(1, N + 1):
        kind, tool, tmpl = rng.choice(ISSUES)
        sid = f"STM{i:04d}" if kind != "faq" else "-"
        amt = rng.randint(120, 98000)
        if i in (3, 88):
            amt = 12
        if i in (7, 99):
            amt = 99999
        days = rng.randint(0, 14)
        if i in (15, 60, 111):
            days = 0
        if i in (42, 77):
            days = 14
        status = rng.choices(STATUSES, weights=[5, 3, 1])[0]
        plan_fail = 1 if i in (5, 23, 41, 58, 72, 91) else 0
        memory_turn = rng.randint(0, 3)
        if i in (10, 50, 100):
            memory_turn = 0
        text = tmpl.format(sid=sid, amt=amt, days=days)
        if kind == "faq":
            text = tmpl
        rows.append(
            {
                "ticket_id": f"T{i:04d}",
                "merchant_tier": rng.choice(TIERS),
                "issue_text": text,
                "true_tool": tool,
                "settlement_id": sid,
                "amount_rupees": amt,
                "days_pending": days,
                "ledger_status": status,
                "plan_fail_flag": plan_fail,
                "memory_prior_ticket": f"T{i - 1:04d}" if memory_turn else "-",
            }
        )

    fields = list(rows[0].keys())
    with OUT.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)
    print("wrote", OUT, "rows", len(rows))


if __name__ == "__main__":
    main()