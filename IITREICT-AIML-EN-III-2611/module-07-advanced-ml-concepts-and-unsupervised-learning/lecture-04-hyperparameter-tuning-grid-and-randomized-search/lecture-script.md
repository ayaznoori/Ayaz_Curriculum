# <font color='#1d4ed8'>Lecture Script: Hyperparameter Tuning: Grid and Randomized Search</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Parameters vs knobs | Distinguish parameters a model learns from hyperparameters you set | 30 |
| 2 | Grid search + CV | Tune models with grid search and cross-validation | 32 |
| 3 | Randomized search | Use randomized search when the grid is too large | 28 |
| 4 | Budget the search | Budget tuning effort against expected gain | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 1 stays quick on vocabulary; spend Topic 2 on the **9**-combo forest grid and **StratifiedKFold(5)** mean F1; Topic 4 contrasts **4** vs **20** grid combos before learners lock a setting for the readout.

---

## <font color='blue'>Scenario</font>

| Stage | **Zerodha-style** campus margin desk | What changes |
|:--|:--|:--|
| **Before lunch** | Risk lead Karan sets **max_depth=12** by hand because train F1 looked strong on forests and boosters | Alerts fire on calm accounts |
| **After CV tuning** | Same **120** rows in `data/zerodha_margin_accounts.csv` go through **GridSearchCV** on **margin_call_flag** | Depth and leaf size come from cross-validated F1, not a lucky train week |

Columns include **daily_pnl_pct**, **leverage_ratio**, **open_positions**, **tenure_days**, **volatility_30d**, and **margin_call_flag** — invented for teaching.

> <font color="red">**🎯 Instructor Note**</font> Zerodha is only the setting; accounts are invented for teaching. Upload `data/` in **Google Colab**. Fixed run date **4 December 2026**. Train slice is the first **72** rows; validation is rows **73–96** (**24** rows), same holdout habit as the bias–variance and boosting sessions.

---

## <font color='blue'>Problem Statement</font>

After gradient boosting hit strong train scores, Karan cranked every forest to **max_depth=12** without cross-validation. Validation recall on margin calls slipped while honest accounts got pinged—manual knobs felt fast until the desk reran five folds.

> <font color='purple'>**Which settings must be searched with cross-validation, when does a full grid become too heavy, and how do you stop tuning early?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: “For **max_depth**, trust **one train F1** or a **grid score averaged over five CV folds**?” Options: **one train F1**, **five-fold CV mean**, **test row 120 alone**.” Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab**, **pandas**, **scikit-learn** `GridSearchCV`, `RandomizedSearchCV`, `StratifiedKFold`, `RandomForestClassifier`, plus **`data/zerodha_margin_accounts.csv`** (**120** rows). You already compared forests and boosters, averaged **k-fold** scores on retention data, and picked metrics for rare positives—today you automate the knob search.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | `coef_` vs constructor args | Learned weights versus knobs you set before `fit` |
| 2 | `GridSearchCV` | Try every combo in a small grid |
| 3 | `RandomizedSearchCV` | Sample combos when the full grid explodes |
| 4 | combo counts × folds | Spend fits only while CV F1 still climbs |

---

## <font color='blue'>How: Walking Through the Margin Tuning Desk</font>

