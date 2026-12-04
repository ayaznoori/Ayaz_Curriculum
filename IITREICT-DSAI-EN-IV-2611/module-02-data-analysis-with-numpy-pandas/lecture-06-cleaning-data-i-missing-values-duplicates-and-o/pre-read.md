## <span style="color:#2F7DDE">Cleaning Data I: Missing Values, Duplicates and Outliers</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Cleaning Data I: Missing Values, Duplicates and Outliers"]
  Q["<b>The Big Question</b><br/><i>Why did the partner reject a sheet that already looked filtered?</i>"]
  CV["<b>Course use case</b><br/>You scan 126 campus restaurant rows for blanks, copies, and wild costs"]
  RL["<b>Real-world example</b><br/>You delete duplicate contacts before sharing your phone list"]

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

Have you ever wondered why a perfect-looking table still breaks a simple average?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**detect**</span> missing values across columns in a campus restaurant table.
- <span style="color:#D9660B">**choose**</span> when to fill blanks or drop rows.
- <span style="color:#D9660B">**remove**</span> duplicate restaurant rows that repeat the same name and area.
- <span style="color:#D9660B">**flag**</span> extreme costs with the IQR rule and cap them for reporting.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Missing Values; Duplicates; Outliers.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Arjun already filtered and sorted the campus food sheet for a Blinkit-style partner desk. The file came back with a short note: averages and rankings were wrong.

Blank ratings and repeated canteens changed the story. One cost cell looked like a typo in the thousands.

A <span style="color:#D9660B">**missing value**</span> means the cell has no trustworthy number or label yet.

You will clean **before** you filter again, on the same `campus_restaurants.csv` thread from earlier sessions.

> <span style="color:#2F7DDE">**Think about it:**</span> Should a blank rating delete the whole restaurant row?

---

### <span style="color:#2F7DDE">Upload Rejection Puzzle</span>

File: `campus_restaurants.csv` (**126** rows after a messy export).

| Symptom | What the partner sees |
|:--|:--|
| Blank rating | Mean rating jumps the wrong way |
| Same name twice | Two pins on one map spot |
| Cost at 6000 | Every “typical cost” looks too high |

<span style="color:#D9660B">**What you want to happen:**</span>

- Count how many cells are missing per column.
- Fill or drop missing values with a clear rule.
- Keep one row per restaurant name and area pair.
- Cap or drop costs outside the IQR fence.

> <span style="color:#D9660B">**Wonder about this:**</span> Does `drop_duplicates()` always keep the row you expect?