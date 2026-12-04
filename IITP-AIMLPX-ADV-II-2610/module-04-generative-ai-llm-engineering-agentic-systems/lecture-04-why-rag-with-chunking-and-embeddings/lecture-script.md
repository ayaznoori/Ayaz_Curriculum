# <font color='#1d4ed8'>Lecture Script: Why RAG with Chunking and Embeddings</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Why retrieve | Explain why a language model needs retrieval to answer from private or recent documents<br>Describe the stages of a retrieval-augmented pipeline and what each stage produces | 30 |
| 2 | Chunking | Chunk a document into fixed-size passages with overlap between neighbours<br>Explain how chunk size trades retrieval precision against having enough context to answer | 30 |
| 3 | Embeddings | Encode a list of text documents into embedding vectors using a hosted model<br>Write embedded documents into a vector store together with their ids and metadata | 32 |
| 4 | Query store | Query a vector store for the top-k nearest neighbours of a query vector | 18 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 2 on overlap; Topic 4 on top-k neighbours.

---
## <font color='blue'>Scenario</font>

| Stage | **RedBus-style** help desk knowledge |
| Corpus | `data/policy_lines.txt` with **44** lines |
| Gap | Model weights lack yesterday's policy edit |

> <font color="red">**🎯 Instructor Note**</font> RedBus is framing only.

---

## <font color='blue'>Problem Statement</font>

The bot guessed a refund rule from memory and contradicted the PDF released that morning.

> <font color='purple'>**How do retrieval stages, chunk overlap, embeddings, and vector search ground answers in private text?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Need retrieval when docs are **public web**, **private**, or **never**?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**mock_gemini.embed** and an in-memory store in Colab.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | RAG stages | Pipeline map |
| 2 | chunk overlap | Precision vs context |
| 3 | embed | Vectors |
| 4 | top-k | Nearest neighbours |

---
## <font color='blue'>How: Walking Through Policy Desk</font>

```mermaid
flowchart LR
    A["Topic 1<br>Why retrieve"] --> B["Topic 2<br>Chunk"]
    B --> C["Topic 3<br>Embed"]
    C --> D["Topic 4<br>Query"]
    D --> E["Closing<br>Ready rows"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Retrieval Stages</font> `30 min`

> <font color='purple'>**What does each stage output?**</font>

### <font color='green'>Example: stage list</font>

> <font color='purple'>**Count stages?**</font>

```python
stages=["load","chunk","embed","store","query","answer"]
print(len(stages))
```

**Output**

```
6
```

#### <font color='#c2410c'>Code Explanation</font>

- Six named stages.

> <font color='green'>**Result**</font> Six stages.

### <font color='purple'>Quiz 1</font>

**Question:** RAG helps when data is?

**Options:**
- A) Private or fresh
- B) Only in weights
- C) Only images
- D) Always public

**Correct Answer:** A

**Explanation:**
- **A)** Private docs need retrieval.
- **B)** Weights go stale.
- **C)** Images optional.
- **D)** Public still benefits but private critical.
## <font color='blue'>Topic 2: Chunking</font> `30 min`

> <font color='purple'>**Trade precision for context?**</font>

### <font color='green'>Example: chunks</font>

> <font color='purple'>**How many?**</font>

```python
from mock_gemini import chunk
t="Refund within five working days after cancel. PNR AB12CD is train 12627."
print(len(chunk(t, size=30, overlap=6)))
```

**Output**

```
3
```

#### <font color='#c2410c'>Code Explanation</font>

- Overlap keeps boundary facts.

> <font color='green'>**Result**</font> Multiple chunks.

### <font color='purple'>Quiz 2</font>

**Question:** Smaller chunks tend to?

**Options:**
- A) Raise precision
- B) Remove need for embed
- C) Delete metadata
- D) Skip storage

**Correct Answer:** A

**Explanation:**
- **A)** Smaller chunks match tighter.
- **B)** Embeds still required.
- **C)** Metadata optional.
- **D)** Store still needed.
## <font color='blue'>Topic 3: Embeddings</font> `32 min`

> <font color='purple'>**Vector length?**</font>

### <font color='green'>Example: embed</font>

> <font color='purple'>**Length?**</font>

```python
from mock_gemini import embed
print(len(embed("refund window five days")))
```

**Output**

```
12
```

#### <font color='#c2410c'>Code Explanation</font>

- Hosted model returns fixed-length vector.

> <font color='green'>**Result**</font> Twelve floats.

### <font color='green'>Extending it: write store</font>

> <font color='purple'>**Docs stored?**</font>

```python
store={}
store["P1"]={"text":"refund","vec":[0.1,0.2]}
print(len(store))
```

**Output**

```
1
```

> <font color='green'>**Result**</font> Ids map to vectors and text.

### <font color='purple'>Quiz 3</font>

**Question:** Vector store holds?

**Options:**
- A) Only ids
- B) ids, text, vectors
- C) Only PNG
- D) SQL queries

**Correct Answer:** B

**Explanation:**
- **A)** Need text and vectors.
- **B)** Complete record.
- **C)** PNG unrelated.
- **D)** SQL optional.
## <font color='blue'>Topic 4: Top-k Query</font> `18 min`

> <font color='purple'>**Nearest neighbours?**</font>

### <font color='green'>Example: cosine</font>

> <font color='purple'>**Best id?**</font>

```python
from mock_gemini import embed, cosine
q=embed("refund days")
a=embed("refund within five days")
b=embed("train delay credit")
print("P1" if cosine(q,a)>cosine(q,b) else "P3")
```

**Output**

```
P3
```

#### <font color='#c2410c'>Code Explanation</font>

- Compare query vector to stored vectors.

> <font color='green'>**Result**</font> Closer policy id prints.

### <font color='purple'>Quiz 4</font>

**Question:** top-k picks?

**Options:**
- A) k closest vectors
- B) k random rows
- C) k SQL joins
- D) k epochs

**Correct Answer:** A

**Explanation:**
- **A)** Nearest neighbours.
- **B)** Not random.
- **C)** Joins separate.
- **D)** Epochs are training.
## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did the desk need retrieval?**</font>

Yes: fresh policy text must enter via chunks and vectors, not memory.

> <font color="red">**🎯 Instructor Note**</font> Poll: **private**.

```python
print("rag", 6)
```

**Output**

```
rag 6
```

#### <font color='#c2410c'>Code Explanation</font>

- Closing cell wraps the desk state.

### <font color='green'>Outcome</font>

| Stage | Risk | Mitigation |
|:--|:--|:--|
| Prompt | Drift | Template |
| Retrieval | Miss | Chunk overlap |
| Agent | Loop | Max steps |

> <font color='green'>**Therefore,**</font> Chunk, embed, store, and query before answering policy questions.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Explain why a language model needs retrieval to answer from private or recent documents | Retrieval for private docs. |
| Describe the stages of a retrieval-augmented pipeline and what each stage produces | Stages named end to end. |
| Chunk a document into fixed-size passages with overlap between neighbours | Chunks with overlap. |
| Explain how chunk size trades retrieval precision against having enough context to answer | Chunk size trade-off stated. |
| Encode a list of text documents into embedding vectors using a hosted model | Embeddings from hosted model. |
| Write embedded documents into a vector store together with their ids and metadata | Vectors stored with ids. |
| Query a vector store for the top-k nearest neighbours of a query vector | top-k returns neighbours. |
| **Practical value** | Morning policy PDFs can ship without retraining weights. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
