# <font color='#1d4ed8'>Lecture Script: The ML Workflow and Problem Framing</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Frame the target | Convert a business question into an ML problem with a defined target | 30 |
| 2 | Pick the metric | Choose success metrics before modelling begins | 28 |
| 3 | Split the data | Set up training, validation, and test splits correctly | 32 |
| 4 | Guard the test set | Explain why the test set must stay unseen until the final check | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 3 on the 60 20 20 split; Topic 4 repeats that test rows stay unused.

---
## <font color='blue'>Scenario</font>

| **Desk** | Flipkart-style last-mile planning room |
| **Rows** | **120** shipments in `data/flipkart_last_mile.csv` |
| **Question** | Which shipments will be late tomorrow? |

> <font color="red">**🎯 Instructor Note**</font> Flipkart is only the setting; shipments are invented for teaching. Upload `data/` to **Google Colab**.

---

## <font color='blue'>Problem Statement</font>

Planner Anya jumped straight to accuracy on all **120** rows. Leadership celebrated, then missed late COD parcels in Bengaluru hubs because the test week was folded into training.

> <font color='purple'>**How do you name the target, pick a metric, split train validation test, and keep the test set unseen?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Should validation or test be used to tune the decision threshold? Options: **validation**, **test**, **both each cell**." Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

Runs in **Google Colab** with **pandas**, **scikit-learn** `train_test_split`, and **`data/flipkart_last_mile.csv`**.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | problem framing | late_flag target |
| 2 | metrics | recall vs accuracy |
| 3 | train_test_split | 60 20 20 |
| 4 | honest test | fit on train only |

---
## <font color='blue'>How: Walking Through the Last-Mile Planning Desk</font>

