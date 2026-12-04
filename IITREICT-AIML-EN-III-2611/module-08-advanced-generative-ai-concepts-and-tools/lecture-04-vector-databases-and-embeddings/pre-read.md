## <span style="color:#2F7DDE">Vector Databases and Embeddings</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Vector Databases and Embeddings"]
  Q["<b>The Big Question</b><br/><i>How do you find the right help paragraph before an LLM answers a policy question?</i>"]
  CV["<b>Course use case</b><br/>Search <b>120</b> invented Policybazaar-style articles with six-number embeddings and cosine similarity in <b>Google Colab</b>"]
  RL["<b>Real-world example</b><br/>Your music app suggests songs that <i>feel</i> close to the last track you played — not just songs that share one word in the title"]

  CUR ==> Q
  Q ==>|&nbsp;Used in the course&nbsp;| CV
  Q ==>|&nbsp;Seen in real life&nbsp;| RL

  classDef currSes fill:#ff6f00,stroke:#e65100,color:#ffffff,stroke-width:3px
  classDef ask fill:#1565c0,stroke:#0d47a1,color:#ffffff,stroke-width:3px
  classDef val fill:#2e7d32,stroke:#1b5e20,color:#ffffff

  class CUR currSes
  class Q ask
  class CV,RL val

  linkStyle default stroke-width:3px
```

---

### <span style="color:#2F7DDE">What You'll Learn</span>

Have you ever seen a chat bot quote a policy rule that is not in the official FAQ?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Explain**</span> an embedding as meaning stored in a list of numbers.
- <span style="color:#D9660B">**Describe**</span> how vector indexes return similar articles faster than rereading every paragraph.
- <span style="color:#D9660B">**Connect**</span> retrieval to LLM prompts so answers stay grounded in your library.
- <span style="color:#D9660B">**Run**</span> a small cosine search on **`policy_help_docs.csv`** in Colab.
- <span style="color:#D9660B">**Name**</span> common vector stores such as **FAISS**, **Chroma**, **pgvector**, **Pinecone**, and **Weaviate**.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Embeddings; Vector Databases; Similarity Search.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

You already measured cosine similarity on numeric reseller vectors, injected policy snippets into prompts, and called **Gemini** from Colab. Support desks now mix those skills: find the closest article, then let the model draft.

<span style="color:#D9660B">**Embeddings**</span> turn messy questions into comparable numbers. <span style="color:#D9660B">**Vector databases**</span> keep those numbers searchable at scale.

> <span style="color:#2F7DDE">**Think about it:**</span> If the model never sees the nominee **KYC** paragraph, why might it still sound confident?

---

### <span style="color:#2F7DDE">Help Library Snapshot</span>

Night-shift mentor Dev manages **120** invented policy articles with lanes (**health**, **motor**, **travel**, **life**), titles, bodies, and six stored components **emb_0**…**emb_5**. A traveller ticket mixes nominee **KYC**, cashless hospital, and refund words — keyword search hits **48** rows, while vector search ranks three neighbours near cosine **0.9806**.

Upload **`data/policy_help_docs.csv`** and **`data/toy_embedder.py`** before class. Fixed review date **4 December 2026**.

---

### <span style="color:#2F7DDE">Before You Join</span>

- Refresh cosine similarity from the vectors masterclass.
- Re-read how context injection worked on investor queries last session.
- Keep **pandas** and **NumPy** imports handy in Colab.