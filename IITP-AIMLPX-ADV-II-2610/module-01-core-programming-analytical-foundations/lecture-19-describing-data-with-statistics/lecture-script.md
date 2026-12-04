# <font color='#1d4ed8'>Lecture Script: Describing Data with Statistics</font>

---

## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Find the typical parcel time | Compute the mean, median and mode of a numeric dataset<br>Select between the mean and the median as the centre measure, justifying by skew and outliers | 32 |
| 2 | Measure how spread out the times are | Compute the range, variance and standard deviation of a dataset | 28 |
| 3 | Read the spread and score one parcel | Interpret a standard deviation in the units and context of the variable<br>Compute a z-score expressing how far a value sits from the mean | 28 |
| 4 | Name the shape of the times | Describe the shape of a distribution as symmetric, right-skewed or left-skewed | 22 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: spend the most time on mean versus median in Topic 1 and on the variance steps in Topic 2; the mode and the range need only a quick run each.
> Let learners say the answer in words after every output, with the unit.

---

## <font color='blue'>Scenario</font>

**The risk:** a **Delhivery-style courier** carries Seller A's **SHOP-A** parcels. Seller A wants one honest sentence for her shop page about how long delivery takes. A single wrong number there is read by every buyer, and it also decides which parcels are blamed on the courier.

The 120 parcels are invented for teaching. Each row has the packing minutes, the delivery hours and the buyer's rating from 1 to 5.

> <font color="red">**🎯 Instructor Note**</font> Delhivery is only the setting; do not claim it uses this data. All 120 rows in `data/parcels.csv` are invented for teaching.
> **Colab setup:** File → Upload to session storage → upload `parcels.csv` into a folder named `data`. Learners press Run on every code cell.

---

## <font color='blue'>Problem Statement</font>

Seller A put "Delivered in about 49 hours" on her shop page. That number was the average of 120 delivery times. Four remote parcels took 158 to 203 hours and pulled the average up, while half of all parcels arrived within 38.5 hours. The courier was then blamed for 42 "late" parcels, only because each was slower than the average. Most of those parcels were ordinary.

> <font color='purple'>**Which single number should describe a typical delivery, how far do deliveries spread around it, and how do we tell a truly slow parcel from an ordinary one?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "A few parcels are extremely slow. Is the mean of the delivery times higher than, lower than, or the same as the median?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

Everything runs in **Google Colab** code cells, with `data/parcels.csv` uploaded. You read the file with the `csv` module from Python Files and Data Handling, build lists, and count with `Counter` from the standard library. Every formula is written out with `sum`, `sorted`, loops and `def`, the way you would compute it by hand.

| Term | Plain meaning | Formula |
|:--|:--|:--|
| Mean | The sum divided by how many values there are | $\bar{x} = \dfrac{1}{n}\sum x_i$ |
| Median | The middle value of the sorted list; with an even count, the average of the two middle values | middle of sorted $x$ |
| Mode | The value that appears most often | most frequent $x$ |
| Range | The distance from the smallest to the largest value | $\text{max} - \text{min}$ |
| Variance | The average squared distance from the mean, dividing by $n - 1$ for a sample | $s^2 = \dfrac{\sum (x_i - \bar{x})^2}{n - 1}$ |
| Standard deviation | The square root of the variance, in the same unit as the data | $s = \sqrt{s^2}$ |
| z-score | How many standard deviations a value sits from the mean | $z = \dfrac{x - \bar{x}}{s}$ |
| Skew | Which side the long tail of the data is on | mean against median |

> <font color="red">**🎯 Instructor Note**</font> The 120 parcels are a sample of Seller A's deliveries, so the variance divides by $n - 1$. Topic 2 shows how little dividing by $n$ would change it here.
> In Python, `x ** 2` means $x$ squared and `x ** 0.5` means the square root of $x$.

---

## <font color='blue'>How: Walking Through the Shop Page Promise</font>

