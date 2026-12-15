# <font color='#1d4ed8'>Lecture Script: Clustering for Customer Segments</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-:|:-|:-:|
| 1 | K-means on parcels | Explain how k-means alternates between assigning points to centroids and recomputing centroids<br>Cluster a scaled numeric dataset into k groups using k-means | 30 |
| 2 | Silhouette read | Interpret a silhouette score as a measure of cluster cohesion and separation | 28 |
| 3 | Agglomerative linkage | Cluster a dataset using agglomerative clustering with a stated linkage | 30 |
| 4 | DBSCAN density | Describe how DBSCAN classifies points as core, border or noise<br>Cluster a dataset using DBSCAN with chosen eps and min_samples | 22 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 2 on silhouette near **0.21**; Topic 4 on sixteen noise points with **eps=1.5**.

---
## <font color='blue'>Scenario</font>

**Story:** A Nykaa-style beauty marketing desk wants three different promo tracks for Seller A buyers instead of one blast coupon.

- **120** parcel rows for shop code **SHOP-A** live in `data/seller_a_parcel_ml.csv`
- Features include **customer_months**, **promo_used**, **distance_km**, **pack_minutes**, and **weight_g**
- Growth lead **Priya** clustered on raw grams and kilometres without scaling and mailed the wrong offer to high-distance buyers

> <font color="red">**🎯 Instructor Note**</font> Nykaa is framing only; buyer behaviour is invented for teaching. Use **Google Colab** with uploaded `data/`. Treat run date as **4 December 2026**.

---
## <font color='blue'>Problem Statement</font>

Priya ran k-means on unscaled columns, got two giant clusters dominated by weight, and sent a lipstick sampler code to heavy home-appliance parcels. Seller A complained, and Priya blamed "clustering not working."

> <font color='purple'>**How do scaled k-means, silhouette, agglomerative linkage, and DBSCAN turn SHOP-A behaviour columns into promo-ready segments?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Does k-means need a **late_flag label**, **scaled numeric columns**, or **shop name text**?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---
## <font color='blue'>What We Will Use</font>

**Google Colab**, **pandas**, **StandardScaler**, **KMeans**, **AgglomerativeClustering**, **DBSCAN**, and **silhouette_score**. You already trained supervised models on Seller A rows; clustering groups parcels without a target column.

| Topic | Tools | In one line |
|:-:|:-:|:-|
| 1 | `KMeans`, `StandardScaler` | Alternate assign and update centroids |
| 2 | `silhouette_score` | Cohesion versus separation |
| 3 | `AgglomerativeClustering` | Merge clusters with linkage |
| 4 | `DBSCAN` | Core, border, and noise labels |

---
## <font color='blue'>How: Walking Through the Nykaa Promo Desk</font>

```mermaid
flowchart LR
    A["Topic 1<br>K-means"] --> B["Topic 2<br>Silhouette"]
    B --> C["Topic 3<br>Agglomerative"]
    C --> D["Topic 4<br>DBSCAN"]
    D --> E["Closing<br>Three promos"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---
## <font color='blue'>Topic 1: K-Means on Scaled Parcels</font> `30 min`

> <font color='purple'>**You tuned classifiers with a late label last week. What changes when there is no label column for promos?**</font>

Clustering groups buyers by behaviour alone, with no late flag to steer the fit. Priya still wants three promo tracks, so she picks k equals three on scaled columns. Distance math must treat grams and kilometres fairly.

### <font color='green'>Example: scale then fit k equals three</font>

> <font color='purple'>**What cluster sizes print?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect three cluster sizes near **35**, **50**, and **35**.

We scale behaviour columns, run k-means with three clusters, and print band sizes.

```python
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
df = pd.read_csv("data/seller_a_parcel_ml.csv")
feats = ["customer_months", "promo_used", "distance_km", "pack_minutes", "weight_g"]
X = StandardScaler().fit_transform(df[feats])
km = KMeans(3, random_state=2610, n_init=10).fit(X)
sizes = pd.Series(km.labels_).value_counts().sort_index().tolist()
print(sizes)
```

**Output**

```
[35, 50, 35]
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 3–4** load **120** SHOP-A rows and pick numeric behaviour columns.
- **Line 5** scales each column to comparable units before distance math.
- **Lines 6–7** alternate assignment to centroids and centroid updates for **k=3**.

> <font color='green'>**Result**</font> K-means returns three parcel bands with readable sizes after scaling.

<p align="center"><img src="images/02_cluster_size_bar.png" alt="Bar chart of three k-means cluster sizes 35 50 and 35 on 120 SHOP-A parcel rows" width="900"></p>

