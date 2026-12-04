## <span style="color:#2F7DDE">Aggregating and Combining: groupby, merge, and reshape</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Aggregating and Combining: groupby, merge, and reshape"]
  Q["<b>The Big Question</b><br/><i>How do you turn many restaurant rows into one slide per campus zone?</i>"]
  CV["<b>Course use case</b><br/>You sum votes by area, attach notes, pivot cuisines on 114 clean rows"]
  RL["<b>Real-world example</b><br/>You total class test marks by section before the notice board"]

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

Have you ever wondered how analysts attach extra notes without copy-pasting every row?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**sum**</span> votes per campus area with groupby.
- <span style="color:#D9660B">**merge**</span> restaurant rows with area notes on a shared key.
- <span style="color:#D9660B">**pivot**</span> mean ratings into an area-by-cuisine grid.
- <span style="color:#D9660B">**melt**</span> that grid back for simple charts.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> groupby; merge; pivot_table; Reshaping.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

After cleaning and tidying, the campus restaurant sheet is trustworthy. A Zepto-style insights desk still needs rollups: total votes per zone, footfall notes from another file, and a cuisine heatmap.

**groupby** means split rows into groups, then compute one number per group.

**merge** lines up two tables when a column such as area matches—like joins you will see in SQL soon.

---

### <span style="color:#2F7DDE">Campus Report Puzzle</span>

Files: `campus_restaurants.csv` (**114** rows) and `campus_area_notes.csv` (five areas).

| Task | Goal |
|:--|:--|
| groupby | Which area has the highest vote sum? |
| merge | Attach parking and footfall notes |
| pivot_table | Mean rating for each area and cuisine pair |
| melt | Long table for a bar chart |

> <span style="color:#2F7DDE">**Think about it:**</span> Why merge on area instead of restaurant name?

> <span style="color:#D9660B">**Wonder about this:**</span> When is a wide pivot easier to read than a long melted table?