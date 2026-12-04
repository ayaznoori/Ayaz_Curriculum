## <span style="color:#2F7DDE">Filtering: WHERE and Operators</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Filtering: WHERE and Operators"]
  Q["<b>The Big Question</b><br/><i>How does the snack desk keep only BLOCK-A rows without scrolling all 120 order lines?</i>"]
  CV["<b>Course use case</b><br/>Filter campus_snack_orders for BLOCK-A, qty at least 4, and blank special_note before the kitchen calls parents"]
  RL["<b>Real-world example</b><br/>A school canteen tablet hides non-veg rows when the veg-only switch is on"]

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

Have you ever watched a block captain miss a muffin line in a long pasted snack sheet?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**identify**</span> which comparison tests in **WHERE** keep only **BLOCK-A** rows on the snack grid.
- <span style="color:#D9660B">**apply**</span> **IN**, **BETWEEN**, **LIKE**, and **IS NULL** on **snack_name**, price, and **special_note**.
- <span style="color:#D9660B">**demonstrate**</span> **AND**, **OR**, **NOT**, and parentheses so two tests fire together without dropping columns.
- <span style="color:#D9660B">**determine**</span> one segment query for evening chai in **BLOCK-A** between ₹20 and ₹35.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> **WHERE**; comparison operators; **IN**; **BETWEEN**; **LIKE**; **IS NULL**; **AND**; **OR**; **NOT**.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Block captain Ravi scrolled all **120** pasted rows and sent samosas to **BLOCK-C** while hunting a **BLOCK-A** muffin.

Volunteer Priya counted big trays by eye and missed three lines with qty at least **4**.

Eight allergy cells in **special_note** stayed blank, yet nobody pulled them out before parents were called.

A **WHERE** clause means a row test after **FROM**: only matching lines reach the result grid.

You will run each filter in **SQLite** or **MySQL Workbench** on **campus_snack_orders**, not in Google Colab.

> <span style="color:#2F7DDE">**Think about it:**</span> What goes wrong when the desk shares the full sheet instead of one filtered query?

---

### <span style="color:#2F7DDE">The Snack Filter Desk Puzzle</span>

| Desk ask | Row pattern in the table |
|:--|:--|
| Only **BLOCK-A** tonight | **block_code** equals **BLOCK-A** |
| Prices from ₹20 through ₹35 | **unit_price_rupees** in a band |
| Notes with the word **allergy** | text pattern in **special_note** |
| Blank **special_note** cells | missing value in that column |

<span style="color:#D9660B">**What you want to happen:**</span>

- Stop scrolling unrelated blocks when one captain asks for **BLOCK-A** only.
- Spot big trays with one qty test instead of hand counts in chat.
- Surface eight blank notes before the kitchen dials parents.

Here is how it might start. You do not need to understand it yet.

```sql
SELECT order_id, snack_name, qty
FROM campus_snack_orders
WHERE block_code = 'BLOCK-A';
```

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - Why does **WHERE** run after **FROM** but before the grid is shown?
> - When would **IS NULL** matter more than comparing **special_note** to an empty string?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. The captain wants only **BLOCK-A** rows. Which clause applies the block test?**

Hint: Think about which keyword names the row filter, not the column list.

- A) **SELECT**
- B) **WHERE**
- C) **ORDER BY**
- D) **LIMIT**

**2. Eight orders have no **special_note**. Which operator finds those blank cells?**

Hint: Blank in SQL often means “no value stored,” not an empty text string.

- A) **LIKE '%'**
- B) **= ''**
- C) **IS NULL**
- D) **BETWEEN 0 AND 1**

**3. You need qty at least **4** and price at most **35**. How do you join both tests?**

Hint: Both tests must pass on the same row.

- A) **OR** between the two tests
- B) **AND** between the two tests
- C) Drop **WHERE** and sort instead
- D) Put the tests in **SELECT**

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**How do you name one snack segment with three tests in a single calm grid?**</span>
>
> Which test belongs in parentheses when **OR** and **AND** sit in the same query?