# <font color='#1d4ed8'>Lecture Script: PCA and Anomaly Detection</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-:|:-|:-:|
| 1 | PCA projection | Explain PCA as a projection onto orthogonal directions of maximum variance<br>Apply PCA to reduce a feature set to a stated number of components | 30 |
| 2 | Choose k components | Select the number of principal components, justifying by cumulative explained variance | 30 |
| 3 | Isolation forest idea | Explain how an isolation forest isolates anomalies in fewer random splits | 28 |
| 4 | Flag anomalies | Apply an isolation forest to flag anomalous records in a dataset | 22 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 2 on **64%** variance with two components; Topic 4 on six flagged rows at **5%** contamination.

---
## <font color='blue'>Scenario</font>

| **Seller A parcel sheet** | **Fraud desk lens** |
|:---|:---|
| **119** rows after dropping one missing `delivery_hours` value in `data/seller_a_parcel_ml.csv` | Amazon India-style trust & safety watches odd pack times, weights, and distances together |
| Five numeric columns scaled together | Analyst **Vikram** must shrink the view for dashboards and flag weird parcels |

**The single risk:** a bulky weight spike hiding inside otherwise normal distance and tenure columns.

> <font color="red">**🎯 Instructor Note**</font> Amazon India is framing only; parcel measurements are invented for teaching. Run in **Google Colab** with uploaded `data/`. Fixed date **4 December 2026**.

---
## <font color='blue'>Problem Statement</font>

Vikram scrolled five raw columns row by row and missed fraudulent weight-distance pairs. Leadership asked for a two-axis dashboard and a short anomaly list; he had no plan to justify how many components to keep or how many rows to flag.

> <font color='purple'>**How does PCA compress SHOP-A parcel columns and how does an isolation forest flag the odd rows Vikram skipped?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Does PCA need a **late_flag label** or **only numeric columns**?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---
## <font color='blue'>What We Will Use</font>

**Google Colab**, **pandas**, **StandardScaler**, **PCA**, and **IsolationForest**. You clustered Seller A behaviour without labels last session; PCA also works without a target, then isolation forest hunts rare points in the same scaled space.

| Topic | Tools | In one line |
|:-:|:-:|:-|
| 1 | `PCA` | Orthogonal directions of variance |
| 2 | `explained_variance_ratio_` | Cumulative variance kept |
| 3 | `IsolationForest` | Random splits isolate outliers |
| 4 | `contamination` | Expected rare fraction |

---
## <font color='blue'>How: Walking Through the Trust Desk</font>

```mermaid
flowchart LR
    A["Topic 1<br>PCA fit"] --> B["Topic 2<br>Pick components"]
    B --> C["Topic 3<br>Isolation idea"]
    C --> D["Topic 4<br>Flag rows"]
    D --> E["Closing<br>Dashboard plus list"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---
## <font color='blue'>Topic 1: PCA Projection</font> `30 min`

> <font color='purple'>**You scaled clusters without labels. Can PCA also run with no target column?**</font>

PCA finds new axes that capture the most spread across parcel measurements. Vikram does not need a fraud label to build a two-axis dashboard. Fewer axes make odd weight-distance pairs easier to spot.

### <font color='green'>Example: two components after scaling</font>

> <font color='purple'>**What shape prints after PCA with two components?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **119** rows and two component columns after `dropna`.

We scale five numeric columns and project each parcel onto two principal components.

```python
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
df = pd.read_csv("data/seller_a_parcel_ml.csv")
cols = ["pack_minutes", "distance_km", "weight_g", "delivery_hours", "customer_months"]
clean = df.dropna(subset=cols)
X = StandardScaler().fit_transform(clean[cols])
Z = PCA(2).fit_transform(X)
print(Z.shape[0], Z.shape[1])
```

**Output**

```
119 2
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 3–5** drop the single missing delivery hour row and scale five numeric columns.
- **Line 6** projects each parcel onto two orthogonal directions of maximum variance.

> <font color='green'>**Result**</font> PCA returns a **119** by **2** matrix for plotting instead of five raw axes.

<p align="center"><img src="images/02_pca_scatter.png" alt="Scatter of PC2 against PC1 for 119 SHOP-A parcel rows after PCA" width="900"></p>

