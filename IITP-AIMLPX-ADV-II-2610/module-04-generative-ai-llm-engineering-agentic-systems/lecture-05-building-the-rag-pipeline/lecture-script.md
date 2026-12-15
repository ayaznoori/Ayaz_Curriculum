# <font color='#1d4ed8'>Lecture Script: Building the RAG Pipeline</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Retriever budget | Configure a retriever's top-k and score threshold for a stated context budget | 28 |
| 2 | Rerank pass | Explain how a reranker raises precision over embedding similarity alone | 26 |
| 3 | Context and citations | Format retrieved chunks into a context block with numbered source markers<br>Implement citations that attach a source reference to each claim in the answer | 32 |
| 4 | End-to-end pipeline | Build a working retrieval-augmented pipeline over a provided document corpus | 24 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 1 loads all **120** policy lines; Topic 4 runs the full in-memory pipeline before the Closing poll.

---
## <font color='blue'>Scenario</font>

An **IRCTC-style** refund queue now sits inside **Seller A** marketplace support for shop id **SHOP-A**.

**The single risk:** a confident sentence with the wrong policy clause id forces a human reopen on every high-value refund.

1. **120** clause rows live in `data/policy_lines.txt` for the SHOP-A travel-and-refund bundle
2. **10** spot-checked Monday tickets started the audit; **3** answers cited the wrong clause id while sounding certain
3. Gemini answers must carry **numbered source markers**, not guessed ids from model memory
4. Class uses an in-memory vector dict today; production can swap in **Chroma** without changing the notebook math

> <font color="red">**🎯 Instructor Note**</font> IRCTC is framing only. Clause ids and ticket labels are invented for teaching with no claim about IRCTC or Seller A.

---

## <font color='blue'>Problem Statement</font>

Riya deployed a retrieval notebook for Seller A on Friday. On Monday she spot-checked **10** refund tickets from the SHOP-A queue. Seven citations matched the gold clause id, but **3** answers sounded fluent yet pointed at neighbour clauses the buyer never triggered. Reviewers stopped trusting the bot right when **120** new policy rows landed from the weekend edit.

> <font color='purple'>**How do top-k limits, score thresholds, reranking, numbered context blocks, and citations keep SHOP-A refund answers tied to the right clause id?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Citations in buyer-facing text need **numbers**, **emojis**, or **none**?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab** with uploaded `data/mock_gemini.py` and `data/policy_lines.txt`. Last session you chunked text, embedded clauses, and queried an in-memory dict; today you budget top-k, rerank, format `[1]` markers, and glue a full pipeline. Call **Google Gemini** through the same `chat` helper when you want a final answer sentence. In production teams often persist vectors in **Chroma**; class keeps an in-memory store so every step stays visible.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | `budget`, `k`, `score_floor` | Fit chunks inside the context window |
| 2 | keyword-aware rerank | Raise precision beyond cosine alone |
| 3 | `[n]` context block | Map claims to clause ids |
| 4 | `rag_pipeline` function | Load, retrieve, rerank, cite, answer |

---
## <font color='blue'>How: Walking Through SHOP-A Refund Queue</font>

