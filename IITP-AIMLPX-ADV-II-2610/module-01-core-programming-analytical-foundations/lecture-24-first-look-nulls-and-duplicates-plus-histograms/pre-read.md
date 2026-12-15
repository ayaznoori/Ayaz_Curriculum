## <span style="color:#2F7DDE">First Look: Nulls and Duplicates plus Histograms</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>First Look: Nulls, Duplicates, Histograms"]
  Q["<b>The Big Question</b><br/><i>What does one scan row mean before you sum pack minutes for a zone?</i>"]
  CV["<b>Course use case</b><br/>Clean Seller A SHOP-A parcel scans for the evening dispatch board"]
  RL["<b>Real-world example</b><br/>A sports app ignores duplicate GPS rows and shows the wrong kilometre total"]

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

Have you ever averaged a column without knowing whether one row meant one parcel or one week?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**State**</span> the grain: one row is one warehouse scan on the **Dunzo-style** board for **SHOP-A**.
- <span style="color:#D9660B">**Rank**</span> columns by missingness rate with `isna().mean()` on **122** raw rows.
- <span style="color:#D9660B">**Fill**</span> three blank `pack_minutes` cells with the column median **28**.
- <span style="color:#D9660B">**Drop**</span> **2** exact duplicate scans so **120** unique rows remain.
- <span style="color:#D9660B">**Build**</span> a histogram of pack minutes with a chosen bin count.
- <span style="color:#D9660B">**Describe**</span> right skew when mean **28.8** sits above median **28.0**.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Grain; Missingness rate; Median fill; Drop duplicates; Histogram bins; Skew from mean versus median.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Dispatch analyst **Meera** summed pack minutes while blank cells were treated as zero. Two copied rows made north zone look busiest on the **122**-row export.

You charted listing lines last session. Today you open the parcel scan log those charts depend on and ask what one row means before any aggregate.

> <span style="color:#2F7DDE">**Think about it:**</span> Would you trust a zone average computed on duplicate scans?

---

### <span style="color:#2F7DDE">Meera's scan board puzzle</span>

| Step | You want |
|:--|:--|
| 1 | Say out loud: one row = one scan event |
| 2 | See that `note` and `pack_minutes` each miss **2.5%** of cells |
| 3 | End with **120** rows, zero blank pack minutes, and a histogram you can describe |

<span style="color:#D9660B">**Wonder about this:**</span>

- Why is median fill safer than zero fill when a few very slow packs sit in the tail?
- How many rows vanish when `drop_duplicates()` runs with default settings?

---

### <span style="color:#2F7DDE">Before You Join</span>

Upload `data/seller_a_parcel_scans.csv` to Colab and read `scan_id`, `zone`, and `pack_minutes` aloud once before class.