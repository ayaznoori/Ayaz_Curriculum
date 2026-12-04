# <font color='#1d4ed8'>Lecture Script: Linear Regression</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Line idea | Explain how a line models the relationship between features and a target | 30 |
| 2 | Fit models | Fit simple and multiple linear regression with scikit-learn | 32 |
| 3 | Read slopes | Interpret coefficients and intercepts in business terms | 28 |
| 4 | Score validation | Predict on new data and inspect the errors | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 2 fits simple then multi on 72 train rows; Topic 4 reads validation errors.

---
## <font color='blue'>Scenario</font>

**Story:** Flipkart-style last-mile desk estimates promised **delivery_days** from route distance and parcel weight.

| **Rows** | **120** in `data/flipkart_last_mile.csv` |
| **Target today** | Continuous **delivery_days** |

> <font color="red">**🎯 Instructor Note**</font> Flipkart is framing only; upload `data/` to **Google Colab**.

---

## <font color='blue'>Problem Statement</font>

Planner Meera drew a trend line by eye on a wall chart. Finance trusted the promise until long COD routes blew the guess by two days.

> <font color='purple'>**How does a line model distance and weight to delivery days, and what do slopes and validation errors say?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Should coefficients come from **train rows only** or **all 120 rows**? Options: **train only**, **all rows**, **test only**." Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab**, **pandas**, **scikit-learn** `LinearRegression`, file **`data/flipkart_last_mile.csv`** (first **72** rows = train).

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | corr | line intuition |
| 2 | LinearRegression | simple and multi |
| 3 | coef_ | business slopes |
| 4 | predict | validation errors |

---
## <font color='blue'>How: Walking Through the Delivery Days Line Desk</font>

