## <span style="color:#2F7DDE">Window Functions</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Window Functions"]
  Q["<b>The Big Question</b><br/><i>How do you rank snack lines and sum rupees down dates without hiding rows?</i>"]
  CV["<b>Course use case</b><br/>Use ROW_NUMBER and running sums on 120 lines joined to campus_snack_menu"]
  RL["<b>Real-world example</b><br/>A school marks sheet shows every score plus class rank on one page"]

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

Have you ever pasted only block totals and lost every order line behind them?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**explain**</span> what a window function does versus GROUP BY on the snack log.
- <span style="color:#D9660B">**use**</span> ROW_NUMBER and RANK with PARTITION BY block_code.
- <span style="color:#D9660B">**calculate**</span> running rupee totals ordered by order_date.
- <span style="color:#D9660B">**determine**</span> top snack per food_group without collapsing lines.
- <span style="color:#D9660B">**trace**</span> each student_roll first order month then later returns.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Window Functions; Ranking; Running Totals; Cohort Analysis.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Volunteer Priya grouped by food_group and lost which single snack won inside **drink**.

GROUP BY keeps one row per group.

A **window function** means a per-row calculation over a defined slice of rows.

You will load **campus_snack_analytics.sql** in **MySQL 8.0** or **SQLite**.

A <span style="color:#D9660B">**PARTITION BY**</span> means splitting rows into sections such as each block before ranking inside.

> <span style="color:#2F7DDE">**Think about it:**</span> When do you need every line visible plus a block total beside it?

---

### <span style="color:#2F7DDE">Running Total Puzzle</span>

Three BLOCK-A lines ordered by date:

| order_date | line rupees |
|:--|:--|
| order_date | line rupees |
| 2025-10-03 | 120 |
| 2025-10-05 | 90 |
| 2025-10-08 | 150 |

<span style="color:#D9660B">**What you want to happen:**</span>

- Rank big trays inside each block_code.
- Show running rupees down October dates.
- Tag first month per student_roll for cohort counts.

Here is how it might start. You do not need to understand it yet.

```sql
SELECT order_id, SUM(qty * unit_price_rupees) OVER (ORDER BY order_date) AS running_rupees
FROM campus_snack_orders;
```

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - How does RANK differ from ROW_NUMBER on tied qty?
> - Why ORDER BY inside OVER matters for running totals?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. WINDOW keeps all rows. GROUP BY does what?**
Hint: Picture squashed versus full log.

**2. PARTITION BY block_code before RANK does what?**
Hint: Think sections.

**3. Running total needs ORDER BY on what column?**
Hint: Recall date ordering.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**Which snack ranks first inside savoury without a GROUP BY report?**</span>
>
> How would you show block total on every line?
