# <font color='#1d4ed8'>Lecture Script: Evaluating and Improving Regression</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | MAE and MSE | Measure error with MAE, MSE, and RMSE, and interpret R-squared | 30 |
| 2 | Residual shape | Diagnose model weaknesses from residual patterns | 28 |
| 3 | Add a feature | Improve results with better features and preprocessing | 32 |
| 4 | RMSE and R2 | Choose the metric that matches the business cost of error | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 3 compares MAE before and after weight; Topic 4 reports RMSE and R2.

---
## <font color='blue'>Scenario</font>

Same **120** shipment table; today the target stays **delivery_days** while metrics grade the line.

> <font color="red">**🎯 Instructor Note**</font> Flipkart is framing only; **Google Colab** with `data/flipkart_last_mile.csv`.

---

## <font color='blue'>Problem Statement</font>

Analyst Dev used training MAE in a slide. Partners cheered until validation RMSE doubled on heavy parcels.

> <font color='purple'>**How do MAE, MSE, RMSE, and R2 judge the line, and when does another feature help?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "For per-day fines, pick **MAE**, **MSE**, or **RMSE**? Options: **MAE**, **MSE**, **RMSE**." Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab**, **pandas**, **scikit-learn** metrics and `LinearRegression`, **`data/flipkart_last_mile.csv`**.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | MAE, MSE | day errors |
| 2 | residuals | spread |
| 3 | extra feature | lower MAE |
| 4 | RMSE, R2 | spread and fit |

---
## <font color='blue'>How: Walking Through the Regression Scoreboard</font>

