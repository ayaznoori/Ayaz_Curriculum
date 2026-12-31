## <span style="color:#2F7DDE">Pivot Tables and Analysis</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Pivot Tables and Analysis"]
  Q["<b>The Big Question</b><br/><i>When do you roll many rows into category totals instead of copying one row formula?</i>"]
  CV["<b>Course use case</b><br/>Sum kurta and tee quantities on 120 Seller A orders then refresh after 20 new rows"]
  RL["<b>Real-world example</b><br/>A fair booth counts wristband sales by color without reading every stub"]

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

Have you ever needed category totals when the sheet has hundreds of detail lines?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Summarize**</span> quantity by category from many order rows.
- <span style="color:#D9660B">**Express**</span> each category share as a percent of the grand total.
- <span style="color:#D9660B">**Group**</span> daily dates into month buckets in the summary.
- <span style="color:#D9660B">**Refresh**</span> the summary after new rows are pasted below row 120.
- <span style="color:#D9660B">**Choose**</span> between a row lookup and a summary grid.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Build a pivot table; Percent of total; Group by date or number; Pivot refresh and source range; Lookup or pivot.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Sana runs the school fair wristband stall.

Her sheet lists 120 sales lines with color and quantity.

The teacher asks how many blue versus red bands sold.

Copying one price formula down each line answers one row at a time.

A <span style="color:#D9660B">**pivot table**</span> means a summary grid that adds quantity by category name.

Sana pasted 20 new lines after lunch.

The morning board still showed old totals until someone updated the range.

The same pattern fits a home-goods order desk with kurta and tee categories.

> <span style="color:#2F7DDE">**Think about it:**</span> If twenty new rows sit below the table, should the board still show yesterday's totals?

---

### <span style="color:#2F7DDE">The Fair Wristband Puzzle</span>

The stall sheet has five clues.

| Row clue | What you see |
|:--------:|:-------------|
| Lines | 120 sales with color and quantity |
| Ask | Total quantity for blue and for red |
| Share | What percent of all bands is blue |
| Dates | Sales by day, report needs by month |
| Paste | 20 new lines added under row 120 |

<span style="color:#D9660B">**What you want to happen:**</span>

- Show one total per color without 120 hand sums.
- Show shares that add to about 100 percent.
- Include the 20 new lines in the board.

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - Does the teacher need one price on row 5 or totals by color?
> - Why might percent shares sum to 101 percent when one line sits outside the board?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. The teacher wants totals by wristband color. Is that one row or many rows?**

Hint: Many detail lines roll up to a few category numbers.

**2. Blue sold 30 bands and all colors sold 120. What kind of number is 30 out of 120?**

Hint: A share often reads as a percent of the whole.

**3. Twenty new lines sit below row 120. What might the board still show?**

Hint: A summary can lag until its source range and refresh catch up.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**After new rows are pasted below the table, must you refresh the pivot?**</span>
>
> When is a lookup on one row the better tool than a pivot?