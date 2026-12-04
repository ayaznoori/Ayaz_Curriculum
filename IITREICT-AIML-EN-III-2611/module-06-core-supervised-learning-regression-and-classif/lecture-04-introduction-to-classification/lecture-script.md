# <font color='#1d4ed8'>Lecture Script: Introduction to Classification</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Category target | Frame problems where the target is a category, not a number | 28 |
| 2 | Fit logistic | Fit a logistic regression classifier and read predicted probabilities | 32 |
| 3 | Probabilities | Change the decision threshold and see how the predicted classes change | 30 |
| 4 | Versus regression | Contrast classification with regression on real examples | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 3 compares thresholds 0.3 and 0.5 on validation probabilities.

---
## <font color='blue'>Scenario</font>

**Before/after:** regression slides showed **delivery_days**; today's slide shows **late_flag** probabilities.

> <font color="red">**🎯 Instructor Note**</font> Flipkart framing only; **Google Colab** + `data/flipkart_last_mile.csv`.

---

## <font color='blue'>Problem Statement</font>

Lead Priya reused the days model for a late-alert banner. Riders ignored warnings because probabilities never crossed the cutoff.

> <font color='purple'>**How do you frame a late-or-not task, read probabilities, and move a threshold?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "To catch more late rows, **raise** or **lower** the probability cutoff? Options: **raise**, **lower**, **delete test**." Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab**, **pandas**, **scikit-learn** `LogisticRegression`, **`data/flipkart_last_mile.csv`**.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | late_flag | category target |
| 2 | LogisticRegression | train fit |
| 3 | predict_proba | threshold |
| 4 | compare | days vs late |

---
## <font color='blue'>How: Walking Through the Late Alert Lane</font>

