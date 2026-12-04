# <font color='#1d4ed8'>Lecture Script: Multiple Linear Regression</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Fit several inputs | Extend regression to many features and interpret coefficients | 30 |
| 2 | Spot collinearity | Spot when two features are strongly correlated and why that muddies interpretation (multicollinearity) | 32 |
| 3 | Simple versus multi | Compare simple and multiple regression on the same problem | 28 |
| 4 | Choose columns | Select features with judgement, not exhaustive search | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 1 prints three business slopes; Topic 2 dwells on the **0.983** train correlation and the negative volume slope; Topic 4 is a short judgement call, not an automated search.

---

## <font color='blue'>Scenario</font>

| | **Before** | **After** |
|:--|:--|:--|
| **Desk** | **Nykaa-style** campus beauty pack lane | Same **120** invented rows in `data/nykaa_pack_minutes.csv` |
| **Model** | One slope on **distance_km** only | Three inputs: **distance_km**, **item_count**, **gift_wrap_flag** |
| **Test check** | Test **R²** stuck near **0.488** | Test **R²** near **0.954** after dropping the duplicate size column |

> <font color="red">**🎯 Instructor Note**</font> Nykaa is only the setting; packs are invented for teaching. Upload `data/` in **Google Colab**. Fixed run date **4 December 2026**. Train slice is the first **72** rows, matching the simple regression session.

---

## <font color='blue'>Problem Statement</font>

After you fitted one slope on distance last session, pack lead Tara added **item_count** and **gift_wrap_flag**, then also kept **units_volume_cm3** because it looked “more precise.” Ops trusted her negative volume slope and cut carton checks; long gift-wrap queues grew because the multi-feature story no longer made sense.

> <font color='purple'>**How do you extend the line to several inputs, read each slope in minutes, spot two size columns that move together, compare one-feature versus multi-feature fits, and drop duplicates with judgement?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "When **item_count** and **units_volume_cm3** correlate above **0.98** on train, should you keep **both**, **drop one**, or **fit on test**?" Options: **keep both**, **drop one**, **fit on test**. Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab**, **pandas**, **scikit-learn** `LinearRegression`, and **`data/nykaa_pack_minutes.csv`** (**120** rows). You already split train and test and fitted a **simple** line on one feature; today you stack numeric columns and read every slope.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | `LinearRegression`, `coef_` | Stack inputs; read slopes |
| 2 | `corr` | Flag columns that move together |
| 3 | `r2_score` | Compare one vs many inputs on test |
| 4 | column choice | Drop redundant size before fitting |

---

## <font color='blue'>How: Walking Through the Pack Lane</font>

```mermaid
flowchart LR
    A["Topic 1<br>Many slopes"] --> B["Topic 2<br>Collinearity"]
    B --> C["Topic 3<br>Simple vs multi"]
    C --> D["Topic 4<br>Judgement"]
    D --> E["Closing<br>Fair story"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Fit Several Inputs</font> `30 min`

> <font color='purple'>**You fitted distance alone last session. How does the same target accept distance, item count, and gift-wrap on train rows only?**</font>

### <font color='green'>Example: load the pack table</font>

> <font color='purple'>**How many rows and columns are in the export?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **120** rows and **6** columns including the target.

```python
import pandas as pd
df = pd.read_csv("data/nykaa_pack_minutes.csv")
print(df.shape[0], len(df.columns))
```

**Output**

```
120 6
```

#### <font color='#c2410c'>Code Explanation</font>

- `read_csv` loads the invented Nykaa-style export.
- `shape[0]` counts packs; `len(columns)` counts fields.

> <font color='green'>**Result**</font> The desk works on **120** labelled packs with six fields each.

### <font color='green'>Extending it: fit three inputs</font>

> <font color='purple'>**What slopes and intercept print on the first **72** train rows?**</font>

$$\boxed{\hat{y} = b_0 + b_1 x_1 + b_2 x_2 + b_3 x_3}$$

```python
import pandas as pd
from sklearn.linear_model import LinearRegression
df = pd.read_csv("data/nykaa_pack_minutes.csv")
tr = df.iloc[:72]
feats = ["distance_km", "item_count", "gift_wrap_flag"]
m = LinearRegression().fit(tr[feats], tr["pack_minutes"])
print(round(m.coef_[0], 3), round(m.coef_[1], 3),
      round(m.coef_[2], 3), round(m.intercept_, 3))
