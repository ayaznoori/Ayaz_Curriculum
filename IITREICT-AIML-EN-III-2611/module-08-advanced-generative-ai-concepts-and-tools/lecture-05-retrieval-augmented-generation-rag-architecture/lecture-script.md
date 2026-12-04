# <font color='#1d4ed8'>Lecture Script: Retrieval-Augmented Generation (RAG) Architecture</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Grounding versus prompt-only | Explain why grounding an LLM in your own documents beats prompting alone | 28 |
| 2 | Map the RAG pipeline | Describe the RAG pipeline: ingest, chunk, retrieve, generate | 30 |
| 3 | Trace and build grounded QA | Trace how a question flows through a RAG system to a cited answer<br>Build a small grounded question-answering flow over a few documents | 32 |
| 4 | Label failure modes | Recognise RAG failure modes: stale sources, retrieval misses, confident errors | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: keep Topic 2 on the five named stages; spend Topic 3 on `trace_flow` and ticket **T0019**.
> Topic 4 stays on the annotated failure column, not live LLM calls.

---

## <font color='blue'>Scenario</font>

**The risk:** A **PhonePe-style** campus merchant support desk must answer settlement, refund, and KYC tickets from an internal knowledge base, not from a public FAQ page. Lead mentor Dev has **120** invented chunk rows in `data/phonepe_merchant_kb_chunks.csv` and **120** ticket rows in `data/phonepe_merchant_tickets.csv`. Last session you embedded text and ran similarity search in Colab; today those hits feed the generator step in a full RAG loop.

> <font color="red">**🎯 Instructor Note**</font> PhonePe is only the setting; chunks and tickets are invented for teaching. Upload `data/` in **Google Colab**. Fixed review date **4 December 2026**. **`data/mock_rag.py`** stands in for a vector database plus **Gemini** while you design the flow.

---

## <font color='blue'>Problem Statement</font>

Dev pasted only the customer question into **ChatGPT** and told a merchant that settlements follow “standard banking hours.” The dashboard already had a T+1 UPI rule in chunk **C0016**, but that text never reached the prompt, so the shop delayed stock reordering by a day.

> <font color='purple'>**How do ingest, chunk, retrieve, and generate turn private policy rows into cited answers—and what breaks when retrieval or freshness fails?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "When retrieval returns no chunk, should the bot **guess** or **say it cannot find policy**?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab**, **pandas**, **NumPy** cosine similarity from your embeddings session, **`data/mock_rag.py`**, and optional **Gemini** or **ChatGPT** for phrasing trials. Advanced prompting last week injected one `policy_snippet`; RAG retrieves the right snippet automatically before generation.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | `prompt_only_answer`, `cited_rag_answer` | Compare generic FAQ text to cited chunk answers |
| 2 | `STAGES`, `chunk_frame` | Name ingest → chunk → embed → retrieve → generate |
| 3 | `trace_flow`, ticket CSV | Walk one question end to end with chunk ids |
| 4 | `failure_counts`, `is_stale` | Count misses, stale rows, and confident-error tickets |

---
## <font color='blue'>How: Walking Through the Merchant Support Desk</font>

