## <span style="color:#2F7DDE">Common Table Expressions (CTEs)</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Common Table Expressions (CTEs)"]
  Q["<b>The Big Question</b><br/><i>How do you write a long snack report so the next reader sees each step in order?</i>"]
  CV["<b>Course use case</b><br/>Name intermediate tables with <b>WITH</b> on 120 Haldiram-style order lines plus menu and block tables"]
  RL["<b>Real-world example</b><br/>A hospital billing team labels each SQL chunk “admissions,” “daily charges,” “above ward average” before the treasurer signs off"]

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

Have you ever scrolled past four closing brackets in a nested **SELECT** and lost the thread?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**name**</span> a readable step with **WITH** before the main **SELECT** runs.
- <span style="color:#D9660B">**rewrite**</span> a nested subquery from the subqueries session as a clearer CTE.
- <span style="color:#D9660B">**chain**</span> two or more CTEs in one query when the second step needs the first.
- <span style="color:#D9660B">**build**</span> a stepwise savoury-snack revenue report on **campus_snack_joins.sql**.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Common Table Expressions; WITH Clause; Query Readability.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Last session you compared each row to a nested **AVG** in **WHERE** and pulled **food_group** with a scalar subquery.

Treasurer Anil still receives one-line SQL that hides whether the mean is line grain or block grain.

A **WITH** clause lets you label the intermediate table **avg_line** or **per_block** so mentors review your steps in order.

You will load **data/campus_snack_joins.sql** in **SQLite** or **MySQL Workbench**.

> <span style="color:#2F7DDE">**Think about it:**</span> Would you rather debug **43** above-average lines inside nested parentheses or read **avg_line** then **COUNT** in two labeled blocks?

---

### <span style="color:#2F7DDE">Nested Subquery Habit Versus CTE Habit</span>

| Last session (nested) | This session (CTE) |
|:--|:--|
| **AVG** inside parentheses in **WHERE** | **WITH avg_line AS (...)** then filter |
| Derived table **FROM (SELECT ...)** | **WITH per_block AS (...)** referenced by name |
| One wide string of brackets | Comma-separated named steps read top to bottom |

<span style="color:#D9660B">**What you want to happen:**</span>

- Share mean line spend **84.45** from a CTE named **line_totals**.
- Match **43** above-average lines after rewriting the nested filter.
- End with **BLOCK-B** leading **savoury** revenue **2482** rupees on the menu join.

Here is how it might start. You do not need to understand it yet.

```sql
WITH avg_line AS (
  SELECT AVG(qty * unit_price_rupees) AS cut FROM campus_snack_orders)
SELECT COUNT(*) AS above_avg_lines FROM campus_snack_orders
WHERE qty * unit_price_rupees > (SELECT cut FROM avg_line);
```

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - Does **above_avg_lines** still read **43** after the rewrite?
> - What happens when a second **WITH** name needs rows from **per_block**?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. The keyword that introduces a named temporary result in a query is usually:**

- A) **GROUP BY**
- B) **WITH**
- C) **DISTINCT**
- D) **LIMIT**

**2. After joining orders to the menu, your guess for how many lines are **savoury** is:**

- A) **120**
- B) **60**
- C) **43**
- D) **5**

**3. A second CTE in the same statement that uses the first is separated by:**

- A) A comma after the first CTE definition
- B) A second **FROM** clause only
- C) **DROP TABLE**
- D) **ORDER BY** before **WITH**

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> When Anil asks which block leads savoury spend, which CTE should you build first—joined lines with **food_group**, or block totals—and what should the next CTE add?