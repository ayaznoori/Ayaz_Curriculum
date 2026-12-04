# <font color='#1d4ed8'>Lecture Script: Time Series Basics and Exponential Smoothing</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Name parts and splits | Describe a time series as trend, seasonality, cycle and noise components<br>Explain why time series data breaks the independence assumption behind a random train/test split | 32 |
| 2 | Decompose the curve | Apply seasonal decomposition to separate trend, seasonality and residuals<br>Select additive or multiplicative decomposition, justifying by whether seasonal swing grows with level | 30 |
| 3 | Smooth level and trend | Forecast a series with no trend or seasonality using simple exponential smoothing and state the smoothing level used<br>Configure Holt's double exponential smoothing to forecast a series with a trend | 32 |
| 4 | Add weekly season | Configure Holt-Winters triple exponential smoothing with a seasonal period to forecast a seasonal series | 16 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 1 on why shuffled rows break; Topic 4 on Holt-Winters weekly period.

---
## <font color='blue'>Scenario</font>

**Story:** An **IRCTC-style** express booking desk watches daily ticket counts for the Delhi–Chennai route.

- **120** invented daily rows in `data/irctc_daily_bookings.csv`
- Planner Ravi must staff counters for the next week without recycling random test rows

> <font color="red">**🎯 Instructor Note**</font> IRCTC is framing only; booking counts are invented for teaching. **Google Colab** with **statsmodels** and uploaded `data/`. Treat **today** as **4 December 2026**.

---

## <font color='blue'>Problem Statement</font>

Ravi shuffled all 120 booking days before training a forecast. Validation looked brilliant, but Monday counters were short because Friday peaks leaked into training.

> <font color='purple'>**How do trend, season, noise, honest time splits, decomposition, and exponential smoothing forecasts staff next week?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Should ticket rows be split with a random shuffle? Options: **yes**, **no time order**, **only if rows are independent**." Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

Runs in **Google Colab** with **pandas**, **NumPy**, and **statsmodels** `seasonal_decompose`, `SimpleExpSmoothing`, `Holt`, and `ExponentialSmoothing`. You already group and plot Seller A rows with pandas; today the index is calendar order.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | Series parts, train/test order | Name components; keep future days out of train |
| 2 | seasonal_decompose | Split trend, seasonal, residual |
| 3 | SimpleExpSmoothing, Holt | Level-only and trend forecasts |
| 4 | Holt-Winters | Weekly seasonal period equals seven |

---
## <font color='blue'>How: Walking Through the Booking Counter</font>

