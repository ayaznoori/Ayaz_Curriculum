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

> <font color="red">**🎯 Instructor Note**</font> Pace: keep Topic 1 comparison table visible while coding Topic 3.

---
## <font color='blue'>Scenario</font>

A **PhonePe-style** payments risk desk compares ensemble strategies for **Seller A** parcel late alerts (**SHOP-A**, **120** rows).

| Question | **Bagging (random forest)** | **Boosting (gradient boosting)** |
|:--|:--|:--|
| How models are fit | Many trees in **parallel** on bootstrap samples | Stages in **sequence**, each correcting leftovers |
| What each new model sees | Another random bag of rows | Errors remaining after prior stages |
| When desk reached for it | Variance high on COD late parcels | Bagged forest plateaued on recall |
| Today's data split | `random_state=2610`, stratified 75/25 | Same train and test as prior ML sessions |

> <font color="red">**🎯 Instructor Note**</font> PhonePe is only the setting; parcel counts are invented for teaching. Run in **Google Colab** with `data/seller_a_parcel_ml.csv`.

---

## <font color='blue'>Problem Statement</font>

Lead **Meera** stopped after a random forest: recall on cash-on-delivery lates stalled. Ops still saw missed alerts because no later stage focused on rows the forest kept getting wrong.

> <font color='purple'>**How does boosting reweight hard examples, fit gradient stages, and use learning rate after bagging plateaus?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Boosting fits **prior mistakes** or **only random noise**?" Give learners 30 seconds to respond in chat. Reveal in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab** with **RandomForestClassifier**, **AdaBoostClassifier**, **GradientBoostingClassifier** on two features **distance_km** and **pack_minutes** (same as the forest session).

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | Concept compare | Parallel bags versus sequential error chasing |
| 2 | `AdaBoostClassifier` | Reweights misclassified rows |
| 3 | `GradientBoostingClassifier` | Adds shallow trees to residuals |
| 4 | `learning_rate` | Shrinks each stage’s step |

---

## <font color='blue'>How: Walking Through Boost Stages</font>

```mermaid
flowchart LR
    A["Topic 1<br>Bag vs<br>boost"] --> B["Topic 2<br>AdaBoost<br>weights"]
    B --> C["Topic 3<br>Gradient<br>boost"]
    C --> D["Topic 4<br>Learning<br>rate"]
    D --> E["Closing<br>Pick stage<br>chain"]
    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Boosting Idea</font> `30 min`

> <font color='purple'>**After random forests, why fit another model on what is still wrong?**</font>

Last session you trained a **random forest** to vote across bagged trees. Boosting keeps the same labels but changes **how** each weak learner is added.

Boosting adds models one after another instead of in parallel. Each new stage focuses on parcels the team still mislabels. The PhonePe desk can chase recall on COD lates the forest plateaued on.

### <font color='green'>Example: score forest then gradient booster</font>

> <font color='purple'>**Do forest and boosting scores differ on the same test fold?**</font>

We fit the same forest and a gradient booster, then print test accuracy for both.

```python
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
df = pd.read_csv("data/seller_a_parcel_ml.csv")
feats = ["distance_km", "pack_minutes"]
tr, te = train_test_split(df, test_size=0.25, random_state=2610, stratify=df["late_flag"])
rf = RandomForestClassifier(n_estimators=80, max_depth=3, random_state=2610).fit(tr[feats], tr["late_flag"])
gb = GradientBoostingClassifier(n_estimators=60, learning_rate=0.1, max_depth=2, random_state=2610).fit(tr[feats], tr["late_flag"])
print("rf", round(rf.score(te[feats], te["late_flag"]), 3), "gb", round(gb.score(te[feats], te["late_flag"]), 3))
```

**Output**

```
rf 0.833 gb 0.833
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1–6** Rebuild split; fit forest and gradient booster on train.
- **Line 7** Prints test accuracy for both on identical test rows.

> <font color='green'>**Result**</font> Both scores print so the desk can discuss strategy, not just one number.

