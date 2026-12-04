# <font color='#1d4ed8'>Lecture Script: Feature Engineering</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Date features | Create features from dates, categories, and numeric columns | 28 |
| 2 | Encode categories | Encode categorical variables and scale features using the training split only | 32 |
| 3 | Scale on train | Judge which engineered features are likely to help a model | 30 |
| 4 | Apply to new rows | Explain why the same preparation steps must be applied to new data | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 2 fits encoders on 72 train rows; Topic 4 shows one live row.

---
## <font color='blue'>Scenario</font>

**Comparison:** before modelling, raw CSV only; after feature work, date, one-hot, and scaled numeric columns.

Same **120** rows in `data/flipkart_last_mile.csv`.

> <font color="red">**🎯 Instructor Note**</font> Flipkart is only the setting; upload `data/` to **Google Colab**.

---

## <font color='blue'>Problem Statement</font>

Engineer Rohan one-hot encoded all **120** rows including future test shipments. Validation looked brilliant until Monday live rows with a new hub code crashed the encoder.

> <font color='purple'>**How do you engineer date, category, and numeric features using train-only fits and apply the same steps to new rows?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Should OneHotEncoder fit on train only or all rows? Options: **train only**, **all rows**, **test only**." Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab**, **pandas**, **scikit-learn** `OneHotEncoder` and `StandardScaler`, file **`data/flipkart_last_mile.csv`**.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | to_datetime | weekday feature |
| 2 | OneHotEncoder | train fit |
| 3 | StandardScaler | train stats |
| 4 | transform | new shipment |

---
## <font color='blue'>How: Walking Through the Feature Prep Lane</font>

