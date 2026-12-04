# <font color='#1d4ed8'>Lecture Script: Visualising Data II: Seaborn for Relationships and Categories</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Seaborn on the delivery sheet | Use Seaborn for relationship and category plots | 30 |
| 2 | Scatter and pair grids | Plot correlations with scatter and pair plots | 32 |
| 3 | Bars and counts | Compare categories with bar and count plots | 28 |
| 4 | Match chart to question | Choose a chart that fits the question | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 2 on reading $r$ beside scatter clouds; Topic 4 is decision-only—no new plot types.

---

## <font color='blue'>Scenario</font>

| | Matplotlib session on the same export | This Seaborn session |
|:--|:--|:--|
| **Desk** | **Zomato-style** campus partner analytics | Same **120** rows in `data/campus_delivery_stats.csv` |
| **Question** | "How wide is the minute histogram?" | "Do minutes track distance, basket size, or rain?" |
| **View** | One column at a time | Two columns or one category label at a time |

> <font color="red">**🎯 Instructor Note**</font> Zomato is only the setting; do not claim it uses this data. **Google Colab** with `data/campus_delivery_stats.csv` uploaded. Fixed run date **4 December 2026**. Install **seaborn** once per notebook: `!pip install seaborn`.

---

## <font color='blue'>Problem Statement</font>

Partner lead Naina rejected intern Vikram's slide: a single histogram of `delivery_minutes` with the caption "High basket orders slow riders." Last week you reported correlation on this sheet; yesterday you labelled histograms and boxplots with **matplotlib**. Vikram never drew distance against minutes or split rain days, so partners blamed cart size when trip length and weather mattered more.

> <font color='purple'>**Which Seaborn chart answers each partner question—two numeric columns together, every numeric pair at once, category averages, or plain counts—and how do you choose without clutter?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Correlation between `basket_rupees` and `delivery_minutes` here is near **0.1**. Will a scatter look like a tight diagonal or a wide cloud?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab**, **pandas**, **matplotlib**, and **seaborn** on **`data/campus_delivery_stats.csv`** (**120** rows). You already grouped zones with **pandas**; you read $r$ with `.corr()` in descriptive stats; last session you titled **matplotlib** histograms and boxplots on this file.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | `sns.set_theme`, `sns.scatterplot`, `hue` | Relationship view with optional rain split |
| 2 | `sns.scatterplot`, `sns.pairplot`, `.corr()` | Numeric pairs and a small grid |
| 3 | `sns.barplot`, `sns.countplot` | Category means and row counts |
| 4 | Question → chart map | Pick scatter, pair, bar, or count |

---

## <font color='blue'>How: Walking Through Partner Review Charts</font>

```mermaid
flowchart LR
    A["Topic 1<br>Seaborn scatter"] --> B["Topic 2<br>Pair grid"]
    B --> C["Topic 3<br>Bar and count"]
    C --> D["Topic 4<br>Chart choice"]
    D --> E["Closing<br>Rain-aware story"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Seaborn on the Delivery Sheet</font> `30 min`

> <font color='purple'>**After matplotlib histograms, what does Seaborn add when two columns must be read together?**</font>

### <font color='green'>Example: load and set theme</font>

> <font color='purple'>**How many orders and how many zones are in the file?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **120** rows and **4** zones (North, East, South, West).

```python
import pandas as pd
import seaborn as sns
df = pd.read_csv("data/campus_delivery_stats.csv")
sns.set_theme(style="whitegrid")
print(len(df), df["zone"].nunique())
```

**Output**

```
120 4
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** `seaborn` wraps matplotlib with opinionated defaults.
- **Line 3** reloads the same invented sheet from descriptive stats.
- **Line 4** `set_theme` sets grid and font defaults once per notebook.
- **Line 5** confirms row count and zone categories before plotting.

> <font color='green'>**Result**</font> **120** trips across **4** campus zones are ready for relationship plots.

### <font color='green'>Extending it: scatter with rain hue</font>

> <font color='purple'>**Does rain push median minutes above dry days on the same scatter?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Rain median should exceed dry median (**33.0** vs **26.0**).

```python
import matplotlib.pyplot as plt
sns.scatterplot(
    data=df, x="distance_km", y="delivery_minutes", hue="rain_flag"
)
plt.xlabel("Distance (km)")
d = df.loc[df["rain_flag"] == 0, "delivery_minutes"].median()
w = df.loc[df["rain_flag"] == 1, "delivery_minutes"].median()
print(round(d, 1), round(w, 1))
```

**Output**

