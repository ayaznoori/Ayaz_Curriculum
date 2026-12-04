# <font color='#1d4ed8'>Lecture Script: Feature Engineering: Encoding and Scaling</font>

---

## <font color='blue'>Agenda</font>

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Ratio feature | Construct a ratio or difference feature from two existing columns<br>Explain why a model requires numeric input and categorical values must be encoded | 28 |
| 2 | One-hot categories | Encode a nominal categorical column using one-hot encoding | 30 |
| 3 | Ordinal sizes | Encode an ordinal categorical column preserving its rank order<br>Explain how one-hot encoding a high-cardinality column inflates the feature space | 30 |
| 4 | Standardise numerics | Explain the difference between standardisation and min-max normalisation<br>Apply standardisation to numeric features | 22 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 3 contrasts ordinal codes versus one-hot width.

---

## <font color='blue'>Scenario</font>

| Piece | Seller A **SHOP-A** model-ready table |
|:--|:--|
| Rows | **120** product rows in **`data/seller_a_ml_rows.csv`** |
| Setting | **Myntra-style** catalogue desk (framing only) |
| Goal | Numeric matrix for a future classifier |

> <font color="red">**🎯 Instructor Note**</font> Upload `data/` in Colab. **Today** is **2 April 2026**.

---

## <font color='blue'>Problem Statement</font>

The intern fed raw `category` text into a model and got errors. She also left `price_rupees` in rupees and `weight_g` in grams on different scales, so the model chased grams only.

> <font color='purple'>**How do ratio features, encodings, and standardisation turn SHOP-A rows into numeric columns?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Can sklearn fit on strings? **yes**, **no**." Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab**, **pandas**, **scikit-learn** `StandardScaler`. You compared parcel features in **Features, Outliers and Relationships**; today you build model inputs from product rows.

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | division column | `price_per_kg` ratio |
| 2 | `get_dummies` | Nominal category columns |
| 3 | ordered codes | Size band ranks |
| 4 | `StandardScaler` | z-score numeric columns |

---

## <font color='blue'>How: Walking Through Model Inputs</font>

```mermaid
flowchart LR
    A["Topic 1<br>Ratio<br>feature"] --> B["Topic 2<br>One-hot<br>category"]
    B --> C["Topic 3<br>Ordinal<br>size"]
    C --> D["Topic 4<br>Standardise<br>nums"]
    D --> E["Closing<br>Matrix<br>ready"]
    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Ratio Feature</font> `28 min`

> <font color='purple'>**Why divide price by weight before training?**</font>

### <font color='green'>Example: price per kg</font>

```python
import pandas as pd
df = pd.read_csv("data/seller_a_ml_rows.csv")
df["price_per_kg"] = df["price_rupees"] / (df["weight_g"] / 1000)
print(round(df["price_per_kg"].median(), 1))
```

**Output**

```
1874.5
```

### <font color='purple'>Quiz 1</font>

**Question:** Models need inputs to be what type?

**Options:**
- A) Numeric
- B) Only text
- C) Image files
- D) SQL strings

**Correct Answer:** A

**Explanation:**
- **A)** Correct: estimators expect numbers.
- **B)** Wrong: text must be encoded.
- **C)** Wrong: not this table.
- **D)** Wrong: SQL is separate.

---

## <font color='blue'>Topic 2: One-hot Categories</font> `30 min`

> <font color='purple'>**How many category columns after one-hot?**</font>

### <font color='green'>Example: get_dummies</font>

```python
oh = pd.get_dummies(df["category"], prefix="cat")
print(oh.shape[1], oh.columns[0])
```

**Output**

```
4 cat_dupatta
```

<p align="center"><img src="images/01_onehot_column_counts.png" alt="Bar chart of one hot column counts for four categories" width="900"></p>

### <font color='purple'>Quiz 2</font>

**Question:** One-hot on four categories adds how many columns?

**Options:**
- A) One
- B) Four
- C) Zero
- D) One hundred twenty

**Correct Answer:** B

**Explanation:**
- **B)** Correct: one column per category level here.
- **A)** Wrong: single column is label encoding.
- **C)** Wrong: columns are added.
- **D)** Wrong: not row count.

---

## <font color='blue'>Topic 3: Ordinal Sizes</font> `30 min`

> <font color='purple'>**Should XL be larger than M as a number?**</font>

### <font color='green'>Example: size order map</font>

```python
order = {"S": 1, "M": 2, "L": 3, "XL": 4}
df["size_code"] = df["size_band"].map(order)
print(df["size_code"].min(), df["size_code"].max(), oh.shape[1])
```

**Output**

```
1 4 4
```

### <font color='purple'>Quiz 3</font>

**Question:** High-cardinality one-hot mainly risks?

**Options:**
- A) Too many columns
- B) No rows left
- C) Losing the index
- D) Banning pandas

**Correct Answer:** A

**Explanation:**
- **A)** Correct: wide sparse matrices.
- **B)** Wrong: rows stay.
- **C)** Wrong: unrelated.
- **D)** Wrong: pandas still works.

---

## <font color='blue'>Topic 4: Standardise Numerics</font> `22 min`

> <font color='purple'>**Why z-score price and weight together?**</font>

### <font color='green'>Example: StandardScaler</font>

```python
from sklearn.preprocessing import StandardScaler
sc = StandardScaler()
num = df[["price_rupees", "weight_g", "units_sold"]]
z = sc.fit_transform(num)
print(round(z[:, 0].mean(), 3), round(z[:, 0].std(), 3))
```

**Output**

```
0.0 1.0
```

<p align="center"><img src="images/02_price_before_after_scale.png" alt="Histogram of price rupees before and after standardisation" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** Standardisation centres columns near?

**Options:**
- A) Zero mean
- B) Max value one
- C) All strings
- D) Row count

**Correct Answer:** A

**Explanation:**
- **A)** Correct: mean goes to about zero.
- **B)** Wrong: that is min-max scaling.
- **C)** Wrong: still numeric.
- **D)** Wrong: unrelated.

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='green'>**Therefore,**</font> add ratio features, one-hot nominals, ordered codes for sizes, and z-score numeric columns before fitting models.

> <font color="red">**🎯 Instructor Note**</font> Poll answer: **no**.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Construct a ratio or difference feature from two existing columns | `price_per_kg` from price and weight |
| Explain why a model requires numeric input and categorical values must be encoded | Strings must become numbers |
| Encode a nominal categorical column using one-hot encoding | `get_dummies` → four columns |
| Encode an ordinal categorical column preserving its rank order | `size_code` 1–4 |
| Explain how one-hot encoding a high-cardinality column inflates the feature space | Many levels → many columns |
| Explain the difference between standardisation and min-max normalisation | z-score vs 0–1 scaling |
| Apply standardisation to numeric features | `StandardScaler` mean 0 std 1 |
| **Practical value** | Seller A uploads numeric matrices, not raw labels |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.