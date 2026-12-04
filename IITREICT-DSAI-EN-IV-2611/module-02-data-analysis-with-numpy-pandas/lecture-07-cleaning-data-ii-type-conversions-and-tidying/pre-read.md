## <span style="color:#2F7DDE">Cleaning Data II: Type Conversions and Tidying</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Cleaning Data II: Type Conversions and Tidying"]
  Q["<b>The Big Question</b><br/><i>Why does a sheet fail when numbers look fine to your eyes?</i>"]
  CV["<b>Course use case</b><br/>You fix 120 messy campus rows: costs as text, areas spelled five ways"]
  RL["<b>Real-world example</b><br/>You fix friend names in a group chat list before making a birthday plan"]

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

Have you ever wondered why `1200` and `1,200` do not add up in a spreadsheet?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**read**</span> which columns are still text after a csv load.
- <span style="color:#D9660B">**strip**</span> currency symbols and commas before turning costs into numbers.
- <span style="color:#D9660B">**map**</span> area spellings to one campus label each.
- <span style="color:#D9660B">**rename**</span> columns so they match the partner upload template.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Type Conversions; Tidy Data; Messy Text Fields; Inconsistent Categories.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Priya sends listings to a Magicpin-style desk. Missing-value cleaning is done, but costs still arrive as words. Areas show up in mixed case. Column names do not match the form.

A <span style="color:#D9660B">**tidy table**</span> means each column has one meaning, one type, and consistent labels.

This continues the campus restaurant thread on `campus_restaurants_messy.csv`.

> <span style="color:#2F7DDE">**Think about it:**</span> Can you average a column that still says `Rs 508`?

---

### <span style="color:#2F7DDE">Messy Export Puzzle</span>

| Field | Messy example | Risk |
|:--|:--|:--|
| CostForTwo | `Rs 331`, `1,200/-` | Sums fail |
| area | `hostel lane` vs `Hostel Lane` | Double-count areas |
| online_order | `Y`, ` yes ` | Filters miss rows |

<span style="color:#D9660B">**What you want to happen:**</span>

- Parse costs to numbers with clear rules for bad text.
- Lowercase, trim, and map areas to five campus zones.
- Rename `Name` to `restaurant_name` for the template.
- Turn Y/N flags into Yes and No.

> <span style="color:#D9660B">**Wonder about this:**</span> Why map areas after stripping spaces instead of before?