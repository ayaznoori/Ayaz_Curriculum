# <font color='#1d4ed8'>Lecture Script: Model Selection and Supervised Learning Workshop</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Scoreboard three candidates | Compare multiple supervised models on one problem end to end | 32 |
| 2 | Trust validation, not train | Select a model using validation results, not training scores | 30 |
| 3 | Refine the pipeline | Refine a full supervised pipeline from data preparation to evaluation | 30 |
| 4 | Ship the readout | Present model choice and evidence in a short structured readout | 18 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 1 prints the validation leaderboard; Topic 2 contrasts **1.0** train accuracy on the unlimited tree; Topic 3 rejects a column that drops validation recall before locking depth **4**.

---

## <font color='blue'>Scenario</font>

Ravi reopened the **Zomato-style** partner SLA desk after Kavya's campus fresh prep workshop and Pooja's depth-capped tree on Delhivery lanes. The same **120** clean order rows now live in `data/zomato_partner_sla.csv`. Ops still care about **sla_miss_flag**: a missed promise means rebates, so false negatives hurt more than an extra cautious route plan.

> <font color="red">**🎯 Instructor Note**</font> Zomato is only the setting; orders are invented for teaching. Upload `data/` in **Google Colab**. Fixed run date **4 December 2026**. Stratified split seed **2615** gives train **72**, validation **24**, test **24** — same habit as module 5.

---

## <font color='blue'>Problem Statement</font>

Ravi pasted three notebooks into the mentor chat: logistic regression, a depth-**3** tree, and an unlimited tree that showed **100%** training accuracy. Leadership asked which model ships Monday. Ravi quoted train scores; two partners still missed SLA on orders that never appeared in the training slice.

> <font color='purple'>**How do you compare candidates on the same splits, pick using validation recall, refine the pipeline, and present one honest readout?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: “Unlimited tree train accuracy **1.0** with validation recall **0.917** — which recall should pick the model, **training** or **validation**?” Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab**, **pandas**, **scikit-learn** `Pipeline`, `ColumnTransformer`, `StandardScaler`, `OneHotEncoder`, `LogisticRegression`, `DecisionTreeClassifier`, and metrics `accuracy_score`, `recall_score`, `f1_score` on **`data/zomato_partner_sla.csv`**. You already stratified splits, scaled on train, quoted recall and F1, and capped tree depth; today you run one end-to-end selection workshop.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | `Pipeline`, three estimators | Same prep, three models, one validation table |
| 2 | train vs validation metrics | Ignore pretty training scores |
| 3 | feature try / depth sweep | Keep changes that help validation |
| 4 | formatted print | One leadership sentence with test size |

---

## <font color='blue'>How: Walking Through the Partner Model Lane</font>

