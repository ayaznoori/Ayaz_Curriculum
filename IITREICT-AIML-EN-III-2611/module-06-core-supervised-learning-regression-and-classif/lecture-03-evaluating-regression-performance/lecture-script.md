# <font color='#1d4ed8'>Lecture Script: Evaluating Regression Performance</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Day-scale errors | Measure regression error with MAE, MSE, and RMSE | 30 |
| 2 | Residual plots | Diagnose model weaknesses from residual patterns | 28 |
| 3 | R² honesty | Interpret R-squared and its limits | 30 |
| 4 | Metric pick | Choose the metric that matches the business cost of error | 22 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 1 prints RMSE after MAE/MSE; Topic 3 contrasts two R² values before the limits discussion.

---
## <font color='blue'>Scenario</font>

| Stage | What the Flipkart-style hub desk reports | Rows used |
|:--|:--|:-:|
| **Before** | Training MAE on the distance-only line in the Monday deck | 72 train |
| **After** | Validation MAE, RMSE, and R² on held-out shipments | 24 validation |

Same invented **120** rows in `data/flipkart_last_mile.csv`: hub code, distance, weight, and **delivery_days**.

> <font color="red">**🎯 Instructor Note**</font> Flipkart is only the setting; shipments are invented for teaching. Upload `data/` in **Google Colab**. Fixed run date **4 December 2026**.

---

## <font color='blue'>Problem Statement</font>

After you fit simple and multiple regression lines last session, analyst Dev pasted **training** MAE into the partner slide. The hub cheered until **validation** parcels with heavy weight showed bigger misses than the deck promised.

> <font color='purple'>**How do MAE, MSE, RMSE, R², and residual shapes grade the line on honest holdout rows?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "If the contract fines **one flat fee per late day**, pick **MAE**, **MSE**, or **RMSE**?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab**, **pandas**, **scikit-learn** `LinearRegression` and metrics, and **`data/flipkart_last_mile.csv`** (**120** rows). You already split train and validation slices; today every metric prints on the same **24** validation rows.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | MAE, MSE, RMSE | Size misses in days |
| 2 | residuals | Spot spread and tilt |
| 3 | R² | Summarise explained variance |
| 4 | metric choice | Match euros to error shape |

---
## <font color='blue'>How: Walking Through the Hub Scoreboard</font>

```mermaid
flowchart LR
    A["Topic 1<br>Day errors"] --> B["Topic 2<br>Residuals"]
    B --> C["Topic 3<br>R² limits"]
    C --> D["Topic 4<br>Business pick"]
    D --> E["Closing<br>Honest deck"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Day-Scale Errors</font> `30 min`

> <font color='purple'>**You fit a distance-only line last session. How large are validation misses in days?**</font>

### <font color='green'>Example: MAE and MSE on validation</font>

> <font color='purple'>**What two error numbers print for the one-feature line?**</font>

$$\boxed{\mathrm{MAE}=\frac{1}{n}\sum_{i=1}^{n}|y_i-\hat{y}_i|}$$

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect MAE near **0.48** and MSE near **0.37** on **24** validation rows.

```python
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error
df = pd.read_csv("data/flipkart_last_mile.csv")
tr, va = df.iloc[:72], df.iloc[72:96]
m=LinearRegression().fit(tr[['distance_km']], tr['delivery_days'])
p=m.predict(va[['distance_km']])
print(round(mean_absolute_error(va['delivery_days'], p),3), round(mean_squared_error(va['delivery_days'], p),3))
```

**Output**

```
0.476 0.367
```

#### <font color='#c2410c'>Code Explanation</font>

- `iloc[:72]` keeps training rows off the validation slice.
- MAE averages absolute day errors.
- MSE averages squared errors before the root step.

> <font color='green'>**Result**</font> Validation misses are near half a day on average.

<p align="center"><img src="images/01_mae_mse_rmse_bars.png" alt="Bar chart MAE 0.476 MSE 0.367 RMSE 0.606 for one-feature validation errors" width="900"></p>

### <font color='green'>Extending it: RMSE in day units</font>

> <font color='purple'>**What RMSE prints from the same validation predictions?**</font>

$$\boxed{\mathrm{RMSE}=\sqrt{\mathrm{MSE}}}$$

```python
from sklearn.metrics import mean_squared_error
mse=mean_squared_error(va['delivery_days'], p)
print(round(mse**0.5, 3))
```

**Output**

```
0.606
```

#### <font color='#c2410c'>Code Explanation</font>

- RMSE takes the square root so units return to days.
- It still penalises a few large misses more than MAE.

> <font color='green'>**Result**</font> RMSE lands between MAE and the raw MSE scale.

### <font color='purple'>Quiz 1</font>

**Question:** Which metric punishes one huge validation miss the most?

**Options:**
- A) Row count
- B) Hub code name
- C) MSE
- D) Shipment file path

**Correct Answer:** C

**Explanation:**
- **A)** Counts ignore error size.
- **B)** Categories are labels, not errors.
- **C)** Squaring blows up outliers before averaging.
- **D)** Paths are storage metadata.

## <font color='blue'>Topic 2: Residual Patterns</font> `28 min`

> <font color='purple'>**If residuals swing or tilt, what weakness might the line hide?**</font>

### <font color='green'>Example: residual spread</font>

> <font color='purple'>**What residual standard deviation prints on validation?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **std** near **0.55** with the two-feature line.

```python
import pandas as pd
from sklearn.linear_model import LinearRegression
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

