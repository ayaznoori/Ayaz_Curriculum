# <font color='#1d4ed8'>Lecture Script: Simple Linear Regression</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Line from one feature | Explain how a line models the relationship between one feature and a target | 30 |
| 2 | Fit with sklearn | Fit a simple linear regression with scikit-learn | 32 |
| 3 | Business slopes | Interpret slope and intercept in business terms | 28 |
| 4 | Predict and score errors | Predict on new data and inspect the errors | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 1 stays on scatter and correlation; Topic 2 locks the **72/48** split; Topic 4 reads test MAE aloud; keep intercept business words for Topic 3.

---

## <font color='blue'>Scenario</font>

| Trip window | Distance spread | Desk rule today |
|:--|:--|:--|
| **OL0001–OL0072** (train) | **0.50** km to **12.00** km on campus hops | Nisha keeps a sticky **3.8** min/km line with **zero** base minutes after the gradient walk |
| **OL0073–OL0120** (test) | Same shuttle lanes, afternoon queue | Riders still see hand-tuned ETAs; no error log |
| **Data file** | **120** rows in `data/cab_eta_extra_minutes.csv` | **Ola-style** setting; invented for teaching |

> <font color="red">**🎯 Instructor Note**</font> Ola is only the setting; trips are invented for teaching. Upload `data/` in **Google Colab**. Fixed run date **4 December 2026**. Target column is **extra_eta_min**; sole feature is **distance_km**.

---

## <font color='blue'>Problem Statement</font>

After gradient descent lessons, intern Arun left the shuttle desk on **w = 3.8** minutes per kilometre with no intercept and no held-out trips. Long rides looked cheap, short hops looked harsh, and support could not quote a base wait. Nisha must replace the sticky weight with a **simple** line fit on train rows only, then show ops how far test trips miss the prediction.

> <font color='purple'>**How does one straight line turn distance into extra ETA minutes, what do slope and intercept mean to riders, and how bad are errors on trips that never trained the model?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Before `LinearRegression.fit`, should Nisha pass **72 train rows**, **all 120 rows**, or **48 test rows**?" Options: **train only**, **all rows**, **test only**. Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab**, **pandas**, **scikit-learn** `LinearRegression`, and **`data/cab_eta_extra_minutes.csv`** (**120** rows). You already held out splits in module 5 and walked gradient steps on one weight; today sklearn finds both slope and intercept on **distance_km** → **extra_eta_min**.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | `corr`, scatter | See linear trend on train |
| 2 | `LinearRegression.fit` | Learn slope and intercept on train |
| 3 | `coef_`, `intercept_` | Turn numbers into rider language |
| 4 | `predict`, `mean_absolute_error`, `r2_score` | Score held-out trips |

---

## <font color='blue'>How: Walking Through the Shuttle ETA Line Desk</font>

```mermaid
flowchart LR
    A["Topic 1<br>One-feature line"] --> B["Topic 2<br>sklearn fit"]
    B --> C["Topic 3<br>Rider words"]
    C --> D["Topic 4<br>Test errors"]
    D --> E["Closing<br>Trust ETAs"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Line From One Feature</font> `30 min`

> <font color='purple'>**You stored train-only features last workshop. Does distance move together with extra ETA on the first **72** trips?**</font>

### <font color='green'>Example: correlation on train rows</font>

> <font color='purple'>**What correlation prints between **distance_km** and **extra_eta_min** on train?**</font>

$$\boxed{\hat{y} = b_0 + b_1 x}$$

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect a strong positive correlation near **0.99** because the inventing rule was almost linear.

```python
import pandas as pd
df = pd.read_csv("data/cab_eta_extra_minutes.csv")
tr = df.iloc[:72]
print(tr["distance_km"].corr(tr["extra_eta_min"]).round(3))
```

**Output**

```
0.988
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** loads the same **120** invented shuttle trips.
- **Line 3** keeps the first **72** rows as train, matching module 5 split habit.
- **Line 4** measures how closely distance and extra minutes move together.

> <font color='green'>**Result**</font> Correlation **0.988** supports modelling extra ETA with a straight line in distance.

<p align="center"><img src="images/01_distance_eta_scatter.png" alt="Scatter of distance_km versus extra_eta_min with train and test markers and a green fit line" width="900"></p>

### <font color='green'>Extending it: read the line in words</font>

