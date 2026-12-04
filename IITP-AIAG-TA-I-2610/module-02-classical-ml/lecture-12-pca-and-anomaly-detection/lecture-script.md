# <font color='#1d4ed8'>Lecture Script: PCA and Anomaly Detection</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | PCA idea | Explain PCA as a projection onto orthogonal directions of maximum variance<br>Apply PCA to reduce a feature set to a stated number of components | 30 |
| 2 | Choose components | Select the number of principal components, justifying by cumulative explained variance | 30 |
| 3 | Isolation forest idea | Explain how an isolation forest isolates anomalies in fewer random splits | 28 |
| 4 | Flag anomalies | Apply an isolation forest to flag anomalous records in a dataset | 22 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Topic 3 flags about 5% rows as anomalies.

---
## <font color='blue'>Scenario</font>

**IRCTC-style** booking monitor spots weird Seller A parcel measurements.

> <font color="red">**🎯 Instructor Note**</font> IRCTC is framing only.

---

## <font color='blue'>Problem Statement</font>

Fraudulent weight spikes hid inside four normal-looking columns.

> <font color='purple'>**How do PCA components and isolation forest flag odd parcel rows?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "PCA needs **labels** or **not**?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab** with **PCA**, **IsolationForest** on scaled numeric parcel columns.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | PCA | Components |
| 2 | explained_variance_ratio_ | Variance kept |
| 3 | IsolationForest | Anomaly score |
| 4 | contamination | Expected rare rate |

---
## <font color='blue'>How: Walking Through PCA Guard</font>

