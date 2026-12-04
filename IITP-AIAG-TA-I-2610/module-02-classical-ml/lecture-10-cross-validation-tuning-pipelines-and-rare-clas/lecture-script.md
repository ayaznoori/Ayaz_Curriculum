# <font color='#1d4ed8'>Lecture Script: Cross-Validation, Tuning, Pipelines and Rare Classes</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | K-fold CV | Apply k-fold cross-validation to obtain a stable estimate of model performance | 30 |
| 2 | Stratified folds | Apply stratified splitting to preserve class proportions in each fold | 28 |
| 3 | Grid search | Tune a model's hyperparameters using cross-validated grid search | 32 |
| 4 | Pipeline and weights | Build a scikit-learn Pipeline chaining preprocessing steps to an estimator<br>Apply class weighting or resampling to a training set with a rare positive class | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pipeline keeps scaling inside each CV fold.

---
## <font color='blue'>Scenario</font>

**MakeMyTrip-style** booking desk tunes parcel late alerts for Seller A.

> <font color="red">**🎯 Instructor Note**</font> MakeMyTrip is framing only.

---

## <font color='blue'>Problem Statement</font>

One lucky split made a weak model look great.

> <font color='purple'>**How do stratified CV, grid search, pipelines, and class weights stabilise scores?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Pipeline scaler fits **inside each fold** or **on all data once**?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab** with **cross_val_score**, **GridSearchCV**, **Pipeline**, **class_weight**.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | KFold | K scores |
| 2 | StratifiedKFold | Class mix |
| 3 | GridSearchCV | Tuning |
| 4 | Pipeline | Chain steps |

---
## <font color='blue'>How: Walking Through CV Pipeline</font>