```mermaid
flowchart LR
    A["Topic 1<br>Knobs vs learned"] --> B["Topic 2<br>Grid + CV"]
    B --> C["Topic 3<br>Random search"]
    C --> D["Topic 4<br>Budget fits"]
    D --> E["Closing<br>Locked knob"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Parameters vs Knobs</font> `30 min`

> <font color='purple'>**Forests and boosters already expose depth and stage counts—what is learned inside `fit`, and what did Karan type before training?**</font>

### <font color='green'>Example: load margin labels</font>

> <font color='purple'>**How many accounts carry a margin call flag?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **120** rows and call rate about **0.383**.

```python
import pandas as pd
df = pd.read_csv("data/zerodha_margin_accounts.csv")
print(len(df), round(df["margin_call_flag"].mean(), 3))
```

**Output**

```
120 0.383
```

#### <font color='#c2410c'>Code Explanation</font>

- `read_csv` loads the invented Zerodha-style export.
- The mean of **margin_call_flag** is the share flagged for a call.

> <font color='green'>**Result**</font> About **38%** of accounts need a call—imbalanced enough to stratify folds later.

<p align="center"><img src="images/01_margin_call_share_bar.png" alt="Bar chart of no call versus margin call counts on 120 Zerodha-style campus accounts" width="900"></p>

### <font color='green'>Extending it: learned coefficient versus regularization knob</font>

> <font color='purple'>**Does `LogisticRegression` learn leverage's coefficient, or does it learn the `C` you pass in?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect a negative leverage coefficient near **-0.21** and default **C=1.0**.

```python
from sklearn.linear_model import LogisticRegression
f = ["daily_pnl_pct", "leverage_ratio", "open_positions", "tenure_days", "volatility_30d"]
tr = df.iloc[:72]
lr = LogisticRegression(max_iter=400, random_state=2623).fit(tr[f], tr["margin_call_flag"])
print(round(lr.coef_[0][1], 3), lr.C)
```

**Output**

```
-0.21 1.0
```

#### <font color='#c2410c'>Code Explanation</font>

- `coef_[0][1]` is the learned weight on **leverage_ratio** after `fit`.
- `C` stays **1.0** because you set it in the constructor—it is a hyperparameter.

> <font color='green'>**Result**</font> Coefficients move during training; **`C`** and **`max_depth`** are knobs you choose before `fit`.

### <font color='green'>Extending it: depth knob versus tree size</font>

> <font color='purple'>**If you raise `max_depth`, what happens to node count after `fit`?**</font>

```python
from sklearn.tree import DecisionTreeClassifier
a = DecisionTreeClassifier(max_depth=2, random_state=2623).fit(tr[f], tr["margin_call_flag"])
b = DecisionTreeClassifier(max_depth=12, random_state=2623).fit(tr[f], tr["margin_call_flag"])
print(a.get_params()["max_depth"], a.tree_.node_count)
print(b.get_params()["max_depth"], b.tree_.node_count)
```

**Output**

```
2 7
12 37
```

#### <font color='#c2410c'>Code Explanation</font>

- `max_depth` is fixed at **2** or **12** before training.
- `tree_.node_count` grows after `fit` because the tree learns where to split.

> <font color='green'>**Result**</font> Karan's mistake was treating a **hyperparameter** like a train-score trophy instead of a search target.

> <font color='#b45309'>**Common mistake**</font> Tuning on validation rows **73–96** while also quoting them in a slide—keep CV on all **120** rows for knob search unless the LO says otherwise.

<p align="center"><img src="images/02_tree_nodes_by_max_depth.png" alt="Bar chart of node_count after fit for max_depth hyperparameter values 2, 4, 8, and 12" width="900"></p>

### <font color='purple'>Quiz 1</font>

**Question:** Which item is a **hyperparameter** you set before `fit`?

**Options:**
- A) The split threshold inside tree node **4**
- B) `max_depth=2` in `DecisionTreeClassifier`
- C) `coef_` on **leverage_ratio** after logistic regression
- D) The majority vote on a forest prediction

**Correct Answer:** B

**Explanation:**
- **A)** Split thresholds are learned during training.
- **B)** **max_depth** is fixed in the constructor before `fit`.
- **C)** Coefficients are parameters learned from data.
- **D)** Votes are predictions, not settings.

---

## <font color='blue'>Topic 2: Grid Search + CV</font> `32 min`

> <font color='purple'>**You averaged five folds on fiber churn—how does `GridSearchCV` pick depth and leaf size for margin calls?**</font>

### <font color='green'>Example: small forest grid</font>

> <font color='purple'>**Which depth and leaf size win on mean CV F1?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **max_depth 8**, **min_samples_leaf 1**, mean F1 about **0.366**.

```python
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import GridSearchCV, StratifiedKFold
X = df[f]; y = df["margin_call_flag"]
cv = StratifiedKFold(5, shuffle=True, random_state=2623)
g = GridSearchCV(RandomForestClassifier(n_estimators=80, random_state=2623),
    {"max_depth": [3, 5, 8], "min_samples_leaf": [1, 3, 5]}, cv=cv, scoring="f1", n_jobs=1)
