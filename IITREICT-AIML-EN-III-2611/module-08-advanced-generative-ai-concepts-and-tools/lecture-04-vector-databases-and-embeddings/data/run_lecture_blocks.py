"""Run all lecture-script Python blocks in cumulative order (mentor check)."""
from __future__ import annotations

import numpy as np
import pandas as pd

from toy_embedder import cosine_similarity, embed_text, keyword_hits, top_k_similar, vector_from_row

# Topic 1 Example
df = pd.read_csv("policy_help_docs.csv")
row = df.loc[df["doc_id"] == "H0009"].iloc[0]
v = vector_from_row(row)
print(len(df), row["title"][:28], [round(float(x), 3) for x in v])

# Topic 1 Extending
q_same = "nominee KYC spelling mismatch on health card"
qv = embed_text(q_same)
dv = vector_from_row(row)
print(round(cosine_similarity(qv, dv), 4))

# Topic 2 Example — brute scan count
query = "nominee KYC mismatch for cashless hospital"
qv2 = embed_text(query)
sims = []
for _, r in df.iterrows():
    sims.append(cosine_similarity(qv2, vector_from_row(r)))
print(len(sims), round(max(sims), 4), int(np.argmax(sims)) + 1)

# Topic 2 Extending top-3
top3 = top_k_similar(query, df, k=3)
for t in top3:
    print(t[0], round(t[1], 4), t[2][:32])

# Topic 3 Example keyword vs vector
kw = keyword_hits(query, df)
print(kw, top3[0][0])

# Topic 3 RAG snippet pack
parts = [df.loc[df["doc_id"] == did].iloc[0]["body_text"] for did, _, _ in top3]
context = "\n".join(p for p in parts if p)
prompt = f"Context:\n{context}\nQuestion: {query}\nAnswer:"
print(len(context), "KYC" in prompt)

# Topic 4 landscape counts (awareness table backing)
lanes = df["product_lane"].value_counts().sort_index()
print(lanes.to_dict())

# Closing block
user_q = "Can I file a motor claim without garage photos?"
hits = top_k_similar(user_q, df, k=2)
print(hits[0][0], hits[1][0], round(hits[0][1], 3))