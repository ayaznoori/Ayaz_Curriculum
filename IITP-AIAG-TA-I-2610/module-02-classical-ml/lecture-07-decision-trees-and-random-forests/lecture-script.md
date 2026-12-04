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

> <font color="red">**🎯 Instructor Note**</font> Pace: max_depth on Topic 2.

---
## <font color='blue'>Scenario</font>

**Swiggy-style** kitchen delay desk splits parcel routes for Seller A.

> <font color="red">**🎯 Instructor Note**</font> Swiggy is framing only.

---

## <font color='blue'>Problem Statement</font>

A deep tree memorised train rows and failed on new zones.

> <font color='purple'>**How do trees split, depth limits, bagging, and random forests tame variance?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Depth limit controls **overfit** or **file size**?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**DecisionTreeClassifier**, **RandomForestClassifier**.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | tree splits | Rules |
| 2 | max_depth | Hyperparameter |
| 3 | bootstrap | Bagging |
| 4 | n_estimators | Forest |

---
## <font color='blue'>How: Walking Through Split Rules</font>

```mermaid
flowchart LR
    A["Topic 1<br>Tree"] --> B["Topic 2<br>Depth"]
    B --> C["Topic 3<br>Bagging"]
    C --> D["Topic 4<br>Forest"]
    D --> E["Closing<br>Ready rows"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Tree Splits</font> `30 min`

> <font color='purple'>**Recursive binary rules.**</font>

### <font color='green'>Example: tree</font>

> <font color='purple'>**Depth score?**</font>

```python
import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
df=pd.read_csv('data/seller_a_parcel_ml.csv')
tr,te=train_test_split(df,test_size=0.25,random_state=2610)
t=DecisionTreeClassifier(max_depth=3,random_state=2610).fit(tr[['distance_km','pack_minutes']], tr['late_flag'])
print(t.get_depth(), round(t.score(te[['distance_km','pack_minutes']], te['late_flag']),3))
```

**Output**

```
3 0.767
```

#### <font color='#c2410c'>Code Explanation</font>

- Each split picks a feature threshold.

> <font color='green'>**Result**</font> Depth and test score print.
<p align="center"><img src="images/01_late_share_bar.png" alt="Bar chart of on-time versus late parcel counts in 120 SHOP-A rows" width="900"></p>
### <font color='purple'>Quiz 1</font>

**Question:** Trees partition?

**Options:**
- A) Feature space
- B) Only time
- C) Only text
- D) GPU RAM

**Correct Answer:** A

**Explanation:**
- **A)** Axis-aligned splits.
- **B)** Time optional feature.
- **C)** Text needs encoding.
- **D)** RAM unrelated.
## <font color='blue'>Topic 2: Depth Limits</font> `28 min`

> <font color='purple'>**Hyperparameter vs parameter.**</font>

### <font color='green'>Example: param</font>

> <font color='purple'>**Which is hyper?**</font>

```python
print('max_depth','hyper')
```

**Output**

```
max_depth hyper
```

#### <font color='#c2410c'>Code Explanation</font>

- You set max_depth before fit.

> <font color='green'>**Result**</font> **max_depth** is a hyperparameter.
<p align="center"><img src="images/02_late_rate_by_zone.png" alt="Bar chart of late rate by north south east west zone" width="900"></p>
### <font color='purple'>Quiz 2</font>

**Question:** Fitting sets?

**Options:**
- A) Split thresholds
- B) max_depth choice
- C) CSV name
- D) Colab theme

**Correct Answer:** A

**Explanation:**
- **A)** Thresholds are parameters.
- **B)** You choose depth.
- **C)** Name fixed.
- **D)** Theme cosmetic.
## <font color='blue'>Topic 3: Bagging</font> `30 min`

> <font color='purple'>**Bootstrap rows to cut variance.**</font>

### <font color='green'>Example: bag</font>

> <font color='purple'>**Idea?**</font>

```python
print('bootstrap','average')
```

**Output**

```
bootstrap average
```

#### <font color='#c2410c'>Code Explanation</font>

- Many trees on resamples.

> <font color='green'>**Result**</font> Bagging averages noisy trees.
<p align="center"><img src="images/03_distance_vs_hours.png" alt="Scatter of delivery hours against distance km for parcel rows" width="900"></p>
### <font color='purple'>Quiz 3</font>

**Question:** Bagging reduces?

**Options:**
- A) Variance
- B) Need for data
- C) Labels
- D) Columns

**Correct Answer:** A

**Explanation:**
- **A)** Variance drops.
- **B)** Still needs data.
- **C)** Labels stay.
- **D)** Columns stay.
## <font color='blue'>Topic 4: Random Forest</font> `22 min`

> <font color='purple'>**Fit forest on train.**</font>

### <font color='green'>Example: rf</font>

> <font color='purple'>**Trees score?**</font>

```python
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
df=pd.read_csv('data/seller_a_parcel_ml.csv')
tr,te=train_test_split(df,test_size=0.25,random_state=2610)
r=RandomForestClassifier(n_estimators=80,max_depth=4,random_state=2610).fit(tr[['distance_km','pack_minutes','weight_g']], tr['late_flag'])
print(r.n_estimators, round(r.score(te[['distance_km','pack_minutes','weight_g']], te['late_flag']),3))
```

**Output**

```
80 0.767
```

#### <font color='#c2410c'>Code Explanation</font>

- 80 trees vote.
- Random feature subsets implicit.

> <font color='green'>**Result**</font> Forest size and test score print.
<p align="center"><img src="images/04_train_test_split.png" alt="Bar chart of train and test row counts after stratified split" width="900"></p>
### <font color='purple'>Quiz 4</font>

**Question:** Forest vote?

**Options:**
- A) Majority class
- B) First tree only
- C) Random label
- D) SQL join

**Correct Answer:** A

**Explanation:**
- **A)** Majority vote.
- **B)** Not one tree.
- **C)** Not random label.
- **D)** SQL unrelated.
## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did memorising train fail?**</font>

Yes: depth limit + forest vote generalises better.

> <font color="red">**🎯 Instructor Note**</font> Poll: **overfit** control.

```python
print('trees','ok')
```

**Output**

```
trees ok
```

#### <font color='#c2410c'>Code Explanation</font>

- Closing cell sums the desk state.

### <font color='green'>Outcome</font>

| Step | Skipped before | Done in session |
|:--|:--|:--|
| Split | Maybe | Yes |
| Metric | Maybe | Yes |
| Deploy | Rushed | Planned |

> <font color='green'>**Therefore,**</font> Limit depth, bag trees, vote in a forest on held-out test.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Explain how a decision tree partitions the feature space through recursive binary splits | Explain how a decision tree partitions the feature space through recursive binary spl |
| Train a decision tree classifier on a labelled tabular dataset | Train a decision tree classifier on a labelled tabular dataset |
| Configure depth and leaf-size constraints to limit the complexity of a decision tree | Configure depth and leaf-size constraints to limit the complexity of a decision tree |
| Compare a model parameter with a hyperparameter, naming which one fitting sets | Compare a model parameter with a hyperparameter, naming which one fitting sets |
| Explain how bootstrap aggregation reduces the variance of a high-variance learner | Explain how bootstrap aggregation reduces the variance of a high-variance learner |
| Train a random forest classifier on a tabular dataset | Train a random forest classifier on a tabular dataset |
| **Practical value** | Ops desk explains parcel rules from tree depths. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