```mermaid
flowchart LR
    A["Topic 1<br>Line idea"] --> B["Topic 2<br>Fit models"]
    B --> C["Topic 3<br>Read slopes"]
    C --> D["Topic 4<br>Score validation"]
    D --> E["Closing<br>Ready rows"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Line Idea</font> `30 min`

> <font color='purple'>**You scaled **distance_km** on train last session. How does a straight line link distance to **delivery_days**?**</font>

### <font color='green'>Example: correlation check</font>

> <font color='purple'>**What correlation prints on train rows?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expected a positive correlation near 0.5.

```python
import pandas as pd
df = pd.read_csv("data/flipkart_last_mile.csv")
tr = df.iloc[:72]
print(tr["distance_km"].corr(tr["delivery_days"]).round(3))
```

**Output**

```
0.587
```

#### <font color='#c2410c'>Code Explanation</font>

- read_csv loads the same 120 shipments.
- corr on train measures linear trend.

> <font color='green'>**Result**</font> Positive correlation supports a line model for delivery days.

<p align="center"><img src="images/01_distance_delivery_scatter.png" alt="01 distance delivery scatter.png" width="900"></p>

### <font color='purple'>Quiz 1</font>

**Question:** What does linear regression assume about the feature-target link?

**Options:**
- A) A straight-line trend
- B) Only equal categories
- C) No numbers allowed
- D) Labels must match IDs

**Correct Answer:** A

**Explanation:**
- **A)** A line is the core idea.
- **B)** Categories use other models.
- **C)** Numeric features are required.
- **D)** IDs are not targets.
## <font color='blue'>Topic 2: Fit Models</font> `32 min`

> <font color='purple'>**Can sklearn fit one feature first, then add **weight_kg**?**</font>

### <font color='green'>Example: simple then multi</font>

> <font color='purple'>**What slope and intercept print for distance only?**</font>

```python
import pandas as pd
from sklearn.linear_model import LinearRegression
df = pd.read_csv("data/flipkart_last_mile.csv")
tr = df.iloc[:72]
m = LinearRegression().fit(tr[["distance_km"]], tr["delivery_days"])
print(round(m.coef_[0], 4), round(m.intercept_, 3))
```

**Output**

```
0.0877 2.045
```

#### <font color='#c2410c'>Code Explanation</font>

- LinearRegression fits with least squares.
- coef_ holds slopes per feature.

> <font color='green'>**Result**</font> One slope and an intercept are stored on the model object.

<p align="center"><img src="images/02_simple_vs_multi_mae.png" alt="02 simple vs multi mae.png" width="900"></p>

### <font color='green'>Extending it: add weight</font>

> <font color='purple'>**How many coefficients after adding weight?**</font>

```python
import pandas as pd
from sklearn.linear_model import LinearRegression
df = pd.read_csv("data/flipkart_last_mile.csv")
tr, va = df.iloc[:72], df.iloc[72:96]
m = LinearRegression().fit(tr[["distance_km", "weight_kg"]], tr["delivery_days"])
print(len(m.coef_), round(m.coef_[0], 4), round(m.coef_[1], 4))
```

**Output**

```
2 0.0861 0.1396
```

> <font color='green'>**Result**</font> Two slopes capture distance and weight together.

### <font color='purple'>Quiz 2</font>

**Question:** How many slopes does a two-feature model store?

**Options:**
- A) One list of two slopes
- B) Zero
- C) One slope only
- D) One slope per row

**Correct Answer:** A

**Explanation:**
- **A)** Two features yield two coefficients.
- **B)** Models always have coefficients.
- **C)** One slope is the simple case.
- **D)** Rows are data, not slopes.
## <font color='blue'>Topic 3: Read Slopes</font> `28 min`

> <font color='purple'>**In business words, what does each slope mean for hub planning?**</font>

### <font color='green'>Example: units per km and kg</font>

> <font color='purple'>**What two rounded slopes print?**</font>

```python
import pandas as pd
from sklearn.linear_model import LinearRegression
df = pd.read_csv("data/flipkart_last_mile.csv")
tr = df.iloc[:72]
m = LinearRegression().fit(tr[["distance_km", "weight_kg"]], tr["delivery_days"])
days_per_km = round(float(m.coef_[0]), 3)
days_per_kg = round(float(m.coef_[1]), 3)
print(days_per_km, days_per_kg)
```

**Output**

```
0.086 0.14
```

#### <font color='#c2410c'>Code Explanation</font>

- coef_[0] is days per km.
- coef_[1] is days per kg.

> <font color='green'>**Result**</font> Each extra kilometre and kilogram shifts predicted days in a fixed way.

<p align="center"><img src="images/03_coef_bars.png" alt="03 coef bars.png" width="900"></p>

### <font color='purple'>Quiz 3</font>

**Question:** Intercept in delivery days means?

**Options:**
- A) Baseline days when features are zero
- B) Test row count
- C) Hub name
- D) Late flag

**Correct Answer:** A

**Explanation:**
- **A)** Intercept is the constant term.
- **B)** Row counts are not intercepts.
- **C)** Hub is categorical.
- **D)** Late flag is a different task.
## <font color='blue'>Topic 4: Score Validation</font> `20 min`

> <font color='purple'>**Do validation errors stay small after the multi-feature fit?**</font>

### <font color='green'>Example: residual check</font>

> <font color='purple'>**What mean and mean absolute error print on validation?**</font>

```python
import pandas as pd
from sklearn.linear_model import LinearRegression
df = pd.read_csv("data/flipkart_last_mile.csv")
tr, va = df.iloc[:72], df.iloc[72:96]
m = LinearRegression().fit(tr[["distance_km", "weight_kg"]], tr["delivery_days"])
pred = m.predict(va[["distance_km", "weight_kg"]])
err = va["delivery_days"].values - pred
print(round(float(err.mean()), 3), round(float(abs(err).mean()), 3))
```

**Output**

```
0.16 0.426
```

#### <font color='#c2410c'>Code Explanation</font>

- predict on validation features.
- errors are actual minus predicted.

> <font color='green'>**Result**</font> Error summaries quantify how far points sit from the line.

<p align="center"><img src="images/04_residual_mean.png" alt="04 residual mean.png" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** Where should you compute these errors?

**Options:**
- A) Validation rows not used in fit
- B) Training rows only
- C) Future test before final check
- D) Random internet table

**Correct Answer:** A

**Explanation:**
- **A)** Validation estimates generalisation.
- **B)** Train errors are optimistic.
- **C)** Test waits for the final report.
- **D)** External tables are out of scope.
## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did Meera need a data-fitted line and validation errors?**</font>

Yes. Topics 2 and 3 fit on **72** train rows; Topic 4 reported validation error means.

> <font color="red">**🎯 Instructor Note**</font> Poll: fit on **train only**.

```python
print("regression_ready", True)
```

**Output**

```
regression_ready True
```

#### <font color='#c2410c'>Code Explanation</font>

- flags regression readiness.

### <font color='green'>Outcome</font>

| Step | Eyeball | Data fit |
|:--|:-:|:-:|
| Slopes | Guess | coef_ from train |
| Errors | Ignored | Validation MAE |

> <font color='green'>**Therefore,**</font> Meera should fit **LinearRegression** on train, read slopes in days per km and kg, and check validation errors.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Explain how a line models the relationship between features and a target | A line links features to delivery_days. |
| Fit simple and multiple linear regression with scikit-learn | Simple then multi fit on train. |
| Interpret coefficients and intercepts in business terms | Slopes read in business units. |
| Predict on new data and inspect the errors | Validation errors size the miss. |
| **Practical value** | Promise desks can quote delivery days from fitted slopes instead of gut feel. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