```mermaid
flowchart LR
    A["Topic 1<br>Compare models"] --> B["Topic 2<br>Pick on validation"]
    B --> C["Topic 3<br>Refine pipeline"]
    C --> D["Topic 4<br>Readout"]
    D --> E["Closing<br>Ship depth 4"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Scoreboard Three Candidates</font> `32 min`

> <font color='purple'>**You graded classifiers with confusion matrices on prepaid alerts. What is the first step before comparing logistic regression and trees on partner SLA misses?**</font>

### <font color='green'>Example: load the partner table</font>

> <font color='purple'>**How many rows and what miss rate print?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **120** rows and miss rate near **0.492**.

```python
import pandas as pd
from sklearn.model_selection import train_test_split
df = pd.read_csv("data/zomato_partner_sla.csv")
TARGET = "sla_miss_flag"
print("rows", len(df), "miss_rate", round(df[TARGET].mean(), 3))
```

**Output**

```
rows 120 miss_rate 0.492
```

#### <font color='#c2410c'>Code Explanation</font>

- `read_csv` loads the clean SLA export from the prep workshop line.
- `TARGET` names the binary miss flag leadership cares about.
- `miss_rate` near **0.5** matches the balanced stratified slices you will reuse.

> <font color='green'>**Result**</font> The desk works on **120** partner orders with about half marked as SLA misses.

<p align="center"><img src="images/01_miss_rate_bar.png" alt="Bar chart of sla_miss_flag rate near 0.492 on 120 Zomato-style partner rows" width="900"></p>

### <font color='green'>Extending it: stratified train, validation, and test</font>

> <font color='purple'>**What split sizes print with seed 2615?**</font>

```python
train, test = train_test_split(df, test_size=0.2, random_state=2615, stratify=df[TARGET])
train, val = train_test_split(train, test_size=0.25, random_state=2615, stratify=train[TARGET])
print("train", len(train), "val", len(val), "test", len(test))
```

**Output**

```
train 72 val 24 test 24
```

#### <font color='#c2410c'>Code Explanation</font>

- stratify keeps miss rates similar across slices.
- seed **2615** reproduces the module-5 split habit.
- test stays locked until Topic 4.

> <font color='green'>**Result**</font> **72** rows will fit every candidate on identical features.

<p align="center"><img src="images/02_split_sizes_bar.png" alt="Bar chart of train 72 validation 24 and test 24 rows after stratified split" width="900"></p>

### <font color='green'>Extending it: shared prep and validation leaderboard</font>

> <font color='purple'>**What validation recall and F1 print for logistic regression and two trees?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **tree_full** validation recall **0.917** to beat **0.833** on the other two.

```python
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import recall_score, f1_score
NUM, CAT = ["distance_km", "basket_rupees", "item_count", "rain_flag"], ["zone"]
pre = ColumnTransformer([("num", StandardScaler(), NUM), ("cat", OneHotEncoder(drop="first", handle_unknown="ignore"), CAT)])
cand = [("logit", LogisticRegression(max_iter=500, random_state=2611)), ("tree_d3", DecisionTreeClassifier(max_depth=3, random_state=2611)), ("tree_full", DecisionTreeClassifier(max_depth=None, random_state=2611))]
print("candidates", len(cand))
```

**Output**

```
candidates 3
```

```python
for tag, est in cand:
    pipe = Pipeline([("pre", pre), ("clf", est)])
    pipe.fit(train, train[TARGET])
    pv = pipe.predict(val)
    print(tag, "val_recall", round(recall_score(val[TARGET], pv), 3), "val_f1", round(f1_score(val[TARGET], pv), 3))
```

**Output**

```
logit val_recall 0.833 val_f1 0.87
tree_d3 val_recall 0.833 val_f1 0.87
tree_full val_recall 0.917 val_f1 0.917
```

#### <font color='#c2410c'>Code Explanation</font>

- one `ColumnTransformer` scales numbers and one-hot encodes `zone`.
- each candidate rides the same `Pipeline` so prep never leaks between models.
- validation recall is the headline because missed SLAs are costly.

> <font color='green'>**Result**</font> All three models are compared end to end on **24** validation orders before anyone opens test.

<p align="center"><img src="images/03_val_recall_by_model.png" alt="Bar chart of validation recall 0.833 for logit and tree depth 3 versus 0.917 for unlimited tree" width="900"></p>

### <font color='purple'>Quiz 1</font>

**Question:** What must stay identical when you compare three supervised models fairly?

**Options:**
- A) Only the random seed inside each estimator
- B) The test labels you peek at while tuning
- C) Train and validation slices plus the same preprocessing pipeline
- D) The validation metric you report after picking on test

**Correct Answer:** C

**Explanation:**
- **A)** Seeds matter but shared data is the core control.
- **B)** Peeking at test while tuning leaks future information.
- **C)** Same rows and prep make scores comparable.
- **D)** Test is for a final read, not tuning.

---

## <font color='blue'>Topic 2: Trust Validation, Not Train</font> `30 min`

> <font color='purple'>**The unlimited tree topped the validation board. Why should Ravi still line up training accuracy beside validation accuracy?**</font>

### <font color='green'>Example: train versus validation accuracy</font>

> <font color='purple'>**What train and validation accuracies print for logistic regression versus the unlimited tree?**</font>

$$\boxed{\text{Pick winner on validation recall; break ties with validation F1}}$$

```python
from sklearn.metrics import accuracy_score
for tag, est in [("logit", LogisticRegression(max_iter=500, random_state=2611)), ("tree_full", DecisionTreeClassifier(max_depth=None, random_state=2611))]:
    pipe = Pipeline([("pre", pre), ("clf", est)])
    pipe.fit(train, train[TARGET])
    print(tag, "train_acc", round(accuracy_score(train[TARGET], pipe.predict(train)), 3), "val_acc", round(accuracy_score(val[TARGET], pipe.predict(val)), 3))
