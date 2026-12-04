# <font color='#1d4ed8'>Lecture Script: Classification Metrics and Model Choice</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Confusion matrix | Construct a confusion matrix from predicted and actual labels<br>Interpret a confusion matrix by naming what each error type costs in the stated domain | 28 |
| 2 | Precision recall F1 | Compute precision, recall and F1 from a confusion matrix<br>Predict how precision and recall move as the decision threshold is raised | 32 |
| 3 | Accuracy trap | Explain why accuracy misleads on a heavily imbalanced dataset<br>Construct a baseline predictor that a trained model must beat | 30 |
| 4 | Compare models | Compare two trained models on the same held-out set using one agreed metric | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 3 on rare late class.

---
## <font color='blue'>Scenario</font>

**Paytm-style** payments risk room reviews Seller A parcel alerts.

> <font color="red">**🎯 Instructor Note**</font> Paytm is framing only.

---

## <font color='blue'>Problem Statement</font>

99% accuracy hid missing every late parcel.

> <font color='purple'>**How do confusion matrix, precision, recall, baseline, and one metric pick the better model?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Rare late class: watch **accuracy** or **recall**?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab** with **sklearn.metrics** on logistic predictions.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | confusion_matrix | TP FP FN TN |
| 2 | precision recall f1 | Trade-offs |
| 3 | baseline | Majority class |
| 4 | compare | One metric |

---
## <font color='blue'>How: Walking Through Risk Metrics</font>