- residual means actual minus predicted days.
- std measures how widely residuals swing around zero.

> <font color='green'>**Result**</font> A wide spread warns the line still leaves sizable gaps.

<p align="center"><img src="images/02_residuals_vs_predicted.png" alt="Scatter of validation residuals versus predicted delivery days with zero reference line" width="900"></p>

### <font color='green'>Extending it: mean residual bias</font>

> <font color='purple'>**Does the two-feature line over- or under-predict on average?**</font>

```python
import pandas as pd
from sklearn.linear_model import LinearRegression
df = pd.read_csv("data/flipkart_last_mile.csv")
tr, va = df.iloc[:72], df.iloc[72:96]
m=LinearRegression().fit(tr[['distance_km','weight_kg']], tr['delivery_days'])
res=va['delivery_days']-m.predict(va[['distance_km','weight_kg']])
print(round(float(res.mean()),3))
```

**Output**

```
0.16
```

#### <font color='#c2410c'>Code Explanation</font>

- a positive mean residual means actuals sit above predictions on average.
- bias can stay hidden when a single MAE looks small.

> <font color='green'>**Result**</font> The line leans toward under-prediction by roughly **0.16** days.

<p align="center"><img src="images/05_residual_hist.png" alt="Histogram of validation residuals with std 0.55" width="900"></p>

### <font color='purple'>Quiz 2</font>

**Question:** A positive mean validation residual suggests what?

**Options:**
- A) Labels were strings
- B) Predictions tend to sit below actual delivery days
- C) The test set leaked into training
- D) R² must be negative

**Correct Answer:** B

**Explanation:**
- **A)** delivery_days is numeric here.
- **B)** Actual minus predicted above zero means under-prediction.
- **C)** Leakage is a workflow bug, not defined by mean residual alone.
- **D)** R² can stay positive with biased residuals.

## <font color='blue'>Topic 3: R² Honesty</font> `30 min`

> <font color='purple'>**Leadership wants one number for explained variance. What R² prints, and what can it not prove?**</font>

### <font color='green'>Example: validation R²</font>

> <font color='purple'>**What R² prints for the two-feature line?**</font>

$$\boxed{R^2 = 1 - \frac{\sum (y_i-\hat{y}_i)^2}{\sum (y_i-\bar{y})^2}}$$

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect R² near **0.53** — better than guessing the mean every time.

```python
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score
df = pd.read_csv("data/flipkart_last_mile.csv")
tr, va = df.iloc[:72], df.iloc[72:96]
m=LinearRegression().fit(tr[['distance_km','weight_kg']], tr['delivery_days'])
p=m.predict(va[['distance_km','weight_kg']])
print(round(r2_score(va['delivery_days'], p),3))
```

**Output**

```
0.527
```

#### <font color='#c2410c'>Code Explanation</font>

- R² compares model error to a mean-only guess on the same rows.
- values nearer **1** mean more variance explained.

> <font color='green'>**Result**</font> About half the validation spread is captured by the two-feature line.

<p align="center"><img src="images/03_r2_compare_bar.png" alt="Bar chart R-squared 0.449 for distance only and 0.527 with weight on validation" width="900"></p>

### <font color='green'>Extending it: R² can rise while bias remains</font>

> <font color='purple'>**Do one-feature and two-feature R² both beat a mean guess?**</font>

```python
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score
df = pd.read_csv("data/flipkart_last_mile.csv")
tr, va = df.iloc[:72], df.iloc[72:96]
m1=LinearRegression().fit(tr[['distance_km']], tr['delivery_days'])
m2=LinearRegression().fit(tr[['distance_km','weight_kg']], tr['delivery_days'])
print(round(r2_score(va['delivery_days'], m1.predict(va[['distance_km']])),3),
      round(r2_score(va['delivery_days'], m2.predict(va[['distance_km','weight_kg']])),3))
```

**Output**

