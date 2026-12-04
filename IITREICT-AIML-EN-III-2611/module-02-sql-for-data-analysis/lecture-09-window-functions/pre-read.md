## <span style="color:#2F7DDE">Window Functions</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Window Functions"]
  Q["<b>The Big Question</b><br/><i>How do you rank rows and sum rupees down a calendar without squashing the order log?</i>"]
  CV["<b>Course use case</b><br/>Rank big trays inside each hostel block and top snacks per menu food_group on 120 Haldiram-style lines"]
  RL["<b>Real-world example</b><br/>A school marks list shows every student’s score plus class rank and running term total on one sheet"]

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

Have you ever hidden every order line after pasting only block totals into chat?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**explain**</span> what a window function does versus **GROUP BY**, by intuition.
- <span style="color:#D9660B">**use**</span> ranking functions such as **ROW_NUMBER** and **RANK** with **PARTITION BY**.
- <span style="color:#D9660B">**compute**</span> running totals and moving aggregates over a window.
- <span style="color:#D9660B">**answer**</span> a ranking question such as top products per category on the snack menu groups.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Window Functions; **RANK**; **ROW_NUMBER**; Running Totals; **PARTITION BY**; **OVER**.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Last session you broke long nested queries into steps with a **WITH** CTE.

Before that you joined **campus_snack_orders** to the menu card, grouped revenue with **GROUP BY**, and filtered with subqueries.

**GROUP BY** is right when you want one summary row per block or snack name.

Sometimes the treasurer still needs every order line on screen **and** the block total beside it.

A **window function** adds that total—or a rank, or a running sum—without deleting rows.

Volunteer Priya once grouped by **food_group** and could not see which single snack won inside **drink** versus **savoury**.

You will load **campus_snack_joins.sql** in **SQLite** or **MySQL Workbench** (MySQL **8.0** window syntax matches what we run).

The log holds **120** invented lines; menu **food_group** labels act as product categories.

---

### <span style="color:#2F7DDE">Before You Join</span>

| Check | You are ready if… |
|:--|:--|
| Order log open | You can run `SELECT COUNT(*) FROM campus_snack_orders;` and see **120**. |
| Line total | You can write **qty × unit_price_rupees** in a **SELECT** list. |
| Grouped totals | You can name **GROUP BY block_code** and read one revenue row per block. |
| Join refresh | You remember **INNER JOIN campus_snack_menu** on **snack_name** for **food_group**. |
| Sort habit | You use **ORDER BY … , order_id** when ties matter. |

---

### <span style="color:#2F7DDE">Glossary (Plain Words)</span>

| Term | Plain meaning on the snack desk |
|:--|:--|
| **Window function** | A calculation that repeats for each row using a defined set of rows (the window). |
| **OVER** | The keyword that marks a window function and its frame or partition. |
| **PARTITION BY** | Split the log into sections—such as each **block_code**—before ranking or summing inside the section. |
| **ROW_NUMBER** | Gives 1, 2, 3 with no ties; tied lines get different numbers. |
| **RANK** | Gives 1, 2, 2, 4 when two lines tie; skips the next integer after a tie. |
| **Running total** | Cumulative sum down an **ORDER BY** date (or id) list. |
| **Moving aggregate** | Average or sum over the last few ordered rows, such as a three-day revenue mean. |

---

### <span style="color:#2F7DDE">Quick Warm-Up (Optional)</span>

On paper, list three **BLOCK-A** order lines you think have the highest **qty × unit_price_rupees**.

In chat, vote: after **six** distinct **order_date** values in the log, should the running rupee total be closer to **5000** or **10000**?

Bring your guess to the live poll.