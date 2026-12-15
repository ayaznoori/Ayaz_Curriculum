## <span style="color:#2F7DDE">Why RAG with Chunking and Embeddings</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Why RAG, Chunking and Embeddings"]
  Q["<b>The Big Question</b><br/><i>How does Seller A answer beauty return questions from fresh policy text instead of stale memory?</i>"]
  CV["<b>Course use case</b><br/>Load one hundred twenty Seller A return clauses, chunk them, embed with Gemini offline, and query a vector store in Colab"]
  RL["<b>Real-world example</b><br/>College library staff search scanned handbook pages instead of guessing due-date rules from last year"]

  CUR ==> Q
  Q ==>|&nbsp;Used in the course&nbsp;| CV
  Q ==>|&nbsp;Seen in real life&nbsp;| RL

  classDef currSes fill:#ef6c00,stroke:#e65100,color:#ffffff,stroke-width:3px
  classDef ask fill:#1565c0,stroke:#0d47a1,color:#ffffff,stroke-width:3px
  classDef val fill:#2e7d32,stroke:#1b5e20,color:#ffffff,stroke-width:3px

  class CUR currSes
  class Q ask
  class CV,RL val

  linkStyle default stroke-width:3px
```

---

### <span style="color:#2F7DDE">What You'll Learn</span>

Have you ever wondered why a chat bot sounds sure about a return window that the policy PDF changed yesterday morning?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Explain**</span> why a language model needs retrieval to answer from private or recent documents such as Seller A return clauses.
- <span style="color:#D9660B">**Describe**</span> the stages of a retrieval-augmented pipeline and what each stage produces.
- <span style="color:#D9660B">**Chunk**</span> a document into fixed-size passages with overlap between neighbours.
- <span style="color:#D9660B">**Explain**</span> how chunk size trades retrieval precision against having enough context to answer.
- <span style="color:#D9660B">**Encode**</span> a list of text documents into embedding vectors using a hosted model.
- <span style="color:#D9660B">**Write**</span> embedded documents into a vector store together with their ids and metadata.
- <span style="color:#D9660B">**Query**</span> a vector store for the top-k nearest neighbours of a query vector.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Why retrieval; RAG pipeline stages; Chunking with overlap; Chunk size trade-off; Encoding chunks with a hosted model; Writing to a vector store; Querying a vector store.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Last session you forced the model to answer in strict JSON shapes and fall back when fields were missing.

The session before that you called **Gemini** from Colab with roles, templates, and keys kept out of git.

**Seller A** runs a **Nykaa-style** beauty returns desk for shop id **SHOP-A**.

One hundred twenty return clauses live in `data/policy_lines.txt`, invented for teaching with no claim about Nykaa or Seller A.

Monday morning the team shortened the unopened skincare refund window from seven to five calendar days and tightened opened lipstick to three days when the hygiene seal stays intact.

A weights-only bot still told fourteen sampled buyers the old seven-day rule from memory and mixed opened lipstick with unopened skincare.

**Retrieval-augmented generation** means the model reads retrieved policy chunks before it answers, instead of guessing from weights alone.

> <span style="color:#2F7DDE">**Think about it:**</span> What breaks when chunk size is so large that one chunk hides the opened-lipstick sentence?

---

### <span style="color:#2F7DDE">Beauty Returns Desk Puzzle</span>

The desk compares two Monday pilots on the same twenty buyer chats.

| Pilot | What the bot used | Wrong refund windows on twenty chats |
|:--|:--|:-:|
| BEFORE | Weights-only guess | 14 |
| AFTER | Policy-backed retrieval | 2 |

<span style="color:#D9660B">**What you want to happen:**</span>

- Load the morning clause file with one hundred twenty Seller A lines before any answer goes out.
- Split long clauses into overlapping chunks so a question about lipstick still hits clause **P2**.
- Embed each chunk with the hosted embedding model, store ids and vectors, then query top-k neighbours for the buyer question.

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - Which pipeline stage turns plain clause text into a list of numbers?
> - Why do neighbouring chunks share a few repeated words at the edge?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. A buyer asks about opened lipstick. Where should the three-day rule live if it is not in model weights?**
Hint: The clause file updated this morning; weights still echo yesterday.

**2. Smaller chunks with overlap often raise precision. What do you give up if each chunk is only five words?**
Hint: A buyer question may need both the product type and the day count in one passage.

**3. After embedding, what three pieces does each stored row need so an answer can cite clause P2?**
Hint: Think id, readable text, and the vector used for search.

---

### <span style="color:#2F7DDE">Before You Join</span>

- Reopen your Colab notebook from **LLM API Calls, Keys and Templates** with `data/mock_gemini.py` uploaded.
- Skim `data/policy_lines.txt` in the repo: clause **P1** is unopened skincare; **P2** is opened lipstick.
- Bring one sentence you still remember about JSON schema from **Reliable Prompts and Structured Outputs**.