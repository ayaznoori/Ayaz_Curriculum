# <font color='#1d4ed8'>Lecture Script: Cross-Validation and Tuning with Pipelines and Rare Classes</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-:|:-|:-:|
| 1 | K-fold scores | Apply k-fold cross-validation to obtain a stable estimate of model performance | 30 |
| 2 | Stratified folds | Apply stratified splitting to preserve class proportions in each fold | 28 |
| 3 | Grid search | Tune a model's hyperparameters using cross-validated grid search | 32 |
| 4 | Pipeline and weights | Build a scikit-learn Pipeline chaining preprocessing steps to an estimator<br>Apply class weighting or resampling to a training set with a rare positive class | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 3 on GridSearchCV; Topic 4 on scaler inside each CV fold.

---
## <font color='blue'>Scenario</font>

| | **Before** | **After** |
|:-:|:-:|:-|
| **Desk move** | Flipkart-style logistics analyst Kiran reported one hold-out F1 to leadership | Kiran reports mean stratified CV F1, a tuned pipeline, and recall on rare late parcels |
| **Rows** | **120** invented SHOP-A parcels in `data/seller_a_parcel_ml.csv` (**16** late, about **13%**) | Same sheet; features scaled only inside the pipeline |

> <font color="red">**🎯 Instructor Note**</font> Flipkart is framing only; parcels are invented for teaching. Run in **Google Colab** with uploaded `data/`. Fixed run date **4 December 2026**.

---

## <font color='blue'>Problem Statement</font>

Kiran split the **120** parcels once with a lucky seed, saw F1 **0.0**, and told Seller A the late alert model was useless. Operations turned the alert off, and **7** real late runs were missed the next week.

> <font color='purple'>**How do k-fold CV, stratified folds, a preprocessing pipeline, grid search, and class weights give a trustworthy score on rare late parcels?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Does the scaler fit on **all training rows once** or **inside each CV fold**?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab**, **pandas**, and **scikit-learn** `cross_val_score`, `StratifiedKFold`, `GridSearchCV`, `Pipeline`, and `StandardScaler`. You already held out test rows in the ML workflow session and read precision, recall, and F1 on logistic models.

| Topic | Tools | In one line |
|:-:|:-:|:-|
| 1 | `cross_val_score`, `StratifiedKFold` | Average F1 across folds |
| 2 | `StratifiedKFold` | Keep late rate stable per fold |
| 3 | `GridSearchCV` | Pick hyperparameters by CV |
| 4 | `Pipeline`, `class_weight` | Chain scaler plus model; lift rare class |

---
## <font color='blue'>How: Walking Through the Flipkart Logistics Desk</font>

```mermaid
flowchart LR
    A["Topic 1<br>CV mean"] --> B["Topic 2<br>Stratify"]
    B --> C["Topic 3<br>Grid"]
    C --> D["Topic 4<br>Pipeline"]
    D --> E["Closing<br>Report CV"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: K-Fold CV Mean F1</font> `30 min`

> <font color='purple'>**You compared models on one hold-out split last session. Why might one split lie about rare late parcels?**</font>

K-fold CV trains and scores on several different train slices. With only sixteen late parcels, one lucky split can look great or awful. Kiran needs the average across folds before telling Seller A to turn alerts off.

### <font color='green'>Example: five-fold F1 on Seller A features</font>

> <font color='purple'>**What mean F1 and fold count print?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect a small mean F1 near **0.08** and five fold scores, not a single lucky zero.

The code runs five stratified folds and prints mean F1 plus how many scores returned.

```python
import pandas as pd
from sklearn.model_selection import cross_val_score, StratifiedKFold
from sklearn.linear_model import LogisticRegression
df = pd.read_csv("data/seller_a_parcel_ml.csv")
feats = ["distance_km", "pack_minutes", "weight_g", "customer_months"]
cv = StratifiedKFold(5, shuffle=True, random_state=2610)
scores = cross_val_score(LogisticRegression(max_iter=500), df[feats], df["late_flag"], cv=cv, scoring="f1")
print(round(scores.mean(), 2), len(scores))
```

**Output**

```
0.08 5
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 3** loads **120** SHOP-A parcel rows.
- **Lines 4–7** ask for five stratified folds and F1 on each validation slice.
- **Line 8** prints the mean across folds plus how many scores returned.

> <font color='green'>**Result**</font> Cross-validation returns five F1 values so one lucky split cannot hide instability.

<p align="center"><img src="images/03_cv_f1_by_fold.png" alt="Bar chart of five cross-validation F1 scores across folds on 120 SHOP-A parcel rows" width="900"></p>

### <font color='green'>Extending it: one seed versus five folds</font>

> <font color='purple'>**Does a single train test split always match the CV story?**</font>

