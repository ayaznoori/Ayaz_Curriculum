# <font color='#1d4ed8'>Lecture Script: Unsupervised Learning and K-Means Clustering</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | No target column | Frame problems where there is no target to predict | 28 |
| 2 | Scale and k-means | Cluster customers with k-means and choose k with the elbow method | 34 |
| 3 | Profile bands | Profile and name the segments a clustering produces | 28 |
| 4 | Judge usefulness | Judge cluster quality and its business usefulness | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 2 on scaled features; Topic 3 on inertia list **480.0** to **69.9**; Topic 4 ties cluster **0** orders mean **96.65** to a promo plan.

---
## <font color='blue'>Scenario</font>

| | **Before** | **After** |
|:-:|:-|:-|
| **Desk move** | Growth lead Neha mailed one Diwali voucher to every campus reseller | Three named bands get different training clips and return policies |
| **Data** | **120** invented rows in `data/meesho_reseller_activity.csv` | Same sheet; behaviour columns only—no churn label |

> <font color="red">**🎯 Instructor Note**</font> Meesho is only the setting; resellers are invented for teaching. Upload `data/` in **Google Colab**. Fixed run date **4 December 2026**. Install once: `!pip install scikit-learn`.

---

## <font color='blue'>Problem Statement</font>

Neha treated reseller clustering like last month’s Jio churn model and hunted for a `churn_flag` column that does not exist. One coupon went to hobby sellers and high-return stalls alike, and support tickets spiked.

> <font color='purple'>**How do you segment resellers without a target, fit k-means on scaled behaviour, pick k with the elbow method, name each band, and decide if the split is useful?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "For these segments, k-means needs a **churn label**, **only numeric behaviour columns**, **reseller_id sorted**, or **matplotlib colour**?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab**, **pandas**, **StandardScaler**, **KMeans**, **silhouette_score**, and **`data/meesho_reseller_activity.csv`** (**120** rows). You already saw unsupervised **KMeans** beside supervised labels in the PhonePe workflow, and you scaled mixed units before distance models in the BigBasket pick desk.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | column scan | Confirm no target |
| 2 | StandardScaler, KMeans | Scale then cluster |
| 3 | inertia loop | Elbow for k |
| 4 | groupby mean, silhouette | Profile and judge |

---
## <font color='blue'>How: Walking Through the Reseller Growth Desk</font>

