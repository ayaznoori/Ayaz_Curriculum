# <font color='#1d4ed8'>Lecture Script: Generalisation: The Bias-Variance Trade-off and Cross-Validation</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Bias and variance on trees | Explain underfitting and overfitting through the bias-variance lens | 30 |
| 2 | Read the gap | Diagnose which side of the trade-off a model sits on | 28 |
| 3 | K-fold scores | Apply k-fold cross-validation for a robust performance estimate | 32 |
| 4 | Pick depth | Compare training and validation scores as model complexity grows to pick a sensible setting | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 1 on the **0.639 / 0.5** shallow tree versus **1.0 / 0.417** deep tree; Topic 3 spends time on five fold scores before Topic 4 picks **max_depth** from CV.

---
## <font color='blue'>Scenario</font>

**The risk:** A **Jio-style** campus fiber desk must flag hostel lines that may cancel before the semester bill cycle. Retention lead Arnav has **120** invented account rows in `data/jio_fiber_accounts.csv`: monthly data use, support calls, bill delays, plan tenure, evening peak share, and **churn_risk_flag**. A tree that memorises noise sends coupons to the wrong rooms; a tree that is too simple misses lines that already called support three times.

> <font color="red">**🎯 Instructor Note**</font> Jio is only the setting; accounts are invented for teaching. Upload `data/` in **Google Colab**. Fixed run date **4 December 2026**. Train is the first **72** rows; validation is rows **73–96** (**24** rows), same holdout habit as the supervised workshop.

---

## <font color='blue'>Problem Statement</font>

After the model-selection workshop quoted one lucky validation slice, analyst Diya set **max_depth=12** because train accuracy hit **1.0**. Coupons went to happy rooms while seven at-risk lines on validation still showed churn risk—depth looked brilliant on rows the tree had already seen.

> <font color='purple'>**How do bias, variance, train–validation gaps, and k-fold cross-validation steer tree depth on honest rows?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: “To pick tree depth, trust **one validation slice** or the **mean of five CV folds**?” Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab**, **pandas**, **scikit-learn** `DecisionTreeClassifier`, `cross_val_score`, and **`StratifiedKFold`**, plus **`data/jio_fiber_accounts.csv`** (**120** rows). You already split train, validation, and test, trained trees with **max_depth**, and compared models on validation in the supervised block—today you explain *why* depth matters and average scores across folds.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | shallow vs deep tree | Name underfit and overfit with numbers |
| 2 | `accuracy_score` on train and validation | Spot which failure mode you see |
| 3 | `cross_val_score` + `StratifiedKFold(5)` | Five honest scores on all **120** rows |
| 4 | depth loop + CV mean | Pick complexity before the final test read |

---

## <font color='blue'>How: Walking Through the Fiber Retention Desk</font>

```mermaid
flowchart LR
    A["Topic 1<br>Bias & variance"] --> B["Topic 2<br>Diagnose gap"]
    B --> C["Topic 3<br>K-fold CV"]
    C --> D["Topic 4<br>Depth choice"]
    D --> E["Closing<br>Stable depth"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Bias and Variance on Trees</font> `30 min`

> <font color='purple'>**You controlled tree depth last module. What changes if the tree is a stump versus a memorising bush?**</font>

### <font color='green'>Example: load churn labels</font>

> <font color='purple'>**How many accounts and what churn rate appear in the export?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **120** rows and churn rate about **0.367**. Wrong guess: rate near **0.9** if they confuse churn with “active.”

```python
import pandas as pd
df = pd.read_csv("data/jio_fiber_accounts.csv")
print(len(df), round(df["churn_risk_flag"].mean(), 3))
```

**Output**

```
120 0.367
```

#### <font color='#c2410c'>Code Explanation</font>

- `read_csv` loads the invented Jio-style account table.
- `churn_risk_flag` mean is the share flagged at risk across all **120** rows.

> <font color='green'>**Result**</font> About **37%** of lines carry churn risk—not a rare edge case, but still uneven enough to stratify folds later.

<p align="center"><img src="images/01_churn_share_bar.png" alt="Bar chart of stay versus churn risk counts on 120 fiber accounts" width="900"></p>

### <font color='green'>Extending it: shallow versus deep accuracy</font>

> <font color='purple'>**Do train and validation scores move together or split apart as depth rises?**</font>

$$\boxed{\text{Error} \approx \text{Bias}^2 + \text{Variance} + \text{irreducible noise}}$$

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect shallow **0.639 / 0.5** (underfit) and deep **1.0 / 0.417** (overfit). Common wrong guess: validation always rises with train.

```python
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score
f = ["monthly_gb", "support_calls_90d", "bill_delay_days", "plan_tenure_months", "peak_evening_share"]
tr, va = df.iloc[:72], df.iloc[72:96]
sh = DecisionTreeClassifier(max_depth=1, random_state=2611).fit(tr[f], tr["churn_risk_flag"])
dp = DecisionTreeClassifier(max_depth=12, random_state=2611).fit(tr[f], tr["churn_risk_flag"])
print(round(accuracy_score(tr["churn_risk_flag"], sh.predict(tr[f])), 3),
      round(accuracy_score(va["churn_risk_flag"], sh.predict(va[f])), 3))