### <font color='green'>Extending it: variance on the first component</font>

> <font color='purple'>**How much variance does PC1 alone explain?**</font>

```python
pca = PCA().fit(X)
print(round(float(pca.explained_variance_ratio_[0]), 3))
```

**Output**

```
0.431
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** fits all components to read each explained variance share.
- **Line 2** prints the first component ratio.

> <font color='green'>**Result**</font> PC1 captures about **43%** of spread across scaled parcel measurements.

### <font color='purple'>Quiz 1</font>

**Question:** What does PCA seek in the scaled feature space?

**Options:**
- A) Orthogonal directions with large variance
- B) The row with maximum late flag
- C) Alphabetically sorted column names
- D) A SQL join between shops

**Correct Answer:** A

**Explanation:**
- **A)** PCA orders orthogonal axes by variance explained.
- **B)** Labels are not required for PCA.
- **C)** Sorting names does not define components.
- **D)** Joins are unrelated to PCA math.

## <font color='blue'>Topic 2: Choose Component Count</font> `30 min`

> <font color='purple'>**How many components should Vikram keep for a dashboard?**</font>

Each component keeps a slice of total variance in the scaled sheet. Vikram trades detail for a plot leaders can read in one glance. Cumulative variance tells him how much signal two axes still carry.

### <font color='green'>Example: cumulative variance through two components</font>

> <font color='purple'>**What cumulative share after two components prints?**</font>

We sum explained variance through PC2 and print the cumulative share.

```python
import numpy as np
cum = np.cumsum(pca.explained_variance_ratio_)
print(round(float(cum[1]), 3))
```

**Output**

```
0.645
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** adds explained ratios component by component.
- **Line 2** prints the cumulative share through PC2.

> <font color='green'>**Result**</font> Two components keep about **64.5%** of variance, a common dashboard compromise.

<p align="center"><img src="images/01_cum_variance_bar.png" alt="Bar chart of cumulative explained variance by component count up to five on 119 SHOP-A parcel rows" width="900"></p>

### <font color='green'>Extending it: justify two instead of five</font>

> <font color='purple'>**Why stop at two axes for leadership slides?**</font>

```python
print("components_kept", 2, "variance_kept", 0.645)
```

**Output**

```
components_kept 2 variance_kept 0.645
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** states the human-readable trade-off Vikram can quote.

> <font color='green'>**Result**</font> Vikram documents how much signal two axes retain before plotting.

### <font color='purple'>Quiz 2</font>

**Question:** Which number best supports keeping two principal components here?

**Options:**
- A) Cumulative explained variance near **0.645**
- B) Parcel id sorted ascending
- C) Count of shop codes equals one
- D) Matplotlib colour hex code

**Correct Answer:** A

**Explanation:**
- **A)** Cumulative variance justifies component count.
- **B)** Row order is not a variance argument.
- **C)** Shop count does not set components.
- **D)** Colours are presentation only.

## <font color='blue'>Topic 3: Isolation Forest Idea</font> `28 min`

> <font color='purple'>**Why would random splits find rare parcels faster than centroid distance?**</font>

Isolation forest makes random cuts across pack time, weight, and distance. Weird parcels sit far from the dense cloud and need fewer cuts to isolate. Vikram audits short-path rows before scrolling every raw column.

### <font color='green'>Example: shorter paths for outliers</font>

> <font color='purple'>**What two roles does the forest play in words?**</font>

A short print states the two plain ideas behind isolation forest on slides.

```python
idea = ["random_split_axes", "fewer_splits_for_outliers"]
print(idea[0], idea[1])
```

**Output**

```
random_split_axes fewer_splits_for_outliers
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** stores the isolation forest intuition in plain tokens.
- **Line 2** prints them for the desk brief.

> <font color='green'>**Result**</font> Anomalies are easier to isolate because they sit far from dense regions.

### <font color='green'>Extending it: contamination meaning</font>

> <font color='purple'>**What does contamination five percent imply on **119** rows?**</font>

```python
print("expected_anom", round(119 * 0.05))
```

**Output**