```mermaid
flowchart LR
    A["Topic 1<br>Typical time:<br>mean or median"] --> B["Topic 2<br>Spread:<br>range, variance, SD"]
    B --> C["Topic 3<br>Read SD,<br>z-score"]
    C --> D["Topic 4<br>Shape of the<br>times"]
    D --> E["Closing<br>An honest<br>promise"]
    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Find the Typical Parcel Time</font> `32 min`

> <font color='purple'>**The shop page needs one number for how long a parcel takes. Which one is most honest: the mean, the median or the mode?**</font>

In Python Files and Data Handling you read a CSV file with `csv.DictReader`, and in Lists and String Handling you sorted lists. In Aggregation and GROUP BY you used `AVG`, `MIN` and `MAX` in SQL. Today you compute the centre of the data in Colab with your own code, so you can see what each number measures.

### <font color='green'>Example: load the 120 parcels</font>

> <font color='purple'>**How many parcels are in the file, and what are the fastest and slowest delivery times?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect 120 parcels, with a fastest time of 18 hours and a slowest of 203 hours. The `csv` module hands back text, so each value needs `int(...)`.

```python
import csv
with open("data/parcels.csv", newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
hours, packing, ratings = [], [], []
for row in rows:
    hours.append(int(row["delivery_hours"]))
    packing.append(int(row["packing_minutes"]))
    ratings.append(int(row["buyer_rating"]))
print(len(hours), min(hours), max(hours))
```

**Output**

```
120 18 203
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 2–3** `with open(...)` reads the file, and `csv.DictReader` turns each line into a dictionary keyed by the column names.
- **Line 4** Three empty lists wait for the three columns.
- **Lines 5–8** The loop turns each text value into a number with `int(...)` and appends it to its list.
- **Line 9** `len`, `min` and `max` give the count, the fastest and the slowest time.

> <font color='green'>**Result**</font> There are 120 parcels. The fastest took 18 hours and the slowest 203 hours.

### <font color='green'>Extending it: what if we forget int()?</font>

> <font color='purple'>**What happens if you add 5 to a value that is still text?**</font>

> <font color="red">**🎯 Instructor Note**</font> Expect a `TypeError`: the file gives back text, and text cannot be added to a number. Colab shows the cell as `<cell>`.

```python
first = rows[0]["delivery_hours"]
print(first + 5)
```

**Output**

```
Traceback (most recent call last):
  File "<cell>", line 2, in <module>
TypeError: can only concatenate str (not "int") to str
```

> <font color='green'>**Result**</font> The cell stops with a `TypeError`, because `"43"` is text and 5 is a number. Convert with `int(...)` before any maths, as the loop above did.

### <font color='green'>Example: the mean, the median and the mode</font>

> <font color='purple'>**What are the mean, median and mode of the 120 delivery times?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect a mean of 48.98, a median of 38.5 and a mode of 32. Ask whether the mean or the median will be larger before the run.

```python
from collections import Counter
mean_h = sum(hours) / len(hours)
ordered = sorted(hours)
mid = len(ordered) // 2
median_h = (ordered[mid - 1] + ordered[mid]) / 2
mode_h = Counter(hours).most_common(1)[0][0]
print(round(mean_h, 2), median_h, mode_h)
```

**Output**

```
48.98 38.5 32
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** The mean is the sum divided by the count: $\bar{x} = \frac{1}{n}\sum x_i$.
- **Lines 3–5** `sorted` puts the times in order. With 120 values, the median is the average of the 60th and 61st: `ordered[59]` and `ordered[60]`.
- **Line 6** `Counter(hours).most_common(1)` gives the most frequent time and how often it appears.

> <font color='green'>**Result**</font> The mean is 48.98 hours, the median is 38.5 hours and the mode is 32 hours. The mean is about 10.5 hours above the median.

### <font color='green'>Extending it: the mode of the ratings</font>

> <font color='purple'>**Which buyer rating appears most often, and how many times?**</font>

> <font color="red">**🎯 Instructor Note**</font> The mode is the one centre measure that also works for a score such as a rating. Expect 5, appearing 64 times.

```python
rating_counts = Counter(ratings)
print(sorted(rating_counts.items()))
print(rating_counts.most_common(1)[0])
```

**Output**

```
[(1, 6), (2, 8), (3, 12), (4, 30), (5, 64)]
(5, 64)
```

> <font color='green'>**Result**</font> The mode of the ratings is 5, given by 64 of the 120 buyers.

### <font color='green'>Extending it: remove the four remote parcels</font>

> <font color='purple'>**Which moves more when the four slowest parcels (158 to 203 hours) are left out: the mean or the median?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: mean or median? Expect the mean to fall by 4.5 hours and the median by only 0.5.

```python
kept = ordered[:-4]
mean_k = sum(kept) / len(kept)
mid_k = len(kept) // 2
median_k = (kept[mid_k - 1] + kept[mid_k]) / 2
print(round(mean_k, 2), median_k)
```

**Output**

```
44.48 38.0
```

> <font color='green'>**Result**</font> Without the four remote parcels the mean drops from 48.98 to 44.48 hours, a fall of 4.5. The median drops from 38.5 to 38.0, a fall of only 0.5. Four extreme values moved the mean a lot and the median hardly at all.

### <font color='green'>Extending it: which centre goes on the shop page?</font>

> <font color='purple'>**How many parcels arrive within the mean, and how many within the median? Do the packing minutes behave the same way?**</font>

> <font color="red">**🎯 Instructor Note**</font> Give learners 30 seconds to respond in chat: which number is the honest promise for delivery? Expect the median, because the long tail pulls the mean up.

```python
within_mean = sum(1 for h in hours if h <= mean_h)
within_median = sum(1 for h in hours if h <= median_h)
mean_p = sum(packing) / len(packing)
ordered_p = sorted(packing)
median_p = (ordered_p[59] + ordered_p[60]) / 2
print(within_mean, within_median)
print(round(mean_p, 2), median_p)
```

**Output**

```
78 60
29.86 31.0
```

#### <font color='#c2410c'>Logic Explanation</font>

- **Delivery hours** The mean (48.98) is 10.5 above the median (38.5) because four very slow parcels pull it up. The median is the middle parcel, and it ignores how extreme the tail is. Exactly half of the parcels (60 of 120) arrive within the median, and 78 of 120 arrive within the mean.
- **Packing minutes** The mean (29.86) and the median (31.0) are close, with no long tail, so either one describes the typical parcel.

> <font color='green'>**Result**</font> For delivery hours, the median is the honest centre: it is not pulled by the 4 outliers. For packing minutes, mean and median agree, so the choice does not matter.

<p align="center"><img src="images/01_delivery_hours_mean_median.png" alt="Histogram of 120 delivery times in hours with a dashed line at the median of 38.5 and another at the mean of 48.98, and four remote parcels between 158 and 203 hours" width="900"></p>

### <font color='purple'>Quiz 1</font>

**Question:** Five parcels took 10, 12, 14, 16 and 148 hours. Which centre measure describes a typical parcel, and why?

**Options:**
- A) The mean, 40, because it uses every value
- B) The mean, 40, because 148 is the most important parcel
- C) The median, 14, because the one extreme value pulls the mean up but not the median
- D) The mode, because every value appears once

**Correct Answer:** C

**Explanation:**
- **A)** Wrong — using every value is exactly why the mean is dragged up to 40 by the single 148.
- **B)** Wrong — a parcel is not more important for being extreme; it is an outlier.
- **C)** Correct — the mean is $\frac{200}{5} = 40$, higher than four of the five parcels; the median is the middle value, 14.
- **D)** Wrong — when every value appears once there is no useful mode.

---

## <font color='blue'>Topic 2: Measure How Spread Out the Times Are</font> `28 min`

> <font color='purple'>**Two shops both have a typical packing time near 30 minutes. How do we measure how much the times vary around it?**</font>

A centre alone hides the spread. The **range** is the largest value minus the smallest. The **variance** is the average squared distance from the mean, and the **standard deviation** is its square root, which brings the answer back to the original unit. You will compute each one by hand with a loop.

### <font color='green'>Example: the range</font>

> <font color='purple'>**How wide is the range of delivery hours, and of packing minutes?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect 185 hours and 22 minutes. Ask which one is "more spread out" and note that the units differ.

```python
range_h = max(hours) - min(hours)
range_p = max(packing) - min(packing)
print(range_h, range_p)
```

**Output**

```
185 22
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** $\text{range} = \text{max} - \text{min}$: $203 - 18 = 185$ hours.
- **Line 2** For packing, the same rule gives $39 - 17 = 22$ minutes.

> <font color='green'>**Result**</font> The delivery hours span 185 hours and the packing minutes span 22 minutes. The range uses only two values, so one extreme parcel changes it a lot.

### <font color='green'>Example: variance and standard deviation of packing minutes</font>

> <font color='purple'>**What are the variance and the standard deviation of the packing minutes?**</font>

$$\boxed{s^2 = \frac{\sum (x_i - \bar{x})^2}{n - 1}} \qquad s = \sqrt{s^2}$$

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect a variance near 23.1 and a standard deviation near 4.81, the variance is in minutes squared and the standard deviation in minutes.

```python
def variance(values):
    m = sum(values) / len(values)
    total = 0
    for x in values:
        total += (x - m) ** 2
    return total / (len(values) - 1)
var_p = variance(packing)
print(round(var_p, 2), round(var_p ** 0.5, 2))
```

**Output**

```
23.1 4.81
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** `m` is the mean of the values.
- **Lines 3–5** For each value, the loop adds its squared distance from the mean, $(x - \bar{x})^2$, to `total`.
- **Line 6** The sum of squares is divided by $n - 1 = 119$, which is the variance.
- **Lines 7–8** The square root, `var_p ** 0.5`, is the standard deviation, in minutes.

> <font color='green'>**Result**</font> The variance is 23.1 minutes squared and the standard deviation is 4.81 minutes. The standard deviation is in the original unit, so it is the one you can say aloud.

### <font color='green'>Extending it: the same two measures for delivery hours</font>

> <font color='purple'>**How does the standard deviation of the delivery hours compare with the packing minutes?**</font>

> <font color="red">**🎯 Instructor Note**</font> The units differ, so compare each spread with its own mean. Expect a standard deviation of 31.52 hours, large next to a mean of 48.98.

```python
var_h = variance(hours)
sd_h = var_h ** 0.5
print(round(var_h, 2), round(sd_h, 2))
```

**Output**

```
993.21 31.52
```

> <font color='green'>**Result**</font> The variance is 993.21 hours squared and the standard deviation is 31.52 hours. Against a mean of 48.98 hours, that is a wide spread; for packing it was 4.81 against a mean of 29.86.

### <font color='green'>Extending it: why we square the distances</font>

> <font color='purple'>**What do the plain distances from the mean add up to, without squaring?**</font>

> <font color="red">**🎯 Instructor Note**</font> Expect 0: distances above the mean cancel distances below it. Squaring stops the cancelling.

```python
m_p = sum(packing) / len(packing)
raw = 0
for x in packing:
    raw += x - m_p
print(round(raw, 6) == 0)
```

**Output**

```
True
```

> <font color='green'>**Result**</font> The plain distances add up to 0, so they cannot measure spread. Squaring makes every distance positive, and the square root at the end returns the unit.

### <font color='green'>Extending it: dividing by n instead of n - 1</font>

> <font color='purple'>**How much would the standard deviation change if we divided by 120 instead of 119?**</font>

> <font color="red">**🎯 Instructor Note**</font> The 120 parcels are a sample, so the course uses $n - 1$. Expect 4.79 against 4.81: with 120 values the choice barely matters.

```python
population_var = var_p * (len(packing) - 1) / len(packing)
print(round(population_var ** 0.5, 2))
```

**Output**

```
4.79
```

> <font color='green'>**Result**</font> Dividing by $n$ gives 4.79 minutes against 4.81. The two differ by 0.02 minutes, so with many values the choice hardly matters.

### <font color='purple'>Quiz 2</font>

**Question:** Three packing times are 2, 4 and 6 minutes. What are the sample variance and standard deviation?

**Options:**
- A) Variance 4, standard deviation 2
- B) Variance 8, standard deviation 2.83
- C) Variance 2.67, standard deviation 1.63
- D) Variance 4, standard deviation 4

**Correct Answer:** A

**Explanation:**
- **A)** Correct — the mean is 4, the squared distances are $4 + 0 + 4 = 8$, and $\frac{8}{3 - 1} = 4$; the square root is 2.
- **B)** Wrong — 8 is the sum of squares; it was not divided by $n - 1$.
- **C)** Wrong — 2.67 divides 8 by $n = 3$ instead of $n - 1 = 2$.
- **D)** Wrong — the variance is 4, but the standard deviation is its square root, 2, not 4.

---

## <font color='blue'>Topic 3: Read the Spread and Score One Parcel</font> `28 min`

> <font color='purple'>**The standard deviation of packing is 4.81 minutes. What does that number tell Seller A, and how do we score one parcel against it?**</font>

A standard deviation is a typical distance from the mean, in the units of the data. A packing standard deviation of 4.81 means a typical parcel is packed about 4.81 minutes faster or slower than the mean. A **z-score** counts how many standard deviations a single value sits from the mean:

$$\boxed{z = \frac{x - \bar{x}}{s}}$$

### <font color='green'>Example: how many parcels are within one standard deviation?</font>

> <font color='purple'>**Between which packing times does one standard deviation either side of the mean fall, and how many parcels lie inside?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect about 25.1 to 34.7 minutes, with about 74 of 120 parcels inside, roughly 6 in 10.

```python
sd_p = variance(packing) ** 0.5
low = mean_p - sd_p
high = mean_p + sd_p
inside = sum(1 for x in packing if low <= x <= high)
print(round(low, 1), round(high, 1), inside)
```

**Output**

```
25.1 34.7 74
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** The standard deviation of packing minutes, 4.81, is reused from Topic 2.
- **Lines 2–3** One standard deviation below and above the mean of 29.86 gives the band 25.1 to 34.7 minutes.
- **Line 4** The loop counts the packing times that fall inside the band.

> <font color='green'>**Result**</font> A typical parcel is packed within 4.81 minutes of the 29.86-minute mean. 74 of the 120 parcels (about 62 percent) are packed between 25.1 and 34.7 minutes.

### <font color='green'>Extending it: the same band for delivery hours</font>

> <font color='purple'>**What does one standard deviation mean for delivery, in hours, and how many parcels fall inside it?**</font>

> <font color="red">**🎯 Instructor Note**</font> Expect 17.5 to 80.5 hours and 110 parcels. Ask why the band is so wide: four remote parcels inflate the standard deviation.

```python
mean_h = sum(hours) / len(hours)
low_h = mean_h - sd_h
high_h = mean_h + sd_h
inside_h = sum(1 for h in hours if low_h <= h <= high_h)
print(round(low_h, 1), round(high_h, 1), inside_h)
```

**Output**

```
17.5 80.5 110
```

> <font color='green'>**Result**</font> A typical delivery sits within 31.52 hours of the 48.98-hour mean, a band from 17.5 to 80.5 hours that holds 110 of 120 parcels. The standard deviation is in hours, and it is large because of a few very slow parcels.

<p align="center"><img src="images/02_packing_minutes_one_sd_band.png" alt="Histogram of 120 packing times in minutes with a shaded band from 25.1 to 34.7 minutes, one standard deviation either side of the mean of 29.86" width="900"></p>

### <font color='green'>Example: a z-score for one parcel</font>

> <font color='purple'>**Parcel 113 took 203 hours and the slowest-packed parcel took 39 minutes. Which one is more unusual?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> A z-score removes the unit, so hours and minutes can be compared. Expect about 4.89 for delivery and 1.9 for packing.

```python
z_slow = (hours[112] - mean_h) / sd_h
z_pack = (max(packing) - mean_p) / sd_p
print(hours[112], round(z_slow, 2), max(packing), round(z_pack, 2))
```

**Output**

```
203 4.89 39 1.9
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** `hours[112]` is parcel 113, since a list counts from 0. Its distance from the mean, divided by $s$, gives $\frac{203 - 48.98}{31.52} \approx 4.89$.
- **Line 2** The slowest-packed parcel, 39 minutes, gives $\frac{39 - 29.86}{4.81} \approx 1.90$.

> <font color='green'>**Result**</font> Parcel 113 is 4.89 standard deviations above the mean delivery time, and the slowest packing is 1.9 above the mean packing time. The delivery is far more unusual.

### <font color='green'>Extending it: flag the truly slow parcels</font>

> <font color='purple'>**Which parcels have a z-score above 2?**</font>

> <font color="red">**🎯 Instructor Note**</font> Ask learners how many parcels they expect to be flagged, out of the 42 the courier was blamed for. Expect 4.

```python
flagged = []
for i in range(len(hours)):
    z = (hours[i] - mean_h) / sd_h
    if z > 2:
        flagged.append((i + 1, hours[i], round(z, 2)))
print(flagged)
```

**Output**

```
[(52, 186, 4.35), (97, 171, 3.87), (113, 203, 4.89), (115, 158, 3.46)]
```

> <font color='green'>**Result**</font> Four parcels have a z-score above 2: parcels 52, 97, 113 and 115, with 186, 171, 203 and 158 hours. They are the four remote deliveries, not the 42 parcels that were merely slower than the mean.

<p align="center"><img src="images/03_delivery_hours_z_flags.png" alt="Scatter chart of delivery hours for 120 parcels with a dashed line at 112 hours, the mean plus two standard deviations, and four parcels above it: 52, 97, 113 and 115" width="900"></p>

### <font color='purple'>Quiz 3</font>

**Question:** A parcel took 80 hours. The mean delivery time is 50 hours and the standard deviation is 15 hours. What is its z-score?

**Options:**
- A) 30
- B) 0.5
- C) 5.33
- D) 2.0

**Correct Answer:** D

**Explanation:**
- **A)** Wrong — 30 is $80 - 50$, the distance from the mean; it was not divided by the standard deviation.
- **B)** Wrong — 0.5 is $\frac{15}{30}$, the standard deviation divided by the distance; the fraction is upside down.
- **C)** Wrong — 5.33 is $\frac{80}{15}$; the mean was never subtracted.
- **D)** Correct — $z = \frac{80 - 50}{15} = 2.0$, so the parcel is 2 standard deviations above the mean.

---

## <font color='blue'>Topic 4: Name the Shape of the Times</font> `22 min`

> <font color='purple'>**The mean and the median of the delivery hours disagree by 10.5 hours. What does that gap say about the shape of the data?**</font>

The **shape** says where the values pile up and which side has the long tail. Compare the mean with the median, then check with a count per range of values:

| Shape | Mean against median | The long tail |
|:--|:--|:--|
| Symmetric | About equal | Neither side |
| Right-skewed | Mean above median | To the right (large values) |
| Left-skewed | Mean below median | To the left (small values) |

### <font color='green'>Example: mean and median of all three columns</font>

> <font color='purple'>**For packing minutes, delivery hours and ratings, is the mean above, below or close to the median?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect packing close (29.86 and 31.0), delivery with the mean above (48.98 and 38.5), and ratings with the mean below (4.15 and 5.0).

```python
def mean_median(values):
    ordered = sorted(values)
    mid = len(ordered) // 2
    median = (ordered[mid - 1] + ordered[mid]) / 2
    return round(sum(values) / len(values), 2), median
print("packing", mean_median(packing))
print("delivery", mean_median(hours))
print("rating", mean_median(ratings))
```

**Output**

```
packing (29.86, 31.0)
delivery (48.98, 38.5)
rating (4.15, 5.0)
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1–5** The function repeats the Topic 1 mean and median in one place. It averages the two middle values, which is right for an even count such as 120.
- **Lines 6–8** The same function runs on each column, so the three pairs are easy to compare.

> <font color='green'>**Result**</font> Packing: mean and median are close. Delivery: mean above median. Ratings: mean below median. The three columns have three different shapes.

### <font color='green'>Extending it: see the right tail in delivery hours</font>

> <font color='purple'>**How many parcels fall in each 24-hour range, and where is the tail?**</font>

> <font color="red">**🎯 Instructor Note**</font> Each `#` is one parcel. Expect the tallest bar at 24 to 47 hours and a short tail to the right.

```python
bins = Counter(h // 24 for h in hours)
for b in sorted(bins):
    print(b * 24, "-", b * 24 + 23, "#" * bins[b])
```

**Output**

```
0 - 23 ##########
24 - 47 ###################################################################
48 - 71 #########################
72 - 95 #########
96 - 119 #####
144 - 167 #
168 - 191 ##
192 - 215 #
```

> <font color='green'>**Result**</font> Most parcels sit in the first three ranges, with 67 in 24 to 47 hours, and a thin tail reaches to the right up to 203 hours. The mean is above the median, so the delivery times are right-skewed.

### <font color='green'>Extending it: see the left tail in ratings</font>

> <font color='purple'>**How are the five ratings spread, and which side is the tail on?**</font>

> <font color="red">**🎯 Instructor Note**</font> Each `#` stands for 2 ratings. Expect the tall bar at 5 and the tail towards 1.

```python
for score in range(1, 6):
    print(score, "#" * (ratings.count(score) // 2))
```

**Output**

```
1 ###
2 ####
3 ######
4 ###############
5 ################################
```

> <font color='green'>**Result**</font> Most ratings are 4 and 5 (30 and 64 of 120), with a thin tail towards 1. The mean (4.15) is below the median (5.0), so the ratings are left-skewed.

### <font color='green'>Extending it: see a symmetric shape in packing minutes</font>

> <font color='purple'>**What do the packing minutes look like in 5-minute ranges?**</font>

> <font color="red">**🎯 Instructor Note**</font> Expect a hump in the middle with similar short tails on both sides.

```python
bins_p = Counter(x // 5 for x in packing)
for b in sorted(bins_p):
    print(b * 5, "-", b * 5 + 4, "#" * bins_p[b])
```

**Output**

```
15 - 19 #
20 - 24 ##################
25 - 29 ####################################
30 - 34 ##########################################
35 - 39 #######################
```

> <font color='green'>**Result**</font> The packing times pile up at 30 to 34 minutes, with 18 at 20 to 24 and 23 at 35 to 39. Both sides taper off by a similar amount and the mean and median are close, so the shape is roughly symmetric.

<p align="center"><img src="images/04_three_shapes.png" alt="Three histograms side by side: packing minutes roughly symmetric, delivery hours right-skewed with a tail to 203 hours, and ratings left-skewed with most ratings at 4 and 5" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** A set of ratings has a mean of 12 and a median of 15, with a long tail towards the small values. What shape is it?

**Options:**
- A) Right-skewed
- B) Left-skewed
- C) Symmetric
- D) It cannot be told