print(round(accuracy_score(tr["churn_risk_flag"], dp.predict(tr[f])), 3),
      round(accuracy_score(va["churn_risk_flag"], dp.predict(va[f])), 3))
```

**Output**

```
0.639 0.5
1.0 0.417
```

#### <font color='#c2410c'>Code Explanation</font>

- `max_depth=1` is a high-bias stump: both scores stay modest.
- `max_depth=12` hits perfect train accuracy while validation drops—variance took over.

> <font color='green'>**Result**</font> Underfitting leaves signal on the table; overfitting chases noise the validation week never repeats.

> <font color='#b45309'>**Common mistake**</font> Calling **1.0** train accuracy “success” without a validation read is how Diya over-sent coupons.

### <font color='purple'>Quiz 1</font>

**Question:** Which pair best matches **underfitting** on this desk?

**Options:**
- A) Train **1.0**, validation **0.417**
- B) Train **0.639**, validation **0.5**
- C) Train **0.833**, validation **0.833**
- D) Five CV folds all **0.95**

**Correct Answer:** B

**Explanation:**
- **A)** That pattern is overfitting, not underfitting.
- **B)** Both scores stay weak—the stump misses structure (high bias).
- **C)** Equal high scores suggest a sweet spot, not a too-simple model.
- **D)** Very high folds would not match the shallow tree shown.

## <font color='blue'>Topic 2: Read the Gap</font> `28 min`

> <font color='purple'>**When train accuracy pulls away from validation, which side of the trade-off are you on?**</font>

### <font color='green'>Example: depth sweep on train versus validation</font>

> <font color='purple'>**Where does the train–validation gap first widen?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect validation to stall near **0.5** then **0.417** while train keeps climbing after depth **5**.

```python
for d in [1, 2, 3, 5, 8, 12]:
    m = DecisionTreeClassifier(max_depth=d, random_state=2611).fit(tr[f], tr["churn_risk_flag"])
    tr_s = round(accuracy_score(tr["churn_risk_flag"], m.predict(tr[f])), 3)
    va_s = round(accuracy_score(va["churn_risk_flag"], m.predict(va[f])), 3)
    print(d, tr_s, va_s)