### <font color='green'>Extending it: name the k-means loop</font>

> <font color='purple'>**What two steps repeat until centroids stabilise?**</font>

```python
steps = ["assign_to_nearest_centroid", "recompute_centroid_means"]
print(steps[0], steps[1])
```

**Output**

```
assign_to_nearest_centroid recompute_centroid_means
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** stores the two alternating steps in plain English.

> <font color='green'>**Result**</font> Every k-means iteration assigns points, then moves centroids to cluster means.

### <font color='purple'>Quiz 1</font>

**Question:** What must happen before k-means on mixed units like grams and kilometres?

**Options:**
- A) Drop every numeric column
- B) Sort rows by parcel id
- C) Scale features so distances are not dominated by one unit
- D) One-hot encode the late flag

**Correct Answer:** C

**Explanation:**
- **A)** Features are required for clustering.
- **B)** Sorting does not fix unit scale.
- **C)** Scaling stops one large unit from winning distance.
- **D)** Labels are not used in unsupervised k-means.

## <font color='blue'>Topic 2: Silhouette Cohesion</font> `28 min`

> <font color='purple'>**Are three clusters tight or are points bleeding across bands?**</font>

Silhouette asks whether each parcel sits close to its own cluster mates. High scores mean tight bands that deserve different coupons. Low scores mean Priya should rethink k or scaling before mailing offers.

### <font color='green'>Example: silhouette at k equals three</font>

> <font color='purple'>**What silhouette score prints?**</font>

We score the k-means labels from Topic 1 on the scaled feature matrix.

```python
from sklearn.metrics import silhouette_score
print(round(silhouette_score(X, km.labels_), 3))
```

**Output**

```
0.207
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** compares within-cluster distance to nearest other cluster for each row.

> <font color='green'>**Result**</font> A score near **0.21** means moderate separation on scaled behaviour columns.

<p align="center"><img src="images/03_silhouette_by_k.png" alt="Bar chart of silhouette scores for k equals 2 through 5 on 120 scaled SHOP-A parcel rows" width="900"></p>

### <font color='green'>Extending it: compare k choices</font>

> <font color='purple'>**Does a higher k always mean a better silhouette?**</font>

```python
best_k, best_s = 3, 0.207
for k in (2, 4, 5):
    lab = KMeans(k, random_state=2610, n_init=10).fit_predict(X)
    s = round(silhouette_score(X, lab), 3)
    print("k", k, "sil", s)
```

**Output**

```
k 2 sil 0.19
k 4 sil 0.213
k 5 sil 0.216
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1–4** recompute silhouette for other k values on the same scaled matrix.

> <font color='green'>**Result**</font> Higher k can lift silhouette slightly; Priya still picks **k=3** for three promo tracks.

<p align="center"><img src="images/01_customer_months_hist.png" alt="Histogram of customer months tenure across 120 SHOP-A parcels" width="900"></p>

### <font color='purple'>Quiz 2</font>

**Question:** What does a higher silhouette score suggest?

**Options:**
- A) Points sit closer to their own cluster than to neighbours
- B) All features became categorical
- C) The CSV lost rows
- D) Labels were required

**Correct Answer:** A

**Explanation:**
- **A)** Silhouette rewards cohesion and separation.
- **B)** Clustering still uses numeric columns.
- **C)** Row count is unchanged.
- **D)** Silhouette does not need class labels.

## <font color='blue'>Topic 3: Agglomerative Linkage</font> `30 min`

> <font color='purple'>**What if Priya wants hierarchical merges instead of centroid jumps?**</font>

Agglomerative clustering merges the closest pair of groups step by step. Ward linkage picks merges that keep within-group spread small. Priya gets a tree story she can explain to marketing leads.

### <font color='green'>Example: ward linkage with three clusters</font>

> <font color='purple'>**What cluster sizes print with ward linkage?**</font>

We run ward linkage for three final groups and print how many parcels land in each.

```python
from sklearn.cluster import AgglomerativeClustering
agg = AgglomerativeClustering(3, linkage="ward").fit_predict(X)
print(pd.Series(agg).value_counts().sort_index().tolist())
```

**Output**

```
[49, 35, 36]
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** merges clusters to minimise within-cluster variance using **ward** linkage.
- **Line 3** counts parcels per final cluster label.

> <font color='green'>**Result**</font> Agglomerative clustering yields three groups without iterative centroids.

### <font color='green'>Extending it: linkage choice in words</font>

> <font color='purple'>**Why mention linkage when reading the desk brief?**</font>

```python
print("ward", "minimises_variance_merge")
```

**Output**

