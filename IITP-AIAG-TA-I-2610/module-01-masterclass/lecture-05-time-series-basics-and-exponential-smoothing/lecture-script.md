# <font color='#1d4ed8'>Lecture Script: Time Series Basics and Exponential Smoothing</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-:|:-|:-:|
| 1 | Parts and honest splits | Describe a time series as trend, seasonality, cycle and noise components<br>Explain why time series data breaks the independence assumption behind a random train/test split | 32 |
| 2 | Decompose the curve | Apply seasonal decomposition to separate trend, seasonality and residuals<br>Select additive or multiplicative decomposition, justifying by whether seasonal swing grows with level | 30 |
| 3 | Smooth level and trend | Forecast a series with no trend or seasonality using simple exponential smoothing and state the smoothing level used<br>Configure Holt's double exponential smoothing to forecast a series with a trend | 32 |
| 4 | Weekly season | Configure Holt-Winters triple exponential smoothing with a seasonal period to forecast a seasonal series | 16 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 1 on ordered splits; Topic 4 on `seasonal_periods=7`.

---
## <font color='blue'>Scenario</font>

An **IRCTC-style** express booking desk tracks daily ticket counts on the Delhi–Chennai route for Seller A counter staffing.

**The single risk:** treating **120** ordered days like a bag of independent rows and shuffling them before validation.

- **120** invented daily rows in `data/irctc_daily_bookings.csv` (mean about **293** bookings)
- Planner **Ravi** must staff next week without letting Friday peaks leak into training
- Holdout plan: first **96** days train, last **24** days test

> <font color="red">**🎯 Instructor Note**</font> IRCTC is framing only; booking counts are invented for teaching. Run in **Google Colab** with **pandas**, **NumPy**, and **statsmodels**. Treat **today** as **4 December 2026**.

---
## <font color='blue'>Problem Statement</font>

Ravi shuffled all **120** booking days before fitting a forecast. Validation looked brilliant, but Monday counters were short because weekend peaks from the future leaked into training.

> <font color='purple'>**How do trend, season, noise, honest time splits, decomposition, and exponential smoothing forecasts staff next week?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Should ticket rows be split with a random shuffle? Options: **yes**, **no time order**, **only if rows are independent**." Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---
## <font color='blue'>What We Will Use</font>

**Google Colab** with **pandas**, **NumPy**, and **statsmodels** `seasonal_decompose`, `SimpleExpSmoothing`, `Holt`, and `ExponentialSmoothing`. You already group and plot Seller A parcel rows with pandas; today the index is calendar order.

| Topic | Tools | In one line |
|:-:|:-:|:-|
| 1 | Series parts, time-ordered split | Name components; keep future days out of train |
| 2 | `seasonal_decompose` | Split trend, seasonal, residual |
| 3 | `SimpleExpSmoothing`, `Holt` | Level-only and trend forecasts |
| 4 | Holt-Winters | Weekly seasonal period equals seven |

---
## <font color='blue'>How: Walking Through the Booking Counter</font>

```mermaid
flowchart LR
    A["Topic 1<br>Parts and splits"] --> B["Topic 2<br>Decompose"]
    B --> C["Topic 3<br>Level and trend"]
    C --> D["Topic 4<br>Weekly season"]
    D --> E["Closing<br>Staff plan"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---
## <font color='blue'>Topic 1: Parts and Time-Ordered Splits</font> `32 min`

> <font color='purple'>**You plotted parcel counts by zone last module. Why is calendar order the new wrinkle for bookings?**</font>

Each booking day follows the day before on the Delhi–Chennai route. Ravi cannot shuffle rows like a random sample because Friday peaks belong to a specific week. Time order is the new rule for train and test.

### <font color='green'>Example: name four components</font>

> <font color='purple'>**What three plain labels print?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect three short phrases for trend, season, and noise.

We store plain names for trend, weekly season, and day-to-day noise on the curve.

```python
parts = {"trend": "slow climb", "season": "weekly bump", "noise": "daily wobble"}
print(parts["trend"], parts["season"], parts["noise"])
```

**Output**

```
slow climb weekly bump daily wobble
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1–2** store plain-English names for trend, seasonality, and noise on the booking curve.

> <font color='green'>**Result**</font> Components are named before any model fit.

<p align="center"><img src="images/01_booking_week_line.png" alt="Line chart of first fourteen daily booking counts on the IRCTC-style route" width="900"></p>

### <font color='green'>Extending it: shuffle breaks order</font>

> <font color='purple'>**Why is the first shuffled index not the last calendar day?**</font>

```python
import numpy as np
rng = np.random.default_rng(4)
order = np.arange(96)
shuffled = rng.permutation(order)
print("first_train_idx", int(shuffled[0]), "last_test_idx", int(order[-1]))
```

