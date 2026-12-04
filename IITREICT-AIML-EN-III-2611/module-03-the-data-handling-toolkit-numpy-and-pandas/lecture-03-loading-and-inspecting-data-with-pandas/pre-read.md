## <span style="color:#2F7DDE">Loading and Inspecting Data with Pandas</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Loading and Inspecting Data with Pandas"]
  Q["<b>The Big Question</b><br/><i>What should you check before trusting a big saved table?</i>"]
  CV["<b>Course use case</b><br/>Open the 120-row hostel score file and read types before any mean score"]
  RL["<b>Real-world example</b><br/>You open last semester's marks sheet from your download folder instead of retyping names"]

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

Have you ever wondered why a mentor asks you to “just look at the file” before drawing a chart?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**load**</span> a comma-separated hostel score table into a pandas table in Colab.
- <span style="color:#D9660B">**preview**</span> rows and size with **head**, **shape**, **info**, and **describe**.
- <span style="color:#D9660B">**read**</span> column types and notice odd counts or score ranges.
- <span style="color:#D9660B">**open**</span> a second listing-shaped file the way you would for campus food outlets.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Loading Data; CSV; Inspecting DataFrames; head; info; shape; describe.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Priya almost sent the wrong corridor name to the warden chat because she retyped rows from a screenshot.

A **CSV** means a plain text table saved with commas between columns—like a shared marks export.

You already built small tables from lists; now the full **120**-row sheet lives in one file on disk.

> <span style="color:#2F7DDE">**Think about it:**</span> If you only read the first screen of a long file, what could you miss?

---

### <span style="color:#2F7DDE">Hostel Export Puzzle</span>

The warden keeps room code, block, clean score, and inspected flag in one shared file.

| room | block | clean_score |
|:----------:|:----------:|:----------:|
| H003 | East | 84 |
| H003 | East | 70 |
| H001 | South | 85 |

<span style="color:#D9660B">**What you want to happen:**</span>

- Open the whole file without retyping every row.
- See how many rows loaded and what type each column has.
- Spot very low scores before anyone schedules another cleaning round.

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - Which quick call shows column types?
> - Would the same steps work on a food-outlet listing file with ratings and vote counts?

---

### <span style="color:#2F7DDE">Before You Join</span>

- Bring **Google Colab** ready and know how to upload a small **`data/`** folder.
- Keep **`hostel_room_scores.csv`** from the pandas Series session nearby—you will load it again.
- No new libraries beyond **pandas** from last week.

---

### <span style="color:#2F7DDE">Session Promise</span>

You will leave knowing how to load a saved table, inspect it in four short steps, and take a calm first look at listing-shaped data—without trusting a hand-typed copy.