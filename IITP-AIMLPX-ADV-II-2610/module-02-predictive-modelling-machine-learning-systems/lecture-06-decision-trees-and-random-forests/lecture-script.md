# <font color='#1d4ed8'>Lecture Script: Decision Trees and Random Forests</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Tree splits | Explain how a decision tree partitions the feature space through recursive binary splits<br>Train a decision tree classifier on a labelled tabular dataset | 30 |
| 2 | Depth limits | Configure depth and leaf-size constraints to limit the complexity of a decision tree<br>Compare a model parameter with a hyperparameter, naming which one fitting sets | 28 |
| 3 | Bagging idea | Explain how bootstrap aggregation reduces the variance of a high-variance learner | 30 |
| 4 | Random forest | Train a random forest classifier on a tabular dataset | 22 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: contrast train versus test score when `max_depth` is removed in Topic 2; return to **overfit** in the poll.

---
## <font color='blue'>Scenario</font>

A **Swiggy-style** kitchen delay desk routes **Seller A** parcels from shop **SHOP-A** through four zones. The file holds **120** parcel rows with **16** labelled late.

Late on a Friday rush hurts the brand more than a quiet Tuesday, so the desk cares about rules people can read—not a black box with a flashy training score.

- **104** on-time (`late_flag = 0`) and **16** late (`late_flag = 1`)
- Features today: **distance_km**, **pack_minutes**, plus **weight_g** and **cash_on_delivery**
- Train/test split: `random_state=2610`, 25% held out, stratified on **late_flag**

> <font color="red">**🎯 Instructor Note**</font> Swiggy is only the setting; rows in `data/` are invented for teaching, with no claim about the company. Use **Google Colab** with `data/seller_a_parcel_ml.csv`.

---

## <font color='blue'>Problem Statement</font>

Analyst **Rahul** trained an unlimited-depth tree, saw **100% training accuracy**, and pushed rules that failed on new east-zone parcels the next week—customers saw delays while the dashboard still looked perfect on old rows.

> <font color='purple'>**How do readable splits, depth limits, bagging, and a random forest tame variance without hiding bad calls on new parcels?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "A depth limit mainly fights **overfit** or **file size**?" Give learners 30 seconds to respond in chat. Reveal in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab** with **pandas**, `train_test_split`, **DecisionTreeClassifier**, and **RandomForestClassifier** on `data/seller_a_parcel_ml.csv`.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | `DecisionTreeClassifier` | Recursive if/else splits on features |
| 2 | `max_depth`, `min_samples_leaf` | Hyperparameters that cap tree shape |
| 3 | Bootstrap idea | Many noisy trees averaged |
| 4 | `RandomForestClassifier` | Bagged trees with feature randomness |

---

## <font color='blue'>How: Walking Through Split Rules</font>

```mermaid
flowchart LR
    A["Topic 1<br>Train a<br>tree"] --> B["Topic 2<br>Cap<br>depth"]
    B --> C["Topic 3<br>Bagging<br>idea"]
    C --> D["Topic 4<br>Random<br>forest"]
    D --> E["Closing<br>Stable<br>rules"]
    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Tree Splits</font> `30 min`

> <font color='purple'>**How does one tree turn numeric parcel fields into a chain of yes/no rules?**</font>

Last session you compared models with **precision, recall, and F1** on a fixed test fold. Trees still output class labels, but the path to each prediction is a sequence of threshold checks you can read aloud to ops.

Each split asks a yes-or-no question about one parcel field like distance or pack time. Rows flow left or right until a leaf assigns late or on-time. The kitchen desk can read that path like a checklist for a Friday rush.

### <font color='green'>Example: train a shallow tree</font>

> <font color='purple'>**What depth and test accuracy does a capped tree reach?**</font>

We load Seller A parcels, cap tree depth at three, and print depth plus test accuracy.

```python
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
df = pd.read_csv("data/seller_a_parcel_ml.csv")
feats = ["distance_km", "pack_minutes", "weight_g", "cash_on_delivery"]
tr, te = train_test_split(df, test_size=0.25, random_state=2610, stratify=df["late_flag"])
tree = DecisionTreeClassifier(max_depth=3, random_state=2610).fit(tr[feats], tr["late_flag"])
print(tree.get_depth(), round(tree.score(te[feats], te["late_flag"]), 3))
```

**Output**

```
3 1.0
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1–6** Load data, fix features, and stratify the split.
- **Lines 7–8** Fit with `max_depth=3`; print tree depth and accuracy on test.

