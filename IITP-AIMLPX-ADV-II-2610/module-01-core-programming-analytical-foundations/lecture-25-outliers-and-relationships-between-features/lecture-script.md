# <font color='#1d4ed8'>Lecture Script: Outliers and Relationships Between Features</font>

---

## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Name target and features | Identify the features and the target in a described dataset<br>Interpret a boxplot to locate extreme values in a variable | 30 |
| 2 | Scatter and correlation sign | Interpret a scatterplot to state the direction, form and strength of a relationship<br>Interpret the sign and strength of a correlation coefficient | 30 |
| 3 | Matrix and crosstab | Interpret a correlation matrix to shortlist candidate drivers of a target variable<br>Analyze a cross-tabulation of two categorical variables to identify an association | 30 |
| 4 | Compare zones | Compare a metric's distribution across two segments, naming where they diverge | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 1 on box whiskers and excluding ids; Topic 3 on reading only the target row in the matrix.
> Treat **today** as **25 March 2026**. Upload `data/seller_a_parcel_features.csv` to **Google Colab**.

---

## <font color='blue'>Scenario</font>

**Before / after** at a **Delhivery-style** courier desk for Seller A **SHOP-A**.

| | Before cleaning mindset | After today's checklist |
|:--|:--|:--|
| Rows | **120** parcel feature rows in **`data/seller_a_parcel_features.csv`** | Same file, read with target versus features |
| Columns | `parcel_id`, `shop_code`, `zone`, `pack_minutes`, `delivery_hours`, `on_time` | `on_time` is the target; ids are not features |
| Risk | Train on `parcel_id` and ignore outliers | Boxplot flags **3** high pack-minute points |

> <font color="red">**🎯 Instructor Note**</font> Delhivery is framing only; parcel rows are invented for teaching.

---

## <font color='blue'>Problem Statement</font>

Intern **Ananya** trained a lateness model using `parcel_id` as a feature and reported **99%** accuracy on the same file. She ignored **three** extreme pack-minute values and told leadership that `delivery_hours` did not relate to lateness because the pack-minute correlation was near zero.

> <font color='purple'>**Which columns are features versus target, where are outliers, and which relationships matter for on-time delivery?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Can `parcel_id` predict lateness on parcels the model has never seen? **yes**, **no**." Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

Runs in **Google Colab** with **pandas** and **seaborn** plots. You ranked nulls, filled pack minutes, and histogrammed scans in **First Look: Nulls, Duplicates, Histograms**; today the same parcel story adds a target column, boxplot outliers, correlations, and zone comparisons.

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | column lists, boxplot | Separate `on_time` target from features |
| 2 | scatter, `.corr` | Direction and strength of numeric pairs |
| 3 | `.corr` matrix, `crosstab` | Shortlist drivers; zone versus on_time |
| 4 | `groupby` mean | Compare on-time rate by zone |

---

## <font color='blue'>How: Walking Through Parcel Features</font>

