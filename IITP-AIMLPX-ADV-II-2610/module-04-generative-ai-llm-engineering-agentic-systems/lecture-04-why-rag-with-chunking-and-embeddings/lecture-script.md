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

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 1 on BEFORE versus AFTER; Topic 2 on overlap at clause boundaries.

---

## <font color='blue'>Scenario</font>

A **Nykaa-style** beauty marketplace runs a returns desk for **Seller A** on shop id **SHOP-A**.

| Stage | BEFORE (weights-only guess) | AFTER (policy-backed retrieval) |
|:--|:--|:--|
| Corpus | Model memory from last month | `data/policy_lines.txt` with **120** Seller A clauses |
| Monday sample | **14** wrong refund windows on **20** chats | **2** wrong windows on the same **20** chats |
| Fresh edit | Ignored five-day skincare and three-day lipstick rules | Retrieved **P1** and **P2** before answer |

- **120** clauses cover skincare, lipstick, mascara, gift sets, damage photos, and wallet refunds
- Clause ids run **P1** through **P120** for citation practice later in the module
- The offline helper `data/mock_gemini.py` stands in for the **Google Gemini** embedding model on the free tier

> <font color="red">**🎯 Instructor Note**</font> Nykaa is framing only; clause text and counts are invented for teaching with no claim about Seller A or the marketplace.

---

## <font color='blue'>Problem Statement</font>

On Monday morning Anika shipped a weights-only returns bot for Seller A. A buyer asked whether opened lipstick could return after four days. The bot cited a seven-day unopened skincare rule from memory and never read clause **P2**, which allows only three days when the hygiene seal is intact. Support logged the mismatch against the policy PDF released at nine a.m. On the same queue, **14** of **20** sampled chats repeated stale windows until the team turned on chunking, embeddings, and vector search.

> <font color='purple'>**How do retrieval stages, chunk overlap, embeddings, and vector search ground beauty return answers in private Seller A text?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Need retrieval when docs are **public web**, **private**, or **never**?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab**, uploaded `data/mock_gemini.py`, and `data/policy_lines.txt`. Production desks often write vectors to **Chroma**; today we keep an in-memory store so every step stays visible in one notebook.

Last session you pinned model answers with JSON schema and fallback fields. The session before that you called **Gemini** `chat` with roles and templates. Today you add **embed** vectors and cosine neighbours through the same offline helper while naming the hosted embedding model learners will use on the free tier.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | RAG stages, clause file | Map load to answer and count **120** clauses |
| 2 | `chunk`, overlap | Trade precision against context |
| 3 | `embed`, dict store | Vectors with ids and metadata |
| 4 | `cosine`, top-k sort | Nearest clause ids for a buyer question |

Run the setup cell once before Topic 1. Upload the whole `data/` folder so imports and the policy file share one Colab path.

> <font color="red">**🎯 Instructor Note**</font> Map the secret name `GEMINI_KEY` to `os.environ` before any live embedding call; class cells use `mock_gemini` only.

```python
import sys
sys.path.insert(0, "data")
from pathlib import Path
print("policy_file", Path("data/policy_lines.txt").is_file())
```

**Output**