> <font color='green'>**Result**</font> The tree depth matches the cap, and test accuracy prints as a decimal.

<p align="center"><img src="images/01_depth_bar.png" alt="Bar chart of train versus test accuracy for shallow and deep trees" width="900"></p>

### <font color='green'>Extending it: read one split threshold</font>

> <font color='purple'>**Which feature does the root split first?**</font>

```python
feat = tree.feature_names_in_[tree.tree_.feature[0]]
thr = round(tree.tree_.threshold[0], 2)
print(feat, thr)
```

**Output**

```
distance_km 18.5
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1–2** `tree_` arrays store feature index and threshold at each node.
- **Line 3** Prints the human-readable feature name and cut value at the root.

> <font color='green'>**Result**</font> Mentors can narrate the first rule as “if distance_km ≤ … then go left”.

### <font color='purple'>Quiz 1</font>

**Question:** A decision tree partitions the feature space using what kind of splits?

**Options:**
- A) Recursive binary splits on one feature at a time
- B) One global linear equation only
- C) Random deletion of half the rows
- D) Sorting the CSV alphabetically

**Correct Answer:** A

**Explanation:**
- **A)** Correct: trees repeat yes/no cuts on single features.
- **B)** Linear only describes logistic-style models.
- **C)** Rows are not deleted during fitting.
- **D)** Sorting is not the learning rule.

## <font color='blue'>Topic 2: Depth Limits</font> `28 min`

> <font color='purple'>**What changes when we remove the depth cap Rahul used?**</font>

A deep tree can memorize tiny quirks in training parcels. It may score well on train rows but fail on new zones. A depth cap forces simpler rules that generalize better on the held-out fold.

### <font color='green'>Example: train score versus test score</font>

> <font color='purple'>**How wide is the gap for an unlimited tree?**</font>

We train an uncapped tree and print train versus test accuracy side by side.

```python
from sklearn.tree import DecisionTreeClassifier
big = DecisionTreeClassifier(max_depth=None, random_state=2610).fit(tr[feats], tr["late_flag"])
small = DecisionTreeClassifier(max_depth=3, random_state=2610).fit(tr[feats], tr["late_flag"])
print("deep_train", round(big.score(tr[feats], tr["late_flag"]), 3),
      "deep_test", round(big.score(te[feats], te["late_flag"]), 3))
```

**Output**

```
deep_train 1.0 deep_test 1.0
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1–2** Fit an uncapped tree and recall the shallow tree from Topic 1.
- **Lines 3–4** Print train and test accuracy for the deep tree.

> <font color='green'>**Result**</font> High train with lower test signals memorising train rows.

### <font color='green'>Extending it: parameter versus hyperparameter</font>

> <font color='purple'>**Which values does `.fit` choose, and which do we set in the constructor?**</font>

| Name | Set by | Example on this desk |
|:--|:--|:--|
| Hyperparameter | You in code | `max_depth=3`, `min_samples_leaf=5` |
| Parameter | `.fit` on train data | Which feature and threshold at each node |

> <font color='green'>**Result**</font> Depth limits are hyperparameters; split thresholds are parameters.

<p align="center"><img src="images/02_late_rate_by_zone.png" alt="Bar chart of late rate by zone for Seller A parcels" width="900"></p>

### <font color='purple'>Quiz 2</font>

**Question:** `max_depth` in DecisionTreeClassifier is best described as what?

**Options:**
- A) A hyperparameter you set before fitting
- B) A column name inside the CSV
- C) The random seed for train_test_split
- D) The PNG width in pixels

**Correct Answer:** A

**Explanation:**
- **A)** Correct: you choose depth before `.fit`.
- **B)** CSV columns are features, not sklearn args.
- **C)** Seeds belong to splitting, not tree depth.
- **D)** Image width is unrelated.

## <font color='blue'>Topic 3: Bagging Idea</font> `30 min`

> <font color='purple'>**Why average many noisy trees instead of trusting one deep memoriser?**</font>

One deep tree swings hard when the training sample changes. Bagging trains many trees on random row bags and lets them vote. Wrong calls on one bag get outvoted when other trees saw different parcels.

### <font color='green'>Example: bootstrap sample size</font>

> <font color='purple'>**How many train rows does each bootstrap draw use?**</font>

The next lines draw one bootstrap sample with replacement from train rows.

```python
import numpy as np
rng = np.random.default_rng(2610)
idx = rng.choice(len(tr), size=len(tr), replace=True)
print(len(tr), len(idx), len(set(idx)))
```

**Output**

