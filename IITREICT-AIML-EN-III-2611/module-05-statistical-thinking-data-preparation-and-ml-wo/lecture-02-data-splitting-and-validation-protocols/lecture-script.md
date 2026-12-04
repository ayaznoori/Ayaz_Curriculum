# <font color='#1d4ed8'>Lecture Script: Data Splitting and Validation Protocols</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Holdout train and test | Split data into training and test sets and explain why the split exists | 30 |
| 2 | Add validation | Use a validation set to guide modelling decisions and keep the test set for the final check | 32 |
| 3 | Spot memorising | Recognise overfitting, a model that memorises its training data, as the reason validation protocols exist | 30 |
| 4 | Audit the test lock | Check that no test data is used while a model is being built | 18 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 2 on the **72/24/24** split; Topic 3 contrasts **1.0** train accuracy on the deep tree with validation.

---
## <font color='blue'>Scenario</font>

| | Before the protocol fix | After the protocol fix |
|:-:|:-|:-|
| **Desk** | **Amazon India-style** campus fresh SLA room | Same invented export |
| **Habit** | Fit and tune on all **120** rows, then quote accuracy to leadership | **Train**, **validation**, and **test** slices with one final test read |
| **Rows** | `data/campus_fresh_sla.csv` with **sla_miss_flag** when delivery minutes cross **33** | Same file; only the workflow changes |

> <font color="red">**🎯 Instructor Note**</font> Amazon India is only the setting; orders are invented for teaching. Upload `data/` in **Google Colab**. Fixed run date **4 December 2026**.

---

## <font color='blue'>Problem Statement</font>

After the ML workflow session named **prepare → split → train → evaluate**, analyst Kavya still merged train and test while tuning a tree. Leadership saw **95%** on rows she had already peeked at, then missed SLA misses on the next delivery week because the model memorised noise.

> <font color='purple'>**How do you split train, validation, and test, tune only on validation, spot overfitting, and prove test rows stayed out of training?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Where should you pick tree **depth** — **training**, **validation**, or **test** accuracy?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab**, **pandas**, **scikit-learn** `train_test_split`, and **`data/campus_fresh_sla.csv`** (**120** rows). You framed supervised targets and the **fit** pattern last session; today you lock the **split** before any tuning.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | train_test_split | Hold out unseen rows |
| 2 | second split | Carve validation for tuning |
| 3 | DecisionTreeClassifier | Show train vs validation gap |
| 4 | order_id audit | Confirm test never entered fit |

---
## <font color='blue'>How: Walking Through the Fresh SLA Room</font>

