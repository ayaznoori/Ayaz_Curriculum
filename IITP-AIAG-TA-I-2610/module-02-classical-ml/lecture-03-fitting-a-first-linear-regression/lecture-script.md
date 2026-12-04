# <font color='#1d4ed8'>Lecture Script: Fitting a First Linear Regression</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Line idea | Describe how a linear regression model maps numeric features to a continuous target<br>Describe the least-squares criterion that regression fitting minimises | 30 |
| 2 | Fit simple model | Train a simple linear regression model on one numeric feature | 32 |
| 3 | Read slope | Interpret the slope and intercept of a simple linear regression in the units of the data | 28 |
| 4 | Predict by hand | Compute a predicted value by hand from fitted coefficients and one input row | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 4 hand-multiplies slope and intercept.

---
## <font color='blue'>Scenario</font>

**Ola-style** city rides desk for Seller A **SHOP-A**: distance drives delivery hours on **120** parcel rows.

> <font color="red">**🎯 Instructor Note**</font> Ola is framing only; **Google Colab** + `data/seller_a_parcel_ml.csv`.

---

## <font color='blue'>Problem Statement</font>

Riya eyeball-fit a line through a scatterplot and missed night traffic.

> <font color='purple'>**How does least squares fit, sklearn linear regression, and coefficients hand math predict hours?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Hand guess or **fit from data**?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab**, **scikit-learn** `LinearRegression`, CSV **`data/seller_a_parcel_ml.csv`**. Workflow splits from last session stay in mind.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | y = mx + b | Map feature to target |
| 2 | LinearRegression | Least-squares fit |
| 3 | coef_, intercept_ | Slope in km units |
| 4 | multiply-add | One-row score |

---
## <font color='blue'>How: Walking Through Distance to Hours</font>