```python
from sklearn.model_selection import train_test_split
from sklearn.metrics import f1_score
tr, te = train_test_split(df, test_size=0.25, random_state=2610)
m = LogisticRegression(max_iter=500).fit(tr[feats], tr["late_flag"])
print("holdout_f1", round(f1_score(te["late_flag"], m.predict(te[feats])), 2))
```

**Output**

```
holdout_f1 0.0
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** `train_test_split` still uses one partition.
- **Lines 2–3** fit and score once on the hold-out slice.

> <font color='green'>**Result**</font> A single hold-out can read **0.0** while the fold average is higher, which is why Kiran's one-off report was misleading.

### <font color='purple'>Quiz 1</font>

**Question:** Why run k-fold CV before trusting F1 on rare late parcels?

**Options:**
- A) It removes the need for labels
- B) It averages scores so one lucky split cannot dominate
- C) It guarantees F1 equals 1.0
- D) It deletes the test CSV

**Correct Answer:** B

**Explanation:**
- **A)** Labels are still required for supervised scoring.
- **B)** Multiple folds stabilise the estimate when positives are rare.
- **C)** CV does not perfect the model.
- **D)** The data file stays on disk.

## <font color='blue'>Topic 2: Stratified Folds</font> `28 min`

> <font color='purple'>**If one fold had zero late parcels, would F1 still be meaningful?**</font>

F1 needs some late parcels in the slice you score. Stratified folds copy the global late rate into each validation piece. That way no fold is empty of the rare class Kiran cares about.

### <font color='green'>Example: late rate on each validation fold</font>

> <font color='purple'>**What validation late rates print?**</font>

We loop each validation fold and print the late share inside it.

```python
y = df["late_flag"]
for i, (_, val_idx) in enumerate(cv.split(df[feats], y), start=1):
    rate = round(float(y.iloc[val_idx].mean()), 3)
    print("fold", i, "val_late", rate)
```

**Output**

```
fold 1 val_late 0.125
fold 2 val_late 0.125
fold 3 val_late 0.125
fold 4 val_late 0.125
fold 5 val_late 0.167
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** stores the late flag column.
- **Lines 2–4** loop validation indices per fold and print each late share.

> <font color='green'>**Result**</font> Stratified folds keep each validation slice near the global late rate instead of starving positives.

<p align="center"><img src="images/01_late_share_bar.png" alt="Bar chart of on-time versus late parcel counts among 120 SHOP-A rows" width="900"></p>

### <font color='green'>Extending it: zone view of the rare class</font>

> <font color='purple'>**Where do late parcels cluster geographically?**</font>

```python
print(df.groupby("zone")["late_flag"].mean().round(3).to_dict())
```

**Output**

```
{'east': 0.2, 'north': 0.094, 'south': 0.1, 'west': 0.13}
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** groups by zone and averages the late flag.

> <font color='green'>**Result**</font> Zones differ in late rate, so folds must keep enough positives in each slice.

<p align="center"><img src="images/02_late_rate_by_zone.png" alt="Bar chart of late delivery rate by north south east and west zones on 120 parcels" width="900"></p>

### <font color='purple'>Quiz 2</font>

**Question:** When is `StratifiedKFold` the safer default for SHOP-A late alerts?

**Options:**
- A) When every row is regression noise only
- B) When there is no target column
- C) When class counts are balanced fifty-fifty
- D) When the positive class is rare and metrics use class balance

**Correct Answer:** D

**Explanation:**
- **A)** Stratify is for classification splits.
- **B)** Labels must exist to stratify on them.
- **C)** Balanced data needs stratify less urgently.
- **D)** Rare late flags need each fold to keep positives.

## <font color='blue'>Topic 3: Grid Search With CV</font> `32 min`

> <font color='purple'>**Which inverse regularisation strength C should the pipeline try?**</font>

Grid search tries a small list of C values instead of one guess. Each value is scored with cross-validation inside train only. The winner is what lifts F1 before anyone peeks at the final test fold.

### <font color='green'>Example: grid search on a scaler pipeline</font>

> <font color='purple'>**What best C and CV score print?**</font>

We wrap scaler plus logistic regression and let grid search pick C by CV F1.

```python
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import GridSearchCV, train_test_split
tr, _ = train_test_split(df, test_size=0.25, random_state=2610)
pipe = Pipeline([("sc", StandardScaler()), ("clf", LogisticRegression(max_iter=500))])
grid = {"clf__C": [0.01, 0.1, 1.0]}
g = GridSearchCV(pipe, grid, cv=3, scoring="f1")
g.fit(tr[feats], tr["late_flag"])
print(g.best_params_["clf__C"], round(g.best_score_, 2))
```

**Output**

```
0.01 0.0
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 4–5** wrap scaling and logistic regression in one object.
- **Lines 6–8** try three C values with three-fold CV and F1.

> <font color='green'>**Result**</font> Grid search picks hyperparameters by cross-validated score, not one manual guess.

### <font color='green'>Extending it: why scale inside the pipeline</font>

