## <span style="color:#2F7DDE">Outliers and Relationships Between Features</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Features, Outliers and Relationships"]
  Q["<b>The Big Question</b><br/><i>Which columns should a lateness model use besides parcel_id?</i>"]
  CV["<b>Course use case</b><br/>Read Seller A parcel features before classical ML on SHOP-A"]
  RL["<b>Real-world example</b><br/>A cricket app plots run rate versus overs to see whether the chase is realistic"]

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

Have you ever seen **99%** accuracy and still not trusted the model?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Separate**</span> target `on_time` from three features on **120** **Delhivery-style** parcel rows.
- <span style="color:#D9660B">**Locate**</span> **3** pack-minute outliers above the **80.5** minute whisker cut-off on a boxplot.
- <span style="color:#D9660B">**Read**</span> a scatterplot and say pack minutes versus delivery hours is a weak positive link (r about **0.017**).
- <span style="color:#D9660B">**Shortlist**</span> `delivery_hours` with correlation **-0.789** to `on_time` from a matrix.
- <span style="color:#D9660B">**Compare**</span> zones with a crosstab and see on-time share swing by **0.312**.
- <span style="color:#D9660B">**Name**</span> west as the highest on-time zone mean near **0.793**.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Target versus features; Boxplot outliers; Scatter direction; Correlation sign; Matrix drivers; Crosstab association; Segment comparison.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Intern **Ananya** once fed `parcel_id` into a lateness model and ignored three extreme pack-minute values. Leadership almost approved the slide because accuracy looked perfect on the same file.

You cleaned scans in **First Look: Nulls, Duplicates, Histograms**. Today you ask which relationships deserve a model and which columns are only row labels.

> <span style="color:#2F7DDE">**Think about it:**</span> Can a parcel id you have never seen before help predict lateness?

---

### <span style="color:#2F7DDE">Before and after the courier desk</span>

| Before | After today's checklist |
|:--|:--|
| Features include `parcel_id` | Features are `zone`, `pack_minutes`, `delivery_hours` only |
| Outliers ignored | **3** high pack-minute points flagged |
| Delivery hours dismissed | **-0.789** correlation with `on_time` on the matrix |

<span style="color:#D9660B">**Wonder about this:**</span>

- Why does negative correlation between delivery hours and on-time flags make business sense?
- Which zone should operations coach first if west already leads on mean on_time?

---

### <span style="color:#2F7DDE">Before You Join</span>

Upload `data/seller_a_parcel_features.csv` to Colab and note which column is binary `on_time` before the live session.