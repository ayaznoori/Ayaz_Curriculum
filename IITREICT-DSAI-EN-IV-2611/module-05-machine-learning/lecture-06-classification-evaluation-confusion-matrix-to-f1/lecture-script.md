# <font color='#1d4ed8'>Lecture Script: Classification Evaluation: Confusion Matrix to F1</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Build the matrix | Build and read a confusion matrix | 30 |
| 2 | Precision recall | Compute precision, recall, and F1, and connect each to a business cost | 28 |
| 3 | Tune threshold | Tune the decision threshold to trade precision against recall | 32 |
| 4 | Imbalanced val | Evaluate a classifier honestly on imbalanced data | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 3 drops threshold from 0.5 to 0.3 on validation only.

---
## <font color='blue'>Scenario</font>

| **Metric desk** | Validation **24** rows |
| **Model** | Logistic on distance, weight, COD |

> <font color="red">**🎯 Instructor Note**</font> Flipkart framing only; same CSV in Colab.

---

## <font color='blue'>Problem Statement</font>

Analyst Noor reported accuracy only. Ops believed all was well while four late rows hid in false negatives.

> <font color='purple'>**How do confusion matrix, precision, recall, and F1 guide threshold choice on validation?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "If false negatives are costly, tune threshold on **validation** or **test**? Options: **validation**, **test**, **train labels**." Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab**, **pandas**, **scikit-learn** metrics, **`data/flipkart_last_mile.csv`**.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | confusion_matrix | four cells |
| 2 | precision, recall | costs |
| 3 | threshold | tradeoff |
| 4 | f1_score | balance |

---
## <font color='blue'>How: Walking Through the Confusion Matrix Wall</font>