```mermaid
flowchart LR
    A["Topic 1<br>Target vs<br>features"] --> B["Topic 2<br>Scatter<br>and r"]
    B --> C["Topic 3<br>Matrix and<br>crosstab"]
    C --> D["Topic 4<br>Zone<br>compare"]
    D --> E["Closing<br>Model-ready<br>columns"]
    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Name Target and Features</font> `30 min`

> <font color='purple'>**Which column is the outcome Seller A wants to predict?**</font>

Lateness modelling needs one **target** column the model should predict and separate **features** that might explain it. Row labels such as **parcel_id** and **shop_code** are not repeating signals for new parcels, so they stay off the feature list.

### <font color='green'>Example: list features</font>

> <font color='purple'>**How many feature columns remain after you drop ids and the target?**</font>

The list comprehension keeps every column except ids and **on_time**; `len(features)` counts how many inputs remain.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect target `on_time`, **3** features, first feature name `zone`.

```python
import pandas as pd
df = pd.read_csv("data/seller_a_parcel_features.csv")
target = "on_time"
features = [c for c in df.columns if c not in ("parcel_id", "shop_code", target)]
print(target, len(features), features[0])
```

**Output**

```
on_time 3 zone
```

#### <font color='#c2410c'>Code Explanation</font>

- Line 3 fixes the target name `on_time` (1 = on time, 0 = late).
- Line 4 removes label columns and keeps measurements and categories as features.

> <font color='green'>**Result**</font> Modelling should use `zone`, `pack_minutes`, and `delivery_hours`, not `parcel_id`.

<p align="center"><img src="images/01_pack_minutes_boxplot.png" alt="Boxplot of pack minutes showing upper outliers" width="900"></p>

### <font color='green'>Extending it: count high pack-minute outliers</font>

> <font color='purple'>**How many points sit above the usual box whisker rule?**</font>

```python
q1, q3 = df["pack_minutes"].quantile([0.25, 0.75])
iqr = q3 - q1
hi = q3 + 1.5 * iqr
print(int((df["pack_minutes"] > hi).sum()), round(float(hi), 1))
```

**Output**

```
3 80.5
```

> <font color='green'>**Result**</font> Three parcels exceed **80.5** minutes and deserve a closer read before averaging.

### <font color='purple'>Quiz 1</font>

**Question:** Which column is the target for lateness?

**Options:**
- A) on_time
- B) parcel_id
- C) shop_code
- D) zone only

**Correct Answer:** A

**Explanation:**
- **A)** Correct: `on_time` is the outcome flag.
- **B)** Wrong: ids label rows; they are not outcomes.
- **C)** Wrong: shop code is constant on this extract.
- **D)** Wrong: zone is a feature, not the target.

---

## <font color='blue'>Topic 2: Scatter and Correlation Sign</font> `30 min`

> <font color='purple'>**Does longer packing link to longer delivery hours on these parcels?**</font>

Ananya suspects slow packing might mean slow delivery. A **scatter** plots one dot per parcel, and **Pearson r** between **pack_minutes** and **delivery_hours** states whether the cloud tilts up, down, or stays flat.

### <font color='green'>Example: correlation sign</font>

> <font color='purple'>**What is the correlation between pack minutes and delivery hours?**</font>

`.corr` on the two numeric columns returns **r**; the printed word **positive** or **negative** follows the sign of that number.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect r near **0.017** (weak positive).

```python
r = df["pack_minutes"].corr(df["delivery_hours"])
print(round(r, 3), "negative" if r < 0 else "positive")
```

**Output**

```
0.017 positive
```

#### <font color='#c2410c'>Code Explanation</font>

- Line 1 measures linear association between two numeric features.
- Near-zero r matches a wide scatter cloud rather than a tight slope.

> <font color='green'>**Result**</font> Packing time alone does not strongly predict delivery hours on this sample.

<p align="center"><img src="images/02_scatter_pack_delivery.png" alt="Scatter of pack minutes versus delivery hours" width="900"></p>

### <font color='green'>Extending it: read strength in words</font>

> <font color='purple'>**Is the link weak or strong when |r| is below 0.1?**</font>

```python
print("weak" if abs(r) < 0.1 else "moderate")
```

**Output**

```
weak
```

> <font color='green'>**Result**</font> Ananya was half-right about pack versus delivery, but she still must check each feature against the target.

### <font color='purple'>Quiz 2</font>

**Question:** Correlation near zero means?

**Options:**
- A) Perfect negative link
- B) Categories always match
- C) Weak linear link between the two numerics
- D) The DataFrame has zero rows

**Correct Answer:** C

**Explanation:**
- **A)** Wrong: strong negative links show r near -1.
- **B)** Wrong: categories use crosstabs, not Pearson r.
- **C)** Correct: r near 0 means weak linear relationship.
- **D)** Wrong: rows exist in `df`.

---

## <font color='blue'>Topic 3: Matrix and Crosstab</font> `30 min`

> <font color='purple'>**Which numeric column tracks `on_time` most closely?**</font>

A **correlation matrix** compares every numeric column to every other, including **on_time**. Read the target row to see which feature moves most with on-time flags before you trust scatter hunches alone.

### <font color='green'>Example: target correlations</font>

> <font color='purple'>**What is corr(delivery_hours, on_time)?**</font>

`num.corr()["on_time"]["delivery_hours"]` pulls the target column's link to delivery hours from the matrix.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect about **-0.789** (strong negative).

```python
num = df[["pack_minutes", "delivery_hours", "on_time"]]
print(round(num.corr()["on_time"]["delivery_hours"], 3))
```

**Output**

```
-0.789
```

#### <font color='#c2410c'>Code Explanation</font>

- Line 1 keeps numeric columns only for the matrix.
- Line 2 reads the target row's link to `delivery_hours`.

> <font color='green'>**Result**</font> Longer delivery hours align with lower on-time flags, so hours belong on the shortlist.

<p align="center"><img src="images/03_corr_heatmap.png" alt="Heatmap of correlations among pack minutes delivery hours and on time" width="900"></p>

### <font color='green'>Extending it: zone versus on_time crosstab</font>

> <font color='purple'>**How much does on-time share differ across zones?**</font>

```python
ct = pd.crosstab(df["zone"], df["on_time"], normalize="index")
print(ct.columns.tolist(), round(float(ct[1].max() - ct[1].min()), 3))
```

**Output**

```
[0, 1] 0.312
```

> <font color='green'>**Result**</font> On-time rate swings by **0.312** between zones, so zone is associated with outcomes.

### <font color='purple'>Quiz 3</font>

**Question:** Negative corr(delivery_hours, on_time) implies?

**Options:**
- A) Every zone has identical on-time rates
- B) Longer delivery hours align with lower on_time values
- C) parcel_id is random noise only
- D) pack_minutes has no missing values

**Correct Answer:** B

**Explanation:**
- **A)** Wrong: zone balance is a separate check.
- **B)** Correct: as hours rise, on_time tends toward 0 (late).
- **C)** Wrong: unrelated to id columns.
- **D)** Wrong: missing checks use `isna`, not correlation.

---

## <font color='blue'>Topic 4: Compare Zones</font> `20 min`

> <font color='purple'>**Which zone has the highest mean on-time rate?**</font>

**on_time** is 1 or 0, so the mean within each **zone** is the on-time share for that segment. Grouping and sorting shows which city band leads and where coaching might help first.

### <font color='green'>Example: group means</font>

> <font color='purple'>**Which zone tops the list and what is its mean on_time?**</font>

`groupby("zone")["on_time"].mean()` averages the flag per zone; sorting descending puts the highest share in `seg.index[0]`.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **west** near **0.793**.

```python
seg = df.groupby("zone")["on_time"].mean().sort_values(ascending=False)
print(seg.index[0], round(float(seg.iloc[0]), 3))
```

**Output**

```
west 0.793
```

#### <font color='#c2410c'>Code Explanation</font>

- Line 1 averages the binary target within each zone.
- Sorting descending shows which segment delivers on time most often.

> <font color='green'>**Result**</font> West leads before Seller A allocates coaching or routing fixes.

<p align="center"><img src="images/04_on_time_by_zone.png" alt="Bar chart of on time rate by zone" width="900"></p>

### <font color='green'>Extending it: name where zones diverge</font>

> <font color='purple'>**How far is the lowest zone mean below west?**</font>

```python
print(round(float(seg.iloc[0] - seg.iloc[-1]), 3))
```

**Output**

```
0.312
```

> <font color='green'>**Result**</font> The gap matches the crosstab swing, so segment comparison and crosstab tell the same story.

### <font color='purple'>Quiz 4</font>

**Question:** Why exclude `parcel_id` from features?

**Options:**
- A) It is always null on every row
- B) It is the target column
- C) pandas forbids id columns by default
- D) It is a row label, not a repeating signal for new parcels

**Correct Answer:** D

**Explanation:**
- **A)** Wrong: ids are present and unique.
- **B)** Wrong: the target is `on_time`.
- **C)** Wrong: pandas allows the column; modelling judgment excludes it.
- **D)** Correct: ids do not generalise to unseen parcels.

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Can Ananya brief leadership with defensible drivers instead of parcel ids?**</font>

Yes. Keep `on_time` as target, drop ids, read **3** box outliers, treat pack versus delivery as weak, highlight `delivery_hours` in the matrix, and compare zone means before any model training.

> <font color="red">**🎯 Instructor Note**</font> Poll answer: **no** — `parcel_id` cannot predict new parcels.

### <font color='green'>Outcome</font>

| | Ananya's first deck | After features and relationships |
|:--|:-:|:-:|
| Feature set | `parcel_id` included | Three real features only |
| Driver story | Ignored delivery hours | **-0.789** target correlation |
| Segments | Zones mentioned once | West **0.793** on-time mean |

> <font color='green'>**Therefore,**</font> Seller A should separate target from features, flag pack-minute outliers above **80.5**, read correlation sign and strength, shortlist `delivery_hours`, cross-tab zone against `on_time`, and compare zone means before classical ML sessions.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Identify the features and the target in a described dataset | Target `on_time`; features `zone`, `pack_minutes`, `delivery_hours`. |
| Interpret a boxplot to locate extreme values in a variable | **3** pack-minute points above **80.5** minutes. |
| Interpret a scatterplot to state the direction, form and strength of a relationship | Pack versus delivery cloud with weak positive direction. |
| Interpret the sign and strength of a correlation coefficient | r = **0.017** weak between pack and delivery hours. |
| Interpret a correlation matrix to shortlist candidate drivers of a target variable | `delivery_hours` at **-0.789** with `on_time`. |
| Analyze a cross-tabulation of two categorical variables to identify an association | Zone rows differ by **0.312** in on-time share. |
| Compare a metric's distribution across two segments, naming where they diverge | West mean on_time **0.793** leads zones. |
| **Practical value** | SHOP-A stops training on parcel ids and cites delivery hours before the courier desk signs off. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.