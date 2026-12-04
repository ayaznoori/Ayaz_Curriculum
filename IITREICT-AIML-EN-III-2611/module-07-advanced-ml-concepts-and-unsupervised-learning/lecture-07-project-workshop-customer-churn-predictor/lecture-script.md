# <font color='#1d4ed8'>Lecture Script: Project Workshop: Customer-Churn Predictor</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Wire the churn pipeline | Build a customer churn pipeline end to end: prepare features, train, and tune models | 30 |
| 2 | Tune and compare fairly | Compare tuned models fairly and select one with evidence | 32 |
| 3 | Cutoff and rank at risk | Weigh catching more churners against raising false alarms when choosing a model; Produce a ranked list of customers most at risk of leaving | 30 |
| 4 | Ship the recommendation | Present the final model choice as a structured recommendation | 18 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 1 locks **72 / 24 / 24** splits; Topic 2 runs two small grids; Topic 3 picks cutoff **0.35** after the **0.25** vs **0.55** trade-off; Topic 4 pastes test recall **0.625** with **n=24**.

---

## <font color='blue'>Scenario</font>

Monday stand-up at a **Netflix India-style** campus retention desk: Isha pastes three Colab links — an untuned forest, a booster with hand-picked depth, and k-means segment labels from last week's reseller sheet. Leadership still wants one ranked save list before Friday's coupon blast.

The invented export has **120** member rows in `data/netflix_subscription_members.csv` with watch time, login gaps, plan tier, and **churn_flag**.

> <font color="red">**🎯 Instructor Note**</font> Netflix is only the setting; members are invented for teaching. Upload `data/` in **Google Colab**. Fixed run date **4 December 2026**. Stratified split seed **2624** gives train **72**, validation **24**, test **24**.

---

## <font color='blue'>Problem Statement</font>

Isha quoted **100%** train accuracy from a deep forest while loyal binge members received “come back” texts. Two actual churners never appeared in the training slice she tuned by hand.

> <font color='purple'>**How do you build one churn pipeline, tune and compare models fairly, slide the cutoff between recall and precision, rank at-risk members, and ship one recommendation?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: “For a save campaign, prefer cutoff **0.25** (more churners caught, more false alarms) or **0.55** (fewer false alarms, more churners missed)?” Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab**, **pandas**, **scikit-learn** `Pipeline`, `ColumnTransformer`, `GridSearchCV`, `StratifiedKFold`, `RandomForestClassifier`, `GradientBoostingClassifier`, `LogisticRegression`, plus **`data/netflix_subscription_members.csv`**. You already grid-searched forests on margin accounts, compared candidates on validation recall at the Zomato partner desk, and read precision beside recall on prepaid alerts.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | `Pipeline`, `ColumnTransformer` | One prep path from CSV to fitted model |
| 2 | `GridSearchCV`, `StratifiedKFold` | Tune two families on the same train folds |
| 3 | `predict_proba`, cutoff loop | Trade recall for precision, then rank risk |
| 4 | formatted print | One leadership sentence with test size |

---

## <font color='blue'>How: Walking Through the Retention Workshop Lane</font>