**Correct Answer:** B

**Explanation:**
- **A)** Wrong — a right-skewed set has its long tail towards large values and a mean above the median.
- **B)** Correct — the tail is towards small values and the mean (12) is below the median (15), which is left-skewed.
- **C)** Wrong — a symmetric set has a mean and median that are about equal.
- **D)** Wrong — the mean-versus-median gap and the tail side together give the shape.

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

Back to the shop page: "Delivered in about 49 hours" was the mean of right-skewed times, and 42 parcels were blamed for being slower than it.

> <font color='purple'>**1. Which number should the page show, and how many parcels beat each number?**</font>

```python
within_mean = sum(1 for h in hours if h <= mean_h)
within_median = sum(1 for h in hours if h <= median_h)
print("mean", round(mean_h, 2), within_mean)
print("median", median_h, within_median)
```

**Output**

```
mean 48.98 78
median 38.5 60
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** Counts the parcels at or under the mean of 48.98 hours (Topic 1).
- **Line 2** Counts the parcels at or under the median of 38.5 hours (Topic 1). The delivery times are right-skewed, so the median is the honest centre (Topic 4).

> <font color='purple'>**2. How many parcels are truly slow, compared with the 42 that were blamed?**</font>

```python
late_old = sum(1 for h in hours if h > mean_h)
slow_limit = mean_h + 2 * sd_h
late_new = sum(1 for h in hours if h > slow_limit)
print(late_old, round(slow_limit, 1), late_new)
```

**Output**

```
42 112.0 4
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** The old rule counts every parcel above the mean: 42.
- **Line 2** The new rule sets the limit at 2 standard deviations above the mean, $48.98 + 2 \times 31.52 = 112.0$ hours (Topics 2 and 3).
- **Line 3** The z-score rule from Topic 3 counts only the parcels above that limit: 4.

