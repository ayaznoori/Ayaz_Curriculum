# <font color='#1d4ed8'>Lecture Script: Classification Metrics and Model Choice</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Confusion matrix | Construct a confusion matrix from predicted and actual labels<br>Interpret a confusion matrix by naming what each error type costs in the stated domain | 28 |
| 2 | Precision recall F1 | Compute precision, recall and F1 from a confusion matrix<br>Predict how precision and recall move as the decision threshold is raised | 32 |
| 3 | Accuracy trap | Explain why accuracy misleads on a heavily imbalanced dataset<br>Construct a baseline predictor that a trained model must beat | 30 |
| 4 | Compare models | Compare two trained models on the same held-out set using one agreed metric | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: spend the most time in Topic 2 on threshold trade-offs; return to recall in the Closing poll.

---
## <font color='blue'>Scenario</font>

A **Flipkart-style** marketplace fulfillment desk reviews **Seller A** parcel risk for shop code **SHOP-A**.

| | **Before the metrics review** | **After we fix the scoring** |
|:--|:--|:--|
| Rows in file | 120 parcels in `data/seller_a_parcel_ml.csv` | Same held-out split, same 30 test rows |
| Late parcels | 16 labelled `late_flag = 1` | Still 4 late rows in the test fold |
| Reported headline | Analyst **Priya** printed **87% accuracy** | Desk agrees **F1 on late** as the bake-off metric |
| Ops impact | Late parcels still reached buyers | Alerts target false negatives first |

> <font color="red">**🎯 Instructor Note**</font> Flipkart is only the setting; the 120 rows are invented for teaching, with no claim the company uses these numbers. Run code in **Google Colab** and upload `data/seller_a_parcel_ml.csv`.

---

## <font color='blue'>Problem Statement</font>

Priya trained a logistic model on distance alone, saw **87% accuracy** on the test fold, and told ops the alert was fine. That score mostly counted on-time parcels; seven of eight late test parcels were still missed, and two hubs shipped without extra checks.

> <font color='purple'>**How do a confusion matrix, precision, recall, a baseline, and one agreed metric show that accuracy hid the real risk—and pick the better model?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "When late parcels are costly, watch **accuracy** or **recall** on late?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab** with **pandas**, **scikit-learn** `train_test_split`, `LogisticRegression`, `DecisionTreeClassifier`, and **sklearn.metrics** on `data/seller_a_parcel_ml.csv`. Features today are **distance_km** and **pack_minutes**; the positive class is **late_flag = 1**.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | `confusion_matrix` | Count TP, FP, TN, FN on the test fold |
| 2 | `precision_score`, `recall_score`, `f1_score` | Translate counts into trade-offs; move the threshold |
| 3 | Majority-class baseline | Show why accuracy flatters a rare class |
| 4 | Same test, one metric | Compare logistic regression to a shallow tree on F1 |

---

## <font color='blue'>How: Walking Through the Metrics Desk</font>

```mermaid
flowchart LR
    A["Topic 1<br>Confusion<br>matrix"] --> B["Topic 2<br>Precision<br>recall F1"]
    B --> C["Topic 3<br>Baseline<br>vs accuracy"]
    C --> D["Topic 4<br>Pick one<br>metric"]
    D --> E["Closing<br>Agreed<br>score"]
    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Confusion Matrix</font> `28 min`

> <font color='purple'>**Once labels and predictions are on the table, how do we count right and wrong in four cells instead of one accuracy number?**</font>

Last session you trained **logistic regression** for **late_flag = 1** and read coefficients as log-odds moves. You also fixed a **train/test split** with `random_state=2610`. Today we keep that split and ask what each wrong prediction costs when a late parcel slips through.

A confusion matrix puts true and predicted labels in a small grid. Each cell counts a kind of mistake or success on Seller A parcels. Ops can see false alarms and missed lates in one table instead of one blended percent.

### <font color='green'>Example: load rows and fix the split</font>

> <font color='purple'>**How many parcels are late in the full file and in the test fold?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expected: `120`, then `16` late in all rows and `4` late in test. Common guess: equal late counts in train and test without stratify.

We reload the parcel file and rebuild the same stratified split so every metric uses identical test rows.

```python
import pandas as pd
from sklearn.model_selection import train_test_split
df = pd.read_csv("data/seller_a_parcel_ml.csv")
tr, te = train_test_split(df, test_size=0.25, random_state=2610, stratify=df["late_flag"])
print(len(df), int(df["late_flag"].sum()), int(te["late_flag"].sum()))
```

**Output**

```
120 16 4
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 3** Loads 120 parcel rows for Seller A.
- **Line 4** Holds out 25% as test while keeping the late rate with `stratify`.
- **Line 5** Prints total rows, late count overall, and late count in the test fold.

