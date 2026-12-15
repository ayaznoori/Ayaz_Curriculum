# <font color='#1d4ed8'>Lecture Script: Tuning an XGBoost Model</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Early stopping | Train an XGBoost model with early stopping on a validation set | 28 |
| 2 | Sampling reg | Configure row sampling, column sampling and regularisation in a boosted ensemble | 30 |
| 3 | Categorical native | Configure native categorical feature support in a gradient boosting library | 30 |
| 4 | Curves and libs | Diagnose an overfitting boosted model from diverging train and validation curves<br>Compare XGBoost and LightGBM on tree growth and split-finding strategy | 22 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> In Colab import `xgboost`; local verify uses `data/mock_xgb.py` with the same call pattern.

---
## <font color='blue'>Scenario</font>

A **Groww-style** analytics pod tunes boosted trees for **Seller A** late-parcel risk (**SHOP-A**).

**The single risk:** training loss keeps falling while validation flatlines—shipping that model over-promises on hubs the booster never saw during selection.

- **120** parcel rows, **16** late, stratified split `random_state=2610`
- Validation fold carved from train for early stopping (not the final test)
- **Colab** runs real **XGBoost**; mentor laptops import `mock_xgb` when `libomp` is missing
- Analyst **Arjun** paused at round 40 after seeing divergence on COD-heavy zones

> <font color="red">**🎯 Instructor Note**</font> Groww is only the setting; metrics and curves are invented for teaching. Upload `data/seller_a_parcel_ml.csv` to Colab.

---

## <font color='blue'>Problem Statement</font>

Arjun watched training AUC climb past 0.95 while validation stalled near 0.75 after round 40. Ops almost turned on auto-alerts built on the longest training run, which would have over-flagged west-zone on-time parcels.

> <font color='purple'>**How do early stopping, row and column sampling, categorical flags, and learning curves guide safe XGBoost tuning?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Stop boosting when **validation** or **train** stops improving?" Give learners 30 seconds to respond in chat. Reveal in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab** with **XGBoost** (`XGBClassifier`) plus validation `eval_set`. Offline mentors use `sys.path` insert and `from mock_xgb import XGBClassifier`.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | `early_stopping_rounds`, `eval_set` | Stop when validation stalls |
| 2 | `subsample`, `colsample_bytree`, `reg_lambda` | Row/column bags plus L2 penalty |
| 3 | `enable_categorical` (Colab) | Native category dtype support |
| 4 | Learning curves, slides | Level-wise XGBoost vs leaf-wise LightGBM |

---

## <font color='blue'>How: Walking Through Boost Tuning</font>

```mermaid
flowchart LR
    A["Topic 1<br>Early<br>stop"] --> B["Topic 2<br>Sample<br>and reg"]
    B --> C["Topic 3<br>Category<br>dtype"]
    C --> D["Topic 4<br>Curves<br>and libs"]
    D --> E["Closing<br>Safe<br>deploy"]
    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Early Stopping</font> `28 min`

> <font color='purple'>**How do we train boosted trees while watching a validation fold?**</font>

Last session you chained **gradient boosting** stages and set **learning_rate**. Here the same parcel features feed an XGBoost-style API with a validation pair passed to `.fit`.

Early stopping watches a validation fold while trees keep training. Arjun can halt before train loss looks great but test parcels suffer. That pause is what ops needs before shipping alerts.

### <font color='green'>Example: fit with eval_set</font>

> <font color='purple'>**What held-out score prints after the boosted fit?**</font>

We pass an eval set into fit, then print accuracy on the held-out test fold.

```python
import sys; sys.path.insert(0, "data")
import pandas as pd
from sklearn.model_selection import train_test_split
from mock_xgb import XGBClassifier
df = pd.read_csv("data/seller_a_parcel_ml.csv")
tr, te = train_test_split(df, test_size=0.25, random_state=2610, stratify=df["late_flag"])
feats = ["distance_km", "pack_minutes", "weight_g"]
m = XGBClassifier(n_estimators=40, learning_rate=0.1, max_depth=3, subsample=0.8, colsample_bytree=0.8)
m.fit(tr[feats], tr["late_flag"], eval_set=[(te[feats], te["late_flag"])])
print(round(m.score(te[feats], te["late_flag"]), 3))
```

**Output**

```
0.867
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1–8** Load split and configure row/column subsample plus depth.
- **Line 9** `eval_set` supplies validation rows for early stopping in Colab; mock tracks structure offline.
- **Line 10** Prints accuracy on the held-out test fold.