```
0.449 0.527
```

#### <font color='#c2410c'>Logic Explanation</font>

- R² can climb when a second feature helps, yet residuals may still tilt.
- R² does not replace residual plots or business units on fines.

> <font color='green'>**Result**</font> Higher R² is good news, not proof the deck is unbiased.

> <font color='#b45309'>**Common mistake**</font> Publishing R² alone while mean residual bias stays positive.

### <font color='purple'>Quiz 3</font>

**Question:** What is a fair limit of R² on this hub table?

**Options:**
- A) It replaces residual plots
- B) It measures dollars paid to riders
- C) It cannot show whether predictions are systematically too low
- D) It must always equal MAE

**Correct Answer:** C

**Explanation:**
- **A)** Plots still show shape and tilt.
- **B)** R² is unitless, not currency.
- **C)** Bias shows up in mean residuals, not R² alone.
- **D)** MAE and R² measure different things.

## <font color='blue'>Topic 4: Business Metric Pick</font> `22 min`

> <font color='purple'>**If fines are per late day, which reported error matches the contract?**</font>

### <font color='green'>Example: MAE versus RMSE on validation</font>

> <font color='purple'>**What MAE and RMSE print on the two-feature line?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect MAE **0.426** and RMSE **0.561** — RMSE a bit higher because squaring cares about big misses.

```python
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error
df = pd.read_csv("data/flipkart_last_mile.csv")
tr, va = df.iloc[:72], df.iloc[72:96]
m=LinearRegression().fit(tr[['distance_km','weight_kg']], tr['delivery_days'])
p=m.predict(va[['distance_km','weight_kg']])
print(round(mean_absolute_error(va['delivery_days'], p),3), round(mean_squared_error(va['delivery_days'], p)**0.5,3))
```

**Output**

```
0.426 0.561
```

#### <font color='#c2410c'>Code Explanation</font>

- MAE matches a flat per-day penalty story.
- RMSE also stays in days but weights huge misses more.

> <font color='green'>**Result**</font> Quote MAE for linear fines; use RMSE when outliers must hurt the score.

<p align="center"><img src="images/04_mae_rmse_fine_bar.png" alt="Bar chart validation MAE 0.426 and RMSE 0.561 for per-day fine comparison" width="900"></p>

### <font color='green'>Extending it: why not headline MSE</font>

> <font color='purple'>**Why skip MSE in the partner sentence?**</font>

**Logic Explanation**

- MSE averages **squared** days, so the number is not in delivery-day units.
- Ops leaders still ask for MAE or RMSE when fines are per day.

> <font color='green'>**Result**</font> Keep MSE inside RMSE math, not on the slide headline.

### <font color='purple'>Quiz 4</font>

**Question:** Which metric should headline a per-day late fine report?

**Options:**
- A) MAE in days
- B) MSE in squared days
- C) Raw row count
- D) One-hot column width

**Correct Answer:** A

**Explanation:**
- **A)** MAE stays in the same units as fines.
- **B)** Squared days confuse stakeholders.
- **C)** Counts ignore error size.
- **D)** Encoding width is unrelated.

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did Dev need validation metrics in day units instead of training MAE?**</font>

Yes. Topic 1 sized validation misses with MAE, MSE, and RMSE; Topic 2 showed spread and **0.16**-day bias; Topic 3 reported R² gains with limits; Topic 4 matched MAE to per-day fines.

> <font color="red">**🎯 Instructor Note**</font> Poll answer: **MAE** lines up with a flat per-day fine.

```python
print("validation_metrics_logged", True)
```

**Output**

```
validation_metrics_logged True
```

#### <font color='#c2410c'>Code Explanation</font>

- the desk logs validation metrics before the next classification sprint.

### <font color='green'>Outcome</font>

| Report | Misleading | Honest |
|:--|:-:|:-:|
| Train MAE only | Yes | Validation MAE on **24** rows |
| R² without residuals | Hides bias | Residual mean and std |
| MSE in slide title | Wrong units | MAE or RMSE in days |

> <font color='green'>**Therefore,**</font> Dev should headline **validation MAE** for per-day fines, keep RMSE when outliers matter, and always pair R² with residual checks.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Measure regression error with MAE, MSE, and RMSE | Validation MAE **0.426** and RMSE **0.561** size honest misses. |
| Interpret R-squared and its limits | R² **0.527** helps, yet bias can remain. |
| Choose the metric that matches the business cost of error | Per-day fines → MAE; outlier-sensitive SLAs → RMSE. |
| Diagnose model weaknesses from residual patterns | std **0.55** and mean **0.16** flag spread and tilt. |
| **Practical value** | Hub decks should never celebrate training error alone. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.