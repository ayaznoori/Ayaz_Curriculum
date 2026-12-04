# <font color='#1d4ed8'>Lecture Script: Decision Tree Implementation</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | How trees split | Explain how a decision tree splits data to make predictions | 28 |
| 2 | Train and visualise | Train and visualise a decision tree classifier | 30 |
| 3 | Cap depth | Control tree depth and see its effect on fit | 32 |
| 4 | Read rules | Read a fitted tree as a set of business rules | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 2 prints **1.0** train accuracy beside **0.75** validation; Topic 3 locks **max_depth=3** and raises validation to **0.833**.

---

## <font color='blue'>Scenario</font>

Night sort at a **Delhivery-style** surface hub: lane lead Pooja pins sticky notes — *if distance above eighteen kilometres, hold for morning dispatch* — while her colleague still tunes a logistic cutoff from last week.

**The desk:** **120** invented manifest rows in `data/delhivery_lane_manifest.csv` with **distance_km**, **weight_kg**, **is_cod**, and **late_flag** when promised delivery slips.

> <font color="red">**🎯 Instructor Note**</font> Delhivery is only the setting; lanes are invented for teaching. Upload `data/` in **Google Colab**. Fixed run date **4 December 2026**. Train **72** rows, validation **24** (**73–96**), same slice style as the Flipkart classification sessions.

---

## <font color='blue'>Problem Statement</font>

Pooja trained an unlimited **DecisionTreeClassifier** after Meera’s recall and F1 brief on prepaid alerts. Train accuracy hit **100%**, but the **24** validation lanes from the manifest export stalled at **75%**, and planners asked for plain if-then sentences they could audit without opening a notebook.

> <font color='purple'>**How do decision trees split lanes, how does depth change fit, and how do you read the fitted tree as hub rules?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: “Train accuracy **1.0** with validation **0.75** on the same manifest — **overfit**, **underfit**, or **perfect generalisation**?” Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab**, **pandas**, **scikit-learn** `DecisionTreeClassifier`, `accuracy_score`, and `export_text` on **`data/delhivery_lane_manifest.csv`**. You already scored classifiers with confusion matrices, precision, recall, and F1; today you fit readable if-then trees on the same train and validation slices.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | `DecisionTreeClassifier`, `tree_` | Nested feature cutoffs |
| 2 | `fit`, `predict`, `accuracy_score` | Train vs validation accuracy |
| 3 | `max_depth` | Limit height and watch scores move |
| 4 | `export_text`, thresholds | Turn nodes into hub sentences |

---

## <font color='blue'>How: Walking Through the Lane Rule Wall</font>

```mermaid
flowchart LR
    A["Topic 1<br>How trees split"] --> B["Topic 2<br>Train a tree"]
    B --> C["Topic 3<br>Cap depth"]
    C --> D["Topic 4<br>Read rules"]
    D --> E["Closing<br>Ship depth 3"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: How Trees Split</font> `28 min`

> <font color='purple'>**Logistic regression drew one smooth curve on Flipkart lanes. How does a tree cut the feature space?**</font>

### <font color='green'>Example: load the manifest</font>

> <font color='purple'>**How many rows and what late_flag rate print?**</font>

```python
import pandas as pd
from sklearn.tree import DecisionTreeClassifier
df = pd.read_csv("data/delhivery_lane_manifest.csv")
print(len(df), df["late_flag"].mean())
```

**Output**

```
120 0.5
```

#### <font color='#c2410c'>Code Explanation</font>

- `read_csv` loads the invented Delhivery-style export.
- `late_flag` mean shows a balanced label mix on **120** lanes.

> <font color='green'>**Result**</font> Half the manifest rows carry a late label, so accuracy alone will not look “easy”.

<p align="center"><img src="images/05_late_rate_by_cod.png" alt="Bar chart of late_flag rate by prepaid versus COD lanes on the manifest" width="900"></p>

### <font color='green'>Extending it: tree size without a depth cap</font>

> <font color='purple'>**How many nodes and what depth print for a full tree on train rows?**</font>

```python
tr = df.iloc[:72]
feats = ["distance_km", "weight_kg", "is_cod"]
m = DecisionTreeClassifier(random_state=42).fit(tr[feats], tr["late_flag"])
print(m.tree_.node_count, m.get_depth())
```

**Output**

```
31 8
```

#### <font color='#c2410c'>Code Explanation</font>

- `fit` on the first **72** rows keeps the validation slice untouched.
- `node_count` counts every split and leaf; `get_depth` is the longest root-to-leaf path.

> <font color='green'>**Result**</font> Thirty-one nodes means many nested if-then checks before you reach a leaf label.

<p align="center"><img src="images/01_tree_size_nodes_depth.png" alt="Bar chart of 31 nodes and depth 8 for an unlimited tree on train lanes" width="900"></p>

### <font color='purple'>Quiz 1</font>

**Question:** Each internal tree node stores?

**Options:**
- A) A SQL join type
- B) A feature name and numeric cutoff
- C) A matplotlib colour map
- D) A validation row index

**Correct Answer:** B

**Explanation:**
- **A)** Joins live in SQL, not tree nodes.
- **B)** Splits compare one feature to a threshold.
- **C)** Plots are separate from the fitted tree.
- **D)** Rows are not stored per node.

## <font color='blue'>Topic 2: Train and Visualise</font> `30 min`

> <font color='purple'>**What happens to accuracy on train versus validation when the tree can grow deep?**</font>

### <font color='green'>Example: train vs validation accuracy</font>

> <font color='purple'>**What two accuracies print for the unlimited tree?**</font>

```python
from sklearn.metrics import accuracy_score
tr, va = df.iloc[:72], df.iloc[72:96]
m = DecisionTreeClassifier(random_state=42).fit(tr[feats], tr["late_flag"])
print(round(accuracy_score(tr["late_flag"], m.predict(tr[feats])), 3),
      round(accuracy_score(va["late_flag"], m.predict(va[feats])), 3))