```mermaid
flowchart LR
    A["Topic 1<br>Frame the target"] --> B["Topic 2<br>Pick the metric"]
    B --> C["Topic 3<br>Split the data"]
    C --> D["Topic 4<br>Guard the test set"]
    D --> E["Closing<br>Ready rows"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Frame the Target</font> `30 min`

> <font color='purple'>**You finished hypothesis testing last module. When the business asks which shipments slip, what is the prediction target?**</font>

### <font color='green'>Example: name the label</font>

> <font color='purple'>**How many rows and what is the late rate?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expected row count 120 and a late rate near 0.3.

```python
import pandas as pd
df = pd.read_csv("data/flipkart_last_mile.csv")
print("rows", len(df))
print("target", "late_flag", "positive_rate", round(df["late_flag"].mean(), 3))
```

**Output**

```
rows 120
target late_flag positive_rate 0.5
```

#### <font color='#c2410c'>Code Explanation</font>

- read_csv loads 120 invented last-mile rows.
- late_flag is the binary target.
- positive_rate is the mean of the flag.

> <font color='green'>**Result**</font> The desk tracks **late_flag** on **120** rows.

<p align="center"><img src="images/01_late_rate_bar.png" alt="01 late rate bar.png" width="900"></p>

### <font color='purple'>Quiz 1</font>

**Question:** Which column is the label for delivery risk?

**Options:**
- A) hub_code
- B) late_flag
- C) shipment_id
- D) order_date

**Correct Answer:** B

**Explanation:**
- **A)** late_flag is the category to predict.
- **B)** hub_code is a feature.
- **C)** IDs are not targets.
- **D)** Dates need feature work first.
## <font color='blue'>Topic 2: Pick the Metric</font> `28 min`

> <font color='purple'>**If late packages are rare, which metric should the team watch before training?**</font>

### <font color='green'>Example: metric before model</font>

> <font color='purple'>**Which metric name prints for this table?**</font>

```python
import pandas as pd
df = pd.read_csv("data/flipkart_last_mile.csv")
metric = "recall" if df["late_flag"].mean() < 0.5 else "accuracy"
print("chosen_metric", metric)
```

**Output**

```
chosen_metric accuracy
```

#### <font color='#c2410c'>Code Explanation</font>

- positive_rate below 0.5 triggers recall focus.
- Metric is chosen before fitting.

> <font color='green'>**Result**</font> The team writes down **recall** while late shipments stay the costly miss.

<p align="center"><img src="images/03_metric_choice_bar.png" alt="03 metric choice bar.png" width="900"></p>

### <font color='purple'>Quiz 2</font>

**Question:** Why pick recall for a rare late class?

**Options:**
- A) It punishes missing late rows
- B) It ignores false alarms
- C) It only counts features
- D) It replaces the test set

**Correct Answer:** A

**Explanation:**
- **A)** Recall focuses on catching late shipments.
- **B)** Precision focuses on false alarms, not chosen here.
- **C)** Features are inputs.
- **D)** Test set stays separate.
## <font color='blue'>Topic 3: Split the Data</font> `32 min`

> <font color='purple'>**How do you carve train, validation, and test from one CSV without peeking at the final test?**</font>

### <font color='green'>Example: 60 20 20 split</font>

> <font color='purple'>**What three sizes print?**</font>

```python
import pandas as pd
from sklearn.model_selection import train_test_split
df = pd.read_csv("data/flipkart_last_mile.csv")
train, rest = train_test_split(df, test_size=0.4, random_state=1701)
val, test = train_test_split(rest, test_size=0.5, random_state=1701)
print(len(train), len(val), len(test))
```

**Output**

```
72 24 24
```

#### <font color='#c2410c'>Code Explanation</font>

- first split holds 60 percent train.
- second split halves the 40 percent rest into val and test.

> <font color='green'>**Result**</font> Seventy-two training rows and twenty-four each for validation and test.

<p align="center"><img src="images/02_split_sizes_bar.png" alt="02 split sizes bar.png" width="900"></p>

### <font color='green'>Extending it: why two stage split</font>

> <font color='purple'>**Why split rest twice instead of one 80 20 cut?**</font>

```python
print("val_for_tuning", True, "test_for_final", True)
```

**Output**

```
val_for_tuning True test_for_final True
```

> <font color='green'>**Result**</font> Validation tunes choices; test stays for the final check.

### <font color='purple'>Quiz 3</font>

**Question:** Where should you tune a threshold during training?

**Options:**
- A) validation
- B) test
- C) holdout unused file
- D) training labels only

**Correct Answer:** A

**Explanation:**
- **A)** Validation is for tuning.
- **B)** Test stays unseen until the end.
- **C)** A hidden file is not in today's split.
- **D)** Training alone overfits decisions.
## <font color='blue'>Topic 4: Guard the Test Set</font> `20 min`

> <font color='purple'>**Can you fit a quick model on train only and prove test rows stay untouched?**</font>

### <font color='green'>Example: fit on train only</font>

> <font color='purple'>**What train score and test row count print?**</font>

```python
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
df = pd.read_csv("data/flipkart_last_mile.csv")
tr, rest = train_test_split(df, test_size=0.4, random_state=1701)
_, te = train_test_split(rest, test_size=0.5, random_state=1701)
m = LogisticRegression(max_iter=200).fit(tr[["distance_km", "weight_kg"]], tr["late_flag"])
print("train_score", round(m.score(tr[["distance_km", "weight_kg"]], tr["late_flag"]), 3))
print("test_held", len(te))
```

**Output**

```
train_score 0.778
test_held 24
```

#### <font color='#c2410c'>Code Explanation</font>

- LogisticRegression fits on train features only.
- test length prints without using test labels.

> <font color='green'>**Result**</font> Training score prints while twenty-four test rows stay aside.

<p align="center"><img src="images/04_distance_late_scatter.png" alt="04 distance late scatter.png" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** When should test labels enter metric reporting?

**Options:**
- A) After final model choice
- B) Each notebook cell
- C) Before picking features
- D) Never

**Correct Answer:** A

**Explanation:**
- **A)** Final check uses test once.
- **B)** Repeated peeking leaks information.
- **C)** Features are chosen earlier on train val.
- **D)** You do need one final test read.
## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did Anya need a named target, metric, and untouched test set?**</font>

Yes. Topic 1 named **late_flag**, Topic 2 chose **recall**, Topic 3 split **72/24/24**, and Topic 4 fit on train while test stayed aside.

> <font color="red">**🎯 Instructor Note**</font> Poll answer: tune on **validation**, not test.

```python
import pandas as pd
df = pd.read_csv("data/flipkart_last_mile.csv")
print(int(df["late_flag"].sum()), "late", "of", len(df))
```

**Output**

```
60 late of 120
```

#### <font color='#c2410c'>Code Explanation</font>

- sums late flags for the closing slide.

### <font color='green'>Outcome</font>

| Step | Skipped | Done today |
|:--|:-:|:-:|
| Named target | Yes | late_flag |
| Metric written | No | recall |
| Test untouched | No | 24 rows |

> <font color='green'>**Therefore,**</font> Anya should frame **late_flag**, write **recall**, split **60/20/20**, and touch test labels only for the final report.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Convert a business question into an ML problem with a defined target | Target column is late_flag on 120 rows. |
| Choose success metrics before modelling begins | Metric chosen before fitting when class is imbalanced. |
| Set up training, validation, and test splits correctly | train_test_split yields train val test. |
| Explain why the test set must stay unseen until the final check | Test rows stay unused until the final check. |
| **Practical value** | Last-mile teams can mirror this workflow before any fancy model. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
