# <font color='#1d4ed8'>Lecture Script: Advanced RAG: Chunking and Retrieval Strategy</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Chunk Size | Choose chunk sizes and boundaries that preserve meaning | 28 |
| 2 | Query Tweaks | Improve retrieval with better queries and filtering | 32 |
| 3 | Citations | Reduce hallucinations through grounding and citation | 30 |
| 4 | Evaluate Answers | Evaluate a RAG system's answers systematically | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 1 chunk overlap; Topic 4 word overlap is a teaching proxy only.

---
## <font color='blue'>Scenario</font>

**PolicyBazaar-style** claim reviewer tunes chunking on IIT `campus_policies.jsonl` snippets.

> <font color="red">**🎯 Instructor Note**</font> PolicyBazaar is framing only.

---

## <font color='blue'>Problem Statement</font>

Large chunks drowned refund sentences; confident wrong cites reached three wardens.

> <font color='purple'>**How do chunk size, query rewrite, citations, and eval reduce RAG errors?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Citations use **source ids** or **emojis**?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**mock_llm.chunk**, query strings, numbered context, overlap scoring.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | chunk | size overlap |
| 2 | query | rewrite |
| 3 | cite | source id |
| 4 | eval | overlap score |

---
## <font color='blue'>How: Walking Through the Advanced RAG Desk</font>

```mermaid
flowchart LR
    A["Topic 1<br>Chunk"] --> B["Topic 2<br>Query"]
    B --> C["Topic 3<br>Cite"]
    C --> D["Topic 4<br>Eval"]
    D --> E["Closing<br>Ready rows"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Chunk Size</font> `28 min`

> <font color='purple'>**Whole policies overflow the context window. How do you slice them?**</font>

### <font color='green'>Example: chunks</font>

> <font color='purple'>**Count?**</font>

```python
from mock_llm import chunk
t="Refund within five days. Mess credit after warden sign."
print(len(chunk(t,size=30,overlap=6)))
```

**Output**

```
3
```

#### <font color='#c2410c'>Code Explanation</font>

- Overlap preserves boundary facts.

> <font color='green'>**Result**</font> Multiple chunks with overlap.

<p align="center"><img src="images/09_01.png" alt="09 01.png" width="900"></p>

### <font color='purple'>Quiz 1</font>

**Question:** Smaller chunks tend to?

**Options:**
- A) Raise precision
- B) Remove embed
- C) Delete SQL
- D) Remove CSV

**Correct Answer:** A

**Explanation:**
- **A)** Tighter match.
- **B)** Still embed.
- **C)** SQL separate.
- **D)** CSV stays.
---

## <font color='blue'>Topic 2: Query Tweaks</font> `32 min`

> <font color='purple'>**Can rephrasing the query improve hits?**</font>

### <font color='green'>Example: requery</font>

> <font color='purple'>**Changed?**</font>

```python
q1="refund"
q2="mess wallet refund timeline"
print(len(q2)-len(q1))
```

**Output**

```
21
```

#### <font color='#c2410c'>Code Explanation</font>

- Longer query adds hostel context.

> <font color='green'>**Result**</font> Query expansion adds words.

<p align="center"><img src="images/09_02.png" alt="09 02.png" width="900"></p>

### <font color='purple'>Quiz 2</font>

**Question:** Query rewrite helps?

**Options:**
- A) Retrieval
- B) GPU color
- C) Git remote
- D) Font size

**Correct Answer:** A

**Explanation:**
- **A)** Better matches.
- **B)** Color cosmetic.
- **C)** Git unrelated.
- **D)** Font cosmetic.
---

## <font color='blue'>Topic 3: Citations</font> `30 min`

> <font color='purple'>**How do citations reduce confident errors?**</font>

### <font color='green'>Example: cite</font>

> <font color='purple'>**Markers?**</font>

```python
block="[R1] refund five days\n[R2] mess credit"
print(block.count("["))
```

**Output**

```
2
```

#### <font color='#c2410c'>Code Explanation</font>

- Bracket ids cite sources.

> <font color='green'>**Result**</font> Two citation markers.

<p align="center"><img src="images/09_03.png" alt="09 03.png" width="900"></p>

### <font color='purple'>Quiz 3</font>

**Question:** Citations attach?

**Options:**
- A) Source id
- B) Pie color
- C) Loss curve
- D) Kernel name

**Correct Answer:** A

**Explanation:**
- **A)** Ids ground claims.
- **B)** Color visual.
- **C)** Loss training.
- **D)** Kernel meta.
---

## <font color='blue'>Topic 4: Evaluate Answers</font> `20 min`

> <font color='purple'>**How do you score answers systematically?**</font>

### <font color='green'>Example: score</font>

> <font color='purple'>**Pass?**</font>

```python
overlap=3
print("pass" if overlap>=2 else "fail")
```

**Output**

```
pass
```

#### <font color='#c2410c'>Code Explanation</font>

- Word overlap proxy for eval.

> <font color='green'>**Result**</font> Simple eval threshold passes.

<p align="center"><img src="images/09_04.png" alt="09 04.png" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** Eval should be?

**Options:**
- A) Systematic
- B) Random only
- C) Never
- D) Once per year

**Correct Answer:** A

**Explanation:**
- **A)** Repeatable checks.
- **B)** Random weak.
- **C)** Skipping bad.
- **D)** Too rare.
---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did wrong cites need chunk and citation work?**</font>

Yes. Topics 1 and 3 tightened chunks and ids; Topic 4 scored overlap.

> <font color="red">**🎯 Instructor Note**</font> Poll: **source ids**.

```python
print("desk_ready", True)
```

**Output**

```
desk_ready True
```

#### <font color='#c2410c'>Code Explanation</font>

- Closing cell confirms desk readiness.

### <font color='green'>Outcome</font>

| Issue | Tool |
|:--|:--|
| Broad chunk | Smaller overlap |

> <font color='green'>**Therefore,**</font> Tune chunks, rewrite queries, cite ids, evaluate before shipping.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Choose chunk sizes and boundaries that preserve meaning | Chunk boundaries chosen. |
| Improve retrieval with better queries and filtering | Retrieval improved. |
| Reduce hallucinations through grounding and citation | Hallucination reduced via cites. |
| Evaluate a RAG system's answers systematically | Answers evaluated. |
| **Practical value** | Claim reviewers trust numbered policy ids in every answer. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