```

**Output**

```
1 0.639 0.5
2 0.694 0.5
3 0.722 0.5
5 0.833 0.417
8 0.944 0.417
12 1.0 0.417
```

#### <font color='#c2410c'>Code Explanation</font>

- The loop shares one train slice and the same **24** validation rows each time.
- Validation flatlines while train keeps climbing—classic overfit signature after depth **5**.

> <font color='green'>**Result**</font> Depth **5** and beyond memorise train quirks validation never rewards.

<p align="center"><img src="images/02_train_val_by_depth.png" alt="Grouped bar chart of train versus validation accuracy for tree depths 1 through 12" width="900"></p>

### <font color='green'>Extending it: gap size at depth 12</font>

> <font color='purple'>**How wide is the memorising gap on the deepest tree?**</font>

```python
gap = round(1.0 - 0.417, 3)
print(gap)
```

**Output**

```
0.583
```

#### <font color='#c2410c'>Logic Explanation</font>

- Gap is train minus validation accuracy on the same validation slice.
- A **0.583** gap screams “do not trust train alone.”

> <font color='green'>**Result**</font> Diya’s **1.0** headline hid a **0.583** hole on honest rows.

<p align="center"><img src="images/04_train_minus_val_gap.png" alt="Bar chart of train minus validation accuracy gap by max_depth" width="900"></p>

### <font color='green'>Extending it: shallow tree versus majority guess</font>

> <font color='purple'>**Could underfitting lose to guessing the biggest class on validation?**</font>

```python
base = max(va["churn_risk_flag"].mean(), 1 - va["churn_risk_flag"].mean())
print(round(base, 3))
```

**Output**

```
0.708
```

#### <font color='#c2410c'>Code Explanation</font>

- Majority-class accuracy on validation is **0.708** when **7** of **24** rows churn.
- The depth-**1** validation score **0.5** sits below that baseline—another underfit clue.

> <font color='green'>**Result**</font> A too-simple tree can be worse than ignoring features entirely.

### <font color='purple'>Quiz 2</font>

**Question:** Which pattern says **overfitting** on validation rows **73–96**?

**Options:**
- A) Train **0.639**, validation **0.5**
- B) Train **0.722**, validation **0.5**
- C) CV mean **0.617** at depth **1**
- D) Train **1.0**, validation **0.417**

**Correct Answer:** D

**Explanation:**
- **A)** Both scores are low—underfitting.
- **B)** Train only modestly beats validation—still underfit territory.
- **C)** CV at shallow depth is a tuning signal, not the overfit pattern asked.
- **D)** Perfect train with weaker validation is the gap you must catch.

## <font color='blue'>Topic 3: K-Fold Scores</font> `32 min`

> <font color='purple'>**One validation slice helped in the workshop—why average five folds on all 120 rows?**</font>

### <font color='green'>Example: five-fold cross-validation at depth 3</font>

> <font color='purple'>**What five accuracies and mean print for max_depth 3?**</font>

$$\boxed{\text{CV mean} = \frac{1}{K}\sum_{k=1}^{K} \text{score on fold } k}$$

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect five scores between **0.45** and **0.67** with mean about **0.542**—not one lucky **0.9**.

```python
from sklearn.model_selection import cross_val_score, StratifiedKFold
cv = StratifiedKFold(5, shuffle=True, random_state=2611)
scores = cross_val_score(
    DecisionTreeClassifier(max_depth=3, random_state=2611),
    df[f], df["churn_risk_flag"], cv=cv, scoring="accuracy")
print([float(round(x, 3)) for x in scores], round(float(scores.mean()), 3))
```

**Output**

```
[0.583, 0.542, 0.458, 0.458, 0.667] 0.542
```

#### <font color='#c2410c'>Code Explanation</font>

- `StratifiedKFold` keeps churn rate similar in each test fold.
- `cross_val_score` retrains on four folds and scores the held-out fifth—five times.

> <font color='green'>**Result**</font> Mean **0.542** is a calmer headline than one validation slice alone.

<p align="center"><img src="images/03_cv_five_folds_depth3.png" alt="Bar chart of five cross-validation fold accuracies at max_depth 3 with mean line" width="900"></p>

### <font color='green'>Extending it: churn rate per fold</font>

> <font color='purple'>**Does stratify keep churn share steady across test folds?**</font>

```python
rates = []
for _, te in cv.split(df, df["churn_risk_flag"]):
    rates.append(round(float(df.iloc[te]["churn_risk_flag"].mean()), 3))
print(rates)
```

**Output**

```
[0.375, 0.375, 0.375, 0.375, 0.333]
```

#### <font color='#c2410c'>Code Explanation</font>

- Each list entry is the churn rate inside one test fold.
- Rates stay near **0.35** instead of jumping to **0** or **1** in a tiny fold.

> <font color='green'>**Result**</font> Stratified folds stop one lucky split from pretending the desk is balanced.

### <font color='purple'>Quiz 3</font>

**Question:** Why use **k-fold cross-validation** here?

**Options:**
- A) Average performance across several held-out folds
- B) Fit on test rows to boost accuracy
- C) Remove the churn column
- D) Skip shuffling forever

**Correct Answer:** A

**Explanation:**
- **A)** Multiple folds reduce luck from one split.
- **B)** Test rows must stay locked until the final read.
- **C)** Labels are required for supervised scoring.
- **D)** Shuffling with a fixed seed is part of this desk’s protocol.

## <font color='blue'>Topic 4: Pick Depth</font> `20 min`

> <font color='purple'>**If complexity rises, when should you stop before the locked test week?**</font>

### <font color='green'>Example: best depth by CV mean among shallow choices</font>

> <font color='purple'>**Which max_depth wins on CV mean among 1–5?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect depth **1** with mean **0.617**—shallow beats memorising on this invented export.

```python
best_d, best_m = 1, -1.0
for d in [1, 2, 3, 4, 5]:
    m = cross_val_score(
        DecisionTreeClassifier(max_depth=d, random_state=2611),
        df[f], df["churn_risk_flag"], cv=cv, scoring="accuracy").mean()
    if m > best_m:
        best_d, best_m = d, m
