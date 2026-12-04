## <span style="color:#2F7DDE">Unstructured Data to Insights</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Unstructured Data to Insights"]
  Q["<b>The Big Question</b><br/><i>How do wardens trust themes from tickets without glowing but wrong slides?</i>"]
  CV["<b>Course use case</b><br/>Summarise hostel tickets and policies into tables with explicit caveats"]
  RL["<b>Real-world example</b><br/>You read footnotes on a survey chart before sharing it in the group chat"]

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

Have you ever wondered why a shiny summary hid repeated templates?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**summarise**</span> themes from ticket text and policy blurbs with counts.
- <span style="color:#D9660B">**build**</span> structured tables from grouped summaries in pandas.
- <span style="color:#D9660B">**apply**</span> retrieval and generation for knowledge-base questions.
- <span style="color:#D9660B">**justify**</span> caveats when samples are small or templates repeat.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Unstructured Data; Summarisation; Themes; Knowledge Bases.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

BigBasket-style review praised support quality while half the themes came from six templates.

**Unstructured data** means text without fixed columns like tickets and policy blurbs.

You will turn them into honest warden slides with caveats.

A <span style="color:#D9660B">**caveat**</span> means a plain warning about limits such as small sample or repeated wording.

> <span style="color:#2F7DDE">**Think about it:**</span> Would you ship a slide without saying only six templates drove a theme?

---

### <span style="color:#2F7DDE">Warden Slide Puzzle</span>

Theme row before the slide ships:

| Theme | Count |
|:--|:--|
| Theme | Count |
| wifi complaints | 18 |
| mess billing | 22 |

<span style="color:#D9660B">**What you want to happen:**</span>

- Group tickets by theme with counts.
- Answer one policy question with RAG.
- Add a caveat line on sample size.

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - Why count rows behind each theme?
> - When does RAG still need a caveat?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. Unstructured means no fixed what?**
Hint: Picture missing columns.

**2. Repeated templates shrink insight how?**
Hint: Themes look bigger than they are.

**3. Caveat line protects wardens from what?**
Hint: Overconfident summaries.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**What caveat belongs on the wifi theme slide?**</span>
>
> Which table fields make the summary auditable?
