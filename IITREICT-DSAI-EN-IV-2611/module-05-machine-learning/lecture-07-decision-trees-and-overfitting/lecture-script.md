# <font color='#1d4ed8'>Lecture Script: Decision Trees and Overfitting</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | How trees split | Explain how a decision tree splits data to make predictions | 28 |
| 2 | Train a tree | Train and visualise a decision tree classifier | 30 |
| 3 | Spot overfit | Recognise overfitting and control it with depth and pruning | 32 |
| 4 | Read rules | Read a fitted tree as a set of business rules | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 2 shows train 1.0 vs lower validation; Topic 3 caps depth at 3.

---
## <font color='blue'>Scenario</font>

Hub lead whiteboard: box **if distance > 12 km then check COD** — same spirit as a fitted tree.

> <font color="red">**🎯 Instructor Note**</font> Flipkart framing only; Colab + CSV.

---

## <font color='blue'>Problem Statement</font>

Intern Sahil grew a tree until train accuracy hit 100%. Monday validation stalled at 75% while leadership expected 90%.

> <font color='purple'>**How do decision trees split, when is train-perfect a warning, and how do depth limits help?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Train accuracy 1.0 with worse validation means **overfit** or **underfit**? Options: **overfit**, **underfit**, **perfect generalisation**." Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab**, **pandas**, **DecisionTreeClassifier**, **`data/flipkart_last_mile.csv`**.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | splits | if-then |
| 2 | fit | train vs val |
| 3 | max_depth | limit depth |
| 4 | tree_ | read rule |

---
## <font color='blue'>How: Walking Through the Rule Tree Wall</font>