```
policy_file True
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** Adds uploaded `data/` so `import mock_gemini` resolves the same way as on Colab.
- **Line 3** Confirms the morning clause file is present before Topic 1 counts lines.

> <font color='green'>**Result**</font> The policy corpus path is ready for Seller A desk cells.

---

## <font color='blue'>How: Walking Through Seller A Returns Desk</font>

```mermaid
flowchart LR
    A["Topic 1<br>Why retrieve"] --> B["Topic 2<br>Chunk"]
    B --> C["Topic 3<br>Embed"]
    C --> D["Topic 4<br>Query"]
    D --> E["Closing<br>Policy-backed"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

<p align="center"><img src="images/01_before_after_wrong_refund_bar.png" alt="Bar chart of fourteen wrong refund windows for weights-only versus two wrong for policy-backed on twenty Seller A SHOP-A Monday chats" width="900"></p>

---

## <font color='blue'>Topic 1: Retrieval Stages</font> `30 min`

> <font color='purple'>**Why must Seller A read private clause text instead of trusting weights after a morning edit?**</font>

Weights memorize frequent patterns from training. They do not automatically see the five-day skincare line you added to `policy_lines.txt` at nine a.m. Retrieval-augmented generation loads private documents, splits them, embeds them, stores them, retrieves the closest passages to the buyer question, and only then asks the model to answer.

### <font color='green'>Example: name each pipeline stage</font>

> <font color='purple'>**How many stages sit between raw text and a grounded answer?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expected: `6`. Common guess: learners count only retrieve and answer.

We list the six stage names in order before wiring retrieval code.

```python
stages = ["load", "chunk", "embed", "store", "query", "answer"]
print(len(stages))
```

**Output**

```
6
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** Lists stages in teaching order from corpus load to final answer text.
- **Line 2** Prints how many artefacts the desk must produce end to end.

> <font color='green'>**Result**</font> Six named stages separate file load from the grounded reply.

### <font color='green'>Extending it: count Seller A clauses on disk</font>

> <font color='purple'>**How many clause lines will chunking split this morning?**</font>

```python
from pathlib import Path
print("lines", len(Path("data/policy_lines.txt").read_text().splitlines()))
```

**Output**

```
lines 120
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** Reads the uploaded policy file mentors keep at **120** rows.
- **Line 2** Prints the line count that matches the BEFORE/AFTER scenario table.

> <font color='green'>**Result**</font> One hundred twenty Seller A clauses are ready to chunk.

<p align="center"><img src="images/02_rag_pipeline_stage_bar.png" alt="Bar chart with one bar each for load chunk embed store query and answer stages" width="900"></p>

### <font color='purple'>Quiz 1</font>

**Question:** Retrieval-augmented generation helps most when buyer questions depend on what kind of documents?

**Options:**
- A) Private or freshly updated clause files
- B) Only on weights from last year's training
- C) Only on product images without text
- D) On public pages that never change

**Correct Answer:** A

**Explanation:**
- **A)** Seller A morning edits live in private text that weights may not know.
- **B)** Weights drift when policy shrinks a refund window.
- **C)** Images still need text policy for return windows.
- **D)** Public pages help sometimes, but private clause files are the critical case here.

---

## <font color='blue'>Topic 2: Chunking</font> `30 min`

> <font color='purple'>**How does chunk size trade precision against enough context for lipstick versus skincare rules?**</font>

Whole policy files are too long to embed as one vector. Chunking cuts text into fixed-size passages. Overlap repeats a few words between neighbours so a question that sits on a boundary still sees both the product type and the day count.

### <font color='green'>Example: small chunks for a lipstick sentence</font>

> <font color='purple'>**How many chunks appear when size is thirty characters and overlap is six?**</font>

We chunk one lipstick sentence with a fixed size and overlap to see how many pieces appear.

```python
from mock_gemini import chunk
t = "Opened lipstick refund within three days if seal intact for Seller A SHOP-A buyers."
print(len(chunk(t, size=30, overlap=6)))
```

**Output**

```
4
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** Imports the teaching chunk helper from uploaded `mock_gemini.py`.
- **Line 2** Holds one lipstick policy sentence tied to shop id **SHOP-A**.
- **Line 3** Prints how many overlapping slices the helper returns.

> <font color='green'>**Result**</font> Four small chunks raise the chance a precise question hits the three-day rule.

### <font color='green'>Extending it: larger chunks on the same sentence</font>

> <font color='purple'>**What happens when size grows to one hundred twenty with overlap eight?**</font>

> <font color="red">**🎯 Instructor Note**</font> Ask: "Precision up or down versus the four-chunk run?" Give learners 30 seconds to respond in chat. Expected: fewer chunks, lower boundary precision.

```python
print(len(chunk(t, size=120, overlap=8)))
```

**Output**

```
1
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** Reuses `t` and `chunk` from the prior cell with a wider window.