```mermaid
flowchart LR
    A["Topic 1<br>Train and test"] --> B["Topic 2<br>Validation"]
    B --> C["Topic 3<br>Overfitting"]
    C --> D["Topic 4<br>Test lock"]
    D --> E["Closing<br>Honest score"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Holdout Train and Test</font> `30 min`

> <font color='purple'>**You named prepare and evaluate in the ML workflow. Why keep a test slice that never enters training?**</font>

### <font color='green'>Example: load the SLA table</font>

> <font color='purple'>**How many rows and what miss rate does the flag show?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **120** rows and a miss rate near **0.49**.

```python
import pandas as pd
df = pd.read_csv("data/campus_fresh_sla.csv")
TARGET = "sla_miss_flag"
print("rows", len(df))
print("miss_rate", round(df[TARGET].mean(), 3))
```

**Output**

```
rows 120
miss_rate 0.492
```

#### <font color='#c2410c'>Code Explanation</font>

- read_csv loads the invented fresh SLA export.
- TARGET names the binary miss label.
- miss_rate is the mean of the flag column.

> <font color='green'>**Result**</font> The desk tracks **sla_miss_flag** on **120** campus orders.

<p align="center"><img src="images/02_miss_rate_bar.png" alt="Bar chart of sla_miss_flag rate near 0.49 on 120 orders" width="900"></p>

### <font color='green'>Extending it: first holdout split</font>

> <font color='purple'>**What train and test sizes print when you hold out 20% with a fixed seed?**</font>

```python
from sklearn.model_selection import train_test_split
train, test = train_test_split(df, test_size=0.2, random_state=2615, stratify=df[TARGET])
print(len(train), len(test))
print("test_miss_rate", round(test[TARGET].mean(), 3))
```

**Output**

```
96 24
test_miss_rate 0.5
```

> <font color='green'>**Result**</font> **96** rows train and **24** test stay separate so the test week is not memorised.

> <font color='#b45309'>**Common mistake**</font> Shuffling without `stratify` can leave test with almost no misses; stratify keeps class balance.

### <font color='purple'>Quiz 1</font>

**Question:** Why hold out a test set at all?

**Options:**
- A) To give the model more parameters
- B) To delete outliers from training
- C) To score on rows that were not used while building the model
- D) To replace validation later

**Correct Answer:** C

**Explanation:**
- **A)** Parameters are a model choice, not a split reason.
- **B)** Outliers are handled in cleaning, not by hiding test rows.
- **C)** Test rows simulate an unseen future batch.
- **D)** Validation and test serve different roles.

## <font color='blue'>Topic 2: Add Validation</font> `32 min`

> <font color='purple'>**If test is locked, where can you compare tree depths before the final report?**</font>

### <font color='green'>Example: 60 20 20 split</font>

> <font color='purple'>**What three sizes print?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **72**, **24**, and **24**.

```python
from sklearn.model_selection import train_test_split
train, rest = train_test_split(df, test_size=0.4, random_state=2615, stratify=df[TARGET])
val, test = train_test_split(rest, test_size=0.5, random_state=2615, stratify=rest[TARGET])
FEATS = ["distance_km", "basket_rupees", "item_count", "rain_flag"]
print(len(train), len(val), len(test))
```

**Output**

```
72 24 24
```

#### <font color='#c2410c'>Code Explanation</font>

- first split keeps 60 percent for train.
- second split halves the rest into validation and test.
- FEATS lists numeric inputs for trees.

> <font color='green'>**Result**</font> **72** train, **24** validation, and **24** test rows support an honest workflow.

<p align="center"><img src="images/01_split_sizes_bar.png" alt="Bar chart train 72 validation 24 test 24 after split" width="900"></p>

### <font color='green'>Extending it: tune depth on validation only</font>

> <font color='purple'>**Which max_depth wins on validation scores?**</font>

```python
from sklearn.tree import DecisionTreeClassifier
best_d, best_sc = 2, 0.0
for d in [2, 4, 8]:
    m = DecisionTreeClassifier(max_depth=d, random_state=0).fit(train[FEATS], train[TARGET])
    sc = m.score(val[FEATS], val[TARGET])
    if sc > best_sc:
        best_d, best_sc = d, sc
