# <font color='#1d4ed8'>Lecture Script: Feature Engineering Strategies</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Raw rows versus features | Explain why models learn from features, not raw data | 28 |
| 2 | Build date, text, and math columns | Create new features from dates, text, and numeric columns | 32 |
| 3 | One-hot and label encodings | Encode categorical variables with one-hot and label encoding | 30 |
| 4 | Keep helpful columns on train only | Judge which engineered features are likely to help a model<br>Prepare a feature set using the training split only | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 2 runs three small Extending it blocks; Topic 4 spends time on dropping the **late_word** leak and fitting encoders on **72** train rows.

---
## <font color='blue'>Scenario</font>

**Single risk at the desk:** Kavya still owns the **Amazon India-style** campus fresh SLA room from the split session. Leadership wants miss-risk scores, but her export now carries **order_date**, **slot_label**, and **driver_note** beside the four numeric inputs she already used in trees.

**Data:** **120** invented rows in `data/campus_fresh_features.csv`, same **sla_miss_flag** target as `campus_fresh_sla.csv` with three new columns for feature work.

> <font color="red">**🎯 Instructor Note**</font> Amazon India is only the setting; orders are invented for teaching. Upload `data/` in **Google Colab**. Fixed run date **4 December 2026**. Reuse split seeds **2615** from the validation lecture.

---

## <font color='blue'>Problem Statement</font>

After locking **24** test rows, Kavya still tried to fit a tree on zone names and notes copied straight from the sheet. Monday's notebook crashed on text dtypes, and when she one-hot fit on all **120** rows the encoder peeked at test zones.

> <font color='purple'>**How do you turn dates, notes, and zone names into numeric features, drop leaky text flags, and fit encoders on training rows only?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Where should **OneHotEncoder** learn zone levels — **training rows only**, **all 120 rows**, or **test rows only**?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab**, **pandas**, and **scikit-learn** `train_test_split`, `OneHotEncoder`, `LabelEncoder`, and `DecisionTreeClassifier` on **`data/campus_fresh_features.csv`**. You already held out train, validation, and test slices; today every transform **fits on train** before touching validation.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | dtypes check | Count non-numeric columns |
| 2 | `to_datetime`, string methods | Date, text, and derived numeric columns |
| 3 | `OneHotEncoder`, `LabelEncoder` | Expand categories without ordinals |
| 4 | correlation, `hstack` | Drop leaky flags; train-only matrix |

---
## <font color='blue'>How: Walking Through the Feature Prep Desk</font>