```mermaid
flowchart LR
    A["Topic 1<br>top-k budget"] --> B["Topic 2<br>Rerank"]
    B --> C["Topic 3<br>Numbered context"]
    C --> D["Topic 4<br>Full pipeline"]
    D --> E["Closing<br>Ready rows"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

<p align="center"><img src="images/01_policy_rows_bar.png" alt="Bar chart of 120 policy clause rows in policy_lines.txt for Seller A SHOP-A" width="900"></p>
## <font color='blue'>Topic 1: Retriever Budget and Threshold</font> `28 min`

> <font color='purple'>**How many clause chunks fit the stated context budget?**</font>

You already queried vectors with top-k neighbours in the prior session. Today you start from a **character budget** so the retrieved block leaves room for instructions and the buyer question.

### <font color='green'>Example: load SHOP-A policy corpus</font>

> <font color='purple'>**How many policy rows load from `data/policy_lines.txt`?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect `policy_lines 120` in the output.

We load the SHOP-A policy file and print how many lines are ready for retrieval.

```python
import sys, os
sys.path.insert(0, "data")
os.environ["GEMINI_KEY"] = "ixigo-campus-demo-2610"
from pathlib import Path
from mock_gemini import embed, cosine, chat
policy_lines = Path("data/policy_lines.txt").read_text().strip().splitlines()
print("policy_lines", len(policy_lines), "seller", "Seller A", "shop", "SHOP-A")
```

**Output**

```
policy_lines 120 seller Seller A shop SHOP-A
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1 to 2** put uploaded `data/` on the path and set the campus `GEMINI_KEY`.
- **Lines 4 to 5** import helpers and read the clause file mentors uploaded beside the notebook.
- **Line 6** prints row count plus Seller A and SHOP-A labels used across charts.

> <font color='green'>**Result**</font> **120** policy lines load for Seller A shop SHOP-A.

### <font color='green'>Example: compute top-k from budget</font>

> <font color='purple'>**What k and score floor print for the desk defaults?**</font>

```python
context_budget = 600
chars_per_chunk = 120
top_k = context_budget // chars_per_chunk
score_floor = 0.35
print("top_k", top_k, "score_floor", score_floor)
```

**Output**

```
top_k 5 score_floor 0.35
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** stores a 600-character context budget for sources only.
- **Line 2** assumes each clause snippet averages 120 characters in the prompt block.
- **Lines 3 to 4** divide budget by chunk size and set a cosine floor of 0.35.

> <font color='green'>**Result**</font> top-k prints **5** with floor **0.35**.

### <font color='green'>Extending it: embed every clause once</font>

> <font color='purple'>**How many dict entries land in the in-memory store?**</font>

```python
STORE = {}
for raw in policy_lines:
    cid, text = raw.split("|", 1)
    STORE[cid] = {"text": text, "vec": embed(text)}
print("stored", len(STORE))
```

**Output**

```
stored 120
```

<p align="center"><img src="images/02_audit_wrong_clause_bar.png" alt="Bar chart of 7 correct citations versus 3 wrong clause ids on 10 SHOP-A refund tickets" width="900"></p>
> <font color='green'>**Result**</font> One STORE entry per clause id holds text and its embedding vector.

### <font color='purple'>Quiz 1</font>

**Question:** Raising top-k without widening the context budget usually does what?

**Options:**
- A) Shrinks each chunk to zero characters
- B) Forces SQL joins on ticket ids
- C) Removes the need for embeddings
- D) Squeezes more chunks into the same window

**Correct Answer:** D

**Explanation:**
- **A)** Chunks cannot shrink without rewriting text.
- **B)** SQL is unrelated to vector retrieval.
- **C)** Embeddings are still required.
- **D)** Higher k packs more neighbours into the fixed budget.
## <font color='blue'>Topic 2: Rerank for Precision</font> `26 min`

> <font color='purple'>**Why reorder cosine hits before building the prompt?**</font>

Cosine search returns many near matches. A rerank step sorts them again using extra signals like shared keywords. That way the best clause sits at the top before you paste context into the prompt.

### <font color='green'>Example: keyword bonus helper</font>

> <font color='purple'>**Is the keyword bonus helper defined?**</font>

We define a small keyword bonus helper before reranking cosine hits.

```python
def keyword_bonus(question, text):
    words = {w for w in question.lower().split() if len(w) > 3}
    return 0.03 * sum(1 for w in words if w in text.lower())
print("bonus_ready", callable(keyword_bonus))
```

**Output**

```
bonus_ready True
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1 to 3** count overlapping words longer than three characters between question and clause.
- **Line 4** prints a flag so mentors know the helper exists before retrieve runs.