```mermaid
flowchart LR
    A["Topic 1<br>MAE and MSE"] --> B["Topic 2<br>Residual shape"]
    B --> C["Topic 3<br>Add a feature"]
    C --> D["Topic 4<br>RMSE and R2"]
    D --> E["Closing<br>Ready rows"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: MAE and MSE</font> `30 min`

> <font color='purple'>**You fit a line last session. How big are validation misses in days?**</font>

### <font color='green'>Example: error sizes</font>

> <font color='purple'>**What MAE and MSE print?**</font>

```python
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
df = pd.read_csv("data/flipkart_last_mile.csv")
tr, va = df.iloc[:72], df.iloc[72:96]
m=LinearRegression().fit(tr[['distance_km']], tr['delivery_days'])
p= m.predict(va[['distance_km']])
print(round(mean_absolute_error(va['delivery_days'], p),3), round(mean_squared_error(va['delivery_days'], p),3))
```

**Output**

```
0.476 0.367
```

#### <font color='#c2410c'>Code Explanation</font>

- MAE is mean absolute error in days.
- MSE squares errors before averaging.

> <font color='green'>**Result**</font> Two metrics capture average miss and penalise big outliers.

<p align="center"><img src="images/01_mae_mse_bars.png" alt="01 mae mse bars.png" width="900"></p>

### <font color='purple'>Quiz 1</font>

**Question:** Which metric punishes a single huge error more?

**Options:**
- A) MSE
- B) Row count
- C) Hub code
- D) File name

**Correct Answer:** A

**Explanation:**
- **A)** Squaring grows large errors.
- **B)** Counts ignore magnitude.
- **C)** Hub is categorical.
- **D)** Files are storage.
## <font color='blue'>Topic 2: Residual Shape</font> `28 min`

> <font color='purple'>**If residuals swing widely, what might be wrong with the line?**</font>

### <font color='green'>Example: spread</font>

> <font color='purple'>**What residual std prints on validation?**</font>

```python
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
df = pd.read_csv("data/flipkart_last_mile.csv")
tr, va = df.iloc[:72], df.iloc[72:96]
m=LinearRegression().fit(tr[['distance_km','weight_kg']], tr['delivery_days'])
p=m.predict(va[['distance_km','weight_kg']])
res=va['delivery_days']-p
print(round(float(res.std()),3))
```

**Output**

```
0.55
```

#### <font color='#c2410c'>Code Explanation</font>

- residuals are actual minus predicted.
- std measures spread around zero.

> <font color='green'>**Result**</font> Wide spread hints the line may be missing a feature or curve.

<p align="center"><img src="images/02_residual_spread.png" alt="02 residual spread.png" width="900"></p>

### <font color='purple'>Quiz 2</font>

**Question:** Residuals near zero mean suggest?

**Options:**
- A) Predictions close to actuals on average
- B) Leakage from test
- C) No training rows
- D) Labels are strings

**Correct Answer:** A

**Explanation:**
- **A)** Small residuals mean better fit.
- **B)** Leakage is a workflow bug.
- **C)** You still need train rows.
- **D)** delivery_days is numeric.
## <font color='blue'>Topic 3: Add a Feature</font> `32 min`

> <font color='purple'>**Does **weight_kg** shrink validation MAE?**</font>

### <font color='green'>Example: feature upgrade</font>

> <font color='purple'>**What two MAE values print?**</font>

```python
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
df = pd.read_csv("data/flipkart_last_mile.csv")
tr, va = df.iloc[:72], df.iloc[72:96]
m1=LinearRegression().fit(tr[['distance_km']], tr['delivery_days']); m2=LinearRegression().fit(tr[['distance_km','weight_kg']], tr['delivery_days'])
p1=m1.predict(va[['distance_km']]); p2=m2.predict(va[['distance_km','weight_kg']])
print(round(mean_absolute_error(va['delivery_days'],p1),3), round(mean_absolute_error(va['delivery_days'],p2),3))
```

**Output**

```
0.476 0.426
```

#### <font color='#c2410c'>Code Explanation</font>

- second model adds weight_kg.
- compare MAE on the same validation slice.

> <font color='green'>**Result**</font> Lower MAE after adding weight shows a helpful feature.

<p align="center"><img src="images/03_mae_compare.png" alt="03 mae compare.png" width="900"></p>

### <font color='purple'>Quiz 3</font>

**Question:** Where should you compare MAE?

**Options:**
- A) Same validation rows
- B) Training rows only
- C) A new random seed each time
- D) Plot title

**Correct Answer:** A

**Explanation:**
- **A)** Fair compare needs the same holdout.
- **B)** Train MAE is optimistic.
- **C)** Seeds change splits; keep today's split.
- **D)** Titles are not data.
## <font color='blue'>Topic 4: RMSE and R2</font> `20 min`

> <font color='purple'>**Leadership wants one line for spread and explained variance. Which numbers print?**</font>

### <font color='green'>Example: rmse r2</font>

> <font color='purple'>**What RMSE and R2 print?**</font>

```python
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
df = pd.read_csv("data/flipkart_last_mile.csv")
tr, va = df.iloc[:72], df.iloc[72:96]
m=LinearRegression().fit(tr[['distance_km','weight_kg']], tr['delivery_days'])
p=m.predict(va[['distance_km','weight_kg']])
rmse=(mean_squared_error(va['delivery_days'],p)**0.5)
print(round(rmse,3), round(r2_score(va['delivery_days'],p),3))
```

**Output**

```
0.561 0.527
```

#### <font color='#c2410c'>Code Explanation</font>

- RMSE is root MSE in days.
- R2 near 1 means more variance explained.

> <font color='green'>**Result**</font> RMSE matches day units; R2 summarises fit quality.

<p align="center"><img src="images/04_rmse_r2.png" alt="04 rmse r2.png" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** If late delivery fines are per day, which metric matches units?

**Options:**
- A) RMSE in days
- B) R2 alone
- C) Row count
- D) One-hot width

**Correct Answer:** A

**Explanation:**
- **A)** RMSE stays in day units.
- **B)** R2 is unitless share.
- **C)** Counts ignore error size.
- **D)** Encoding width is unrelated.
## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did Dev need validation metrics in day units?**</font>

Yes. Topics 1 and 4 reported MAE, MSE, RMSE, and R2 on **24** validation rows; Topic 3 showed MAE drop after adding weight.

> <font color="red">**🎯 Instructor Note**</font> Poll: **RMSE** stays in days for fines.

```python
print("metrics_logged", True)
```

**Output**

```
metrics_logged True
```

#### <font color='#c2410c'>Code Explanation</font>

- metrics recorded.

### <font color='green'>Outcome</font>

| Report | Misleading | Honest |
|:--|:-:|:-:|
| Train MAE only | Yes | Validation MAE |
| One feature | Higher error | Two features |

> <font color='green'>**Therefore,**</font> Dev should log **validation MAE/RMSE**, read residuals, and add features that shrink error.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Measure error with MAE, MSE, and RMSE, and interpret R-squared | MAE and MSE size validation misses. |
| Diagnose model weaknesses from residual patterns | Residual spread diagnoses weakness. |
| Improve results with better features and preprocessing | Better features cut MAE. |
| Choose the metric that matches the business cost of error | RMSE and R2 match business questions. |
| **Practical value** | Scoreboards tied to day-fines should print RMSE or MAE on validation. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