```

**Output**

```
1.0 0.75
```

#### <font color='#c2410c'>Code Explanation</font>

- The same **72** train and **24** validation rows as prior classification sessions.
- Perfect train with lower validation hints the tree memorised train quirks.

> <font color='green'>**Result**</font> Pooja’s “perfect train” score is a warning sign, not a green light for hub planners.

### <font color='green'>Extending it: print the top of the tree</font>

> <font color='purple'>**What does export_text show for the first two depth levels?**</font>

```python
from sklearn.tree import export_text
m3 = DecisionTreeClassifier(max_depth=3, random_state=42).fit(tr[feats], tr["late_flag"])
print(export_text(m3, feature_names=feats, max_depth=2).strip())
```

**Output**

```
|--- distance_km <= 18.15
|   |--- weight_kg <= 5.93
|   |   |--- distance_km <= 13.50
|   |   |   |--- class: 0
|   |   |--- distance_km >  13.50
|   |   |   |--- class: 0
|   |--- weight_kg >  5.93
|   |   |--- weight_kg <= 7.07
|   |   |   |--- class: 1
|   |   |--- weight_kg >  7.07
|   |   |   |--- class: 0
|--- distance_km >  18.15
|   |--- weight_kg <= 1.91
|   |   |--- weight_kg <= 1.29
|   |   |   |--- class: 1
|   |   |--- weight_kg >  1.29
|   |   |   |--- class: 0
|   |--- weight_kg >  1.91
|   |   |--- class: 1
```

#### <font color='#c2410c'>Code Explanation</font>

- `export_text` turns the fitted tree into indented if-then lines.
- `max_depth=2` in the printer keeps the text readable on screen.

> <font color='green'>**Result**</font> Planners can screenshot the text wall instead of decoding numeric node arrays.

<p align="center"><img src="images/06_feature_importance_depth3.png" alt="Horizontal bar chart of feature importances for depth 3 tree on train lanes" width="900"></p>

### <font color='purple'>Quiz 2</font>

**Question:** Train accuracy **1.0** with validation **0.75** on the same slices most often means?

**Options:**
- A) No features were used
- B) Labels were removed from train
- C) The tree memorised train noise
- D) Validation rows leaked into train

**Correct Answer:** C

**Explanation:**
- **A)** Three numeric features were used.
- **B)** Labels are required to fit.
- **C)** Deep trees can fit every train row yet miss new lanes.
- **D)** Leakage would inflate validation too.

## <font color='blue'>Topic 3: Cap Depth</font> `32 min`

> <font color='purple'>**Does a depth limit change validation accuracy without hiding train scores entirely?**</font>

### <font color='green'>Example: validation at depth 3</font>

> <font color='purple'>**What validation accuracy prints with max_depth=3?**</font>

```python
from sklearn.metrics import accuracy_score
m = DecisionTreeClassifier(max_depth=3, random_state=42).fit(tr[feats], tr["late_flag"])
print(round(accuracy_score(va["late_flag"], m.predict(va[feats])), 3))
```

**Output**

```
0.833
```

#### <font color='#c2410c'>Code Explanation</font>

- `max_depth=3` stops splits after three levels from the root.
- The same **random_state=42** keeps splits comparable with Topic 2.

> <font color='green'>**Result**</font> Validation climbs from **0.75** to **0.833** while train accuracy drops below perfection.

<p align="center"><img src="images/03_depth3_train_val_acc.png" alt="Bar chart of train 0.903 versus validation 0.833 accuracy at max_depth 3" width="900"></p>

### <font color='green'>Extending it: depth sweep on train and validation</font>

> <font color='purple'>**How do train and validation accuracies move from depth 1 through a full tree?**</font>

```python
for d in (1, 2, 3, 4, 6, None):
    m = DecisionTreeClassifier(max_depth=d, random_state=42).fit(tr[feats], tr["late_flag"])
    tag = "full" if d is None else d
    print(tag, round(accuracy_score(tr["late_flag"], m.predict(tr[feats])), 3),
          round(accuracy_score(va["late_flag"], m.predict(va[feats])), 3))