> <font color='green'>**Result**</font> The keyword bonus helper is ready for retrieve.

### <font color='green'>Example: retrieve then trim to k</font>

> <font color='purple'>**Which clause id wins the first retrieval pass?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect `top_clause P1` when the question mentions refund and SHOP-A.

```python
def retrieve(question, mem, k, floor):
    qv = embed(question)
    ranked = sorted(
        ((cid, cosine(qv, rec["vec"]) + keyword_bonus(question, rec["text"])) for cid, rec in mem.items()),
        key=lambda x: -x[1],
    )
    return [(c, round(s, 4)) for c, s in ranked if s >= floor][:k]
question = "refund within five days for SHOP-A buyer"
hits = retrieve(question, STORE, top_k, score_floor)
print("top_clause", hits[0][0], "hit_count", len(hits))
```

**Output**

```
top_clause P1 hit_count 5
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1 to 7** score every clause with cosine plus the keyword bonus, sort, and trim to k above the floor.
- **Lines 8 to 10** ask a refund question and print the top id plus how many clauses survived the floor.

> <font color='green'>**Result**</font> Retrieval returns a refund clause at the top of the hit list.

### <font color='green'>Extending it: rerank refund neighbours</font>

> <font color='purple'>**Does rerank keep refund clauses ahead of look-alikes?**</font>

```python
def rerank(question, hits, mem):
    def score(pair):
        cid, base = pair
        bonus = 0.06 if "refund" in question.lower() and "refund" in mem[cid]["text"].lower() else 0
        return base + bonus
    return sorted(hits, key=score, reverse=True)

reranked = rerank(question, hits, STORE)
print("rerank_top", reranked[0][0])
```

**Output**

```
rerank_top P1
```

<p align="center"><img src="images/03_rerank_refund_bar.png" alt="Bar chart comparing cosine-only versus rerank precision index for Seller A SHOP-A refund tickets" width="900"></p>
> <font color='green'>**Result**</font> Rerank adds a small refund bonus so precision rises over embedding similarity alone.

### <font color='purple'>Quiz 2</font>

**Question:** A reranker mainly improves which retrieval quality?

**Options:**
- A) Precision of the final context
- B) Git branch names
- C) CSV delimiter choice
- D) GPU driver version

**Correct Answer:** A

**Explanation:**
- **A)** Reranking reorders chunks for sharper prompts.
- **B)** Git branches are unrelated.
- **C)** CSV delimiters do not change vectors.
- **D)** Drivers are infrastructure only.
## <font color='blue'>Topic 3: Numbered Context and Citations</font> `32 min`

> <font color='purple'>**How do source markers tie claims to clause ids?**</font>

Buyers trust answers more when each fact points to a source id. Numbered lines in the context block map line one to P1 and line two to P2. The model can quote those markers in its reply.

### <font color='green'>Example: format the context block</font>

> <font color='purple'>**How many numbered markers appear in the block?**</font>

We build a numbered context block from reranked clause ids.

```python
def build_context(block_hits, mem, limit=3):
    lines_out = []
    for idx, (cid, _) in enumerate(block_hits[:limit], 1):
        lines_out.append(f"[{idx}] {cid}: {mem[cid]['text']}")
    return "\n".join(lines_out)

context_block = build_context(reranked, STORE, 3)
print("source_markers", context_block.count("["))
print(context_block.splitlines()[0][:40])
```

**Output**

```
source_markers 3
[1] P1: SHOP-A refund within five workin
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1 to 5** walk reranked hits and prefix each clause with `[n]` markers.
- **Line 8** builds the block used in the Gemini prompt.
- **Lines 9 to 10** count markers and preview the first line for mentors.

> <font color='green'>**Result**</font> Three numbered sources format the context block.

### <font color='green'>Example: load the Monday spot rows</font>