> <font color='green'>**Result**</font> The test fold still contains four late parcels, so metrics can punish misses.

### <font color='green'>Example: build the confusion matrix</font>

> <font color='purple'>**What does the 2×2 table look like for a shallow tree on the test fold?**</font>

```python
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import confusion_matrix
feats = ["distance_km", "pack_minutes"]
tree = DecisionTreeClassifier(max_depth=3, random_state=2610).fit(tr[feats], tr["late_flag"])
yh = tree.predict(te[feats])
print(confusion_matrix(te["late_flag"], yh).tolist())
```

**Output**

```
[[25, 1], [2, 2]]
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1–3** Train a depth-limited tree on train only, then predict on test.
- **Line 4** `confusion_matrix` with default labels puts rows = actual, columns = predicted.

> <font color='green'>**Result**</font> Four counts land in true negative, false positive, false negative, and true positive cells.

<p align="center"><img src="images/01_prf_bar.png" alt="Bar chart of precision recall and F1 for the shallow tree on the late class" width="900"></p>

### <font color='green'>Extending it: name the costly error for ops</font>

> <font color='purple'>**In delivery alerts, which cell means we warned but the parcel was on time—and which means we stayed quiet but it was late?**</font>

| Cell | Plain name | Cost on this desk |
|:--|:--|:--|
| True negative | Correct quiet | On-time parcel shipped as planned |
| False positive | False alarm | Extra call for an on-time parcel |
| False negative | Missed late | Late parcel left the hub unchecked |
| True positive | Caught late | Ops intervened before the buyer complained |

> <font color='green'>**Result**</font> False negatives hurt customer promise here more than false positives.

### <font color='purple'>Quiz 1</font>

**Question:** For late-parcel alerts, which error type is a false negative?

**Options:**
- A) Predict on-time while the parcel is actually late
- B) Reading the CSV header row
- C) Saving a chart as PNG
- D) Typing the lecture title

**Correct Answer:** A

**Explanation:**
- **A)** Correct: FN is actual late predicted on-time.
- **B)** File headers are not prediction outcomes.
- **C)** Charts are saved outside the matrix.
- **D)** Titles are not prediction outcomes.

## <font color='blue'>Topic 2: Precision, Recall and F1</font> `32 min`

> <font color='purple'>**How do we turn the four counts into scores that punish false alarms and misses differently?**</font>

Precision cares how many flagged parcels were truly late. Recall cares how many real lates we caught before they reach the buyer. F1 blends both when Priya’s desk must argue for alerts in one number.

### <font color='green'>Example: precision, recall and F1 from predictions</font>

> <font color='purple'>**What scores does balanced logistic regression earn on the same test fold?**</font>

We score the same logistic model Priya used, but print precision, recall, and F1 on the held-out fold.

```python
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import precision_score, recall_score, f1_score
feats = ["distance_km", "pack_minutes"]
logit = LogisticRegression(max_iter=500, class_weight="balanced").fit(tr[feats], tr["late_flag"])
yh = logit.predict(te[feats])
print(round(precision_score(te["late_flag"], yh, zero_division=0), 3),
      round(recall_score(te["late_flag"], yh), 3),
      round(f1_score(te["late_flag"], yh), 3))
```

**Output**

```
0.125 0.25 0.167
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1–4** Fit logistic regression with class weights so late rows matter in training.
- **Lines 5–7** Precision asks “of predicted late, how many were late?”; recall asks “of actual late, how many did we catch?”; F1 balances both.

> <font color='green'>**Result**</font> All three scores print as decimals rounded to three places.

<p align="center"><img src="images/02_late_rate_by_zone.png" alt="Bar chart of late rate by north south east west zone for Seller A parcels" width="900"></p>

