## <span style="color:#2F7DDE">Common Table Expressions (CTEs)</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Common Table Expressions (CTEs)"]
  Q["<b>The Big Question</b><br/><i>How do you label each snack report step so mentors read top to bottom?</i>"]
  CV["<b>Course use case</b><br/>Chain WITH steps on campus_snack_analytics.sql across orders menu and blocks"]
  RL["<b>Real-world example</b><br/>A hospital billing team names each SQL chunk before the treasurer signs"]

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

Have you ever scrolled past four closing brackets in one nested SELECT?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**name**</span> an intermediate step with WITH before the final SELECT runs.
- <span style="color:#D9660B">**build**</span> a nested subquery from last session as a clearer CTE.
- <span style="color:#D9660B">**plan**</span> two chained CTEs when step two needs step one’s rows.
- <span style="color:#D9660B">**design**</span> a savoury revenue report with labeled steps on **120** lines.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Common Table Expressions; WITH Clause.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Volunteer Kiran inherited a script with five closing brackets in a row.

Nested means still hide whether the average is per line or per block.

A **WITH** clause means a named temporary result you reference later in the same query.

You will load **campus_snack_analytics.sql** in **SQLite** or **MySQL Workbench**.

A <span style="color:#D9660B">**CTE**</span> means a named query block at the top that later SELECT steps can reuse.

> <span style="color:#2F7DDE">**Think about it:**</span> Would you rather debug **43** lines inside parentheses or read **avg_line** then **COUNT**?

---

### <span style="color:#2F7DDE">Bracket Stack Puzzle</span>

Kiran’s rewrite targets:

| Step name | Job |
|:--|:--|
| Step name | Job |
| avg_line | campus mean spend |
| above_avg | count lines over cut |

<span style="color:#D9660B">**What you want to happen:**</span>

- Expose mean line spend **84.45** in a CTE.
- Match **43** above-average lines after rewrite.
- Lead savoury revenue by block on the menu join.

Here is how it might start. You do not need to understand it yet.

```sql
WITH avg_line AS (SELECT AVG(qty * unit_price_rupees) AS cut FROM campus_snack_orders)
SELECT COUNT(*) FROM campus_snack_orders WHERE qty * unit_price_rupees > (SELECT cut FROM avg_line);
```

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - Does **above_avg_lines** stay **43** after the rewrite?
> - What if step two needs rows from **per_block**?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. Keyword that starts a named temporary result?**
Hint: Recall WITH.

**2. Second CTE in one statement joins to first how?**
Hint: Comma between CTE definitions.

**3. CTE versus nested parentheses—what readability wins?**
Hint: Picture labeled blocks.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**Which CTE comes first for savoury spend by block?**</span>
>
> What should the second CTE add after the menu join?