```

**Output**

```
1.177 0.844 2.443 4.005
```

#### <font color='#c2410c'>Code Explanation</font>

- `LinearRegression` still minimises squared error, now over three columns.
- `coef_[0]` is minutes per extra kilometre; `coef_[1]` is minutes per extra item; `coef_[2]` is minutes when gift-wrap is **1**.

> <font color='green'>**Result**</font> Each input gets its own slope beside a shared intercept near **4** minutes.

<p align="center"><img src="images/01_distance_pack_scatter.png" alt="Scatter of distance_km versus pack_minutes for train and test Nykaa-style packs" width="900"></p>

### <font color='green'>Extending it: business wording</font>

> <font color='purple'>**How many minutes does one more kilometre or one more item add?**</font>

```python
import pandas as pd
from sklearn.linear_model import LinearRegression
df = pd.read_csv("data/nykaa_pack_minutes.csv")
tr = df.iloc[:72]
m = LinearRegression().fit(tr[["distance_km", "item_count", "gift_wrap_flag"]], tr["pack_minutes"])
print(round(float(m.coef_[0]), 3), round(float(m.coef_[1]), 3))
```

**Output**

```
1.177 0.844
```

> <font color='green'>**Result**</font> Ops can quote about **1.18** minutes per km and **0.84** minutes per item while gift-wrap stays in the third slope.

<p align="center"><img src="images/05_gift_wrap_mean_bar.png" alt="Bar chart of mean pack_minutes by gift_wrap_flag on train rows" width="900"></p>

### <font color='purple'>Quiz 1</font>

**Question:** In a three-input model, `coef_[1]` reads as?

**Options:**
- A) Minutes when every input is zero
- B) Minutes added when the second input rises by one unit
- C) The row index of the test slice
- D) The CSV file name

**Correct Answer:** B

**Explanation:**
- **A)** That role belongs to the intercept.
- **B)** Each coefficient is a per-unit shift for its column.
- **C)** Row indices are not slopes.
- **D)** File names are metadata, not slopes.

---

## <font color='blue'>Topic 2: Spot Collinearity</font> `32 min`

> <font color='purple'>**Two size columns grew together on every big basket. How correlated are they on train?**</font>

### <font color='green'>Example: correlation check</font>

> <font color='purple'>**What Pearson correlation prints between item count and units volume?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect a correlation above **0.95**, near **0.983**.

```python
import pandas as pd
df = pd.read_csv("data/nykaa_pack_minutes.csv")
tr = df.iloc[:72]
print(round(tr["item_count"].corr(tr["units_volume_cm3"]), 3))
```

**Output**

```
0.983
```

#### <font color='#c2410c'>Code Explanation</font>

- `corr` measures linear co-movement on the train slice.
- Values near **1** mean the two columns repeat the same story.

> <font color='green'>**Result**</font> **Multicollinearity** is likely: item count and volume rarely disagree on train.

<p align="center"><img src="images/02_item_volume_corr_bar.png" alt="Bar chart showing train correlation 0.983 between item_count and units_volume_cm3" width="900"></p>

### <font color='green'>Extending it: fit both size columns</font>

> <font color='purple'>**What slopes print when volume joins item count in the same fit?**</font>

```python
import pandas as pd
from sklearn.linear_model import LinearRegression
df = pd.read_csv("data/nykaa_pack_minutes.csv")
tr = df.iloc[:72]
cols = ["distance_km", "item_count", "units_volume_cm3"]
m = LinearRegression().fit(tr[cols], tr["pack_minutes"])
print(round(m.coef_[0], 3), round(m.coef_[1], 3), round(m.coef_[2], 3))
```

**Output**

```
1.075 1.067 -0.005
```

#### <font color='#c2410c'>Code Explanation</font>

- Least squares still returns numbers, but shared signal is split oddly.
- A tiny negative volume slope beside a large item slope is a warning sign, not a carton policy.

> <font color='green'>**Result**</font> Coefficients are hard to read when two columns duplicate basket size.

<p align="center"><img src="images/03_coef_compare_bars.png" alt="Grouped bar chart comparing coefficients with and without units_volume_cm3 in the fit" width="900"></p>

### <font color='purple'>Quiz 2</font>

**Question:** High correlation between two inputs most often makes slopes?

**Options:**
- A) Easier to explain in ops meetings
- B) Fixed automatically by R-squared
- C) Unstable or misleading when read one at a time
- D) Illegal for LinearRegression

**Correct Answer:** C

**Explanation:**
- **A)** Shared signal blurs each slope’s story.
- **B)** R-squared can look fine while slopes swap signs.
- **C)** Multicollinearity muddies per-column meaning.
- **D)** The solver still runs; interpretation breaks.

---

## <font color='blue'>Topic 3: Simple Versus Multi</font> `28 min`

> <font color='purple'>**Does one distance slope explain test packs as well as the three-input line?**</font>

### <font color='green'>Example: test R-squared</font>

> <font color='purple'>**What test R² prints for simple distance versus the three-feature model?**</font>

```python
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score
df = pd.read_csv("data/nykaa_pack_minutes.csv")
tr, te = df.iloc[:72], df.iloc[72:]
feats = ["distance_km", "item_count", "gift_wrap_flag"]
ms = LinearRegression().fit(tr[["distance_km"]], tr["pack_minutes"])
mm = LinearRegression().fit(tr[feats], tr["pack_minutes"])
print(round(r2_score(te["pack_minutes"], ms.predict(te[["distance_km"]])), 3),
      round(r2_score(te["pack_minutes"], mm.predict(te[feats])), 3))
