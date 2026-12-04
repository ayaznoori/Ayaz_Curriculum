# <font color='#1d4ed8'>Lecture Script: Classification Evaluation I: Confusion Matrix, Accuracy and Precision</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Build the matrix | Build and read a confusion matrix | 30 |
| 2 | Accuracy traps | Compute accuracy and recognise when it misleads | 28 |
| 3 | Precision and false alarms | Compute precision and connect it to the cost of false positives | 28 |
| 4 | Imbalanced validation | Evaluate a classifier on an imbalanced dataset | 24 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 2 spends time on why **0.75** accuracy loses to a “always legit” guess; Topic 4 keeps recall for the next session.

---

## <font color='blue'>Scenario</font>

**The risk:** An **Airtel-style** prepaid recharge desk must decide which high-amount top-ups get a fraud hold before money leaves the wallet. Risk lead Meera has **120** invented alert rows in `data/airtel_prepaid_alerts.csv`: amount, tenure, night flag, recent device swaps, and **fraud_flag**. A wrong “all clear” hurts revenue; a wrong hold blocks honest customers at checkout.

> <font color="red">**🎯 Instructor Note**</font> Airtel is only the setting; alerts are invented for teaching. Upload `data/` in **Google Colab**. Fixed run date **4 December 2026**. Train slice is the first **72** rows; validation is rows **73–96** (**24** rows), same holdout style as regression sessions.

---

## <font color='blue'>Problem Statement</font>

After you fit logistic regression and set a **0.5** probability cutoff last session, analyst Karthik pasted **accuracy** alone into the fraud brief. Leadership relaxed controls while three real fraud rows still landed in the “legit” column on validation.

> <font color='purple'>**How does a confusion matrix, accuracy, and precision grade fraud alerts on honest validation rows?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: “On **24** validation rows with few frauds, is high accuracy enough to ship?” Options: **yes**, **no — read the matrix**, **no — use R²**. Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab**, **pandas**, **scikit-learn** `LogisticRegression` and metrics, and **`data/airtel_prepaid_alerts.csv`** (**120** rows). You already trained on the first **72** rows; today every metric prints on the same **24** validation alerts at threshold **0.5**.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | `confusion_matrix` | Four outcome cells |
| 2 | `accuracy_score` | Share of all correct calls |
| 3 | precision formula | Trust when the model says fraud |
| 4 | class counts on validation | See imbalance before trusting accuracy |

---

## <font color='blue'>How: Walking Through the Fraud Scoreboard</font>