```mermaid
flowchart LR
    A["Topic 1<br>Idea"] --> B["Topic 2<br>Fit"]
    B --> C["Topic 3<br>Slope"]
    C --> D["Topic 4<br>Hand"]
    D --> E["Closing<br>Ready rows"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Line Idea</font> `30 min`

> <font color='purple'>**One numeric feature **distance_km** predicts **delivery_hours**.**</font>

### <font color='green'>Example: target shape</font>

> <font color='purple'>**Dtypes?**</font>

```python
import pandas as pd
df=pd.read_csv('data/seller_a_parcel_ml.csv')
print(df['distance_km'].dtype, df['delivery_hours'].dtype)
```

**Output**

```
float64 float64
```

#### <font color='#c2410c'>Code Explanation</font>

- Both numeric columns.

> <font color='green'>**Result**</font> Numeric feature maps to numeric target.
<p align="center"><img src="images/01_late_share_bar.png" alt="Bar chart of on-time versus late parcel counts in 120 SHOP-A rows" width="900"></p>
### <font color='purple'>Quiz 1</font>

**Question:** Least squares minimises?

**Options:**
- A) Squared errors
- B) Row count
- C) File size
- D) Color depth

**Correct Answer:** A

**Explanation:**
- **A)** Squares penalise big misses.
- **B)** Rows are not the loss.
- **C)** Files are unrelated.
- **D)** Colors are unrelated.
## <font color='blue'>Topic 2: Fit Simple Model</font> `32 min`

> <font color='purple'>**Train on distance only.**</font>

### <font color='green'>Example: fit</font>

> <font color='purple'>**Coef len?**</font>

```python
import pandas as pd
from sklearn.linear_model import LinearRegression
df=pd.read_csv('data/seller_a_parcel_ml.csv').dropna()
X=df[['distance_km']]; y=df['delivery_hours']
m=LinearRegression().fit(X,y)
print(len(m.coef_), round(m.intercept_,2))
```

**Output**

```
1 10.88
```

#### <font color='#c2410c'>Code Explanation</font>

- One feature gives one coef.
- Intercept is baseline hours.

> <font color='green'>**Result**</font> Model stores slope and intercept.
<p align="center"><img src="images/02_late_rate_by_zone.png" alt="Bar chart of late rate by north south east west zone" width="900"></p>
### <font color='purple'>Quiz 2</font>

**Question:** Fit uses?

**Options:**
- A) Training rows
- B) Test labels each cell
- C) Plot title
- D) Email subject

**Correct Answer:** A

**Explanation:**
- **A)** Fit on train data.
- **B)** Test stays sealed.
- **C)** Titles are not data.
- **D)** Email unrelated.
## <font color='blue'>Topic 3: Read Slope</font> `28 min`

> <font color='purple'>**What does slope mean in hours per km?**</font>

### <font color='green'>Example: units</font>

> <font color='purple'>**Slope?**</font>

```python
import pandas as pd
from sklearn.linear_model import LinearRegression
df=pd.read_csv('data/seller_a_parcel_ml.csv').dropna()
m=LinearRegression().fit(df[['distance_km']], df['delivery_hours'])
print(round(float(m.coef_[0]),3))
```

**Output**

```
0.855
```

#### <font color='#c2410c'>Code Explanation</font>

- coef_ is hours per km.

> <font color='green'>**Result**</font> Slope is extra hours per km.
<p align="center"><img src="images/03_distance_vs_hours.png" alt="Scatter of delivery hours against distance km for parcel rows" width="900"></p>
### <font color='purple'>Quiz 3</font>

**Question:** Intercept is?

**Options:**
- A) Hours at zero km baseline
- B) Max distance
- C) Row id
- D) Zone name

**Correct Answer:** A

**Explanation:**
- **A)** Intercept is baseline.
- **B)** Max is not intercept.
- **C)** Ids are not coef.
- **D)** Zones are categorical.
## <font color='blue'>Topic 4: Hand Predict</font> `20 min`

> <font color='purple'>**Score one parcel without predict().**</font>

### <font color='green'>Example: hand</font>

> <font color='purple'>**Hours?**</font>

```python
import pandas as pd
from sklearn.linear_model import LinearRegression
df=pd.read_csv('data/seller_a_parcel_ml.csv').dropna()
m=LinearRegression().fit(df[['distance_km']], df['delivery_hours'])
k=12.0
print(round(float(m.coef_[0]*k+m.intercept_),2))
```

**Output**

```
21.13
```

#### <font color='#c2410c'>Code Explanation</font>

- Multiply slope by km, add intercept.

> <font color='green'>**Result**</font> Hand math matches the fitted line.
<p align="center"><img src="images/04_train_test_split.png" alt="Bar chart of train and test row counts after stratified split" width="900"></p>
### <font color='purple'>Quiz 4</font>

**Question:** 12 km uses?

**Options:**
- A) coef*12+intercept
- B) intercept only
- C) coef only
- D) row index

**Correct Answer:** A

**Explanation:**
- **A)** Full line equation.
- **B)** Need both terms.
- **C)** Need intercept too.
- **D)** Index is not hours.
## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did Riya need a fitted line?**</font>

Yes: least squares slope and intercept beat eyeballing.

> <font color="red">**🎯 Instructor Note**</font> Poll: **fit from data**.

```python
print('line','ok')
```

**Output**

```
line ok
```

#### <font color='#c2410c'>Code Explanation</font>

- Closing cell sums the desk state.

### <font color='green'>Outcome</font>

| Step | Skipped before | Done in session |
|:--|:--|:--|
| Split | Maybe | Yes |
| Metric | Maybe | Yes |
| Deploy | Rushed | Planned |

> <font color='green'>**Therefore,**</font> Fit **LinearRegression**, read **coef_**, hand-check one km value.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Describe how a linear regression model maps numeric features to a continuous target | Describe how a linear regression model maps numeric features to a continuous target |
| Describe the least-squares criterion that regression fitting minimises | Describe the least-squares criterion that regression fitting minimises |
| Train a simple linear regression model on one numeric feature | Train a simple linear regression model on one numeric feature |
| Interpret the slope and intercept of a simple linear regression in the units of the data | Interpret the slope and intercept of a simple linear regression in the units of the data |
| Compute a predicted value by hand from fitted coefficients and one input row | Compute a predicted value by hand from fitted coefficients and one input row |
| **Practical value** | Seller A can quote hours from distance with one line. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
