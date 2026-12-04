# <font color='#1d4ed8'>Lecture Script: The Machine Learning Workflow</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Walk the full ML path | Describe the ML workflow from problem framing to evaluation | 30 |
| 2 | Label or no label | Distinguish supervised from unsupervised learning with examples | 26 |
| 3 | Prepare, split, train, check | Define the sequential steps of a reliable ML pipeline: prepare, split, train, and evaluate | 32 |
| 4 | One sklearn rhythm | Recognise the fit, transform, and predict pattern that scikit-learn tools share | 18 |
| — | Closing: Outcome & Summary | | 14 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 1 names every stage before code runs; Topic 3 spends time on split-then-scale order; Topic 4 shows `Pipeline` as the tidy version.

---
## <font color='blue'>Scenario</font>

| | **Before the workflow** | **After the workflow** |
|:--|:--|:--|
| **Desk** | PhonePe-style soundbox support guesses why QR payments fail | Same desk logs stages and holds out test rows |
| **Rows** | **120** invented payments in `data/merchant_qr_payments.csv` | Same sheet, but only **90** rows train and **30** test |
| **Pain** | Charts from the Blinkit SLA project showed *where* delays hurt, not *how* to train safely | Success rate **0.825** becomes a baseline, then test accuracy **0.900** after a proper pipeline |

> <font color="red">**🎯 Instructor Note**</font> PhonePe is only the setting; payments are invented for teaching. Upload `data/` in **Google Colab**. Fixed run date **4 December 2026**. Install once per notebook: `!pip install scikit-learn`.

---

## <font color='blue'>Problem Statement</font>

Analyst Meera predicted QR success on all **120** rows, scaled using the full table, and told merchants the model was “**95%** accurate.” Next day, live stalls with slow networks still failed because test rows had leaked into scaling, and nobody wrote down whether the task needed labels at all.

> <font color='purple'>**What ordered workflow turns a business worry into a fair train-test score without peeking at the final rows?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Before training, should feature scaling use **all 120 rows**, **train rows only**, **test rows only**, or **it does not matter**?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab**, **pandas** on cleaned exports, and **scikit-learn** for split, scale, cluster, and classify. You already filtered tables and ran end-to-end charts on delivery data; today those habits become a repeatable ML path.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | problem framing, baseline rate | Name the target and success measure before fitting |
| 2 | labels vs clusters | `success_flag` for supervised; `KMeans` without the label for unsupervised |
| 3 | `train_test_split`, `StandardScaler`, `LogisticRegression`, `accuracy_score` | Prepare on train, fit on train, score on test |
| 4 | `Pipeline` | `fit` learns, `transform` applies scaling, `predict` scores new rows |

---

## <font color='blue'>How: Walking Through the Soundbox Reliability Desk</font>

```mermaid
flowchart LR
    A["Topic 1<br>Frame to evaluate"] --> B["Topic 2<br>Supervised vs unsupervised"]
    B --> C["Topic 3<br>Prepare split train test"]
    C --> D["Topic 4<br>fit transform predict"]
    D --> E["Closing<br>Fair test score"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Walk the Full ML Path</font> `30 min`

> <font color='purple'>**After the Blinkit SLA diagnostic, what is the first written step before any model fits on soundbox payments?**</font>

### <font color='green'>Example: baseline on the labeled sheet</font>

> <font color='purple'>**How many payments are logged, and what share succeeded?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **120** rows and a success rate near **0.825**.

```python
import pandas as pd
df = pd.read_csv("data/merchant_qr_payments.csv")
print(len(df), round(df["success_flag"].mean(), 3))
```

**Output**

```
120 0.825
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** loads the invented merchant QR export you would upload from `data/`.
- **Line 3** counts rows and the mean of `success_flag`, the success baseline before modelling.

> <font color='green'>**Result**</font> **120** payments with **82.5%** success give a desk-readable starting point.

<p align="center"><img src="images/01_success_flag_counts.png" alt="Bar chart of failed versus successful payments totaling 120 rows with success rate 0.825" width="900"></p>

### <font color='green'>Extending it: name the five stages</font>

