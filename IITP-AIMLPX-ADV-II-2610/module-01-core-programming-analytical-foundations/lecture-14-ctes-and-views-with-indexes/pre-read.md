## <span style="color:#2F7DDE">CTEs and Views with Indexes</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
CUR["<b>Current Session</b><br/>CTEs and Views with Indexes"]
Q["<b>The Big Question</b><br/><i>How do you name one middle step once, save a trusted join, and know when a date filter can use an index?</i>"]
CV["<b>Course use case</b><br/>Reuse Seller A kurta buyer logic across 116 SHOP-A orders without copying nested subqueries"]
RL["<b>Real-world example</b><br/>A library re-shelves returned books in call-number order so one quick lookup finds a title"]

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

Have you ever wondered why one report shows 4 kurta buyers in Bengaluru and another slide shows 5?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Write**</span> a `WITH` step that names kurta buyers once before the main query runs.
- <span style="color:#D9660B">**Save**</span> order value in a view so charts stop repeating the same join.
- <span style="color:#D9660B">**Explain**</span> why an index on order date can shorten a March filter plan.
- <span style="color:#D9660B">**Add**</span> an index on a city column you filter on every Monday report.
- <span style="color:#D9660B">**Predict**</span> when wrapping order date in a year function forces a full scan.
- <span style="color:#D9660B">**Describe**</span> an unfamiliar query in plain words by reading each named step.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> CTE (WITH); View; What an index does; Create an index; Index skipped by a function; Explaining what an unfamiliar query returns.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Last week you nested subqueries inside `WHERE` and `FROM`.
Three dashboards copied the same nested block.
One copy kept an old filter, so city counts disagreed.
A saved view holds the join once, and a named `WITH` step holds the kurta list once.

A <span style="color:#D9660B">**common table expression**</span> means you give a `SELECT` a short name for one query.

> <span style="color:#2F7DDE">**Think about it:**</span> If March orders use a date range, why might a filter on the year alone still read every row?

---

### <span style="color:#2F7DDE">The Kurta Buyer Desk Puzzle</span>

Four cities appear on a draft slide. The analyst is unsure which count is trusted.

| City | Buyers on slide A | Buyers on slide B |
|:----:|:-----------------:|:-----------------:|
| Bengaluru | 4 | 5 |
| Mumbai | 3 | 3 |
| Delhi | 3 | 2 |
| Pune | 1 | 1 |

<span style="color:#D9660B">**What you want to happen:**</span>

- One named kurta buyer list feeds every report.
- Order value lives in a view, not three pasted joins.
- March filters use the raw order date column when possible.

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - Which slide copied an old nested subquery?
> - Would a view on order value stop the join typo?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. How could `WITH kurta_buyers AS (…)` stop Bengaluru from flipping between 4 and 5?**
Hint: One name, one definition, many charts.

**2. After you save `v_order_value`, what do later charts select from?**
Hint: A view behaves like a table name in `FROM`.

**3. If `order_date` has an index, does `strftime('%Y', order_date) = '2026'` always use it?**
Hint: The index stores raw dates, not transformed text.

Bring your answers to the live session.