```mermaid
flowchart LR
    A["Topic 1<br>No target"] --> B["Topic 2<br>Scale and k-means"]
    B --> C["Topic 3<br>Profile bands"]
    C --> D["Topic 4<br>Judge usefulness"]
    D --> E["Closing<br>Three promos"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: No Target Column</font> `28 min`

> <font color='purple'>**You compared random forests on labeled routes last session. Why is reseller growth different?**</font>

### <font color='green'>Example: load behaviour sheet</font>

> <font color='purple'>**What columns arrive in Colab?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **120** rows and five columns—behaviour only.

```python
import pandas as pd
df = pd.read_csv("data/meesho_reseller_activity.csv")
print(df.shape[0], list(df.columns))
```

**Output**

```
120 ['reseller_id', 'active_days_30', 'orders_30', 'return_rate', 'avg_order_value_inr']
```

#### <font color='#c2410c'>Code Explanation</font>

- `read_csv` loads the invented Meesho-style export.
- `shape[0]` counts reseller rows.

> <font color='green'>**Result**</font> The sheet lists behaviour metrics, not a column to predict.

<p align="center"><img src="images/01_orders_30_histogram.png" alt="Histogram of orders_30 counts across 120 Meesho-style reseller rows" width="900"></p>

### <font color='green'>Extending it: supervised needs a label</font>

> <font color='purple'>**Is there a churn flag to fit?**</font>

```python
print("has_churn_label", "churn_flag" in df.columns, "rows", len(df))
```

**Output**

```
has_churn_label False rows 120
```

#### <font color='#c2410c'>Code Explanation</font>

- Clustering groups rows without a training target.
- Supervised models still need a named label column.

> <font color='green'>**Result**</font> Segment discovery is unsupervised because no churn label ships with this export.

### <font color='purple'>Quiz 1</font>

**Question:** Which problem is unsupervised on this CSV?

**Options:**
- A) Predict `return_rate` from `orders_30`
- B) Fill missing `reseller_id` values
- C) Sort rows by `active_days_30`
- D) Group resellers by distance in scaled feature space without a target

**Correct Answer:** D

**Explanation:**
- **A)** Needs a target column for supervised learning.
- **B)** Data cleaning, not clustering.
- **C)** Sorting is not model training.
- **D)** k-means groups rows with no label to predict.

## <font color='blue'>Topic 2: Scale and K-Means</font> `34 min`

> <font color='purple'>**Grams swamped metres on the BigBasket pick desk. Could return rates and order counts distort k-means here?**</font>

### <font color='green'>Example: standardise features</font>

> <font color='purple'>**What happens to spread after scaling?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Scaled `return_rate` column should show std near **1.0**.

```python
from sklearn.preprocessing import StandardScaler
feats = ["active_days_30", "orders_30", "return_rate", "avg_order_value_inr"]
scaler = StandardScaler()
X = scaler.fit_transform(df[feats])
print(round(float(X[:, 2].std()), 3), round(float(df["return_rate"].std()), 3))
```

**Output**

```
1.0 0.136
```

#### <font color='#c2410c'>Code Explanation</font>

- `feats` lists numeric behaviour columns only.
- `fit_transform` learns mean and scale on all **120** rows for this teaching run.

> <font color='green'>**Result**</font> Each feature now counts equally in distance.

### <font color='green'>Extending it: fit three clusters</font>

> <font color='purple'>**How many resellers land in each cluster?**</font>

```python
from sklearn.cluster import KMeans
km = KMeans(n_clusters=3, random_state=2611, n_init=10)
labels = km.fit_predict(X)
print(int(km.n_iter_), sorted(pd.Series(labels).value_counts().tolist()))
```

**Output**

```
4 [36, 40, 44]
```

#### <font color='#c2410c'>Code Explanation</font>

- `n_clusters=3` asks for three segment centroids.
- `n_init=10` retries random starts to avoid a bad local fit.

> <font color='green'>**Result**</font> k-means stops after **4** iterations with balanced cluster sizes.

<p align="center"><img src="images/02_cluster_size_bar.png" alt="Bar chart of k equals 3 cluster sizes 36 40 and 44 resellers" width="900"></p>

### <font color='green'>Extending it: elbow for k</font>

> <font color='purple'>**What inertia values print for k from 1 to 6?**</font>

```python
inertias = []
for k in range(1, 7):
    m = KMeans(n_clusters=k, random_state=2611, n_init=10).fit(X)
    inertias.append(round(m.inertia_, 1))
print(inertias)
```

**Output**

```
[480.0, 240.3, 113.3, 90.3, 79.2, 69.9]
```

#### <font color='#c2410c'>Code Explanation</font>

- `inertia_` sums squared distances to centroids; lower is tighter.
- The elbow is where gains shrink—here near **k=3**.

> <font color='green'>**Result**</font> Inertia falls fastest through **k=3**, supporting Neha’s three promo tracks.

<p align="center"><img src="images/03_elbow_inertia_line.png" alt="Line chart of inertia versus k with elbow near k equals 3 on scaled resellers" width="900"></p>

<p align="center"><img src="images/04_orders_vs_return_scatter.png" alt="Scatter of orders_30 versus return_rate coloured by three k-means clusters" width="900"></p>

### <font color='purple'>Quiz 2</font>

**Question:** The elbow method looks at what as k increases?

**Options:**
- A) Training accuracy on a churn label
- B) How fast inertia stops dropping
- C) Random forest vote counts
- D) SQL row count after `GROUP BY`

**Correct Answer:** B

**Explanation:**
- **A)** No label exists for this task.
- **B)** Elbow reads diminishing inertia gains.
- **C)** Forests are unrelated.
- **D)** SQL groups are not k selection here.

## <font color='blue'>Topic 3: Profile Bands</font> `28 min`

> <font color='purple'>**Cluster ids are numbers. How does Neha brief marketing?**</font>

### <font color='green'>Example: profile cluster means</font>

> <font color='purple'>**Which cluster shows power orders and which shows risky returns?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Cluster **0** should own mean orders near **97**; cluster **2** return mean near **0.36**.

```python
df["cluster"] = labels
prof = df.groupby("cluster")[feats].mean().round(2)
power_c = int(prof["orders_30"].idxmax())
risk_c = int(prof["return_rate"].idxmax())
print(power_c, round(float(prof.loc[risk_c, "return_rate"]), 2))
```

**Output**

```
0 0.36
```

#### <font color='#c2410c'>Code Explanation</font>

- `groupby` averages behaviour inside each cluster.
- `idxmax` picks the power and high-return bands.

> <font color='green'>**Result**</font> Cluster **0** is the power band; cluster **2** averages return rate **0.36**.

<p align="center"><img src="images/05_mean_orders_by_cluster.png" alt="Bar chart of mean orders_30 by cluster with power cluster near 97" width="900"></p>

### <font color='green'>Extending it: name segments</font>

> <font color='purple'>**Is separation strong enough to ship campaigns?**</font>

```python
names = {}
for c in sorted(df["cluster"].unique()):
    row = prof.loc[c]
    if row["return_rate"] >= 0.2:
        names[c] = "High-return watchlist"
    elif row["orders_30"] >= 50:
        names[c] = "Power resellers"
    else:
        names[c] = "Weekend hobbyists"