```mermaid
flowchart LR
    A["Topic 1<br>Grounding"] --> B["Topic 2<br>Pipeline"]
    B --> C["Topic 3<br>Trace QA"]
    C --> D["Topic 4<br>Failures"]
    D --> E["Closing<br>Cited answers"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Grounding Versus Prompt-Only</font> `28 min`

> <font color='purple'>**You can inject one policy row in a prompt—why pull chunks from your own KB before the model answers?**</font>

### <font color='green'>Example: generic settlement line versus cited chunk</font>

> <font color='purple'>**What does prompt-only return for a settlement-time question, and what chunk id does RAG cite?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect a vague “banking hours” line for prompt-only and **`[C0016]`** in the RAG answer.

```python
from mock_rag import chunk_frame, cited_rag_answer, prompt_only_answer
df = chunk_frame("data/phonepe_merchant_kb_chunks.csv")
q = "When does UPI settlement reach my bank after 11pm?"
print(prompt_only_answer(q))
print(cited_rag_answer(q, df).split()[0])
```

**Output**

```
Settlements follow standard banking hours (generic).
[C0016]
```

#### <font color='#c2410c'>Code Explanation</font>

- **`prompt_only_answer`** guesses from keywords without your private KB.
- **`cited_rag_answer`** runs retrieve-then-answer and prefixes the winning **`chunk_id`**.

> <font color='green'>**Result**</font> Prompt-only stays generic; RAG anchors the reply to chunk **C0016**.

<p align="center"><img src="images/01_grounding_wins_bar.png" alt="Bar chart comparing prompt-only generic answers versus RAG cited answers on the first forty tickets" width="900"></p>

### <font color='green'>Extending it: grounding wins on forty tickets</font>

> <font color='purple'>**On the first forty tickets, how many retrieval hits and grounding wins appear?**</font>

```python
import pandas as pd
from mock_rag import grounding_wins, retrieval_hit
tix = pd.read_csv("data/phonepe_merchant_tickets.csv")
subs = tix.head(40)
rh = [retrieval_hit(r.question_text, r.gold_chunk_id, df) for _, r in subs.iterrows()]
gw = [grounding_wins(r.question_text, r.gold_chunk_id, df) for _, r in subs.iterrows()]
print(sum(rh), sum(gw))
```

**Output**

```
38 38
```

> <font color='green'>**Result**</font> **38** of **40** tickets both retrieve the gold chunk and beat the generic prompt line.

> <font color='#b45309'>**Common mistake**</font> Pasting the whole **120**-chunk CSV into one prompt. Retrieval picks a few rows; RAG exists to avoid context overflow.

### <font color='purple'>Quiz 1</font>

**Question:** Why ground an LLM in your own documents instead of prompting alone?

**Options:**
- A) It removes the need for any chunks
- B) Retrieved policy text can be cited so answers match private rules
- C) It disables embeddings entirely
- D) It guarantees zero hallucinations every time

**Correct Answer:** B

**Explanation:**
- **A)** Chunks are still required.
- **B)** Citations tie answers to your KB rows.
- **C)** Embeddings still power retrieve.
- **D)** Failures can still happen when retrieve misses.

---

## <font color='blue'>Topic 2: Map the RAG Pipeline</font> `30 min`

> <font color='purple'>**After grounding motivation, what five stages sit between raw PDFs and a cited answer?**</font>

### <font color='green'>Example: stage list and corpus size</font>

> <font color='purple'>**How many named stages are in `STAGES`, and how many chunks load from disk?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **5** stages and **120** chunk rows across **20** docs.

```python
from mock_rag import STAGES, chunk_frame
df = chunk_frame("data/phonepe_merchant_kb_chunks.csv")
print(len(STAGES), len(df), df["doc_id"].nunique())
```

**Output**

```
5 120 20
```

#### <font color='#c2410c'>Code Explanation</font>

- **`STAGES`** names ingest, chunk, embed, retrieve, generate.
- **`chunk_frame`** reads the CSV and attaches an **8**-dimensional embedding per row.

> <font color='green'>**Result**</font> The desk works on **120** chunks from **20** ingested merchant policy docs.

<p align="center"><img src="images/02_pipeline_stages_bar.png" alt="Bar chart listing five RAG pipeline stages from ingest through generate" width="900"></p>

### <font color='green'>Extending it: hits by policy area</font>

> <font color='purple'>**Does retrieval hit every ticket in the settlement area?**</font>

```python
area = "settlement"
sub = tix[tix["policy_area"] == area]
hits = sum(
    retrieval_hit(r.question_text, r.gold_chunk_id, df) for _, r in sub.iterrows()
)
print(area, hits, len(sub))
```

**Output**

```
settlement 23 24
```

> <font color='green'>**Result**</font> **23** of **24** settlement tickets retrieve their gold chunk—misses land on annotated failure rows.

<p align="center"><img src="images/03_area_hit_bar.png" alt="Horizontal bar chart of retrieval hits per policy area settlement refund kyc chargeback api webhook" width="900"></p>

### <font color='purple'>Quiz 2</font>

**Question:** Which order matches the RAG pipeline taught today?

**Options:**
- A) generate → ingest → chunk → embed → retrieve
- B) retrieve → ingest → generate → chunk → embed
- C) ingest → chunk → embed → retrieve → generate
- D) embed → generate → ingest → retrieve → chunk

**Correct Answer:** C

**Explanation:**
- **A)** Generation comes last, not first.
- **B)** Ingest must precede chunking.
- **C)** Matches `STAGES`.
- **D)** Retrieve happens before generate.

---

## <font color='blue'>Topic 3: Trace and Build Grounded QA</font> `32 min`

> <font color='purple'>**When ticket T0019 asks about an NPCI weekend pause, which chunk id and score does retrieve print?**</font>

### <font color='green'>Example: trace_flow on a settlement question</font>

> <font color='purple'>**What are the last two stages printed for the 11pm settlement question?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect retrieve line with **C0016** and a generate line starting with **`[C0016]`**.

```python
from mock_rag import trace_flow
flow = trace_flow(q, df)
print(flow[-2][0], flow[-2][1][:16])
print(flow[-1][0], flow[-1][1][:24])
```

**Output**

```
retrieve C0016 score=0.95
generate [C0016] Merchant settlem
```

#### <font color='#c2410c'>Code Explanation</font>

- **`trace_flow`** returns one message per pipeline stage.
- Retrieve shows the top cosine score; generate shows the cited answer prefix.

> <font color='green'>**Result**</font> The question visibly flows from embed to retrieve (**C0016**, score **0.95**) to a cited generate string.

### <font color='green'>Extending it: grounded QA on ticket T0019</font>

> <font color='purple'>**Does ticket T0019 retrieve its gold chunk, and does the answer start with a bracketed id?**</font>

```python
row = tix.loc[tix["ticket_id"] == "T0019"].iloc[0]
hit = retrieval_hit(row["question_text"], row["gold_chunk_id"], df)
ans = cited_rag_answer(row["question_text"], df)
print(hit, row["gold_chunk_id"])
print(ans[:22], ans.startswith("["))
```

**Output**

```
True C0006
[C0006] Weekend UPI pa True
```

> <font color='green'>**Result**</font> Grounded QA retrieves **C0006** and returns a cited weekend-pause line.

### <font color='green'>Extending it: KYC ticket cite token</font>

> <font color='purple'>**What is the first token when a PAN mismatch question runs through RAG?**</font>

```python
wr = cited_rag_answer("PAN name mismatch blocks payout verification.", df).split()[0]
print(wr)
```

**Output**

```
[C0008]
```

> <font color='green'>**Result**</font> The small QA flow prints a parser-ready cite token before the policy sentence.

### <font color='purple'>Quiz 3</font>

**Question:** In `trace_flow`, what does the retrieve stage print?

**Options:**
- A) Only the ticket_id from the CRM
- B) A random UUID with no score
- C) The API key for Gemini
- D) A chunk_id and similarity score for the top hit

**Correct Answer:** D

**Explanation:**
- **A)** CRM ids are separate from chunk ids.
- **B)** Scores come from cosine similarity.
- **C)** Never log API keys in class output.
- **D)** Matches the retrieve tuple in code.

---

## <font color='blue'>Topic 4: Label Failure Modes</font> `20 min`

> <font color='purple'>**When annotated_failure is not `none`, what labels appear in the ticket log?**</font>

### <font color='green'>Example: count misses and stale tickets</font>

> <font color='purple'>**How many retrieval_miss and stale_source rows are annotated?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **3** misses and **3** stale rows; **1** confident_error row.

```python
from mock_rag import failure_counts
fail = failure_counts(tix)
print(int(fail.get("retrieval_miss", 0)), int(fail.get("stale_source", 0)))
print(int(fail.get("confident_error", 0)))
```

**Output**

```
3 3
1
```

#### <font color='#c2410c'>Code Explanation</font>

- **`annotated_failure`** marks teaching cases mentors should spot in review.
- Counts feed the desk dashboard before you trust automation.

> <font color='green'>**Result**</font> The log encodes **3** retrieval misses, **3** stale-source cases, and **1** confident-error case.

<p align="center"><img src="images/04_failure_mode_bar.png" alt="Bar chart of annotated failure modes none stale_source retrieval_miss confident_error" width="900"></p>

### <font color='green'>Extending it: stale flag on chunk C0011</font>

> <font color='purple'>**Is chunk C0011 marked stale, and does a normal retrieve attach the STALE tag?**</font>

```python
stale_row = df.loc[df["chunk_id"] == "C0011"].iloc[0]
tag = cited_rag_answer(row["question_text"], df)
print(int(stale_row["is_stale"]), "STALE" in tag)
```

**Output**

```
1 False
```

> <font color='green'>**Result**</font> **C0011** is stale, but a fresh top hit on T0019 does not show **STALE**—freshness must be checked after retrieve.

<p align="center"><img src="images/05_stale_chunk_bar.png" alt="Bar chart of fresh versus stale chunk counts in the knowledge base" width="900"></p>

> <font color='#b45309'>**Common mistake**</font> Treating a fluent answer as correct when retrieve missed—label **retrieval_miss** and refuse to guess.

### <font color='purple'>Quiz 4</font>

**Question:** A ticket with gibberish and no policy words should be labeled:

**Options:**
- A) retrieval_miss
- B) stale_source
- C) perfect_retrieval
- D) ingest_complete

**Correct Answer:** A

**Explanation:**
- **A)** Matches tickets **T0022**, **T0055**, **T0099** in the log.
- **B)** Stale refers to outdated chunk dates.
- **C)** Gibberish cannot retrieve gold chunks.
- **D)** Ingest is a pipeline stage, not a failure label.

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

Dev’s mistake was answering from a generic FAQ while chunk **C0016** already held the T+1 rule. Topic 1 showed prompt-only versus **`[C0016]`** on the same question. Topic 2 fixed the five stages across **120** chunks. Topic 3 traced retrieve → generate and built cited QA on **T0019**. Topic 4 counted misses, stale rows, and confident-error labels.

> <font color='purple'>**1. When retrieval returns no chunk, should the bot guess?**</font>

No. Topic 4 logged **3** `retrieval_miss` tickets; mentors should answer “cannot find policy” instead of inventing settlement times.

> <font color="red">**🎯 Instructor Note**</font> Poll reveal: **say it cannot find policy** when retrieve returns nothing.

> <font color='purple'>**2. Is the desk ready on the forty-ticket sample?**</font>

```python
print("desk_ready", sum(gw) >= 36)
```

**Output**

```
desk_ready True
```

#### <font color='#c2410c'>Code Explanation</font>

- Closing reuses Topic 1 list **`gw`** on the same **40**-ticket slice.

<p align="center"><img src="images/06_closing_hit_bar.png" alt="Bar chart comparing retrieval hits and grounding wins on the forty-ticket sample" width="900"></p>

### <font color='green'>Outcome</font>

| Habit | Prompt-only desk | RAG desk |
|:--|:-:|:-:|
| Settlement time answer | generic banking hours | **`[C0016]`** T+1 cite |
| Weekend pause ticket | not traced | **`C0006`** retrieve hit |
| Empty retrieve | risky guess | admit missing policy |

> <font color='green'>**Therefore,**</font> run ingest → chunk → embed → retrieve → generate on your merchant KB, cite chunk ids in answers, and refuse to guess when retrieve or freshness checks fail.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Explain why grounding an LLM in your own documents beats prompting alone | Private chunks beat generic FAQ lines and enable cites. |
| Describe the RAG pipeline: ingest, chunk, retrieve, generate | Five stages on **120** chunks from **20** docs. |
| Trace how a question flows through a RAG system to a cited answer | `trace_flow` prints retrieve scores then generate text. |
| Build a small grounded question-answering flow over a few documents | `cited_rag_answer` on tickets like **T0019** returns `[chunk_id]` prefixes. |
| Recognise RAG failure modes: stale sources, retrieval misses, confident errors | Use `annotated_failure` and `is_stale` before you trust automation. |
| **Practical value** | Merchant support stops mis-quoting settlement rules while staying audit-ready. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.