```
ward minimises_variance_merge
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** states what ward linkage optimises during merges.

> <font color='green'>**Result**</font> Linkage rules change cluster shapes even when **k** matches k-means.

<p align="center"><img src="images/04_distance_pack_scatter.png" alt="Scatter of pack minutes against distance km coloured by k-means cluster on 120 SHOP-A parcels" width="900"></p>

### <font color='purple'>Quiz 3</font>

**Question:** Which setting is required for `AgglomerativeClustering` to return parcel groups?

**Options:**
- A) A churn label column
- B) A cluster count or distance cut plus features
- C) A PNG file name
- D) A SQL join key

**Correct Answer:** B

**Explanation:**
- **A)** Unsupervised clustering skips labels.
- **B)** You must state how many groups or when to stop merging.
- **C)** File names are unrelated.
- **D)** Join keys are for tables, not k-means features.

## <font color='blue'>Topic 4: DBSCAN Density Labels</font> `22 min`

> <font color='purple'>**Which parcels look like outliers that should not receive a mass promo?**</font>

DBSCAN labels dense crowds as clusters and sparse parcels as noise. Noise rows should skip mass promos that assume a big segment. Priya uses density instead of forcing everyone into one of three bands.

### <font color='green'>Example: DBSCAN with eps and min_samples</font>

> <font color='purple'>**How many noise points print?**</font>

We fit DBSCAN on scaled rows and count noise points versus clusters.

```python
from sklearn.cluster import DBSCAN
db = DBSCAN(eps=1.5, min_samples=5).fit_predict(X)
print("noise", int((db == -1).sum()), "clusters", len(set(db)) - (1 if -1 in db else 0))
```

**Output**

```
noise 16 clusters 2
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** marks sparse points as noise when neighbours within **eps** are fewer than **min_samples**.
- **Line 3** counts noise labels **-1** and non-noise clusters.

> <font color='green'>**Result**</font> Sixteen parcels become promo outliers instead of being forced into a centroid cluster.

### <font color='green'>Extending it: core versus border in words</font>

> <font color='purple'>**Which points are safe core points under DBSCAN?**</font>

```python
roles = {"core": "enough neighbours", "border": "near a core", "noise": "label -1"}
print(roles["core"], roles["noise"])
```

**Output**

```
enough neighbours label -1
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** maps DBSCAN roles to plain English for the desk brief.

> <font color='green'>**Result**</font> Priya can exclude noise ids before emailing vouchers.

### <font color='purple'>Quiz 4</font>

**Question:** What label does DBSCAN assign to sparse outliers?

**Options:**
- A) **-1** noise
- B) **0** always core
- C) **999** centroids
- D) **NaN** missing

**Correct Answer:** A

**Explanation:**
- **A)** Noise rows carry label **-1**.
- **B)** Core points have dense neighbourhoods, not zero by default.
- **C)** Centroids are a k-means concept.
- **D)** DBSCAN returns integers, not NaN labels.

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Can Priya send one coupon to all **120** parcels now?**</font>

No. She scales behaviour columns, fits k-means with readable sizes **35**, **50**, **35**, checks silhouette near **0.21**, compares ward agglomerative cuts, and flags **16** DBSCAN noise parcels before choosing three promo tracks.

> <font color="red">**🎯 Instructor Note**</font> Poll answer: **scaled numeric columns** without a label.

```python
print("segments", 3, "scaled", True)
```

**Output**

```
segments 3 scaled True
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** states the desk outcome in three tokens.

### <font color='green'>Outcome</font>

| Step | Priya skipped | After session |
|:--|:--|:--|
| Units | Raw grams vs km | `StandardScaler` |
| Quality | Eyeball only | Silhouette **0.207** |
| Outliers | Forced into k-means | **16** DBSCAN noise rows |

> <font color='green'>**Therefore,**</font> Seller A gets three promo tracks plus an exclude list instead of one mis-targeted blast.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Explain how k-means alternates between assigning points to centroids and recomputing centroids | Assign then recompute centroid means until stable. |
| Cluster a scaled numeric dataset into k groups using k-means | Scaled k-means yields sizes **35**, **50**, **35** on SHOP-A rows. |
| Interpret a silhouette score as a measure of cluster cohesion and separation | Silhouette **0.207** signals moderate separation at **k=3**. |
| Cluster a dataset using agglomerative clustering with a stated linkage | Ward linkage returns three groups without centroid iteration. |
| Describe how DBSCAN classifies points as core, border or noise | Sparse parcels become noise label **-1**. |
| Cluster a dataset using DBSCAN with chosen eps and min_samples | **eps=1.5** and **min_samples=5** mark **16** noise parcels. |
| **Practical value** | Marketing desks can match three promos to behaviour bands and skip outliers. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.