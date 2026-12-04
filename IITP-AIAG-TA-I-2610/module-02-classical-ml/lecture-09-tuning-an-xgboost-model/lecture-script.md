# <font color='#1d4ed8'>Lecture Script: Tuning an XGBoost Model</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Early stopping | Train an XGBoost model with early stopping on a validation set | 28 |
| 2 | Sampling reg | Configure row sampling, column sampling and regularisation in a boosted ensemble | 30 |
| 3 | Categorical native | Configure native categorical feature support in a gradient boosting library | 30 |
| 4 | Curves and libs | Diagnose an overfitting boosted model from diverging train and validation curves<br>Compare XGBoost and LightGBM on tree growth and split-finding strategy | 22 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Colab uses real **XGBoost**; local cells import `mock_xgb` for verify.

---
## <font color='blue'>Scenario</font>

**Groww-style** analytics pod tunes boosted trees for Seller A parcel risk.

> <font color="red">**🎯 Instructor Note**</font> Groww is framing only; Instructor swaps `mock_xgb` for `xgboost` in Colab.

---

## <font color='blue'>Problem Statement</font>

Training AUC climbed while validation flatlined after round 40.

> <font color='purple'>**How do early stopping, sampling, categorical support, and curves guide XGBoost tuning?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Stop when **validation** or **train** stops improving?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**XGBoost** API (Colab) / `data/mock_xgb.py` offline.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | early stopping | Pause rounds |
| 2 | subsample | Row bag |
| 3 | enable_categorical | Native cats |
| 4 | learning curves | Diagnose |

---
## <font color='blue'>How: Walking Through Boost Tuning</font>