print("best_depth", best_d, "val_score", round(best_sc, 3))
```

**Output**

```
best_depth 2 val_score 0.75
```

> <font color='green'>**Result**</font> Depth **2** wins on validation; test labels stay unused.

<p align="center"><img src="images/04_depth_val_scores_bar.png" alt="Bar chart validation accuracy by max depth 2 4 8" width="900"></p>

<p align="center"><img src="images/06_split_miss_rate_bar.png" alt="Bar chart stratified miss rate similar across train validation test" width="900"></p>

### <font color='purple'>Quiz 2</font>

**Question:** Where should you pick tree depth during training?

**Options:**
- A) Validation accuracy
- B) Test accuracy refreshed every cell
- C) Training accuracy only
- D) Random shuffle of test labels

**Correct Answer:** A

**Explanation:**
- **A)** Validation is for modelling choices.
- **B)** Re-scoring test each cell leaks information.
- **C)** Training accuracy rewards memorising.
- **D)** Shuffling test labels destroys the evaluation set.

## <font color='blue'>Topic 3: Spot Memorising</font> `30 min`

> <font color='purple'>**When train accuracy hits 1.0 but validation stalls, what failure mode are you seeing?**</font>

### <font color='green'>Example: deep tree vs shallow tree</font>

> <font color='purple'>**What train and validation scores print for each tree?**</font>

```python
from sklearn.tree import DecisionTreeClassifier
deep = DecisionTreeClassifier(max_depth=None, random_state=0).fit(train[FEATS], train[TARGET])
print("deep_train", round(deep.score(train[FEATS], train[TARGET]), 3))
print("deep_val", round(deep.score(val[FEATS], val[TARGET]), 3))
```

**Output**

```
deep_train 1.0
deep_val 0.75
```

#### <font color='#c2410c'>Code Explanation</font>

- max_depth None lets the tree grow until leaves are pure.
- train score uses the same rows that built the tree.

> <font color='green'>**Result**</font> A perfect **1.0** train score with a lower validation score signals memorising.

<p align="center"><img src="images/03_overfit_train_val_bar.png" alt="Bar chart deep tree train 1.0 validation 0.75 shallow tree train 0.93 validation 0.75" width="900"></p>

### <font color='green'>Extending it: cap depth</font>

> <font color='purple'>**Does a shallow tree still memorise every train row?**</font>

```python
shallow = DecisionTreeClassifier(max_depth=3, random_state=0).fit(train[FEATS], train[TARGET])
print("shallow_train", round(shallow.score(train[FEATS], train[TARGET]), 3))
print("shallow_val", round(shallow.score(val[FEATS], val[TARGET]), 3))
```

**Output**

```
shallow_train 0.931
shallow_val 0.75
```

> <font color='green'>**Result**</font> Capping depth lowers train accuracy while validation stays at **0.75**, which is the trade validation exists to manage.

<p align="center"><img src="images/05_delivery_minutes_hist.png" alt="Histogram of delivery minutes with vertical line at 33 minute SLA cut" width="900"></p>

### <font color='purple'>Quiz 3</font>

**Question:** Which pattern best describes overfitting here?

**Options:**
- A) Train and validation scores both equal 0.5 always
- B) Test rows are added into training each epoch
- C) Validation replaces the need for any test set
- D) Train accuracy much higher than validation on the same features

**Correct Answer:** D

**Explanation:**
- **A)** Equal low scores suggest underfitting, not memorising.
- **B)** That is leakage, a separate mistake.
- **C)** Test still gives one final honest read.
- **D)** The deep tree shows high train and lower validation accuracy.

## <font color='blue'>Topic 4: Audit the Test Lock</font> `18 min`

> <font color='purple'>**Before the final report, how do you prove test order ids never entered the fit set?**</font>

### <font color='green'>Example: leakage count</font>

> <font color='purple'>**How many test ids appear in train or validation?**</font>

```python
used = set(train["order_id"]) | set(val["order_id"])
print("test_in_train", int(test["order_id"].isin(used).sum()))
```

**Output**

```
test_in_train 0
```

#### <font color='#c2410c'>Code Explanation</font>

- used collects ids from train and validation only.
- isin counts overlap with test ids.

> <font color='green'>**Result**</font> **Zero** test orders leaked into training rows.

### <font color='green'>Extending it: one final test score</font>

> <font color='purple'>**After fitting on train plus validation, what test accuracy prints once?**</font>

```python
import pandas as pd
tv = pd.concat([train, val], ignore_index=True)
final = DecisionTreeClassifier(max_depth=3, random_state=0).fit(tv[FEATS], tv[TARGET])
print("final_test_score", round(final.score(test[FEATS], test[TARGET]), 3))
```

**Output**

```
final_test_score 0.792
```

> <font color='green'>**Result**</font> Test accuracy **0.792** is reported once after choices were made on validation.

### <font color='purple'>Quiz 4</font>

**Question:** When should test labels enter the notebook?

**Options:**
- A) Every time you change a hyperparameter
- B) Once, after the model choice is fixed
- C) Before exploring features in pandas
- D) Never, even for the final slide

**Correct Answer:** B

**Explanation:**
- **A)** Repeated test reads invalidate the holdout.
- **B)** One final check is the purpose of the test split.
- **C)** Exploration belongs on train and validation only.
- **D)** You still need a single honest test metric.

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did Kavya need locked test rows, validation tuning, and an overfitting check?**</font>

Yes. Topic 1 held out **24** test rows, Topic 2 tuned depth **2** on validation, Topic 3 showed **1.0** train memorising, and Topic 4 kept **0** test ids inside training.

> <font color="red">**🎯 Instructor Note**</font> Poll answer: tune depth on **validation**, not test.

```python
print(int(df[TARGET].sum()), "misses", "of", len(df))
```

**Output**

```
59 misses of 120
```

#### <font color='#c2410c'>Code Explanation</font>

- sums miss flags for the closing slide.

### <font color='green'>Outcome</font>

| Step | Skipped before | Done today |
|:--|:-:|:-:|
| Test holdout | Yes | 24 rows aside |
| Validation tuning | Yes | depth 2 on val |
| Overfitting check | Yes | 1.0 train vs 0.75 val |
| Test leakage | Yes | 0 shared ids |

> <font color='green'>**Therefore,**</font> Kavya should split **72/24/24**, tune on validation, watch train versus validation gaps, and touch test labels only once for the **0.792** final read.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Split data into training and test sets and explain why the split exists | **96/24** then **72/24/24** hold future rows out of fit. |
| Use a validation set to guide modelling decisions and keep the test set for the final check | Validation picked depth **2**; test waited until the end. |
| Recognise overfitting, a model that memorises its training data, as the reason validation protocols exist | Deep tree **1.0** train with **0.75** validation shows memorising. |
| Check that no test data is used while a model is being built | **test_in_train 0** before the single final test score. |
| **Practical value** | Fresh SLA desks can ship an honest miss-rate forecast instead of a rehearsed accuracy slide. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.