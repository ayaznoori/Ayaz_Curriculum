## <span style="color:#2F7DDE">Aggregating and Combining: groupby, merge, and reshape</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Aggregating and Combining: groupby, merge, and reshape"]
  Q["<b>The Big Question</b><br/><i>How do you turn 120 order lines into one clear story per campus block?</i>"]
  CV["<b>Course use case</b><br/>You sum units by block, attach rush notes, then pivot and melt ratings on 120 rows"]
  RL["<b>Real-world example</b><br/>You stack lunch boxes by hostel wing before the weekly mess bill"]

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

Have you ever wondered how two spreadsheets become one without copy-pasting every cell?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**total**</span> units sold per campus block with groupby.
- <span style="color:#D9660B">**attach**</span> rush notes from a second file when the block name matches.
- <span style="color:#D9660B">**spread**</span> mean ratings into a block-by-category grid with pivot_table.
- <span style="color:#D9660B">**unfold**</span> that grid into one row per block and category for a simple chart.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> groupby; merge; reshape; Combining DataFrames.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

You already filter rows, sort tables, and clean messy columns. A campus quick-grocery desk still needs rollups: which block ordered the most units, what the rush note says for that block, and how ratings look across product categories.

**groupby** means split rows into groups, then compute one number per group.

**merge** lines up two tables when a shared column matches—the same idea as the SQL joins you practised earlier.

---

### <span style="color:#2F7DDE">Block Order Puzzle</span>

Files invented for teaching: `campus_quick_orders.csv` (**120** lines) and `campus_block_notes.csv` (five blocks).

| Task | Goal |
|:--|:--|
| groupby | Which block has the highest unit sum? |
| merge | Attach rush notes and locker counts |
| pivot_table | Mean rating for each block and category |
| melt | Long table for a bar chart |

> <span style="color:#2F7DDE">**Think about it:**</span> Why match on block name instead of order line id?

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - When is a wide pivot easier to read than a long melted table?
> - What happens to a row if the block name is missing from the notes file?

---

### <span style="color:#2F7DDE">Think It Through</span>

A mentor exports order lines and a separate block sheet. She wants one slide that says **Hostel Quad** sold the most units and shows **Late-night peak** beside it.

She could scroll and add in a calculator. Or she could let the notebook group, merge, and reshape once—and reuse the steps next week.

> <span style="color:#D9660B">**Wonder about this:**</span> Which step must come first: grouping units or merging notes?

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**When two tables share a block name column, how do you roll up units, attach notes, pivot ratings, and melt back for a category report—without breaking row counts?**</span>

Bring that question to class. The live notebook will answer it with real outputs you can check.