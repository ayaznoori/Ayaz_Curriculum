## <span style="color:#2F7DDE">Joins I: INNER and LEFT, by Intuition</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Joins I: INNER and LEFT, by Intuition"]
  Q["<b>The Big Question</b><br/><i>How do you line up the snack log, menu card, and block list without losing rows quietly?</i>"]
  CV["<b>Course use case</b><br/>Match 120 order lines to the printed menu and hostel blocks with INNER and LEFT joins"]
  RL["<b>Real-world example</b><br/>Your college ID card lists your roll number once, while the exam seating sheet repeats that number on every subject row"]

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

Have you ever pasted one giant sheet and then noticed the same snack name spelled three different ways?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**explain**</span> why the Haldiram-style counter keeps orders, menu facts, and block captains in separate tables.
- <span style="color:#D9660B">**write**</span> an **INNER JOIN** that adds **food_group** to an order line when **snack_name** matches.
- <span style="color:#D9660B">**write**</span> a **LEFT JOIN** that still shows menu snacks with zero orders and blocks with zero sales.
- <span style="color:#D9660B">**predict**</span> whether a join will return **115** or **120** rows before you click run.
- <span style="color:#D9660B">**build**</span> one revenue report by **food_group** with **WHERE** on order date and **GROUP BY** after a join.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Joins; **INNER JOIN**; **LEFT JOIN**; Multi-table Queries.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Treasurer Anil trusted a volunteer total that came from lining up two tables the wrong way.

Five **veg muffin** orders were still in the log, but the printed menu card no longer listed that name.

An inner-style match quietly dropped those lines, and nobody saw an error.

Splitting tables keeps each file small; **joins** put them back together only for reports.

You will load **campus_snack_joins.sql** in **SQLite** or **MySQL Workbench**.

> <span style="color:#2F7DDE">**Think about it:**</span> Should **BLOCK-D** appear on a captain report if it had zero snack orders this month?

---

### <span style="color:#2F7DDE">The Three-Table Counter Puzzle</span>

| Table | Holds |
|:--|:--|
| Order log | **120** lines with **qty**, price, **block_code**, date |
| Menu card | One row per snack name with **food_group** |
| Block list | One row per **block_code** with captain name |

<span style="color:#D9660B">**What you want to happen:**</span>

- Attach **food_group** without copying the menu into every order line.
- List snacks on the card that never sold yet.
- Show captains whose blocks had zero orders.

Here is how it might start. You do not need to understand it yet.

```sql
SELECT o.order_id, o.snack_name, m.food_group
FROM campus_snack_orders AS o
INNER JOIN campus_snack_menu AS m
  ON m.snack_name = o.snack_name;
```

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - Why might **120** order rows become **115** after a menu match?
> - Which join type keeps **gulab jamun** on screen when it has zero orders?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. Which join keeps only rows where both keys match?**

- A) **LEFT JOIN**
- B) **INNER JOIN**
- C) **ORDER BY**
- D) **LIMIT**

**2. **120** orders line up with the menu. Your guess for row count is:**

- A) Always exactly **120**
- B) Always more than **120**
- C) Could be fewer if some names lack a menu partner
- D) Always zero

**3. A block with no orders should still appear when the captains table is on the left. That sounds like:**

- A) **INNER JOIN** from orders only
- B) **LEFT JOIN** from the block list
- C) Deleting the block row
- D) Removing **GROUP BY**

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> When the treasurer asks for a fair rupee total by **food_group**, which tables must you line up first—and which join type would hide **BLOCK-D** if you pick it by mistake?