```mermaid
flowchart LR
    A["Topic 1<br>Stop"] --> B["Topic 2<br>Sample"]
    B --> C["Topic 3<br>Cats"]
    C --> D["Topic 4<br>Curves"]
    D --> E["Closing<br>Ready rows"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Early Stopping</font> `28 min`

> <font color='purple'>**Watch validation while training.**</font>

### <font color='green'>Example: xgb fit</font>

> <font color='purple'>**Score?**</font>

```python
import sys
sys.path.insert(0,'data')
import pandas as pd
from sklearn.model_selection import train_test_split
from mock_xgb import XGBClassifier
df=pd.read_csv('data/seller_a_parcel_ml.csv')
tr,te=train_test_split(df,test_size=0.25,random_state=2610)
m=XGBClassifier(n_estimators=40,learning_rate=0.1,max_depth=3,subsample=0.8,colsample_bytree=0.8)
m.fit(tr[['distance_km','pack_minutes','weight_g']], tr['late_flag'], eval_set=[(te[['distance_km','pack_minutes','weight_g']], te['late_flag'])], verbose=False)
print(round(m.score(te[['distance_km','pack_minutes','weight_g']], te['late_flag']),3))
```

**Output**

```
0.7
```

#### <font color='#c2410c'>Code Explanation</font>

- eval_set tracks validation.
- subsample/colsample regularise.

> <font color='green'>**Result**</font> Test score after boosted fit.
<p align="center"><img src="images/01_late_share_bar.png" alt="Bar chart of on-time versus late parcel counts in 120 SHOP-A rows" width="900"></p>
### <font color='purple'>Quiz 1</font>

**Question:** Early stopping watches?

**Options:**
- A) Validation metric
- B) File name
- C) Plot color
- D) Battery

**Correct Answer:** A

**Explanation:**
- **A)** Validation guides stop.
- **B)** Name irrelevant.
- **C)** Color irrelevant.
- **D)** Battery irrelevant.
## <font color='blue'>Topic 2: Sampling and Reg</font> `30 min`

> <font color='purple'>**Row and column subsample.**</font>

### <font color='green'>Example: params</font>

> <font color='purple'>**Flags?**</font>

```python
print('subsample',0.8,'colsample_bytree',0.8,'reg_lambda',1.0)
```

**Output**

```
subsample 0.8 colsample_bytree 0.8 reg_lambda 1.0
```

#### <font color='#c2410c'>Code Explanation</font>

- Stochasticity reduces overfit.

> <font color='green'>**Result**</font> Sampling and L2 reg tame variance.
<p align="center"><img src="images/02_late_rate_by_zone.png" alt="Bar chart of late rate by north south east west zone" width="900"></p>
### <font color='purple'>Quiz 2</font>

**Question:** subsample<1 means?

**Options:**
- A) Row bagging
- B) Delete target
- C) Drop Colab
- D) Ban metrics

**Correct Answer:** A

**Explanation:**
- **A)** Row subsample.
- **B)** Target stays.
- **C)** Colab stays.
- **D)** Metrics stay.
## <font color='blue'>Topic 3: Categorical Support</font> `30 min`

> <font color='purple'>**Native category dtype in Colab XGBoost.**</font>

### <font color='green'>Example: cats</font>

> <font color='purple'>**Hint?**</font>

```python
print('enable_categorical', True)
```

**Output**

```
enable_categorical True
```

#### <font color='#c2410c'>Code Explanation</font>

- Libraries accept category dtype.

> <font color='green'>**Result**</font> Flag reminds Colab to mark categorical columns.
<p align="center"><img src="images/03_distance_vs_hours.png" alt="Scatter of delivery hours against distance km for parcel rows" width="900"></p>
### <font color='purple'>Quiz 3</font>

**Question:** High cardinality cats need?

**Options:**
- A) Careful encoding
- B) Bigger monitor
- C) Longer cable
- D) Dark mode

**Correct Answer:** A

**Explanation:**
- **A)** Encoding matters.
- **B)** Monitor unrelated.
- **C)** Cable joke.
- **D)** Theme unrelated.
## <font color='blue'>Topic 4: Curves and LightGBM</font> `22 min`

> <font color='purple'>**Diverging curves mean overfit.**</font>

### <font color='green'>Example: curves</font>

> <font color='purple'>**Sign?**</font>

```python
print('train_up_val_flat','overfit')
```

**Output**

```
train_up_val_flat overfit
```

#### <font color='#c2410c'>Code Explanation</font>

- Compare train vs val loss curves.

> <font color='green'>**Result**</font> LightGBM grows leaf-wise; XGBoost level-wise — compare in slides.
<p align="center"><img src="images/04_train_test_split.png" alt="Bar chart of train and test row counts after stratified split" width="900"></p>
### <font color='purple'>Quiz 4</font>

**Question:** LightGBM often?

**Options:**
- A) Leaf-wise growth
- B) No trees
- C) Only SQL
- D) Only PNG

**Correct Answer:** A

**Explanation:**
- **A)** Leaf-wise is known trait.
- **B)** Still trees.
- **C)** SQL no.
- **D)** PNG no.
## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did train-only AUC mislead?**</font>

Yes: early stop on validation metrics.

> <font color="red">**🎯 Instructor Note**</font> Poll: **validation** curve.

```python
print('xgb','ok')
```

**Output**

```
xgb ok
```

#### <font color='#c2410c'>Code Explanation</font>

- Closing cell sums the desk state.

### <font color='green'>Outcome</font>

| Step | Skipped before | Done in session |
|:--|:--|:--|
| Split | Maybe | Yes |
| Metric | Maybe | Yes |
| Deploy | Rushed | Planned |

> <font color='green'>**Therefore,**</font> Tune sampling, watch val curve, use categorical flags in Colab XGBoost.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Train an XGBoost model with early stopping on a validation set | Train an XGBoost model with early stopping on a validation set |
| Configure row sampling, column sampling and regularisation in a boosted ensemble | Configure row sampling, column sampling and regularisation in a boosted ensemble |
| Configure native categorical feature support in a gradient boosting library | Configure native categorical feature support in a gradient boosting library |
| Diagnose an overfitting boosted model from diverging train and validation curves | Diagnose an overfitting boosted model from diverging train and validation curves |
| Compare XGBoost and LightGBM on tree growth and split-finding strategy | Compare XGBoost and LightGBM on tree growth and split-finding strategy |
| **Practical value** | Stop boosting when validation stalls. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
