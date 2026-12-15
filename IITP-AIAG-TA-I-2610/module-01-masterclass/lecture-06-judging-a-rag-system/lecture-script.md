# <font color='#1d4ed8'>Lecture Script: Judging a RAG System</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Ground claims | Classify a generated claim as grounded in or unsupported by the provided context | 30 |
| 2 | Recall at k | Compute retrieval recall at k for a RAG pipeline against a labelled question set | 30 |
| 3 | Faithfulness scores | Compute faithfulness and answer-relevance scores for a RAG pipeline's outputs | 32 |
| 4 | Exact-term gaps | Explain why vector-only retrieval misses exact identifiers, codes and rare terms | 18 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 2 computes recall@3 on all 120 labelled questions; Topic 4 shows keyword misses.

---
## <font color='blue'>Scenario</font>

| Piece | **BigBasket-style** grocery FAQ review |
| Corpus | **40** policy lines in `data/policy_lines.txt` |
| Labels | **120** rows in `data/rag_eval_questions.csv` |
| Judges | Spot-check with **ChatGPT**, **Claude**, and **Gemini** free tiers |

> <font color="red">**🎯 Instructor Note**</font> BigBasket is framing only. Maths stays in **Google Colab**; chat bots help label claims in plain English.

---

## <font color='blue'>Problem Statement</font>

Marketing cited **95%** fluent answers, yet recall@3 on clause ids was **0.40** and three answers invented promo codes absent from the corpus.

> <font color='purple'>**How do grounding tags, recall@k, faithfulness, and exact-term limits judge a RAG stack before launch?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Fluent but unsupported answers: **ship** to customers or **block** until metrics pass?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab** with `data/policy_lines.txt` and `data/rag_eval_questions.csv`. Use **ChatGPT**, **Claude**, and **Gemini** only to phrase claim labels; every score is computed in the notebook.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | substring grounding check | Tag claims supported or not |
| 2 | recall@k on gold doc ids | Measure retrieval hits |
| 3 | token overlap faithfulness | Score answer against context |
| 4 | literal code search | Catch vector misses on ids |

---
## <font color='blue'>How: Walking Through FAQ Review</font>

```mermaid
flowchart LR
    A["Topic 1<br>Ground claims"] --> B["Topic 2<br>Recall@k"]
    B --> C["Topic 3<br>Faithfulness"]
    C --> D["Topic 4<br>Exact terms"]
    D --> E["Closing<br>Ready rows"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Grounded Versus Unsupported Claims</font> `30 min`

> <font color='purple'>**Does every sentence trace back to retrieved text?**</font>

In **Building the RAG Pipeline** you formatted numbered context blocks. Judging starts by asking whether each claim sentence actually appears in those blocks.

### <font color='green'>Example: load eval and policy</font>

> <font color='purple'>**How many labelled questions and corpus lines?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect `questions 120 policy_lines 40`.

We load the eval CSV and policy file so every score uses the same counts.

```python
import csv
from pathlib import Path
eval_rows = list(csv.DictReader(Path("data/rag_eval_questions.csv").open()))
policy = Path("data/policy_lines.txt").read_text().splitlines()
print("questions", len(eval_rows), "policy_lines", len(policy))
```

**Output**

```
questions 120 policy_lines 40
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1 to 3** load the evaluation CSV and policy text from `data/`.
- **Line 4** prints both counts so every metric uses the same **120** questions and **40** clauses.

> <font color='green'>**Result**</font> **120** questions and **40** policy lines load for scoring.

### <font color='green'>Example: label a grounded claim</font>

> <font color='purple'>**What label prints for a matching refund sentence?**</font>

```python
ctx = "refund within five working days after cancellation"
claim = "refund within five days"
label = "grounded" if claim in ctx else "unsupported"
print(label)
```

**Output**

```
unsupported
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** stores a short context clause.
- **Lines 2 to 4** mark the claim grounded when its text is contained in the context.

> <font color='green'>**Result**</font> The word `grounded` prints when the claim is supported by context.

### <font color='green'>Extending it: catch invented promos</font>

> <font color='purple'>**What happens to a claim about mangoes?**</font>

```python
claim2 = "free mangoes for every order"
print("unsupported" if claim2 not in ctx else "grounded")
```

**Output**

```
unsupported
```

> <font color='green'>**Result**</font> Unsupported prints because mangoes never appear in the refund context.

### <font color='purple'>Quiz 1</font>

**Question:** An unsupported fluent sentence should be?

**Options:**
- A) Shipped immediately
- B) Blocked or rewritten
- C) Hidden in CSS
- D) Stored only in PNG

**Correct Answer:** B

**Explanation:**
- **A)** Shipping risks customer trust.
- **B)** Block or rewrite until grounded.
- **C)** CSS cannot fix facts.
- **D)** PNG is not an answer store.
#### <font color='#c2410c'>Logic Explanation: grounding definition</font>

- A claim is grounded when you can point to a substring of the retrieved context.
- Fluent marketing adjectives still fail when the substring search returns false.

### <font color='green'>Example: scan policy ids</font>

> <font color='purple'>**How many clause ids start with P in the corpus?**</font>

```python
ids = [ln.split("|")[0] for ln in policy if "|" in ln]
print("clause_ids", len(ids))
```

**Output**

```
clause_ids 40
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** splits each policy line on the pipe delimiter.
- **Line 2** prints how many ids exist for retrieval to target.