```
expected_anom 6
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** multiplies row count by the expected rare fraction.

> <font color='green'>**Result**</font> Vikram expects roughly six flagged parcels when contamination is **0.05**.

### <font color='purple'>Quiz 3</font>

**Question:** Why do isolation forests separate outliers quickly?

**Options:**
- A) Outliers need fewer random splits to isolate
- B) Outliers always have the highest late flag
- C) Trees require categorical labels
- D) Splits always use parcel id order

**Correct Answer:** A

**Explanation:**
- **A)** Sparse points get short isolation paths.
- **B)** Labels are not used here.
- **C)** Forests use numeric features, not class labels.
- **D)** Splits are random across features.

## <font color='blue'>Topic 4: Flag Anomalous Parcels</font> `22 min`

> <font color='purple'>**Which six rows should Vikram audit first?**</font>

The forest scores each parcel for how easy it is to isolate from the pack. Rows flagged as anomalies get a short audit list for trust and safety. Vikram sets contamination near five percent to match leadership’s budget.

### <font color='green'>Example: fit isolation forest</font>

> <font color='purple'>**How many anomalies and normal rows print?**</font>

We fit isolation forest on scaled features and count anomaly versus normal labels.

```python
from sklearn.ensemble import IsolationForest
iso = IsolationForest(contamination=0.05, random_state=2610).fit(X)
pred = iso.predict(X)
print("anom", int((pred == -1).sum()), "normal", int((pred == 1).sum()))
```

**Output**

```
anom 6 normal 113
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** sets expected rare rate to five percent with a fixed seed.
- **Lines 3–4** label anomalies **-1** and count them against normal **1** rows.

> <font color='green'>**Result**</font> Six parcels surface for manual review instead of scanning all **119** visually.

<p align="center"><img src="images/03_anomaly_count_bar.png" alt="Bar chart of normal versus anomaly parcel counts after isolation forest on 119 rows" width="900"></p>

### <font color='green'>Extending it: lowest decision scores</font>

> <font color='purple'>**What minimum decision score prints?**</font>

```python
scores = iso.decision_function(X)
print("min_score", round(float(scores.min()), 3))
```

**Output**

```
min_score -0.027
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** computes how easily each row was isolated.
- **Line 2** prints the most negative score.

> <font color='green'>**Result**</font> More negative scores point Vikram to the strangest parcels first.

<p align="center"><img src="images/04_weight_distance_anom.png" alt="Scatter of weight grams against distance km with anomalies highlighted on 119 SHOP-A parcels" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** Which parameter sets the expected anomaly rate in `IsolationForest`?

**Options:**
- A) `contamination`
- B) `learning_rate`
- C) `seasonal_periods`
- D) `max_depth` of SQL

**Correct Answer:** A

**Explanation:**
- **A)** Contamination controls expected outlier share.
- **B)** Learning rate belongs to boosting models.
- **C)** Season length is for Holt-Winters.
- **D)** SQL depth is unrelated.

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did Vikram still need to eyeball five raw columns?**</font>

No. He keeps two PCA axes with **64.5%** variance, explains PC1 at **43%**, and ships a six-parcel anomaly list from isolation forest at **5%** contamination.

> <font color="red">**🎯 Instructor Note**</font> Poll answer: PCA needs **only numeric columns**, not a label.

```python
print("pca_axes", 2, "anomalies", 6)
```

**Output**

```
pca_axes 2 anomalies 6
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** summarises what leadership receives.

### <font color='green'>Outcome</font>

| Step | Vikram skipped | After session |
|:--|:--|:--|
| View | Five raw columns | Two PCA axes |
| Justification | Gut feel | **0.645** cumulative variance |
| Review queue | Manual scan | **6** flagged anomalies |

> <font color='green'>**Therefore,**</font> Seller A gets a justified two-axis dashboard plus a short audit list.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Explain PCA as a projection onto orthogonal directions of maximum variance | PC1 captures **0.431** of scaled variance. |
| Apply PCA to reduce a feature set to a stated number of components | Two components return shape **119** by **2**. |
| Select the number of principal components, justifying by cumulative explained variance | Two axes keep **0.645** cumulative variance. |
| Explain how an isolation forest isolates anomalies in fewer random splits | Random splits isolate sparse points in fewer steps. |
| Apply an isolation forest to flag anomalous records in a dataset | **6** anomalies at **contamination=0.05** on **119** rows. |
| **Practical value** | Trust desks can pair a two-axis plot with a six-row review queue. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.