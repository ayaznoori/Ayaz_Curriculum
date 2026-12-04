# <font color='#1d4ed8'>Lecture Script: Integrated Data Preparation Workshop</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Clean the messy export | Make and defend preparation decisions on real, messy data | 28 |
| 2 | Split and defend holdout sizes | Run a full preparation workflow on a raw dataset: clean, split, then engineer and scale using the training data only | 30 |
| 3 | Engineer, scale, and log | Produce a model-ready dataset with a documented preparation log | 32 |
| 4 | Peer-review rubric | Review a peer's preparation choices and give structured feedback | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 1 walks every cleaning choice out loud; Topic 3 saves `prep_log.json`; Topic 4 is discussion-heavy with one short scoring cell.

---

## <font color='blue'>Scenario</font>

| | **Before Friday upload** | **After the workshop pipeline** |
|:--|:--|:--|
| **Owner** | Kavya, campus fresh SLA desk (**Amazon India-style** setting) | Same desk, audit-ready handoff |
| **Rows** | **122** messy export lines with duplicates and text distances | **120** clean orders with engineered numeric columns |
| **Risk** | Scaler fit on all rows; missing baskets filled from the full sheet | Train-only `fit` on **72** rows; test **24** rows never touch encoders |
| **Target** | **sla_miss_flag** (miss when delivery passes **33** minutes) | Same flag in a **16**-wide matrix for a shallow tree check |

> <font color="red">**🎯 Instructor Note**</font> Amazon India is only the setting; orders are invented for teaching. Upload `data/` in **Google Colab**. Fixed run date **4 December 2026**. Reuse split seed **2615** from the validation and feature lectures.

---

## <font color='blue'>Problem Statement</font>

Kavya merged cleaning, splitting, encoding, and scaling into one “final” notebook for the campus fresh SLA room. She filled missing basket totals using all **122** export lines, then called `StandardScaler().fit` on distance and basket columns before she dropped duplicate order ids. Leadership saw validation accuracy hit **1.0**, but the test z-scores had already been shaped by test-row distances.

> <font color='purple'>**What ordered steps turn `campus_fresh_raw_messy.csv` into a logged, train-only feature matrix without leakage?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Before `transform` on test orders, should `StandardScaler.fit` see **all 120 clean rows**, **train rows only**, **test rows only**, or **rows with sla_miss_flag=1**?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab**, **pandas**, **numpy**, **scikit-learn** `train_test_split`, `StandardScaler`, `OneHotEncoder`, `ColumnTransformer`, and `DecisionTreeClassifier` on **`data/campus_fresh_raw_messy.csv`**. You already held out train, validation, and test slices and engineered date columns; today you chain every step with a written **prep_log.json**.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | `drop_duplicates`, `to_numeric`, fills | Clean and defend fixes on messy text |
| 2 | `train_test_split`, stratify | Lock **72 / 24 / 24** rows with seed **2615** |
| 3 | `ColumnTransformer`, JSON log | Train-only matrix plus documented steps |
| 4 | rubric dict | Score a peer notebook on three prep choices |

---

## <font color='blue'>How: Walking Through the Campus Fresh Prep Lane</font>

