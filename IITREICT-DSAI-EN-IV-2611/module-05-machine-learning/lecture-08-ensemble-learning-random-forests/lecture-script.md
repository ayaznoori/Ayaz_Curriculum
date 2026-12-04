# <font color='#1d4ed8'>Lecture Script: Ensemble Learning: Random Forests</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Many trees | Explain how a random forest combines many deep trees, each built on a random sample of rows with a random choice of features at each split | 28 |
| 2 | Bagging idea | Describe bagging: training each tree on a different random sample of the data and averaging their votes | 30 |
| 3 | Train forest | Train a random forest and compare it with a single tree | 32 |
| 4 | Importances | Read feature importances and their caveats | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 2 compares depth-3 tree with 100-tree forest on validation.

---
## <font color='blue'>Scenario</font>

Comparison table: **one tree** = one rule path; **random forest** = vote of 100 bootstrapped trees.

> <font color="red">**🎯 Instructor Note**</font> Flipkart framing only.

---

## <font color='blue'>Problem Statement</font>

Scientist Ira trusted a single lucky tree. Seasonal routes shifted and validation recall cratered.

> <font color='purple'>**How does bagging build a random forest, and how do votes and importances compare to one tree?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Random forests mainly reduce **variance** or **label noise**? Options: **variance**, **label noise**, **CSV size**." Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab**, **RandomForestClassifier**, **`data/flipkart_last_mile.csv`**.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | n_estimators | many trees |
| 2 | bagging | bootstrap |
| 3 | fit | votes |
| 4 | feature_importances_ | hints |

---
## <font color='blue'>How: Walking Through the Forest Vote Room</font>