> <font color='green'>**Result**</font> One large chunk keeps context together but can hide sharp rules when many products share a paragraph.

<p align="center"><img src="images/03_chunk_count_small_vs_large_bar.png" alt="Bar chart comparing four chunks at size thirty overlap six versus one chunk at size one hundred twenty overlap eight" width="900"></p>

### <font color='purple'>Quiz 2</font>

**Question:** Smaller overlapping chunks usually do what to retrieval precision?

**Options:**
- A) Raise precision for narrow buyer questions
- B) Remove the need for embedding vectors
- C) Delete metadata from the vector store
- D) Skip the load stage entirely

**Correct Answer:** A

**Explanation:**
- **A)** Tight slices match specific lipstick or skincare phrases better.
- **B)** Embeddings still convert each chunk to numbers.
- **C)** Metadata such as clause id still travels with each chunk.
- **D)** Load still happens before chunking.

---

## <font color='blue'>Topic 3: Embeddings</font> `32 min`

> <font color='purple'>**How does a hosted embedding model turn clause text into vectors you can store with ids?**</font>

An embedding model maps text to a fixed-length list of numbers. Similar meanings land near each other in that space. A vector store keeps the clause id, the readable text, and the vector together so later queries can cite **P2** after search.

### <font color='green'>Example: vector length from mock_gemini embed</font>

> <font color='purple'>**How many floats return for one lipstick refund phrase?**</font>

We call `embed` on one phrase and check how many numbers come back.

```python
from mock_gemini import embed
print(len(embed("refund window five days lipstick")))
```

**Output**

```
12
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** Imports the offline stand-in for the hosted **Gemini** embedding model.
- **Line 2** Prints the vector length learners should expect to stay constant per chunk.

> <font color='green'>**Result**</font> Twelve floats represent one encoded phrase.

### <font color='green'>Extending it: write one clause into an in-memory store</font>

> <font color='purple'>**How many keys appear after storing clause P2 with text and vector?**</font>

```python
store = {}
store["P2"] = {"text": "opened lipstick three days", "vec": embed("opened lipstick three days")}
print(len(store), len(store["P2"]["vec"]))
```

**Output**

```
1 12
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** Starts an empty dictionary to mimic a vector store row map.
- **Line 2** Saves metadata text plus the embedding vector under clause id **P2**.
- **Line 3** Prints how many rows exist and confirms the vector length.

> <font color='green'>**Result**</font> One store row holds id, readable text, and a twelve-float vector.

<p align="center"><img src="images/04_policy_clause_topic_bar.png" alt="Bar chart of one hundred twenty Seller A clauses grouped as refund exchange non return damage wrong item and wallet topics" width="900"></p>

### <font color='purple'>Quiz 3</font>

**Question:** What must each vector store row keep so a grounded answer can quote clause P2?

**Options:**
- A) Only the clause id without text
- B) Id, source text, and embedding vector
- C) Only a PNG screenshot of the PDF
- D) Only SQL join keys

**Correct Answer:** B

**Explanation:**
- **A)** Text is required to paste the policy sentence into the prompt.
- **B)** Search uses vectors; answers cite stored text tied to ids.
- **C)** Screenshots are not searchable vectors in this pipeline.
- **D)** SQL is optional storage, but rows still need vectors and text.

---

## <font color='blue'>Topic 4: Top-k Query</font> `18 min`

> <font color='purple'>**How do you pick the top-k nearest clause vectors for a buyer question?**</font>

After embedding the buyer question, compare its vector to each stored vector. Cosine similarity scores direction match. Sort scores descending and take the top **k** ids—here **k** is two for lipstick versus skincare.

### <font color='green'>Example: cosine picks P2 for an opened lipstick question</font>

> <font color='purple'>**Which clause id wins when the question mentions opened lipstick days?**</font>

We embed the question and two clause phrases, then compare cosine scores.