> <font color='purple'>**Which stage order will the desk post on the wall before split and train?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect the arrow chain ending with **evaluate** while row count stays **120**.

```python
import pandas as pd
df = pd.read_csv("data/merchant_qr_payments.csv")
stages = ["frame", "prepare", "split", "train", "evaluate"]
print(" -> ".join(stages), "rows", len(df))
```

**Output**

```
frame -> prepare -> split -> train -> evaluate rows 120
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 3** lists the workflow from problem framing through evaluation.
- **Line 4** prints the chain so mentors can compare learner chat answers.

> <font color='green'>**Result**</font> Framing and evaluation bookend the sheet before any algorithm runs.

<p align="center"><img src="images/06_workflow_row_funnel.png" alt="Line chart of row counts at All rows, After fillna, Train, and Test stages" width="900"></p>

### <font color='purple'>Quiz 1</font>

**Question:** Which order matches a reliable ML workflow on new payment data?

**Options:**
- A) train → frame → evaluate → split → prepare
- B) frame → prepare → split → train → evaluate
- C) evaluate → train → split → prepare → frame
- D) split → evaluate → frame → train → prepare

**Correct Answer:** B

**Explanation:**
- **A)** Training cannot run before the problem is framed and data prepared.
- **B)** Frame the target, clean features, hold out test rows, fit, then score fairly.
- **C)** Evaluation cannot happen before train and split exist.
- **D)** Splitting before framing risks choosing the wrong target column.

---

## <font color='blue'>Topic 2: Label or No Label</font> `26 min`

> <font color='purple'>**When Meera wants to predict `success_flag`, is that the same task as grouping merchants by amount and delay alone?**</font>

### <font color='green'>Example: supervised target named</font>

> <font color='purple'>**Which column is the label, and how many labeled rows exist?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect the label name `success_flag` and **120** labeled rows.

```python
import pandas as pd
df = pd.read_csv("data/merchant_qr_payments.csv")
print("supervised_label", df["success_flag"].name, "labeled_rows", len(df))
```

**Output**

```
supervised_label success_flag labeled_rows 120
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 3** prints the column name learners will predict in supervised learning.
- **Line 3** also counts rows with a known outcome.

> <font color='green'>**Result**</font> Predicting payment success is supervised because `success_flag` is known in history.

<p align="center"><img src="images/05_delay_amount_scatter.png" alt="Scatter of network delay versus txn amount with green successes and red failures" width="900"></p>

### <font color='green'>Extending it: unsupervised merchant bands</font>

> <font color='purple'>**If the desk only groups stalls by amount and delay, how many clusters appear without using `success_flag`?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **3** clusters when `n_clusters=3`.

```python
import pandas as pd
from sklearn.cluster import KMeans
df = pd.read_csv("data/merchant_qr_payments.csv")
feat = df[["txn_amount_inr", "network_delay_ms"]].fillna(df[["txn_amount_inr", "network_delay_ms"]].median())
km = KMeans(n_clusters=3, random_state=2611, n_init=10)
print("unsupervised_clusters", len(set(km.fit_predict(feat))))
```

**Output**

```
unsupervised_clusters 3
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 4** fills missing delay values before clustering.
- **Line 5–6** fits `KMeans` without `success_flag`, then counts distinct cluster ids.

> <font color='green'>**Result**</font> Three merchant bands emerge without a success label—useful for stocking soundboxes, not the same as predicting failure.

<p align="center"><img src="images/03_kmeans_cluster_sizes.png" alt="Bar chart of payment counts in each of three KMeans clusters" width="900"></p>

### <font color='purple'>Quiz 2</font>

**Question:** Which task is unsupervised on this sheet?

**Options:**
- A) Predict `success_flag` with past outcomes
- B) Report mean `txn_amount_inr` by `merchant_type`
- C) Plot delay against amount coloured by success
- D) Group rows by amount and delay with `KMeans` only

**Correct Answer:** D

**Explanation:**
- **A)** Uses a known label, so it is supervised.
- **B)** Descriptive aggregation, not a learning task here.
- **C)** Visualizes a label but does not train a cluster model.
- **D)** Clustering ignores `success_flag`, so it is unsupervised.

---

## <font color='blue'>Topic 3: Prepare, Split, Train, Check</font> `32 min`

> <font color='purple'>**Where should missing network delay values be filled, and when should rows be held out?**</font>

### <font color='green'>Example: split before fit</font>

> <font color='purple'>**After filling delay gaps with the column median, how many train and test rows print?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **90** train and **30** test with `test_size=0.25` and `random_state=2611`.

```python
import pandas as pd
from sklearn.model_selection import train_test_split
df = pd.read_csv("data/merchant_qr_payments.csv")
X = df[["txn_amount_inr", "hour_of_day", "weekend_flag", "network_delay_ms"]].fillna(df["network_delay_ms"].median())
y = df["success_flag"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=2611)
print(len(X_train), len(X_test))
```

**Output**

```
90 30
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 4** prepares numeric features and fills three missing delay cells.
- **Line 6** holds out **25%** as test data before any scaling or fitting.

