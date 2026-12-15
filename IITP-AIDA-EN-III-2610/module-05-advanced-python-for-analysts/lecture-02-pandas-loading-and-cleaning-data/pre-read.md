## <span style="color:#2F7DDE">Pandas: Loading and Cleaning Data</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Pandas: Loading and Cleaning Data"]
  Q["<b>The Big Question</b><br/><i>How do you open a messy SHOP-A catalogue without breaking filters?</i>"]
  CV["<b>Course use case</b><br/>Load and clean 120 listing rows before portal upload"]
  RL["<b>Real-world example</b><br/>You fix a club membership sheet before sharing dues totals"]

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

Have you ever filtered a price column and gotten rows that do not match the spreadsheet?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Load**</span> A comma-separated file into a Colab DataFrame.
- <span style="color:#D9660B">**Inspect**</span> Row count, names, and dtypes before filtering.
- <span style="color:#D9660B">**Filter**</span> Rows with a boolean mask on one column.
- <span style="color:#D9660B">**Report**</span> How many rows `dropna` removes after coercion.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Load a CSV; Inspect a DataFrame; Filter rows; Change column types; Drop missing values; Rename columns.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Priya on a Myntra-style seller desk received **120** SHOP-A listings with **45** blank prices. She filtered before converting types and the upload portal rejected her file during a live sale.

This session is the checklist: load, inspect, coerce, filter, drop blanks, rename.

> <span style="color:#2F7DDE">**Think about it:**</span> Would you trust a premium kurta count computed before blank prices become NaN?

---

### <span style="color:#2F7DDE">Seller A desk puzzle</span>

Priya's Friday export has kurta, dupatta, top, and jeans rows. Leadership wants kurtas priced at **500** rupees or more, but only after prices are numeric.

<span style="color:#D9660B">**Wonder about this:**</span>

- How many rows remain after blank prices are dropped?
- Which call shows dtypes fastest: `head` or `dtypes`?