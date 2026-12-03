## <span style="color:#2F7DDE">Sorting, Limiting, Aliases, and String and Date Functions</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Sorting, Limiting, Aliases, and String and Date Functions"]
  Q["<b>The Big Question</b><br/><i>How does the desk print the top-eight trays, loud snack names, and a correct November order count?</i>"]
  CV["<b>Course use case</b><br/>Sort campus_snack_orders by qty, alias rupee columns, uppercase names, and count orders since 2025-11-10"]
  RL["<b>Real-world example</b><br/>An airport board lists the next five departures sorted by time with short gate labels"]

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

Have you ever seen two eight-piece muffin lines split apart because the sheet was sorted by hand?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**trace**</span> **ORDER BY** on **qty** with **order_id** as a tie-break, then cap the grid with **LIMIT 8**.
- <span style="color:#D9660B">**name**</span> output columns with **AS** so **unit_price_rupees** reads as rupees on the slip.
- <span style="color:#D9660B">**apply**</span> **UPPER**, **LENGTH**, and date helpers on **snack_name** and **order_date** cells.
- <span style="color:#D9660B">**calculate**</span> the order count on or after **2025-11-10** without recounting **120** rows by eye.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> **ORDER BY**; **LIMIT**; aliases; string functions; date functions.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Volunteer Meera sorted qty in a spreadsheet but forgot tie rows, so twin muffin lines did not sit together.

She renamed headers only in the sheet, yet the export still said **unit_price_rupees**.

For Sunday chat she counted November dates by hand and typed **55** when the table held **70** since **2025-11-10**.

An **alias** means a shorter, friendlier column title on the result grid only—it does not rename the stored table.

You will run these steps in **MySQL Workbench** or **SQLite** on **campus_snack_orders**, not in Google Colab.

> <span style="color:#2F7DDE">**Think about it:**</span> Why does **ORDER BY qty DESC, order_id** beat sorting qty alone?

---

### <span style="color:#2F7DDE">The Snack Sort Desk Puzzle</span>

| Mentor ask | Column or tool involved |
|:--|:--|
| Biggest trays first | **qty** descending |
| Stable order when qty ties | second sort key **order_id** |
| Only eight lines on screen | **LIMIT 8** |
| Count since **10 Nov 2025** | **order_date** filter |

<span style="color:#D9660B">**What you want to happen:**</span>

- Print a top-eight tray list the kitchen can read at a glance.
- Show snack names in loud letters on the counter slip.
- Report the November window count the mentor expects in chat.

Here is how it might start. You do not need to understand it yet.

```sql
SELECT order_id, snack_name, qty
FROM campus_snack_orders
ORDER BY qty DESC, order_id LIMIT 8;
```

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - Why add **order_id** when two rows share the same **qty**?
> - Does **AS rupees** change the price stored in the table?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. Which clause puts the eight-piece **veg muffin** line at the top of the grid?**

Hint: Large **qty** values should appear first.

- A) **WHERE qty = 8**
- B) **ORDER BY qty DESC**
- C) **SELECT DISTINCT qty**
- D) **GROUP BY snack_name**

**2. The slip should show **MASALA CHAI** in capitals. Which function helps?**

Hint: The function changes how text displays, not which rows return.

- A) **UPPER(snack_name)**
- B) **COUNT(snack_name)**
- C) **MIN(snack_name)**
- D) **IS NULL**

**3. What order count on or after **2025-11-10** should Meera report?**

Hint: Filter on **order_date**, then count rows—do not guess from a partial paste.

- A) **40**
- B) **55**
- C) **70**
- D) **120**

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**How do sort, cap, rename, and date slice fit in one Sunday summary query?**</span>
>
> Which step fixes lowercase names without hiding rows that fail a **WHERE** test?