<p align="center"><img src="images/01_stage_bar.png" alt="Bar chart comparing random forest and gradient boosting test accuracy" width="900"></p>

### <font color='purple'>Quiz 1</font>

**Question:** How does boosting fit each new stage compared with bagging?

**Options:**
- A) Boosting fits stages sequentially on remaining errors; bagging fits bags in parallel
- B) Boosting deletes the label column after round one
- C) Bagging always uses neural networks only
- D) Both methods ignore training labels

**Correct Answer:** A

**Explanation:**
- **A)** Correct: sequential error chasing versus parallel bags.
- **B)** Labels remain throughout training.
- **C)** Bagging uses tree ensembles here.
- **D)** Labels drive both methods.

## <font color='blue'>Topic 2: AdaBoost Story</font> `28 min`

> <font color='purple'>**What does AdaBoost change between rounds?**</font>

AdaBoost gives more weight to parcels the team got wrong last round. The next weak tree pays extra attention to those rows. Easy on-time parcels matter less in the next fit.

### <font color='green'>Example: AdaBoost on parcel data</font>

> <font color='purple'>**How many estimators and what test score?**</font>

We stack sixty depth-one stumps with AdaBoost and score the held-out test fold.

```python
from sklearn.ensemble import AdaBoostClassifier
from sklearn.tree import DecisionTreeClassifier
stump = DecisionTreeClassifier(max_depth=1, random_state=2610)
ada = AdaBoostClassifier(estimator=stump, n_estimators=60, learning_rate=0.8, random_state=2610)
ada.fit(tr[feats], tr["late_flag"])
print(ada.n_estimators, round(ada.score(te[feats], te["late_flag"]), 3))
```

**Output**

```
60 0.767
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1–4** Weak learner is a depth-1 stump; AdaBoost runs 60 rounds.
- **Line 5** Prints round count and held-out accuracy.

> <font color='green'>**Result**</font> Misclassified rows gain weight between AdaBoost rounds.

<p align="center"><img src="images/02_late_rate_by_zone.png" alt="Bar chart of late rate by zone" width="900"></p>

### <font color='green'>Extending it: plain-language reweight</font>

After each round, AdaBoost **increases the weight** of rows the ensemble got wrong and **decreases** weight on easy rows. The next stump pays more attention to COD lates the forest missed.

> <font color='green'>**Result**</font> Reweighting is the story Meera needed after the forest plateau.

### <font color='purple'>Quiz 2</font>

**Question:** Between AdaBoost rounds, what happens to misclassified training rows?

**Options:**
- A) They receive higher example weights
- B) They are removed from the CSV
- C) Their labels flip automatically
- D) They are exported as PNG images

**Correct Answer:** A

**Explanation:**
- **A)** Correct: reweighting is the AdaBoost mechanism.
- **B)** Rows are not deleted from the CSV.
- **C)** Labels stay fixed unless you relabel data.
- **D)** Images are not part of training.

## <font color='blue'>Topic 3: Gradient Boosting</font> `34 min`

> <font color='purple'>**How do we train a gradient boosting classifier on the parcel table?**</font>

Gradient boosting adds small trees that fix what earlier stages missed. Each stage nudges predictions toward the true late labels. Shallow trees keep each step weak so the stack generalizes.

### <font color='green'>Example: fit with shallow trees</font>

> <font color='purple'>**What test accuracy does 60-stage GBM print?**</font>

The code fits sixty shallow boosting stages and prints test accuracy.

```python
from sklearn.ensemble import GradientBoostingClassifier
gb = GradientBoostingClassifier(n_estimators=60, learning_rate=0.1, max_depth=2, random_state=2610)
gb.fit(tr[feats], tr["late_flag"])
print(gb.n_estimators, round(gb.score(te[feats], te["late_flag"]), 3))
```

**Output**

```
60 0.833
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1–2** Shallow trees (`max_depth=2`) keep each stage weak.
- **Line 3** Prints stage count and test accuracy.

> <font color='green'>**Result**</font> GBM stacks small corrections instead of one deep memoriser.

<p align="center"><img src="images/03_distance_vs_hours.png" alt="Scatter delivery hours versus distance" width="900"></p>

