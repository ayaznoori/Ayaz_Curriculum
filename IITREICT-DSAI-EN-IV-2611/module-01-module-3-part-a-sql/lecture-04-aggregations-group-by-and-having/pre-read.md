## <span style="color:#2F7DDE">Aggregations, GROUP BY and HAVING</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Aggregations, GROUP BY and HAVING"]
  Q["<b>The Big Question</b><br/><i>How does one SQL scoreboard show fair rupee totals per snack and per block?</i>"]
  CV["<b>Course use case</b><br/>SUM qty times unit_price_rupees by snack_name and block_code, then drop groups below ₹400 with HAVING"]
  RL["<b>Real-world example</b><br/>A cricket app sums runs per batter on one screen while the full ball log stays hidden"]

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

Have you ever seen two block captains argue because one notebook total missed three muffin lines?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**recall**</span> what **COUNT**, **SUM**, **AVG**, **MIN**, and **MAX** return on the full **campus_snack_orders** log.
- <span style="color:#D9660B">**classify**</span> rows with **GROUP BY** **snack_name** or **block_code** so each label gets one summary line.
- <span style="color:#D9660B">**interpret**</span> one aggregated revenue row for **veg sandwich** against the hand-pasted chat total.
- <span style="color:#D9660B">**summarise**</span> rupee revenue by snack for the Haldiram-style counter scoreboard.
- <span style="color:#D9660B">**check**</span> grouped totals with **HAVING** so only snacks above ₹**400** stay on screen.
- <span style="color:#D9660B">**differentiate**</span> **WHERE** row filters from **HAVING** group filters in one fair query.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Aggregations; **COUNT**; **SUM**; **AVG**; **MIN**; **MAX**; **GROUP BY**; **HAVING**; **WHERE** vs **HAVING**.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Treasurer Anil summed snack money in a notebook and typed **veg sandwich** revenue as **400** rupees.

The table total for that snack name is **1980** when you multiply **qty** by **unit_price_rupees** on every line.

He pasted **HAVING** into **WHERE**, and the query failed in front of the class.

An **aggregation** means squashing **120** rows into one number, such as total pieces or average **qty**.

You will build the scoreboard in **SQLite** or **MySQL Workbench** on **campus_snack_orders**.

> <span style="color:#2F7DDE">**Think about it:**</span> Which block—**A**, **B**, or **C**—should win when revenue is summed fairly?

---

### <span style="color:#2F7DDE">The Snack Revenue Desk Puzzle</span>

| Hand count in chat | One SQL line might show |
|:--|:--|
| Pieces sold across all orders | **SUM(qty)** on **120** rows |
| Rupees per **snack_name** | **SUM(qty * unit_price_rupees)** by name |
| Rupees per **block_code** | same sum grouped by block |
| Snacks under ₹**400** total | drop groups with **HAVING** |

<span style="color:#D9660B">**What you want to happen:**</span>

- Replace calculator totals with one query the mentor trusts.
- Show each snack on one revenue row instead of scattered lines.
- Filter big snack groups without hiding single rows too early.

Here is how it might start. You do not need to understand it yet.

```sql
SELECT snack_name, SUM(qty * unit_price_rupees) AS revenue
FROM campus_snack_orders
GROUP BY snack_name;
```

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - Why does **WHERE qty >= 3** not mean the same thing as **HAVING SUM(qty) >= 3**?
> - Which function counts all **120** order lines in one cell?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. Which function adds every **qty** value across the full table?**

Hint: The name sounds like “add up.”

- A) **COUNT(qty)**
- B) **SUM(qty)**
- C) **MAX(qty)**
- D) **LENGTH(qty)**

**2. You want one revenue row per **block_code**. Which clause creates those groups?**

Hint: The clause names the column that defines each summary bucket.

- A) **ORDER BY block_code**
- B) **GROUP BY block_code**
- C) **LIMIT block_code**
- D) **DISTINCT block_code**

**3. Keep only snack groups whose total revenue is at least ₹**400**. Where does that test belong?**

Hint: The test runs on grouped totals, not on each single row.

- A) **WHERE revenue >= 400**
- B) **HAVING SUM(qty * unit_price_rupees) >= 400**
- C) **SELECT revenue >= 400**
- D) **ORDER BY revenue >= 400**

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**When the scoreboard disagrees, is the sum wrong, the group wrong, or the filter in the wrong clause?**</span>
>
> In what order do **WHERE**, **GROUP BY**, and **HAVING** run on **campus_snack_orders**?