```mermaid
flowchart LR
    A["Topic 1<br>How trees split"] --> B["Topic 2<br>Train a tree"]
    B --> C["Topic 3<br>Spot overfit"]
    C --> D["Topic 4<br>Read rules"]
    D --> E["Closing<br>Ready rows"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: How Trees Split</font> `28 min`

> <font color='purple'>**Logistic used one smooth curve. How does a tree cut the feature space?**</font>

### <font color='green'>Example: tree shape</font>

> <font color='purple'>**How many nodes and what depth print for a full tree?**</font>

```python
import pandas as pd
from sklearn.tree import DecisionTreeClassifier
df = pd.read_csv("data/flipkart_last_mile.csv")
tr = df.iloc[:72]
m = DecisionTreeClassifier(random_state=42).fit(tr[["distance_km", "weight_kg", "is_cod"]], tr["late_flag"])
print(m.tree_.node_count, m.get_depth())
```

**Output**

```
31 8
```

#### <font color='#c2410c'>Code Explanation</font>

- DecisionTreeClassifier builds nested splits.
- node_count includes leaves.

> <font color='green'>**Result**</font> Each node is a yes-no rule on one feature.

<p align="center"><img src="images/01_tree_size.png" alt="01 tree size.png" width="900"></p>

### <font color='purple'>Quiz 1</font>

**Question:** A split chooses?

**Options:**
- A) Feature and cutoff
- B) Only row colour
- C) File extension
- D) Poll answer

**Correct Answer:** A

**Explanation:**
- **A)** Trees cut on feature thresholds.
- **B)** Colours are not splits.
- **C)** Files are unrelated.
- **D)** Polls are teaching tools.
## <font color='blue'>Topic 2: Train a Tree</font> `30 min`

> <font color='purple'>**What happens to accuracy on train versus validation for a deep tree?**</font>

### <font color='green'>Example: train vs val</font>

> <font color='purple'>**What train and validation accuracies print?**</font>

```python
import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score
df = pd.read_csv("data/flipkart_last_mile.csv")
tr, va = df.iloc[:72], df.iloc[72:96]
m = DecisionTreeClassifier(random_state=42).fit(tr[["distance_km", "weight_kg", "is_cod"]], tr["late_flag"])
print(round(accuracy_score(tr["late_flag"], m.predict(tr[["distance_km", "weight_kg", "is_cod"]])),3), round(accuracy_score(va["late_flag"], m.predict(va[["distance_km", "weight_kg", "is_cod"]])),3))
```

**Output**

```
1.0 0.75
```

#### <font color='#c2410c'>Code Explanation</font>

- fit on 72 train rows.
- score train and validation separately.

> <font color='green'>**Result**</font> Perfect train with lower validation hints overfitting.

<p align="center"><img src="images/02_train_val_acc.png" alt="02 train val acc.png" width="900"></p>

### <font color='purple'>Quiz 2</font>

**Question:** Train accuracy 1.0 with lower validation accuracy suggests?

**Options:**
- A) Overfitting
- B) Data leakage fixed
- C) No features
- D) Linear regression

**Correct Answer:** A

**Explanation:**
- **A)** Memorising train hurts generalisation.
- **B)** Leakage would inflate val too.
- **C)** Features exist.
- **D)** Different model family.
## <font color='blue'>Topic 3: Spot Overfit</font> `32 min`

> <font color='purple'>**Does **max_depth=3** help validation?**</font>

### <font color='green'>Example: limit depth</font>

> <font color='purple'>**What validation accuracy prints with depth 3?**</font>

```python
import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score
df = pd.read_csv("data/flipkart_last_mile.csv")
tr, va = df.iloc[:72], df.iloc[72:96]
m = DecisionTreeClassifier(max_depth=3, random_state=42).fit(tr[["distance_km", "weight_kg", "is_cod"]], tr["late_flag"])
print(round(accuracy_score(va["late_flag"], m.predict(va[["distance_km", "weight_kg", "is_cod"]])),3))
```

**Output**

```
0.833
```

#### <font color='#c2410c'>Code Explanation</font>

- max_depth caps tree height.
- shallower trees generalise better here.

> <font color='green'>**Result**</font> A depth limit can raise validation accuracy.

<p align="center"><img src="images/03_depth3_val.png" alt="03 depth3 val.png" width="900"></p>

### <font color='purple'>Quiz 3</font>

**Question:** Pruning or depth limits mainly fight?

**Options:**
- A) Overfitting
- B) CSV headers
- C) Late definitions
- D) Colab runtime

**Correct Answer:** A

**Explanation:**
- **A)** Limits reduce memorisation.
- **B)** Headers are metadata.
- **C)** Labels stay.
- **D)** Runtime is separate.
## <font color='blue'>Topic 4: Read Rules</font> `20 min`

> <font color='purple'>**Can you read the first split as a business rule?**</font>

### <font color='green'>Example: root rule</font>

> <font color='purple'>**What root feature index and threshold print?**</font>

```python
import pandas as pd
from sklearn.tree import DecisionTreeClassifier
df = pd.read_csv("data/flipkart_last_mile.csv")
tr = df.iloc[:72]
m = DecisionTreeClassifier(max_depth=3, random_state=42).fit(tr[["distance_km", "weight_kg", "is_cod"]], tr["late_flag"])
print(m.tree_.feature[0], round(m.tree_.threshold[0],3))
```

**Output**

```
0 18.15
```

#### <font color='#c2410c'>Code Explanation</font>

- tree_.feature names the split column.
- threshold is the cutoff value.

> <font color='green'>**Result**</font> The root rule reads like: if distance is below X, go left.

<p align="center"><img src="images/04_root_split.png" alt="04 root split.png" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** Trees are valued because?

**Options:**
- A) Readable if-then rules
- B) They never need data
- C) They output delivery_days only
- D) They skip validation

**Correct Answer:** A

**Explanation:**
- **A)** Rules explain decisions.
- **B)** Data is always required.
- **C)** Trees classify or regress.
- **D)** Validation still matters.
## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did Sahil need a depth limit after seeing train-perfect scores?**</font>

Yes. Topic 2 showed **1.0** train vs **0.75** validation; Topic 3 raised validation to **0.833** with **max_depth=3**.

> <font color="red">**🎯 Instructor Note**</font> Poll: **overfit** when train beats validation badly.

```python
print("tree_readable", True)
```

**Output**

```
tree_readable True
```

#### <font color='#c2410c'>Code Explanation</font>

- tree exported mentally.

### <font color='green'>Outcome</font>

| Tree | Train | Validation |
|:--|:-:|:-:|
| Full | 1.0 | 0.75 |
| Depth 3 | lower train | 0.833 |

> <font color='green'>**Therefore,**</font> Sahil should cap **max_depth**, read the root split, and trust validation accuracy.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Explain how a decision tree splits data to make predictions | Trees split on feature cutoffs. |
| Train and visualise a decision tree classifier | Deep trees can memorise train. |
| Recognise overfitting and control it with depth and pruning | Depth limits curb overfitting. |
| Read a fitted tree as a set of business rules | Nodes read as business rules. |
| **Practical value** | Ops teams can explain tree rules to hub managers. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