```

**Output**

```
logit train_acc 0.889 val_acc 0.875
tree_full train_acc 1.0 val_acc 0.917
```

#### <font color='#c2410c'>Code Explanation</font>

- logistic regression shows a smaller gap between train and validation accuracy.
- the unlimited tree hits **1.0** train accuracy — a memorisation warning.
- validation accuracy and recall still favour the tree for this SLA desk.

> <font color='green'>**Result**</font> Training perfection alone would mis-rank models; validation recall **0.917** selects **tree_full** over **0.833** on logit.

<p align="center"><img src="images/04_train_val_accuracy.png" alt="Grouped bar chart comparing train and validation accuracy for logit tree depth 3 and unlimited tree" width="900"></p>

### <font color='green'>Extending it: name the winner on validation recall</font>

> <font color='purple'>**Which tag wins when you sort on validation recall then validation F1?**</font>

```python
def val_scores(est):
    pipe = Pipeline([("pre", pre), ("clf", est)])
    pipe.fit(train, train[TARGET])
    pv = pipe.predict(val)
    return recall_score(val[TARGET], pv), f1_score(val[TARGET], pv)
print("winner", max(cand, key=lambda item: val_scores(item[1]))[0])
```

**Output**

```
winner tree_full
```

#### <font color='#c2410c'>Code Explanation</font>

- the lambda refits each pipeline inside the sort — fine for a teaching cell.
- recall sorts first because missed SLAs are the stated pain.
- F1 breaks ties when recall matches.

> <font color='green'>**Result**</font> **tree_full** is the provisional champion using validation only.

> <font color='#b45309'>**Common mistake**</font> Quoting **1.0** training accuracy in the slide footer. Replace it with validation recall and the sample size (**24** validation orders).

### <font color='purple'>Quiz 2</font>

**Question:** Unlimited tree train accuracy is **1.0** and validation recall is **0.917**. Which score should appear in the selection sentence?

**Options:**
- A) Training accuracy because it is highest
- B) Validation recall because test rows were held out
- C) Training recall because the tree memorised misses
- D) Test recall while depth is still changing

**Correct Answer:** B

**Explanation:**
- **A)** Training scores overstate generalisation.
- **B)** Validation is the agreed selection slice.
- **C)** Training recall rewards memorisation here.
- **D)** Test is locked until the rule is fixed.

---

## <font color='blue'>Topic 3: Refine the Pipeline</font> `30 min`

> <font color='purple'>**A provisional tree won validation. How do you refine prep and depth without undoing the split discipline from the data workshop?**</font>

### <font color='green'>Example: try one engineered column</font>

> <font color='purple'>**Does average rupees per item help or hurt validation recall on the unlimited tree?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **val_recall_with_avg 0.833** — lower than **0.917** — so the column is rejected.

```python
df["avg_item_rupees"] = (df["basket_rupees"] / df["item_count"]).round(2)
train, test = train_test_split(df, test_size=0.2, random_state=2615, stratify=df[TARGET])
train, val = train_test_split(train, test_size=0.25, random_state=2615, stratify=train[TARGET])
NUM2 = NUM + ["avg_item_rupees"]
pre2 = ColumnTransformer([("num", StandardScaler(), NUM2), ("cat", OneHotEncoder(drop="first", handle_unknown="ignore"), CAT)])
pipe = Pipeline([("pre", pre2), ("clf", DecisionTreeClassifier(max_depth=None, random_state=2611))])
pipe.fit(train, train[TARGET])
print("val_recall_with_avg", round(recall_score(val[TARGET], pipe.predict(val)), 3))
```

**Output**

```
val_recall_with_avg 0.833
```

#### <font color='#c2410c'>Code Explanation</font>

- row-wise engineering does not peek at validation labels.
- validation recall drops versus the four-feature baseline.
- peers should document the reject decision in chat.

> <font color='green'>**Result**</font> Not every engineered column stays; validation recall is the gate.

### <font color='green'>Extending it: cap depth after a validation sweep</font>

> <font color='purple'>**Which max_depth keeps validation recall 0.917 while lowering train accuracy below 1.0?**</font>

```python
for d in [3, 4, None]:
    pipe = Pipeline([("pre", pre), ("clf", DecisionTreeClassifier(max_depth=d, random_state=2611))])
    pipe.fit(train, train[TARGET])
    print("depth", d, "val_recall", round(recall_score(val[TARGET], pipe.predict(val)), 3))