> <font color='purple'>**How many spot-check tuples are in the audit list?**</font>

```python
spot_a = [
    ("SA01", "P1", "P1"), ("SA02", "P1", "P1"), ("SA03", "P2", "P2"),
    ("SA04", "P3", "P3"), ("SA05", "P1", "P9"),
]
spot_b = [
    ("SA06", "P2", "P2"), ("SA07", "P1", "P1"), ("SA08", "P4", "P4"),
    ("SA09", "P1", "P18"), ("SA10", "P3", "P12"),
]
spot_checks = spot_a + spot_b
print("spot_rows", len(spot_checks))
```

**Output**

```
spot_rows 10
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1 to 4** hold the first five Monday tuples with ticket id, gold clause, and cited clause.
- **Lines 5 to 8** append five more tuples, including three deliberate mismatches for teaching.
- **Line 9** prints the combined length.

> <font color='green'>**Result**</font> Ten spot-check tuples load for the audit story.

### <font color='green'>Example: count wrong clause citations</font>

> <font color='purple'>**How many of 10 tickets cited the wrong clause id before fixes?**</font>

```python
wrong = sum(1 for _tid, gold, cited in spot_checks if gold != cited)
print("wrong_clause_ids", wrong, "of", len(spot_checks))
```

**Output**

```
wrong_clause_ids 3 of 10
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** counts tuples where cited clause id differs from gold.
- **Line 2** prints the wrong count and denominator for the poll and charts.

> <font color='green'>**Result**</font> **3** wrong clause ids appeared in the **10** ticket sample.

### <font color='green'>Extending it: attach markers to claims</font>

> <font color='purple'>**Does the draft sentence include a citation marker?**</font>

```python
draft = "Refund within five working days after cancel. [1]"
print("claim_cites_marker", "[1]" in draft)
print("first_source_id", reranked[0][0])
```

**Output**

```
claim_cites_marker True
first_source_id P1
```

<p align="center"><img src="images/04_context_markers_bar.png" alt="Bar chart showing three numbered source markers in the SHOP-A context block" width="900"></p>
> <font color='green'>**Result**</font> Claims carry `[1]` markers that map back to `P1` in the context block.

### <font color='purple'>Quiz 3</font>

**Question:** A citation in the buyer answer should attach what to each claim?

**Options:**
- A) A random emoji only
- B) A numbered source reference
- C) The Colab runtime hash
- D) A matplotlib colour hex code

**Correct Answer:** B

**Explanation:**
- **A)** Emojis do not map to clauses.
- **B)** Numbered markers map claims to sources.
- **C)** Runtime hashes change every session.
- **D)** Colour codes are for charts only.
## <font color='blue'>Topic 4: End-to-End Pipeline</font> `24 min`

> <font color='purple'>**How do load, retrieve, rerank, context, and answer run in one call?**</font>

A pipeline ties small steps into one function you can call from Colab. Load text, retrieve chunks, rerank them, build the context string, then ask the model. One entry point keeps the Monday batch repeatable.

### <font color='green'>Example: define rag_pipeline</font>

> <font color='purple'>**Is the end-to-end pipeline function defined?**</font>

We wire load, retrieve, rerank, and context into one pipeline function.

```python
def rag_pipeline(q_text, corpus, k, floor):
    mem = {}
    for raw in corpus:
        cid, text = raw.split("|", 1)
        mem[cid] = {"text": text, "vec": embed(text)}
    ordered = rerank(q_text, retrieve(q_text, mem, k, floor), mem)
    ctx = build_context(ordered, mem, 3)
    return ordered[0][0], len(ctx)
print("pipeline_fn", callable(rag_pipeline))
```

**Output**

