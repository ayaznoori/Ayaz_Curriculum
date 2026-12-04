## <span style="color:#2F7DDE">RAG: Retrieval-Augmented Generation</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>RAG: Retrieval-Augmented Generation"]
  Q["<b>The Big Question</b><br/><i>How does the policy assistant answer wardens using campus_policies.jsonl?</i>"]
  CV["<b>Course use case</b><br/>Retrieve policy snippets then generate answers grounded in campus_policies.jsonl"]
  RL["<b>Real-world example</b><br/>You open the rule book before answering a hostel curfew question aloud"]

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

Have you ever wondered why chat invents rules when facts sit in a file?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**explain**</span> why grounded documents beat prompting alone for policy facts.
- <span style="color:#D9660B">**describe**</span> ingest chunk retrieve and generate steps in order.
- <span style="color:#D9660B">**build**</span> a question flow that pastes retrieved text into the prompt.
- <span style="color:#D9660B">**identify**</span> failure modes like stale files or missed retrieval.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> RAG; Grounding; Retrieval plus Generation; Hallucinations.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Infosys-style assistant quoted curfew hours that were not in this year’s file.

**RAG** means retrieve relevant text first then ask the model to answer using only that text.

You will use **campus_policies.jsonl** in Colab.

A <span style="color:#D9660B">**grounding**</span> means tying the reply to pasted source lines instead of model memory.

> <span style="color:#2F7DDE">**Think about it:**</span> What happens if retrieval returns zero lines?

---

### <span style="color:#2F7DDE">Policy Grounding Puzzle</span>

Pipeline order:

| Step | Action |
|:--|:--|
| Step | Action |
| 1 | load jsonl |
| 2 | retrieve snippet |
| 3 | generate answer |

<span style="color:#D9660B">**What you want to happen:**</span>

- Retrieve before generation.
- Paste snippets into prompt.
- Flag when no snippet matches.

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - Why chunk long policies?
> - How does stale jsonl cause confident errors?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. RAG order: retrieve or generate first?**
Hint: Picture source before reply.

**2. Hallucination means what on policy answers?**
Hint: Facts not in sources.

**3. Empty retrieval should trigger what?**
Hint: Think safe fallback.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**Which step stops invented curfew times?**</span>
>
> How do you show which snippet supported the answer?