```
26.0 33.0
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 2–4** `scatterplot` places one point per order; `hue` colours dry versus rain.
- **Lines 6–7** medians summarise each cloud without hiding individual trips.

> <font color='green'>**Result**</font> Rain-flagged trips sit higher: median **33.0** minutes versus **26.0** on dry days.

<p align="center"><img src="images/01_scatter_distance_minutes.png" alt="Scatter of delivery minutes vs distance with blue dry points and red rain points" width="900"></p>

### <font color='purple'>Quiz 1</font>

**Question:** In `sns.scatterplot(data=df, x="distance_km", y="delivery_minutes", hue="rain_flag")`, what does `hue="rain_flag"` do?

**Options:**
- A) Colours points by dry versus rain
- B) Deletes all rain rows before plotting
- C) Replaces numbers with zone names
- D) Computes correlation automatically

**Correct Answer:** A

**Explanation:**
- **A)** `hue` splits colour by a category column.
- **B)** Every row stays unless you filter earlier.
- **C)** `hue` does not rename columns.
- **D)** Correlation still needs `.corr()` or eyeballing.

---

## <font color='blue'>Topic 2: Scatter and Pair Grids</font> `32 min`

> <font color='purple'>**Which numeric column tracks minutes more strongly—distance or basket value?**</font>

### <font color='green'>Example: two correlations</font>

> <font color='purple'>**What are $r$ values for distance and basket against minutes?**</font>

$$\boxed{r = \dfrac{\sum (x_i - \bar{x})(y_i - \bar{y})}{(n-1)\,s_x\,s_y}}$$

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Distance $r \approx 0.33$; basket $r \approx 0.10$—barely moves together.

```python
r1 = df["delivery_minutes"].corr(df["distance_km"])
r2 = df["delivery_minutes"].corr(df["basket_rupees"])
print(round(r1, 3), round(r2, 3))
```

**Output**

```
0.327 0.1
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1–2** reuse pandas `.corr()` from descriptive stats.
- **Line 3** prints both strengths on the same line for side-by-side reading.

> <font color='green'>**Result**</font> Distance aligns more with minutes (**0.327**) than basket value (**0.1**).

### <font color='green'>Extending it: pairplot on three numerics</font>

> <font color='purple'>**What does the distance–minutes cell in a pair grid show?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> The off-diagonal cell repeats the upward scatter; diagonal shows histograms.

```python
cols = ["distance_km", "delivery_minutes", "basket_rupees"]
sns.pairplot(df[cols], diag_kind="hist", height=1.8)
print(round(df[cols].corr().loc["distance_km", "delivery_minutes"], 3))
```

**Output**

```
0.327
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** `pairplot` draws every numeric pair plus histograms on the diagonal.
- **Line 3** prints the same distance–minutes $r$ as the single scatter.

> <font color='green'>**Result**</font> The grid confirms **0.327** in the distance–minutes panel.

<p align="center"><img src="images/02_pairplot_numeric.png" alt="3 by 3 pair grid of distance, delivery minutes, and basket rupees" width="900"></p>

### <font color='green'>Extending it: basket scatter check</font>

> <font color='purple'>**Is basket versus minutes weak or strong by a simple rule?**</font>

```python
r = df["delivery_minutes"].corr(df["basket_rupees"])
print("weak" if abs(r) < 0.2 else "strong")
```

**Output**

```
weak
```

> <font color='green'>**Result**</font> $|r| = 0.1$ counts as **weak**; blaming minutes on basket size is unsupported.

> <font color='#b45309'>**Common mistake**</font> Drawing a line through a weak cloud implies precision. Use scatter and state that the link is weak.

<p align="center"><img src="images/05_basket_scatter.png" alt="Purple scatter of basket rupees vs delivery minutes with no tight trend" width="900"></p>

### <font color='purple'>Quiz 2</font>

**Question:** You need every pairwise view among `distance_km`, `delivery_minutes`, and `basket_rupees`. Which call fits best?

**Options:**
- A) `sns.countplot` on `zone`
- B) `sns.barplot` on `zone`
- C) `sns.pairplot` on the three columns
- D) `df.groupby("zone").mean()` only

**Correct Answer:** C

**Explanation:**
- **A)** Countplot counts category rows, not numeric grids.
- **B)** Barplot compares one numeric aggregate per zone.
- **C)** `pairplot` is built for several numerics at once.
- **D)** A table has no visual grid.

---

## <font color='blue'>Topic 3: Bars and Counts</font> `28 min`

> <font color='purple'>**Which zone averages the longest minutes, and how many rain rows exist?**</font>

### <font color='green'>Example: mean minutes by zone</font>

> <font color='purple'>**Which zone has the highest mean delivery time?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> South mean **33.30** beats the other three zones.

```python
import matplotlib.pyplot as plt
zm = df.groupby("zone")["delivery_minutes"].mean()
print(zm.round(2).to_string())
sns.barplot(data=df, x="zone", y="delivery_minutes", estimator="mean", errorbar=None)
plt.ylabel("Mean minutes")
print(zm.idxmax())
```

**Output**

```
zone
East     28.80
North    29.77
South    33.30
West     29.53
South
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 2–3** print exact means before the chart.
- **Lines 4–5** `barplot` draws one bar per zone at the mean height.
- **Line 6** names the slowest zone for the slide title.

> <font color='green'>**Result**</font> **South** leads on mean minutes (**33.30**).

<p align="center"><img src="images/03_zone_mean_bar.png" alt="Green bars of mean delivery minutes with South tallest at 33.3" width="900"></p>

### <font color='green'>Extending it: count rain flags</font>

