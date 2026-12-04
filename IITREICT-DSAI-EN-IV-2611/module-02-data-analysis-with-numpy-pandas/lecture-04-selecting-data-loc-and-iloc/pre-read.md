## <span style="color:#2F7DDE">Selecting Data: loc and iloc</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Selecting Data: loc and iloc"]
  Q["<b>The Big Question</b><br/><i>How do you grab exact rows and columns without copying the whole table?</i>"]
  CV["<b>Course use case</b><br/>You slice 120 campus restaurants by area name and by row number"]
  RL["<b>Real-world example</b><br/>You pick three songs from a playlist by track number, not by title spelling"]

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

Have you ever wondered why jumping to row five in a spreadsheet feels different from searching a name?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**tell apart**</span> picking data by name label versus by row number, like list slices you already know.
- <span style="color:#D9660B">**pull**</span> one cell or a block with **loc** when you know the row and column labels.
- <span style="color:#D9660B">**grab**</span> rows and columns by position with **iloc** when you only know the index number.
- <span style="color:#D9660B">**keep**</span> rows that match a true-or-false condition.
- <span style="color:#D9660B">**build**</span> a small answer table for one business question on the campus food file.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Selection; loc; iloc; Indexing.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Riya prepares a Swiggy-style partner report for restaurants near campus. She needs only Hostel Lane entries with high votes, not all **120** rows.

**loc** means “pick by label.” **iloc** means “pick by integer position,” just like `my_list[0]` in Python.

You already loaded and inspected this table last session; today you narrow it on purpose.

> <span style="color:#2F7DDE">**Think about it:**</span> What breaks if you sort the sheet and still use old row numbers?

---

### <span style="color:#2F7DDE">Campus Food Slice Puzzle</span>

Same **120**-row file as last time: `campus_restaurants.csv`.

| Need | Example target |
|:--|:--|
| Row by name | Canteen A in Main Gate |
| Rows by area | all Hostel Lane |
| Row by number | first two rows, first three columns |
| High votes | votes at least 800 |

<span style="color:#D9660B">**What you want to happen:**</span>

- Read one area cell by restaurant name.
- Count Hostel Lane rows without scrolling manually.
- List Lake View places that accept online orders.

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - When is `df.loc[0]` the same as `df.iloc[0]`?
> - Why set the index to `restaurant_name` before some loc calls?

---

### <span style="color:#2F7DDE">Before the Live Session</span>

- Open **Google Colab** and upload `data/campus_restaurants.csv` from this folder.
- Remember list slicing: `names[1:3]` returns positions one and two.
- Skim how **describe** and **dtypes** helped you spot bad cells in the last lecture.