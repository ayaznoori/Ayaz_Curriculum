# <font color='#1d4ed8'>Lecture Script: RAG: Retrieval-Augmented Generation</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Why Ground | Explain why grounding an LLM in your own documents beats prompting alone | 28 |
| 2 | Pipeline Map | Describe the RAG pipeline: ingest, chunk, retrieve, generate | 30 |
| 3 | Grounded QA | Build a grounded question-answering flow over documents | 32 |
| 4 | Failure Modes | Recognise RAG failure modes: stale sources, retrieval misses, confident errors | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 3 uses `campus_policies.jsonl`; retrieval stays mock-simple.

---
## <font color='blue'>Scenario</font>

**Infosys-style** campus policy assistant grounds answers in `data/campus_policies.jsonl` for IIT wardens.

> <font color="red">**🎯 Instructor Note**</font> Infosys is framing only; policies invented.

---

## <font color='blue'>Problem Statement</font>

The bot quoted an outdated refund rule from memory until JSONL retrieval was wired.

> <font color='purple'>**How do grounding, pipeline stages, QA flow, and failure labels beat prompt-only guesses?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "On retrieval miss, **invent** or **admit**?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**mock_llm**, policy JSONL, retrieve-then-answer cells in **Colab**.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | ground | private docs |
| 2 | pipeline | five stages |
| 3 | QA | cite ctx |
| 4 | failures | miss stale |

---
## <font color='blue'>How: Walking Through the Policy RAG Desk</font>

```mermaid
flowchart LR
    A["Topic 1<br>Why ground"] --> B["Topic 2<br>Pipeline"]
    B --> C["Topic 3<br>QA"]
    C --> D["Topic 4<br>Failures"]
    D --> E["Closing<br>Ready rows"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Why Ground</font> `28 min`

> <font color='purple'>**Search returned FAQ lines. Why not paste them straight into the prompt?**</font>

### <font color='green'>Example: stage count</font>

> <font color='purple'>**Stages?**</font>

```python
st=["load","chunk","embed","retrieve","answer"]
print(len(st))
```

**Output**

```
5
```

#### <font color='#c2410c'>Code Explanation</font>

- Five teaching stages.

> <font color='green'>**Result**</font> Pipeline map has five named steps.

<p align="center"><img src="images/08_01.png" alt="08 01.png" width="900"></p>

### <font color='purple'>Quiz 1</font>

**Question:** RAG adds?

**Options:**
- A) Retrieved context
- B) Only hue
- C) Only font
- D) Only git

**Correct Answer:** A

**Explanation:**
- **A)** Context grounds answer.
- **B)** Hue color.
- **C)** Font cosmetic.
- **D)** Git version.
---

## <font color='blue'>Topic 2: Pipeline Map</font> `30 min`

> <font color='purple'>**Name every RAG stage on the whiteboard.**</font>

### <font color='green'>Example: policy rows</font>

> <font color='purple'>**Docs?**</font>

```python
from pathlib import Path
print(len(Path("data/campus_policies.jsonl").read_text().splitlines()))
```

**Output**

```
34
```

#### <font color='#c2410c'>Code Explanation</font>

- JSONL line count as doc count.

> <font color='green'>**Result**</font> Policies corpus size prints.

<p align="center"><img src="images/08_02.png" alt="08 02.png" width="900"></p>

### <font color='purple'>Quiz 2</font>

**Question:** Pipeline includes?

**Options:**
- A) retrieve
- B) only plot
- C) only join
- D) only PCA

**Correct Answer:** A

**Explanation:**
- **A)** Retrieve is core stage.
- **B)** Plot optional.
- **C)** Join separate.
- **D)** PCA separate.
---

## <font color='blue'>Topic 3: Grounded QA</font> `32 min`

> <font color='purple'>**How does the model answer with policy JSONL handy?**</font>

### <font color='green'>Example: grounded answer</font>

> <font color='purple'>**Prefix?**</font>

```python
ctx="refund within five working days"
ans=f"Per policy: {ctx[:20]}"
print(ans[:10])
```

**Output**

```
Per policy
```

#### <font color='#c2410c'>Code Explanation</font>

- Answer prefixes policy text.

> <font color='green'>**Result**</font> Grounded answer cites policy snippet.

<p align="center"><img src="images/08_03.png" alt="08 03.png" width="900"></p>

### <font color='purple'>Quiz 3</font>

**Question:** Grounding beats?

**Options:**
- A) Memory-only guess
- B) CSV dtype
- C) GPU fan
- D) SQL alias

**Correct Answer:** A

**Explanation:**
- **A)** Docs beat stale weights.
- **B)** dtype separate.
- **C)** Fan hardware.
- **D)** Alias SQL.
---

## <font color='blue'>Topic 4: Failure Modes</font> `20 min`

> <font color='purple'>**What if retrieval misses the refund clause?**</font>

### <font color='green'>Example: miss mode</font>

> <font color='purple'>**Label?**</font>

```python
hit=False
print("stale_or_miss" if not hit else "ok")
```

**Output**

```
stale_or_miss
```

#### <font color='#c2410c'>Code Explanation</font>

- Miss flag names failure mode.

> <font color='green'>**Result**</font> Retrieval miss labeled explicitly.

<p align="center"><img src="images/08_04.png" alt="08 04.png" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** Miss should?

**Options:**
- A) Admit low support
- B) Invent policy
- C) Hide question
- D) Wipe store

**Correct Answer:** A

**Explanation:**
- **A)** Honest miss handling.
- **B)** Invention is hallucination.
- **C)** Hide bad UX.
- **D)** Store stays.
---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did outdated refunds need RAG?**</font>

Yes. Topics 2–3 loaded policies and prefixed answers; Topic 4 named miss mode.

> <font color="red">**🎯 Instructor Note**</font> Poll: **admit** on miss.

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

| Mode | Risk |
|:--|:--|
| Prompt-only | Stale rules |

> <font color='green'>**Therefore,**</font> Retrieve policy text, then generate; label misses instead of inventing.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Explain why grounding an LLM in your own documents beats prompting alone | Grounding explained. |
| Describe the RAG pipeline: ingest, chunk, retrieve, generate | Pipeline described. |
| Build a grounded question-answering flow over documents | Grounded QA built. |
| Recognise RAG failure modes: stale sources, retrieval misses, confident errors | Failure modes named. |
| **Practical value** | Wardens trust answers tied to uploaded policy files. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