```mermaid
flowchart LR
    A["Topic 1<br>Churn pipeline"] --> B["Topic 2<br>Tune & compare"]
    B --> C["Topic 3<br>Cutoff & rank"]
    C --> D["Topic 4<br>Recommendation"]
    D --> E["Closing<br>Ship gbm"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Wire the Churn Pipeline</font> `30 min`

> <font color='purple'>**You stratified partner SLA rows before comparing trees. What is the first object that keeps scaling and the classifier together on member churn?**</font>

### <font color='green'>Example: load member labels</font>

> <font color='purple'>**How many rows and what churn rate print?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **120** rows and churn rate **0.35**.

```python
import pandas as pd
from sklearn.model_selection import train_test_split
df = pd.read_csv("data/netflix_subscription_members.csv")
TARGET = "churn_flag"
print("rows", len(df), "churn_rate", round(df[TARGET].mean(), 3))
```

**Output**

```
rows 120 churn_rate 0.35
```

#### <font color='#c2410c'>Code Explanation</font>

- `read_csv` loads the invented retention export.
- **churn_flag** is **1** when a member cancelled or downgrade-risked in the story window.
- rate **0.35** is imbalanced enough to stratify splits.

> <font color='green'>**Result**</font> The desk works on **120** members with about **35%** marked as churners.

<p align="center"><img src="images/01_churn_rate_bar.png" alt="Bar chart of churn_flag rate near 0.35 on 120 Netflix-style member rows" width="900"></p>

### <font color='green'>Extending it: stratified train, validation, and test</font>

> <font color='purple'>**What split sizes print with seed 2624?**</font>

```python
train, test = train_test_split(df, test_size=0.2, random_state=2624, stratify=df[TARGET])
train, val = train_test_split(train, test_size=0.25, random_state=2624, stratify=train[TARGET])
print("train", len(train), "val", len(val), "test", len(test))
```

**Output**

```
train 72 val 24 test 24
```

#### <font color='#c2410c'>Code Explanation</font>

- stratify keeps churn rates similar across slices.
- seed **2624** reproduces the partner workshop split habit.
- test stays untouched until Topic 4.

> <font color='green'>**Result**</font> **72** rows will fit every pipeline before validation gates the pick.

<p align="center"><img src="images/02_split_sizes_bar.png" alt="Bar chart of train 72 validation 24 and test 24 rows after stratified split" width="900"></p>

### <font color='green'>Extending it: shared prep and a baseline pipeline</font>

> <font color='purple'>**What validation recall and precision print for logistic regression inside one Pipeline?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect validation recall near **0.444** — a sanity baseline before tuning.

```python
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import precision_score, recall_score
NUM = ["monthly_watch_hours", "days_since_login", "profile_count", "promo_months_used", "tenure_months", "weekend_share"]
pre = ColumnTransformer([("num", StandardScaler(), NUM), ("cat", OneHotEncoder(drop="first", handle_unknown="ignore"), ["plan_tier"])])
base = Pipeline([("pre", pre), ("clf", LogisticRegression(max_iter=500, random_state=2624))])
base.fit(train, train[TARGET]); pv = base.predict(val)
print("logit_val_recall", round(recall_score(val[TARGET], pv), 3), "prec", round(precision_score(val[TARGET], pv), 3))
```

**Output**

```
logit_val_recall 0.444 prec 0.5
```

#### <font color='#c2410c'>Code Explanation</font>

- numeric viewing habits scale; **plan_tier** one-hot encodes without leaking test rows.
- `Pipeline` ensures validation predictions use train-fitted prep only.
- recall **0.444** sets the bar tuned models must beat fairly.

> <font color='green'>**Result**</font> End-to-end prep plus train is wired; tuning lands in Topic 2 on the same **pre** object.

### <font color='purple'>Quiz 1</font>

**Question:** What must stay identical when you compare churn models fairly?

**Options:**
- A) A different train slice for each algorithm
- B) Test labels inside the grid search folds
- C) The validation metric chosen after peeking at test
- D) Train and validation rows plus the same preprocessing pipeline

**Correct Answer:** D

**Explanation:**
- **A)** Different slices make scores incomparable.
- **B)** Test rows must stay locked outside tuning.
- **C)** Pick rules on validation, not test.
- **D)** Shared rows and prep are the fair baseline.

---

## <font color='blue'>Topic 2: Tune and Compare Fairly</font> `32 min`

> <font color='purple'>**Karan grid-searched forest depth on margin calls. How do you tune both a forest and a booster on the same member train folds?**</font>

### <font color='green'>Example: grid-search the forest</font>

> <font color='purple'>**Which depth and leaf size win on mean CV F1?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **max_depth 8** and **min_samples_leaf 1** with CV F1 about **0.287**.

```python
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import GridSearchCV, StratifiedKFold
cv = StratifiedKFold(5, shuffle=True, random_state=2624)
gf = GridSearchCV(RandomForestClassifier(n_estimators=80, random_state=2624),
    {"max_depth": [3, 5, 8], "min_samples_leaf": [1, 3]}, cv=cv, scoring="f1", n_jobs=1)