```

**Output**

```
0.488 0.954
```

#### <font color='#c2410c'>Code Explanation</font>

- Both models fit on train only; scores use the held-out **48** test rows.
- Higher test **R²** means the multi-feature line tracks pack minutes tighter on fresh packs.

> <font color='green'>**Result**</font> Distance alone misses item and gift-wrap signal; the three-input line wins on the same test slice.

<p align="center"><img src="images/04_simple_vs_multi_r2.png" alt="Bar chart of test R-squared 0.488 for simple distance model versus 0.954 for multi-feature model" width="900"></p>

### <font color='purple'>Quiz 3</font>

**Question:** You compare simple and multi models fairly when both?

**Options:**
- A) Fit on the same train rows and score the same held-out packs
- B) Fit on test rows for the multi model only
- C) Add every CSV column without reading names
- D) Shuffle labels before fitting

**Correct Answer:** A

**Explanation:**
- **A)** Same split keeps the comparison honest.
- **B)** Test rows must never train the model.
- **C)** Blind column dumps hide collinearity traps.
- **D)** Shuffled labels destroy the target.

---

## <font color='blue'>Topic 4: Choose Columns</font> `20 min`

> <font color='purple'>**After seeing collinearity, which three columns should stay before ops reads the deck?**</font>

### <font color='green'>Example: keep distance, items, gift-wrap</font>

> <font color='purple'>**What test R² prints after dropping units volume?**</font>

```python
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score
df = pd.read_csv("data/nykaa_pack_minutes.csv")
tr, te = df.iloc[:72], df.iloc[72:]
keep = ["distance_km", "item_count", "gift_wrap_flag"]
m = LinearRegression().fit(tr[keep], tr["pack_minutes"])
print(round(r2_score(te["pack_minutes"], m.predict(te[keep])), 3))
```

**Output**

```
0.954
```

#### <font color='#c2410c'>Code Explanation</font>

- Judgement drops **units_volume_cm3** because it mirrors **item_count**.
- No exhaustive search is needed: correlation plus a readable slope list is enough.

> <font color='green'>**Result**</font> Test **R²** stays at **0.954** with a story ops can repeat aloud.

### <font color='purple'>Quiz 4</font>

**Question:** Sensible feature selection here means?

**Options:**
- A) Try every subset with an automated search loop
- B) Keep every numeric column to be safe
- C) Always delete gift-wrap first
- D) Drop duplicate size signals after checking correlation

**Correct Answer:** D

**Explanation:**
- **A)** Exhaustive search is out of scope for this desk.
- **B)** Extra collinear columns hurt interpretation.
- **C)** Gift-wrap carries real minutes in the slopes.
- **D)** Judgement plus correlation guards the story.

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did Tara need more than distance, and should she have dropped the duplicate volume column?**</font>

Yes. Topic 1 added **item_count** and **gift_wrap_flag** with readable slopes. Topic 2 showed **0.983** correlation and unstable volume slopes. Topic 3 raised test **R²** from **0.488** to **0.954**. Topic 4 kept three columns by judgement.

> <font color="red">**🎯 Instructor Note**</font> Poll answer: **drop one** of the duplicate size columns after checking correlation — keep **item_count** plus distance and gift-wrap.

```python
print("multi_lr_ready", True)
```

**Output**

```
multi_lr_ready True
```

#### <font color='#c2410c'>Code Explanation</font>

- Flags that multi-feature regression on train is documented for the metrics session next.

### <font color='green'>Outcome</font>

| Step | Distance-only | Three-feature line |
|:--|:-:|:-:|
| Test **R²** | **0.488** | **0.954** |
| Ops story | “Far packs take longer” | Adds items and gift-wrap minutes |

> <font color='green'>**Therefore,**</font> Tara should fit on train, interpret slopes in minutes per unit, drop **units_volume_cm3**, and compare simple versus multi on the same test packs before next week’s error metrics.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Extend regression to many features and interpret coefficients | Three slopes plus intercept on train read in minutes per km, item, and gift-wrap. |
| Spot when two features are strongly correlated and why that muddies interpretation (multicollinearity) | **0.983** correlation and opposite volume slope signal shared size signal. |
| Compare simple and multiple regression on the same problem | Test **R²** jumps from **0.488** to **0.954** on the same held-out packs. |
| Select features with judgement, not exhaustive search | Drop **units_volume_cm3**; keep distance, item count, and gift-wrap. |
| **Practical value** | Beauty pack desks can staff gift lanes using a multi-feature line ops can explain aloud. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.