```mermaid
flowchart LR
    A["Topic 1<br>Parts and splits"] --> B["Topic 2<br>Decompose"]
    B --> C["Topic 3<br>Level and trend"]
    C --> D["Topic 4<br>Weekly season"]
    D --> E["Closing<br>Ready rows"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Parts and Time-Ordered Splits</font> `32 min`

> <font color='purple'>**What four pieces hide inside one booking line chart?**</font>

### <font color='green'>Example: four components</font>

> <font color='purple'>**What three labels print?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect three words: slow climb, weekly bump, daily wobble.

```python
import pandas as pd
bookings = pd.Series([228, 241, 252, 246, 238, 231, 255])
parts = {"trend": "slow climb", "season": "weekly bump", "noise": "daily wobble"}
print(parts["trend"], parts["season"], parts["noise"])
```

**Output**

```
slow climb weekly bump daily wobble
```

#### <font color='#c2410c'>Code Explanation</font>

- Dictionary holds plain-English part names.

<p align="center"><img src="images/01_booking_week_line.png" alt="Bar chart of first-week daily booking counts on the IRCTC-style route" width="900"></p>
> <font color='green'>**Result**</font> Trend, season, and noise are named before any model fit.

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

> <font color='green'>**Result**</font> A random permutation mixes future days into training.

### <font color='purple'>Quiz 1</font>

**Question:** Why avoid a shuffled train/test split on daily bookings?

**Options:**
- A) Rows are independent
- B) Future days leak into training
- C) Charts cannot plot dates
- D) Holt needs categorical data

**Correct Answer:** B

**Explanation:**
- **A)** Independence is false for ordered days.
- **B)** Shuffling lets the model see future peaks early.
- **C)** Dates still plot.
- **D)** Holt uses numeric series.
## <font color='blue'>Topic 2: Decompose Trend and Season</font> `30 min`

> <font color='purple'>**Does the weekly bump grow when bookings rise?**</font>

### <font color='green'>Example: additive decomposition</font>

> <font color='purple'>**What trend value prints at the tail?**</font>

```python
import numpy as np
import pandas as pd
from statsmodels.tsa.seasonal import seasonal_decompose
rng = pd.date_range("2025-01-01", periods=96, freq="D")
y = pd.Series(210 + np.arange(96) + 10*np.sin(2*np.pi*np.arange(96)/7), index=rng)
dec = seasonal_decompose(y, model="additive", period=7)
print("trend_tail", round(float(dec.trend.dropna().iloc[-1]), 1))
```

**Output**

```
trend_tail 302.0
```

#### <font color='#c2410c'>Code Explanation</font>

- `seasonal_decompose` with period seven on ninety-six days.

> <font color='green'>**Result**</font> Trend tail prints near two hundred.

### <font color='green'>Extending it: pick additive vs multiplicative</font>

> <font color='purple'>**When does a fixed rupee swing mean additive?**</font>

```python
level = 200
swing = 15
print("additive_span", swing)
print("multiplicative_ratio", round((level+swing)/level, 3))
```

**Output**

```
additive_span 15
multiplicative_ratio 1.075
```

> <font color='green'>**Result**</font> Additive keeps a steady swing; multiplicative scales with level.

### <font color='purple'>Quiz 2</font>

**Question:** When is additive decomposition a safer pick?

**Options:**
- A) Seasonal swing scales with level
- B) Seasonal swing stays near fixed size
- C) Series has no noise
- D) Series has no trend

**Correct Answer:** B

**Explanation:**
- **A)** Multiplicative fits growing swings.
- **B)** Fixed swing suggests additive.
- **C)** Noise exists in real desks.
- **D)** Trend can coexist.
## <font color='blue'>Topic 3: Smooth Level and Trend</font> `32 min`

> <font color='purple'>**What happens when only level matters?**</font>

### <font color='green'>Example: simple exponential smoothing</font>

> <font color='purple'>**Which smoothing level was set?**</font>

```python
from statsmodels.tsa.holtwinters import SimpleExpSmoothing
train = [220, 225, 230, 228, 235]
fit = SimpleExpSmoothing(train, initialization_method="estimated").fit(smoothing_level=0.35, optimized=False)
print("alpha", round(fit.params["smoothing_level"], 2))
```

**Output**

```
alpha 0.35
```

#### <font color='#c2410c'>Code Explanation</font>

- `smoothing_level=0.35` is stated in the fit call.

> <font color='green'>**Result**</font> Alpha 0.35 is returned.

### <font color='green'>Extending it: Holt trend forecast</font>

> <font color='purple'>**What is the next one-step forecast?**</font>

```python
from statsmodels.tsa.holtwinters import Holt
train = [220, 225, 230, 235, 240, 245]
model = Holt(train, initialization_method="estimated").fit(smoothing_level=0.4, smoothing_trend=0.15, optimized=False)
fc = model.forecast(1)
print("next", round(float(fc[0]), 1))
```

**Output**

```
next 249.1
```

> <font color='green'>**Result**</font> Holt adds a trend state to the level.

### <font color='purple'>Quiz 3</font>

**Question:** Which method adds a trend state?

**Options:**
- A) SimpleExpSmoothing
- B) Holt
- C) seasonal_decompose only
- D) A bar chart

**Correct Answer:** B

**Explanation:**
- **A)** Simple ES is level-only.
- **B)** Holt tracks level and trend.
- **C)** Decomposition is not a forecast.
- **D)** Charts visualize only.
## <font color='blue'>Topic 4: Holt-Winters Weekly Season</font> `16 min`

> <font color='purple'>**How do you pass seasonal period seven?**</font>

### <font color='green'>Example: triple smoothing</font>

> <font color='purple'>**What mean forecast prints for seven days?**</font>

```python
from statsmodels.tsa.holtwinters import ExponentialSmoothing
train = [220, 228, 235, 230, 240, 238, 245][:7]*12
fit = ExponentialSmoothing(train, trend="add", seasonal="add", seasonal_periods=7, initialization_method="estimated").fit()
print("week_ahead", round(float(fit.forecast(7).mean()), 1))
```

**Output**

```
week_ahead 233.7
```

#### <font color='#c2410c'>Code Explanation</font>

- `seasonal_periods=7` matches the weekly bump.

> <font color='green'>**Result**</font> Week-ahead mean prints near two hundred.

### <font color='purple'>Quiz 4</font>

**Question:** Which argument sets weekly season length?

**Options:**
- A) seasonal_periods=7
- B) smoothing_level=7
- C) period=30
- D) trend='mul' only

**Correct Answer:** A

**Explanation:**
- **A)** Seven days encodes a week.
- **B)** Smoothing level is not length.
- **C)** Thirty would be monthly.
- **D)** Trend mode is separate.
## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did Ravi need time-ordered splits and explicit smoothing choices?**</font>

Yes: Topic 1 rejected shuffled rows, Topic 2 decomposed weekly season, Topic 3 set alpha on simple and Holt fits, and Topic 4 used Holt-Winters with period seven.

> <font color="red">**🎯 Instructor Note**</font> Poll answer: **no time order** — keep future days out of training.

```python
print("split", "time_order", "forecasts", 3)
```

**Output**

```
split time_order forecasts 3
```

#### <font color='#c2410c'>Code Explanation</font>

- Closing line counts the three forecast stages.

### <font color='green'>Outcome</font>

| Step | Risk | Fix |
|:--|:--|:--|
| Shuffle split | Leakage | Hold out last days |
| No season | Under-staff weekends | Holt-Winters |
| Hidden alpha | Untraceable forecast | Print smoothing_level |

> <font color='green'>**Therefore,**</font> Staff counters with time-ordered validation, decomposition checks, and named smoothing parameters before Monday.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Describe a time series as trend, seasonality, cycle and noise components | Trend, season, cycle, noise named on the booking curve. |
| Explain why time series data breaks the independence assumption behind a random train/test split | Shuffled splits break independence on ordered days. |
| Apply seasonal decomposition to separate trend, seasonality and residuals | Decompose separates trend, seasonal, residual. |
| Select additive or multiplicative decomposition, justifying by whether seasonal swing grows with level | Additive fits a steady seasonal swing. |
| Forecast a series with no trend or seasonality using simple exponential smoothing and state the smoothing level used | Simple ES states smoothing_level alpha. |
| Configure Holt's double exponential smoothing to forecast a series with a trend | Holt adds trend to level for one-step forecasts. |
| Configure Holt-Winters triple exponential smoothing with a seasonal period to forecast a seasonal series | Holt-Winters sets seasonal_periods to seven for weekly peaks. |
| **Practical value** | Counter planners can mirror the same ordered split before trusting a chart. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
