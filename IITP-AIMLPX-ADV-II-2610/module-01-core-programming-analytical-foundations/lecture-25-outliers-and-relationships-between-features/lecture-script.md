# <font color='#1d4ed8'>Lecture Script: Outliers and Relationships Between Features</font>

---

## <font color='blue'>Agenda</font>

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Name target and features | Identify the features and the target in a described dataset<br>Interpret a boxplot to locate extreme values in a variable | 30 |
| 2 | Scatter and correlation sign | Interpret a scatterplot to state the direction, form and strength of a relationship<br>Interpret the sign and strength of a correlation coefficient | 30 |
| 3 | Matrix and crosstab | Interpret a correlation matrix to shortlist candidate drivers of a target variable<br>Analyze a cross-tabulation of two categorical variables to identify an association | 30 |
| 4 | Compare zones | Compare a metric's distribution across two segments, naming where they diverge | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 1 on box whiskers; Topic 3 on reading only the target row in the matrix.

---

## <font color='blue'>Scenario</font>

**Before / after:** a **Delhivery-style** courier desk for Seller A **SHOP-A** — **120** parcel rows in **`data/seller_a_parcel_features.csv`** with `on_time` (target), `pack_minutes`, `delivery_hours`, and `zone`.

> <font color="red">**🎯 Instructor Note**</font> Delhivery is framing only. Upload `data/` in Colab. **Today** is **25 March 2026**.

---

## <font color='blue'>Problem Statement</font>

The intern trained a model using `parcel_id` as a feature and reported 99% accuracy. She ignored three extreme pack-minute values and claimed delivery hours did not relate to lateness because the correlation was weak.

> <font color='purple'>**Which columns are features versus target, where are outliers, and which relationships matter for on-time delivery?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Can `parcel_id` predict lateness on new parcels? **yes**, **no**." Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab**, **pandas**, **seaborn** plots. You ranked nulls and built histograms in **First Look: Nulls, Duplicates, Histograms** on scan rows; today the same parcel story adds targets, outliers, and correlations.

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | column lists, boxplot | Separate target from features |
| 2 | scatter, `corr` | Direction and strength |
| 3 | `corr`, `crosstab` | Shortlist drivers |
| 4 | `groupby` mean | Compare segments |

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

> <font color='purple'>**Which column is the outcome we want to predict?**</font>

### <font color='green'>Example: list features</font>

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

<p align="center"><img src="images/01_pack_minutes_boxplot.png" alt="Boxplot of pack minutes showing upper outliers" width="900"></p>

### <font color='green'>Extending it: count high pack-minute outliers</font>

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
- **B)** Wrong: ids are not outcomes.
- **C)** Wrong: shop code is constant.
- **D)** Wrong: zone is a feature, not the target.

---

## <font color='blue'>Topic 2: Scatter and Correlation Sign</font> `30 min`

> <font color='purple'>**Does longer packing link to longer delivery?**</font>

### <font color='green'>Example: correlation sign</font>

```python
r = df["pack_minutes"].corr(df["delivery_hours"])
print(round(r, 3), "negative" if r < 0 else "positive")
```

**Output**

```
0.017 positive
```

<p align="center"><img src="images/02_scatter_pack_delivery.png" alt="Scatter of pack minutes versus delivery hours" width="900"></p>

### <font color='purple'>Quiz 2</font>

**Question:** Correlation near zero means?

**Options:**
- A) Perfect negative link
- B) Categories match
- C) Weak linear link
- D) Data has no rows

**Correct Answer:** C

**Explanation:**
- **A)** Correct: r near 0 means weak linear relationship.
- **B)** Wrong: that would be r near -1.
- **C)** Wrong: categories use crosstabs.
- **D)** Wrong: rows exist.

---

## <font color='blue'>Topic 3: Matrix and Crosstab</font> `30 min`

> <font color='purple'>**Which numeric column tracks on_time most closely?**</font>

### <font color='green'>Example: target correlations</font>

```python
num = df[["pack_minutes", "delivery_hours", "on_time"]]
print(round(num.corr()["on_time"]["delivery_hours"], 3))
```

**Output**

```
-0.789
```

<p align="center"><img src="images/03_corr_heatmap.png" alt="Heatmap of correlations among pack minutes delivery hours and on time" width="900"></p>

### <font color='green'>Extending it: zone versus on_time crosstab</font>

```python
ct = pd.crosstab(df["zone"], df["on_time"], normalize="index")
print(ct.columns.tolist(), round(float(ct[1].max() - ct[1].min()), 3))
```

**Output**

```
[0, 1] 0.312
```

### <font color='purple'>Quiz 3</font>

**Question:** Negative corr(delivery_hours, on_time) implies?

**Options:**
- A) Zones are balanced
- B) Longer delivery links to lower on_time rate
- C) parcel_id is random
- D) No missing values

**Correct Answer:** B

**Explanation:**
- **A)** Correct: longer hours align with more late (`on_time` 0).
- **B)** Wrong: zone balance is separate.
- **C)** Wrong: unrelated to ids.
- **D)** Wrong: missing checks differ.

---

## <font color='blue'>Topic 4: Compare Zones</font> `20 min`

> <font color='purple'>**Which zone has the highest on-time rate?**</font>

### <font color='green'>Example: group means</font>

```python
seg = df.groupby("zone")["on_time"].mean().sort_values(ascending=False)
print(seg.index[0], round(float(seg.iloc[0]), 3))
```

**Output**

```
west 0.793
```

<p align="center"><img src="images/04_on_time_by_zone.png" alt="Bar chart of on time rate by zone" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** Why exclude `parcel_id` from features?

**Options:**
- A) It is always null
- B) It is the target
- C) pandas forbids ids
- D) It is a label, not a repeat signal

**Correct Answer:** D

**Explanation:**
- **A)** Correct: ids do not generalise to new parcels.
- **B)** Wrong: ids are present.
- **C)** Wrong: target is `on_time`.
- **D)** Wrong: pandas allows the column.

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='green'>**Therefore,**</font> keep `on_time` as target, drop ids, read box outliers, scan correlations, and compare zone on-time rates before modelling.

> <font color="red">**🎯 Instructor Note**</font> Poll answer: **no** — parcel_id cannot predict new parcels.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Identify the features and the target in a described dataset | Target `on_time`, three features |
| Interpret a boxplot to locate extreme values in a variable | Three pack-minute points above 80.5 |
| Interpret a scatterplot to state the direction, form and strength of a relationship | Weak positive pack vs delivery |
| Interpret the sign and strength of a correlation coefficient | delivery_hours negatively tracks on_time |
| Interpret a correlation matrix to shortlist candidate drivers of a target variable | delivery_hours strongest numeric driver |
| Analyze a cross-tabulation of two categorical variables to identify an association | Zone rows differ in on_time share |
| Compare a metric's distribution across two segments, naming where they diverge | West highest on-time mean |
| **Practical value** | Seller A stops training on parcel ids |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.