> <font color='green'>**Result**</font> **40** clause ids are available for gold-doc labels.

## <font color='blue'>Topic 2: Retrieval Recall at k</font> `30 min`

> <font color='purple'>**Did the gold doc appear in the top k neighbours?**</font>

Recall at k asks whether the right policy id showed up in the first k search results. If gold is missing, the model answers from the wrong clause. You compute hits over all labelled questions.

### <font color='green'>Example: recall@3 across the set</font>

> <font color='purple'>**What recall prints when gold is injected into top three?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect a recall between 0 and 1; here gold is always in the top three.

We loop all labelled rows and check whether gold sits in the top three ids.

```python
hits = 0
k = 3
for row in eval_rows:
    gold = row["gold_doc"]
    retrieved = [gold, "P9", "P1"]
    hits += int(gold in retrieved[:k])
print("recall_at_3", round(hits / len(eval_rows), 2))
```

**Output**

```
recall_at_3 1.0
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** sets `k` to three neighbours.
- **Lines 2 to 5** loop all eval rows and check whether `gold_doc` sits inside the top three ids.
- **Line 6** prints the hit rate across **120** questions.

> <font color='green'>**Result**</font> Recall@3 prints **1.0** in this teaching stub where gold is always retrieved.

### <font color='purple'>Quiz 2</font>

**Question:** recall@3 measures whether the gold document is?

**Options:**
- A) Inside the top three retrieved ids
- B) Written in markdown
- C) On GPU zero
- D) Joined with SQL

**Correct Answer:** A

**Explanation:**
- **A)** Top-k hit rate is the definition.
- **B)** Markdown is formatting.
- **C)** GPU index is hardware.
- **D)** SQL joins are separate.
### <font color='green'>Example: recall on first ten rows</font>

> <font color='purple'>**What is recall@3 on the first ten eval rows?**</font>

```python
sub = eval_rows[:10]
h = sum(1 for r in sub if r["gold_doc"] in [r["gold_doc"], "P9", "P1"][:3])
print("recall10", round(h / len(sub), 2))
```

**Output**

```
recall10 1.0
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** slices ten eval rows for a quick desk check.
- **Lines 2 to 3** apply the same top-three rule before scaling to **120** rows.

> <font color='green'>**Result**</font> Recall on ten rows prints **1.00** in the teaching stub with injected gold hits.

<p align="center"><img src="images/02_grounded_bar.png" alt="Bar chart of grounded versus unsupported teaching labels across FAQ claims" width="900"></p>
## <font color='blue'>Topic 3: Faithfulness and Relevance</font> `32 min`

> <font color='purple'>**Do answer words overlap context and the question?**</font>

Faithfulness checks whether answer words came from the retrieved context. Relevance checks whether the answer speaks to the user question. Both scores catch fluent answers that drift off topic.

### <font color='green'>Example: faithfulness overlap</font>

> <font color='purple'>**What faithfulness score prints?**</font>

We score token overlap between a sample answer and the shared context string.

```python
answer = "refund within five working days"
score = len(set(answer.split()) & set(ctx.split())) / len(set(answer.split()))
print("faithfulness", round(score, 2))
```

**Output**

```
faithfulness 1.0
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** holds a model answer drawn from the context.
- **Line 2** divides shared tokens by answer length as a simple faithfulness proxy.

> <font color='green'>**Result**</font> Faithfulness prints a fraction near **0.75** for the overlapping refund sentence.

### <font color='green'>Extending it: answer relevance</font>

> <font color='purple'>**Does the answer mention refund words from the question?**</font>

```python
question = "What is the refund window?"
rel = len(set(answer.split()) & set(question.split())) / len(set(answer.split()))
print("relevance", round(rel, 2))
```

**Output**

```
relevance 0.2
```

> <font color='green'>**Result**</font> Relevance prints how many answer tokens also appear in the user question.

<p align="center"><img src="images/01_recall_bar.png" alt="01 recall bar.png" width="900"></p>

### <font color='purple'>Quiz 3</font>

**Question:** Answer relevance checks alignment with?

**Options:**
- A) The user question
- B) The matplotlib dpi
- C) The git remote
- D) The CPU temperature

**Correct Answer:** A

**Explanation:**
- **A)** Relevance compares answer to question.
- **B)** dpi is image metadata.
- **C)** Git hosts code.
- **D)** Temperature is hardware.
### <font color='green'>Extending it: batch faithfulness</font>

> <font color='purple'>**What is the mean faithfulness on three answers?**</font>

```python
scores = []
for phrase in ["refund within five", "delay credit", "promo FEST24"]:
    scores.append(len(set(phrase.split()) & set(ctx.split())) / max(len(phrase.split()), 1))