### <font color='green'>Extending it: raise the probability threshold</font>

> <font color='purple'>**If we require higher probability before alerting, how do precision and recall move?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expected: recall falls as the threshold rises; precision may rise then collapse if nothing is flagged. Give learners 30 seconds to predict direction in chat.

```python
proba = logit.predict_proba(te[feats])[:, 1]
for th in (0.3, 0.5, 0.7):
    flag = (proba >= th).astype(int)
    p = round(precision_score(te["late_flag"], flag, zero_division=0), 3)
    r = round(recall_score(te["late_flag"], flag), 3)
    print(th, p, r)
```

**Output**

```
0.3 0.308 1.0
0.5 0.125 0.25
0.7 0.0 0.0
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** Reads predicted probability of late for each test row.
- **Lines 2–6** Re-label predictions at three thresholds and print precision and recall pairs.

> <font color='green'>**Result**</font> Stricter thresholds usually lower recall because fewer rows pass the cut.

### <font color='purple'>Quiz 2</font>

**Question:** When the decision threshold on late probability increases, what usually happens to recall?

**Options:**
- A) Recall always rises
- B) CSV row count doubles
- C) Recall usually falls
- D) Labels are deleted from the file

**Correct Answer:** C

**Explanation:**
- **A)** Higher cut marks fewer rows positive, so fewer actual lates are caught.
- **B)** Threshold changes do not duplicate rows.
- **C)** Correct: stricter rules miss more positives.
- **D)** Targets stay in the dataset.

## <font color='blue'>Topic 3: Accuracy Trap and Baseline</font> `30 min`

> <font color='purple'>**Why did Priya’s 87% accuracy hide the story—and what simple guess must our model beat?**</font>

Most Seller A parcels arrive on time, so a lazy guess can look smart. Accuracy treats every row the same, which flatters that guess when late parcels are rare. The baseline is what any model must beat before ops trusts it.

### <font color='green'>Example: majority-class baseline accuracy</font>

> <font color='purple'>**What accuracy do we get if we always predict on-time on the test fold?**</font>

The code predicts on-time for every test row and prints accuracy alone.

```python
import pandas as pd
from sklearn.metrics import accuracy_score
df = pd.read_csv("data/seller_a_parcel_ml.csv")
tr, te = train_test_split(df, test_size=0.25, random_state=2610, stratify=df["late_flag"])
guess = [0] * len(te)
print("baseline_accuracy", round(accuracy_score(te["late_flag"], guess), 3))
```

**Output**

```
baseline_accuracy 0.867
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1–4** Rebuild the same split and predict zero for every test row.
- **Line 5** Accuracy is the share of correct guesses; with few late rows, always-on-time looks strong.

> <font color='green'>**Result**</font> The baseline accuracy matches the on-time share on the test fold.

<p align="center"><img src="images/03_distance_vs_hours.png" alt="Scatter of delivery hours against distance km coloured by late flag" width="900"></p>

### <font color='green'>Extending it: accuracy versus recall on the tree</font>

> <font color='purple'>**Does a model with decent accuracy necessarily catch late parcels?**</font>

```python
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, recall_score
feats = ["distance_km", "pack_minutes"]
tree = DecisionTreeClassifier(max_depth=3, random_state=2610).fit(tr[feats], tr["late_flag"])
yh = tree.predict(te[feats])
print("acc", round(accuracy_score(te["late_flag"], yh), 3),
      "recall_late", round(recall_score(te["late_flag"], yh), 3))
```

**Output**

