## <span style="color:#2F7DDE">Vector Search and Semantic Retrieval</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Vector Search and Semantic Retrieval"]
  Q["<b>The Big Question</b><br/><i>How does the campus IT bot answer paraphrased hostel FAQ lines?</i>"]
  CV["<b>Course use case</b><br/>Search hostel_faq_lines.txt by vector similarity without SQL"]
  RL["<b>Real-world example</b><br/>You pick the closest help article when the exact error phrase is not in the index"]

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

Have you ever wondered why keyword search misses how do I fix wifi?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**explain**</span> how a vector store returns nearest text lines fast.
- <span style="color:#D9660B">**build**</span> a simple semantic search over FAQ blurbs.
- <span style="color:#D9660B">**use**</span> top matches for a student question from the corpus.
- <span style="color:#D9660B">**judge**</span> whether retrieved lines actually answer the question.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Vector Databases; Semantic Search; Retrieval.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

IT desk pasted FAQ txt into chat until students asked the same wifi question in new words.

**Semantic retrieval** means pulling text by meaning similarity not exact keywords.

You will query **hostel_faq_lines.txt** in Colab.

A <span style="color:#D9660B">**vector store**</span> means a table of embeddings plus text that supports nearest-neighbour lookup.

> <span style="color:#2F7DDE">**Think about it:**</span> What fails if you only match exact words like DHCP?

---

### <span style="color:#2F7DDE">FAQ Match Puzzle</span>

Student query versus FAQ lines:

| Query | FAQ line |
|:--|:--|
| Query | wifi keeps dropping |
| FAQ line | reset hostel router in wing office |

<span style="color:#D9660B">**What you want to happen:**</span>

- Embed every FAQ line once.
- Embed the student query.
- Return top three neighbours.

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - Why embed the query at search time?
> - How do you spot a wrong neighbour?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. Semantic search uses embeddings not what?**
Hint: Think keyword only.

**2. Top-k means what?**
Hint: Count of returned neighbours.

**3. Bad retrieval hurts downstream answers how?**
Hint: Picture wrong context pasted.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**Which FAQ line should rank first for wifi keeps dropping?**</span>
>
> What check proves retrieval before generation?