print(names[risk_c], names[power_c])
```

**Output**

```
High-return watchlist Power resellers
```

#### <font color='#c2410c'>Code Explanation</font>

- Rules read average behaviour per cluster.
- Names turn centroids into promo language.

> <font color='green'>**Result**</font> Marketing can target **Power resellers** with volume perks and **High-return watchlist** with stricter return windows.

### <font color='purple'>Quiz 3</font>

**Question:** Which step turns cluster ids into business names here?

**Options:**
- A) `read_csv` on a new file
- B) Compare cluster mean behaviour to thresholds
- C) Drop `reseller_id` from the sheet
- D) Sort rows by `avg_order_value_inr`

**Correct Answer:** B

**Explanation:**
- **A)** Same file; naming uses cluster profiles.
- **B)** Mean orders and returns drive the labels.
- **C)** IDs stay as row keys.
- **D)** Sorting does not rename clusters.

## <font color='blue'>Topic 4: Judge Usefulness</font> `20 min`

> <font color='purple'>**Names look good. How does Neha know the split is not noise?**</font>

### <font color='green'>Example: silhouette score</font>

> <font color='purple'>**Does separation score support three campaigns?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect silhouette near **0.55** on **k=3**.

```python
from sklearn.metrics import silhouette_score
print(round(silhouette_score(X, labels), 3))
```

**Output**

```
0.55
```

#### <font color='#c2410c'>Code Explanation</font>

- Silhouette near **0.55** means moderate separation on scaled features.
- Low scores would warn Neha to retry features or k.

> <font color='green'>**Result**</font> The score supports shipping three different playbooks.

<p align="center"><img src="images/06_silhouette_by_k_bar.png" alt="Bar chart of silhouette scores for k 2 through 5 with k equals 3 at 0.55" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** A silhouette score on scaled clusters mainly checks what?

**Options:**
- A) Whether CSV has 120 rows
- B) Whether `reseller_id` is unique
- C) Whether clusters are tight and apart
- D) Whether labels are balanced 50/50

**Correct Answer:** C

**Explanation:**
- **A)** Row count is data QA, not cluster quality.
- **B)** IDs are row keys, not separation.
- **C)** Silhouette scores cohesion versus neighbours.
- **D)** Label balance matters for classification, not k-means.

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Can Neha run three promos without a churn label?**</font>

Yes. Topic 1 confirmed no target column; Topics 2–3 scaled behaviour, fit **k=3**, and used the elbow on inertias **480.0 → 113.3**; Topic 4 named **Power resellers** and **High-return watchlist** with silhouette **0.55**.

> <font color="red">**🎯 Instructor Note**</font> Poll answer: k-means needs **only numeric behaviour columns**—no churn label.

```python
print(len(df), len(set(labels)), round(silhouette_score(X, labels), 3))
```

**Output**

```
120 3 0.55
```

#### <font color='#c2410c'>Code Explanation</font>

- Three clusters cover all **120** resellers with a readable quality score.

### <font color='green'>Outcome</font>

| Band | Mean orders_30 | Mean return_rate | Promo |
|:--|:-:|:-:|:-:|
| Power resellers | 96.65 | 0.11 | Volume rewards |
| Weekend hobbyists | 11.75 | 0.08 | Starter kits |
| High-return watchlist | 49.11 | 0.36 | Stricter returns |

> <font color='green'>**Therefore,**</font> Neha should scale behaviour columns, pick **k=3** from the elbow, profile means, and ship different playbooks when silhouette stays near **0.55**.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Frame problems where there is no target to predict | Reseller segmentation uses behaviour columns only. |
| Cluster customers with k-means and choose k with the elbow method | Scaled **KMeans** with inertia elbow at **k=3**. |
| Profile and name the segments a clustering produces | Group means rename clusters for marketing. |
| Judge cluster quality and its business usefulness | Silhouette **0.55** plus readable promo stories. |
| **Practical value** | Growth desks avoid one-size coupons when labels do not exist. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.