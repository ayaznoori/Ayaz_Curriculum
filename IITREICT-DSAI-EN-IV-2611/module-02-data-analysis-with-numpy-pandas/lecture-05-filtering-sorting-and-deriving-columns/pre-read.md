## <span style="color:#2F7DDE">Filtering, Sorting, and Deriving Columns</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Filtering, Sorting, and Deriving Columns"]
  Q["<b>The Big Question</b><br/><i>How do you reshape a table to answer one clear business question?</i>"]
  CV["<b>Course use case</b><br/>You filter 120 restaurants, sort by votes, and add cost-per-vote"]
  RL["<b>Real-world example</b><br/>You sort your photo gallery by date before sharing only March pictures"]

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

Have you ever wondered why analysts rebuild the same sheet five times before one chart?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**filter**</span> rows when two rules must both be true.
- <span style="color:#D9660B">**sort**</span> by votes and rating together.
- <span style="color:#D9660B">**add**</span> a new column such as cost divided by votes.
- <span style="color:#D9660B">**answer**</span> who leads reviews after March.
- <span style="color:#D9660B">**parse**</span> review dates and mark the month number.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Filtering; Sorting; Derived Columns; Dates.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Arjun runs a Dunzo-style quick-report desk for campus food partners. He must send “top voted places reviewed this spring,” not the full **120** rows.

You already used **loc** masks; today you chain filters, sorts, new columns, and date parsing.

> <span style="color:#2F7DDE">**Think about it:**</span> What breaks if you sort before you filter?

---

### <span style="color:#2F7DDE">Campus Table Puzzle</span>

File: `campus_restaurants.csv` with a new **last_review_date** column.

| Step | Goal |
|:--|:--|
| Filter | rating at least 4.0 and votes at least 200 |
| Sort | highest votes first |
| Derive | cost per vote |
| Dates | reviews from March onward |

> <span style="color:#D9660B">**Wonder about this:**</span> Does `sort_values` change the original file on disk?