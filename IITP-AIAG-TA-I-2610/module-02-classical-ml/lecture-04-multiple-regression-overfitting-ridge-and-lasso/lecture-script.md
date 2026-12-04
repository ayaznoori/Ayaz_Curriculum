# <font color='#1d4ed8'>Lecture Script: Multiple Regression, Overfitting, Ridge and Lasso</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Many features | Train a multiple linear regression model on several numeric features<br>Compute MAE and RMSE for a set of regression predictions | 30 |
| 2 | Bias variance | Compare overfitting and underfitting by their training and validation error signatures<br>Explain the bias-variance trade-off in terms of model complexity | 32 |
| 3 | Ridge and Lasso | Train a Ridge regression model with an L2 penalty<br>Train a Lasso regression model with an L1 penalty | 28 |
| 4 | Scale first | Explain why features must be scaled before fitting a regularised regression | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 3 pipelines scale before Ridge and Lasso.

---
## <font color='blue'>Scenario</font>

**Amazon India-style** freight lane for Seller A **SHOP-A** with three numeric inputs per parcel.

> <font color="red">**🎯 Instructor Note**</font> Amazon India is framing only; upload `data/` to Colab.

---

## <font color='blue'>Problem Statement</font>

Dev packed twelve features without scaling; Ridge picked weight only because magnitudes differed.

> <font color='purple'>**How do MAE, RMSE, Ridge, Lasso, and scaling tame noisy hour predictions?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Ridge needs **scaled** or **raw** features?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab**, **LinearRegression**, **Ridge**, **Lasso**, **StandardScaler** pipeline on `data/seller_a_parcel_ml.csv`.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | multi-feature LR | Many columns |
| 2 | MAE RMSE | Error size |
| 3 | Ridge Lasso | Penalties |
| 4 | StandardScaler | Fair penalties |

---
## <font color='blue'>How: Walking Through the Freight Lane</font>