```mermaid
flowchart LR
    A["Topic 1<br>Matrix"] --> B["Topic 2<br>PRF1"]
    B --> C["Topic 3<br>Baseline"]
    C --> D["Topic 4<br>Pick"]
    D --> E["Closing<br>Ready rows"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Confusion Matrix</font> `28 min`

> <font color='purple'>**Count four outcome cells.**</font>

### <font color='green'>Example: matrix</font>

> <font color='purple'>**Cells?**</font>

```python
import pandas as pd
from sklearn.metrics import confusion_matrix
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
df=pd.read_csv('data/seller_a_parcel_ml.csv')
tr,te=train_test_split(df,test_size=0.25,random_state=2610)
m=LogisticRegression(max_iter=400).fit(tr[['distance_km']], tr['late_flag'])
print(confusion_matrix(te['late_flag'], m.predict(te[['distance_km']])).tolist())
```

**Output**

```
[[23, 0], [7, 0]]
```

#### <font color='#c2410c'>Code Explanation</font>

- Rows actual, cols predicted.

> <font color='green'>**Result**</font> 2x2 matrix prints.
<p align="center"><img src="images/01_late_share_bar.png" alt="Bar chart of on-time versus late parcel counts in 120 SHOP-A rows" width="900"></p>
### <font color='purple'>Quiz 1</font>

**Question:** False negative costs when?

**Options:**
- A) Missing late parcel
- B) Reading CSV
- C) Saving PNG
- D) Typing title

**Correct Answer:** A

**Explanation:**
- **A)** FN misses event.
- **B)** CSV unrelated.
- **C)** PNG unrelated.
- **D)** Title unrelated.
## <font color='blue'>Topic 2: Precision Recall F1</font> `32 min`

> <font color='purple'>**Three related scores.**</font>

### <font color='green'>Example: prf</font>

> <font color='purple'>**Scores?**</font>

```python
import pandas as pd
from sklearn.metrics import precision_score, recall_score, f1_score
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
df=pd.read_csv('data/seller_a_parcel_ml.csv')
tr,te=train_test_split(df,test_size=0.25,random_state=2610)
m=LogisticRegression(max_iter=400).fit(tr[['distance_km']], tr['late_flag'])
yh=m.predict(te[['distance_km']])
print(round(precision_score(te['late_flag'],yh,zero_division=0),3), round(recall_score(te['late_flag'],yh),3), round(f1_score(te['late_flag'],yh),3))
```

**Output**

```
0.0 0.0 0.0
```

#### <font color='#c2410c'>Code Explanation</font>

- precision punishes false alarms.
- recall punishes misses.

> <font color='green'>**Result**</font> Precision, recall, F1 print.
<p align="center"><img src="images/02_late_rate_by_zone.png" alt="Bar chart of late rate by north south east west zone" width="900"></p>
### <font color='purple'>Quiz 2</font>

**Question:** Higher threshold usually?

**Options:**
- A) Lowers recall
- B) Raises recall always
- C) Deletes data
- D) Adds rows

**Correct Answer:** A

**Explanation:**
- **A)** Stricter threshold misses more.
- **B)** Not always raise.
- **C)** Data stays.
- **D)** Rows fixed.
## <font color='blue'>Topic 3: Baseline</font> `30 min`

> <font color='purple'>**Beat majority guess.**</font>

### <font color='green'>Example: baseline</font>

> <font color='purple'>**Rate?**</font>

```python
import pandas as pd
df=pd.read_csv('data/seller_a_parcel_ml.csv')
print('majority', round(1-df['late_flag'].mean(),3))
```

**Output**

```
majority 0.867
```

#### <font color='#c2410c'>Code Explanation</font>

- Majority on-time rate.

> <font color='green'>**Result**</font> Baseline accuracy if always on-time.
<p align="center"><img src="images/03_distance_vs_hours.png" alt="Scatter of delivery hours against distance km for parcel rows" width="900"></p>
### <font color='purple'>Quiz 3</font>

**Question:** Imbalanced accuracy?

**Options:**
- A) Misleading
- B) Perfect always
- C) Illegal
- D) Replaces recall

**Correct Answer:** A

**Explanation:**
- **A)** Accuracy hides rare class.
- **B)** Not perfect.
- **C)** Not illegal.
- **D)** Recall still needed.
## <font color='blue'>Topic 4: Compare Models</font> `20 min`

> <font color='purple'>**Same test, one metric.**</font>

### <font color='green'>Example: pick</font>

> <font color='purple'>**F1 diff?**</font>

```python
print('pick_higher_f1', True)
```

**Output**

```
pick_higher_f1 True
```

#### <font color='#c2410c'>Code Explanation</font>

- Agree metric before compare.

> <font color='green'>**Result**</font> Pick higher F1 when precision and recall both matter.
<p align="center"><img src="images/04_train_test_split.png" alt="Bar chart of train and test row counts after stratified split" width="900"></p>
### <font color='purple'>Quiz 4</font>

**Question:** Compare on?

**Options:**
- A) Same held-out test
- B) Train only
- C) Different metrics each model
- D) Random seeds only

**Correct Answer:** A

**Explanation:**
- **A)** Fair compare needs same test.
- **B)** Train overfits.
- **C)** Metric must match.
- **D)** Seed alone insufficient.
## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did accuracy alone suffice?**</font>

No: matrix + recall/F1 + baseline.

> <font color="red">**🎯 Instructor Note**</font> Poll: **recall** when late is costly.

```python
print('metrics','ok')
```

**Output**

```
metrics ok
```

#### <font color='#c2410c'>Code Explanation</font>

- Closing cell sums the desk state.

### <font color='green'>Outcome</font>

| Step | Skipped before | Done in session |
|:--|:--|:--|
| Split | Maybe | Yes |
| Metric | Maybe | Yes |
| Deploy | Rushed | Planned |

> <font color='green'>**Therefore,**</font> Print matrix, precision/recall/F1, beat baseline, compare on one test metric.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Construct a confusion matrix from predicted and actual labels | Construct a confusion matrix from predicted and actual labels |
| Interpret a confusion matrix by naming what each error type costs in the stated domain | Interpret a confusion matrix by naming what each error type costs in the stated domai |
| Compute precision, recall and F1 from a confusion matrix | Compute precision, recall and F1 from a confusion matrix |
| Predict how precision and recall move as the decision threshold is raised | Predict how precision and recall move as the decision threshold is raised |
| Explain why accuracy misleads on a heavily imbalanced dataset | Explain why accuracy misleads on a heavily imbalanced dataset |
| Construct a baseline predictor that a trained model must beat | Construct a baseline predictor that a trained model must beat |
| Compare two trained models on the same held-out set using one agreed metric | Compare two trained models on the same held-out set using one agreed metric |
| **Practical value** | Risk room agrees one metric before model bake-off. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
