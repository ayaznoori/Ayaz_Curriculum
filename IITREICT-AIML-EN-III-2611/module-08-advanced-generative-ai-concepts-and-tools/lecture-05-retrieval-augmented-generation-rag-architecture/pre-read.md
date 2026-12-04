## <span style="color:#2F7DDE">Retrieval-Augmented Generation (RAG) Architecture</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Retrieval-Augmented Generation (RAG) Architecture"]
  Q["<b>The Big Question</b><br/><i>How does retrieve-then-generate beat a bare prompt when merchants need cited policy answers?</i>"]
  CV["<b>Course use case</b><br/>Answer PhonePe-style merchant tickets from phonepe_merchant_kb_chunks.csv with ingest, chunk, embed, retrieve, generate"]
  RL["<b>Real-world example</b><br/>You search an internal wiki for the refund SLA before you quote a number to a customer"]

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

Have you ever seen chat quote a generic FAQ while your team wiki already had the right rule?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**explain**</span> why grounding in your own documents beats prompt-only guesses.
- <span style="color:#D9660B">**name**</span> the RAG stages from ingest through generate.
- <span style="color:#D9660B">**trace**</span> one ticket from question to cited chunk id.
- <span style="color:#D9660B">**build**</span> a small retrieve-then-answer flow in Colab.
- <span style="color:#D9660B">**spot**</span> stale chunks, retrieval misses, and confident wrong answers.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> RAG; Grounding; Retrieval; RAG Failure Modes.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Dev told a shop owner that settlements follow “standard banking hours” while chunk **C0016** already said T+1 for late UPI.

Last session you turned text into vectors and ran similarity search; today those hits feed the generator step instead of a single pasted snippet.

A <span style="color:#D9660B">**RAG pipeline**</span> means ingest docs, chunk them, embed, retrieve the closest rows, then generate an answer that cites chunk ids.

> <span style="color:#2F7DDE">**Think about it:**</span> When should the bot refuse to answer because retrieve returned nothing?

---

### <span style="color:#2F7DDE">Merchant KB Puzzle</span>

Picture a campus merchant help desk. Each chunk row stores one policy sentence; each ticket row stores a customer question.

| Customer question | What you want from RAG |
|:--|:--|
| When does UPI settlement reach my bank after 11pm? | A cite like `[C0016]` plus the T+1 sentence |
| NPCI weekend pause for merchant payout? | Retrieve weekend policy chunk **C0006** |

<span style="color:#D9660B">**What you want to happen:**</span>

- Compare prompt-only text to a cited RAG answer on the same question.
- Walk the five pipeline stages on the whiteboard.
- Label tickets marked `retrieval_miss` or `stale_source` before you trust automation.

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - What breaks if the top chunk is outdated but still sounds fluent?
> - Why paste three chunks instead of the whole **120**-row CSV?

---

### <span style="color:#2F7DDE">Before You Join</span>

- Upload `data/` from this session folder into **Google Colab**.
- Keep **`mock_rag.py`** in the same uploaded folder so imports work.
- Recall cosine similarity from your embeddings session—you will reuse it inside retrieve.