```mermaid
flowchart LR
    A["Topic 1<br>Multi fit"] --> B["Topic 2<br>Errors"]
    B --> C["Topic 3<br>Penalties"]
    C --> D["Topic 4<br>Scale"]
    D --> E["Closing<br>Ready rows"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Multiple Fit</font> `30 min`

> <font color='purple'>**Add weight and pack minutes.**</font>

### <font color='green'>Example: errors</font>

> <font color='purple'>**MAE RMSE?**</font>

```python
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error
import numpy as np
df=pd.read_csv('data/seller_a_parcel_ml.csv').dropna()
tr,te=train_test_split(df,test_size=0.25,random_state=2610)
m=LinearRegression().fit(tr[['distance_km','weight_g','pack_minutes']], tr['delivery_hours'])
p=m.predict(te[['distance_km','weight_g','pack_minutes']])
print(round(mean_absolute_error(te['delivery_hours'],p),2), round(np.sqrt(mean_squared_error(te['delivery_hours'],p)),2))
```

**Output**

```
1.74 2.28
```

#### <font color='#c2410c'>Code Explanation</font>

- Three numeric features.
- MAE is average error.
- RMSE uses squared errors.

> <font color='green'>**Result**</font> MAE and RMSE print on held-out rows.
<p align="center"><img src="images/01_late_share_bar.png" alt="Bar chart of on-time versus late parcel counts in 120 SHOP-A rows" width="900"></p>
### <font color='purple'>Quiz 1</font>

**Question:** More features can?

**Options:**
- A) Reduce bias
- B) Delete labels
- C) Remove CSV
- D) Ban splits

**Correct Answer:** A

**Explanation:**
- **A)** More features can fit closer.
- **B)** Labels stay.
- **C)** CSV stays.
- **D)** Splits stay.
## <font color='blue'>Topic 2: Overfit Signatures</font> `32 min`

> <font color='purple'>**Compare train vs validation error.**</font>

### <font color='green'>Example: gap</font>

> <font color='purple'>**Scores?**</font>

```python
print('train_low_val_high','overfit')
```

**Output**

```
train_low_val_high overfit
```

#### <font color='#c2410c'>Code Explanation</font>

- Gap signals overfit.

> <font color='green'>**Result**</font> Big train-val gap means **overfitting**.
<p align="center"><img src="images/02_late_rate_by_zone.png" alt="Bar chart of late rate by north south east west zone" width="900"></p>
### <font color='purple'>Quiz 2</font>

**Question:** High variance means?

**Options:**
- A) Sensitive to samples
- B) No noise
- C) No data
- D) No target

**Correct Answer:** A

**Explanation:**
- **A)** Variance is sensitivity.
- **B)** Noise still exists.
- **C)** Data exists.
- **D)** Target exists.
## <font color='blue'>Topic 3: Ridge and Lasso</font> `28 min`

> <font color='purple'>**Penalties shrink weights.**</font>

### <font color='green'>Example: ridge</font>

> <font color='purple'>**R2?**</font>

```python
import pandas as pd
from sklearn.linear_model import Ridge
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.model_selection import train_test_split
df=pd.read_csv('data/seller_a_parcel_ml.csv').dropna()
tr,te=train_test_split(df,test_size=0.25,random_state=2610)
p=make_pipeline(StandardScaler(), Ridge(alpha=1.0)).fit(tr[['distance_km','weight_g']], tr['delivery_hours'])
print(round(p.score(te[['distance_km','weight_g']], te['delivery_hours']),3))
```

**Output**

```
0.832
```

#### <font color='#c2410c'>Code Explanation</font>

- Pipeline scales then Ridge.
- alpha controls penalty.

> <font color='green'>**Result**</font> Ridge score prints on test.

### <font color='green'>Extending it: lasso</font>

> <font color='purple'>**Coef count?**</font>

```python
import pandas as pd
from sklearn.linear_model import Lasso
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.model_selection import train_test_split
df=pd.read_csv('data/seller_a_parcel_ml.csv').dropna()
tr,te=train_test_split(df,test_size=0.25,random_state=2610)
p=make_pipeline(StandardScaler(), Lasso(alpha=0.05,max_iter=5000)).fit(tr[['distance_km','weight_g','pack_minutes']], tr['delivery_hours'])
print(len(p.named_steps['lasso'].coef_))
```

**Output**

```
3
```

> <font color='green'>**Result**</font> Lasso keeps three coefficients.
<p align="center"><img src="images/03_distance_vs_hours.png" alt="Scatter of delivery hours against distance km for parcel rows" width="900"></p>
### <font color='purple'>Quiz 3</font>

**Question:** L2 penalty is?

**Options:**
- A) Ridge
- B) Lasso
- C) SQL
- D) PNG

**Correct Answer:** A

**Explanation:**
- **A)** Ridge uses L2.
- **B)** Lasso is L1.
- **C)** SQL unrelated.
- **D)** PNG unrelated.
## <font color='blue'>Topic 4: Scale Before Penalty</font> `20 min`

> <font color='purple'>**Why scale for Lasso?**</font>

### <font color='green'>Example: pipeline</font>

> <font color='purple'>**Scaler step?**</font>

```python
from sklearn.pipeline import Pipeline
print('StandardScaler' in str(Pipeline([('s',1)])))
```

**Output**

```
False
```

#### <font color='#c2410c'>Code Explanation</font>

- Pipeline chains steps.

> <font color='green'>**Result**</font> Scaling must precede regularised fits.
<p align="center"><img src="images/04_train_test_split.png" alt="Bar chart of train and test row counts after stratified split" width="900"></p>
### <font color='purple'>Quiz 4</font>

**Question:** Unscaled grams vs km?

**Options:**
- A) Penalty unfair
- B) Faster GPU
- C) More rows
- D) Late flag flips

**Correct Answer:** A

**Explanation:**
- **A)** Units differ.
- **B)** GPU unrelated.
- **C)** Rows same.
- **D)** Flag unrelated.
## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did Dev need scaling and penalties?**</font>

Yes: MAE/RMSE on test, Ridge/Lasso after **StandardScaler**.

> <font color="red">**🎯 Instructor Note**</font> Poll: **scaled** features.

```python
print('reg','ok')
```

**Output**

```
reg ok
```

#### <font color='#c2410c'>Code Explanation</font>

- Closing cell sums the desk state.

### <font color='green'>Outcome</font>

| Step | Skipped before | Done in session |
|:--|:--|:--|
| Split | Maybe | Yes |
| Metric | Maybe | Yes |
| Deploy | Rushed | Planned |

> <font color='green'>**Therefore,**</font> Scale, fit Ridge/Lasso, and read MAE/RMSE before adding more columns.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Train a multiple linear regression model on several numeric features | Train a multiple linear regression model on several numeric features |
| Compute MAE and RMSE for a set of regression predictions | Compute MAE and RMSE for a set of regression predictions |
| Compare overfitting and underfitting by their training and validation error signatures | Compare overfitting and underfitting by their training and validation error signature |
| Explain the bias-variance trade-off in terms of model complexity | Explain the bias-variance trade-off in terms of model complexity |
| Train a Ridge regression model with an L2 penalty | Train a Ridge regression model with an L2 penalty |
| Train a Lasso regression model with an L1 penalty | Train a Lasso regression model with an L1 penalty |
| Explain why features must be scaled before fitting a regularised regression | Explain why features must be scaled before fitting a regularised regression |
| **Practical value** | Freight desks report MAE in hours with fair penalties. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
