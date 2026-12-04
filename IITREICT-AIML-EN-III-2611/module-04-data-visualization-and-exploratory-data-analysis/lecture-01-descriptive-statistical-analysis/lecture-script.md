# <font color='#1d4ed8'>Lecture Script: Descriptive Statistical Analysis</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Centre of the table | Summarise a dataset with measures of central tendency: mean, median, and mode | 30 |
| 2 | Spread in minutes | Measure spread with range, variance, standard deviation, and IQR | 32 |
| 3 | Shape and fences | Read a distribution: skew, outliers, and what they mean for analysis | 28 |
| 4 | Link columns and pick one number | Measure how two numeric columns move together with correlation, and read its value from -1 to 1<br>Choose the right summary statistic for a business question | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 2 on variance and IQR steps; Topic 4 contrasts correlation strength for distance versus basket value.

---
## <font color='blue'>Scenario</font>

**The risk:** A **Swiggy-style** campus food desk must post one delivery promise on the app tile before the evening rain alert. The ops lead has **120** invented rows in `data/campus_delivery_stats.csv`: zone, delivery minutes, trip distance, basket value, and a rain flag. One wrong centre number makes riders look late when most orders were fine.

> <font color="red">**🎯 Instructor Note**</font> Swiggy is only the setting; do not claim it uses this data. **Google Colab** with `data/campus_delivery_stats.csv` uploaded. Fixed run date **4 December 2026**.

---

## <font color='blue'>Problem Statement</font>

Intern Rohan emailed "Average delivery **30** minutes" after a quick `describe()` on the full table. Ten long trips sat above the usual fence, rain pushed medians up, and partners scolded riders for missing a mean that most students never saw. Rohan had grouped zones last week but never checked whether mean or median matched the story.

> <font color='purple'>**Which summary numbers describe typical delivery time, how wide times spread, whether the tail is skewed, how distance links to minutes, and which single statistic belongs on the promise tile?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "For delivery minutes with a few very slow orders, is the mean **above**, **below**, or **equal to** the median?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab**, **pandas** on a cleaned **`data/campus_delivery_stats.csv`** (**120** rows). Last session you grouped and merged tables; in the loading session you met **`describe()`**—today you read every number that table hides.

| Term | Plain meaning | Formula |
|:--|:--|:--|
| Mean | Sum divided by how many values | $\bar{x} = \dfrac{1}{n}\sum x_i$ |
| Median | Middle value after sorting | middle of sorted $x$ |
| Mode | Most frequent value | most common $x$ |
| Range | Largest minus smallest | $\max(x) - \min(x)$ |
| Variance | Average squared distance from the mean (sample) | $s^2 = \dfrac{\sum (x_i - \bar{x})^2}{n - 1}$ |
| Standard deviation | Square root of variance, same unit as data | $s = \sqrt{s^2}$ |
| IQR | Spread of the middle half | $\mathrm{IQR} = Q_3 - Q_1$ |
| Correlation $r$ | How two numeric columns move together, from $-1$ to $1$ | pandas `.corr()` |

> <font color="red">**🎯 Instructor Note**</font> Pandas `.std()` and `.var()` use $n-1$ here because the **120** orders are a sample of campus trips.

---

## <font color='blue'>How: Walking Through the Evening Promise Tile</font>

```mermaid
flowchart LR
    A["Topic 1<br>Mean, median, mode"] --> B["Topic 2<br>Range to IQR"]
    B --> C["Topic 3<br>Skew and outliers"]
    C --> D["Topic 4<br>Correlation and choice"]
    D --> E["Closing<br>28 min promise"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Centre of the Table</font> `30 min`

> <font color='purple'>**After groupby last session, what three centre measures can you report on delivery_minutes without plotting yet?**</font>

### <font color='green'>Example: load and three centres</font>

> <font color='purple'>**How many orders, and what are the mean, median, and mode of delivery minutes?**</font>

$$\boxed{\bar{x} = \dfrac{1}{n}\sum x_i}$$

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **120** rows; mean above median because slow orders pull the mean up.

```python
import pandas as pd
df = pd.read_csv("data/campus_delivery_stats.csv")
m = df["delivery_minutes"]
print(len(df), round(m.mean(), 2), m.median(), m.mode()[0])
```

**Output**

```
120 30.35 28.0 28
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** `read_csv` loads the invented campus sheet you cleaned in earlier weeks.
- **Line 3** `m` is one numeric column to summarise.
- **Line 4** `mean`, `median`, and `mode` answer three different "typical" questions.

