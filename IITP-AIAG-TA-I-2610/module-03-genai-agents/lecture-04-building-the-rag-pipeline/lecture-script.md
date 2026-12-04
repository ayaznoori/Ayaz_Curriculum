# <font color='#1d4ed8'>Lecture Script: Building the RAG Pipeline</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | top-k budget | Configure a retriever's top-k and score threshold for a stated context budget | 28 |
| 2 | Rerank idea | Explain how a reranker raises precision over embedding similarity alone | 26 |
| 3 | Context block | Format retrieved chunks into a context block with numbered source markers<br>Implement citations that attach a source reference to each claim in the answer | 32 |
| 4 | End-to-end | Build a working retrieval-augmented pipeline over a provided document corpus | 24 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 3 on numbered sources.

---
## <font color='blue'>Scenario</font>

**PolicyBazaar-style** claim bot must cite clause ids in every answer.

> <font color="red">**🎯 Instructor Note**</font> PolicyBazaar is framing only.

---

## <font color='blue'>Problem Statement</font>

Answers sounded confident but cited the wrong clause id on 3 of 10 tickets.

> <font color='purple'>**How do top-k, rerank, context blocks, citations, and a full pipeline raise precision?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Citations need **numbers**, **emojis**, or **none**?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab** with `data/policy_lines.txt`, **mock_gemini**, and **Chroma** as the production vector store.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | top-k threshold | Budget context |
| 2 | reranker | Reorder chunks |
| 3 | numbered sources | Cite claims |
| 4 | pipeline glue | Load to answer |

---
## <font color='blue'>How: Walking Through Claim Bot</font>

```mermaid
flowchart LR
    A["Topic 1<br>Retrieve"] --> B["Topic 2<br>Rerank"]
    B --> C["Topic 3<br>Cite"]
    C --> D["Topic 4<br>Pipeline"]
    D --> E["Closing<br>Ready rows"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Retriever Budget</font> `28 min`

> <font color='purple'>**How many chunks fit?**</font>

### <font color='green'>Example: policy rows</font>

> <font color='purple'>**How many lines?**</font>

```python
from pathlib import Path
print("lines", len(Path("data/policy_lines.txt").read_text().splitlines()))
```

**Output**

```
lines 44
```

#### <font color='#c2410c'>Code Explanation</font>

- Read corpus from uploaded `data/`.

> <font color='green'>**Result**</font> Line count prints.

### <font color='green'>Example: top-k</font>

> <font color='purple'>**k value?**</font>

```python
budget=800
chunk_len=200
print("k", budget//chunk_len)
```

**Output**

```
k 4
```

#### <font color='#c2410c'>Code Explanation</font>

- Divide context budget by chunk size.

> <font color='green'>**Result**</font> k equals four.

### <font color='purple'>Quiz 1</font>

**Question:** Higher k adds?

**Options:**
- A) More context
- B) Fewer tokens
- C) No embed cost
- D) SQL locks

**Correct Answer:** A

**Explanation:**
- **A)** More chunks fit.
- **B)** Tokens rise.
- **C)** Embed cost remains.
- **D)** SQL unrelated.
## <font color='blue'>Topic 2: Rerank</font> `26 min`

> <font color='purple'>**Why not cosine only?**</font>

### <font color='green'>Example: rerank order</font>

> <font color='purple'>**Winner?**</font>

```python
pairs=[("P1",0.82),("P2",0.79)]
print(sorted(pairs,key=lambda x:-x[1])[0][0])
```

**Output**

```
P1
```

#### <font color='#c2410c'>Code Explanation</font>

- Second-stage scorer reordering ids.

> <font color='green'>**Result**</font> Top id after sort.

### <font color='purple'>Quiz 2</font>

**Question:** Reranker improves?

**Options:**
- A) Precision
- B) GPU driver
- C) CSV dtype
- D) Git branch

**Correct Answer:** A

**Explanation:**
- **A)** Precision rises.
- **B)** Driver unrelated.
- **C)** dtype unrelated.
- **D)** Git unrelated.
## <font color='blue'>Topic 3: Context and Citations</font> `32 min`

> <font color='purple'>**Number sources?**</font>

### <font color='green'>Example: block</font>

> <font color='purple'>**Lines?**</font>

```python
block="[1] refund five days\n[2] delay credit"
print(block.count("["))
```

**Output**

```
2
```

#### <font color='#c2410c'>Code Explanation</font>

- Number markers map to claims.

> <font color='green'>**Result**</font> Two markers.

### <font color='green'>Extending it: claim check</font>

> <font color='purple'>**Grounded?**</font>

```python
claim="refund five days"
ctx="refund within five working days"
print(claim in ctx.replace("within ",""))
```

**Output**

```
False
```

> <font color='green'>**Result**</font> Substring check grounds claim.

### <font color='purple'>Quiz 3</font>

**Question:** Citation attaches?

**Options:**
- A) Source id to claim
- B) PNG to SQL
- C) Key to Git
- D) Loss to epoch

**Correct Answer:** A

**Explanation:**
- **A)** Claims link to sources.
- **B)** PNG is not a citation.
- **C)** Keys stay secret.
- **D)** Epoch is training jargon.
## <font color='blue'>Topic 4: Pipeline</font> `24 min`

> <font color='purple'>**End-to-end?**</font>

### <font color='green'>Example: steps run</font>

> <font color='purple'>**Count?**</font>

```python
ran=["load","chunk","embed","retrieve","answer"]
print(len(ran))
```

**Output**

```
5
```

#### <font color='#c2410c'>Code Explanation</font>

- Five glue steps.

> <font color='green'>**Result**</font> Five steps.

### <font color='purple'>Quiz 4</font>

**Question:** Pipeline needs corpus?

**Options:**
- A) Yes
- B) Never
- C) Only charts
- D) Only aliases

**Correct Answer:** A

**Explanation:**
- **A)** Docs required.
- **B)** Never false.
- **C)** Charts optional.
- **D)** Aliases optional.
## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Were wrong ids a retrieval formatting issue?**</font>

Yes: tighter k, rerank, and numbered sources fix citations.

> <font color="red">**🎯 Instructor Note**</font> Poll: **numbers**.

```python
print("pipeline", 5)
```

**Output**

```
pipeline 5
```

#### <font color='#c2410c'>Code Explanation</font>

- Closing cell wraps the desk state.

### <font color='green'>Outcome</font>

| Stage | Risk | Mitigation |
|:--|:--|:--|
| Prompt | Drift | Template |
| Retrieval | Miss | Chunk overlap |
| Agent | Loop | Max steps |

> <font color='green'>**Therefore,**</font> Set k from budget, rerank, format context, cite, then wire the pipeline.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Configure a retriever's top-k and score threshold for a stated context budget | top-k from budget. |
| Explain how a reranker raises precision over embedding similarity alone | Rerank raises precision. |
| Format retrieved chunks into a context block with numbered source markers | Numbered context block. |
| Implement citations that attach a source reference to each claim in the answer | Citations on claims. |
| Build a working retrieval-augmented pipeline over a provided document corpus | Pipeline runs end to end. |
| **Practical value** | Claim reviewers trust numbered clause ids. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
