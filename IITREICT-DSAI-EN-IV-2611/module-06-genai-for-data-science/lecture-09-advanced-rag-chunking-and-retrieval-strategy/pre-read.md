## <span style="color:#2F7DDE">RAG: Chunking and Retrieval Strategy</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>RAG: Chunking and Retrieval Strategy"]
  Q["<b>The Big Question</b><br/><i>How do claim reviewers tune chunk size on campus policy snippets?</i>"]
  CV["<b>Course use case</b><br/>Try chunk sizes and query filters on campus_policies.jsonl for hostel rules"]
  RL["<b>Real-world example</b><br/>You tear a long notice into paragraphs so each answer cites one paragraph"]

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

Have you ever wondered why one giant paste makes retrieval pick the wrong half?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**determine**</span> chunk size and boundaries that keep one rule intact.
- <span style="color:#D9660B">**apply**</span> query rewrites and metadata filters before nearest search.
- <span style="color:#D9660B">**check**</span> answers that cite the wrong chunk after retrieval.
- <span style="color:#D9660B">**design**</span> a small evaluation list with expected source ids.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Chunking; Retrieval Strategy; Hallucination Reduction; Evaluation.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Policy reviewer split jsonl on fixed characters and cut hostel curfew across two chunks.

**Chunking** means splitting documents into pieces small enough to retrieve precisely.

You will tune retrieval on **campus_policies.jsonl**.

A <span style="color:#D9660B">**metadata filter**</span> means a rule that limits search to one topic such as hostel-only lines.

> <span style="color:#2F7DDE">**Think about it:**</span> When does a too-small chunk drop the rule title?

---

### <span style="color:#2F7DDE">Chunk Boundary Puzzle</span>

One policy split two ways:

| Split | Risk |
|:--|:--|
| Split | Risk |
| mid-sentence | loses context |
| by section header | keeps curfew intact |

<span style="color:#D9660B">**What you want to happen:**</span>

- Pick chunk size that keeps one rule.
- Filter snippets to hostel topic.
- Score answers against expected ids.

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - Why try longer queries at retrieval?
> - How do citations catch wrong chunks?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. Fixed character splits risk what?**
Hint: Picture cut mid rule.

**2. Metadata filter reduces what?**
Hint: Irrelevant corpus rows.

**3. Evaluation list tracks what?**
Hint: Expected source per question.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**Which chunk boundary keeps curfew time with its rule title?**</span>
>
> What three questions belong in your eval list?