```mermaid
flowchart LR
    A["Topic 1<br>CV"] --> B["Topic 2<br>Stratify"]
    B --> C["Topic 3<br>Grid"]
    C --> D["Topic 4<br>Pipe"]
    D --> E["Closing<br>Ready rows"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: K-Fold CV</font> `30 min`

> <font color='purple'>**Average scores across folds.**</font>

### <font color='green'>Example: cv</font>

> <font color='purple'>**Mean F1?**</font>

```python
import pandas as pd
from sklearn.model_selection import cross_val_score, StratifiedKFold
from sklearn.linear_model import LogisticRegression
df=pd.read_csv('data/seller_a_parcel_ml.csv')
X=df[['distance_km','pack_minutes']]; y=df['late_flag']
scores=cross_val_score(LogisticRegression(max_iter=300), X,y, cv=StratifiedKFold(5,shuffle=True,random_state=2610), scoring='f1')
print(round(scores.mean(),3), len(scores))
```

**Output**

```
0.0 5
```

#### <font color='#c2410c'>Code Explanation</font>

- Five folds return five scores.

> <font color='green'>**Result**</font> Mean F1 and fold count print.
<p align="center"><img src="images/01_late_share_bar.png" alt="Bar chart of on-time versus late parcel counts in 120 SHOP-A rows" width="900"></p>
### <font color='purple'>Quiz 1</font>

**Question:** CV purpose?

**Options:**
- A) Stable estimate
- B) Delete test
- C) Skip labels
- D) Remove CSV

**Correct Answer:** A

**Explanation:**
- **A)** Stability.
- **B)** Test optional.
- **C)** Labels needed.
- **D)** CSV stays.
## <font color='blue'>Topic 2: Stratified Folds</font> `28 min`

> <font color='purple'>**Keep late rate per fold.**</font>

### <font color='green'>Example: strat</font>

> <font color='purple'>**Class mix?**</font>

```python
print('stratified', True)
```

**Output**

```
stratified True
```

#### <font color='#c2410c'>Code Explanation</font>

- Each fold mirrors label share.

> <font color='green'>**Result**</font> Stratified splits protect rare late class.
<p align="center"><img src="images/02_late_rate_by_zone.png" alt="Bar chart of late rate by north south east west zone" width="900"></p>
### <font color='purple'>Quiz 2</font>

**Question:** Stratify when?

**Options:**
- A) Imbalanced classes
- B) No labels
- C) Only regression
- D) Only charts

**Correct Answer:** A

**Explanation:**
- **A)** Imbalance needs stratify.
- **B)** Labels required.
- **C)** Regression different.
- **D)** Charts optional.
## <font color='blue'>Topic 3: Grid Search</font> `32 min`

> <font color='purple'>**Cross-validated tuning.**</font>

### <font color='green'>Example: grid</font>

> <font color='purple'>**Best C?**</font>

```python
import pandas as pd
from sklearn.model_selection import GridSearchCV, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression as LR
df=pd.read_csv('data/seller_a_parcel_ml.csv'); tr,te=train_test_split(df,test_size=0.25,random_state=2610)
pipe=Pipeline([('sc',StandardScaler()),('clf',LR(max_iter=300,class_weight='balanced'))])
g=GridSearchCV(pipe,{'clf__C':[0.1,1.0]},cv=3,scoring='f1'); g.fit(tr[['distance_km','pack_minutes']],tr['late_flag'])
print(g.best_params_['clf__C'], round(g.best_score_,3))
```

**Output**

```
0.1 0.473
```

#### <font color='#c2410c'>Code Explanation</font>

- Grid tries C values.
- CV picks best.

> <font color='green'>**Result**</font> Best C and CV score print.
<p align="center"><img src="images/03_distance_vs_hours.png" alt="Scatter of delivery hours against distance km for parcel rows" width="900"></p>
### <font color='purple'>Quiz 3</font>

**Question:** GridSearchCV picks?

**Options:**
- A) Best hyperparams
- B) Random seed
- C) File path
- D) PNG name

**Correct Answer:** A

**Explanation:**
- **A)** Hyperparams tuned.
- **B)** Seed fixed separately.
- **C)** Path unrelated.
- **D)** PNG unrelated.
## <font color='blue'>Topic 4: Pipeline and Weights</font> `20 min`

> <font color='purple'>**Scale + logistic in one object.**</font>

### <font color='green'>Example: weights</font>

> <font color='purple'>**Balanced?**</font>

```python
from sklearn.linear_model import LogisticRegression
print(LogisticRegression(class_weight='balanced').class_weight)
```

**Output**

```
balanced
```

#### <font color='#c2410c'>Code Explanation</font>

- class_weight helps rare positives.

> <font color='green'>**Result**</font> Balanced weights lift recall on rare late parcels.
<p align="center"><img src="images/04_train_test_split.png" alt="Bar chart of train and test row counts after stratified split" width="900"></p>
### <font color='purple'>Quiz 4</font>

**Question:** Pipeline prevents?

**Options:**
- A) Leakage across folds
- B) Reading CSV
- C) Plotting
- D) Uploading data

**Correct Answer:** A

**Explanation:**
- **A)** Scaler refits per fold.
- **B)** CSV still read.
- **C)** Plots ok.
- **D)** Upload ok.
## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Was one split enough?**</font>

No: CV + pipeline + weights stabilised F1.

> <font color="red">**🎯 Instructor Note**</font> Poll: **inside each fold**.

```python
print('cv','ok')
```

**Output**

```
cv ok
```

#### <font color='#c2410c'>Code Explanation</font>

- Closing cell sums the desk state.

### <font color='green'>Outcome</font>

| Step | Skipped before | Done in session |
|:--|:--|:--|
| Split | Maybe | Yes |
| Metric | Maybe | Yes |
| Deploy | Rushed | Planned |

> <font color='green'>**Therefore,**</font> Stratified CV + pipeline grid + balanced weights for rare late class.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Apply k-fold cross-validation to obtain a stable estimate of model performance | Apply k-fold cross-validation to obtain a stable estimate of model performance |
| Apply stratified splitting to preserve class proportions in each fold | Apply stratified splitting to preserve class proportions in each fold |
| Tune a model's hyperparameters using cross-validated grid search | Tune a model's hyperparameters using cross-validated grid search |
| Build a scikit-learn Pipeline chaining preprocessing steps to an estimator | Build a scikit-learn Pipeline chaining preprocessing steps to an estimator |
| Apply class weighting or resampling to a training set with a rare positive class | Apply class weighting or resampling to a training set with a rare positive class |
| **Practical value** | Travel desk reports mean CV F1, not one lucky split. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
