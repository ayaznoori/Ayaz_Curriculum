## <span style="color:#2F7DDE">Subqueries</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Subqueries"]
  Q["<b>The Big Question</b><br/><i>How do you compare each row to an average without pasting extra columns everywhere?</i>"]
  CV["<b>Course use case</b><br/>Find pricey snacks and big trays on 120 Haldiram-style order lines with a nested SELECT"]
  RL["<b>Real-world example</b><br/>A cricket score sheet marks batters who beat the team average—and sometimes only the average for their batting position"]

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

Have you ever filtered a sheet with “greater than average” typed in the wrong cell?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**write**</span> a subquery that returns one intermediate number such as a table-wide **AVG**.
- <span style="color:#D9660B">**place**</span> a nested **SELECT** in **WHERE** and in the **SELECT** list on **campus_snack_orders**.
- <span style="color:#D9660B">**tell**</span> correlated from uncorrelated subqueries using a **block_code** example.
- <span style="color:#D9660B">**answer**</span> “who spent above the average” for order lines and for block totals.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Subqueries; Nested Queries; Filtering with Subqueries.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Last session you joined the snack log to the menu card and block list.

Treasurer Anil still sees volunteers re-copy **food_group** into exports or compare block money to a line average.

A nested **SELECT** can fetch one menu fact or one campus mean without widening every report.

You will load **data/campus_snack_joins.sql** in **SQLite** or **MySQL Workbench**.

> <span style="color:#2F7DDE">**Think about it:**</span> Should **BLOCK-B** be “above average” against mean line rupees **84.45** or mean block revenue **3378**?

---

### <span style="color:#2F7DDE">Join Habit Versus Subquery Habit</span>

| Last session (join) | This session (subquery) |
|:--|:--|
| **INNER JOIN** menu for **food_group** on every row | Scalar subquery in **SELECT** for one column |
| Match keys on **snack_name** | Nested **AVG** in **WHERE** for “pricier than mean” |
| **LEFT JOIN** to keep zero-order blocks | Correlated subquery for “big tray in this block only” |

<span style="color:#D9660B">**What you want to happen:**</span>

- Share one average price (**27.58**) across filters.
- Show **food_group** on early **order_id** rows without a wide join export.
- Count lines above mean spend (**43** of **120**).

Here is how it might start. You do not need to understand it yet.

```sql
SELECT order_id, snack_name, unit_price_rupees
FROM campus_snack_orders
WHERE unit_price_rupees > (
  SELECT AVG(unit_price_rupees) FROM campus_snack_orders)
ORDER BY unit_price_rupees DESC, order_id
LIMIT 5;
```

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - Why does **veg sandwich** at **45** survive this filter but **samosa** at **25** does not?
> - When the inner query mentions **o.block_code**, does the average run once or once per row?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. A subquery that returns exactly one number for a comparison is often called:**

- A) A cross join
- B) A scalar subquery
- C) **ORDER BY**
- D) **DISTINCT**

**2. On **120** lines, your guess for how many have line total above the table mean is:**

- A) Always **120**
- B) **43**
- C) Always **1**
- D) Always **0**

**3. `WHERE o2.block_code = o.block_code` inside the inner query sounds like:**

- A) Uncorrelated subquery
- B) Correlated subquery
- C) **SELECT *** without **FROM**
- D) Dropping **GROUP BY**

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> When Anil asks for “blocks above average spend,” which average should the nested **SELECT** compute first—and how is that different from “lines above average spend”?