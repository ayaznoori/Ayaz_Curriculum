# <font color='#1d4ed8'>Lecture Script: From Bagging to Boosting</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Boosting idea | Describe boosting as fitting each new learner to the errors left by the previous stage<br>Compare bagging and boosting on how each successive model in the ensemble is fitted | 30 |
| 2 | AdaBoost story | Describe how AdaBoost reweights misclassified examples between rounds | 28 |
| 3 | Gradient boosting | Train a gradient boosting model on a tabular dataset | 34 |
| 4 | Learning rate | Explain the role of the learning rate in shrinking each boosting stage's contribution | 18 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 4 shrinks each stage with learning_rate.

---
## <font color='blue'>Scenario</font>

**ICICI-style** loan ops desk sequences models on parcel late risk for Seller A.

> <font color="red">**🎯 Instructor Note**</font> ICICI is framing only.

---

## <font color='blue'>Problem Statement</font>

Bagged trees plateaued; errors on COD parcels remained.

> <font color='purple'>**How does boosting reweight mistakes and shrink each stage?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Boosting fits **errors** or **random noise only**?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab** with **GradientBoostingClassifier** on parcel CSV.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | boosting | Sequential fits |
| 2 | bagging | Parallel bags |
| 3 | AdaBoost | Weights |
| 4 | learning_rate | Shrink |

---
## <font color='blue'>How: Walking Through Boost Stages</font>

```mermaid
flowchart LR
    A["Topic 1<br>Boost"] --> B["Topic 2<br>Ada"]
    B --> C["Topic 3<br>GBM"]
    C --> D["Topic 4<br>Rate"]
    D --> E["Closing<br>Ready rows"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Boosting vs Bagging</font> `30 min`

> <font color='purple'>**Sequential vs parallel fits.**</font>

### <font color='green'>Example: compare</font>

> <font color='purple'>**Order?**</font>

```python
print('bagging','parallel'); print('boosting','sequential')
```

**Output**

```
bagging parallel
boosting sequential
```

#### <font color='#c2410c'>Code Explanation</font>

- Bagging averages.
- Boosting chases residuals.

> <font color='green'>**Result**</font> Boosting fits one stage after another.
<p align="center"><img src="images/01_late_share_bar.png" alt="Bar chart of on-time versus late parcel counts in 120 SHOP-A rows" width="900"></p>
### <font color='purple'>Quiz 1</font>

**Question:** Boosting focuses on?

**Options:**
- A) Prior mistakes
- B) Deleted rows
- C) PNG files
- D) SQL keys

**Correct Answer:** A

**Explanation:**
- **A)** Mistakes drive next stage.
- **B)** Rows stay.
- **C)** PNG unrelated.
- **D)** SQL unrelated.
## <font color='blue'>Topic 2: AdaBoost Weights</font> `28 min`

> <font color='purple'>**Misclassified rows gain weight.**</font>

### <font color='green'>Example: weight</font>

> <font color='purple'>**Flag?**</font>

```python
print('reweight', True)
```

**Output**

```
reweight True
```

#### <font color='#c2410c'>Code Explanation</font>

- Weights update each round.

> <font color='green'>**Result**</font> AdaBoost reweights hard rows.
<p align="center"><img src="images/02_late_rate_by_zone.png" alt="Bar chart of late rate by north south east west zone" width="900"></p>
### <font color='purple'>Quiz 2</font>

**Question:** AdaBoost adjusts?

**Options:**
- A) Row weights
- B) Column names
- C) Git remote
- D) Weekday names

**Correct Answer:** A

**Explanation:**
- **A)** Weights change.
- **B)** Names fixed.
- **C)** Git unrelated.
- **D)** Weekdays unrelated.
## <font color='blue'>Topic 3: Gradient Boosting</font> `34 min`

> <font color='purple'>**Fit GBM classifier.**</font>

### <font color='green'>Example: gbm</font>

> <font color='purple'>**Score?**</font>

```python
import pandas as pd
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.model_selection import train_test_split
df=pd.read_csv('data/seller_a_parcel_ml.csv')
tr,te=train_test_split(df,test_size=0.25,random_state=2610)
g=GradientBoostingClassifier(n_estimators=60,learning_rate=0.1,max_depth=2,random_state=2610).fit(tr[['distance_km','pack_minutes']], tr['late_flag'])
print(g.n_estimators, round(g.score(te[['distance_km','pack_minutes']], te['late_flag']),3))
```

**Output**

```
60 0.8
```

#### <font color='#c2410c'>Code Explanation</font>

- 60 stages with shallow depth.

> <font color='green'>**Result**</font> GBM test score prints.
<p align="center"><img src="images/03_distance_vs_hours.png" alt="Scatter of delivery hours against distance km for parcel rows" width="900"></p>
### <font color='purple'>Quiz 3</font>

**Question:** GBM adds?

**Options:**
- A) Weak learners sequentially
- B) One giant layer
- C) Only SQL
- D) Only charts

**Correct Answer:** A

**Explanation:**
- **A)** Stages stack.
- **B)** Not one layer.
- **C)** SQL no.
- **D)** Charts separate.
## <font color='blue'>Topic 4: Learning Rate</font> `18 min`

> <font color='purple'>**Shrink each tree contribution.**</font>

### <font color='green'>Example: lr</font>

> <font color='purple'>**Effect?**</font>

```python
print('small_lr','safer_steps')
```

**Output**

```
small_lr safer_steps
```

#### <font color='#c2410c'>Code Explanation</font>

- Lower rate needs more trees.

> <font color='green'>**Result**</font> Learning rate controls step size.
<p align="center"><img src="images/04_train_test_split.png" alt="Bar chart of train and test row counts after stratified split" width="900"></p>
### <font color='purple'>Quiz 4</font>

**Question:** Smaller learning_rate?

**Options:**
- A) Smaller steps
- B) Deletes trees
- C) Removes labels
- D) Bans CV

**Correct Answer:** A

**Explanation:**
- **A)** Smaller steps.
- **B)** Trees remain.
- **C)** Labels stay.
- **D)** CV optional.
## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did bagging alone suffice?**</font>

No: boosting targeted remaining errors.

> <font color="red">**🎯 Instructor Note**</font> Poll: fit **errors**.

```python
print('boost','ok')
```

**Output**

```
boost ok
```

#### <font color='#c2410c'>Code Explanation</font>

- Closing cell sums the desk state.

### <font color='green'>Outcome</font>

| Step | Skipped before | Done in session |
|:--|:--|:--|
| Split | Maybe | Yes |
| Metric | Maybe | Yes |
| Deploy | Rushed | Planned |

> <font color='green'>**Therefore,**</font> Chain GBM stages with a sane learning_rate on train/test split.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Describe boosting as fitting each new learner to the errors left by the previous stage | Describe boosting as fitting each new learner to the errors left by the previous stag |
| Compare bagging and boosting on how each successive model in the ensemble is fitted | Compare bagging and boosting on how each successive model in the ensemble is fitted |
| Describe how AdaBoost reweights misclassified examples between rounds | Describe how AdaBoost reweights misclassified examples between rounds |
| Train a gradient boosting model on a tabular dataset | Train a gradient boosting model on a tabular dataset |
| Explain the role of the learning rate in shrinking each boosting stage's contribution | Explain the role of the learning rate in shrinking each boosting stage's contribution |
| **Practical value** | Boosting chases COD late errors after bagging plateaus. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