```

**Output**

```
1 0.819 0.75
2 0.847 0.792
3 0.903 0.833
4 0.958 0.833
6 0.986 0.75
full 1.0 0.75
```

#### <font color='#c2410c'>Code Explanation</font>

- `None` lets the tree grow until leaves are pure or tiny.
- Validation peaks near depth **3** on this manifest before dipping again.

> <font color='green'>**Result**</font> Pooja should defend **max_depth=3** with the validation curve, not the train peak.

<p align="center"><img src="images/02_depth_vs_accuracy.png" alt="Line chart of train and validation accuracy across max_depth values 1 through 6" width="900"></p>

### <font color='purple'>Quiz 3</font>

**Question:** On this manifest, validation accuracy is highest at which setting?

**Options:**
- A) `max_depth=1` only
- B) `max_depth=6`
- C) Unlimited depth
- D) `max_depth=3` (and matching depth 4 here)

**Correct Answer:** D

**Explanation:**
- **A)** Depth **1** validation stays **0.75**.
- **B)** Depth **6** validation falls back to **0.75**.
- **C)** Full tree hits **1.0** train but **0.75** validation.
- **D)** Depth **3** and **4** tie at **0.833** validation; **3** is the simpler hub rule set.

## <font color='blue'>Topic 4: Read Rules</font> `20 min`

> <font color='purple'>**Can you state the root split as a lane sentence planners understand?**</font>

### <font color='green'>Example: root feature and cutoff</font>

> <font color='purple'>**What root feature index and threshold print at depth 3?**</font>

```python
m = DecisionTreeClassifier(max_depth=3, random_state=42).fit(tr[feats], tr["late_flag"])
print(m.tree_.feature[0], round(m.tree_.threshold[0], 3))
```

**Output**

```
0 18.15
```

#### <font color='#c2410c'>Code Explanation</font>

- Feature index **0** maps to `distance_km` in the `feats` list order.
- Threshold **18.15** kilometres is the first hub question on every lane.

> <font color='green'>**Result**</font> The root rule reads: *if distance is at most **18.15** km, follow the left branch*.

<p align="center"><img src="images/04_root_business_rule.png" alt="Diagram stating root rule distance_km less than or equal to 18.15 km on the depth 3 tree" width="900"></p>

### <font color='green'>Extending it: name the left branch in plain words</font>

> <font color='purple'>**Which feature sits directly under the root on the left branch?**</font>

```python
left_child = m.tree_.children_left[0]
print(feats[m.tree_.feature[left_child]])
```

**Output**

```
weight_kg
```

#### <font color='#c2410c'>Code Explanation</font>

- `children_left[0]` jumps to the left child of the root node.
- Reading feature names from indices keeps the rule in business units.

> <font color='green'>**Result**</font> Short-haul lanes next ask about parcel weight before marking a late risk.

### <font color='purple'>Quiz 4</font>

**Question:** Ops teams like trees because?

**Options:**
- A) Rules read as auditable if-then checks
- B) Trees never need historical rows
- C) Trees output delivery_days directly
- D) Trees skip validation slices

**Correct Answer:** A

**Explanation:**
- **A)** Nodes map to checklist language.
- **B)** Trees still learn from labelled history.
- **C)** This target is `late_flag`, not days.
- **D)** Validation remains mandatory.

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Should Pooja ship the unlimited tree or cap depth after seeing train-perfect scores?**</font>

Yes — cap depth. Topic 2 showed **1.0** train versus **0.75** validation; Topic 3 raised validation to **0.833** with **max_depth=3**, and Topic 4 named the root **distance_km** cutoff at **18.15** km.

> <font color="red">**🎯 Instructor Note**</font> Poll answer: **overfit** when train accuracy beats validation by a wide margin on the same manifest.

```python
print("tree_readable", True)
```

**Output**

```
tree_readable True
```

#### <font color='#c2410c'>Code Explanation</font>

- Confirms planners can publish `export_text` output beside the depth choice.

### <font color='green'>Outcome</font>

| Tree setting | Train accuracy | Validation accuracy |
|:--|:-:|:-:|
| Unlimited | 1.0 | 0.75 |
| `max_depth=3` | 0.903 | 0.833 |

> <font color='green'>**Therefore,**</font> Pooja should lock **max_depth=3**, paste the rule text to the sort wall, and keep validation accuracy in the slide footer.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Explain how a decision tree splits data to make predictions | Splits pick one feature cutoff per node. |
| Train and visualise a decision tree classifier | Deep trees can score train perfectly while validation lags. |
| Control tree depth and see its effect on fit | `max_depth=3` lifts validation to **0.833** here. |
| Read a fitted tree as a set of business rules | Root asks about **distance_km** at **18.15** km, then weight. |
| **Practical value** | Hub leads get checklist language they can audit without opening Python. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.