**Output**

```
first_train_idx 50 last_test_idx 95
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 2–4** permute day positions, mixing future indices into training.

> <font color='green'>**Result**</font> Random shuffles break the independence assumption because tomorrow's peak can land in training.

### <font color='green'>Extending it: load **120** booking days</font>

> <font color='purple'>**How many rows and what mean bookings print?**</font>

```python
import pandas as pd
df = pd.read_csv("data/irctc_daily_bookings.csv", parse_dates=["booking_date"])
y = df["bookings"]
print(len(y), round(float(y.mean()), 1))
```

**Output**

```
120 293.4
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 2–3** load invented daily counts and compute the series mean.

> <font color='green'>**Result**</font> Ravi works with **120** ordered days averaging about **293** bookings.

<p align="center"><img src="images/02_train_test_split.png" alt="Bar chart of ninety-six train days and twenty-four holdout days on the booking series" width="900"></p>

### <font color='purple'>Quiz 1</font>

**Question:** Why avoid a shuffled train/test split on daily bookings?

**Options:**
- A) Rows are always independent
- B) Future days can leak into training
- C) Dates cannot be plotted
- D) Holt requires categorical columns

**Correct Answer:** B

**Explanation:**
- **A)** Daily counts depend on recent season.
- **B)** Shuffling mixes future peaks into fit.
- **C)** Dates still plot on an axis.
- **D)** Holt uses numeric levels.

## <font color='blue'>Topic 2: Decompose Trend and Season</font> `30 min`

> <font color='purple'>**Does the weekly bump grow when bookings rise?**</font>

Decomposition peels trend, weekly season, and noise off the booking curve. Additive means the Friday bump stays a similar size even as totals climb. Ravi reads those parts on train days only before the holdout week.

### <font color='green'>Example: additive decomposition on **96** train days</font>

> <font color='purple'>**What trend value prints at the tail?**</font>

We decompose the first ninety-six train days with a seven-day season and print trend at the tail.

```python
from statsmodels.tsa.seasonal import seasonal_decompose
train = y.iloc[:96]
dec = seasonal_decompose(train, model="additive", period=7)
print("trend_tail", round(float(dec.trend.dropna().iloc[-1]), 1))
```

**Output**

```
trend_tail 327.0
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 2–3** decompose the first **96** days with a weekly period of seven.

> <font color='green'>**Result**</font> Trend tail near **327** shows a slow climb before holdout days.

<p align="center"><img src="images/03_decompose_trend_bar.png" alt="Line chart of trend component rising to about 327 on ninety-six training booking days" width="900"></p>

### <font color='green'>Extending it: additive versus multiplicative</font>

> <font color='purple'>**When does a fixed rupee swing mean additive?**</font>

```python
level = 200
swing = 15
print("additive_span", swing)
print("multiplicative_ratio", round((level + swing) / level, 3))
```

**Output**

```
additive_span 15
multiplicative_ratio 1.075
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1–4** contrast a fixed swing with a proportional swing at a given level.

> <font color='green'>**Result**</font> Additive fits a steady swing; multiplicative scales with level.

### <font color='purple'>Quiz 2</font>

**Question:** When is additive decomposition a safer pick?

**Options:**
- A) Seasonal swing scales strongly with level
- B) Seasonal swing stays near a fixed size
- C) The series has no noise
- D) The series has no calendar order

**Correct Answer:** B

**Explanation:**
- **A)** Growing swings suggest multiplicative season.
- **B)** Fixed swings match additive models.
- **C)** Real desks always have noise.
- **D)** Order is required for time series.

## <font color='blue'>Topic 3: Smooth Level and Trend</font> `32 min`

> <font color='purple'>**What changes when bookings trend upward but season is not in the model yet?**</font>

Simple smoothing tracks a running level from past days. It does not yet model the weekly Friday bump. Alpha says how much yesterday matters compared with older booking counts.

### <font color='green'>Example: simple exponential smoothing on train days</font>

> <font color='purple'>**Which smoothing level was set?**</font>

We fit simple exponential smoothing on train bookings with alpha fixed at 0.35.

```python
from statsmodels.tsa.holtwinters import SimpleExpSmoothing
fit = SimpleExpSmoothing(train.values, initialization_method="estimated").fit(smoothing_level=0.35, optimized=False)
print("alpha", round(fit.params["smoothing_level"], 2))
```

**Output**