```mermaid
flowchart LR
    A["Topic 1<br>Clean &amp; defend"] --> B["Topic 2<br>Split &amp; defend"]
    B --> C["Topic 3<br>Matrix &amp; log"]
    C --> D["Topic 4<br>Peer rubric"]
    D --> E["Closing<br>No leakage"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Clean the Messy Export</font> `28 min`

> <font color='purple'>**You charted SLA misses and engineered weekday columns in earlier weeks. What must happen to duplicate ids and "5.32 km" strings before any split?**</font>

### <font color='green'>Example: size the raw export</font>

> <font color='purple'>**How many rows and duplicate order ids are in the messy file?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **122** rows and **2** duplicate **order_id** values.

```python
import pandas as pd
raw = pd.read_csv("data/campus_fresh_raw_messy.csv")
print("raw_rows", len(raw))
print("dup_order_ids", int(raw["order_id"].duplicated().sum()))
```

**Output**

```
raw_rows 122
dup_order_ids 2
```

#### <font color='#c2410c'>Code Explanation</font>

- read_csv loads the Friday export with text distances and blank baskets.
- duplicated counts how many repeated order ids appear after the first.

> <font color='green'>**Result**</font> Two duplicate ids must leave before modelling.

<p align="center"><img src="images/01_raw_vs_clean_rows.png" alt="Bar chart comparing 122 raw export rows to 120 rows after cleaning" width="900"></p>

### <font color='green'>Extending it: dedupe and strip distance text</font>

> <font color='purple'>**How many rows remain after dropping duplicate order ids and parsing distance?**</font>

```python
import numpy as np
df = raw.drop_duplicates(subset=["order_id"], keep="first").copy()
df["distance_km"] = pd.to_numeric(
    df["distance_km"].astype(str).str.replace("km", "", case=False).str.strip(),
    errors="coerce",
)
print("rows_after_dedup", len(df))
print("bad_distance", int(df["distance_km"].isna().sum()))
```

**Output**

```
rows_after_dedup 120
bad_distance 0
```

#### <font color='#c2410c'>Code Explanation</font>

- keep="first" keeps the earliest row when ids repeat.
- stripping "km" turns text distances into floats.

> <font color='green'>**Result**</font> Deduping lands on **120** unique campus orders with numeric distances.

### <font color='green'>Extending it: baskets, zones, and rain text</font>

> <font color='purple'>**How many basket cells are still blank after parsing numbers and rain text?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **blank_baskets 2** before the median step. Say you will move median-on-train into the log as a peer-review talking point.

```python
df["basket_rupees"] = pd.to_numeric(
    df["basket_rupees"].astype(str).str.replace(",", "").replace({"": np.nan, "NA": np.nan}),
    errors="coerce",
)
df["item_count"] = pd.to_numeric(df["item_count"].astype(str).str.replace(",", ""), errors="coerce")
df["zone"] = df["zone"].astype(str).str.strip().str.title()
rain_map = {"yes": 1, "no": 0, "1": 1, "0": 0}
df["rain_flag"] = pd.to_numeric(df["rain_flag"].map(rain_map), errors="coerce").fillna(0).astype(int)
print("blank_baskets", int(df["basket_rupees"].isna().sum()))
```

**Output**

```
blank_baskets 2
```

### <font color='green'>Extending it: fill baskets and count clean rows</font>

> <font color='purple'>**What median basket value fills blanks, and how many clean rows print?**</font>

```python
df["slot_label"] = df["slot_label"].replace("", "unknown")
df["driver_note"] = df["driver_note"].fillna("on time")
med = df["basket_rupees"].median()
df["basket_rupees"] = df["basket_rupees"].fillna(med)
df = df.dropna(subset=["distance_km", "item_count"])
print("median_basket", int(med), "clean_rows", len(df))
```

**Output**

```
median_basket 199 clean_rows 120
```

#### <font color='#c2410c'>Code Explanation</font>

- NA strings and commas become real numbers or missing values.
- title-case zones fix "north" versus "North".
- median fill is fast today; peers should ask whether test rows influenced **199**.

> <font color='green'>**Result**</font> **120** rows are typed and labelled; basket fills are defensible only if you document who computed the median.

> <font color='#b45309'>**Common mistake**</font> Imputing on all rows before split lets test baskets shift the median silently.

### <font color='purple'>Quiz 1</font>

**Question:** Which step belongs **before** `train_test_split` today?

**Options:**
- A) Fit `OneHotEncoder` on train zones
- B) Drop duplicate `order_id` rows
- C) Scale test rows with train means
- D) Score the final tree on validation

**Correct Answer:** B

**Explanation:**
- **A)** Encoders learn categories after the split.
- **B)** Deduping fixes row keys on the whole export first.
- **C)** Scaling happens after train is defined.
- **D)** Scoring is late-stage evaluation.

---

## <font color='blue'>Topic 2: Split and Defend Holdout Sizes</font> `30 min`

> <font color='purple'>**With a clean frame, how do you carve train, validation, and test slices that keep miss rates stable?**</font>

### <font color='green'>Example: stratified train, validation, and test</font>

> <font color='purple'>**What split sizes and test miss rate print with seed 2615?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **72 / 24 / 24** rows and test miss rate **0.5**.

```python
from sklearn.model_selection import train_test_split
TARGET = "sla_miss_flag"
train, test = train_test_split(df, test_size=0.2, random_state=2615, stratify=df[TARGET])
train, val = train_test_split(train, test_size=0.25, random_state=2615, stratify=train[TARGET])
print("train", len(train), "val", len(val), "test", len(test))
print("test_miss_rate", round(test[TARGET].mean(), 3))
```

**Output**

```
train 72 val 24 test 24
test_miss_rate 0.5
```

#### <font color='#c2410c'>Code Explanation</font>

- stratify keeps **sla_miss_flag** mix similar across slices.
- the same seed reproduces the split from earlier module-5 lectures.
- test is untouched until the final matrix is built.

> <font color='green'>**Result**</font> **72** training rows will alone fit encoders and scalers.

<p align="center"><img src="images/02_split_sizes_bar.png" alt="Bar chart of train 72 validation 24 and test 24 rows after stratified split" width="900"></p>

<p align="center"><img src="images/05_miss_rate_by_split.png" alt="Bar chart of sla_miss_flag rate near 0.49 on train and 0.5 on validation and test splits" width="900"></p>

### <font color='green'>Extending it: leaky versus train-only z-score</font>

> <font color='purple'>**How much does the first test distance z-score change when the scaler peeks at all rows?**</font>

```python
from sklearn.preprocessing import StandardScaler
leaky = StandardScaler().fit(df[["distance_km", "basket_rupees"]])
honest = StandardScaler().fit(train[["distance_km", "basket_rupees"]])
td = test["distance_km"].iloc[0]
z_leak = (td - leaky.mean_[0]) / leaky.scale_[0]
z_ok = (td - honest.mean_[0]) / honest.scale_[0]
print("z_leaky", round(z_leak, 3), "z_train_only", round(z_ok, 3))
```

**Output**

```
z_leaky 1.819 z_train_only 1.835
```

#### <font color='#c2410c'>Code Explanation</font>

- leaky fit includes test distances in the mean and scale.
- train-only fit matches the workflow rule for preparation statistics.
- even a small gap proves test rows can move z-scores.

> <font color='green'>**Result**</font> The two z-scores differ; peers should flag any scaler fit on the full **120** rows.

<p align="center"><img src="images/03_leaky_vs_honest_z.png" alt="Bar chart comparing z-score 1.819 leaky fit on all rows versus 1.835 train-only fit for first test distance" width="900"></p>

### <font color='purple'>Quiz 2</font>

**Question:** Why stratify on **sla_miss_flag** before feature work?

**Options:**
- A) To sort zones alphabetically
- B) To delete rain orders
- C) To change the random seed
- D) To keep miss rates similar across train, val, and test

**Correct Answer:** D

**Explanation:**
- **A)** Zone order is unrelated to stratify.
- **B)** Stratify does not drop rows.
- **C)** Seed is fixed; stratify balances labels.
- **D)** Balanced miss rates make validation trustworthy.

---

## <font color='blue'>Topic 3: Engineer, Scale, and Log</font> `32 min`

> <font color='purple'>**After the split, how do you build engineered columns, scale on train, and save proof in a prep log?**</font>

### <font color='green'>Example: engineer date and note features</font>

> <font color='purple'>**What mean note_len prints on the clean frame?**</font>

```python
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
df["order_dow"] = df["order_date"].dt.day_of_week.fillna(0).astype(int)
df["is_weekend"] = (df["order_dow"] >= 5).astype(int)
df["note_len"] = df["driver_note"].astype(str).str.len()
df["avg_item_rupees"] = (df["basket_rupees"] / df["item_count"]).round(2)
train, test = train_test_split(df, test_size=0.2, random_state=2615, stratify=df[TARGET])
train, val = train_test_split(train, test_size=0.25, random_state=2615, stratify=train[TARGET])
print("note_len_mean", round(df["note_len"].mean(), 1))
```

**Output**

```
note_len_mean 11.1
```

#### <font color='#c2410c'>Code Explanation</font>

- parsed dates yield weekday and weekend flags.
- note_len summarises driver text without keeping raw strings in the matrix.
- splits rerun so this cell is self-contained in Colab.

> <font color='green'>**Result**</font> Engineered columns are ready to feed the train-only transformer.

### <font color='green'>Extending it: ColumnTransformer on train only</font>

> <font color='purple'>**What matrix width and validation score print when encoders and scalers fit on train?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect width **16**, validation **1.0**, test **0.917**.

```python
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
NUM = ["distance_km", "basket_rupees", "item_count", "rain_flag",
       "order_dow", "is_weekend", "note_len", "avg_item_rupees"]
