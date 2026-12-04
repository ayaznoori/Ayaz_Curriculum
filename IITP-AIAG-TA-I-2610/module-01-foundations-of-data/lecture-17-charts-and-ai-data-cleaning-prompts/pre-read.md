## <span style="color:#2F7DDE">Charts and AI Data Cleaning Prompts</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Charts and AI Data Cleaning Prompts"]
  Q["<b>The Big Question</b><br/><i>Which chart shows a dip across weeks?</i>"]
  CV["<b>Course use case</b><br/>Chart weekly SHOP-A units and draft an AI cleaning prompt"]
  RL["<b>Real-world example</b><br/>You plot practice test scores across six Sundays to see improvement"]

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

Have you ever stared at a messy table and wondered what to fix first?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Draw**</span> Bar and line charts for category and time.
- <span style="color:#D9660B">**Plot**</span> Two numeric columns on a scatter.
- <span style="color:#D9660B">**Colour**</span> A Seaborn plot with a hue column.
- <span style="color:#D9660B">**Prompt**</span> An AI tool for a written cleaning plan.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Bar chart; Line chart; Scatter plot of two numeric columns; Seaborn plot: columns to x, y, colour; Prompt: clean data.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Seller A ships many small parcels each week. One missing note or duplicate row can change a zone summary.

This session gives you a checklist before any chart or model.

> <span style="color:#2F7DDE">**Think about it:**</span> Would you trust a average computed on duplicate rows?

---

### <span style="color:#2F7DDE">Seller A desk puzzle</span>

| Step | You want |
|:--|:--|
| 1 | Know what one row means |
| 2 | See which columns have blanks |
| 3 | Send a clean table forward |

<span style="color:#D9660B">**Wonder about this:**</span>

- How many rows disappear when duplicates leave?
- Which fill value keeps typical pack times honest?