> <font color='green'>**Result**</font> Ninety rows train; thirty stay untouched for the final accuracy check.

<p align="center"><img src="images/02_train_test_split_bar.png" alt="Bar chart comparing 90 training rows and 30 test rows" width="900"></p>

### <font color='green'>Extending it: train-only scaling and test score</font>

> <font color='purple'>**What test accuracy appears when the scaler learns only from train rows?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect test accuracy **0.900**; contrast with Meera’s leaked full-table scaling story.

```python
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
df = pd.read_csv("data/merchant_qr_payments.csv")
X = df[["txn_amount_inr", "hour_of_day", "weekend_flag", "network_delay_ms"]].fillna(df["network_delay_ms"].median())
tr, te, y_tr, y_te = train_test_split(X, df["success_flag"], test_size=0.25, random_state=2611)
pred = LogisticRegression(random_state=2611, max_iter=500).fit((sc:=StandardScaler()).fit_transform(tr), y_tr).predict(sc.transform(te))
print(round(accuracy_score(y_te, pred), 3))
```

**Output**

```
0.9
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 9** fits the scaler on train rows, transforms test rows with the same scaler, and fits logistic regression.
- **Line 10** prints accuracy on held-out labels only.

> <font color='green'>**Result**</font> Test accuracy **0.900** is lower than Meera’s inflated **95%** story when scaling cheats on all rows.

<p align="center"><img src="images/04_test_accuracy_bar.png" alt="Single green bar showing test accuracy 0.900" width="900"></p>

> <font color='#b45309'>**Common mistake**</font> Calling `fit_transform` on the full **120** rows before `train_test_split` lets test values shape the scaler—always split first, then prepare on train.

### <font color='purple'>Quiz 3</font>

**Question:** When should `train_test_split` run on this payment sheet?

**Options:**
- A) Before fitting the scaler or classifier
- B) After scaling all 120 rows together
- C) Only after test accuracy is printed
- D) Never, because 120 rows is too small

**Correct Answer:** A

**Explanation:**
- **A)** The holdout must exist before any step that learns from data.
- **B)** Scaling all rows leaks test information into preparation.
- **C)** Accuracy is the last step, not the first.
- **D)** A **25%** holdout on **120** rows is still a fair teaching split.

---

## <font color='blue'>Topic 4: One sklearn Rhythm</font> `18 min`

> <font color='purple'>**How do you keep scaling and prediction in one object so live stalls get the same steps as training?**</font>

### <font color='green'>Example: Pipeline fit and predict</font>

> <font color='purple'>**What three predictions print for the first test rows, and what test score follows?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect three ones in the sample and score **0.900** matching Topic 3.

```python
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
df = pd.read_csv("data/merchant_qr_payments.csv")
X = df[["txn_amount_inr", "hour_of_day", "weekend_flag", "network_delay_ms"]].fillna(df["network_delay_ms"].median())
tr, te, y_tr, y_te = train_test_split(X, df["success_flag"], test_size=0.25, random_state=2611)
pipe = Pipeline([("scale", StandardScaler()), ("clf", LogisticRegression(random_state=2611, max_iter=500))]).fit(tr, y_tr)
print(pipe.predict(te[:3]).tolist(), round(pipe.score(te, y_te), 3))
```

**Output**

```
[1, 1, 1] 0.9
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 9** chains scaler and classifier; chained `fit` learns both steps on train rows.
- **Line 10** `predict` applies transform-then-classify; `score` reports test accuracy.