```mermaid
flowchart LR
    A["Topic 1<br>Category target"] --> B["Topic 2<br>Fit logistic"]
    B --> C["Topic 3<br>Probabilities"]
    C --> D["Topic 4<br>Versus regression"]
    D --> E["Closing<br>Ready rows"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Category Target</font> `28 min`

> <font color='purple'>**You scored **delivery_days** with MAE on validation last session. When the desk needs late yes or no, which column is the label?**</font>

### <font color='green'>Example: label type</font>

> <font color='purple'>**What late rate and delivery dtype print?**</font>

```python
import pandas as pd
df = pd.read_csv("data/flipkart_last_mile.csv")
print(df["late_flag"].mean(), df["delivery_days"].dtype)
```

**Output**

```
0.5 float64
```

#### <font color='#c2410c'>Code Explanation</font>

- late_flag is 0 or 1.
- delivery_days stays numeric for regression.

> <font color='green'>**Result**</font> Classification targets are categories, not day counts.

<p align="center"><img src="images/01_late_vs_days.png" alt="01 late vs days.png" width="900"></p>

### <font color='purple'>Quiz 1</font>

**Question:** Which problem uses late_flag?

**Options:**
- A) Classification
- B) Linear days regression
- C) SQL join
- D) Chart colour

**Correct Answer:** A

**Explanation:**
- **A)** Late is a category.
- **B)** Days regression uses delivery_days.
- **C)** Joins are separate.
- **D)** Colours are visuals.
## <font color='blue'>Topic 2: Fit Logistic</font> `32 min`

> <font color='purple'>**How do you fit a logistic model on train numeric features?**</font>

### <font color='green'>Example: three feature fit</font>

> <font color='purple'>**How many coefficients and what intercept print?**</font>

```python
import pandas as pd
from sklearn.linear_model import LogisticRegression
df = pd.read_csv("data/flipkart_last_mile.csv")
tr = df.iloc[:72]
m = LogisticRegression(max_iter=500).fit(tr[["distance_km", "weight_kg", "is_cod"]], tr["late_flag"])
print(len(m.coef_[0]), round(m.intercept_[0], 3))
```

**Output**

```
3 -6.63
```

#### <font color='#c2410c'>Code Explanation</font>

- LogisticRegression fits on train rows.
- coef_ has one weight per feature.

> <font color='green'>**Result**</font> The model stores weights plus an intercept for the log-odds line.

<p align="center"><img src="images/02_coef_count.png" alt="02 coef count.png" width="900"></p>

### <font color='purple'>Quiz 2</font>

**Question:** Where should logistic regression fit today?

**Options:**
- A) Train rows
- B) Test rows
- C) Plot legend
- D) Filename

**Correct Answer:** A

**Explanation:**
- **A)** Train fit avoids leakage.
- **B)** Test stays for final checks.
- **C)** Legends are not data.
- **D)** Names are not rows.
## <font color='blue'>Topic 3: Probabilities</font> `30 min`

> <font color='purple'>**How do predicted probabilities change when the cutoff moves?**</font>

### <font color='green'>Example: default proba</font>

> <font color='purple'>**What mean probability and 0.5 flag count print?**</font>

```python
import pandas as pd
from sklearn.linear_model import LogisticRegression
df = pd.read_csv("data/flipkart_last_mile.csv")
tr, va = df.iloc[:72], df.iloc[72:96]
m = LogisticRegression(max_iter=500).fit(tr[["distance_km", "weight_kg", "is_cod"]], tr["late_flag"])
p = m.predict_proba(va[["distance_km", "weight_kg", "is_cod"]])[:, 1]
print(round(float(p.mean()), 3), int((p >= 0.5).sum()))
```

**Output**

```
0.348 8
```

#### <font color='#c2410c'>Code Explanation</font>

- predict_proba returns class chances.
- compare to threshold 0.5.

> <font color='green'>**Result**</font> Probabilities come before hard late flags.

<p align="center"><img src="images/03_proba_mean.png" alt="03 proba mean.png" width="900"></p>

### <font color='green'>Extending it: move threshold</font>

> <font color='purple'>**How many flags at 0.3 vs 0.5?**</font>

```python
import pandas as pd
from sklearn.linear_model import LogisticRegression
df = pd.read_csv("data/flipkart_last_mile.csv")
tr, va = df.iloc[:72], df.iloc[72:96]
m = LogisticRegression(max_iter=500).fit(tr[["distance_km", "weight_kg", "is_cod"]], tr["late_flag"])
p = m.predict_proba(va[["distance_km", "weight_kg", "is_cod"]])[:, 1]
print(int((p >= 0.3).sum()), int((p >= 0.5).sum()))
```

**Output**

```
10 8
```

> <font color='green'>**Result**</font> A lower threshold marks more shipments as late.

<p align="center"><img src="images/04_threshold_counts.png" alt="04 threshold counts.png" width="900"></p>

### <font color='purple'>Quiz 3</font>

**Question:** Lowering the threshold usually does what to flagged lates?

**Options:**
- A) Flags more rows late
- B) Removes all features
- C) Changes hub codes
- D) Deletes training data

**Correct Answer:** A

**Explanation:**
- **A)** Lower cutoff catches more positives.
- **B)** Features stay.
- **C)** Hub codes are separate.
- **D)** Data remains.
## <font color='blue'>Topic 4: Versus Regression</font> `20 min`

> <font color='purple'>**When should the desk predict days instead of late flags?**</font>

### <font color='green'>Example: two model types</font>

> <font color='purple'>**What two boolean shape checks print?**</font>

```python
import pandas as pd
from sklearn.linear_model import LinearRegression, LogisticRegression
df = pd.read_csv("data/flipkart_last_mile.csv")
tr = df.iloc[:72]
r = LinearRegression().fit(tr[["distance_km"]], tr["delivery_days"])
c = LogisticRegression(max_iter=500).fit(tr[["distance_km", "weight_kg", "is_cod"]], tr["late_flag"])
print(bool(r.coef_.shape[0]), bool(c.coef_.shape[1]))
```

**Output**

```
True True
```

#### <font color='#c2410c'>Code Explanation</font>

- LinearRegression predicts continuous days.
- LogisticRegression predicts late categories.

> <font color='green'>**Result**</font> Regression answers how many days; classification answers late or not.

### <font color='purple'>Quiz 4</font>

**Question:** Delivery promise in days needs which model family?

**Options:**
- A) Linear regression on delivery_days
- B) Logistic on late_flag
- C) One-hot only
- D) Confusion matrix

**Correct Answer:** A

**Explanation:**
- **A)** Days need regression.
- **B)** Late flag is classification.
- **C)** Encoding is prep.
- **D)** Matrix is evaluation.
## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did Priya need probabilities and a tuned cutoff?**</font>

Yes. Topic 2 fit logistic on train; Topic 3 showed how thresholds change flagged counts.

> <font color="red">**🎯 Instructor Note**</font> Poll: **lower** the cutoff to flag more lates.

```python
print("classifier_fit", True)
```

**Output**

```
classifier_fit True
```

#### <font color='#c2410c'>Code Explanation</font>

- classifier ready flag.

### <font color='green'>Outcome</font>

| Task | Model | Output |
|:--|:--|:--|
| Days | LinearRegression | delivery_days |
| Late | LogisticRegression | probability |

> <font color='green'>**Therefore,**</font> Priya should fit **logistic regression**, read **predict_proba**, and lower the cutoff to catch more late rows.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Frame problems where the target is a category, not a number | late_flag frames classification. |
| Fit a logistic regression classifier and read predicted probabilities | LogisticRegression fits on train. |
| Change the decision threshold and see how the predicted classes change | Probabilities precede hard classes. |
| Contrast classification with regression on real examples | Regression and classification answer different questions. |
| **Practical value** | Alert desks tune thresholds against validation, not gut feel. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