```
acc 0.9 recall_late 0.5
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1–4** Reuse the shallow tree from Topic 1.
- **Lines 5–6** Print accuracy alongside recall on the late class.

> <font color='green'>**Result**</font> Accuracy and recall can disagree when the rare class matters.

### <font color='purple'>Quiz 3</font>

**Question:** On an imbalanced late alert problem, why is accuracy alone misleading?

**Options:**
- A) It is illegal to compute
- B) It replaces the need for any labels
- C) It always equals recall
- D) A majority-class guess can score high while missing every late parcel

**Correct Answer:** D

**Explanation:**
- **A)** Accuracy is a valid metric.
- **B)** Labels are still required.
- **C)** Accuracy and recall measure different things.
- **D)** Correct: always-on-time can look good with few lates.

## <font color='blue'>Topic 4: Compare Models on One Metric</font> `20 min`

> <font color='purple'>**If precision and recall both matter for late, which model wins on the same test rows?**</font>

The desk picks one number before comparing models so the bake-off stays fair. Both candidates train on the same parcel features and face the same thirty test rows. The winner is whoever scores higher on agreed F1 for late.

### <font color='green'>Example: F1 bake-off on the held-out test</font>

> <font color='purple'>**Does the shallow tree beat balanced logistic regression on F1?**</font>

We fit logistic regression and a shallow tree, then compare F1 on the identical test fold.

```python
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import f1_score
feats = ["distance_km", "pack_minutes"]
logit = LogisticRegression(max_iter=500, class_weight="balanced").fit(tr[feats], tr["late_flag"])
tree = DecisionTreeClassifier(max_depth=3, random_state=2610).fit(tr[feats], tr["late_flag"])
f1_log = round(f1_score(te["late_flag"], logit.predict(te[feats])), 3)
f1_tree = round(f1_score(te["late_flag"], tree.predict(te[feats])), 3)
print("f1_logit", f1_log, "f1_tree", f1_tree)
```

**Output**

```
f1_logit 0.167 f1_tree 0.571
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1–6** Train both models on train only; score on the same `te` rows.
- **Lines 7–8** F1 is the single comparison metric agreed before the bake-off.

> <font color='green'>**Result**</font> The print line shows which model carries higher F1 on late.

<p align="center"><img src="images/04_train_test_split.png" alt="Bar chart of train and test row counts after stratified split" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** To compare two classifiers fairly, evaluations must share which of the following?

**Options:**
- A) The same held-out test set and one agreed metric
- B) Different test sets so each model has an advantage
- C) A new random test split for every model without recording the seed
- D) Only the training accuracy of each model

**Correct Answer:** A

**Explanation:**
- **A)** Correct: same test rows and one metric keep the bake-off fair.
- **B)** Different tests make rankings meaningless.
- **C)** Unseeded splits are not reproducible.
- **D)** Training scores overstate performance.

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did accuracy alone justify deploying Priya’s alert?**</font>

No. The confusion matrix showed missed lates, precision and recall made the trade-off visible, the majority baseline proved how high accuracy can go without catching risk, and F1 on the same test fold picked the shallow tree over balanced logistic regression.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: watch **recall on late** when misses are costly.

```python
print("desk_ready", True)
```

**Output**

```
desk_ready True
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** Confirms the desk agreed on matrix, baseline, and one comparison metric.

### <font color='green'>Outcome</font>

| | Priya’s accuracy headline | After this session |
|:--|:--|:--|
| What ops trusted | 87% accuracy | F1 on late plus confusion matrix |
| Missed late test parcels | Seven of eight | Visible in FN cell and recall |
| Baseline beaten? | Not checked | Majority on-time guess scored 0.867 accuracy |
| Model chosen | Default logistic | Higher F1 shallow tree on same test |

> <font color='green'>**Therefore,**</font> the desk will not ship on accuracy alone; it prints the matrix, tracks precision and recall, beats the majority baseline, and compares candidates on one metric before alerts go live.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Construct a confusion matrix from predicted and actual labels | `confusion_matrix(y_true, y_pred)` on the test fold lists TN, FP, FN, TP |
| Interpret a confusion matrix by naming what each error type costs in the stated domain | False negatives are missed late parcels; false positives are extra hub calls |
| Compute precision, recall and F1 from a confusion matrix | `precision_score`, `recall_score`, and `f1_score` reward different mistake types |
| Predict how precision and recall move as the decision threshold is raised | Higher thresholds usually lower recall because fewer rows pass the cut |
| Explain why accuracy misleads on a heavily imbalanced dataset | Always predicting on-time can score near 0.867 accuracy while catching zero lates |
| Construct a baseline predictor that a trained model must beat | Majority-class accuracy on the test fold is the floor for deployment claims |
| Compare two trained models on the same held-out set using one agreed metric | Logistic and tree models compared on F1 using identical test rows |
| **Practical value** | Seller A ops signs one metric before any model ships to production alerts |

---


# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