> <font color='purple'>**How many dry versus rain orders appear in the sample?**</font>

```python
sns.countplot(data=df, x="rain_flag")
print(df["rain_flag"].value_counts().sort_index().to_string())
```

**Output**

```
rain_flag
0    87
1    33
```

> <font color='green'>**Result**</font> **87** dry and **33** rain rows—rain is rarer but visible on hue scatters.

<p align="center"><img src="images/04_rain_count.png" alt="Count bars showing 87 dry orders and 33 rain orders" width="900"></p>

### <font color='purple'>Quiz 3</font>

**Question:** Partners ask "How many orders had rain_flag = 1?" Which plot type answers directly?

**Options:**
- A) `sns.scatterplot` of distance vs minutes
- B) `sns.countplot` on `rain_flag`
- C) `sns.pairplot` on all numerics
- D) Histogram of `delivery_minutes` only

**Correct Answer:** B

**Explanation:**
- **A)** Scatter shows two numerics, not a simple count.
- **B)** Countplot counts rows per category level.
- **C)** Pairplot is for numeric relationships.
- **D)** A histogram bins one numeric column.

---

## <font color='blue'>Topic 4: Match Chart to Question</font> `20 min`

> <font color='purple'>**Given the $r$ values you printed, which chart goes with each partner question?**</font>

### <font color='green'>Example: distance relationship</font>

> <font color='purple'>**Distance vs minutes: scatter or bar?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> $|r| \approx 0.33$ meets the **0.2** cut-off used in the cell → scatter.

```python
r = df["delivery_minutes"].corr(df["distance_km"])
print("scatter" if abs(r) >= 0.2 else "bar")
```

**Output**

```
scatter
```

> <font color='green'>**Result**</font> Use **scatter** for distance versus minutes here.

### <font color='green'>Extending it: three question labels</font>

> <font color='purple'>**What chart names fit zone comparison and rain volume?**</font>

```python
print("barplot")
print("countplot")
r_b = df["delivery_minutes"].corr(df["basket_rupees"])
print("scatter" if abs(r_b) >= 0.2 else "scatter_weak")
```

**Output**

```
barplot
countplot
scatter_weak
```

#### <font color='#c2410c'>Logic Explanation</font>

- **Zone means** need **barplot** (Topic 3).
- **How many rain rows** need **countplot** (Topic 3).
- **Basket vs minutes** stays **scatter** but narrate as weak (Topic 2).

> <font color='green'>**Result**</font> Three questions map to three plot families without adding new types.

### <font color='purple'>Quiz 4</font>

**Question:** Naina asks, "Is South zone slower on average than West?" Which chart first?

**Options:**
- A) Pairplot of three numerics
- B) Countplot of `rain_flag`
- C) Scatter of basket vs minutes only
- D) Barplot of mean `delivery_minutes` by `zone`

**Correct Answer:** D

**Explanation:**
- **A)** Pairplot ignores zone labels.
- **B)** Rain counts do not compare zones.
- **C)** Basket scatter does not rank zones.
- **D)** Barplot compares category means side by side.

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**1. Did Vikram need more than a histogram to defend his story?**</font>

Yes. Distance shows $r \approx 0.33$ with minutes; basket stays near **0.1**; rain hue lifts medians; South zone means peak.

> <font color='purple'>**2. What three numbers should Naina paste into the decision note?**</font>

```python
r_d = df["delivery_minutes"].corr(df["distance_km"])
r_b = df["delivery_minutes"].corr(df["basket_rupees"])
z = df.groupby("zone")["delivery_minutes"].mean().idxmax()
print(round(r_d, 3), round(r_b, 3), z)
```

**Output**

```
0.327 0.1 South
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1–3** replay Topic 2 correlations and Topic 3 slowest zone.

<p align="center"><img src="images/06_zone_median_bar.png" alt="Orange bars of median delivery minutes by zone for closing slide" width="900"></p>

### <font color='green'>Outcome</font>

| Partner question | Chart | This file says |
|:--|:--|:--|
| Distance vs minutes | Scatter (+ rain hue) | $r \approx 0.33$ |
| Basket vs minutes | Scatter (weak cloud) | $r \approx 0.1$ |
| Zone averages | Barplot | South mean highest |
| Rain row count | Countplot | **33** rain rows |

> <font color='green'>**Therefore,**</font> Use **scatter** and **pairplot** for numeric relationships, **barplot** for category averages, **countplot** for how many, and narrate weak $r$ instead of blaming basket size.

> <font color="red">**🎯 Instructor Note**</font> Poll reveal: basket correlation **0.1** → **wide cloud**, not a tight diagonal.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Use Seaborn for relationship and category plots | `scatterplot`, `barplot`, and `countplot` share one `data=df` pattern. |
| Plot correlations with scatter and pair plots | Distance–minutes $r \approx 0.33$; `pairplot` checks every numeric pair. |
| Compare categories with bar and count plots | South leads mean minutes; **87** dry vs **33** rain orders. |
| Choose a chart that fits the question | Match question shape to scatter, pair, bar, or count. |
| **Practical value** | Partners see rain and distance before blaming cart size. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.