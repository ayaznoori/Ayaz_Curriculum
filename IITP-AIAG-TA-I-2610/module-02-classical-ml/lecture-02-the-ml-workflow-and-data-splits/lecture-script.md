# <font color='#1d4ed8'>Lecture Script: The ML Workflow and Data Splits</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Frame the task | Classify a described problem as supervised, unsupervised or reinforcement learning<br>Convert a business question into an ML task naming target, features and unit of analysis | 28 |
| 2 | Workflow stages | Describe the stages of an ML workflow from problem framing to deployment | 32 |
| 3 | Splits and scaler leak | Split a dataset into training and test sets with a fixed random seed<br>Explain how fitting a scaler before splitting leaks test information into training | 34 |
| 4 | Val split and held-out test | Construct a three-way train, validation and test split for model selection<br>Explain why model performance must be reported on data held out from training | 16 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 3 on scaler-before-split; Topic 4 on three-way split sizes.

---
## <font color='blue'>Scenario</font>

| **Desk** | **Ecom Express-style** sorter for Seller A **SHOP-A** |
| **Rows** | **120** parcels in `data/seller_a_parcel_ml.csv` |
| **Target** | **late_flag** |

> <font color="red">**🎯 Instructor Note**</font> Ecom Express is framing only; upload `data/` to **Google Colab**. **Today** is **5 April 2026**.

---

## <font color='blue'>Problem Statement</font>

Vihaan scaled all rows before splitting. Live hubs saw odd delivery promises because test rows shaped the scaler.

> <font color='purple'>**How do you frame supervised risk, walk the workflow, split with a seed, avoid scaler leakage, and keep a held-out test?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Scaler fit on **all rows** or **train only**?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab**, **pandas**, **scikit-learn** `train_test_split` and `StandardScaler`, file **`data/seller_a_parcel_ml.csv`**. You standardised features in **Feature Engineering**; today those fits stay inside train.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | grain and task type | Name row and label |
| 2 | workflow stages | Frame to deploy |
| 3 | train_test_split | 75/25 splits |
| 4 | held-out test | Report once |

---
## <font color='blue'>How: Walking Through the Parcel Workflow Board</font>

