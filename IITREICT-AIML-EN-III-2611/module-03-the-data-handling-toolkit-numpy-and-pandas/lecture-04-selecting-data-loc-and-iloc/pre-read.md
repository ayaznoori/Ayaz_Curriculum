## <span style="color:#2F7DDE">Selecting Data: loc and iloc</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Selecting Data: loc and iloc"]
  Q["<b>The Big Question</b><br/><i>How do you grab exact rows and columns without copying the whole table?</i>"]
  CV["<b>Course use case</b><br/>You slice 120 hostel inspection rows by block name and by row number"]
  RL["<b>Real-world example</b><br/>You pick three songs from a playlist by track number, not by title spelling"]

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

Have you ever wondered why jumping to row five in a spreadsheet feels different from searching a block name?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**tell apart**</span> picking data by name label versus by row number, like list slices you already know.
- <span style="color:#D9660B">**pull**</span> one cell or a block with **loc** when you know the row and column labels.
- <span style="color:#D9660B">**grab**</span> rows and columns by position with **iloc** when you only know the index number.
- <span style="color:#D9660B">**keep**</span> rows that match a true-or-false condition.
- <span style="color:#D9660B">**build**</span> a small answer table for one warden question on the hostel score file.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Selection; loc; iloc; Indexing DataFrames.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Meera prepares a parents-weekend report for east and north hostel blocks. She needs only inspected east rooms with high clean scores, not all **120** rows.

**loc** means “pick by label.” **iloc** means “pick by integer position,” just like `my_list[0]` in Python.

You already loaded and inspected this table last session; today you narrow it on purpose.

> <span style="color:#2F7DDE">**Think about it:**</span> What breaks if you sort the sheet by block and still use old row numbers?

---

### <span style="color:#2F7DDE">Hostel Inspection Slice Puzzle</span>

Same **120**-row file as last time: `hostel_room_scores.csv`.

| Need | Example target |
|:--|:--|
| Row by label | row label 5 in block column |
| Rows by block | all North corridor rows |
| Row by number | first two rows, first three columns |
| High scores | clean score at least 90 |

<span style="color:#D9660B">**What you want to happen:**</span>

- Read one block cell when you know the row label.
- Count North block rows without scrolling manually.
- List East rooms that passed inspection.

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - When is `df.loc[0]` the same as `df.iloc[0]`?
> - Why combine `(block == "East") & (inspected == True)` inside loc?

---

### <span style="color:#2F7DDE">Think It Through</span>

**1. After sorting, does row position 5 always mean the same room?**
**2. Which picker still finds North block after the sort?**

There is no wrong first try. Bring your guesses to the live session.