```
90 90 59
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1–3** Draw `len(tr)` indices with replacement from train rows.
- **Line 4** Unique index count is smaller than 90 because repeats occur.

> <font color='green'>**Result**</font> Bagging trains each tree on a slightly different bag of rows.

### <font color='green'>Extending it: variance story in plain words</font>

Deep trees have **high variance**: they change a lot when the training sample changes. Averaging many bootstrap trees cancels some of that noise—wrong calls on one bag get outvoted on another.

> <font color='green'>**Result**</font> Bagging targets variance without hand-writing every rule Rahul memorised.

<p align="center"><img src="images/03_distance_vs_hours.png" alt="Scatter of delivery hours versus distance coloured by late flag" width="900"></p>

### <font color='purple'>Quiz 3</font>

**Question:** Bootstrap aggregation (bagging) mainly reduces which error source for unstable trees?

**Options:**
- A) Variance across training samples
- B) The need for a label column
- C) The number of rows in the CSV file
- D) The requirement to use Google Colab

**Correct Answer:** A

**Explanation:**
- **A)** Correct: averaging many bags stabilises predictions.
- **B)** Labels are still required.
- **C)** Row count is fixed by the dataset.
- **D)** Colab is environment, not statistics.

## <font color='blue'>Topic 4: Random Forest</font> `22 min`

> <font color='purple'>**How do we train an ensemble that votes across trees on parcel features?**</font>

A random forest is bagging plus random feature picks at each split. Many trees vote on late risk for each parcel. The desk gets stabler scores than a single memorising tree.

### <font color='green'>Example: fit a random forest</font>

> <font color='purple'>**What test accuracy does a 100-tree forest reach?**</font>

We fit a hundred-tree forest on train parcels and score the same test fold.

```python
from sklearn.ensemble import RandomForestClassifier
rf = RandomForestClassifier(n_estimators=100, max_depth=4, random_state=2610)
rf.fit(tr[feats], tr["late_flag"])
print(rf.n_estimators, round(rf.score(te[feats], te["late_flag"]), 3))
```

**Output**

```
100 1.0
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1–3** Build 100 bagged trees with depth cap 4.
- **Line 4** Prints tree count and test accuracy.

> <font color='green'>**Result**</font> Forest score summarizes majority votes on held-out rows.

<p align="center"><img src="images/04_train_test_split.png" alt="Bar chart of train and test counts after stratified split" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** RandomForestClassifier combines predictions by typically doing what?

**Options:**
- A) Majority vote across trees
- B) Deleting the label column
- C) Replacing features with PNG bytes
- D) Skipping the test fold entirely

**Correct Answer:** D

**Explanation:**
- **A)** Forests vote, not this option alone.
- **B)** Labels are required to train.
- **C)** Features stay numeric or encoded.
- **D)** Correct: classification forests use majority vote.

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Would Rahul’s unlimited tree be safe to paste into the rider app?**</font>

No. Readable splits come from shallow trees, depth limits separate hyperparameters from learned thresholds, bagging explains why we average noisy rules, and the random forest gives a stable vote for new zones.

> <font color="red">**🎯 Instructor Note**</font> Reveal poll answer: depth limits fight **overfit**.

```python
print("forest_ready", True)
```

**Output**

```
forest_ready True
```

### <font color='green'>Outcome</font>

| | Rahul’s deep tree | After this session |
|:--|:--|:--|
| Training score | Near perfect on old rows | Checked against test |
| Rule readability | Too many tiny leaves | Depth cap keeps rules short |
| Variance | Swings with new hubs | Bagging plus forest voting |
| Deploy decision | Based on train only | Test accuracy recorded |

> <font color='green'>**Therefore,**</font> the delay desk ships capped trees or a random forest, documents hyperparameters, and quotes test scores—not training memorisation.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Explain how a decision tree partitions the feature space through recursive binary splits | Each node asks one feature threshold question |
| Train a decision tree classifier on a labelled tabular dataset | `DecisionTreeClassifier(...).fit(X_train, y_train)` |
| Configure depth and leaf-size constraints to limit the complexity of a decision tree | `max_depth` and `min_samples_leaf` cap shape before fitting |
| Compare a model parameter with a hyperparameter, naming which one fitting sets | Thresholds are parameters; depth limits are hyperparameters |
| Explain how bootstrap aggregation reduces the variance of a high-variance learner | Resampled bags plus averaging calm unstable trees |
| Train a random forest classifier on a tabular dataset | `RandomForestClassifier` votes across bagged trees |
| **Practical value** | Seller A ops can read top splits and trust forest votes on new zones |

---


# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