pf = Pipeline([("pre", pre), ("clf", gf)])
pf.fit(train, train[TARGET])
print(pf.named_steps["clf"].best_params_, round(pf.named_steps["clf"].best_score_, 3))
```

**Output**

```
{'max_depth': 8, 'min_samples_leaf': 1} 0.287
```

#### <font color='#c2410c'>Code Explanation</font>

- six depth-by-leaf combos each earn a five-fold mean **f1** on train only.
- the forest keeps **80** trees; only depth and leaf knobs move.
- CV F1 **0.287** is the forest's honest tuning score before validation.

> <font color='green'>**Result**</font> The forest's knobs come from cross-validation, not Isha's hand-picked depth.

### <font color='green'>Extending it: grid-search gradient boosting</font>

> <font color='purple'>**Which stage count and depth win for the booster?**</font>

```python
from sklearn.ensemble import GradientBoostingClassifier
gg = GridSearchCV(GradientBoostingClassifier(random_state=2624),
    {"n_estimators": [60, 100], "max_depth": [2, 3]}, cv=cv, scoring="f1", n_jobs=1)
pg = Pipeline([("pre", pre), ("clf", gg)])
pg.fit(train, train[TARGET])
print(pg.named_steps["clf"].best_params_, round(pg.named_steps["clf"].best_score_, 3))
```

**Output**

```
{'max_depth': 2, 'n_estimators': 60} 0.582
```

#### <font color='#c2410c'>Code Explanation</font>

- a **2×2** grid keeps the workshop runnable in one cell block.
- mean CV F1 **0.582** beats the forest's **0.287** during search.
- best knobs still must pass the validation gate next.

> <font color='green'>**Result**</font> Two tuned families are ready for the same validation slice.

### <font color='green'>Extending it: validation scoreboard</font>

> <font color='purple'>**Which tuned model wins on validation recall?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **gbm** to tie or beat forest on recall; both beat logit.

```python
pipe_f = Pipeline([("pre", pre), ("clf", pf.named_steps["clf"].best_estimator_)])
pipe_g = Pipeline([("pre", pre), ("clf", pg.named_steps["clf"].best_estimator_)])
pipe_f.fit(train, train[TARGET]); pipe_g.fit(train, train[TARGET]); win = pipe_g
for tag, pipe in [("forest", pipe_f), ("gbm", pipe_g)]:
    p = pipe.predict(val)
    print(tag, "val_recall", round(recall_score(val[TARGET], p), 3), "val_prec", round(precision_score(val[TARGET], p), 3))
```

**Output**

```
forest val_recall 0.333 val_prec 0.429
gbm val_recall 0.444 val_prec 0.444
```

#### <font color='#c2410c'>Code Explanation</font>

- each tuned estimator refits on the same **72** train rows with shared **pre**.
- validation recall is the selection headline because missed churners cost revenue.
- `win` stores the booster pipeline for Topics 3 and 4.

> <font color='green'>**Result**</font> Gradient boosting is selected with validation evidence, not notebook bragging rights.

<p align="center"><img src="images/03_val_recall_by_model.png" alt="Bar chart of validation recall 0.333 for tuned forest versus 0.444 for tuned gradient boosting" width="900"></p>

### <font color='purple'>Quiz 2</font>

**Question:** `GridSearchCV` with `scoring="f1"` picks hyperparameters using which scores?

**Options:**
- A) A single train accuracy from row 1
- B) Mean cross-validated F1 on train folds
- C) Test recall after threshold tuning
- D) Validation precision after peeking at test

**Correct Answer:** B

**Explanation:**
- **A)** One row is noise.
- **B)** CV averages fold scores before validation gates the pick.
- **C)** Test stays locked until the final readout.
- **D)** Validation is separate from the grid objective.

---

## <font color='blue'>Topic 3: Cutoff and Rank At Risk</font> `30 min`

> <font color='purple'>**Meera moved fraud cutoffs on prepaid alerts. How do you slide the churn probability threshold before ranking members?**</font>

### <font color='green'>Example: recall versus precision by cutoff</font>

> <font color='purple'>**What validation recall and precision print for four cutoffs?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect recall **0.778** at **0.25** and precision **0.667** at **0.55**.

```python
X_val = val.drop(columns=["member_id", TARGET])
probs = win.predict_proba(X_val)[:, 1]
for t in [0.25, 0.35, 0.45, 0.55]:
    pred = (probs >= t).astype(int)
    print("t", t, "recall", round(recall_score(val[TARGET], pred), 3), "prec", round(precision_score(val[TARGET], pred), 3))
