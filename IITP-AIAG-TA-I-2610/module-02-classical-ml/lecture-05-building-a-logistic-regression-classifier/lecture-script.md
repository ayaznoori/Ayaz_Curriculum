# <font color='#1d4ed8'>Lecture Script: Building a Logistic Regression Classifier</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Positive class | Identify the positive class in a stated binary classification problem<br>Explain the role of the sigmoid function in mapping a linear score to a probability | 30 |
| 2 | Train classifier | Train a logistic regression model for a binary target | 30 |
| 3 | Odds and coef | Explain odds as the ratio of the chance an event happens to the chance it does not<br>Interpret a logistic regression coefficient as a change in log-odds for the positive class | 32 |
| 4 | Hand probability | Compute a predicted probability from logistic regression coefficients for one input row | 18 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 1 defines late_flag=1 as positive.

---
## <font color='blue'>Scenario</font>

**Airtel-style** prepaid wallet desk flags risky parcels for Seller A **SHOP-A**.

> <font color="red">**🎯 Instructor Note**</font> Airtel is framing only.

---

## <font color='blue'>Problem Statement</font>

The desk flipped label order and chased on-time parcels instead of late ones.

> <font color='purple'>**How do sigmoid, odds, and coefficients yield late probability?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Positive class is **late_flag=1** or **0**?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab** with **LogisticRegression** on `data/seller_a_parcel_ml.csv`.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | classes_ | Positive label |
| 2 | sigmoid | Probability |
| 3 | coef_ | Log-odds shift |
| 4 | manual math | Hand check |

---
## <font color='blue'>How: Walking Through Late Risk Desk</font>