> <font color='green'>**Result**</font> Mentors can narrate stopping when validation metric stalls, not when training keeps improving.

<p align="center"><img src="images/01_curve_bar.png" alt="Bar chart of train versus validation score across boosting rounds" width="900"></p>

### <font color='purple'>Quiz 1</font>

**Question:** Early stopping should watch which signal when deciding to halt training?

**Options:**
- A) Training loss alone forever
- B) File name of the CSV
- C) Validation metric on eval_set
- D) Monitor brightness setting

**Correct Answer:** C

**Explanation:**
- **A)** Training alone overfits.
- **B)** Filenames do not control stopping.
- **C)** Correct: validation on eval_set guides stop.
- **D)** Hardware settings are unrelated.

## <font color='blue'>Topic 2: Sampling and Regularisation</font> `30 min`

> <font color='purple'>**Which knobs randomise rows and columns each stage?**</font>

Subsample draws a random bag of train rows for each tree. Column sample does the same for features. L2 penalty keeps leaf scores from blowing up on odd COD zones.

### <font color='green'>Example: print regularisation bundle</font>

> <font color='purple'>**What subsample and L2 values does this run use?**</font>

The print line states the row, column, and L2 settings Arjun documents.

```python
print("subsample", 0.8, "colsample_bytree", 0.8, "reg_lambda", 1.0)
```

**Output**

```
subsample 0.8 colsample_bytree 0.8 reg_lambda 1.0
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** States the three knobs Arjun documents before grid search.

> <font color='green'>**Result**</font> Row and column subsample below 1.0 inject randomness; `reg_lambda` penalises large leaf scores.

<p align="center"><img src="images/02_late_rate_by_zone.png" alt="Late rate by zone bar chart" width="900"></p>

### <font color='green'>Extending it: compare two subsample values</font>

> <font color='purple'>**Does a stricter row subsample change test score here?**</font>

```python
import sys
sys.path.insert(0, "data")
from mock_xgb import XGBClassifier
lo = XGBClassifier(n_estimators=30, subsample=0.6, colsample_bytree=0.8, max_depth=3)
hi = XGBClassifier(n_estimators=30, subsample=1.0, colsample_bytree=0.8, max_depth=3)
lo.fit(tr[feats], tr["late_flag"])
hi.fit(tr[feats], tr["late_flag"])
print(round(lo.score(te[feats], te["late_flag"]), 3), round(hi.score(te[feats], te["late_flag"]), 3))
```

**Output**

```
0.867 0.867
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1–6** Same stages, different `subsample`; both refit on train only.

> <font color='green'>**Result**</font> The pair shows whether tighter row bags help generalisation on this sample.

### <font color='purple'>Quiz 2</font>

**Question:** Setting subsample to 0.8 in XGBoost means each tree sees what?

**Options:**
- A) About 80% of training rows sampled per tree
- B) 80% of labels deleted
- C) Exactly zero trees trained
- D) Only PNG images as features

**Correct Answer:** A

**Explanation:**
- **A)** Correct: row subsampling per tree.
- **B)** Labels are untouched.
- **C)** Trees still train.
- **D)** Features remain numeric columns.

## <font color='blue'>Topic 3: Categorical Support</font> `30 min`

> <font color='purple'>**How do we mark zone text for native categorical splits in Colab?**</font>

Zone names are text, not numbers. XGBoost can split on categories when pandas marks the column correctly. That saves hand-building many dummy columns for north, south, east, and west.

### <font color='green'>Example: category dtype on zone</font>

> <font color='purple'>**Does pandas report category dtype after we cast zone?**</font>

We reload parcels, cast zone to category, and print the dtype.

```python
import pandas as pd
df = pd.read_csv("data/seller_a_parcel_ml.csv")
df["zone"] = df["zone"].astype("category")
print(df["zone"].dtype)
print("enable_categorical", True)
```

**Output**