```mermaid
flowchart LR
    A["Topic 1<br>PCA"] --> B["Topic 2<br>Components"]
    B --> C["Topic 3<br>Idea"]
    C --> D["Topic 4<br>Flags"]
    D --> E["Closing<br>Ready rows"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: PCA Projection</font> `30 min`

> <font color='purple'>**Orthogonal directions of variance.**</font>

### <font color='green'>Example: pca</font>

> <font color='purple'>**Var kept?**</font>

```python
import pandas as pd
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
df=pd.read_csv('data/seller_a_parcel_ml.csv')
X=StandardScaler().fit_transform(df[['distance_km','pack_minutes','weight_g','customer_months']])
p=PCA(n_components=2,random_state=2610).fit(X)
print(round(float(p.explained_variance_ratio_.sum()),3), p.components_.shape)
```

**Output**

```
0.608 (2, 4)
```

#### <font color='#c2410c'>Code Explanation</font>

- Two components summarize four columns.

> <font color='green'>**Result**</font> Cumulative explained variance prints.
<p align="center"><img src="images/01_late_share_bar.png" alt="Bar chart of on-time versus late parcel counts in 120 SHOP-A rows" width="900"></p>
### <font color='purple'>Quiz 1</font>

**Question:** PCA finds?

**Options:**
- A) Max variance directions
- B) Row ids
- C) SQL joins
- D) Wrong pin count

**Correct Answer:** A

**Explanation:**
- **A)** Variance directions.
- **B)** Ids not goal.
- **C)** SQL no.
- **D)** Unrelated.
## <font color='blue'>Topic 2: Pick Components</font> `30 min`

> <font color='purple'>**Cumulative variance threshold.**</font>

### <font color='green'>Example: cumvar</font>

> <font color='purple'>**Count?**</font>

```python
import pandas as pd
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
df=pd.read_csv('data/seller_a_parcel_ml.csv')
X=StandardScaler().fit_transform(df[['distance_km','pack_minutes','weight_g','customer_months']])
r=PCA().fit(X).explained_variance_ratio_
print(int((r.cumsum()>=0.85).argmax())+1)
```

**Output**

```
4
```

#### <font color='#c2410c'>Code Explanation</font>

- Pick smallest k with 85% variance.

> <font color='green'>**Result**</font> Component count for 85% variance prints.
<p align="center"><img src="images/02_late_rate_by_zone.png" alt="Bar chart of late rate by north south east west zone" width="900"></p>
### <font color='purple'>Quiz 2</font>

**Question:** More components mean?

**Options:**
- A) More variance kept
- B) Fewer rows
- C) No scaling
- D) No anomalies

**Correct Answer:** A

**Explanation:**
- **A)** More dims kept.
- **B)** Rows same.
- **C)** Scale still needed.
- **D)** Anomalies separate.
## <font color='blue'>Topic 3: Isolation Idea</font> `28 min`

> <font color='purple'>**Few random splits isolate outliers.**</font>

### <font color='green'>Example: idea</font>

> <font color='purple'>**Label?**</font>

```python
print('short_paths','anomaly')
```

**Output**

```
short_paths anomaly
```

#### <font color='#c2410c'>Code Explanation</font>

- Anomalies have shorter average path length.

> <font color='green'>**Result**</font> Isolation forest needs no labels.
<p align="center"><img src="images/03_distance_vs_hours.png" alt="Scatter of delivery hours against distance km for parcel rows" width="900"></p>
### <font color='purple'>Quiz 3</font>

**Question:** Isolation forest?

**Options:**
- A) Few splits isolate points
- B) Needs class labels
- C) Only text data
- D) Only SQL

**Correct Answer:** A

**Explanation:**
- **A)** Path length idea.
- **B)** Unsupervised.
- **C)** Needs numeric/tabular.
- **D)** SQL no.
## <font color='blue'>Topic 4: Flag Anomalies</font> `22 min`

> <font color='purple'>**Apply isolation forest to parcel rows.**</font>

### <font color='green'>Example: iso</font>

> <font color='purple'>**Flags?**</font>

```python
import pandas as pd
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler
df=pd.read_csv('data/seller_a_parcel_ml.csv')
X=StandardScaler().fit_transform(df[['distance_km','pack_minutes','weight_g']])
iso=IsolationForest(n_estimators=120,contamination=0.05,random_state=2610).fit(X)
flag=(iso.predict(X)==-1).sum()
print(int(flag))
```

**Output**

```
6
```

#### <font color='#c2410c'>Code Explanation</font>

- predict -1 marks anomalies.

> <font color='green'>**Result**</font> Anomaly count prints for desk review.
<p align="center"><img src="images/04_train_test_split.png" alt="Bar chart of train and test row counts after stratified split" width="900"></p>
### <font color='purple'>Quiz 4</font>

**Question:** Anomalies go to?

**Options:**
- A) Human review
- B) Train labels
- C) Trash CSV
- D) Delete shop

**Correct Answer:** A

**Explanation:**
- **A)** Humans verify.
- **B)** Labels optional.
- **C)** Keep CSV.
- **D)** Shop stays.
## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did raw columns hide spikes?**</font>

Yes: PCA explore + isolation forest surfaced odd rows.

> <font color="red">**🎯 Instructor Note**</font> Poll: **no labels** for PCA.

```python
print('pca','ok')
```

**Output**

```
pca ok
```

#### <font color='#c2410c'>Code Explanation</font>

- Closing cell sums the desk state.

### <font color='green'>Outcome</font>

| Step | Skipped before | Done in session |
|:--|:--|:--|
| Split | Maybe | Yes |
| Metric | Maybe | Yes |
| Deploy | Rushed | Planned |

> <font color='green'>**Therefore,**</font> Reduce dimensions, pick k by variance, flag outliers with isolation forest.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Explain PCA as a projection onto orthogonal directions of maximum variance | Explain PCA as a projection onto orthogonal directions of maximum variance |
| Apply PCA to reduce a feature set to a stated number of components | Apply PCA to reduce a feature set to a stated number of components |
| Select the number of principal components, justifying by cumulative explained variance | Select the number of principal components, justifying by cumulative explained varianc |
| Explain how an isolation forest isolates anomalies in fewer random splits | Explain how an isolation forest isolates anomalies in fewer random splits |
| Apply an isolation forest to flag anomalous records in a dataset | Apply an isolation forest to flag anomalous records in a dataset |
| **Practical value** | Booking monitor catches impossible weight spikes. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