prep = ColumnTransformer([
    ("num", StandardScaler(), NUM),
    ("cat", OneHotEncoder(sparse_output=False, handle_unknown="ignore"), ["zone", "slot_label"]),
])
x_train = prep.fit_transform(train)
print("matrix_width", x_train.shape[1])
```

**Output**

```
matrix_width 16
```

### <font color='green'>Extending it: score validation and test matrices</font>

> <font color='purple'>**What validation and test scores print on the train-fit matrix?**</font>

```python
from sklearn.tree import DecisionTreeClassifier
x_val = prep.transform(val)
x_test = prep.transform(test)
m = DecisionTreeClassifier(max_depth=3, random_state=0).fit(x_train, train[TARGET])
print("val_score", round(m.score(x_val, val[TARGET]), 3))
print("test_score", round(m.score(x_test, test[TARGET]), 3))
```

**Output**

```
val_score 1.0
test_score 0.917
```

#### <font color='#c2410c'>Code Explanation</font>

- `fit_transform` on **train** learns scaler means and zone levels.
- transform applies the same rules to validation and test rows.
- a shallow tree checks the matrix without claiming production readiness.

> <font color='green'>**Result**</font> A **16**-column numpy matrix is model-ready; validation is perfect on **24** rows, test **0.917**.

<p align="center"><img src="images/04_matrix_and_scores.png" alt="Bar chart showing matrix width 16 validation accuracy 1.0 and test accuracy 0.917" width="900"></p>

### <font color='green'>Extending it: write prep_log.json</font>

> <font color='purple'>**What keys land in the preparation log file?**</font>

```python
import json
log = {
    "clean_rows": len(df),
    "split": {"train": len(train), "val": len(val), "test": len(test), "seed": 2615},
    "matrix_width": int(x_train.shape[1]),
    "fit_scope": "train_only",
}
open("data/prep_log.json", "w").write(json.dumps(log, indent=2))
print("log_keys", len(log), "fit_scope", log["fit_scope"])
```

**Output**

```
log_keys 4 fit_scope train_only
```

#### <font color='#c2410c'>Code Explanation</font>

- JSON records split sizes and matrix width for auditors.
- fit_scope states encoders and scalers never saw validation or test rows.
- peers compare this file to notebook cell order.

> <font color='green'>**Result**</font> The log is the evidence bundle for model-ready handoff.

> <font color='#b45309'>**Common mistake**</font> Saving only accuracy without noting which rows fit the scaler invites silent leakage next sprint.

### <font color='purple'>Quiz 3</font>

**Question:** Where should `ColumnTransformer.fit_transform` run today?

**Options:**
- A) Training rows only
- B) All **120** clean rows
- C) Test rows only
- D) Validation labels only

**Correct Answer:** A

**Explanation:**
- **A)** Train defines means, scales, and category lists.
- **B)** All rows leak test statistics into transforms.
- **C)** Test alone is too small and still peeks at holdout.
- **D)** Labels are not input columns for fitting transforms.

---

## <font color='blue'>Topic 4: Peer-Review Rubric</font> `20 min`

> <font color='purple'>**How do you grade a classmate's notebook without rewriting their whole pipeline?**</font>

### <font color='green'>Example: score three preparation choices</font>

> <font color='purple'>**How many of three rubric items are marked good for the sample peer?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **2** good marks: scaler on train and dropping leaky text flags; median-on-all is flagged.

```python
peer_choices = {
    "fit_scaler_on_train": "good",
    "median_basket_on_all_rows_before_split": "leak",
    "drop_raw_driver_note_from_matrix": "good",
}
good = sum(v == "good" for v in peer_choices.values())
print("peer_good_count", good, "of", len(peer_choices))
```

**Output**

```
peer_good_count 2 of 3
```

#### <font color='#c2410c'>Code Explanation</font>

- each key names one preparation decision to defend.
- "leak" marks choices that let test rows shape statistics early.
- counts turn qualitative review into structured feedback.

> <font color='green'>**Result**</font> Two of three choices pass; the median-before-split item needs a fix.

<p align="center"><img src="images/06_peer_rubric_sample.png" alt="Bar chart rubric scores good good leak for scaler train median all rows and drop raw notes" width="900"></p>

### <font color='green'>Extending it: feedback lines peers should write</font>

> <font color='purple'>**What three sentences belong in written peer feedback?**</font>

#### <font color='#c2410c'>Logic Explanation</font>

- Name the row slice that fit each scaler or encoder (**train** only).
- Point to one imputation or dedupe line and ask for the median scope.
- State whether validation was used only for tuning, not for fitting transforms.

> <font color='green'>**Result**</font> Structured comments beat “nice notebook” when SLA scores reach leadership.

### <font color='purple'>Quiz 4</font>

**Question:** Which peer comment is most useful?

**Options:**
- A) "Accuracy looked high"
- B) "Colours were nice"
- C) "Document which rows fit StandardScaler before test transform"
- D) "Trees never need cleaning"

**Correct Answer:** C

**Explanation:**
- **A)** Accuracy hides leakage paths.
- **B)** Visuals do not audit preparation scope.
- **C)** Naming the fit slice is actionable feedback.
- **D)** Messy exports still need cleaning and encoding.

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

Kavya’s mistake was order, not effort: she scaled before deduping and let all rows set basket medians. The workshop order is clean → split → engineer → fit on **train** → log → peer audit.

> <font color='purple'>**1. How many rows leave the messy export after duplicate ids drop?**</font>

**120** unique orders remain from **122** raw lines.

> <font color='purple'>**2. Does a train-only scaler change the first test distance z-score versus a leaky fit?**</font>

```python
print("train_rows", len(train), "matrix_width", x_train.shape[1])
print("test_score", round(m.score(x_test, test[TARGET]), 3))
```

**Output**

```
train_rows 72 matrix_width 16
test_score 0.917
```

#### <font color='#c2410c'>Code Explanation</font>

- **Topic 2** locked **72** train rows before transforms.
- **Topic 3** built the **16**-wide matrix and reported test **0.917**.

### <font color='green'>Outcome</font>

| | **Kavya’s Friday run** | **Workshop pipeline** |
|:--|:-:|:-:|
| Rows after clean | skipped dedupe | **120** |
| Scaler fit scope | all clean rows | **train** only |
| Documented log | none | **prep_log.json** |
| Test accuracy | inflated by leakage risk | **0.917** with train-only fits |

> <font color='green'>**Therefore,**</font> clean and split first, fit every transform on training rows only, write the log, then ask a peer to check the fit scope—not just the accuracy.

> <font color="red">**🎯 Instructor Note**</font> Poll answer: **train rows only** should see `StandardScaler.fit` before test `transform`.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Run a full preparation workflow on a raw dataset: clean, split, then engineer and scale using the training data only | **122 → 120** clean rows, **72 / 24 / 24** split, **16**-wide train-fit matrix |
| Make and defend preparation decisions on real, messy data | Dedup ids, parse "km" text, document median basket **199** and ask peers about scope |
| Produce a model-ready dataset with a documented preparation log | `prep_log.json` records split sizes, width, and **train_only** fit scope |
| Review a peer's preparation choices and give structured feedback | Rubric flags median-on-all and praises train-only scaler plus dropping raw notes |
| **Practical value** | The campus fresh SLA desk can hand regression next session a matrix auditors trust |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.