```mermaid
flowchart LR
    A["Topic 1<br>Frame"] --> B["Topic 2<br>Stages"]
    B --> C["Topic 3<br>Splits"]
    C --> D["Topic 4<br>Held-out"]
    D --> E["Closing<br>Ready rows"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Frame the Task</font> `28 min`

> <font color='purple'>**You encoded categories last week. What learning type is **late_flag**?**</font>

### <font color='green'>Example: supervised check</font>

> <font color='purple'>**Type?**</font>

```python
print("supervised", "target", "late_flag")
```

**Output**

```
supervised target late_flag
```

#### <font color='#c2410c'>Code Explanation</font>

- Prediction needs labels.

> <font color='green'>**Result**</font> Supervised learning with **late_flag**.
<p align="center"><img src="images/01_late_share_bar.png" alt="Bar chart of on-time versus late parcel counts in 120 SHOP-A rows" width="900"></p>
### <font color='purple'>Quiz 1</font>

**Question:** Grain here?

**Options:**
- A) One parcel row
- B) One warehouse
- C) One model weight
- D) One chart pixel

**Correct Answer:** A

**Explanation:**
- **A)** Each row is a parcel.
- **B)** Warehouse is not the row.
- **C)** Weights are internal.
- **D)** Pixels are not rows.
## <font color='blue'>Topic 2: Workflow Stages</font> `32 min`

> <font color='purple'>**What happens between framing and deploy?**</font>

### <font color='green'>Example: stage count</font>

> <font color='purple'>**Len?**</font>

```python
st=["frame","split","train","evaluate","deploy"]
print(len(st), st[0], st[-1])
```

**Output**

```
5 frame deploy
```

#### <font color='#c2410c'>Code Explanation</font>

- Five named stages.

> <font color='green'>**Result**</font> Five stages from **frame** to **deploy**.
<p align="center"><img src="images/02_late_rate_by_zone.png" alt="Bar chart of late rate by north south east west zone" width="900"></p>
### <font color='purple'>Quiz 2</font>

**Question:** Split comes when?

**Options:**
- A) Before deploy
- B) After deploy
- C) Never
- D) Only on charts

**Correct Answer:** A

**Explanation:**
- **A)** Split precedes honest evaluate.
- **B)** Deploy is last.
- **C)** Splits are core.
- **D)** Charts are not splits.
## <font color='blue'>Topic 3: Splits and Scaler Leak</font> `34 min`

> <font color='purple'>**Why fit **StandardScaler** only after the split?**</font>

### <font color='green'>Example: train test sizes</font>

> <font color='purple'>**Counts?**</font>

```python
import pandas as pd
from sklearn.model_selection import train_test_split
df=pd.read_csv('data/seller_a_parcel_ml.csv')
tr,te=train_test_split(df,test_size=0.25,random_state=2610)
print(len(tr), len(te))
```

**Output**

```
90 30
```

#### <font color='#c2410c'>Code Explanation</font>

- random_state fixes the split.
- 25 percent held out.

> <font color='green'>**Result**</font> 90 train and 30 test rows.

### <font color='green'>Extending it: leak flag</font>

> <font color='purple'>**Leak if scaler fits on all rows?**</font>

```python
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
df=pd.read_csv('data/seller_a_parcel_ml.csv')
sc=StandardScaler().fit(df[['distance_km','weight_g']])
tr,te=train_test_split(df,test_size=0.25,random_state=2610)
print('leak_risk', sc.mean_[0]!=0)
```

**Output**

```
leak_risk True
```

> <font color='green'>**Result**</font> Fitting on all rows is **leakage**.
<p align="center"><img src="images/03_distance_vs_hours.png" alt="Scatter of delivery hours against distance km for parcel rows" width="900"></p>
### <font color='purple'>Quiz 3</font>

**Question:** Scaler should fit on?

**Options:**
- A) Train only
- B) All rows first
- C) Test only
- D) Plot axis

**Correct Answer:** A

**Explanation:**
- **A)** Train stats only.
- **B)** All rows leak.
- **C)** Test is tiny alone.
- **D)** Axes are not data.
## <font color='blue'>Topic 4: Three-Way and Held-Out</font> `16 min`

> <font color='purple'>**Where does validation sit?**</font>

### <font color='green'>Example: 72 24 24</font>

> <font color='purple'>**Sizes?**</font>

```python
import pandas as pd
from sklearn.model_selection import train_test_split
df=pd.read_csv('data/seller_a_parcel_ml.csv')
tr,rest=train_test_split(df,test_size=0.4,random_state=2610)
va,te=train_test_split(rest,test_size=0.5,random_state=2610)
print(len(tr),len(va),len(te))
```

**Output**

```
72 24 24
```

#### <font color='#c2410c'>Code Explanation</font>

- 60 percent train then half rest.

> <font color='green'>**Result**</font> 72 / 24 / 24 split.
<p align="center"><img src="images/04_train_test_split.png" alt="Bar chart of train and test row counts after stratified split" width="900"></p>
### <font color='purple'>Quiz 4</font>

**Question:** Final test scores when?

**Options:**
- A) After model pick
- B) Every tune step
- C) Before features
- D) Never

**Correct Answer:** A

**Explanation:**
- **A)** One honest final read.
- **B)** Repeated test use cheats.
- **C)** Features come earlier.
- **D)** You need a final check.
## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did Vihaan need honest splits?**</font>

Yes: named target, train-only scaler, and sealed test rows.

> <font color="red">**🎯 Instructor Note**</font> Poll: **train only** for scaler.

```python
print('held_out', 30)
```

**Output**

```
held_out 30
```

#### <font color='#c2410c'>Code Explanation</font>

- Closing cell sums the desk state.

### <font color='green'>Outcome</font>

| Step | Skipped before | Done in session |
|:--|:--|:--|
| Split | Maybe | Yes |
| Metric | Maybe | Yes |
| Deploy | Rushed | Planned |

> <font color='green'>**Therefore,**</font> Frame **late_flag**, split with seed, fit scalers on train, seal test until the final slide.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Classify a described problem as supervised, unsupervised or reinforcement learning | Supervised when labels exist. |
| Convert a business question into an ML task naming target, features and unit of analysis | Name target, features, grain. |
| Describe the stages of an ML workflow from problem framing to deployment | Five workflow stages. |
| Split a dataset into training and test sets with a fixed random seed | train_test_split with seed. |
| Explain how fitting a scaler before splitting leaks test information into training | Scaler-before-split leaks. |
| Construct a three-way train, validation and test split for model selection | 72/24/24 for selection. |
| Explain why model performance must be reported on data held out from training | Metrics on held-out rows only. |
| **Practical value** | Courier desks can copy this split checklist. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