> <font color='green'>**Result**</font> Mean **30.35** minutes sits above median **28.0**; mode **28** matches the median bucket.

<p align="center"><img src="images/01_delivery_minutes_hist.png" alt="Histogram of 120 delivery minutes with dashed median at 28 and dotted mean at 30.35" width="900"></p>

### <font color='green'>Extending it: read describe()</font>

> <font color='purple'>**What five-number story does pandas print for delivery_minutes?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Tie `50%` to the median from the previous cell.

```python
print(df["delivery_minutes"].describe())
```

**Output**

```
count    120.000000
mean      30.350000
std       11.214224
min       14.000000
25%       23.000000
50%       28.000000
75%       34.250000
max       67.000000
```

> <font color='green'>**Result**</font> Half of orders finish by **28** minutes (`50%`); the middle half spans **23** to **34.25** minutes.

### <font color='green'>Extending it: mode on basket value</font>

> <font color='purple'>**Which basket size appears most often?**</font>

```python
print(int(df["basket_rupees"].mode()[0]))
print(df["basket_rupees"].value_counts().head(3).to_string())
```

**Output**

```
199
basket_rupees
199    23
149    22
449    15
```

> <font color='green'>**Result**</font> Mode basket is **199** rupees—the most common cart size on this sheet.

<p align="center"><img src="images/05_basket_counts.png" alt="Bar chart of basket rupee value counts with tallest bar at 199 rupees" width="900"></p>

### <font color='purple'>Quiz 1</font>

**Question:** Mean is **30.35** and median is **28.0** on delivery minutes. Which centre is safer for a "typical trip" promise when a few orders are very slow?

**Options:**
- A) Mean, because it uses every minute value
- B) Median, because extreme slow trips barely move it
- C) Mode, because it is always near the maximum
- D) Range, because it is the difference of min and max

**Correct Answer:** B

**Explanation:**
- **A)** The mean is pulled up by slow trips here.
- **B)** The median marks the middle order and ignores how far the tail stretches.
- **C)** Mode is the most frequent value, not tied to the maximum.
- **D)** Range measures spread, not a typical value.

---

## <font color='blue'>Topic 2: Spread in Minutes</font> `32 min`

> <font color='purple'>**The promise tile needs a width, not just a centre. How far apart are the fastest and slowest trips, and how noisy is the whole column?**</font>

### <font color='green'>Example: range</font>

> <font color='purple'>**What are the min, max, and range of delivery minutes?**</font>

$$\boxed{\text{range} = \max(x) - \min(x)}$$

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect range **53** minutes between **14** and **67**.

```python
print(int(m.min()), int(m.max()), int(m.max() - m.min()))
```

**Output**

```
14 67 53
```

> <font color='green'>**Result**</font> Times span **53** minutes from the quickest **14** to the slowest **67**.

### <font color='green'>Extending it: variance and standard deviation</font>

> <font color='purple'>**What are the sample variance and standard deviation in minute units?**</font>

$$\boxed{s = \sqrt{\dfrac{\sum (x_i - \bar{x})^2}{n - 1}}}$$

```python
print(round(m.var(ddof=1), 2), round(m.std(ddof=1), 2))
```

**Output**

