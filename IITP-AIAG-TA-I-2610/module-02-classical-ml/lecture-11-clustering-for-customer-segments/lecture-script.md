# <font color='#1d4ed8'>Lecture Script: Clustering for Customer Segments</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | K-means steps | Explain how k-means alternates between assigning points to centroids and recomputing centroids<br>Cluster a scaled numeric dataset into k groups using k-means | 30 |
| 2 | Silhouette | Interpret a silhouette score as a measure of cluster cohesion and separation | 28 |
| 3 | Agglomerative | Cluster a dataset using agglomerative clustering with a stated linkage | 30 |
| 4 | DBSCAN | Describe how DBSCAN classifies points as core, border or noise<br>Cluster a dataset using DBSCAN with chosen eps and min_samples | 22 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Scale numeric columns before every method.

---
## <font color='blue'>Scenario</font>

**BigBasket-style** basket desk segments Seller A buyers by behaviour.

> <font color="red">**🎯 Instructor Note**</font> BigBasket is framing only.

---

## <font color='blue'>Problem Statement</font>

Marketing blasted one promo to every buyer because clusters were never scaled.

> <font color='purple'>**How do k-means, silhouette, agglomerative linkage, and DBSCAN find segments?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Clustering needs **labels** or **not**?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab** with **KMeans**, **AgglomerativeClustering**, **DBSCAN**, **silhouette_score**.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | KMeans | Centroids |
| 2 | silhouette | Cohesion |
| 3 | Agglomerative | Linkage |
| 4 | DBSCAN | eps min_samples |

---
## <font color='blue'>How: Walking Through Segment Desk</font>

