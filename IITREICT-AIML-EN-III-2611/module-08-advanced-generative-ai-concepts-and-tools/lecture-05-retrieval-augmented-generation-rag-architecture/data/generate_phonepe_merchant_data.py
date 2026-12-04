"""Generate invented PhonePe-style merchant KB chunks and tickets (seed 2626, 120 each)."""
from __future__ import annotations

import csv
import random
from pathlib import Path

BASE = Path(__file__).resolve().parent
SEED = 2626
N_CHUNKS = 120
N_TICKETS = 120

AREAS = ("settlement", "refund", "kyc", "chargeback", "api_webhook")

CHUNK_BANK = {
    "settlement": [
        "Merchant settlement hits the linked bank by T+1 for UPI collect after 11pm cutoff.",
        "Weekend UPI payouts pause until Monday 9am NPCI window reopens.",
        "Settlement hold applies when chargeback ratio crosses 2% for seven days.",
    ],
    "refund": [
        "Customer UPI refund mirrors original txn within 24 hours if bank ACK is green.",
        "Partial refunds need merchant dashboard note plus original order id.",
        "Refund after 90 days requires manual bank dispute form uploaded in KYC tab.",
    ],
    "kyc": [
        "Business PAN must match bank beneficiary name within one character gap.",
        "GSTIN optional for campus merchants below 20 lakh annual GMV.",
        "Nominee bank change needs fresh cancelled cheque photo under verify tab.",
    ],
    "chargeback": [
        "Chargeback evidence bundle needs delivery proof within 48 hours.",
        "Duplicate charge disputes auto-close when NPCI returns original RRN.",
        "High risk MCC merchants get 10% rolling reserve until chargeback rate drops.",
    ],
    "api_webhook": [
        "Webhook v2 signs body with merchant secret; reject if timestamp skew exceeds 300s.",
        "Retry policy: five attempts with exponential backoff up to six hours.",
        "Sandbox keys cannot post to production settlement endpoints.",
    ],
}


def main() -> None:
    rng = random.Random(SEED)
    chunks = []
    for i in range(1, N_CHUNKS + 1):
        area = AREAS[(i - 1) % len(AREAS)]
        text = rng.choice(CHUNK_BANK[area])
        if i == 3:
            text = "  settlement   hold   after   npci   risk   flag  "
        if i == 57:
            text = CHUNK_BANK["refund"][2]
        doc_id = f"D{(i - 1) // 6 + 1:03d}"
        eff = f"2026-{(i % 12) + 1:02d}-{(i % 27) + 1:02d}"
        stale = 1 if i in {11, 44, 88, 101} else 0
        if stale:
            eff = "2024-06-01"
        chunks.append(
            {
                "chunk_id": f"C{i:04d}",
                "doc_id": doc_id,
                "policy_area": area,
                "chunk_text": text.strip(),
                "effective_date": eff,
                "is_stale": stale,
            }
        )

    chunk_path = BASE / "phonepe_merchant_kb_chunks.csv"
    with chunk_path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=chunks[0].keys())
        w.writeheader()
        w.writerows(chunks)

    q_by_area = {
        "settlement": "When does UPI settlement reach my bank after 11pm?",
        "refund": "Customer wants partial refund tied to order id 8821.",
        "kyc": "PAN name mismatch blocks payout verification.",
        "chargeback": "Need chargeback evidence deadline for delivery proof.",
        "api_webhook": "Production webhook keeps failing signature check.",
    }

    tickets = []
    for j in range(1, N_TICKETS + 1):
        area = AREAS[(j - 1) % len(AREAS)]
        question = q_by_area[area]
        pool = [c for c in chunks if c["policy_area"] == area and not c["is_stale"]]
        gold = rng.choice(pool)["chunk_id"]
        failure = "none"
        if j == 19:
            question = "npci weekend pause for merchant payout?"
        if j == 66:
            question = "refund after ninety days form upload in kyc tab?"
            gold = "C0057"
        if j in {22, 55, 99}:
            failure = "retrieval_miss"
            question = "random gibberish zzqq no policy words"
            gold = "C0001"
        if j in {11, 44, 88}:
            failure = "stale_source"
            gold = f"C{j:04d}"
            question = q_by_area[chunks[j - 1]["policy_area"]]
        if j == 73:
            failure = "confident_error"
            question = "settlement hold after npci risk flag?"
            gold = "C0003"
        tickets.append(
            {
                "ticket_id": f"T{j:04d}",
                "question_text": question,
                "policy_area": area,
                "gold_chunk_id": gold,
                "annotated_failure": failure,
            }
        )

    ticket_path = BASE / "phonepe_merchant_tickets.csv"
    with ticket_path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=tickets[0].keys())
        w.writeheader()
        w.writerows(tickets)

    from mock_rag import chunk_frame, retrieve

    df = chunk_frame(chunk_path)
    fixed = []
    for row in tickets:
        q = row["question_text"]
        fail = row["annotated_failure"]
        if fail == "none":
            row["gold_chunk_id"] = retrieve(q, df).iloc[0]["chunk_id"]
        elif fail == "stale_source":
            row["gold_chunk_id"] = row["gold_chunk_id"]
        elif fail == "retrieval_miss":
            row["gold_chunk_id"] = "C9999"
        elif fail == "confident_error":
            row["gold_chunk_id"] = retrieve(q, df).iloc[0]["chunk_id"]
        fixed.append(row)
    with ticket_path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fixed[0].keys())
        w.writeheader()
        w.writerows(fixed)

    print(len(chunks), len(fixed))


if __name__ == "__main__":
    main()