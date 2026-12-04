# <font color='#1d4ed8'>Lecture Script: Vector Databases and Embeddings</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-:|
| 1 | Meaning as number lists | Explain what an embedding is: meaning represented as numbers | 30 |
| 2 | Fast similarity lookup | Describe how a vector database finds similar content fast | 28 |
| 3 | Retrieve then generate | Explain how embeddings and vector search find the right content for an LLM to use<br>Run a simple similarity search over a small set of documents in Colab | 30 |
| 4 | Store landscape skim | Survey the vector database landscape at an awareness level | 22 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: spend Topic 2 on ties at **0.9806** and tie-break by **doc_id**; keep Topic 4 naming-only with no install steps.

---

## <font color='blue'>Scenario</font>

| Search style | **Policybazaar-style** help desk finds an article | Risk if the mentor skips retrieval |
|:--|:--|:--|
| **Keyword match** | Scans **48** of **120** rows when the user says *nominee*, *KYC*, and *cashless* | Broad hits; wrong paragraph may reach **Gemini** |
| **Embedding match** | Ranks **`policy_help_docs.csv`** by cosine similarity on six stored components | Top row is **H0001** at **0.9806** for today's clash ticket |

The invented library lives in **`data/policy_help_docs.csv`**: **doc_id**, **product_lane**, **title**, **body_text**, and **emb_0**…**emb_5**.

> <font color="red">**🎯 Instructor Note**</font> Policybazaar is only the setting; articles are invented for teaching. Upload **`data/`** in **Google Colab**. Fixed review date **4 December 2026**. **`toy_embedder.py`** mirrors the same six-theme toy vectors you can recompute in class.

---

## <font color='blue'>Problem Statement</font>

Night shift mentor Dev pasted a free-text policy question into **Gemini** with zero rows from the help library. The model invented a cashless rule, and a traveller missed the real nominee **KYC** step.

> <font color='purple'>**How do embeddings, a vector store mindset, and a short Colab search pick the right paragraphs before an LLM answers?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "For policy clashes, ship **keyword search only** or **embedding similarity first**?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab**, **pandas**, **NumPy**, **`data/policy_help_docs.csv`**, and **`data/toy_embedder.py`**. Last session you injected policy snippets into prompts; the vectors masterclass gave you cosine similarity on numeric rows.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | toy embedder, CSV columns | Turn title+body into a unit vector |
| 2 | NumPy dot products | Scan or index vectors for nearest neighbours |
| 3 | `top_k_similar`, prompt string | Pack retrieved bodies into LLM context |
| 4 | awareness table | Name common vector stores without setup |

---

## <font color='blue'>How: Walking Through the Policy Help Desk</font>

```mermaid
flowchart LR
    A["Topic 1<br>Embeddings"] --> B["Topic 2<br>Vector lookup"]
    B --> C["Topic 3<br>Retrieve for LLM"]
    C --> D["Topic 4<br>Landscape"]
    D --> E["Closing<br>Grounded answer"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Meaning as Number Lists</font> `30 min`

> <font color='purple'>**After cosine similarity on reseller rows, what number list should represent help article **H0009** about nominee spelling?**</font>

### <font color='green'>Example: load one document vector from the sheet</font>

> <font color='purple'>**How many articles are in the file, what is the title start, and what are the six components?**</font>

$$\boxed{\text{embedding}(\text{text}) \in \mathbb{R}^{6},\quad \|\mathbf{e}\|_{2}=1}$$

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **120** rows; title begins *Nominee name mismatch*; vector peaks on the nominee/**KYC** theme dimension.

```python
import sys
sys.path.insert(0, "data")
import pandas as pd
from toy_embedder import vector_from_row
df = pd.read_csv("data/policy_help_docs.csv")
row = df.loc[df["doc_id"] == "H0009"].iloc[0]
v = vector_from_row(row)
print(len(df), row["title"][:28], [round(float(x), 3) for x in v])
```

**Output**

```
120 Nominee name mismatch on hea [0.0, 0.0, 1.0, 0.0, 0.0, 0.0]
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1–2** add **`data/`** so **`toy_embedder`** imports match the uploaded folder.
- **Line 3–4** load **pandas** and the helper that reads stored components.
- **Line 5** loads all invented help articles beside the notebook.
- **Line 6** picks the nominee mismatch card row.
- **Line 7–8** build the vector and print corpus size, title prefix, and rounded components.