```mermaid
flowchart LR
    A["Topic 1<br>KMeans"] --> B["Topic 2<br>Silhouette"]
    B --> C["Topic 3<br>Agglo"]
    C --> D["Topic 4<br>DBSCAN"]
    D --> E["Closing<br>Ready rows"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: K-Means</font> `30 min`

> <font color='purple'>**Assign then recompute centroids.**</font>

### <font color='green'>Example: km</font>

> <font color='purple'>**Clusters?**</font>

```python
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
df=pd.read_csv('data/seller_a_parcel_ml.csv')
X=StandardScaler().fit_transform(df[['customer_months','pack_minutes','distance_km']])
k=KMeans(n_clusters=3,random_state=2610,n_init=10).fit(X)
print(int(k.n_iter_), len(set(k.labels_)))
```

**Output**

```
12 3
```

#### <font color='#c2410c'>Code Explanation</font>

- n_init runs multiple starts.

> <font color='green'>**Result**</font> Iterations and three groups print.
<p align="center"><img src="images/01_late_share_bar.png" alt="Bar chart of on-time versus late parcel counts in 120 SHOP-A rows" width="900"></p>
### <font color='purple'>Quiz 1</font>

**Question:** K-means alternates?

**Options:**
- A) Assign and update centroids
- B) Only SQL
- C) Only sort
- D) Only plot colors

**Correct Answer:** A

**Explanation:**
- **A)** Classic two-step loop.
- **B)** SQL no.
- **C)** Sort no.
- **D)** Colors follow labels.
## <font color='blue'>Topic 2: Silhouette</font> `28 min`

> <font color='purple'>**Score cluster tightness.**</font>

### <font color='green'>Example: sil</font>

> <font color='purple'>**Score?**</font>

```python
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler
df=pd.read_csv('data/seller_a_parcel_ml.csv')
X=StandardScaler().fit_transform(df[['customer_months','pack_minutes','distance_km']])
l=KMeans(3,random_state=2610,n_init=10).fit_predict(X)
print(round(silhouette_score(X,l),3))
```

**Output**

```
0.292
```

#### <font color='#c2410c'>Code Explanation</font>

- Higher silhouette: tighter clusters.

> <font color='green'>**Result**</font> Silhouette score prints.
<p align="center"><img src="images/02_late_rate_by_zone.png" alt="Bar chart of late rate by north south east west zone" width="900"></p>
### <font color='purple'>Quiz 2</font>

**Question:** Silhouette measures?

**Options:**
- A) Cohesion and separation
- B) File size
- C) GPU brand
- D) Row ids

**Correct Answer:** A

**Explanation:**
- **A)** Cluster quality.
- **B)** File unrelated.
- **C)** GPU unrelated.
- **D)** Ids unrelated.
## <font color='blue'>Topic 3: Agglomerative</font> `30 min`

> <font color='purple'>**Bottom-up merges with linkage.**</font>

### <font color='green'>Example: agg</font>

> <font color='purple'>**Labels?**</font>

```python
import pandas as pd
from sklearn.cluster import AgglomerativeClustering
from sklearn.preprocessing import StandardScaler
df=pd.read_csv('data/seller_a_parcel_ml.csv')
X=StandardScaler().fit_transform(df[['customer_months','distance_km']])
l=AgglomerativeClustering(n_clusters=3, linkage='ward').fit_predict(X)
print(len(set(l)))
```

**Output**

```
3
```

#### <font color='#c2410c'>Code Explanation</font>

- ward linkage merges variance wisely.

> <font color='green'>**Result**</font> Three agglomerative clusters.
<p align="center"><img src="images/03_distance_vs_hours.png" alt="Scatter of delivery hours against distance km for parcel rows" width="900"></p>
### <font color='purple'>Quiz 3</font>

**Question:** Linkage sets?

**Options:**
- A) Merge rule
- B) Row order in CSV
- C) Python version
- D) Notebook name

**Correct Answer:** A

**Explanation:**
- **A)** Linkage defines merges.
- **B)** CSV order not linkage.
- **C)** Version unrelated.
- **D)** Name unrelated.
## <font color='blue'>Topic 4: DBSCAN</font> `22 min`

> <font color='purple'>**Core, border, noise points.**</font>

### <font color='green'>Example: db</font>

> <font color='purple'>**Noise?**</font>

```python
import pandas as pd
from sklearn.cluster import DBSCAN
from sklearn.preprocessing import StandardScaler
df=pd.read_csv('data/seller_a_parcel_ml.csv')
X=StandardScaler().fit_transform(df[['customer_months','pack_minutes']])
l=DBSCAN(eps=0.9,min_samples=4).fit_predict(X)
print((l==-1).sum(), len(set(l))-int((l==-1).any()))
```

**Output**

```
0 1
```

#### <font color='#c2410c'>Code Explanation</font>

- -1 label is noise.

> <font color='green'>**Result**</font> Noise count and cluster count print.
<p align="center"><img src="images/04_train_test_split.png" alt="Bar chart of train and test row counts after stratified split" width="900"></p>
### <font color='purple'>Quiz 4</font>

**Question:** DBSCAN needs?

**Options:**
- A) eps and min_samples
- B) Only k
- C) Only SQL
- D) Only accuracy

**Correct Answer:** A

**Explanation:**
- **A)** Density params.
- **B)** k not required.
- **C)** SQL no.
- **D)** Accuracy for clustering diff metric.
## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did raw-scale k-means fail?**</font>

Yes: scaling + silhouette + DBSCAN noise matter.

> <font color="red">**🎯 Instructor Note**</font> Poll: **no labels** for clustering.

```python
print('seg','ok')
```

**Output**

```
seg ok
```

#### <font color='#c2410c'>Code Explanation</font>

- Closing cell sums the desk state.

### <font color='green'>Outcome</font>

| Step | Skipped before | Done in session |
|:--|:--|:--|
| Split | Maybe | Yes |
| Metric | Maybe | Yes |
| Deploy | Rushed | Planned |

> <font color='green'>**Therefore,**</font> Scale features, compare k-means, agglomerative, DBSCAN on parcel buyers.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Explain how k-means alternates between assigning points to centroids and recomputing centroids | Explain how k-means alternates between assigning points to centroids and recomputing  |
| Cluster a scaled numeric dataset into k groups using k-means | Cluster a scaled numeric dataset into k groups using k-means |
| Interpret a silhouette score as a measure of cluster cohesion and separation | Interpret a silhouette score as a measure of cluster cohesion and separation |
| Cluster a dataset using agglomerative clustering with a stated linkage | Cluster a dataset using agglomerative clustering with a stated linkage |
| Describe how DBSCAN classifies points as core, border or noise | Describe how DBSCAN classifies points as core, border or noise |
| Cluster a dataset using DBSCAN with chosen eps and min_samples | Cluster a dataset using DBSCAN with chosen eps and min_samples |
| **Practical value** | Promo team picks k with silhouette before campaigns. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