### <font color='purple'>Quiz 3</font>

**Question:** GradientBoostingClassifier builds the ensemble by doing what?

**Options:**
- A) Adding weak learners sequentially to reduce remaining loss
- B) Replacing all features with a single constant
- C) Skipping the training labels
- D) Training exactly one unlimited tree

**Correct Answer:** A

**Explanation:**
- **A)** Correct: sequential weak learners target residuals.
- **B)** Features remain in the matrix.
- **C)** Labels drive boosting.
- **D)** One deep tree is not the GBM loop.

## <font color='blue'>Topic 4: Learning Rate</font> `18 min`

> <font color='purple'>**Why multiply each stage by a small learning rate?**</font>

A learning rate shrinks each new tree’s vote before it joins the sum. Smaller steps take longer but avoid overshooting on noisy parcels. The risk desk compares two rates on the same test fold.

### <font color='green'>Example: two learning rates</font>

> <font color='purple'>**Do 0.05 and 0.2 give the same test score here?**</font>

We train two boosters that differ only in learning rate and print both test scores.

```python
from sklearn.ensemble import GradientBoostingClassifier
lo = GradientBoostingClassifier(n_estimators=80, learning_rate=0.05, max_depth=2, random_state=2610).fit(tr[feats], tr["late_flag"])
hi = GradientBoostingClassifier(n_estimators=80, learning_rate=0.2, max_depth=2, random_state=2610).fit(tr[feats], tr["late_flag"])
print("lr0.05", round(lo.score(te[feats], te["late_flag"]), 3), "lr0.2", round(hi.score(te[feats], te["late_flag"]), 3))
```

**Output**

```
lr0.05 0.867 lr0.2 0.8
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1–3** Same stage count, different step sizes.
- **Line 4** Compares test accuracy side by side.

> <font color='green'>**Result**</font> Smaller learning rates take smaller steps; often pair with more trees.

<p align="center"><img src="images/04_train_test_split.png" alt="Train and test bar chart" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** A smaller learning_rate in gradient boosting usually means each stage contributes what?

**Options:**
- A) A larger jump on every round
- B) No trees are trained
- C) Labels are removed
- D) A smaller update per stage

**Correct Answer:** D

**Explanation:**
- **A)** Larger jumps belong to high learning rates, not smaller ones.
- **B)** Trees still train.
- **C)** Labels remain.
- **D)** Correct: learning_rate scales each stage’s contribution down when small.

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Was Meera right to stop after the forest?**</font>

Bagging stabilized variance, but boosting targets leftover errors; AdaBoost reweights hard rows; gradient boosting stacks shallow fixes; learning rate controls step size.

> <font color="red">**🎯 Instructor Note**</font> Reveal poll: boosting fits **prior mistakes**.

```python
print("boost_chain", "ready")
```

**Output**

```
boost_chain ready
```

### <font color='green'>Outcome</font>

| | Forest only | Forest plus boosting |
|:--|:--|:--|
| Fit pattern | Parallel bags | Sequential stages |
| Hard COD lates | Plateau | Extra stages focus on errors |
| AdaBoost idea | Not used | Weights rise on misses |
| Step size | n/a | `learning_rate` recorded |

> <font color='green'>**Therefore,**</font> the desk keeps bagging for stable votes and adds boosting when recall on rare lates must climb.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Describe boosting as fitting each new learner to the errors left by the previous stage | Each stage chases what earlier stages missed |
| Compare bagging and boosting on how each successive model in the ensemble is fitted | Bagging is parallel bags; boosting is sequential corrections |
| Describe how AdaBoost reweights misclassified examples between rounds | Hard rows gain weight before the next stump |
| Train a gradient boosting model on a tabular dataset | `GradientBoostingClassifier(...).fit(X_train, y_train)` |
| Explain the role of the learning rate in shrinking each boosting stage's contribution | Lower `learning_rate` shrinks each stage’s update |
| **Practical value** | PhonePe-style desk documents when to chain boosting after forest plateaus |

---


# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