```
pipeline_fn True
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1 to 5** embed every corpus row into a fresh memory dict for one question.
- **Lines 6 to 8** reuse retrieve, rerank, and build_context before returning top id and context length.

> <font color='green'>**Result**</font> The pipeline function wraps retrieve, rerank, and context formatting.

### <font color='green'>Example: run rag_pipeline</font>

> <font color='purple'>**What top clause id and snippet print after the full glue code?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect `pipeline_top P1` when the question mentions refund and SHOP-A.

```python
top_id, ctx_len = rag_pipeline(question, policy_lines, top_k, score_floor)
prompt = "Answer with citations only.\n" + build_context(rerank(question, hits, STORE), STORE, 2)
snippet = chat("gemini", [{"role": "user", "content": prompt}], temperature=0)["text"][:24]
print("pipeline_top", top_id, "ctx_len", ctx_len, "snippet", snippet)
```

**Output**

```
pipeline_top P1 ctx_len 288 snippet Seller A desk cites numb
```

<p align="center"><img src="images/05_pipeline_stages_bar.png" alt="Bar chart of five RAG pipeline stages load retrieve rerank context answer for Seller A SHOP-A" width="900"></p>
#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** runs the pipeline on the same refund question as Topic 2.
- **Lines 2 to 3** build a short cited prompt and call **Google Gemini** through `chat`.
- **Line 4** prints top clause id, context length, and a snippet for mentors.

> <font color='green'>**Result**</font> The pipeline prints a top clause id, context length, and a short model snippet.

### <font color='purple'>Quiz 4</font>

**Question:** A retrieval-augmented pipeline over this corpus must include which step?

**Options:**
- A) Skip embeddings and guess ids
- B) Train XGBoost on clause ids
- C) Load or receive the document corpus
- D) Delete policy_lines.txt each run

**Correct Answer:** C

**Explanation:**
- **A)** Guessing ids caused the Monday audit failures.
- **B)** Tree training is unrelated to RAG glue code.
- **C)** Corpus lines feed retrieve and rerank stages.
- **D)** Deleting policy removes grounding.
## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Were the three wrong Monday citations a formatting and rerank issue rather than random tone?**</font>

Yes: tighter top-k, a rerank pass, and `[n]` markers let reviewers trace each SHOP-A refund sentence back to **P1**-style clause ids in the **120**-row corpus.

> <font color="red">**🎯 Instructor Note**</font> Poll answer: citations need **numbers** tied to sources; reveal after the Outcome table.

```python
print("pipeline_ready", len(STORE), "policy_rows", len(policy_lines), "audit_fix", "rerank+citations")
```

**Output**

```
pipeline_ready 120 policy_rows 120 audit_fix rerank+citations
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** echoes STORE size, corpus length, and the audit fix labels for the poll reveal.

### <font color='green'>Outcome</font>

| Stage | Risk on SHOP-A desk | Mitigation |
|:--|:--|:--|
| Retrieve | Neighbour clauses crowd the prompt | Budget k and score floor |
| Rerank | Cosine alone misses intent | Keyword-aware reorder |
| Context | Claims float without ids | Numbered `[n]` markers |
| Answer | Model invents ids | Delimited sources plus citations |
| Storage | In-memory dict resets | Production **Chroma** persistence optional |

> <font color='green'>**Therefore,**</font> Budget k, rerank hits, format numbered context, cite in the answer, then call the full pipeline before Monday queue drain.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Configure a retriever's top-k and score threshold for a stated context budget | top-k and score floor come from a stated character budget. |
| Explain how a reranker raises precision over embedding similarity alone | Rerank raises precision above cosine similarity alone. |
| Format retrieved chunks into a context block with numbered source markers | Context blocks use numbered source markers. |
| Implement citations that attach a source reference to each claim in the answer | Each claim carries a marker mapped to a clause id. |
| Build a working retrieval-augmented pipeline over a provided document corpus | `rag_pipeline` runs retrieve, rerank, context, and answer on the corpus. |
| **Practical value** | Refund reviewers trust SHOP-A replies when every sentence cites a numbered clause from `policy_lines.txt`. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