<p align="center"><img src="images/05_late_parcels_old_vs_new_rule.png" alt="Bar chart comparing 42 parcels called late by the above-the-mean rule with 4 parcels flagged by the z-score above 2 rule" width="900"></p>

### <font color='green'>Outcome</font>

| | Mean-based page and rule | Median and z-score |
|:--|:-:|:-:|
| Number on the page | about 49 hours | 38.5 hours |
| Parcels that beat the number | 78 of 120 | 60 of 120 |
| Parcels called late | 42 | 4 |
| Spread (standard deviation) | not shown | 31.52 hours |

> <font color='green'>**Therefore,**</font> Seller A should show the median, 38.5 hours, because the delivery times are right-skewed, and flag a parcel as slow only when its z-score is above 2, which is the 4 parcels above 112 hours. The mean is pulled up by outliers, and the standard deviation shows how wide the spread is.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: the mean is higher than the median, 48.98 against 38.5 hours.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Mean, median and mode | Mean 48.98, median 38.5 and mode 32 hours for delivery; the mode of the ratings is 5 |
| Choose mean or median | With a long tail or outliers, use the median: removing 4 outliers moved the mean by 4.5 hours and the median by 0.5 |
| Range, variance, standard deviation | Range 185 hours; variance 993.21 hours squared; standard deviation 31.52 hours, computed with $n - 1$ |
| Interpret a standard deviation | A typical parcel sits about 4.81 minutes from the packing mean, and 31.52 hours from the delivery mean |
| z-score | $z = \frac{x - \bar{x}}{s}$ gives 4.89 for parcel 113, and 4 parcels have $z > 2$ |
| Shape | Mean above median is right-skewed (delivery), below is left-skewed (ratings), about equal is symmetric (packing) |
| **Practical value** | You can pick the honest number for a shop page, say how much deliveries vary, and flag only the parcels that are truly slow |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
