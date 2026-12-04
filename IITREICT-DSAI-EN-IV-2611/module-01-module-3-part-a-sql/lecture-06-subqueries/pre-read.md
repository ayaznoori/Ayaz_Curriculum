## <span style="color:#2F7DDE">Subqueries</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Subqueries"]
  Q["<b>The Big Question</b><br/><i>How do you compare each snack line to a campus average without pasting numbers?</i>"]
  CV["<b>Course use case</b><br/>Nest SELECT on 120 campus_snack_orders lines with student_roll in campus_snack_analytics.sql"]
  RL["<b>Real-world example</b><br/>A tuition centre highlights learners above the weekly mock-test average"]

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

Have you ever typed greater than average in the wrong filter cell on a snack sheet?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**write**</span> a nested SELECT that returns one campus mean such as avg unit price **27.58**.
- <span style="color:#D9660B">**use**</span> subqueries in WHERE and in the SELECT list on **campus_snack_orders**.
- <span style="color:#D9660B">**differentiate**</span> correlated from uncorrelated subqueries using **student_roll** totals.
- <span style="color:#D9660B">**solve**</span> who spent above mean rupees such as **STU-03** near **824** versus mean **423**.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Subqueries; Nested Queries.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Volunteer Kiran joined orders to the menu card last session.

Treasurer scripts still copy means into every filter by hand.

A **subquery** means a complete SELECT in brackets that runs inside another query.

You will load **campus_snack_analytics.sql** in **SQLite** or **MySQL Workbench**.

A <span style="color:#D9660B">**scalar subquery**</span> means an inner query that returns exactly one number for comparison.

> <span style="color:#2F7DDE">**Think about it:**</span> Should **STU-03** beat the mean spend per student or per line?

---

### <span style="color:#2F7DDE">Snack Mean Filter Puzzle</span>

Desk targets on the Haldiram-style log:

| Ask | Pattern |
|:--|:--|
| Ask | Pattern |
| Pricier than mean unit price | nested AVG in WHERE |
| Food group on row | scalar in SELECT |

<span style="color:#D9660B">**What you want to happen:**</span>

- Share one average price across filters.
- Pull **food_group** without widening every export.
- Count lines above mean line spend.

Here is how it might start. You do not need to understand it yet.

```sql
SELECT order_id FROM campus_snack_orders
WHERE unit_price_rupees > (SELECT AVG(unit_price_rupees) FROM campus_snack_orders);
```

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - Does **veg sandwich** at **45** beat mean **27.58**?
> - When inner SQL mentions outer **block_code**, how often does AVG run?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. One-number inner SELECT for comparison is called what?**
Hint: Recall the scalar name.

**2. **STU-03** above student mean tests which grain?**
Hint: Student versus line totals.

**3. Outer row references inside inner WHERE suggests what correlation?**
Hint: Picture per-row inner runs.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**Which average belongs in STU-03’s spend question?**</span>
>
> How is that different from lines above mean price?