> <font color='purple'>**If the fitted slope is about **2.5** and intercept about **0.16**, what extra minutes does the line predict for an **8** km hop?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expected about **20** minutes before you run the cell in Topic 2; here learners multiply by hand: $2.5 \times 8 + 0.16$.

#### <font color='#c2410c'>Logic Explanation</font>

- **$b_1$** is minutes gained per extra kilometre along the route.
- **$b_0$** is the base extra minutes even when distance is tiny.
- Plugging **8** km into $\hat{y} = b_0 + b_1 x$ gives a single rider-facing number.

> <font color='green'>**Result**</font> An **8** km trip should land near **20** extra minutes once the line is fit—far below Arun’s **3.8**-only story on long hops.

### <font color='purple'>Quiz 1</font>

**Question:** What does simple linear regression assume about the link between one feature and a numeric target?

**Options:**
- A) A straight-line trend is a fair first model
- B) The target must be a category label
- C) Distance and minutes can never correlate
- D) Every trip must share the same distance

**Correct Answer:** A

**Explanation:**
- **A)** One slope plus intercept is the core idea.
- **B)** Labels belong to classification, not this session.
- **C)** Correlation **0.988** on train already disagrees.
- **D)** Repeated distances are allowed; slope averages the pattern.

---

## <font color='blue'>Topic 2: Fit With sklearn</font> `32 min`

> <font color='purple'>**Gradient descent hunted one weight; how does sklearn return both slope and intercept from train rows only?**</font>

### <font color='green'>Example: fit on **72** train trips</font>

> <font color='purple'>**What slope and intercept does `LinearRegression` store?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect slope near **2.50** and a small positive intercept near **0.16**.

```python
import pandas as pd
from sklearn.linear_model import LinearRegression
df = pd.read_csv("data/cab_eta_extra_minutes.csv")
tr = df.iloc[:72]
m = LinearRegression().fit(tr[["distance_km"]], tr["extra_eta_min"])
print(round(m.coef_[0], 4), round(m.intercept_, 3))
```

**Output**

```
2.4999 0.157
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 5** passes a one-column frame so sklearn sees a single feature.
- **Line 5** `fit` learns $b_0$ and $b_1$ by least squares on train labels only.
- **Line 6** prints `coef_[0]` as slope and `intercept_` as base minutes.

> <font color='green'>**Result**</font> The desk stores slope **2.4999** min/km and intercept **0.157** min on the model object `m`.

<p align="center"><img src="images/06_intercept_slope_bar.png" alt="Bar chart comparing intercept and slope values in minutes" width="900"></p>

### <font color='green'>Extending it: predict one fresh distance</font>

> <font color='purple'>**What extra minutes does the fitted model print for a **5.5** km booking that never appeared in the sheet?**</font>

```python
import pandas as pd
from sklearn.linear_model import LinearRegression
df = pd.read_csv("data/cab_eta_extra_minutes.csv")
m = LinearRegression().fit(df.iloc[:72][["distance_km"]], df.iloc[:72]["extra_eta_min"])
new_x = pd.DataFrame({"distance_km": [5.5]})
print(round(float(m.predict(new_x)[0]), 2))
```

**Output**

```
13.91
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 5** builds a one-row frame with the new distance.
- **Line 6** `predict` applies the learned line without re-fitting.

> <font color='green'>**Result**</font> A **5.5** km hop gets **13.91** predicted extra minutes from the same train-fit line.

> <font color='#b45309'>**Common mistake**</font> Re-running `fit` on all **120** rows before scoring test trips leaks afternoon patterns into the weights—keep test rows sealed.

### <font color='purple'>Quiz 2</font>

**Question:** After `m = LinearRegression().fit(X_train, y_train)`, where do you read the minutes-per-km slope?

**Options:**
- A) `m.score` on test rows
- B) `m.coef_[0]` for a single feature
- C) `m.predict` before `fit`
- D) The CSV header row

**Correct Answer:** B

**Explanation:**
- **A)** `score` reports fit quality, not the slope value.
- **B)** `coef_` holds one slope per feature column.
- **C)** `predict` needs a fitted model first.
- **D)** Headers name columns; they are not slopes.

---

## <font color='blue'>Topic 3: Business Slopes</font> `28 min`

> <font color='purple'>**Riders ask “what do I gain per km?”—how do you say **2.5** and **0.16** without matrix jargon?**</font>