```mermaid
flowchart LR
    A["Topic 1<br>Features not raw"] --> B["Topic 2<br>Create columns"]
    B --> C["Topic 3<br>Encode categories"]
    C --> D["Topic 4<br>Train-only matrix"]
    D --> E["Closing<br>Honest inputs"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Raw Rows Versus Features</font> `28 min`

> <font color='purple'>**You split train and test last session. Why can a tree still not read `driver_note` as it is?**</font>

### <font color='green'>Example: count non-numeric columns</font>

> <font color='purple'>**How many columns are not plain numbers on the full sheet?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **120** rows and **5** non-numeric columns (ids, zones, dates, labels, notes).

```python
import pandas as pd
df = pd.read_csv("data/campus_fresh_features.csv")
TARGET = "sla_miss_flag"
non_num = [c for c in df.columns if not pd.api.types.is_numeric_dtype(df[c])]
print("rows", len(df), "non_numeric", len(non_num))
```

**Output**

```
rows 120 non_numeric 5
```

#### <font color='#c2410c'>Code Explanation</font>

- read_csv loads the invented fresh export with extra text columns.
- `is_numeric_dtype` separates numbers from labels and notes.
- TARGET names the miss flag for later topics.

> <font color='green'>**Result**</font> Five columns still need feature work before a model can learn.

<p align="center"><img src="images/01_non_numeric_counts.png" alt="Bar chart showing numeric and non_numeric column counts on 120 campus fresh orders" width="900"></p>

### <font color='green'>Extending it: baseline numeric score</font>

> <font color='purple'>**With only the four numeric inputs from the split lecture, what validation score prints?**</font>

```python
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
BASE = ["distance_km", "basket_rupees", "item_count", "rain_flag"]
train, test = train_test_split(df, test_size=0.2, random_state=2615, stratify=df[TARGET])
train, val = train_test_split(train, test_size=0.25, random_state=2615, stratify=train[TARGET])
m = DecisionTreeClassifier(max_depth=3, random_state=0).fit(train[BASE], train[TARGET])
print("base_val_score", round(m.score(val[BASE], val[TARGET]), 3))
```

**Output**

```
base_val_score 0.833
```

#### <font color='#c2410c'>Code Explanation</font>

- The same **2615** split rebuilds **72/24/24** rows.
- BASE lists the numeric inputs Kavya already trusted.
- The score is a quick yardstick before new features.

> <font color='green'>**Result**</font> Raw numeric columns give **0.833** validation accuracy; the rest of the sheet is still unused.

### <font color='purple'>Quiz 1</font>

**Question:** Why can a decision tree not split on `driver_note` directly?

**Options:**
- A) Notes are too short
- B) The column is not numeric
- C) Trees never use text
- D) Colab blocks strings

**Correct Answer:** B

**Explanation:**
- **A)** Length is not the core issue; dtype is.
- **B)** Models need numeric **features** built from text.
- **C)** Trees can use numbers derived from text.
- **D)** Colab does not block strings; sklearn expects numbers.

---

## <font color='blue'>Topic 2: Build Date, Text, and Math Columns</font> `32 min`

> <font color='purple'>**Which new columns can you derive without peeking at test labels?**</font>

### <font color='green'>Example: weekday and weekend flags</font>

> <font color='purple'>**What weekend share prints after parsing order_date?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect weekend share near **0.25**.

```python
df["order_date"] = pd.to_datetime(df["order_date"])
df["order_dow"] = df["order_date"].dt.day_of_week
df["is_weekend"] = (df["order_dow"] >= 5).astype(int)
print("weekend_share", round(df["is_weekend"].mean(), 3))
```

**Output**

```
weekend_share 0.25
```

#### <font color='#c2410c'>Code Explanation</font>

- `to_datetime` turns date strings into datetimes.
- `day_of_week` returns **0** (Monday) through **6** (Sunday).
- `is_weekend` flags Saturday and Sunday rows.

> <font color='green'>**Result**</font> About **25%** of orders fall on a weekend.

<p align="center"><img src="images/02_order_dow_hist.png" alt="Histogram of order_dow counts from 0 to 6 on 120 orders" width="900"></p>

### <font color='green'>Extending it: text length and delay words</font>

> <font color='purple'>**What late-or-delay share prints from driver_note?**</font>

```python
df["note_len"] = df["driver_note"].str.len()
df["late_word"] = df["driver_note"].str.contains("late|delay|rain", case=False).astype(int)
print("late_word_share", round(df["late_word"].mean(), 3))
```

**Output**

```
late_word_share 0.492
```

#### <font color='#c2410c'>Code Explanation</font>

- `str.len` counts characters in each note.
- `str.contains` marks notes mentioning late, delay, or rain.
- Both columns are numeric features ready for trees.

> <font color='green'>**Result**</font> Nearly half the notes carry a late-or-delay word.

### <font color='green'>Extending it: average rupees per item</font>

> <font color='purple'>**What mean average_item_rupees prints?**</font>

```python
df["avg_item_rupees"] = (df["basket_rupees"] / df["item_count"]).round(2)
print("avg_item_mean", round(df["avg_item_rupees"].mean(), 1))
```

**Output**

```
avg_item_mean 39.4
```

#### <font color='#c2410c'>Code Explanation</font>

- Division turns basket total and item count into one price signal.
- Rounding keeps two decimals for readable slides.

> <font color='green'>**Result**</font> Typical orders average about **39.4** rupees per item.

### <font color='purple'>Quiz 2</font>

**Question:** Which accessor builds `order_dow` from a parsed date column?

**Options:**
- A) `str.upper`
- B) `dt.day_of_week`
- C) `dropna`
- D) `groupby.mean`

**Correct Answer:** B

**Explanation:**
- **A)** Uppercase is for strings, not dates.
- **B)** `dt.day_of_week` returns weekday numbers.
- **C)** `dropna` removes missing rows.
- **D)** `groupby` aggregates; it does not extract weekdays.

---

## <font color='blue'>Topic 3: One-hot and Label Encodings</font> `30 min`

> <font color='purple'>**How do you expand zone and slot_label without giving test rows a vote?**</font>

### <font color='green'>Example: one-hot on train rows</font>

> <font color='purple'>**How many one-hot columns print when you fit on train only?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect width **7** from four zones plus three slot labels.

```python
from sklearn.preprocessing import OneHotEncoder
train, test = train_test_split(df, test_size=0.2, random_state=2615, stratify=df[TARGET])
train, val = train_test_split(train, test_size=0.25, random_state=2615, stratify=train[TARGET])
enc = OneHotEncoder(sparse_output=False, handle_unknown="ignore")
hot = enc.fit_transform(train[["zone", "slot_label"]])
print("onehot_width", hot.shape[1])
```

**Output**

```
onehot_width 7
```

#### <font color='#c2410c'>Code Explanation</font>

- The split runs again on the engineered frame.
- `fit_transform` learns category lists from **train** only.
- `handle_unknown` ignores new zone codes at scoring time.

> <font color='green'>**Result**</font> Seven binary columns represent zone and slot combinations.

<p align="center"><img src="images/03_onehot_width_bar.png" alt="Bar showing one_hot_width 7 from zone and slot_label on train" width="900"></p>

### <font color='green'>Extending it: label encoding zones</font>

> <font color='purple'>**How many zone classes does LabelEncoder learn on train?**</font>

```python
from sklearn.preprocessing import LabelEncoder
le = LabelEncoder()
znum = le.fit_transform(train["zone"])
print("zone_classes", len(le.classes_))
```

**Output**

```
zone_classes 4
```

#### <font color='#c2410c'>Code Explanation</font>

- `LabelEncoder` maps each zone name to **0** through **3**.
- Order is arbitrary, so treat labels as numbers only for tree models that can handle ordinals carefully.

> <font color='green'>**Result**</font> Four campus zones become integers, but one-hot is safer when names have no natural order.

<p align="center"><img src="images/06_zone_counts.png" alt="Bar chart of order counts by North East South West zones on 120 rows" width="900"></p>

### <font color='purple'>Quiz 3</font>

**Question:** Where should `OneHotEncoder` learn category lists today?

**Options:**
- A) All **120** rows including test
- B) Test rows only
- C) Plot titles
- D) Training rows only

**Correct Answer:** D

**Explanation:**
- **A)** All rows leak test zone counts into the encoder.
- **B)** Test alone is too small and still peeks at the holdout.
- **C)** Titles are not data columns.
- **D)** Training rows define categories before validation scoring.

---

## <font color='blue'>Topic 4: Keep Helpful Columns on Train Only</font> `20 min`

> <font color='purple'>**Which engineered columns help, which ones cheat, and how do you stack them without touching test?**</font>

### <font color='green'>Example: spot a too-perfect text flag</font>

> <font color='purple'>**What absolute correlations with sla_miss_flag print for late_word and order_dow on train?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **late_word** correlation **1.0** — notes were written from outcomes, so drop this flag from training features.

```python
corr = train[["late_word", "order_dow", "distance_km", TARGET]].corr()[TARGET].drop(TARGET).abs()
print("corr_late", round(corr["late_word"], 3), "corr_dow", round(corr["order_dow"], 3))
```

**Output**

```
corr_late 1.0 corr_dow 0.023
```

#### <font color='#c2410c'>Code Explanation</font>

- Correlation measures linear link strength on **train** only.
- **late_word** mirrors the target because notes echo miss reasons.
- **order_dow** stays weak, so it is a safer calendar signal.

> <font color='green'>**Result**</font> Drop **late_word** and **note_len** before claiming a fair validation lift.

<p align="center"><img src="images/05_target_corr_bar.png" alt="Bar chart of absolute correlation for late_word order_dow and distance_km with sla_miss_flag" width="900"></p>

### <font color='green'>Extending it: train-only feature matrix</font>

> <font color='purple'>**What validation score and column width print for the safe engineered set?**</font>

```python
import numpy as np
SAFE = BASE + ["order_dow", "is_weekend", "avg_item_rupees"]
enc2 = OneHotEncoder(sparse_output=False, handle_unknown="ignore")
Xtr = np.hstack([train[SAFE].values, enc2.fit_transform(train[["zone", "slot_label"]])])
Xva = np.hstack([val[SAFE].values, enc2.transform(val[["zone", "slot_label"]])])
m2 = DecisionTreeClassifier(max_depth=3, random_state=0).fit(Xtr, train[TARGET])
print("safe_val_score", round(m2.score(Xva, val[TARGET]), 3), "width", Xtr.shape[1])
```

**Output**

```
safe_val_score 0.875 width 14
```

#### <font color='#c2410c'>Code Explanation</font>

- SAFE keeps numeric inputs plus calendar and price signals.
- Encoder **fit** uses train; **transform** applies to validation.
- `hstack` joins numeric and one-hot blocks into one matrix.

> <font color='green'>**Result**</font> Honest features lift validation accuracy to **0.875** with **14** columns.

<p align="center"><img src="images/04_val_score_compare.png" alt="Bar chart comparing base_numeric 0.833 and safe_engineered 0.875 validation accuracy" width="900"></p>

### <font color='green'>Extending it: confirm test ids stay out</font>

> <font color='purple'>**How many test order ids appear inside train or validation?**</font>

```python
used = set(train["order_id"]) | set(val["order_id"])
print("test_overlap", int(test["order_id"].isin(used).sum()))
```

**Output**

```
test_overlap 0
```

> <font color='green'>**Result**</font> **Zero** overlap keeps the test slice clean while encoders fit on train.

### <font color='purple'>Quiz 4</font>

**Question:** You see correlation **1.0** between **late_word** and **sla_miss_flag** on train. What should you do?

**Options:**
- A) Keep it because accuracy will look best
- B) Add more text flags just like it
- C) Drop or redesign it before training
- D) Fit the encoder on test to balance rows

**Correct Answer:** C

**Explanation:**
- **A)** A perfect text flag often leaks the answer.
- **B)** More leaky flags repeat the mistake.
- **C)** Remove or rebuild notes without outcome wording before training.
- **D)** Test must never fit encoders.

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did Kavya need numeric features, train-only encoders, and a leak check on driver notes?**</font>

Yes. Topic 1 counted **5** non-numeric columns, Topic 2 built calendar and basket signals, Topic 3 fit one-hot on **72** train rows, and Topic 4 dropped **late_word** before reporting **0.875** validation accuracy on **14** honest columns.

> <font color="red">**🎯 Instructor Note**</font> Poll answer: fit **OneHotEncoder** on **training rows only**.

```python
print(len(non_num), "raw_cols_need_work", len(SAFE), "safe_numeric_plus_calendar")
```

**Output**

```
5 raw_cols_need_work 7 safe_numeric_plus_calendar
```

#### <font color='#c2410c'>Code Explanation</font>

- Recalls how many raw columns still needed conversions versus the SAFE list size.

### <font color='green'>Outcome</font>

| Step | Before | After feature prep |
|:--|:-:|:-:|
| Text and zone columns | Fed raw to sklearn | **5** columns converted or encoded |
| Encoder fit | All **120** rows | Train **72** rows only |
| Leak check | Ignored | Dropped **late_word** at corr **1.0** |
| Validation score | **0.833** numeric only | **0.875** with safe engineered set |

> <font color='green'>**Therefore,**</font> Kavya should engineer dates, text, and math columns, one-hot fit on train, reject perfect text flags, and keep **test_overlap 0** before the next modelling session.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Explain why models learn from features, not raw data | **5** non-numeric columns must become numbers before `fit`. |
| Create new features from dates, text, and numeric columns | **order_dow**, **is_weekend**, **note_len**, and **avg_item_rupees** widen the sheet. |
| Encode categorical variables with one-hot and label encoding | One-hot width **7** on train; label encoder sees **4** zones. |
| Judge which engineered features are likely to help a model | Drop **late_word** when correlation hits **1.0**; keep weak calendar signals. |
| Prepare a feature set using the training split only | Encoder fits on train; validation hits **0.875** with **14** columns and **test_overlap 0**. |
| **Practical value** | The SLA desk can hand models tidy numeric inputs instead of crashing on raw notes. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.