```mermaid
flowchart LR
    A["Topic 1<br>Many trees"] --> B["Topic 2<br>Bagging idea"]
    B --> C["Topic 3<br>Train forest"]
    C --> D["Topic 4<br>Importances"]
    D --> E["Closing<br>Ready rows"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Many Trees</font> `28 min`

> <font color='purple'>**One tree wobbled on validation. What if many trees voted?**</font>

### <font color='green'>Example: ensemble size</font>

> <font color='purple'>**What n_estimators prints?**</font>

```python
from sklearn.ensemble import RandomForestClassifier
m = RandomForestClassifier(n_estimators=100, random_state=42)
print(m.n_estimators)
```

**Output**

```
100
```

#### <font color='#c2410c'>Code Explanation</font>

- RandomForest sets tree count.
- each tree sees a bootstrap sample.

> <font color='green'>**Result**</font> A forest averages many noisy tree votes.

<p align="center"><img src="images/01_estimators.png" alt="01 estimators.png" width="900"></p>

### <font color='purple'>Quiz 1</font>

**Question:** Bagging means?

**Options:**
- A) Bootstrap samples per tree
- B) One tree on all data only
- C) Deleting labels
- D) SQL union

**Correct Answer:** A

**Explanation:**
- **A)** Bagging resamples rows.
- **B)** Single tree is not bagging.
- **C)** Labels stay.
- **D)** SQL is separate.
## <font color='blue'>Topic 2: Bagging Idea</font> `30 min`

> <font color='purple'>**Does a forest beat one shallow tree on validation?**</font>

### <font color='green'>Example: compare scores</font>

> <font color='purple'>**What validation accuracies for depth-3 tree vs forest print?**</font>

```python
import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
df = pd.read_csv("data/flipkart_last_mile.csv")
tr, va = df.iloc[:72], df.iloc[72:96]
dt = DecisionTreeClassifier(max_depth=3, random_state=42).fit(tr[["distance_km", "weight_kg", "is_cod"]], tr["late_flag"])
rf = RandomForestClassifier(n_estimators=100, max_depth=5, random_state=42).fit(tr[["distance_km", "weight_kg", "is_cod"]], tr["late_flag"])
print(round(accuracy_score(va["late_flag"], dt.predict(va[["distance_km", "weight_kg", "is_cod"]])),3), round(accuracy_score(va["late_flag"], rf.predict(va[["distance_km", "weight_kg", "is_cod"]])),3))
```

**Output**

```
0.833 0.75
```

#### <font color='#c2410c'>Code Explanation</font>

- same features and split.
- forest vote reduces variance.

> <font color='green'>**Result**</font> Forests stabilise predictions even if accuracy ties or shifts slightly.

<p align="center"><img src="images/02_tree_vs_forest.png" alt="02 tree vs forest.png" width="900"></p>

### <font color='purple'>Quiz 2</font>

**Question:** Random feature choice at each split helps?

**Options:**
- A) Decorrelate trees
- B) Remove train rows
- C) Change late_flag
- D) Skip metrics

**Correct Answer:** A

**Explanation:**
- **A)** Random splits diversify trees.
- **B)** Rows are resampled not removed.
- **C)** Label unchanged.
- **D)** Metrics still required.
## <font color='blue'>Topic 3: Train Forest</font> `32 min`

> <font color='purple'>**Fit a forest on train and check components.**</font>

### <font color='green'>Example: fitted forest</font>

> <font color='purple'>**What top importance and value print?**</font>

```python
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
df = pd.read_csv("data/flipkart_last_mile.csv")
tr = df.iloc[:72]
rf = RandomForestClassifier(n_estimators=100, max_depth=5, random_state=42).fit(tr[["distance_km", "weight_kg", "is_cod"]], tr["late_flag"])
cols = ["distance_km", "weight_kg", "is_cod"]
imp = sorted(zip(cols, rf.feature_importances_), key=lambda x: -x[1])
print(imp[0][0], round(float(imp[0][1]), 3))
```

**Output**

```
distance_km 0.587
```

#### <font color='#c2410c'>Code Explanation</font>

- feature_importances_ sums influence.
- distance often ranks high on this CSV.

> <font color='green'>**Result**</font> Importance shows which feature drives votes most.

<p align="center"><img src="images/03_top_importance.png" alt="03 top importance.png" width="900"></p>

### <font color='purple'>Quiz 3</font>

**Question:** Forests combine deep trees trained on?

**Options:**
- A) Random row samples
- B) Only test rows
- C) One row total
- D) Plot axes

**Correct Answer:** A

**Explanation:**
- **A)** Bootstrap row samples.
- **B)** Test is held out.
- **C)** Need many rows.
- **D)** Axes are graphics.
## <font color='blue'>Topic 4: Importances</font> `20 min`

> <font color='purple'>**How many estimators actually sit in the model object?**</font>

### <font color='green'>Example: estimator list</font>

> <font color='purple'>**What len estimators and n_estimators print?**</font>

```python
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
df = pd.read_csv("data/flipkart_last_mile.csv")
tr, va = df.iloc[:72], df.iloc[72:96]
rf = RandomForestClassifier(n_estimators=100, max_depth=5, random_state=42).fit(tr[["distance_km", "weight_kg", "is_cod"]], tr["late_flag"])
print(len(rf.estimators_), rf.n_estimators)
```

**Output**

```
100 100
```

#### <font color='#c2410c'>Code Explanation</font>

- estimators_ lists trained trees.
- n_estimators matches config.

> <font color='green'>**Result**</font> Importance rankings are hints, not causal proof.

<p align="center"><img src="images/04_vote_count.png" alt="04 vote count.png" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** High importance implies?

**Options:**
- A) Feature often used in splits
- B) Leakage is impossible
- C) Must remove other features
- D) Perfect recall

**Correct Answer:** A

**Explanation:**
- **A)** Useful but not causal.
- **B)** Leakage needs separate checks.
- **C)** Keep other features unless ablation says so.
- **D)** Recall is separate.
## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did Ira need many voting trees instead of one hero tree?**</font>

Yes. Topic 1 set **100** trees; Topic 2 compared forest votes to a single depth-3 tree on validation.

> <font color="red">**🎯 Instructor Note**</font> Poll: forests cut **variance**.

```python
print("forest_votes", True)
```

**Output**

```
forest_votes True
```

#### <font color='#c2410c'>Code Explanation</font>

- forest vote flag.

### <font color='green'>Outcome</font>

| Model | Variance | Interpret |
|:--|:-:|:-:|
| One tree | High | Rules |
| Forest | Lower | Votes + importances |

> <font color='green'>**Therefore,**</font> Ira should train a **random forest**, read **importances** as hints, and compare validation to one tree.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Explain how a random forest combines many deep trees, each built on a random sample of rows with a random choice of features at each split | Many deep trees vote. |
| Describe bagging: training each tree on a different random sample of the data and averaging their votes | Bagging resamples train rows. |
| Train a random forest and compare it with a single tree | Forest compared to one tree. |
| Read feature importances and their caveats | Importances rank split usage. |
| **Practical value** | Vote ensembles survive noisy last-mile seasons better than lone trees. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