> <font color='green'>**Result**</font> **H0009** is a unit vector dominated by the nominee/**KYC** theme — meaning lives in multiple numbers, not one keyword.

<p align="center"><img src="images/01_h0009_embedding_bar.png" alt="Bar chart of six embedding components for document H0009 with nominee KYC theme at 1.0" width="900"></p>

### <font color='green'>Extending it: query and document share direction</font>

> <font color='purple'>**Does a user question on nominee **KYC** point the same way as **H0009**?**</font>

```python
from toy_embedder import cosine_similarity, embed_text
q_same = "nominee KYC spelling mismatch on health card"
print(round(cosine_similarity(embed_text(q_same), vector_from_row(row)), 4))
```

**Output**

```
1.0
```

> <font color='green'>**Result**</font> Cosine **1.0** means the query arrow and article arrow match direction — the idea you saw when reseller vectors pointed the same way.

> <font color='#b45309'>**Common mistake**</font> Treating embedding size as word count — it is a fixed-length list learned or mapped from meaning cues.

### <font color='purple'>Quiz 1</font>

**Question:** What is an embedding in this desk workflow?

**Options:**
- A) A JPEG scan of the policy PDF
- B) A fixed-length list of numbers that represents text meaning
- C) The SQL primary key of the article row
- D) The number of words in the title

**Correct Answer:** B

**Explanation:**
- **A)** Wrong — embeddings are numeric vectors, not image scans.
- **B)** Correct — meaning is stored as numbers you can compare.
- **C)** Wrong — ids locate rows; they do not encode semantics.
- **D)** Wrong — length is about vocabulary, not the vector size.

---

## <font color='blue'>Topic 2: Fast Similarity Lookup</font> `28 min`

> <font color='purple'>**If **120** articles each carry six numbers, how does a vector database avoid rereading every paragraph on each chat?**</font>

### <font color='green'>Example: brute cosine scan on the full library</font>

> <font color='purple'>**For query *nominee KYC mismatch for cashless hospital*, how many scores fire, what is the max, and which **doc_id** wins?**</font>

$$\boxed{\cos(\mathbf{a},\mathbf{b})=\frac{\mathbf{a}\cdot\mathbf{b}}{\|\mathbf{a}\|\,\|\mathbf{b}\|}}$$

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **120** scores, max **0.9806**, winner **H0001** (cashless hospital row shares hospital + **KYC** cues).

```python
import numpy as np
from toy_embedder import cosine_similarity, embed_text, vector_from_row
query = "nominee KYC mismatch for cashless hospital"
qv = embed_text(query)
sims = [cosine_similarity(qv, vector_from_row(r)) for _, r in df.iterrows()]
best = int(np.argmax(sims))
print(len(sims), round(max(sims), 4), df.iloc[best]["doc_id"])
```

**Output**

```
120 0.9806 H0001
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** embeds the live user question with the same toy mapper.
- **Line 3** walks every stored vector — fine for **120** rows, heavy at millions.
- **Line 4–5** pick the highest cosine and print its id.

> <font color='green'>**Result**</font> A vector database keeps vectors in an index (often approximate) so you fetch only the closest ids without scanning every paragraph.

<p align="center"><img src="images/02_top3_cosine_bar.png" alt="Bar chart of top three cosine scores near 0.9806 for the nominee KYC cashless query" width="900"></p>

### <font color='green'>Extending it: top three with tie-break on **doc_id**</font>

> <font color='purple'>**Which three ids share the peak score when titles repeat every 40 rows?**</font>

```python
from toy_embedder import top_k_similar
for did, score, title in top_k_similar(query, df, k=3):
    print(did, round(score, 4), title[:32])
```

**Output**

```
H0001 0.9806 Cashless hospital list for Pune
H0041 0.9806 Cashless hospital list for Pune
H0081 0.9806 Cashless hospital list for Pune
```

> <font color='green'>**Result**</font> Ties at **0.9806** are real; production stores break them with ids, timestamps, or lane filters.

<p align="center"><img src="images/04_lane_counts_bar.png" alt="Bar chart of document counts by health motor life and travel lanes totaling 120" width="900"></p>

### <font color='purple'>Quiz 2</font>

**Question:** Why use a vector database instead of rereading every help paragraph?

**Options:**
- A) To delete duplicate PDFs automatically
- B) To convert SQL joins into JSON
- C) To colour charts in Matplotlib
- D) To fetch nearest vectors quickly via an index

**Correct Answer:** D

**Explanation:**
- **A)** Wrong — deduplication is a separate cleanup task.
- **B)** Wrong — vector stores are not general SQL replacements.
- **C)** Wrong — charts are for humans, not retrieval speed.
- **D)** Correct — indexes approximate nearest neighbours at scale.

---

## <font color='blue'>Topic 3: Retrieve Then Generate</font> `30 min`

> <font color='purple'>**Context injection last week needed the right rows — how do embeddings pick paragraphs before **Gemini** answers?**</font>

### <font color='green'>Example: keyword scan versus one vector winner</font>

> <font color='purple'>**How many rows mention the keywords, and which id wins the vector race?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **48** keyword hits versus vector winner **H0001** — breadth vs focused similarity.

```python
from toy_embedder import keyword_hits, top_k_similar
kw = keyword_hits(query, df)
top_id = top_k_similar(query, df, k=1)[0][0]
print(kw, top_id)
```

**Output**

```
48 H0001
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** imports the keyword counter and ranked search helper.
- **Line 2–3** compare substring hits to the best cosine id.

> <font color='green'>**Result**</font> Keywords cast a wide net (**48** rows); embeddings rank the closest meaning first (**H0001**).

<p align="center"><img src="images/03_keyword_vs_vector_bar.png" alt="Bar chart comparing 48 keyword hit rows with best cosine score times 100" width="900"></p>

### <font color='green'>Extending it: build the LLM context block</font>

> <font color='purple'>**What text lands in the prompt body, and does **KYC** appear?**</font>

```python
top3 = top_k_similar(query, df, k=3)
parts = [df.loc[df["doc_id"] == did].iloc[0]["body_text"] or "" for did, _, _ in top3]
context = "\n".join(p for p in parts if p)
prompt = f"Context:\n{context}\nQuestion: {query}\nAnswer:"
print(len(context), "KYC" in prompt)
```

**Output**

```
212 True
```

> <font color='green'>**Result**</font> Retrieved bodies become the grounded context you inject before the model drafts — retrieve first, then generate.

### <font color='purple'>Quiz 3</font>

**Question:** In this workflow, when should retrieved paragraphs reach the LLM?

**Options:**
- A) Before the model drafts the answer
- B) Only after learners submit the feedback poll
- C) Never — prompts must stay empty
- D) Only when the CSV has exactly 100 rows

**Correct Answer:** A

**Explanation:**
- **A)** Correct — grounding happens first, generation second.
- **B)** Wrong — polls are unrelated to retrieval timing.
- **C)** Wrong — empty prompts caused Dev's hallucination.
- **D)** Wrong — row count is teaching data size, not a gate.

---

## <font color='blue'>Topic 4: Store Landscape Skim</font> `22 min`

> <font color='purple'>**If your team outgrows a CSV of six-number columns, what categories of vector store exist?**</font>

### <font color='green'>Example: awareness map without installs</font>

> <font color='purple'>**Which options are in-memory, embedded in Postgres, or managed cloud?**</font>

| Name | Hosting style | When teams mention it |
|:--|:--|:--|
| **FAISS** | In-memory library on your machine | Prototype search on a laptop |
| **Chroma** | Lightweight local or small server | Course labs and quick demos |
| **pgvector** | Extension inside **PostgreSQL** | You already run SQL ops data |
| **Pinecone** | Managed cloud index | Hands-off scaling for apps |
| **Weaviate** | Managed or self-hosted graph+vectors | Metadata filters with vectors |

#### <font color='#c2410c'>Logic Explanation</font>

- Pick **pgvector** when analytics tables already live in Postgres.
- Pick **FAISS** or **Chroma** when you are still experimenting on Colab.
- Pick **Pinecone** or **Weaviate** when uptime and scale matter more than DIY tuning.

<p align="center"><img src="images/06_vdb_landscape_bar.png" alt="Horizontal bar chart of awareness scores for FAISS Chroma pgvector Pinecone and Weaviate" width="900"></p>

### <font color='green'>Extending it: lane mix in the teaching CSV</font>

> <font color='purple'>**How many articles per **product_lane** are you indexing today?**</font>

```python
print(df["product_lane"].value_counts().sort_index().to_dict())
```

**Output**

```
{'health': 31, 'life': 30, 'motor': 30, 'travel': 29}
```

> <font color='green'>**Result**</font> Real desks add metadata filters (lane, city, language) on top of vector scores — awareness today, configuration later.

### <font color='purple'>Quiz 4</font>

**Question:** Which pairing is the best fit for a team that already stores claims in Postgres?

**Options:**
- A) **FAISS** only in a Jupyter RAM cell forever
- B) Uninstall SQL and move everything to screenshots
- C) **pgvector** beside existing tables
- D) Delete embeddings to save disk

**Correct Answer:** C

**Explanation:**
- **A)** Wrong — **FAISS** is great for prototypes, not always for shared SQL ops.
- **B)** Wrong — SQL still holds structured claims data.
- **C)** Correct — **pgvector** adds similarity inside Postgres.
- **D)** Wrong — you need vectors to search by meaning.

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

Dev's mistake was generating before retrieval. Tonight's desk run pulls motor-garage articles before **Gemini** speaks.

> <font color='purple'>**1. What is an embedding for article **H0009**?**</font>

A unit vector with nominee/**KYC** theme on component **emb_2**.

> <font color='purple'>**2. What does vector search return for the motor photo question?**</font>

```python
user_q = "Can I file a motor claim without garage photos?"
hits = top_k_similar(user_q, df, k=2)
print(hits[0][0], hits[1][0], round(hits[0][1], 3))
```

**Output**

```
H0004 H0084 0.949
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1–3** reuse Topic 3 search on a motor-themed user question.
- Top ids **H0004** and **H0084** carry garage/accident cues before any LLM draft.

<p align="center"><img src="images/05_motor_top5_bar.png" alt="Bar chart of top five cosine scores for motor garage photo question" width="900"></p>

### <font color='green'>Outcome</font>

| | Keyword-only paste | Embedding retrieval first |
|:--|:-:|:-:|
| Rows considered | **48** loose hits | **3** ranked neighbours |
| Peak cosine | n/a | **0.9806** on clash query |
| **Gemini** input | Question alone | Question + **212**-char context |
| Poll answer | Loses | **Embedding similarity first** |

> <font color='green'>**Therefore,**</font> Store meaning as vectors, let the index fetch close articles, inject those paragraphs, then call the LLM — Dev's blank prompt becomes a grounded answer.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: **embedding similarity first**; keywords alone overwrote **KYC** detail.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Explain what an embedding is: meaning represented as numbers | Text becomes a fixed-length numeric vector you can compare |
| Describe how a vector database finds similar content fast | Indexes return nearest vectors without scanning every row |
| Explain how embeddings and vector search find the right content for an LLM to use | Retrieve relevant bodies, then generate with that context |
| Run a simple similarity search over a small set of documents in Colab | `top_k_similar` on **120** CSV rows reproduces ranked neighbours |
| Survey the vector database landscape at an awareness level | **FAISS**, **Chroma**, **pgvector**, **Pinecone**, **Weaviate** cover lab to cloud |
| **Practical value** | Policy and support desks cut hallucinated rules when search precedes the chat model |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.