```

**Output**

```
t 0.25 recall 0.778 prec 0.438
t 0.35 recall 0.556 prec 0.385
t 0.45 recall 0.444 prec 0.444
t 0.55 recall 0.444 prec 0.667
```

#### <font color='#c2410c'>Code Explanation</font>

- lower cutoffs flag more members, lifting recall but dropping precision.
- cutoff **0.35** balances the poll choices for this desk.
- the choice is a business trade-off, not a fixed **0.5** rule.

> <font color='green'>**Result**</font> Isha can defend why more coupons fire at **0.25** and fewer false alarms fire at **0.55**.

<p align="center"><img src="images/04_threshold_tradeoff_bar.png" alt="Grouped bar chart of validation recall and precision at cutoffs 0.25 through 0.55" width="900"></p>

### <font color='green'>Extending it: lock cutoff 0.35</font>

> <font color='purple'>**What validation recall prints at the chosen cutoff?**</font>

```python
PICK = 0.35
pred_pick = (probs >= PICK).astype(int)
print("pick_t", PICK, "val_recall", round(recall_score(val[TARGET], pred_pick), 3))
```

**Output**

```
pick_t 0.35 val_recall 0.556
```

#### <font color='#c2410c'>Code Explanation</font>

- **PICK** stores the rule leadership can audit.
- validation recall **0.556** is the headline before ranking.
- test cutoffs are not retuned in this block.

> <font color='green'>**Result**</font> The save campaign uses one explicit probability rule.

### <font color='green'>Extending it: rank the top at-risk members</font>

> <font color='purple'>**Which five test members rank highest by churn probability?**</font>

```python
fit_all = pd.concat([train, val])
win.fit(fit_all, fit_all[TARGET])
X_test = test.drop(columns=["member_id", TARGET])
test_scores = test[["member_id", TARGET]].copy()
test_scores["churn_prob"] = win.predict_proba(X_test)[:, 1]
top = test_scores.sort_values("churn_prob", ascending=False).head(5)
for _, r in top.iterrows():
    print(r["member_id"], round(r["churn_prob"], 3), int(r[TARGET]))
```

**Output**

```
NF0032 0.885 0
NF0093 0.813 1
NF0064 0.799 0
NF0007 0.799 1
NF0094 0.757 1
```

#### <font color='#c2410c'>Code Explanation</font>

- refit on train plus validation after the pick rule is fixed.
- `predict_proba` ranks risk even when the hard cutoff would skip a borderline member.
- labels beside ids show the list is not perfect — ops still review offers.

> <font color='green'>**Result**</font> CRM can call the top five ids before blasting every Basic plan member.

<p align="center"><img src="images/05_top_risk_members_bar.png" alt="Bar chart of top six test member ids by predicted churn probability up to 0.885" width="900"></p>

### <font color='purple'>Quiz 3</font>

**Question:** Lowering the probability cutoff from **0.55** to **0.25** on the same validation slice typically does what?

**Options:**
- A) Raises recall and usually lowers precision
- B) Lowers recall and raises precision
- C) Changes only training loss, not validation flags
- D) Removes the need for a ranked probability list

**Correct Answer:** A

**Explanation:**
- **A)** More members pass the flag rule, including more false alarms.
- **B)** That pattern matches raising the cutoff, not lowering it.
- **C)** Cutoffs affect validation predictions directly.
- **D)** Ranking still uses probabilities either way.

---

## <font color='blue'>Topic 4: Ship the Recommendation</font> `18 min`

> <font color='purple'>**Leadership wants one sentence with evidence. How do you report validation and test reads after the pick?**</font>

### <font color='green'>Example: locked test metrics at cutoff 0.35</font>

> <font color='purple'>**What test recall and precision print for the tuned booster?**</font>

```python
te_probs = win.predict_proba(X_test)[:, 1]
te_pred = (te_probs >= PICK).astype(int)
print("test_recall", round(recall_score(test[TARGET], te_pred), 3), "test_prec", round(precision_score(test[TARGET], te_pred), 3))
```

**Output**

```
test_recall 0.625 test_prec 0.333
```

#### <font color='#c2410c'>Code Explanation</font>

- test rows were not used to tune grids or pick the cutoff.
- recall **0.625** can differ from validation **0.556** — report both.
- precision **0.333** reminds ops that coupons still misfire sometimes.

> <font color='green'>**Result**</font> The holdout read is logged once after the workshop rules are fixed.

<p align="center"><img src="images/06_test_readout_bar.png" alt="Bar chart of test recall 0.625 and test precision 0.333 at cutoff 0.35" width="900"></p>

### <font color='green'>Extending it: structured retention brief</font>

> <font color='purple'>**What single string should Isha paste to leadership?**</font>

```python
msg = (f"Churn save — tuned gbm, cutoff {PICK}, validation recall "
       f"{recall_score(val[TARGET], pred_pick):.2f}; test recall "
       f"{recall_score(test[TARGET], te_pred):.2f} on {len(test)} members.")