> <font color='purple'>**What breaks if you scale all training rows before CV?**</font>

**Logic Explanation**

- Fitting `StandardScaler` on all training rows lets each validation fold see statistics from its own rows, which leaks target structure.
- A pipeline refits the scaler inside every training fold, which matches production where only past rows scale future rows.

> <font color='green'>**Result**</font> Coupling scaler and model inside `Pipeline` is what makes CV honest when units mix kilometres and minutes.

<p align="center"><img src="images/04_distance_vs_pack.png" alt="Scatter of pack minutes against distance km coloured by late flag on 120 SHOP-A parcels" width="900"></p>

### <font color='purple'>Quiz 3</font>

**Question:** What does `GridSearchCV` return after fitting?

**Options:**
- A) A random seed for matplotlib
- B) The file name of the CSV
- C) The hyperparameter set with the best cross-validated score
- D) A guarantee that test F1 equals train F1

**Correct Answer:** C

**Explanation:**
- **A)** Seeds are set separately.
- **B)** Paths are unchanged.
- **C)** `best_params_` stores the winning grid point.
- **D)** Generalisation gaps can remain.

## <font color='blue'>Topic 4: Pipeline Plus Class Weights</font> `20 min`

> <font color='purple'>**How do we lift recall when only sixteen parcels are late?**</font>

Class weights tell the model that missing a late parcel hurts more than a false alarm. Balanced weights up-weight the rare late rows during training. Kiran compares recall with and without that nudge on the same test slice.

### <font color='green'>Example: balanced class weights in the pipeline</font>

> <font color='purple'>**What recall prints with and without weights?**</font>

We train plain logistic regression and a balanced pipeline, then print recall on test.

```python
from sklearn.metrics import recall_score
tr, te = train_test_split(df, test_size=0.25, random_state=2610)
plain = LogisticRegression(max_iter=500).fit(tr[feats], tr["late_flag"])
bal = Pipeline([("sc", StandardScaler()), ("clf", LogisticRegression(max_iter=500, class_weight="balanced"))])
bal.fit(tr[feats], tr["late_flag"])
print("plain", round(recall_score(te["late_flag"], plain.predict(te[feats])), 2))
print("balanced", round(recall_score(te["late_flag"], bal.predict(te[feats])), 2))
```

**Output**

```
plain 0.0
balanced 0.57
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** trains an unweighted model on the same train slice.
- **Lines 3–4** add scaling plus `class_weight="balanced"` in one pipeline.
- **Lines 5–7** score recall on the held-out rows.

> <font color='green'>**Result**</font> Class weighting trades some precision for recall on rare late parcels, which is what Kiran needed before disabling alerts.

### <font color='purple'>Quiz 4</font>

**Question:** What does a preprocessing pipeline prevent during cross-validation?

**Options:**
- A) Leakage from fitting the scaler on validation rows
- B) Reading a CSV from Colab
- C) Plotting bar charts
- D) Uploading data to Drive

**Correct Answer:** A

**Explanation:**
- **A)** Each fold refits preprocessing on training indices only.
- **B)** `read_csv` still works.
- **C)** Charts are unrelated.
- **D)** Uploads are unrelated.

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Was one lucky split enough for Seller A?**</font>

No. Kiran now reports mean CV F1, keeps late rates stable in every fold, tunes C inside a pipeline, and uses balanced weights so recall on **16** rare late parcels is visible before alerts go live.

> <font color="red">**🎯 Instructor Note**</font> Poll answer: the scaler fits **inside each CV fold** when you use `Pipeline`.

```python
print("report", "mean_cv_f1", "pipeline", "balanced_recall")
```

**Output**

```
report mean_cv_f1 pipeline balanced_recall
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** names the three fixes Kiran ships to leadership.

### <font color='green'>Outcome</font>

| Step | Kiran skipped | After session |
|:--|:--|:--|
| Score | One hold-out F1 | Mean stratified CV F1 |
| Tune | Manual C guess | `GridSearchCV` on pipeline |
| Alerts | Turned off | Balanced recall checked |

> <font color='green'>**Therefore,**</font> Seller A gets late alerts backed by cross-validated F1, honest scaling, and explicit handling of the rare positive class.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Apply k-fold cross-validation to obtain a stable estimate of model performance | Five fold F1 values average to a steadier score than one split. |
| Apply stratified splitting to preserve class proportions in each fold | Validation folds keep late rates near **0.13** on SHOP-A rows. |
| Tune a model's hyperparameters using cross-validated grid search | `GridSearchCV` selects **C** by cross-validated F1. |
| Build a scikit-learn Pipeline chaining preprocessing steps to an estimator | Scaler and logistic regression travel together through CV. |
| Apply class weighting or resampling to a training set with a rare positive class | `class_weight="balanced"` lifts recall on late parcels. |
| **Practical value** | Logistics desks can quote mean CV F1 instead of one lucky hold-out. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
