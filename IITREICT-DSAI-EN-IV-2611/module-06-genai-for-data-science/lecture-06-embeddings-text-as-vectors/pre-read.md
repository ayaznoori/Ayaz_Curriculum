## <span style="color:#2F7DDE">Embeddings: Text as Vectors</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Embeddings: Text as Vectors"]
  Q["<b>The Big Question</b><br/><i>How do Meesho-style resale blurbs become numbers you can compare?</i>"]
  CV["<b>Course use case</b><br/>Embed lost-and-found lines and score cosine similarity in Colab"]
  RL["<b>Real-world example</b><br/>You judge how alike two song titles feel by mood even when words differ"]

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

Have you ever wondered how search finds paraphrased hostel notices?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**explain**</span> an embedding as meaning stored as a list of numbers.
- <span style="color:#D9660B">**calculate**</span> cosine similarity between two short hostel blurbs.
- <span style="color:#D9660B">**compare**</span> embeddings to the dot-product idea from the maths module.
- <span style="color:#D9660B">**list**</span> tasks like semantic search that need vector similarity.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Embeddings; Text Vectors; Similarity.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Campus resale chat repeated the same lost bottle note with different words.

An **embedding** means a fixed-length number list that represents text meaning.

You will compare vectors beside IIT hostel blurbs.

A <span style="color:#D9660B">**cosine similarity**</span> means a score from negative one to one for how alike two vectors point.

> <span style="color:#2F7DDE">**Think about it:**</span> Why compare angles instead of adding word counts?

---

### <span style="color:#2F7DDE">Blurb Vector Puzzle</span>

Two lost-and-found lines:

| Line | Text |
|:--|:--|
| Line | Text |
| A | blue bottle near wing 1 |
| B | navy flask by block 1 |

<span style="color:#D9660B">**What you want to happen:**</span>

- Turn each line into a vector.
- Score similarity between A and B.
- Rank a third line nearest neighbour.

Here is how it might start. You do not need to understand it yet.

```python
import math
dot = sum(a*b for a,b in zip(v1, v2))
print(dot)
```

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - Do synonyms move vectors closer?
> - Why length lists must match before cosine?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. Embedding output is numbers not words. Why?**
Hint: Picture meaning as coordinates.

**2. Cosine uses angle. Dot product uses what?**
Hint: Recall maths session link.

**3. Semantic search needs embeddings because keywords miss what?**
Hint: Think paraphrase.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**Which pair should score higher: bottle-flask or bottle-exam?**</span>
>
> How does cosine link to the maths module dot idea?