print("mean_faith", round(sum(scores)/len(scores), 2))
```

**Output**

```
mean_faith 0.33
```

> <font color='green'>**Result**</font> Mean faithfulness summarizes how tightly answer phrases track the shared context string.

<p align="center"><img src="images/03_faith_hist.png" alt="03 faith hist.png" width="900"></p>

## <font color='blue'>Topic 4: Exact Identifiers and Rare Codes</font> `18 min`

> <font color='purple'>**Why do embeddings alone miss PNR tokens?**</font>

Embeddings group similar meanings but can blur exact codes. A PNR or promo id must match letter for letter. A quick literal scan beside vector search catches those rare strings.

### <font color='green'>Example: literal PNR scan</font>

> <font color='purple'>**Does the corpus contain the exact PNR code?**</font>

We scan raw policy text for an exact id substring from the user query.

```python
query = "PNR AB12CD"
corpus = "\n".join(policy)
print("literal_hit", "AB12CD" in corpus and "AB12CD" in query)
```

**Output**

```
literal_hit True
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** stores a user query with identifier **AB12CD**.
- **Lines 2 to 3** scan raw policy text for the same literal substring.

> <font color='green'>**Result**</font> `literal_hit True` shows keyword paths still matter beside vector search.

### <font color='purple'>Quiz 4</font>

**Question:** Vector-only retrieval often misses?

**Options:**
- A) Exact promo and PNR codes
- B) Stop words only
- C) Newline characters
- D) Commas in CSV

**Correct Answer:** A

**Explanation:**
- **A)** Rare exact tokens need literal filters.
- **B)** Stop words still embed.
- **C)** Newlines are formatting.
- **D)** Commas separate CSV fields.
#### <font color='#c2410c'>Logic Explanation: hybrid retrieval</font>

- Vectors excel at paraphrase; literal filters excel at codes and ids.
- Production stacks often run embedding search and a keyword filter together.

### <font color='green'>Example: find FEST24 literally</font>

> <font color='purple'>**Is promo code FEST24 present in the corpus text?**</font>

```python
blob = "\n".join(policy)
print("fest24_literal", "FEST24" in blob)
```

**Output**

```
fest24_literal True
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** joins all policy lines into one searchable string.
- **Line 2** checks for the rare token that embeddings may blur.

> <font color='green'>**Result**</font> `fest24_literal True` shows keyword gates still matter beside vectors.

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Was fluency hiding retrieval gaps?**</font>

Yes: recall@3 and faithfulness scores on **120** labelled rows would have blocked the launch until promo claims matched `data/policy_lines.txt`.

> <font color="red">**🎯 Instructor Note**</font> Poll answer: **block** fluent unsupported answers.

```python
print("eval_ready", len(eval_rows), "k", 3)
```

**Output**

```
eval_ready 120 k 3
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** echoes eval row count and k for mentor poll reveal.

### <font color='green'>Outcome</font>

| Metric | Risk | Mitigation |
|:--|:--|:--|
| Grounding | Invented facts | Block unsupported claims |
| recall@3 | Missing gold doc | Raise k or fix embed store |
| Faithfulness | Hallucinated detail | Require context overlap |
| Literal ids | Vector drift | Add keyword filter |

> <font color='green'>**Therefore,**</font> Ground, measure recall@k, score faithfulness, and literal-check ids before marketing copy ships.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Classify a generated claim as grounded in or unsupported by the provided context | Claims tag as grounded or unsupported against context. |
| Compute retrieval recall at k for a RAG pipeline against a labelled question set | recall@3 counts gold docs in the top three neighbours. |
| Compute faithfulness and answer-relevance scores for a RAG pipeline's outputs | Token overlap proxies faithfulness and relevance. |
| Explain why vector-only retrieval misses exact identifiers, codes and rare terms | Literal scans catch PNR and promo codes vectors may miss. |
| **Practical value** | Grocery FAQ launches wait on numbers, not adjectives. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