```python
from mock_gemini import embed, cosine
q = embed("refund opened lipstick days")
p2 = embed("Opened lipstick or lip gloss refund within three days when the hygiene seal is intact.")
p1 = embed("Seller A shop id SHOP-A unopened skincare refund within five calendar days after delivery.")
print("P2" if cosine(q, p2) > cosine(q, p1) else "P1")
```

**Output**

```
P2
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** Imports embedding and cosine helpers from `mock_gemini`.
- **Lines 2–4** Build vectors for the question and for clauses **P2** and **P1**.
- **Line 5** Prints the id with higher cosine similarity to the question.

> <font color='green'>**Result**</font> Opened lipstick text beats unopened skincare for this buyer wording.

### <font color='green'>Extending it: top-k with k equals two</font>

> <font color='purple'>**Which id ranks first when k is two on the same vectors?**</font>

```python
pairs = [("P2", cosine(q, p2)), ("P1", cosine(q, p1))]
print(sorted(pairs, key=lambda x: -x[1])[0][0])
```

**Output**

```
P2
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** Pairs each clause id with its cosine score against `q`.
- **Line 2** Sorts by score descending and prints the winning id.

> <font color='green'>**Result**</font> Top-k retrieval returns **P2** before **P1** for this question.

### <font color='purple'>Quiz 4</font>

**Question:** Top-k retrieval on a vector store returns what?

**Options:**
- A) The k clause vectors closest to the query vector
- B) k random clause ids without scores
- C) k SQL cross joins
- D) k training epochs

**Correct Answer:** A

**Explanation:**
- **A)** Nearest neighbours by similarity score ground the answer.
- **B)** Search is scored, not random.
- **C)** Joins are a separate storage concern.
- **D)** Epochs belong to model training, not desk query time.

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did Seller A need retrieval for Monday's policy edit?**</font>

Yes. Private clause files that change in the morning must enter through chunking and vector search, not stale weight memory. Poll answer: **private**.

```python
print("clauses", 120, "stages", 6)
```

**Output**

```
clauses 120 stages 6
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** Prints the corpus size and stage count the desk used today.

> <font color='green'>**Result**</font> One hundred twenty clauses and six stages align with the scenario table.

<p align="center"><img src="images/05_closing_clause_stage_bar.png" alt="Bar chart comparing one hundred twenty policy clauses with six pipeline stages for Seller A SHOP-A" width="900"></p>

### <font color='green'>Outcome</font>

| Stage | BEFORE risk | AFTER mitigation |
|:--|:--|:--|
| Answer without load | Bot cites seven-day skincare from memory | Load **120** clauses each morning |
| Chunk boundaries | Opened lipstick rule split away from question | Overlap keeps **P2** text near neighbours |
| Search | Wrong clause id in free-form reply | Top-k cosine returns **P2** for lipstick chats |

> <font color='green'>**Therefore,**</font> Chunk Seller A policy, embed with the hosted model, store ids and vectors, and query top-k neighbours before the model speaks about refund windows.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Explain why a language model needs retrieval to answer from private or recent documents | Morning beauty clauses are private and change; weights lag. |
| Describe the stages of a retrieval-augmented pipeline and what each stage produces | Load, chunk, embed, store, query, and answer each emit an artefact. |
| Chunk a document into fixed-size passages with overlap between neighbours | Overlap keeps lipstick and skincare facts at chunk edges. |
| Explain how chunk size trades retrieval precision against having enough context to answer | Small overlap raises precision; large chunks keep fuller context. |
| Encode a list of text documents into embedding vectors using a hosted model | `embed` returns twelve-float vectors per phrase in class. |
| Write embedded documents into a vector store together with their ids and metadata | Each row stores id, text, and vector for citation. |
| Query a vector store for the top-k nearest neighbours of a query vector | Cosine sort picks **P2** for opened lipstick questions. |
| **Practical value** | Seller A can ship morning policy PDFs without retraining model weights. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.