```
category
enable_categorical True
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1–3** Cast `zone` to pandas `category` before passing to XGBoost in Colab with `enable_categorical=True`.
- **Line 4** Reminds learners of the library flag discussed on slides.

> <font color='green'>**Result**</font> Native categorical support avoids manual one-hot for low-cardinality zone.

<p align="center"><img src="images/03_distance_vs_hours.png" alt="Scatter distance versus delivery hours" width="900"></p>

### <font color='purple'>Quiz 3</font>

**Question:** High-cardinality categorical columns in boosting require what discipline?

**Options:**
- A) Careful encoding or native categorical support
- B) Deleting all numeric fields
- C) Removing the test fold
- D) Ignoring column dtypes

**Correct Answer:** A

**Explanation:**
- **A)** Correct: encoding or native categorical flags matter.
- **B)** Numeric features still carry signal.
- **C)** Test fold stays for honest scores.
- **D)** Dtypes should be chosen deliberately.

## <font color='blue'>Topic 4: Curves and LightGBM</font> `22 min`

> <font color='purple'>**What pattern in train versus validation curves signals overfit?**</font>

When train score keeps climbing but validation stalls, the model is memorizing train hubs. Arjun saw that shape after round forty on COD-heavy zones. Naming it helps the pod stop before over-promising.

### <font color='green'>Example: name the divergence pattern</font>

> <font color='purple'>**Which phrase flags overfitting on slides?**</font>

A one-line print pairs the curve pattern with the overfit label from slides.

```python
print("train_up_val_flat", "overfit_signal")
```

**Output**

```
train_up_val_flat overfit_signal
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** Labels the pattern Arjun saw after round 40.

> <font color='green'>**Result**</font> Mentors contrast **level-wise** XGBoost growth with **leaf-wise** LightGBM on the same slide.

<p align="center"><img src="images/04_train_test_split.png" alt="Train validation test row counts" width="900"></p>

### <font color='green'>Extending it: library comparison table</font>

| Library | Tree growth | Split finding |
|:--|:--|:--|
| XGBoost | Level-wise (by depth) | Exhaustive per level |
| LightGBM | Leaf-wise (best leaf) | Histogram-based, fast |

> <font color='green'>**Result**</font> Pick library for training budget and cardinality, not logo alone.

### <font color='purple'>Quiz 4</font>

**Question:** LightGBM is widely known for which tree growth strategy?

**Options:**
- A) Leaf-wise expansion of the best leaf
- B) No trees at all
- C) Only bagging without boosting
- D) Sorting the CSV by parcel_id

**Correct Answer:** A

**Explanation:**
- **A)** Correct: leaf-wise growth is the hallmark.
- **B)** Still tree ensembles.
- **C)** LightGBM also boosts.
- **D)** Sorting is not training.

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Should Arjun deploy the longest training run?**</font>

No. Stop on validation with early stopping, document subsample and `reg_lambda`, cast categoricals deliberately, and read diverging curves before alerts go live.

> <font color="red">**🎯 Instructor Note**</font> Reveal poll: stop on **validation** improvement stalling.

```python
print("tuning_ok", True)
```

**Output**

```
tuning_ok True
```

### <font color='green'>Outcome</font>

| | Long training run | Tuned with validation guardrails |
|:--|:--|:--|
| Training AUC | Kept climbing | Tracked but not the stop rule |
| Validation | Flat after round 40 | Drives early stop |
| Sampling | Default 1.0 | `subsample` 0.8 documented |
| Categorical zone | Treated as raw strings | `category` dtype plus flag in Colab |

> <font color='green'>**Therefore,**</font> Arjun ships the validation-selected round count, not the longest notebook cell output.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Train an XGBoost model with early stopping on a validation set | Pass `eval_set` and `early_stopping_rounds` in Colab XGBoost |
| Configure row sampling, column sampling and regularisation in a boosted ensemble | `subsample`, `colsample_bytree`, `reg_lambda` regularise each stage |
| Configure native categorical feature support in a gradient boosting library | Cast to pandas `category` and set `enable_categorical=True` in Colab |
| Diagnose an overfitting boosted model from diverging train and validation curves | Rising train with flat validation means pause boosting |
| Compare XGBoost and LightGBM on tree growth and split-finding strategy | Level-wise versus leaf-wise growth changes speed and shape |
| **Practical value** | Groww-style pod never deploys a booster whose validation curve already stalled |

---


# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