print(msg)
```

**Output**

```
Churn save — tuned gbm, cutoff 0.35, validation recall 0.56; test recall 0.62 on 24 members.
```

#### <font color='#c2410c'>Code Explanation</font>

- names the model family, cutoff, validation score, test score, and sample size.
- avoids train accuracy entirely.
- pairs with the ranked id list for operations.

> <font color='green'>**Result**</font> The structured recommendation sounds like a retention decision, not three Colab links.

### <font color='purple'>Quiz 4</font>

**Question:** What belongs in the final churn workshop readout?

**Options:**
- A) Training accuracy from every untuned notebook
- B) Zone names without any metric or sample size
- C) Test labels used to pick the probability cutoff
- D) Model family, cutoff, validation recall, test recall, and test sample size

**Correct Answer:** D

**Explanation:**
- **A)** Training scores overstate quality.
- **B)** Metrics and **n** are required for trust.
- **C)** Cutoff was chosen on validation probabilities.
- **D)** Transparent rule plus honest holdout read.

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Should Isha have shipped the untuned forest because training accuracy looked perfect?**</font>

No. Topic 1 wired one **Pipeline** on **72 / 24 / 24** splits; Topic 2 grid-searched forest and booster then picked **gbm** on validation recall **0.444**; Topic 3 weighed recall against precision, locked cutoff **0.35**, and ranked test members by probability; Topic 4 reported test recall **0.625** on **24** members in one sentence.

> <font color="red">**🎯 Instructor Note**</font> Poll answer: neither **0.25** nor **0.55** is universally right — the desk chose **0.35** to balance coupons against missed churners; aggressive saves lean **0.25**, cautious spends lean **0.55**.

```python
print("churn_workshop_ready", True)
```

**Output**

```
churn_workshop_ready True
```

#### <font color='#c2410c'>Code Explanation</font>

- the same cells rerun for audit without retouching test twice.

### <font color='green'>Outcome</font>

| Leadership ask | Weak reply | Workshop reply |
|:--|:-:|:-:|
| “Which model ships?” | Deepest forest train score | Tuned **gbm** on validation recall **0.444** |
| “How many coupons misfire?” | Silent on precision | Cutoff **0.35** with test precision **0.333** |
| “Who calls first?” | Alphabetical member list | Top ids from `predict_proba` ranking |

> <font color='green'>**Therefore,**</font> Isha should build one shared pipeline, tune and compare on the same splits, slide the cutoff with recall and precision in view, rank at-risk members, and paste validation plus test numbers with sample sizes in one brief.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Build a customer churn pipeline end to end: prepare features, train, and tune models | `ColumnTransformer` plus `Pipeline` on **72** train rows. |
| Compare tuned models fairly and select one with evidence | Forest vs **gbm** grids; **gbm** wins validation recall. |
| Weigh catching more churners against raising false alarms when choosing a model | Cutoff **0.35** between **0.25** recall and **0.55** precision. |
| Produce a ranked list of customers most at risk of leaving | Top test ids such as **NF0032** at probability **0.885**. |
| Present the final model choice as a structured recommendation | One line: **gbm**, cutoff **0.35**, validation recall **0.56**, test recall **0.62**, **n=24**. |
| **Practical value** | Retention desks ship save lists with evidence instead of notebook screenshots. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.