```mermaid
flowchart LR
    A["Topic 1<br>Label"] --> B["Topic 2<br>Fit"]
    B --> C["Topic 3<br>Odds"]
    C --> D["Topic 4<br>Hand"]
    D --> E["Closing<br>Ready rows"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Positive Class</font> `30 min`

> <font color='purple'>**Which label is the event we chase?**</font>

### <font color='green'>Example: sigmoid demo</font>

> <font color='purple'>**Prob at 0?**</font>

```python
import math
print(round(1/(1+math.exp(0)),3))
```

**Output**

```
0.5
```

#### <font color='#c2410c'>Code Explanation</font>

- Sigmoid maps score to 0-1.

> <font color='green'>**Result**</font> Score 0 maps to probability 0.5.
<p align="center"><img src="images/01_late_share_bar.png" alt="Bar chart of on-time versus late parcel counts in 120 SHOP-A rows" width="900"></p>
### <font color='purple'>Quiz 1</font>

**Question:** Positive class here?

**Options:**
- A) late_flag=1
- B) parcel_id
- C) zone text
- D) shop_code

**Correct Answer:** A

**Explanation:**
- **A)** Late is the event.
- **B)** Id is not class.
- **C)** Zone is feature.
- **D)** Shop constant.
## <font color='blue'>Topic 2: Train Classifier</font> `30 min`

> <font color='purple'>**Fit on train split.**</font>

### <font color='green'>Example: fit</font>

> <font color='purple'>**Prob?**</font>

```python
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
df=pd.read_csv('data/seller_a_parcel_ml.csv')
tr,te=train_test_split(df,test_size=0.25,random_state=2610)
m=LogisticRegression(max_iter=400).fit(tr[['distance_km','cash_on_delivery']], tr['late_flag'])
print(m.classes_[1], round(m.predict_proba([[18.0,1]])[0,1],3))
```

**Output**

```
1 0.269
```

#### <font color='#c2410c'>Code Explanation</font>

- predict_proba gives late chance.

> <font color='green'>**Result**</font> Probability prints for COD distance row.
<p align="center"><img src="images/02_late_rate_by_zone.png" alt="Bar chart of late rate by north south east west zone" width="900"></p>
### <font color='purple'>Quiz 2</font>

**Question:** Logistic outputs?

**Options:**
- A) Probabilities
- B) Only strings
- C) SQL tables
- D) PNG bytes

**Correct Answer:** A

**Explanation:**
- **A)** Classifier yields probs.
- **B)** Not strings only.
- **C)** SQL separate.
- **D)** PNG separate.
## <font color='blue'>Topic 3: Odds and Coef</font> `32 min`

> <font color='purple'>**Coefficient shifts log-odds.**</font>

### <font color='green'>Example: odds</font>

> <font color='purple'>**Ratio?**</font>

```python
p=0.2
print(round(p/(1-p),2))
```

**Output**

```
0.25
```

#### <font color='#c2410c'>Code Explanation</font>

- Odds = p/(1-p).

> <font color='green'>**Result**</font> Odds convert probability to a ratio.
<p align="center"><img src="images/03_distance_vs_hours.png" alt="Scatter of delivery hours against distance km for parcel rows" width="900"></p>
### <font color='purple'>Quiz 3</font>

**Question:** Log-odds mean?

**Options:**
- A) Log of odds
- B) Row count
- C) File path
- D) GPU tier

**Correct Answer:** A

**Explanation:**
- **A)** Log of odds ratio.
- **B)** Not count.
- **C)** Not path.
- **D)** Not GPU.
## <font color='blue'>Topic 4: Hand Probability</font> `18 min`

> <font color='purple'>**Apply sigmoid to z.**</font>

### <font color='green'>Example: hand</font>

> <font color='purple'>**p?**</font>

```python
import pandas as pd, math
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
df=pd.read_csv('data/seller_a_parcel_ml.csv')
tr,te=train_test_split(df,test_size=0.25,random_state=2610)
m=LogisticRegression(max_iter=400).fit(tr[['distance_km']], tr['late_flag'])
z=float(m.coef_[0][0]*15+m.intercept_[0])
print(round(1/(1+math.exp(-z)),3))
```

**Output**

```
0.055
```

#### <font color='#c2410c'>Code Explanation</font>

- z = coef*x + intercept.
- Sigmoid on z.

> <font color='green'>**Result**</font> Hand probability matches API shape.
<p align="center"><img src="images/04_train_test_split.png" alt="Bar chart of train and test row counts after stratified split" width="900"></p>
### <font color='purple'>Quiz 4</font>

**Question:** Sigmoid formula?

**Options:**
- A) 1/(1+e^-z)
- B) z^2
- C) 1/z
- D) log z

**Correct Answer:** A

**Explanation:**
- **A)** Standard sigmoid.
- **B)** Square wrong.
- **C)** Inverse wrong.
- **D)** Log wrong.
## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did the desk need consistent positive class?**</font>

Yes: late_flag=1, sigmoid prob, coef log-odds.

> <font color="red">**🎯 Instructor Note**</font> Poll: **late_flag=1** positive.

```python
print('clf',1)
```

**Output**

```
clf 1
```

#### <font color='#c2410c'>Code Explanation</font>

- Closing cell sums the desk state.

### <font color='green'>Outcome</font>

| Step | Skipped before | Done in session |
|:--|:--|:--|
| Split | Maybe | Yes |
| Metric | Maybe | Yes |
| Deploy | Rushed | Planned |

> <font color='green'>**Therefore,**</font> Name positive class, fit logistic, read coef as log-odds, hand-check sigmoid.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Identify the positive class in a stated binary classification problem | Identify the positive class in a stated binary classification problem |
| Explain the role of the sigmoid function in mapping a linear score to a probability | Explain the role of the sigmoid function in mapping a linear score to a probability |
| Train a logistic regression model for a binary target | Train a logistic regression model for a binary target |
| Explain odds as the ratio of the chance an event happens to the chance it does not | Explain odds as the ratio of the chance an event happens to the chance it does not |
| Interpret a logistic regression coefficient as a change in log-odds for the positive class | Interpret a logistic regression coefficient as a change in log-odds for the positive  |
| Compute a predicted probability from logistic regression coefficients for one input row | Compute a predicted probability from logistic regression coefficients for one input r |
| **Practical value** | Risk desk reads probability before calling a parcel late. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
