## <span style="color:#2F7DDE">Structuring and Validating Data Across Sheets</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Structuring and Validating Data Across Sheets"]
  Q["<b>The Big Question</b><br/><i>How do you keep every row intact when you split, filter, sort, and stack tabs?</i>"]
  CV["<b>Course use case</b><br/>Split combined product codes on 120 Seller A rows and stack March and April tabs"]
  RL["<b>Real-world example</b><br/>A fest signup column holds name-team-size in one cell so size M never filters clean"]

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

Have you ever sorted one column and watched names drift away from their scores?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Separate**</span> team and size from one signup cell.
- <span style="color:#D9660B">**Restrict**</span> shirt size to a short dropdown list.
- <span style="color:#D9660B">**Hide**</span> rows by rule without breaking row pairs.
- <span style="color:#D9660B">**Fetch**</span> a column from another tab into your working sheet.
- <span style="color:#D9660B">**Stack**</span> January and February rows into one table.
- <span style="color:#D9660B">**Decode**</span> a nested formula and name its final result.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Split a column; Dropdown validation; Filter and sort; Consolidate from other sheets; Stack sheets into one table; Reading an unfamiliar nested formula.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Dev helps the college fest registration desk.

Each signup line stores name, team, and size in one cell.

The captain asks for every size **M** row.

A plain filter finds zero rows because **M** still sits inside the long text.

A volunteer sorted only the fee column on 40 rows.

Scores slid away from names, so one row looked like the wrong team paid.

The same tidy habits fix a 120-row Seller A workbook with split tabs.

> <span style="color:#2F7DDE">**Think about it:**</span> If you sort fees only, does the name still belong on the same row?

---

### <span style="color:#2F7DDE">The Fest Signup Puzzle</span>

The desk sheet has five messy clues.

| Row clue | What you see |
|:--------:|:-------------|
| Sneha | Cell text Sneha-Dance-M |
| Sizes | Allowed list S, M, L on another tab |
| Filter | Need only Dance team rows |
| Months | January tab and February tab, same columns |
| Borrowed cell | A formula with lookup inside an error trap |

<span style="color:#D9660B">**What you want to happen:**</span>

- Split team and size into their own columns.
- Block illegal shirt sizes on new entries.
- Stack both month tabs into one list.

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - Which part of Sneha-Dance-M should become shirt size?
> - Why does sorting one column break a two-column row?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. Sneha-Dance-M sits in one cell. What columns might you create?**

Hint: Name, team, and size can live in separate columns.

**2. The Sizes tab lists S, M, and L. Why add a dropdown on the size column?**

Hint: New rows should not type size XL by mistake.

**3. January and February share the same headers. How many tables should the report use?**

Hint: One stacked table is easier to count than two separate tabs.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**When you sort a table, must every column in each row move together?**</span>
>
> What breaks if only the price column sorts?