```mermaid
flowchart LR
    A["Topic 1<br>Build the matrix"] --> B["Topic 2<br>Accuracy traps"]
    B --> C["Topic 3<br>Precision"]
    C --> D["Topic 4<br>Imbalanced val"]
    D --> E["Closing<br>Honest brief"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Build the Matrix</font> `30 min`

> <font color='purple'>**You moved a probability cutoff last session. How do true and predicted fraud calls line up on validation?**</font>

### <font color='green'>Example: confusion matrix at 0.5</font>

> <font color='purple'>**What nested list prints for validation predictions?**</font>

$$\boxed{\text{Rows}=\text{actual fraud\_flag},\ \text{Columns}=\text{predicted fraud}}$$

> <font color='purple'>**Predict before running: What will happen?**</font>

```python
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix
df = pd.read_csv("data/airtel_prepaid_alerts.csv")
tr, va = df.iloc[:72], df.iloc[72:96]
f = ["amount_inr", "tenure_months", "is_night", "device_swaps_30d"]
m = LogisticRegression(max_iter=500, random_state=2611).fit(tr[f], tr["fraud_flag"])
pred = (m.predict_proba(va[f])[:, 1] >= 0.5).astype(int)
print(confusion_matrix(va["fraud_flag"], pred).tolist())
```

**Output**

```
[[17, 3], [3, 1]]
```

#### <font color='#c2410c'>Code Explanation</font>

- `fit` learns weights on **72** train alerts only.
- `predict_proba` gives fraud probability; **0.5** turns it into **0/1** calls.
- The outer list rows follow **actual** labels; inner entries are **predicted** counts.

> <font color='green'>**Result**</font> Four cells summarise hits and misses on **24** validation rows.

<p align="center"><img src="images/01_cm_cell_bars.png" alt="Bar chart of TN 17 FP 3 FN 3 TP 1 on validation fraud alerts" width="900"></p>

### <font color='green'>Extending it: name each cell</font>

> <font color='purple'>**What TN, FP, FN, and TP counts print in order?**</font>

```python
tn, fp, fn, tp = confusion_matrix(va["fraud_flag"], pred).ravel()
print(tn, fp, fn, tp)
```

**Output**

```
17 3 3 1
```

#### <font color='#c2410c'>Code Explanation</font>

- **TN**: legit alerts correctly cleared.
- **FP**: honest customers flagged (false alarm).
- **FN**: fraud missed (costly later).
- **TP**: fraud correctly held.

> <font color='green'>**Result**</font> Names turn the matrix into a desk story, not just numbers.

### <font color='purple'>Quiz 1</font>

**Question:** In this fraud desk, what is a false positive?

**Options:**
- A) Fraud that the model correctly holds
- B) Train row count
- C) Legit recharge flagged as fraud
- D) Night flag column

**Correct Answer:** C

**Explanation:**
- **A)** That is a true positive.
- **B)** Row counts are not FP.
- **C)** FP blocks a honest customer.
- **D)** `is_night` is an input feature.

## <font color='blue'>Topic 2: Accuracy Traps</font> `28 min`

> <font color='purple'>**If most validation rows are legit, can accuracy still look fine while fraud slips through?**</font>

### <font color='green'>Example: validation accuracy</font>

> <font color='purple'>**What accuracy prints at the 0.5 cutoff?**</font>

$$\boxed{\text{Accuracy}=\frac{TP+TN}{TP+TN+FP+FN}}$$

```python
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
df = pd.read_csv("data/airtel_prepaid_alerts.csv")
tr, va = df.iloc[:72], df.iloc[72:96]
f = ["amount_inr", "tenure_months", "is_night", "device_swaps_30d"]
pred = (LogisticRegression(max_iter=500, random_state=2611).fit(tr[f], tr["fraud_flag"]).predict_proba(va[f])[:, 1] >= 0.5).astype(int)
print(round(accuracy_score(va["fraud_flag"], pred), 3))
```

**Output**

```
0.75
```

#### <font color='#c2410c'>Code Explanation</font>

- Numerator **18** correct calls (**17+1**) of **24** rows.
- Denominator treats legit and fraud mistakes equally.

> <font color='green'>**Result**</font> **0.75** sounds decent until you compare it with a lazy baseline.

<p align="center"><img src="images/02_accuracy_vs_naive.png" alt="Bar chart model accuracy 0.75 versus always-legit baseline 0.833 on validation" width="900"></p>

### <font color='green'>Extending it: beat the always-legit guess</font>

> <font color='purple'>**Does the model beat guessing every row is legit?**</font>

```python
import pandas as pd
from sklearn.metrics import accuracy_score
from sklearn.linear_model import LogisticRegression
df = pd.read_csv("data/airtel_prepaid_alerts.csv")
va = df.iloc[72:96]
f = ["amount_inr", "tenure_months", "is_night", "device_swaps_30d"]
tr = df.iloc[:72]
pred = (LogisticRegression(max_iter=500, random_state=2611).fit(tr[f], tr["fraud_flag"]).predict_proba(va[f])[:, 1] >= 0.5).astype(int)
always_ok = [0] * len(va)
print(round(accuracy_score(va["fraud_flag"], pred), 3), round(accuracy_score(va["fraud_flag"], always_ok), 3))
```

**Output**

```
0.75 0.833
```

#### <font color='#c2410c'>Logic Explanation</font>

- **83.3%** of validation rows are legit, so “never hold” scores high without learning.
- The fitted model is **worse** on accuracy alone here.

> <font color='green'>**Result**</font> Accuracy misleads when fraud is rare and FN stay hidden inside TN mass.

### <font color='purple'>Quiz 2</font>

**Question:** When is headline accuracy most misleading?

**Options:**
- A) Balanced classes with clear separation
- B) Rare fraud and many legit rows
- C) Single feature column
- D) Fixed random seed

**Correct Answer:** B

**Explanation:**
- **A)** Accuracy can be informative when balanced.
- **B)** Majority-class guessing inflates accuracy.
- **C)** Feature count does not define imbalance.
- **D)** Seeds aid repeatability, not interpretation.

## <font color='blue'>Topic 3: Precision and False Alarms</font> `28 min`

> <font color='purple'>**When the model says “fraud”, how often is it right — and why do false alarms annoy customers?**</font>

### <font color='green'>Example: precision on validation</font>

> <font color='purple'>**What precision prints at 0.5?**</font>

$$\boxed{\text{Precision}=\frac{TP}{TP+FP}}$$

```python
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import precision_score
df = pd.read_csv("data/airtel_prepaid_alerts.csv")
tr, va = df.iloc[:72], df.iloc[72:96]
f = ["amount_inr", "tenure_months", "is_night", "device_swaps_30d"]
pred = (LogisticRegression(max_iter=500, random_state=2611).fit(tr[f], tr["fraud_flag"]).predict_proba(va[f])[:, 1] >= 0.5).astype(int)
print(round(precision_score(va["fraud_flag"], pred, zero_division=0), 3))
```

**Output**

```
0.25
```

#### <font color='#c2410c'>Code Explanation</font>

- Only **1** of **4** fraud calls was correct (**TP/(TP+FP) = 1/4**).
- Three holds were false alarms, which block checkout for honest users.

> <font color='green'>**Result**</font> Low precision means ops should not trust every “fraud” ping without review.

<p align="center"><img src="images/03_precision_alert_mix.png" alt="Stacked bar of 1 true fraud hold versus 3 false alarms among predicted fraud alerts" width="900"></p>

### <font color='green'>Extending it: cost of false positives</font>

> <font color='purple'>**How many false alarms sit inside predicted holds?**</font>

```python
import pandas as pd
from sklearn.metrics import confusion_matrix
from sklearn.linear_model import LogisticRegression
df = pd.read_csv("data/airtel_prepaid_alerts.csv")
tr, va = df.iloc[:72], df.iloc[72:96]
f = ["amount_inr", "tenure_months", "is_night", "device_swaps_30d"]
pred = (LogisticRegression(max_iter=500, random_state=2611).fit(tr[f], tr["fraud_flag"]).predict_proba(va[f])[:, 1] >= 0.5).astype(int)
_, fp, _, tp = confusion_matrix(va["fraud_flag"], pred).ravel()
print(fp, tp)
```

**Output**

```
3 1
```

#### <font color='#c2410c'>Logic Explanation</font>

- Each **FP** is a support ticket and a delayed recharge.
- Precision ties directly to that pain, not to overall row share.

> <font color='green'>**Result**</font> Quote precision when false alarms carry a customer cost.

### <font color='purple'>Quiz 3</font>

**Question:** Precision answers which business question?

**Options:**
- A) How many rows are legit overall
- B) How many fraud rows exist in train
- C) How often night flag is on
- D) When we hold, how often is it truly fraud

**Correct Answer:** D

**Explanation:**
- **A)** Class balance is separate from precision.
- **B)** Train counts do not define precision.
- **C)** Features are inputs, not the metric.
- **D)** Precision conditions on predicted fraud.

## <font color='blue'>Topic 4: Imbalanced Validation</font> `24 min`

> <font color='purple'>**Before trusting accuracy, how lopsided are fraud labels on the holdout slice?**</font>

### <font color='green'>Example: validation class counts</font>

> <font color='purple'>**How many fraud and legit labels sit on validation?**</font>

```python
import pandas as pd
df = pd.read_csv("data/airtel_prepaid_alerts.csv")
va = df.iloc[72:96]
print(int(va["fraud_flag"].sum()), int((va["fraud_flag"] == 0).sum()), round(va["fraud_flag"].mean(), 3))
```

**Output**

```
4 20 0.167
```

#### <font color='#c2410c'>Code Explanation</font>

- **4** fraud alerts of **24** rows (~**16.7%**) drive the imbalance.
- **20** legit rows dominate the accuracy denominator.

> <font color='green'>**Result**</font> Report class counts beside any single-number score.

<p align="center"><img src="images/04_val_class_balance.png" alt="Bar chart 20 legit versus 4 fraud validation alerts" width="900"></p>

### <font color='green'>Extending it: three-number validation brief</font>

> <font color='purple'>**What accuracy, precision, and fraud rate print together?**</font>

```python
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, precision_score
df = pd.read_csv("data/airtel_prepaid_alerts.csv")
tr, va = df.iloc[:72], df.iloc[72:96]
f = ["amount_inr", "tenure_months", "is_night", "device_swaps_30d"]
pred = (LogisticRegression(max_iter=500, random_state=2611).fit(tr[f], tr["fraud_flag"]).predict_proba(va[f])[:, 1] >= 0.5).astype(int)
print(round(accuracy_score(va["fraud_flag"], pred), 3), round(precision_score(va["fraud_flag"], pred, zero_division=0), 3), round(va["fraud_flag"].mean(), 3))
```

**Output**

```
0.75 0.25 0.167
```

#### <font color='#c2410c'>Code Explanation</font>

- Package **imbalance rate**, **accuracy**, and **precision** on the same validation slice.
- Next session adds recall and F1 when missed fraud is the pain point.

> <font color='green'>**Result**</font> An analyst-grade brief never hides the matrix behind one score.

<p align="center"><img src="images/05_metric_panel_bars.png" alt="Grouped bars for validation fraud rate 0.167 accuracy 0.75 and precision 0.25" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** On imbalanced validation, what should Karthik show first?

**Options:**
- A) Only train accuracy
- B) R² from a regression line
- C) Histogram of amount only
- D) Confusion matrix on holdout rows

**Correct Answer:** D

**Explanation:**
- **A)** Train scores skip honest holdout checks.
- **B)** R² belongs to regression targets.
- **C)** Amount spread alone skips prediction quality.
- **D)** Cells expose FN and FP hidden by accuracy.

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did Karthik need more than accuracy on imbalanced validation?**</font>

Yes. Topic 1 mapped **17+1** correct calls with **3+3** mistakes; Topic 2 showed **0.75** losing to **0.833** “always legit”; Topic 3 put precision at **0.25** with **3** false alarms; Topic 4 flagged **4/24** fraud rows before trusting one headline number.

> <font color="red">**🎯 Instructor Note**</font> Poll answer: **no — read the matrix** (and quote precision when holds annoy customers).

```python
print("validation_matrix_logged", True)
```

**Output**

```
validation_matrix_logged True
```

#### <font color='#c2410c'>Code Explanation</font>

- The desk logs matrix cells before the recall and F1 session.

### <font color='green'>Outcome</font>

| Brief slide | Misleading | Honest |
|:--|:-:|:-:|
| Accuracy alone | Hides FN behind TN | Matrix + class rate **0.167** |
| No precision | Ignores false alarms | Precision **0.25** with **3** FP |
| Train-only score | Optimistic | Same **24** validation rows |

> <font color='green'>**Therefore,**</font> Meera should ship a validation confusion matrix, report precision for hold decisions, and treat accuracy as a weak lone headline when fraud is rare.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Build and read a confusion matrix | Validation cells **[[17,3],[3,1]]** name TN/FP/FN/TP. |
| Compute accuracy and recognise when it misleads | **0.75** trails an **0.833** always-legit baseline. |
| Compute precision and connect it to the cost of false positives | Precision **0.25** means **3** false alarms per **4** holds. |
| Evaluate a classifier on an imbalanced dataset | **4** fraud of **24** validation rows — pair counts with metrics. |
| **Practical value** | Fraud desks defend customers and revenue with matrix-first reporting. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.