g.fit(X, y)
print(g.best_params_, round(g.best_score_, 3))
```

**Output**

```
{'max_depth': 8, 'min_samples_leaf': 1} 0.366
```

#### <font color='#c2410c'>Code Explanation</font>

- The grid lists **3×3** combos of depth and leaf size.
- `StratifiedKFold(5)` keeps call rate steady in each fold while scoring with **f1**.

> <font color='green'>**Result**</font> Cross-validated F1 peaks near **0.366** with a deeper forest than Karan's hand-tuned stump.

<p align="center"><img src="images/03_grid_cv_f1_by_depth.png" alt="Bar chart of best mean CV F1 near 0.366 for max_depth 8 after grid search on forest hyperparameters" width="900"></p>

### <font color='green'>Extending it: count grid trials</font>

> <font color='purple'>**How many parameter combos did this grid try?**</font>

```python
print(len(g.cv_results_["params"]), len(g.cv_results_["params"]) * 5)
```

**Output**

```
9 45
```

#### <font color='#c2410c'>Code Explanation</font>

- Nine combos times five folds equals **45** fits—small enough for a lunch-break search.

> <font color='green'>**Result**</font> Grid search is honest when the grid is small; each combo earns a CV mean before you pick `best_params_`.

### <font color='purple'>Quiz 2</font>

**Question:** `GridSearchCV` with `scoring="f1"` chooses hyperparameters using which scores?

**Options:**
- A) Train accuracy only
- B) Test row **120** alone
- C) One lucky validation slice without folds
- D) Mean cross-validated F1 across folds

**Correct Answer:** D

**Explanation:**
- **A)** Train-only scores overfit knobs.
- **B)** A single held-out row is not a metric.
- **C)** One slice is what CV averages away.
- **D)** CV mean F1 picks **`best_params_`**.

---

## <font color='blue'>Topic 3: Randomized Search</font> `28 min`

> <font color='purple'>**What if Karan lists six depths, five leaf sizes, and four forest sizes—can you still search before the market opens?**</font>

### <font color='green'>Example: wide grid cost</font>

> <font color='purple'>**How many fits would a full exhaustive grid need?**</font>

```python
d, l, t, folds = 6, 5, 4, 5
print(d * l * t, d * l * t * folds)
```

**Output**

```
120 600
```

#### <font color='#c2410c'>Code Explanation</font>

- Six depths, five leaves, four **`n_estimators`** values multiply to **120** combos.
- Each combo runs five folds—**600** fits before lunch is unrealistic.

> <font color='green'>**Result**</font> Exhaustive grid search blows the calendar when knobs multiply.

<p align="center"><img src="images/04_search_budget_fits.png" alt="Bar chart comparing 20, 45, 600, and 40 CV fit counts for tiny grid, session grid, wide grid, and randomized eight draws" width="900"></p>

### <font color='green'>Extending it: randomized sample</font>

> <font color='purple'>**How many fits does eight-draw randomized search use, and what CV F1 does it reach?**</font>

```python
from sklearn.model_selection import RandomizedSearchCV
r = RandomizedSearchCV(RandomForestClassifier(random_state=2623),
    {"max_depth": [3, 4, 5, 6, 8, 10], "min_samples_leaf": [1, 2, 3, 5, 8],
     "n_estimators": [60, 80, 100, 120]}, n_iter=8, cv=cv, scoring="f1", random_state=2623, n_jobs=1)
r.fit(X, y)
print(r.n_iter * 5, round(r.best_score_, 3))
```

**Output**

```
40 0.347
```

#### <font color='#c2410c'>Code Explanation</font>

- `n_iter=8` draws eight random combos from the wide list.
- **40** fits beat guessing while staying far below **600**.

> <font color='green'>**Result**</font> Randomized search explores a large space when a full grid is too heavy; revisit **`n_iter`** if CV F1 plateaus.

### <font color='purple'>Quiz 3</font>

**Question:** When is `RandomizedSearchCV` the better default?

**Options:**
- A) The full hyperparameter grid would need hundreds of CV fits
- B) You have only one numeric feature
- C) You already know the best depth without search
- D) Labels are missing from the CSV

**Correct Answer:** A

**Explanation:**
- **A)** Sampling trades completeness for time.
- **B)** Feature count does not force randomized search.
- **C)** Known best settings need no search.
- **D)** Labels are still required.

---

## <font color='blue'>Topic 4: Budget the Search</font> `20 min`

> <font color='purple'>**Does widening the grid from four to twenty combos buy enough CV F1 to justify the extra fits?**</font>

### <font color='green'>Example: stop when gains shrink</font>

> <font color='purple'>**What CV F1 do a four-combo grid and a twenty-combo grid report?**</font>

```python
s = GridSearchCV(RandomForestClassifier(n_estimators=60, random_state=2623),
    {"max_depth": [3, 5], "min_samples_leaf": [3, 5]}, cv=cv, scoring="f1", n_jobs=1)