### <font color='green'>Example: rounded rider script</font>

> <font color='purple'>**What two rounded numbers should Nisha paste into the support macro?**</font>

```python
import pandas as pd
from sklearn.linear_model import LinearRegression
df = pd.read_csv("data/cab_eta_extra_minutes.csv")
m = LinearRegression().fit(df.iloc[:72][["distance_km"]], df.iloc[:72]["extra_eta_min"])
slope, base = round(m.coef_[0], 2), round(m.intercept_, 2)
print(slope, base)
```

**Output**

```
2.5 0.16
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 5** rounds for chat-friendly copy, not for re-fitting.
- Slopes are **minutes per km**; intercept is **minutes at the gate** before distance adds on.

> <font color='green'>**Result**</font> Support can say: “Each extra kilometre adds about **2.5** minutes, plus a **0.16** minute base buffer.”

<p align="center"><img src="images/02_train_vs_all_slope.png" alt="Bar chart comparing train-only slope versus slope fit on all 120 rows" width="900"></p>

### <font color='green'>Extending it: contrast Arun’s sticky **3.8** rule</font>

> <font color='purple'>**Why is intercept **0.16** safer than forcing the line through zero minutes?**</font>

#### <font color='#c2410c'>Logic Explanation</font>

- A zero intercept claims **no** base wait—even a **0.5** km hop must show extra time from distance alone.
- A small positive **$b_0$** lets short trips breathe while slope handles longer lanes.
- Arun’s **3.8** slope without intercept over-penalised short rides and under-priced long ones.

> <font color='green'>**Result**</font> Business language matches the geometry: base minutes plus per-km minutes, not one sticky multiplier.

### <font color='purple'>Quiz 3</font>

**Question:** In rider language, what does intercept **0.16** extra minutes mean?

**Options:**
- A) Distance is measured in kilometres
- B) Every trip pays a small base extra-wait buffer before kilometres add on
- C) The model ignores distance completely
- D) Test rows trained the line

**Correct Answer:** B

**Explanation:**
- **A)** Kilometres belong to the feature column, not the intercept story.
- **B)** Intercept is the starting extra minutes when distance is near zero.
- **C)** Slope **2.5** still adds per km.
- **D)** Only train rows may fit the line.

---

## <font color='blue'>Topic 4: Predict and Score Errors</font> `20 min`

> <font color='purple'>**Which afternoon trips miss the line worst, and is test MAE small enough to ship?**</font>

### <font color='green'>Example: first test trip</font>

> <font color='purple'>**What predicted and actual extra minutes print for the first held-out row?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect prediction **16.36** versus actual **17.08**—a sub-minute miss.

```python
import pandas as pd
from sklearn.linear_model import LinearRegression
df = pd.read_csv("data/cab_eta_extra_minutes.csv")
tr, te = df.iloc[:72], df.iloc[72:]
m = LinearRegression().fit(tr[["distance_km"]], tr["extra_eta_min"])
pred = m.predict(te[["distance_km"]])
print(round(float(pred[0]), 2), round(float(te["extra_eta_min"].iloc[0]), 2))
```

**Output**

```
16.36 17.08
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 5** predicts on all **48** test rows with train-learned weights.
- **Line 6** compares the first prediction with its true label.

> <font color='green'>**Result**</font> The first test trip misses by less than one minute—a typical residual.

<p align="center"><img src="images/04_pred_vs_actual_test.png" alt="Scatter of actual versus predicted extra_eta_min on test trips with a diagonal reference line" width="900"></p>

### <font color='green'>Extending it: MAE and **R²** on test</font>

> <font color='purple'>**What test MAE and **R²** print for the held-out **48** trips?**</font>

```python
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score
df = pd.read_csv("data/cab_eta_extra_minutes.csv")
tr, te = df.iloc[:72], df.iloc[72:]
m = LinearRegression().fit(tr[["distance_km"]], tr["extra_eta_min"])
pred = m.predict(te[["distance_km"]])
print(round(mean_absolute_error(te["extra_eta_min"], pred), 3),
      round(r2_score(te["extra_eta_min"], pred), 3))
```

**Output**

```
0.715 0.988
```

#### <font color='#c2410c'>Code Explanation</font>