```

**Output**

```
depth 3 val_recall 0.833
depth 4 val_recall 0.917
depth None val_recall 0.917
```

#### <font color='#c2410c'>Code Explanation</font>

- depth **4** and unlimited tie on validation recall.
- Topic 3 locks **depth 4** to reduce memorisation risk before test.
- sweeps use validation only — k-fold cross-validation waits for the next session.

> <font color='green'>**Result**</font> Refinement keeps the winning validation recall with a shallower tree.

<p align="center"><img src="images/05_depth_sweep_val_recall.png" alt="Bar chart of validation recall by tree depth 2 through unlimited on partner SLA data" width="900"></p>

### <font color='green'>Extending it: fit the refined finalist pipeline</font>

> <font color='purple'>**What train accuracy and validation recall print for depth 4?**</font>

```python
final_pipe = Pipeline([("pre", pre), ("clf", DecisionTreeClassifier(max_depth=4, random_state=2611))])
final_pipe.fit(train, train[TARGET])
print("train_acc", round(accuracy_score(train[TARGET], final_pipe.predict(train)), 3))
print("val_recall", round(recall_score(val[TARGET], final_pipe.predict(val)), 3))
```

**Output**

```
train_acc 0.958
val_recall 0.917
```

#### <font color='#c2410c'>Code Explanation</font>

- train accuracy falls from **1.0** to **0.958** while validation recall stays **0.917**.
- `final_pipe` bundles scaling, encoding, and the capped tree.
- test rows remain untouched in this cell.

> <font color='green'>**Result**</font> The refined pipeline is ready for one locked test read.

### <font color='purple'>Quiz 3</font>

**Question:** An engineered column drops validation recall from **0.917** to **0.833**. What should the prep log say?

**Options:**
- A) Ship the column because more features are always better
- B) Keep the column and tune on test instead
- C) Drop the column and keep the four-feature pipeline
- D) Refit the scaler on all **120** rows to recover recall

**Correct Answer:** C

**Explanation:**
- **A)** Extra columns can hurt validation.
- **B)** Test is not for tuning.
- **C)** Validation gate rejects the column.
- **D)** Full-sheet scaling reintroduces leakage.

---

## <font color='blue'>Topic 4: Ship the Readout</font> `18 min`

> <font color='purple'>**Leadership wants one sentence, not three notebooks. How do you report validation evidence plus an honest test read?**</font>

### <font color='green'>Example: locked test metrics</font>

> <font color='purple'>**What test recall and F1 print for the depth-4 finalist?**</font>

```python
pred_te = final_pipe.predict(test)
print("test_recall", round(recall_score(test[TARGET], pred_te), 3), "test_f1", round(f1_score(test[TARGET], pred_te), 3))
```

**Output**

```
test_recall 0.75 test_f1 0.72
```

#### <font color='#c2410c'>Code Explanation</font>

- test rows were not used to pick depth or features.
- recall **0.75** is lower than validation **0.917** — report both honestly.
- F1 matches recall here because precision and recall align on this slice.

> <font color='green'>**Result**</font> The holdout read is logged once after the validation rule is fixed.

<p align="center"><img src="images/06_test_readout_bar.png" alt="Bar chart of test recall 0.75 and test F1 0.72 for depth-4 tree on 24 orders" width="900"></p>

### <font color='green'>Extending it: one-line analyst brief</font>

> <font color='purple'>**What single report string should Ravi paste to leadership?**</font>

```python
print("report", f"SLA misses — validation recall {recall_score(val[TARGET], final_pipe.predict(val)):.2f} with depth-4 tree; test recall {recall_score(test[TARGET], pred_te):.2f} on {len(test)} orders.")
```

**Output**

```
report SLA misses — validation recall 0.92 with depth-4 tree; test recall 0.75 on 24 orders.
```

#### <font color='#c2410c'>Code Explanation</font>

- names the metric, model shape, validation score, test score, and sample size.
- uses validation recall as the selection headline, not training accuracy.
- partners can ask follow-up about false alarms without rerunning notebooks.

> <font color='green'>**Result**</font> The structured readout sounds like an analyst decision, not a screenshot war.

### <font color='purple'>Quiz 4</font>

**Question:** What belongs in the final workshop readout?

**Options:**
- A) Validation recall, model depth rule, test recall, and test sample size
- B) Training accuracy from every candidate notebook
- C) Test labels used to pick tree depth
- D) Zone names without any metric

**Correct Answer:** A

**Explanation:**
- **A)** Transparent rule plus holdout read.
- **B)** Training scores overstate quality.
- **C)** Depth was chosen on validation only.
- **D)** Features alone do not prove fit.

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Should Ravi have shipped the unlimited tree because training accuracy hit 1.0?**</font>

No. Topic 1 compared three models on the same **72 / 24 / 24** split; Topic 2 ranked on validation recall and named **tree_full** over logit; Topic 3 rejected a hurting feature, capped depth at **4**, and kept validation recall **0.917** with train accuracy **0.958**; Topic 4 reported test recall **0.75** on **24** orders in one sentence.

> <font color="red">**🎯 Instructor Note**</font> Poll answer: **validation** recall picks the model; training **1.0** was a warning, not a trophy.

```python
print("selection_workshop_ready", True)
```

**Output**

```
selection_workshop_ready True
```

#### <font color='#c2410c'>Code Explanation</font>

- the desk can rerun the same cells for audit without touching test twice.

### <font color='green'>Outcome</font>

| Leadership ask | Weak reply | Workshop reply |
|:--|:-:|:-:|
| “Which model ships?” | Highest training accuracy | Depth-**4** tree chosen on validation recall **0.917** |
| “Prove it generalises” | Retune on all **120** rows | Test recall **0.75** on **24** locked orders |
| “What changed in prep?” | Silent notebook edits | Rejected `avg_item_rupees` when validation recall fell |

> <font color='green'>**Therefore,**</font> Ravi should compare candidates on shared prep, select with validation recall (then F1), refine only changes that help validation, and paste validation plus test numbers with sample sizes in one brief.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Compare multiple supervised models on one problem end to end | Three pipelines on identical **72 / 24 / 24** slices. |
| Select a model using validation results, not training scores | **tree_full** beats logit on validation recall; train **1.0** is not the pick rule. |
| Refine a full supervised pipeline from data preparation to evaluation | Reject `avg_item_rupees`; cap depth at **4** with recall still **0.917**. |
| Present model choice and evidence in a short structured readout | One line: validation recall **0.92**, depth-**4** tree, test recall **0.75**, **n=24**. |
| **Practical value** | Partner desks ship models with evidence instead of notebook bragging rights. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.