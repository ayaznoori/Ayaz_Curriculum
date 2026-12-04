# <font color='#1d4ed8'>Lecture Script: Vector Search and Semantic Retrieval</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Vector Store Idea | Explain how a vector store finds similar content fast | 28 |
| 2 | Build Search | Build a simple semantic search over a document set | 32 |
| 3 | Retrieve Context | Retrieve relevant context for a question from a larger corpus | 30 |
| 4 | Judge Quality | Judge retrieval quality and improve it | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 2 scans all 120 FAQ lines—small enough for teaching loops.

---
## <font color='blue'>Scenario</font>

**TCS-style** campus IT FAQ bot semantically searches `data/hostel_faq_lines.txt` for IIT blocks.

> <font color="red">**🎯 Instructor Note**</font> TCS is framing only; FAQ lines invented.

---

## <font color='blue'>Problem Statement</font>

CTRL-F on mess rules missed paraphrased questions during Sunday duty.

> <font color='purple'>**How do vector stores, semantic search, context packs, and quality flags fix FAQ lookup?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Weak matches should **auto-send** or **flag review**?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**mock_llm** embed+cosine, **pathlib** read, loops over FAQ lines.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | store | vectors |
| 2 | search | cosine loop |
| 3 | context | pack text |
| 4 | quality | score gate |

---
## <font color='blue'>How: Walking Through the FAQ Search Desk</font>

```mermaid
flowchart LR
    A["Topic 1<br>Store"] --> B["Topic 2<br>Search"]
    B --> C["Topic 3<br>Retrieve"]
    C --> D["Topic 4<br>Judge"]
    D --> E["Closing<br>Ready rows"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Vector Store Idea</font> `28 min`

> <font color='purple'>**Embeddings gave floats. Where do you store thousands cheaply?**</font>

### <font color='green'>Example: store size</font>

> <font color='purple'>**Lines?**</font>

```python
from pathlib import Path
print(len(Path("data/hostel_faq_lines.txt").read_text().splitlines()))
```

**Output**

```
120
```

#### <font color='#c2410c'>Code Explanation</font>

- FAQ file holds one hundred twenty lines.

> <font color='green'>**Result**</font> Corpus size prints for search.

<p align="center"><img src="images/07_01.png" alt="07 01.png" width="900"></p>

### <font color='purple'>Quiz 1</font>

**Question:** Vector store holds?

**Options:**
- A) ids text vectors
- B) Only PNG
- C) Only loss
- D) Only font

**Correct Answer:** A

**Explanation:**
- **A)** Needs vectors and text.
- **B)** PNG insufficient.
- **C)** Loss training.
- **D)** Font cosmetic.
---

## <font color='blue'>Topic 2: Build Search</font> `32 min`

> <font color='purple'>**How do you query `hostel_faq_lines.txt` without SQL?**</font>

### <font color='green'>Example: top id</font>

> <font color='purple'>**Winner?**</font>

```python
from mock_llm import embed, cosine
q=embed("mess token window")
best,score="",0.0
for line in open("data/hostel_faq_lines.txt"):
  s=cosine(q,embed(line))
  if s>score: best,score=line[:7],s
print(best)
```

**Output**

```
FAQ027|
```

#### <font color='#c2410c'>Code Explanation</font>

- Loop scores each FAQ line.

> <font color='green'>**Result**</font> Best FAQ id prefix prints.

<p align="center"><img src="images/07_02.png" alt="07 02.png" width="900"></p>

### <font color='purple'>Quiz 2</font>

**Question:** Semantic search uses?

**Options:**
- A) Embedding similarity
- B) Alphabetical only
- C) hue only
- D) commit hash

**Correct Answer:** A

**Explanation:**
- **A)** Meaning similarity.
- **B)** Sort misses paraphrase.
- **C)** Hue color.
- **D)** Git hash version.
---

## <font color='blue'>Topic 3: Retrieve Context</font> `30 min`

> <font color='purple'>**What context returns for a warden question?**</font>

### <font color='green'>Example: context pack</font>

> <font color='purple'>**Chars?**</font>

```python
ctx="[1] Mess window 07:30"
print(len(ctx))
```

**Output**

```
21
```

#### <font color='#c2410c'>Code Explanation</font>

- Packed context string length.

> <font color='green'>**Result**</font> Short context travels to generator later.

<p align="center"><img src="images/07_03.png" alt="07 03.png" width="900"></p>

### <font color='purple'>Quiz 3</font>

**Question:** Retrieval returns?

**Options:**
- A) Relevant passages
- B) GPU driver
- C) SQL index
- D) Axis title

**Correct Answer:** A

**Explanation:**
- **A)** Passages for question.
- **B)** Driver hardware.
- **C)** Index storage.
- **D)** Chart title.
---

## <font color='blue'>Topic 4: Judge Quality</font> `20 min`

> <font color='purple'>**How do you tell retrieval is weak?**</font>

### <font color='green'>Example: miss flag</font>

> <font color='purple'>**Hit?**</font>

```python
score=0.42
print("review" if score<0.5 else "ok")
```

**Output**

```
review
```

#### <font color='#c2410c'>Code Explanation</font>

- Low score triggers review flag.

> <font color='green'>**Result**</font> Quality gate marks weak retrieval.

<p align="center"><img src="images/07_04.png" alt="07 04.png" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** Low score should?

**Options:**
- A) Trigger review
- B) Auto ship
- C) Wipe CSV
- D) Skip metric

**Correct Answer:** A

**Explanation:**
- **A)** Review weak hits.
- **B)** Auto ship risky.
- **C)** Keep CSV.
- **D)** Metrics matter.
---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did Sunday duty need semantic search?**</font>

Yes. Topic 2 scored FAQ lines by embedding similarity; Topic 4 flagged low scores.

> <font color="red">**🎯 Instructor Note**</font> Poll: **flag review**.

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

| Habit | Upgrade |
|:--|:--|
| CTRL-F | Vector search |

> <font color='green'>**Therefore,**</font> Store embeddings, retrieve top matches, pack context, review weak scores.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Explain how a vector store finds similar content fast | Vector store explained. |
| Build a simple semantic search over a document set | Search built. |
| Retrieve relevant context for a question from a larger corpus | Context retrieved. |
| Judge retrieval quality and improve it | Quality judged. |
| **Practical value** | IT FAQ bots answer paraphrased hostel questions. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
