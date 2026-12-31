## <span style="color:#2F7DDE">Slicers and Spreadsheet Dashboards</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Slicers and Spreadsheet Dashboards"]
  Q["<b>The Big Question</b><br/><i>How do you build one screen where a click filters every chart and headline number?</i>"]
  CV["<b>Course use case</b><br/>Wire category slicers, pivot charts, and headline tiles on a Seller A Monday board"]
  RL["<b>Real-world example</b><br/>A housing block chart shows water use by tower until a filter hides every row"]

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

Have you ever clicked one filter and watched only half the charts change?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Wire**</span> a category slicer to every linked summary on the tab.
- <span style="color:#D9660B">**Link**</span> a chart so it moves when its summary refreshes.
- <span style="color:#D9660B">**Highlight**</span> order rows that meet a quantity rule.
- <span style="color:#D9660B">**Assemble**</span> a one-sheet board with headline totals on top.
- <span style="color:#D9660B">**Trace**</span> a divide-by-zero tile and a broken formula reference.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Slicer; Pivot chart; Conditional formatting (flag rows); KPI dashboard (key numbers on one sheet); Fixing #VALUE! #DIV/0! and circular references.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Kiran maintains the housing society water-use board.

Three towers share one screen with bars and headline numbers.

The secretary clicks Tower B on the filter strip.

One bar chart updates but another still shows all towers.

The average use tile shows a red error because no rows remain after the click.

A divide-by-zero error means the sheet divided by an empty count.

Kiran also painted the wrong column green when the rule was about liters used.

The same wiring fixes a Monday sales board with category clicks and top-row totals.

> <span style="color:#2F7DDE">**Think about it:**</span> If the filter hides every row, what happens to an average formula?

---

### <span style="color:#2F7DDE">The Water Board Puzzle</span>

The society sheet has five clues.

| Row clue | What you see |
|:--------:|:-------------|
| Filter strip | Buttons for Tower A, B, and C |
| Charts | Two bar charts on the same tab |
| Headline | Average liters and total orders on top |
| Table | Quantity column D, green paint on column E |
| Error | Average tile turns red when no rows match |

<span style="color:#D9660B">**What you want to happen:**</span>

- One click filters every linked summary the same way.
- Charts follow their summary after refresh.
- Headline tiles handle zero matching rows safely.

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - Why would Tower B on the strip still leave a chart showing all towers?
> - Why does highlighting column E miss the quantity rule on column D?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. The secretary clicks Tower B. What should every connected summary show?**

Hint: Only Tower B rows, not a mix of towers on one chart.

**2. The pivot summary refreshes but a bar chart stays frozen. What link might be missing?**

Hint: A chart should read from the same summary it belongs to.

**3. The average tile divides total liters by row count. What if the filter leaves zero rows?**

Hint: Dividing by zero triggers a sheet error unless a guard handles it.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**Does a category slicer filter every connected summary on the dashboard when wired correctly?**</span>
>
> What should the headline row do when the filter hides all rows?