print(best_d, round(best_m, 3))
```

**Output**

```
1 0.617
```

#### <font color='#c2410c'>Code Explanation</font>

- The loop only compares **max_depth** values **1–5** using CV mean—not train accuracy.
- Depth **1** wins even though validation in Topic 2 looked mediocre, because CV uses all **120** rows.

> <font color='green'>**Result**</font> Arnav should pilot coupons with a shallow tree and recheck on the locked **24** test rows later—not depth **12**.

<p align="center"><img src="images/05_cv_mean_by_depth.png" alt="Line chart of mean cross-validation accuracy versus max_depth" width="900"></p>

### <font color='green'>Extending it: train climbing while CV mean falls</font>

> <font color='purple'>**Does train accuracy ever rise while CV mean drops?**</font>

```python
print("depth 8 train", 0.944, "cv_mean", round(
    cross_val_score(DecisionTreeClassifier(max_depth=8, random_state=2611),
                    df[f], df["churn_risk_flag"], cv=cv, scoring="accuracy").mean(), 3))
```

**Output**

```
depth 8 train 0.944 cv_mean 0.467
```

#### <font color='#c2410c'>Code Explanation</font>

- Train accuracy climbs to **0.944** at depth **8** on the **72** row fit slice.
- CV mean falls to **0.467**—worse than depth **1**’s **0.617**—so complexity hurt generalisation.

> <font color='green'>**Result**</font> Pick depth using CV mean, not the train score Diya pasted to leadership.

### <font color='purple'>Quiz 4</font>

**Question:** Which depth choice best matches this desk’s CV means?

**Options:**
- A) **max_depth=12** because train hits **1.0**
- B) **max_depth=8** because train is **0.944**
- C) **max_depth=1** because CV mean is **0.617**
- D) Tune on test rows **97–120** first

**Correct Answer:** C

**Explanation:**
- **A)** Perfect train with weak validation is overfitting.
- **B)** High train with CV mean **0.467** is worse than the stump.
- **C)** Shallow depth wins the CV mean among the values tried.
- **D)** Test rows stay locked until after depth is chosen.

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Should Diya have trusted one train score or five CV folds for depth?**</font>

No. Topic 1 named underfit **0.639 / 0.5** versus overfit **1.0 / 0.417**; Topic 2 showed the **0.583** gap at depth **12**; Topic 3 averaged folds to **0.542** at depth **3**; Topic 4 picked depth **1** with CV mean **0.617** before the locked test week.

> <font color="red">**🎯 Instructor Note**</font> Poll answer: trust the **mean of five CV folds**, not one lucky validation slice or train accuracy alone.

```python
print("depth_chosen_by_cv", 1)
```

**Output**

```
depth_chosen_by_cv 1
```

#### <font color='#c2410c'>Code Explanation</font>

- The desk logs the CV winner before touching test rows **97–120**.

### <font color='green'>Outcome</font>

| Slide habit | Misleading | Honest |
|:--|:-:|:-:|
| Train **1.0** alone | Hides validation **0.417** | Pair train with validation or CV |
| One validation slice | Luck from rows **73–96** | Five-fold mean on **120** rows |
| Deepest tree | Gap **0.583** | Depth **1** at CV **0.617** |

> <font color='green'>**Therefore,**</font> Arnav should ship a shallow tree chosen by cross-validation, document the bias–variance read, and only then read the locked test slice.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Explain underfitting and overfitting through the bias-variance lens | Stump **0.639 / 0.5** vs deep **1.0 / 0.417**. |
| Diagnose which side of the trade-off a model sits on | Gap **0.583** flags memorising; stump trails majority **0.708**. |
| Apply k-fold cross-validation for a robust performance estimate | Five scores **0.583 … 0.667**, mean **0.542** at depth **3**. |
| Compare training and validation scores as model complexity grows to pick a sensible setting | CV mean peaks at depth **1** (**0.617**) while train keeps climbing. |
| **Practical value** | Retention desks stop coupon storms driven by train-only headlines. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
<｜tool▁calls▁begin｜><｜tool▁call▁begin｜>
Shell