- **MAE** averages absolute minute misses—ops-friendly.
- **R²** near **1** means the line explains almost all test variance for this inventing rule.

> <font color='green'>**Result**</font> Test MAE **0.715** minutes with **R² 0.988** beats Arun’s hand rule on the same slice.

<p align="center"><img src="images/03_test_residual_hist.png" alt="Histogram of prediction errors on test trips centred near zero" width="900"></p>

### <font color='green'>Extending it: locate the worst test miss</font>

> <font color='purple'>**Which row index shows the largest absolute error on test?**</font>

```python
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
df = pd.read_csv("data/cab_eta_extra_minutes.csv")
te = df.iloc[72:]
pred = LinearRegression().fit(df.iloc[:72][["distance_km"]], df.iloc[:72]["extra_eta_min"]).predict(te[["distance_km"]])
resid = np.abs(te["extra_eta_min"].to_numpy() - pred)
print(int(resid.argmax()) + 72, round(float(resid.max()), 2))
```

**Output**

```
113 2.09
```

> <font color='green'>**Result**</font> Trip **OL0113** (row index **113**) misses by **2.09** minutes—likely the planted outlier from data design.

<p align="center"><img src="images/05_mae_by_distance_bucket.png" alt="Bar chart of mean absolute error by distance bucket on test trips" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** Where should you compute test MAE for Nisha’s ETA line?

**Options:**
- A) On train rows immediately after `fit`
- B) On rows that were held out before fitting
- C) On made-up distances only
- D) On the CSV header names

**Correct Answer:** B

**Explanation:**
- **A)** Train errors look artificially small.
- **B)** Held-out trips mimic tomorrow’s rides.
- **C)** Made-up distance lists are optional; the session scores real test labels.
- **D)** Headers are not numeric targets.

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

Nisha replaces Arun’s **3.8** min/km sticky rule with a sklearn line fit on **72** train trips, translates slope and intercept for riders, and proves test MAE stays near **0.7** minutes.

> <font color='purple'>**1. Does correlation on train still justify a line after the gradient master class?**</font>

**Yes**—correlation **0.988** on train means distance and extra ETA move together, so $\hat{y} = b_0 + b_1 x$ is the right first model.

> <font color='purple'>**2. Do train-only and all-row fits change the slope enough to matter?**</font>

```python
import pandas as pd
from sklearn.linear_model import LinearRegression
df = pd.read_csv("data/cab_eta_extra_minutes.csv")
tr = df.iloc[:72]
m = LinearRegression().fit(tr[["distance_km"]], tr["extra_eta_min"])
mall = LinearRegression().fit(df[["distance_km"]], df["extra_eta_min"])
print(round(m.coef_[0], 4), round(mall.coef_[0], 4))
```

**Output**

```
2.4999 2.4958
```

#### <font color='#c2410c'>Code Explanation</font>

- **Topic 2** train slope **2.4999** differs slightly from the leaky all-row slope **2.4958**—poll answer is **train only**.

### <font color='green'>Outcome</font>

| | Arun hand rule **3.8** min/km, zero intercept | Train-fit `LinearRegression` |
|:--|:-:|:-:|
| Test MAE (minutes) | **7.811** | **0.715** |
| Rider story | One sticky multiplier | **2.5** min/km + **0.16** base minutes |
| Split respected | No | **72** train / **48** test |

> <font color='green'>**Therefore,**</font> one feature and one numeric target become a defendable ETA line when you fit on train rows only, read slope and intercept in minutes, and inspect test errors before riders see the banner.

> <font color="red">**🎯 Instructor Note**</font> Poll answer: **train only**. Next session adds more features on a different desk export—keep today’s one-feature story clean.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Explain how a line models the relationship between one feature and a target | Correlation **0.988** and $\hat{y} = b_0 + b_1 x$ link **distance_km** to **extra_eta_min**. |
| Fit a simple linear regression with scikit-learn | `LinearRegression().fit` on **72** train rows yields slope **2.4999** and intercept **0.157**. |
| Interpret slope and intercept in business terms | Quote **2.5** min/km plus **0.16** base minutes instead of a zero-intercept **3.8** rule. |
| Predict on new data and inspect the errors | Test MAE **0.715** and worst miss **2.09** min on trip **OL0113** gate the rollout. |
| **Practical value** | Campus shuttle support can publish honest extra-wait minutes before the evening queue. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.