> <font color='green'>**Result**</font> The same **fit → transform → predict** rhythm runs inside one `Pipeline` object.

### <font color='green'>Extending it: say the three verbs aloud</font>

> <font color='purple'>**Which verb learns parameters, which applies them, and which writes predictions?**</font>

#### <font color='#c2410c'>Logic Explanation</font>

- **`fit`** on train rows: the scaler stores means and scales; the classifier stores weights.
- **`transform`** on new rows: the scaler applies those stored numbers without re-learning.
- **`predict`** on new rows: the classifier outputs `0` or `1` for each payment.

> <font color='green'>**Result**</font> Mentors can trace any sklearn tool by asking which of the three verbs it exposes.

### <font color='purple'>Quiz 4</font>

**Question:** In `StandardScaler`, which call should use **only** training rows before scoring the test set?

**Options:**
- A) `transform` on test rows before any `fit`
- B) `predict` on train labels
- C) `fit` (or `fit_transform`) on training features
- D) `score` on the full 120-row table

**Correct Answer:** C

**Explanation:**
- **A)** `transform` without `fit` on train raises an error or mis-scales.
- **B)** `predict` is for models, not the scaler step alone.
- **C)** `fit` learns scale statistics from train rows only.
- **D)** Scoring on all rows hides generalization to new stalls.

---

## <font color='blue'>Closing: Outcome & Summary</font> `14 min`

Meera’s leak came from skipping the wall chart: frame the target, prepare on train, split early, fit, then evaluate on untouched rows.

> <font color='purple'>**1. What baseline success rate should the desk quote before modelling?**</font>

**82.5%** on all **120** rows (`success_flag` mean **0.825**).

> <font color='purple'>**2. Does the fair pipeline still score 0.900 on the 30-row test holdout?**</font>

```python
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
df = pd.read_csv("data/merchant_qr_payments.csv")
X = df[["txn_amount_inr", "hour_of_day", "weekend_flag", "network_delay_ms"]].fillna(df["network_delay_ms"].median())
tr, te, y_tr, y_te = train_test_split(X, df["success_flag"], test_size=0.25, random_state=2611)
pipe = Pipeline([("scale", StandardScaler()), ("clf", LogisticRegression(random_state=2611, max_iter=500))])
print(round(df["success_flag"].mean(), 3), len(tr), len(te), round(pipe.fit(tr, y_tr).score(te, y_te), 3))
```

**Output**

```
0.825 90 30 0.9
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 10** prints baseline rate, split sizes, and pipeline test score in one honest line.

### <font color='green'>Outcome</font>

| | Meera’s shortcut | Workflow desk |
|:--|:-:|:-:|
| Scaling data used | All **120** rows | **90** train rows only |
| Test rows respected | No | **30** held out |
| Reported test accuracy | ~**95%** (inflated) | **0.900** |

> <font color='green'>**Therefore,**</font> frame `success_flag`, separate supervised prediction from unlabeled clustering, split before scaling, then evaluate once on the holdout—the ordered path Meera skipped.

> <font color="red">**🎯 Instructor Note**</font> Poll answer: scale with **train rows only**. Next session you deepen splits and validation; keep test rows sealed until then.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Describe the ML workflow from problem framing to evaluation | Post **frame → prepare → split → train → evaluate** before any fit call. |
| Distinguish supervised from unsupervised learning with examples | `success_flag` prediction is supervised; amount-delay `KMeans` bands are unsupervised. |
| Define the sequential steps of a reliable ML pipeline: prepare, split, train, and evaluate | Median-fill delays, split **90/30**, fit on train, report **0.900** test accuracy. |
| Recognise the fit, transform, and predict pattern that scikit-learn tools share | `Pipeline` runs **fit** on train, **transform** inside steps, **predict** on new stalls. |
| **Practical value** | Soundbox support can ship a defensible score to merchants instead of a headline accuracy from leaky scaling. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.