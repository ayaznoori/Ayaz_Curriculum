# <font color='#1d4ed8'>Lecture Script: Feature Scaling and Normalization</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | See scale gaps | Explain why differing feature scales distort many ML algorithms | 30 |
| 2 | Standardise and min-max | Apply standardization and min-max normalization with scikit-learn | 32 |
| 3 | Skip when safe | Decide when scaling is required and when it is unnecessary | 28 |
| 4 | Fit on train only | Avoid data leakage by fitting scalers on training data only | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 1 on the **0.998** raw distance share; Topic 4 contrasts leaky versus train-only **z** means on test.

---
## <font color='blue'>Scenario</font>

**The risk:** A **BigBasket-style** campus dark-store desk must rank slow pick lanes before the evening rush. The mentor has **120** invented rows in `data/campus_bb_picks.csv`: aisle walk metres, weight in grams, item count, rush flag, and **delay_flag** when pick time crosses **85** seconds.

> <font color="red">**🎯 Instructor Note**</font> BigBasket is only the setting; picks are invented for teaching. Upload `data/` in **Google Colab**. Fixed run date **4 December 2026**.

---

## <font color='blue'>Problem Statement</font>

After you split train and test and engineered features on **training rows only**, pick-lead Rohan still called `StandardScaler().fit` on all **120** rows. His seven-neighbour KNN looked accurate on held-out picks, yet aisle-walk pain stayed invisible because **weight_g** in thousands swamped **aisle_walk_m** in tens. The ops deck celebrated scaling while test rows had already shaped the scaler.

> <font color='purple'>**How do you rebalance distances, apply z-score and min-max tools, know when trees can skip scaling, and fit scalers only on training data?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Before `transform` on test picks, should `StandardScaler.fit` see **all 120 rows**, **train rows only**, **test rows only**, or **rows with delay_flag=1**?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab**, **pandas**, **scikit-learn** `StandardScaler`, `MinMaxScaler`, and **`data/campus_bb_picks.csv`** (**120** rows). You held out test rows and used the **fit → transform** pattern in the ML workflow; today you align units before distance-based models.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | ranges, squared distance | Show grams dominating metres |
| 2 | StandardScaler, MinMaxScaler | z-score and 0–1 rescale |
| 3 | KNeighborsClassifier, DecisionTreeClassifier | Needs scale vs split-based |
| 4 | train-only `fit` | Keep test statistics out |

---
## <font color='blue'>How: Walking Through the Pick Desk</font>