w = GridSearchCV(RandomForestClassifier(n_estimators=60, random_state=2623),
    {"max_depth": [3, 4, 5, 6, 8], "min_samples_leaf": [1, 3, 5, 8]}, cv=cv, scoring="f1", n_jobs=1)
s.fit(X, y); w.fit(X, y)
print(len(s.cv_results_["params"]), round(s.best_score_, 3), len(w.cv_results_["params"]), round(w.best_score_, 3))
```

**Output**

```
4 0.243 20 0.346
```

#### <font color='#c2410c'>Code Explanation</font>

- The tiny grid tries **4** combos; the wider grid tries **20**.
- CV F1 climbs from **0.243** to **0.346**—worth documenting before adding more knobs.

> <font color='green'>**Result**</font> Budget tuning by tracking **Δ CV score per extra combo**; stop when gains no longer justify mentor time.

<p align="center"><img src="images/05_budget_cv_f1_gain.png" alt="Bar chart of best CV F1 rising from 0.243 with 4 combos to 0.346 with 20 combos" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** Karan has **0.346** CV F1 after twenty combos. What is the sensible next step?

**Options:**
- A) Retune on test rows **97–120** to push F1 higher
- B) Log the winner, ship **`best_params_`**, and stop unless business cost demands more
- C) Set every knob to `None` and refit without labels
- D) Delete validation rows **73–96** from the CSV

**Correct Answer:** B

**Explanation:**
- **A)** Test rows stay locked until knobs are fixed.
- **B)** Documented CV evidence is the analyst habit.
- **C)** Labels and knobs both matter.
- **D)** Removing rows breaks the protocol.

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Should Karan keep hand-picking depth from train F1 or ship the CV grid winner?**</font>

Ship the CV winner. Topic 1 separated learned **-0.21** leverage weight from the **`max_depth`** knob; Topic 2 locked **`{'max_depth': 8, 'min_samples_leaf': 1}`** at CV F1 **0.366** across nine combos; Topic 3 showed **600** exhaustive fits versus **40** randomized ones; Topic 4 proved a twenty-combo grid earned **+0.103** CV F1 over a four-combo pass.

> <font color="red">**🎯 Instructor Note**</font> Poll answer: trust the **mean of five CV folds** from grid search—not a single train F1 and not one held-out row.

```python
print("tuning_winner", g.best_params_["max_depth"], round(g.best_score_, 3))
```

**Output**

```
tuning_winner 8 0.366
```

#### <font color='#c2410c'>Code Explanation</font>

- The desk logs the CV-backed depth before touching locked test rows.

### <font color='green'>Outcome</font>

| Desk habit | Risky | Evidence-backed |
|:--|:-:|:-:|
| Train F1 only | Overfits **max_depth=12** | Pair with CV mean |
| Mega-grid by hand | **600** fits | Randomized **40** fits or a focused grid |
| Endless knobs | Mentor burnout | Stop near **0.346** when gains shrink |

> <font color='green'>**Therefore,**</font> Karan should publish the grid-search forest settings, note the fit budget, and only then read the locked test slice.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Distinguish parameters a model learns from hyperparameters you set | **`coef_`** moves in `fit`; **`max_depth`** and **`C`** are set before. |
| Tune models with grid search and cross-validation | Nine combos, five folds, winner depth **8** at F1 **0.366**. |
| Use randomized search when the grid is too large | **120** combos need **600** fits; eight draws use **40**. |
| Budget tuning effort against expected gain | Twenty combos lift CV F1 **0.243 → 0.346**; log when to stop. |
| **Practical value** | Margin desks stop alert storms driven by hand-tuned depth. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.