# <font color='#1d4ed8'>Lecture Script: Judging a RAG System</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Grounded claims | Classify a generated claim as grounded in or unsupported by the provided context | 30 |
| 2 | Recall at k | Compute retrieval recall at k for a RAG pipeline against a labelled question set | 30 |
| 3 | Faithfulness | Compute faithfulness and answer-relevance scores for a RAG pipeline's outputs | 32 |
| 4 | Exact terms | Explain why vector-only retrieval misses exact identifiers, codes and rare terms | 18 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 2 on labelled questions in `data/rag_eval_questions.csv`.

---
## <font color='blue'>Scenario</font>

**BigBasket-style** FAQ bot review with **ChatGPT**, **Claude**, and **Gemini** free plans for spot checks.

> <font color="red">**🎯 Instructor Note**</font> BigBasket is framing only; use bots to label, math stays in Colab.

---

## <font color='blue'>Problem Statement</font>

Marketing celebrated 95% fluent answers but recall@3 on clause ids was 0.4.

> <font color='purple'>**How do grounding tags, recall@k, faithfulness, and exact-term limits judge RAG?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Fluent but wrong answers: **ship** or **block**?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab** math; free chat bots for human-readable judges.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | grounding | Claim vs context |
| 2 | recall@k | Hit gold doc |
| 3 | faithfulness | Answer matches context |
| 4 | keyword gap | Rare codes |

---
## <font color='blue'>How: Walking Through FAQ Review</font>

```mermaid
flowchart LR
    A["Topic 1<br>Ground"] --> B["Topic 2<br>Recall"]
    B --> C["Topic 3<br>Faith"]
    C --> D["Topic 4<br>Exact terms"]
    D --> E["Closing<br>Ready rows"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Grounding</font> `30 min`

> <font color='purple'>**Supported claim?**</font>

### <font color='green'>Example: eval rows</font>

> <font color='purple'>**CSV rows?**</font>

```python
from pathlib import Path
lines=Path("data/rag_eval_questions.csv").read_text().strip().splitlines()
print("rows", len(lines)-1)
```

**Output**

```
rows 120
```

#### <font color='#c2410c'>Code Explanation</font>

- Labelled questions live in `data/rag_eval_questions.csv`.

> <font color='green'>**Result**</font> Row count prints.

### <font color='green'>Example: label</font>

> <font color='purple'>**Label?**</font>

```python
ctx="refund five days"
claim="refund five days"
print("grounded" if claim in ctx else "unsupported")
```

**Output**

```
grounded
```

#### <font color='#c2410c'>Code Explanation</font>

- Compare claim text to context.

> <font color='green'>**Result**</font> Grounded label.

### <font color='purple'>Quiz 1</font>

**Question:** Unsupported claim should?

**Options:**
- A) Ship
- B) Block or fix
- C) Delete CSV
- D) Add GPU

**Correct Answer:** B

**Explanation:**
- **A)** Block unsafe claims.
- **B)** Ship risks.
- **C)** CSV stays.
- **D)** GPU irrelevant.
## <font color='blue'>Topic 2: Recall@k</font> `30 min`

> <font color='purple'>**Gold in top k?**</font>

### <font color='green'>Example: recall</font>

> <font color='purple'>**Rate?**</font>

```python
gold="P2"
retrieved=["P1","P2","P3"]
k=3
print(1 if gold in retrieved[:k] else 0)
```

**Output**

```
1
```

#### <font color='#c2410c'>Code Explanation</font>

- Binary hit in top k.

> <font color='green'>**Result**</font> Hit prints one.

### <font color='purple'>Quiz 2</font>

**Question:** recall@3 uses?

**Options:**
- A) k=3 neighbours
- B) 3 epochs
- C) 3 GPUs
- D) 3 joins

**Correct Answer:** A

**Explanation:**
- **A)** Top three docs.
- **B)** Epochs unrelated.
- **C)** GPU hardware unrelated.
- **D)** Join count unrelated.
## <font color='blue'>Topic 3: Faithfulness</font> `32 min`

> <font color='purple'>**Answer matches context?**</font>

### <font color='green'>Example: overlap</font>

> <font color='purple'>**Score?**</font>

```python
ans="five day refund"
ctx="refund within five days"
print(len(set(ans.split()) & set(ctx.split())))
```

**Output**

```
2
```

#### <font color='#c2410c'>Code Explanation</font>

- Word overlap proxy for faithfulness.

> <font color='green'>**Result**</font> Overlap count prints.

### <font color='purple'>Quiz 3</font>

**Question:** Relevance asks?

**Options:**
- A) Matches question
- B) Only length
- C) File name
- D) Hue

**Correct Answer:** A

**Explanation:**
- **A)** Question alignment.
- **B)** Length alone misleads.
- **C)** Filename metadata.
- **D)** Hue is color.
## <font color='blue'>Topic 4: Exact Terms</font> `18 min`

> <font color='purple'>**PNR codes?**</font>

### <font color='green'>Example: miss</font>

> <font color='purple'>**Vector-only?**</font>

```python
query="PNR AB12CD"
print("need keyword" if "AB12CD" in query else "ok")
```

**Output**

```
need keyword
```

#### <font color='#c2410c'>Code Explanation</font>

- Rare codes need keyword paths.

> <font color='green'>**Result**</font> Keyword hint prints.

### <font color='purple'>Quiz 4</font>

**Question:** Vectors alone miss?

**Options:**
- A) Exact codes
- B) Stop words
- C) Spaces
- D) Commas

**Correct Answer:** A

**Explanation:**
- **A)** Exact ids need literals.
- **B)** Stop words still embed.
- **C)** Spaces tokenizer issue minor.
- **D)** Commas punctuate.
## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Was fluency misleading?**</font>

Yes: recall@k and faithfulness exposed gaps.

> <font color="red">**🎯 Instructor Note**</font> Poll: **block**.

```python
print("eval", 3)
```

**Output**

```
eval 3
```

#### <font color='#c2410c'>Code Explanation</font>

- Closing cell wraps the desk state.

### <font color='green'>Outcome</font>

| Stage | Risk | Mitigation |
|:--|:--|:--|
| Prompt | Drift | Template |
| Retrieval | Miss | Chunk overlap |
| Agent | Loop | Max steps |

> <font color='green'>**Therefore,**</font> Measure grounding and recall before marketing copy.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Classify a generated claim as grounded in or unsupported by the provided context | Claims labeled grounded or not. |
| Compute retrieval recall at k for a RAG pipeline against a labelled question set | recall@k computed. |
| Compute faithfulness and answer-relevance scores for a RAG pipeline's outputs | Faithfulness scored. |
| Explain why vector-only retrieval misses exact identifiers, codes and rare terms | Exact term gap explained. |
| **Practical value** | FAQ launches blocked when recall is low despite fluent prose. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
