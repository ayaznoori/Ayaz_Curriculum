## <span style="color:#2F7DDE">Charts and AI Data Cleaning Prompts</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Charts and AI Data Cleaning Prompts"]
  Q["<b>The Big Question</b><br/><i>Which chart shows a kurta dip across weeks before leadership meets on Friday?</i>"]
  CV["<b>Course use case</b><br/>Chart Seller A SHOP-A listing lines and draft a cleaning prompt for blank weeks"]
  RL["<b>Real-world example</b><br/>You plot mock-test scores across six Sundays to see whether practice time is working"]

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

Have you ever pasted a table into slides and still missed the week when jeans units dipped?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Build**</span> a bar chart that compares total units sold across kurta, top, and jeans for **SHOP-A**.
- <span style="color:#D9660B">**Plot**</span> a line chart of kurta units across twelve week labels once weeks are sorted left to right.
- <span style="color:#D9660B">**Draw**</span> a scatter plot of listing price versus units on rows where both numbers are present.
- <span style="color:#D9660B">**Colour**</span> a Seaborn scatter with `hue` set to category on the same **120** listing lines.
- <span style="color:#D9660B">**Write**</span> a prompt for **ChatGPT**, **Claude**, or **Gemini** that names columns, missing cells, and the cleaning plan you want back.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Bar chart by category; Line chart over time; Scatter of two numerics; Seaborn x, y, hue; AI cleaning prompt with column names.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Seller A **SHOP-A** exports **120** listing lines each month on a **Myntra-style** desk. Intern **Riya** once showed leadership a grand total bar while kurta units slid from week **2026-W01** to **2026-W12**.

A bar chart answers “which category sold the most overall?” A line chart answers “how did one category move week by week?” A scatter plot answers “do price and units move together on the same row?”

You already grouped orders by city in **Pandas: Grouping and Merging**. Today you draw those same **SHOP-A** numbers before you ask an AI chat tool how to handle **3** blank `week_label` cells and **3** missing `units_sold` values.

> <span style="color:#2F7DDE">**Think about it:**</span> Would you trust a line chart if week labels were not sorted in calendar order?

---

### <span style="color:#2F7DDE">Seller A listing puzzle</span>

| Fact on the export | Count or rule |
|:--|:--|
| Listing lines for **SHOP-A** | **120** rows in `seller_a_listing_lines.csv` |
| Categories on the file | kurta, top, jeans |
| Planned data issues | **3** blank weeks, **3** missing unit cells, **1** missing price |

<span style="color:#D9660B">**What you want to happen:**</span>

- Jeans totals stand taller than kurta on a category bar chart.
- Kurta week **2026-W12** reads lower than week **2026-W01** on a sorted line.
- Your **Gemini** prompt lists column names so the mentor can audit the cleaning steps.

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - Why is a pie chart a weak first choice when you need exact category totals?
> - What must you re-run in Colab after you apply an AI cleaning plan by hand?

---

### <span style="color:#2F7DDE">Before You Join</span>

Open **Google Colab**, upload `data/seller_a_listing_lines.csv`, and skim the column names. Notice which cells are blank before the live session starts.