```mermaid
flowchart LR
    A["Topic 1<br>Date features"] --> B["Topic 2<br>Encode categories"]
    B --> C["Topic 3<br>Scale on train"]
    C --> D["Topic 4<br>Apply to new rows"]
    D --> E["Closing<br>Ready rows"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Date Features</font> `28 min`

> <font color='purple'>**You framed **late_flag** last session. How do you turn **order_date** into a numeric column?**</font>

### <font color='green'>Example: day of week</font>

> <font color='purple'>**What mean and max weekday index print?**</font>

```python
import pandas as pd
df = pd.read_csv("data/flipkart_last_mile.csv")
df["order_date"] = pd.to_datetime(df["order_date"])
df["order_dow"] = df["order_date"].dt.dayofweek
print(int(df["order_dow"].mean()), int(df["order_dow"].max()))
```

**Output**

```
3 6
```

#### <font color='#c2410c'>Code Explanation</font>

- to_datetime parses strings.
- dayofweek returns 0 to 6.

> <font color='green'>**Result**</font> Weekday index becomes a numeric feature.

<p align="center"><img src="images/01_dow_hist.png" alt="01 dow hist.png" width="900"></p>

### <font color='purple'>Quiz 1</font>

**Question:** Which pandas accessor creates weekday numbers?

**Options:**
- A) dt.dayofweek
- B) dt.year only
- C) str.upper
- D) dropna

**Correct Answer:** A

**Explanation:**
- **A)** dayofweek is the weekday feature.
- **B)** year alone drops weekday.
- **C)** upper is string.
- **D)** dropna removes rows.
## <font color='blue'>Topic 2: Encode Categories</font> `32 min`

> <font color='purple'>**How do you expand **category** and **hub_code** without leaking test rows?**</font>

### <font color='green'>Example: fit on train</font>

> <font color='purple'>**How many encoded columns print?**</font>

```python
import pandas as pd
from sklearn.preprocessing import OneHotEncoder
df = pd.read_csv("data/flipkart_last_mile.csv")
tr = df.iloc[:72]
enc = OneHotEncoder(sparse_output=False, handle_unknown="ignore")
hot = enc.fit_transform(tr[["category", "hub_code"]])
print(hot.shape[1], len(enc.categories_[0]))
```

**Output**

```
9 5
```

#### <font color='#c2410c'>Code Explanation</font>

- fit_transform uses first 72 train rows only.
- OneHotEncoder expands categories.

> <font color='green'>**Result**</font> Training-only fit sets the column width.

<p align="center"><img src="images/02_onehot_width.png" alt="02 onehot width.png" width="900"></p>

### <font color='purple'>Quiz 2</font>

**Question:** Where should OneHotEncoder fit today?

**Options:**
- A) training rows only
- B) all 120 rows
- C) test rows only
- D) the plot title

**Correct Answer:** A

**Explanation:**
- **A)** Fit on train prevents leakage.
- **B)** All rows peek at test.
- **C)** Test alone has too few rows.
- **D)** Titles are not data.
## <font color='blue'>Topic 3: Scale on Train</font> `30 min`

> <font color='purple'>**Why must **StandardScaler** learn mean and spread from train only?**</font>

### <font color='green'>Example: z on validation</font>

> <font color='purple'>**What mean and std of first z column print?**</font>

```python
import pandas as pd
from sklearn.preprocessing import StandardScaler
df = pd.read_csv("data/flipkart_last_mile.csv")
tr, va = df.iloc[:72], df.iloc[72:96]
sc = StandardScaler().fit(tr[["distance_km", "weight_kg"]])
z = sc.transform(va[["distance_km", "weight_kg"]])
print(round(float(z[:, 0].mean()), 3), round(float(z[:, 0].std()), 3))
```

**Output**

```
-0.338 0.951
```

#### <font color='#c2410c'>Code Explanation</font>

- fit on train distance and weight.
- transform on validation rows.

> <font color='green'>**Result**</font> Validation z-scores center near zero mean.

<p align="center"><img src="images/03_scale_mean.png" alt="03 scale mean.png" width="900"></p>

### <font color='purple'>Quiz 3</font>

**Question:** What does transform do after fit?

**Options:**
- A) reuse train stats
- B) refit on validation
- C) shuffle labels
- D) delete columns

**Correct Answer:** A

**Explanation:**
- **A)** Transform applies train stats.
- **B)** Refit on val leaks.
- **C)** Labels stay.
- **D)** Columns remain.
## <font color='blue'>Topic 4: Apply to New Rows</font> `20 min`

> <font color='purple'>**Will the same scaler work on tomorrow's shipment dict?**</font>

### <font color='green'>Example: one new row</font>

> <font color='purple'>**What two z values print?**</font>

```python
import pandas as pd
from sklearn.preprocessing import StandardScaler
df = pd.read_csv("data/flipkart_last_mile.csv")
tr = df.iloc[:72]
sc = StandardScaler().fit(tr[["distance_km", "weight_kg"]])
new_row = pd.DataFrame({"distance_km": [12.0], "weight_kg": [2.5]})
print(sc.transform(new_row).round(3).tolist()[0][:2])
```

**Output**

```
[-0.344, -0.749]
```

#### <font color='#c2410c'>Code Explanation</font>

- same scaler from train.
- transform on a one-row DataFrame.

> <font color='green'>**Result**</font> New rows use the frozen scaler from train.

<p align="center"><img src="images/04_new_row_scale.png" alt="04 new row scale.png" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** Why save the scaler with the model?

**Options:**
- A) score new rows the same way
- B) change train labels
- C) skip CSV load
- D) remove features

**Correct Answer:** A

**Explanation:**
- **A)** Serving needs the same scaling.
- **B)** Labels are separate.
- **C)** CSV still loads.
- **D)** Features stay.
## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did Rohan need train-only fits and frozen transforms?**</font>

Yes. Topics 2 and 3 fit on **72** train rows; Topic 4 transformed a new row with the same scaler.

> <font color="red">**🎯 Instructor Note**</font> Poll: **train only** for encoder fit.

```python
import pandas as pd
print("features_ready", True)
```

**Output**

```
features_ready True
```

#### <font color='#c2410c'>Code Explanation</font>

- flags pipeline readiness.

### <font color='green'>Outcome</font>

| Step | Leaked | Safe |
|:--|:-:|:-:|
| Encoder fit | All rows | Train only |
| Scaler fit | Test | Train only |

> <font color='green'>**Therefore,**</font> Rohan should fit encoders and scalers on train, then transform validation, test, and live rows.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Create features from dates, categories, and numeric columns | Dates become weekday numbers. |
| Encode categorical variables and scale features using the training split only | OneHotEncoder fits on train. |
| Judge which engineered features are likely to help a model | StandardScaler uses train mean and spread. |
| Explain why the same preparation steps must be applied to new data | Same transform applied to new rows. |
| **Practical value** | Serving desks must ship the same encoding and scaling objects with the model. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