```mermaid
flowchart LR
    A["Topic 1<br>Build the matrix"] --> B["Topic 2<br>Precision recall"]
    B --> C["Topic 3<br>Tune threshold"]
    C --> D["Topic 4<br>Imbalanced val"]
    D --> E["Closing<br>Ready rows"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Build the Matrix</font> `30 min`

> <font color='purple'>**You moved a probability cutoff last session. How do true and false cells line up?**</font>

### <font color='green'>Example: confusion matrix</font>

> <font color='purple'>**What matrix list prints at 0.5?**</font>

```python
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix, precision_score, recall_score, f1_score
df = pd.read_csv("data/flipkart_last_mile.csv")
tr, va = df.iloc[:72], df.iloc[72:96]
m = LogisticRegression(max_iter=500).fit(tr[["distance_km", "weight_kg", "is_cod"]], tr["late_flag"])
p = m.predict_proba(va[["distance_km", "weight_kg", "is_cod"]])[:, 1]
pred = (p >= 0.5).astype(int)
print(confusion_matrix(va['late_flag'], pred).tolist())
```

**Output**

```
[[12, 1], [4, 7]]
```

#### <font color='#c2410c'>Code Explanation</font>

- rows are actual late_flag.
- columns are predicted late.

> <font color='green'>**Result**</font> Four cells show hits and misses.

<p align="center"><img src="images/01_cm_cells.png" alt="01 cm cells.png" width="900"></p>

### <font color='purple'>Quiz 1</font>

**Question:** False negatives mean?

**Options:**
- A) Late shipments missed
- B) Extra encoded columns
- C) Train row count
- D) High R2

**Correct Answer:** A

**Explanation:**
- **A)** FN are late rows called on-time.
- **B)** Encoding is prep.
- **C)** Counts are not FN.
- **D)** R2 is regression.
## <font color='blue'>Topic 2: Precision Recall</font> `28 min`

> <font color='purple'>**Ops hates false alarms; customers hate missed lates. Which numbers capture each?**</font>

### <font color='green'>Example: prf</font>

> <font color='purple'>**What precision, recall, and F1 print?**</font>

```python
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix, precision_score, recall_score, f1_score
df = pd.read_csv("data/flipkart_last_mile.csv")
tr, va = df.iloc[:72], df.iloc[72:96]
m = LogisticRegression(max_iter=500).fit(tr[["distance_km", "weight_kg", "is_cod"]], tr["late_flag"])
p = m.predict_proba(va[["distance_km", "weight_kg", "is_cod"]])[:, 1]
pred = (p >= 0.5).astype(int)
print(round(precision_score(va['late_flag'], pred),3), round(recall_score(va['late_flag'], pred),3), round(f1_score(va['late_flag'], pred),3))
```

**Output**

```
0.875 0.636 0.737
```

#### <font color='#c2410c'>Code Explanation</font>

- precision punishes false alarms.
- recall punishes missed lates.

> <font color='green'>**Result**</font> Precision and recall trade off on the same predictions.

<p align="center"><img src="images/02_precision_recall.png" alt="02 precision recall.png" width="900"></p>

### <font color='purple'>Quiz 2</font>

**Question:** When missing a late is costly, which metric should rise?

**Options:**
- A) Recall
- B) File size
- C) Hub count
- D) Plot dpi

**Correct Answer:** A

**Explanation:**
- **A)** Recall tracks caught lates.
- **B)** Files are storage.
- **C)** Hubs are features.
- **D)** dpi is graphics.
## <font color='blue'>Topic 3: Tune Threshold</font> `32 min`

> <font color='purple'>**Can validation recall rise when the cutoff drops?**</font>

### <font color='green'>Example: threshold trade</font>

> <font color='purple'>**What recalls at 0.5 and 0.3 print?**</font>

```python
import pandas as pd
from sklearn.linear_model import LogisticRegression
df = pd.read_csv("data/flipkart_last_mile.csv")
tr, va = df.iloc[:72], df.iloc[72:96]
m = LogisticRegression(max_iter=500).fit(tr[["distance_km", "weight_kg", "is_cod"]], tr["late_flag"])
p = m.predict_proba(va[["distance_km", "weight_kg", "is_cod"]])[:, 1]
hi = (p >= 0.5).astype(int)
lo = (p >= 0.3).astype(int)
from sklearn.metrics import recall_score
print(round(recall_score(va['late_flag'], hi),3), round(recall_score(va['late_flag'], lo),3))
```

**Output**

```
0.636 0.727
```

#### <font color='#c2410c'>Code Explanation</font>

- two thresholds on same probabilities.
- compare recall only on validation.

> <font color='green'>**Result**</font> Lower threshold raises recall at the price of more false alarms.

<p align="center"><img src="images/03_recall_threshold.png" alt="03 recall threshold.png" width="900"></p>

### <font color='purple'>Quiz 3</font>

**Question:** Where should you pick a threshold?

**Options:**
- A) Validation probabilities
- B) Final test before launch
- C) Training labels each epoch
- D) Random guess

**Correct Answer:** A

**Explanation:**
- **A)** Validation is for tuning.
- **B)** Test is final.
- **C)** Training labels overfit.
- **D)** Guessing is unsafe.
## <font color='blue'>Topic 4: Imbalanced Val</font> `20 min`

> <font color='purple'>**Half the table is late today, but what single score balances precision and recall?**</font>

### <font color='green'>Example: f1 check</font>

> <font color='purple'>**What F1 prints at 0.5?**</font>

```python
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import f1_score
df = pd.read_csv("data/flipkart_last_mile.csv")
tr, va = df.iloc[:72], df.iloc[72:96]
m = LogisticRegression(max_iter=500).fit(tr[["distance_km", "weight_kg", "is_cod"]], tr["late_flag"])
p = m.predict_proba(va[["distance_km", "weight_kg", "is_cod"]])[:, 1]
print(round(f1_score(va['late_flag'], (p>=0.5).astype(int)),3))
```

**Output**

```
0.737
```

#### <font color='#c2410c'>Code Explanation</font>

- F1 combines precision and recall.
- useful when both errors matter.

> <font color='green'>**Result**</font> F1 gives one line when neither metric alone is enough.

<p align="center"><img src="images/04_f1_score.png" alt="04 f1 score.png" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** F1 is highest when?

**Options:**
- A) Precision and recall are both strong
- B) Only accuracy on train
- C) All probabilities are 0
- D) Test rows enter training

**Correct Answer:** A

**Explanation:**
- **A)** Balance helps F1.
- **B)** Train accuracy ignores imbalance.
- **C)** Zero probabilities predict none.
- **D)** Leakage ruins scores.
## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did Noor need the matrix and recall, not accuracy alone?**</font>

Yes. Topic 1 built the matrix; Topic 3 raised recall when the threshold fell to **0.3** on validation.

> <font color="red">**🎯 Instructor Note**</font> Poll: tune on **validation**.

```python
print("metrics_reviewed", True)
```

**Output**

```
metrics_reviewed True
```

#### <font color='#c2410c'>Code Explanation</font>

- review complete.

### <font color='green'>Outcome</font>

| View | Hides misses | Shows misses |
|:--|:-:|:-:|
| Accuracy only | Often | Matrix + recall |

> <font color='green'>**Therefore,**</font> Noor should read the **confusion matrix**, tune threshold on **validation**, and track **recall** when late misses are costly.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Build and read a confusion matrix | Matrix lists TP TN FP FN. |
| Compute precision, recall, and F1, and connect each to a business cost | Precision and recall map to business costs. |
| Tune the decision threshold to trade precision against recall | Threshold trades precision for recall. |
| Evaluate a classifier honestly on imbalanced data | F1 balances both on imbalanced data. |
| **Practical value** | Wall dashboards should show recall alongside accuracy. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