```mermaid
flowchart LR
    A["Topic 1<br>Scale gaps"] --> B["Topic 2<br>Scalers"]
    B --> C["Topic 3<br>When needed"]
    C --> D["Topic 4<br>No leakage"]
    D --> E["Closing<br>Fair distances"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: See Scale Gaps</font> `30 min`

> <font color='purple'>**You split train and test last session. Why can two numeric columns break distance before the model trains?**</font>

### <font color='green'>Example: load pick ranges</font>

> <font color='purple'>**How far apart are grams versus metres on the same table?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect mean **weight_g** near **2000** and mean **aisle_walk_m** near **50**.

```python
import pandas as pd
df = pd.read_csv("data/campus_bb_picks.csv")
print("rows", len(df))
print("weight_g_mean", int(df["weight_g"].mean()))
print("aisle_walk_m_mean", round(df["aisle_walk_m"].mean(), 1))
print("delay_rate", round(df["delay_flag"].mean(), 3))
```

**Output**

```
rows 120
weight_g_mean 2076
aisle_walk_m_mean 52.3
delay_rate 0.633
```

#### <font color='#c2410c'>Code Explanation</font>

- read_csv loads the invented pick export.
- means show columns live on different numeric scales.
- delay_rate is the share of slow picks.

> <font color='green'>**Result**</font> Grams and metres sit on the same row but not the same ruler.

<p align="center"><img src="images/01_raw_feature_scale_bar.png" alt="Bar chart comparing mean aisle_walk_m near 52 and mean weight_g near 2076" width="900"></p>

### <font color='green'>Extending it: distance share between two train picks</font>

> <font color='purple'>**What fraction of raw squared distance comes from weight_g alone?**</font>

$$\boxed{z_j = \frac{x_j - \mu_j}{\sigma_j}}$$

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **weight_share_raw** near **0.998** before scaling.

```python
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
FEATS = ["aisle_walk_m", "weight_g", "sku_count", "rush_flag"]
train, _ = train_test_split(df, test_size=0.2, random_state=2616, stratify=df["delay_flag"])
pair = train[FEATS].iloc[:2].to_numpy(dtype=float)
sq = (pair[0] - pair[1]) ** 2
print("weight_share_raw", round(sq[1] / sq.sum(), 3))
z = StandardScaler().fit(train[FEATS]).transform(pair)
sqz = (z[0] - z[1]) ** 2
print("weight_share_z", round(sqz[1] / sqz.sum(), 3))
```

**Output**

```
weight_share_raw 0.998
weight_share_z 0.051
```

#### <font color='#c2410c'>Code Explanation</font>

- train_test_split keeps **20%** test rows out with stratify on **delay_flag**.
- squared differences on raw units show which column moves Euclidean distance.
- StandardScaler here is only to compare shares on the same two picks.

> <font color='green'>**Result**</font> Raw distance is almost entirely a grams story; z-scoring spreads importance across features.

<p align="center"><img src="images/02_weight_distance_share.png" alt="Bar chart weight share 0.998 on raw distance and 0.051 after z-score between two picks" width="900"></p>

### <font color='green'>Extending it: KNN on raw columns</font>

> <font color='purple'>**What test accuracy does seven-neighbour KNN report on unscaled features?**</font>

```python
from sklearn.neighbors import KNeighborsClassifier
train, test = train_test_split(df, test_size=0.2, random_state=2616, stratify=df["delay_flag"])
knn = KNeighborsClassifier(n_neighbors=7).fit(train[FEATS], train["delay_flag"])
print(len(train), len(test))
print("knn_unscaled_test_acc", round(knn.score(test[FEATS], test["delay_flag"]), 3))
```

**Output**

```
96 24
knn_unscaled_test_acc 0.958
```

> <font color='green'>**Result**</font> High accuracy can still hide that neighbours were chosen mainly by **weight_g**.

> <font color='#b45309'>**Common mistake**</font> Treating a lucky test score as proof that every feature was heard.

### <font color='purple'>Quiz 1</font>

**Question:** For Euclidean KNN, why do mixed units hurt?

**Options:**
- A) Strings cannot join a DataFrame
- B) Pandas refuses to subtract floats
- C) Large-unit columns dominate pairwise distance
- D) Neighbours must always be five

**Correct Answer:** C

**Explanation:**
- **A)** Types are already numeric here.
- **B)** Subtraction works; scale is the issue.
- **C)** Grams overpower metres in the squared gap.
- **D)** **k** is a hyperparameter, not a unit fix.

## <font color='blue'>Topic 2: Standardise and Min-Max</font> `32 min`

> <font color='purple'>**Gradient descent cares about steep directions. What do sklearn scalers return after fit on train?**</font>

### <font color='green'>Example: StandardScaler on train</font>

> <font color='purple'>**Do z-scored train columns show mean 0 and std 1 on the first feature?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **z_col0_mean** **-0.0** and **z_col0_std** **1.0**.

```python
from sklearn.preprocessing import StandardScaler
sc = StandardScaler()
x_train = sc.fit_transform(train[FEATS])
x_test = sc.transform(test[FEATS])
print("z_col0_mean", round(x_train[:, 0].mean(), 3))
print("z_col0_std", round(x_train[:, 0].std(), 3))
```

**Output**

```
z_col0_mean -0.0
z_col0_std 1.0
```

#### <font color='#c2410c'>Code Explanation</font>

- fit_transform learns $\mu$ and $\sigma$ on train only in this block.
- transform applies the same $\mu$ and $\sigma$ to test rows.
- column 0 is **aisle_walk_m** after scaling.

> <font color='green'>**Result**</font> Training features are centred and scaled before KNN retrains.

### <font color='green'>Extending it: KNN after z-score</font>

> <font color='purple'>**Does test accuracy change once neighbours see z-scored inputs?**</font>

```python
from sklearn.neighbors import KNeighborsClassifier
knn_z = KNeighborsClassifier(n_neighbors=7).fit(x_train, train["delay_flag"])
print("knn_scaled_test_acc", round(knn_z.score(x_test, test["delay_flag"]), 3))
```

**Output**

```
knn_scaled_test_acc 0.875
```

> <font color='green'>**Result**</font> Neighbour votes shift when every feature speaks in standard-deviation units.

<p align="center"><img src="images/04_knn_raw_vs_scaled_acc.png" alt="Bar chart KNN test accuracy 0.958 raw features versus 0.875 z-scored" width="900"></p>

### <font color='green'>Extending it: MinMaxScaler to the 0–1 interval</font>

> <font color='purple'>**Where does the scaled weight column sit after min-max fit on train?**</font>

$$\boxed{x_{\mathrm{mm}} = \frac{x - x_{\min}}{x_{\max} - x_{\min}}}$$

```python
from sklearn.preprocessing import MinMaxScaler
mm = MinMaxScaler()
x_mm = mm.fit_transform(train[FEATS])
print("mm_weight_min", round(x_mm[:, 1].min(), 3))
print("mm_weight_max", round(x_mm[:, 1].max(), 3))
knn_mm = KNeighborsClassifier(n_neighbors=7).fit(x_mm, train["delay_flag"])
print("knn_minmax_test_acc", round(knn_mm.score(mm.transform(test[FEATS]), test["delay_flag"]), 3))
```

**Output**

```
mm_weight_min 0.0
mm_weight_max 1.0
knn_minmax_test_acc 0.875
```

#### <font color='#c2410c'>Code Explanation</font>

- MinMaxScaler stores train min and max per column.
- weight column spans **0** to **1** on train after transform.
- KNN on min-max features matches the z-score test accuracy here.

> <font color='green'>**Result**</font> Standardisation and min-max both hand KNN balanced numeric inputs.

### <font color='purple'>Quiz 2</font>

**Question:** After `StandardScaler.fit` on train, what should the train z-scores look like per column?

**Options:**
- A) Minimum always exactly 0
- B) Mean near 0 and standard deviation near 1 on train
- C) Every value becomes 0 or 1
- D) Test mean forced to 0 inside fit

**Correct Answer:** B

**Explanation:**
- **A)** Min-max, not z-score, pins min at 0.
- **B)** Correct description of train z-scores.
- **C)** That describes one-hot encoding.
- **D)** Test rows must not enter fit.

## <font color='blue'>Topic 3: Skip When Safe</font> `28 min`

> <font color='purple'>**You engineered ratios on train-only rows. Do split-based trees need the same rescaling as KNN?**</font>

### <font color='green'>Example: decision tree with and without z-score</font>

> <font color='purple'>**Does a depth-4 tree change test accuracy after scaling?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **1.0** test accuracy for both raw and z-scored trees on this holdout.

```python
from sklearn.tree import DecisionTreeClassifier
tree_raw = DecisionTreeClassifier(max_depth=4, random_state=0).fit(train[FEATS], train["delay_flag"])
tree_z = DecisionTreeClassifier(max_depth=4, random_state=0).fit(x_train, train["delay_flag"])
print("tree_raw_test", round(tree_raw.score(test[FEATS], test["delay_flag"]), 3))
print("tree_z_test", round(tree_z.score(x_test, test["delay_flag"]), 3))
```

**Output**

```
tree_raw_test 1.0
tree_z_test 1.0
```

#### <font color='#c2410c'>Code Explanation</font>

- DecisionTreeClassifier splits on order and thresholds.
- Monotone rescaling does not change which side of a split a row lands on.
- x_train and x_test reuse the scaler from Topic 2.

> <font color='green'>**Result**</font> Distance-based KNN needed rescaling; this tree read raw metres and grams the same way.

<p align="center"><img src="images/05_tree_scaling_flat.png" alt="Bar chart tree test accuracy 1.0 on raw and z-scored features" width="900"></p>

### <font color='green'>Extending it: when to insist on scaling</font>

> <font color='purple'>**Which desk rule matches the numbers you just saw?**</font>

#### <font color='#c2410c'>Logic Explanation</font>

- Scale before **KNN**, **k-means**, and **gradient descent** on mixed units.
- Skip scaling for **depth-limited trees** when every column is already numeric and splits are allowed.
- Always scale **after** the train split when you do scale.

> <font color='green'>**Result**</font> Rohan should scale for neighbour models, not because every estimator demands it.

<p align="center"><img src="images/03_delay_rate_bar.png" alt="Bar chart delay_flag rate 0.63 on 120 pick rows" width="900"></p>

<p align="center"><img src="images/06_pick_time_hist.png" alt="Histogram of pick_time_sec with dashed line at 85 second delay cut" width="900"></p>

### <font color='purple'>Quiz 3</font>

**Question:** On this dataset, which model type most often needs scaling?

**Options:**
- A) Univariate bar chart in matplotlib
- B) SQL GROUP BY average
- C) pandas describe
- D) KNN on mixed metre and gram columns

**Correct Answer:** D

**Explanation:**
- **A)** Plotting does not train on distances.
- **B)** SQL aggregates are separate from KNN geometry.
- **C)** describe only summarises columns.
- **D)** Neighbours use Euclidean gaps across units.

## <font color='blue'>Topic 4: Fit on Train Only</font> `20 min`

> <font color='purple'>**Feature engineering last week stayed on train. Where must scaler statistics come from?**</font>

### <font color='green'>Example: leaky versus train-only fit</font>

> <font color='purple'>**How do test z-means differ if fit saw all rows versus train only?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect different test means: leaky **-0.107** versus train-only **-0.136** on column 0.

```python
leaky = StandardScaler().fit(df[FEATS])
z_leak = leaky.transform(test[FEATS])
clean = StandardScaler().fit(train[FEATS])
z_clean = clean.transform(test[FEATS])
print("leaky_test_z_mean", round(z_leak[:, 0].mean(), 3))
print("trainfit_test_z_mean", round(z_clean[:, 0].mean(), 3))
```

**Output**

```
leaky_test_z_mean -0.107
trainfit_test_z_mean -0.136
```

#### <font color='#c2410c'>Code Explanation</font>

- fit on all **120** rows lets test values steer $\mu$ and $\sigma$.
- fit on **96** train rows keeps test as truly unseen for statistics.
- transform still runs on test, but with train-learned parameters.

> <font color='green'>**Result**</font> Rohan's all-row fit nudged test z-scores even when neighbours looked fine.

### <font color='green'>Extending it: KNN scores under both fits</font>

> <font color='purple'>**Do leaky and clean scalers print the same KNN test accuracy?**</font>

```python
from sklearn.neighbors import KNeighborsClassifier
knn_leak = KNeighborsClassifier(n_neighbors=7).fit(leaky.transform(train[FEATS]), train["delay_flag"])
knn_clean = KNeighborsClassifier(n_neighbors=7).fit(clean.transform(train[FEATS]), train["delay_flag"])
print("knn_leak_test", round(knn_leak.score(z_leak, test["delay_flag"]), 3))
print("knn_clean_test", round(knn_clean.score(z_clean, test["delay_flag"]), 3))
```

**Output**

```
knn_leak_test 0.875
knn_clean_test 0.875
```

> <font color='green'>**Result**</font> Accuracy can match while preparation still leaked test information into $\mu$ and $\sigma$.

> <font color='#b45309'>**Common mistake**</font> Waiting for accuracy to drop before fixing a leaky scaler.

### <font color='purple'>Quiz 4</font>

**Question:** Where should `MinMaxScaler.fit` learn column min and max?

**Options:**
- A) Training rows only, before transforming validation or test
- B) Test rows so they stay near 0
- C) Random 10-row sample from the full file
- D) Whatever rows finished slowest

**Correct Answer:** A

**Explanation:**
- **A)** Correct protocol to avoid leakage.
- **B)** Test must not define scaling bounds.
- **C)** Random full-file samples still peek at test.
- **D)** Row speed is unrelated to statistics.

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did Rohan need balanced distances, scaler choice, a tree exception, and train-only fit?**</font>

Yes. Topic 1 showed **0.998** raw weight distance share, Topic 2 applied **StandardScaler** and **MinMaxScaler**, Topic 3 kept the tree at **1.0** with or without z-scores, and Topic 4 blocked test rows from entering `fit`.

> <font color="red">**🎯 Instructor Note**</font> Poll answer: call `fit` on **train rows only**, then `transform` train and test.

```python
print(int(df["delay_flag"].sum()), "delays", "of", len(df))
```

**Output**

```
76 delays of 120
```

#### <font color='#c2410c'>Code Explanation</font>

- sums delay flags for the closing slide.

### <font color='green'>Outcome</font>

| Step | Rohan before | Done today |
|:--|:-:|:-:|
| Distance check | Skipped | **0.998** raw weight share |
| Scaler choice | One vague call | z-score and min-max on train |
| Tree rule | Scaled everything | Depth-4 tree unchanged |
| Leakage guard | fit on **120** | fit on **96** train rows |

> <font color='green'>**Therefore,**</font> split first, fit scalers on train, transform train and test, scale for KNN, skip scaling for this tree, and never let test rows set $\mu$, $\sigma$, or min-max bounds.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Explain why differing feature scales distort many ML algorithms | Grams dominated **99.8%** of raw squared distance. |
| Apply standardization and min-max normalization with scikit-learn | Train z mean **0.0**, std **1.0**; min-max weight spans **0–1**. |
| Decide when scaling is required and when it is unnecessary | KNN needed rescaling; depth-4 tree did not. |
| Avoid data leakage by fitting scalers on training data only | All-row fit shifted test z mean from **-0.136** to **-0.107**. |
| **Practical value** | Pick desks can rank aisle pain honestly instead of chasing gram-sized neighbours only. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
</think>
<｜tool▁calls▁begin｜><｜tool▁call▁begin｜>
Grep