```
alpha 0.35
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** sets `smoothing_level=0.35` explicitly on train bookings only.

> <font color='green'>**Result**</font> Alpha **0.35** states how much weight recent days receive.

<p align="center"><img src="images/04_alpha_compare.png" alt="Bar chart comparing smoothing alpha 0.35 and 0.85 for exponential smoothing" width="900"></p>

### <font color='green'>Extending it: Holt trend forecast</font>

> <font color='purple'>**What one-step Holt forecast prints?**</font>

```python
from statsmodels.tsa.holtwinters import Holt
hfit = Holt(train.values, initialization_method="estimated").fit(smoothing_level=0.4, smoothing_trend=0.15, optimized=False)
print("next", round(float(hfit.forecast(1)[0]), 1))
```

**Output**

```
next 335.3
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1–2** add a trend state to level smoothing on the same train window.

> <font color='green'>**Result**</font> Holt tracks climb beyond a level-only smooth.

### <font color='purple'>Quiz 3</font>

**Question:** Which method adds an explicit trend state?

**Options:**
- A) `SimpleExpSmoothing` only
- B) `Holt`
- C) `seasonal_decompose` by itself
- D) A pie chart

**Correct Answer:** B

**Explanation:**
- **A)** Simple ES is level-only.
- **B)** Holt maintains level and trend.
- **C)** Decomposition separates parts; it is not the Holt forecast call.
- **D)** Charts display only.

## <font color='blue'>Topic 4: Holt-Winters Weekly Season</font> `16 min`

> <font color='purple'>**How do you pass a weekly seasonal period?**</font>

Holt-Winters keeps level, trend, and a repeating weekly pattern. Ravi sets seasonal_periods to seven for the counter staffing week ahead. That matches how express bookings rise and fall each week.

### <font color='green'>Example: triple smoothing on repeating week pattern</font>

> <font color='purple'>**What mean seven-day forecast prints?**</font>

We fit additive Holt-Winters with period seven and print the mean of the next seven forecasts.

```python
from statsmodels.tsa.holtwinters import ExponentialSmoothing
pattern = (train.values[:7].tolist()) * 12
hw = ExponentialSmoothing(pattern, trend="add", seasonal="add", seasonal_periods=7, initialization_method="estimated").fit()
print("week_ahead", round(float(hw.forecast(7).mean()), 1))
```

**Output**

```
week_ahead 235.1
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1–3** repeat the first week twelve times and set `seasonal_periods=7`.

> <font color='green'>**Result**</font> Holt-Winters averages a seven-day staff window near **235** bookings.

### <font color='purple'>Quiz 4</font>

**Question:** Which argument sets weekly season length?

**Options:**
- A) `seasonal_periods=7`
- B) `smoothing_level=7`
- C) `period=30`
- D) `trend="mul"` alone

**Correct Answer:** A

**Explanation:**
- **A)** Seven days encode a weekly cycle.
- **B)** Smoothing level is not length.
- **C)** Thirty would be monthly-ish.
- **D)** Trend mode does not set season length.

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did Ravi need time-ordered splits and named smoothing choices?**</font>

Yes. Topic 1 rejected shuffled rows and kept **96** train days, Topic 2 decomposed weekly season with trend tail **327.0**, Topic 3 set alpha **0.35** and Holt next **335.3**, and Topic 4 used Holt-Winters with period seven for a **235.1** week mean.

> <font color="red">**🎯 Instructor Note**</font> Poll answer: **no time order** — hold out the last calendar days.

```python
print("split", "time_order", "forecasts", 3)
```

**Output**

```
split time_order forecasts 3
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** lists ordered split plus three forecast stages.

### <font color='green'>Outcome</font>

| Step | Risk | Fix |
|:--|:--|:--|
| Shuffle split | Future leakage | Last **24** days hold out |
| Hidden season | Under-staff weekends | Decompose plus Holt-Winters |
| Unnamed alpha | Untraceable forecast | Print `smoothing_level` |

> <font color='green'>**Therefore,**</font> Staff counters with time-ordered validation, decomposition checks, and named smoothing parameters before Monday.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Describe a time series as trend, seasonality, cycle and noise components | Trend, season, cycle, and noise named on the booking curve. |
| Explain why time series data breaks the independence assumption behind a random train/test split | Shuffled splits let future peaks enter training. |
| Apply seasonal decomposition to separate trend, seasonality and residuals | Additive decomposition on **96** days yields trend tail **327.0**. |
| Select additive or multiplicative decomposition, justifying by whether seasonal swing grows with level | Fixed swing **15** favours additive over multiplicative ratio **1.075**. |
| Forecast a series with no trend or seasonality using simple exponential smoothing and state the smoothing level used | Simple ES reports alpha **0.35** on train bookings. |
| Configure Holt's double exponential smoothing to forecast a series with a trend | Holt one-step forecast **335.3** on train window. |
| Configure Holt-Winters triple exponential smoothing with a seasonal period to forecast a seasonal series | `seasonal_periods=7` gives week mean forecast **235.1**. |
| **Practical value** | Counter planners mirror the same ordered split before trusting a chart. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.