```
125.76 11.21
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** `ddof=1` matches the sample variance formula with $n-1$ in the denominator.
- **Line 1** Standard deviation **11.21** is in the same unit as minutes.

> <font color='green'>**Result**</font> Typical trips sit about **11** minutes away from the mean in either direction.

### <font color='green'>Extending it: quartiles and IQR</font>

> <font color='purple'>**What are $Q_1$, $Q_3$, and the IQR?**</font>

$$\boxed{\mathrm{IQR} = Q_3 - Q_1}$$

```python
q1, q3 = m.quantile(0.25), m.quantile(0.75)
print(q1, q3, round(q3 - q1, 2))
```

**Output**

```
23.0 34.25 11.25
```

> <font color='green'>**Result**</font> The middle half of trips lies in an **11.25** minute band between **23** and **34.25** minutes.

<p align="center"><img src="images/03_delivery_boxplot.png" alt="Boxplot of delivery minutes showing median near 28 and whiskers to 67" width="900"></p>

### <font color='purple'>Quiz 2</font>

**Question:** $Q_1 = 23$ and $Q_3 = 34.25$. What is the IQR?

**Options:**
- A) **11.25** minutes
- B) **57.25** minutes
- C) **30.35** minutes
- D) **11.21** minutes

**Correct Answer:** A

**Explanation:**
- **A)** $34.25 - 23 = 11.25$.
- **B)** That adds the quartiles instead of subtracting.
- **C)** **30.35** is the mean, not a quartile gap.
- **D)** **11.21** is the standard deviation, not the IQR.

---

## <font color='blue'>Topic 3: Shape and Fences</font> `28 min`

> <font color='purple'>**When mean and median disagree, what does that say about the tail—and which rows fall outside the usual band?**</font>

### <font color='green'>Example: skew from mean minus median</font>

> <font color='purple'>**Is the mean above or below the median, and by how much?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Positive gap ⇒ right-skewed tail toward slow trips.

```python
print(round(m.mean(), 2), m.median(), round(m.mean() - m.median(), 2))
```

**Output**

```
30.35 28.0 2.35
```

> <font color='green'>**Result**</font> Mean is **2.35** minutes above median—a right-skewed tail of slower deliveries.

### <font color='green'>Extending it: IQR fences and outlier count</font>

> <font color='purple'>**Using $1.5 \times \mathrm{IQR}$ fences, how many orders look unusually slow?**</font>

```python
q1, q3 = m.quantile(0.25), m.quantile(0.75)
iqr = q3 - q1
lo, hi = q1 - 1.5 * iqr, q3 + 1.5 * iqr
out = df[(m < lo) | (m > hi)]
print(round(lo, 2), round(hi, 2), len(out))
```

**Output**

```
6.12 51.12 10
```

> <font color='green'>**Result**</font> Ten orders exceed **51.12** minutes—unusually slow relative to the middle half.

### <font color='green'>Extending it: what outliers do to the mean</font>

> <font color='purple'>**If you cap analysis at the upper fence for reporting, how much does the mean move?**</font>

```python
trim = df[m <= hi]
print(round(trim["delivery_minutes"].mean(), 2), trim["delivery_minutes"].median())
```

**Output**

```
27.58 28.0
```

#### <font color='#c2410c'>Logic Explanation</font>

- **Slow tail** Ten long trips pulled the mean to **30.35** while the median stayed **28.0**.
- **After cap** Removing trips above the fence drops the mean to **27.58**, almost matching the median.

> <font color='green'>**Result**</font> Outliers changed the mean by about **2.8** minutes but barely moved the median—so the promise tile should not use the raw mean.

<p align="center"><img src="images/02_zone_mean_median.png" alt="Bar chart of mean and median delivery minutes for North East South West zones" width="900"></p>

### <font color='purple'>Quiz 3</font>

**Question:** Upper fence is **51.12** minutes. A trip of **64** minutes is:

**Options:**
- A) Below the lower fence
- B) Inside the middle half only
- C) Above the upper fence, so treated as unusually slow
- D) Impossible because max is **67**

**Correct Answer:** C

**Explanation:**
- **A)** **64** is far above the lower fence **6.12**.
- **B)** The middle half ends near **34.25** at $Q_3$.
- **C)** **64** exceeds **51.12**, so it is flagged as an outlier on this rule.
- **D)** **67** is the max; **64** is still a valid high outlier.

---

## <font color='blue'>Topic 4: Link Columns and Pick One Number</font> `20 min`

> <font color='purple'>**Does distance explain minutes, and should basket value matter when you pick a headline statistic?**</font>

### <font color='green'>Example: correlation between two numeric columns</font>

> <font color='purple'>**What is $r$ between distance_km and delivery_minutes, and between basket_rupees and delivery_minutes?**</font>

$$\boxed{-1 \leq r \leq 1}$$

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect positive **0.327** for distance and weak **0.10** for basket.

```python
print(round(df["delivery_minutes"].corr(df["distance_km"]), 3))
print(round(df["delivery_minutes"].corr(df["basket_rupees"]), 3))
```

**Output**

```
0.327
0.1
```

> <font color='green'>**Result**</font> Longer trips link modestly to longer times ($r \approx 0.33$); basket size barely moves with minutes ($r \approx 0.10$).

<p align="center"><img src="images/04_distance_vs_minutes.png" alt="Scatter of distance km versus delivery minutes showing upward cloud with correlation near 0.33" width="900"></p>

### <font color='green'>Extending it: choose the statistic for two business questions</font>

> <font color='purple'>**For a rain alert, do you quote mean or median minutes? What about a distance SLA slide?**</font>

```python
med = df.groupby("rain_flag")["delivery_minutes"].median()
print(float(med[0]), float(med[1]))
print(round(df["distance_km"].corr(df["delivery_minutes"]), 2))
```

**Output**

```
26.0 33.0
0.33
```

#### <font color='#c2410c'>Logic Explanation</font>

- **Rain promise** Median minutes rise from **26** (dry) to **33** (rain)—compare medians, not basket mode.
- **Distance SLA** Correlation **0.33** supports a distance chart next session; it does not replace the median promise.

> <font color='green'>**Result**</font> Pick **median** minutes for the public promise; use **correlation** only to explain why farther zones need more rider time.

<p align="center"><img src="images/06_rain_median.png" alt="Bar chart of median delivery minutes 26 dry versus 33 rain" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** $r = 0.10$ between basket_rupees and delivery_minutes. What is the best read?

**Options:**
- A) Large baskets always take **67** minutes
- B) Basket size and time move together almost perfectly
- C) Negative link: bigger baskets are always faster
- D) Very weak linear link; basket is a poor predictor of minutes

**Correct Answer:** D

**Explanation:**
- **A)** Max minutes is unrelated to a correlation of **0.10**.
- **B)** Perfect link would be near $r = 1$.
- **C)** $r$ is positive, not negative.
- **D)** $|r|$ close to zero means little linear co-movement.

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

Rohan posts **"Most campus trips finish by 28 minutes; plan 33 in rain"** using median and grouped medians, not the raw mean **30.35**.

> <font color="red">**🎯 Instructor Note**</font> Poll answer: mean is **above** median when slow outliers pull the tail right.

> <font color='purple'>**What numbers back the new promise tile?**</font>

```python
print(m.median(), round(m.mean(), 2), round(m.std(), 2))
print(len(df[(m > hi)]))
```

**Output**

```
28.0 30.35 11.21
10
```

> <font color='green'>**Therefore,**</font> Summarise with median and IQR for the promise, use $r$ to judge whether distance belongs in the story, and keep the mean for internal noise checks only.

### <font color='green'>Outcome</font>

| | Rohan's first email | After this lecture |
|:--|:-:|:-:|
| Headline | Mean **30.35** (pulled by **10** slow outliers) | Median **28** (dry **26**, rain **33**) |
| Partner read | Riders "miss average" | Typical student sees an honest minute band |

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Summarise a dataset with measures of central tendency: mean, median, and mode | Mean **30.35**, median **28**, mode **28** on minutes; basket mode **199**. |
| Measure spread with range, variance, standard deviation, and IQR | Range **53**; $s$ **11.21**; IQR **11.25**. |
| Read a distribution: skew, outliers, and what they mean for analysis | Mean above median by **2.35**; **10** trips above the **51.12** fence. |
| Measure how two numeric columns move together with correlation, and read its value from -1 to 1 | Distance $r \approx 0.33$; basket $r \approx 0.10$. |
| Choose the right summary statistic for a business question | Public promise uses medians; correlation guides distance slides, not the headline. |
| **Practical value** | Ops desks stop over-punishing riders when one honest centre statistic matches the data shape. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.