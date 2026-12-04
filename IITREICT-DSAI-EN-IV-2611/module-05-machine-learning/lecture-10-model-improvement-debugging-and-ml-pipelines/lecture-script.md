# <font color='#1d4ed8'>Lecture Script: Model Improvement, Debugging and ML Pipelines</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Stop leakage | Detect and fix data leakage<br>Handle class imbalance with sensible techniques | 30 |
| 2 | Tune on validation | Tune hyperparameters with a bounded search checked on the validation set | 28 |
| 3 | Error analysis | Run error analysis to find and fix systematic mistakes | 32 |
| 4 | Pipeline object | Assemble preprocessing and modelling into a reusable scikit-learn pipeline | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 1 flags leakage corr; Topic 4 builds a two-step Pipeline.

---
## <font color='blue'>Scenario</font>

Debug checklist table: **leakage**, **weights**, **grid**, **errors**, **pipeline**.

> <font color="red">**🎯 Instructor Note**</font> Flipkart framing only.

---

## <font color='blue'>Problem Statement</font>

Tech lead Omar stuffed delivery_days into a late model and celebrated 99% train accuracy until validation collapsed and audits found leakage.

> <font color='purple'>**How do you spot leakage, balance classes, tune on validation, study errors, and pack steps into a pipeline?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Should delivery_days be a feature for late_flag? Options: **no leakage risk**, **yes always**, **only on test**." Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab**, **pandas**, **Pipeline**, **GridSearchCV**, **`data/flipkart_last_mile.csv`**.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | leakage check | drop risky cols |
| 2 | GridSearchCV | pick C |
| 3 | slice errors | FN table |
| 4 | Pipeline | scale + model |

---
## <font color='blue'>How: Walking Through the Model Debug Bench</font>

```mermaid
flowchart LR
    A["Topic 1<br>Stop leakage"] --> B["Topic 2<br>Tune on validation"]
    B --> C["Topic 3<br>Error analysis"]
    C --> D["Topic 4<br>Pipeline object"]
    D --> E["Closing<br>Ready rows"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Stop Leakage</font> `30 min`

> <font color='purple'>**Boosters overfit when labels sneak into features. Does **delivery_days** echo **late_flag**?**</font>

### <font color='green'>Example: leak check</font>

> <font color='purple'>**What correlation prints?**</font>

```python
import pandas as pd
df = pd.read_csv("data/flipkart_last_mile.csv")
leak = df["delivery_days"].corr(df["late_flag"])
print(round(float(leak), 3))
```

**Output**

```
0.702
```

#### <font color='#c2410c'>Code Explanation</font>

- high corr warns delivery_days may leak late signal.
- never train late models on future outcome columns.

> <font color='green'>**Result**</font> Leakage checks catch label information hiding in features.

<p align="center"><img src="images/01_leak_corr.png" alt="01 leak corr.png" width="900"></p>

### <font color='green'>Extending it: balance classes</font>

> <font color='purple'>**What weight ratio and first coef print with balanced weights?**</font>

```python
import pandas as pd
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.utils.class_weight import compute_class_weight
df = pd.read_csv("data/flipkart_last_mile.csv")
tr = df.iloc[:72]
cls = np.array([0, 1])
w = compute_class_weight("balanced", classes=cls, y=tr["late_flag"])
m = LogisticRegression(class_weight="balanced", max_iter=500).fit(tr[["distance_km","weight_kg","is_cod"]], tr["late_flag"])
print(round(float(w[1]/w[0]),2), round(m.coef_[0][0],4))
```

**Output**

```
1.18 0.3017
```

> <font color='green'>**Result**</font> Class weights re-balance loss for imbalanced tables.

<p align="center"><img src="images/02_class_weights.png" alt="02 class weights.png" width="900"></p>

### <font color='purple'>Quiz 1</font>

**Question:** Using delivery_days to predict late_flag is?

**Options:**
- A) Leakage risk
- B) Always required
- C) SQL syntax
- D) Plot colour

**Correct Answer:** A

**Explanation:**
- **A)** Outcome column encodes lateness.
- **B)** Not a safe feature.
- **C)** SQL unrelated.
- **D)** Colours unrelated.
## <font color='blue'>Topic 2: Tune on Validation</font> `28 min`

> <font color='purple'>**Can a tiny grid pick **C** and still score validation honestly?**</font>

### <font color='green'>Example: grid search</font>

> <font color='purple'>**What best C and validation score print?**</font>

```python
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import GridSearchCV
df = pd.read_csv("data/flipkart_last_mile.csv")
tr, va = df.iloc[:72], df.iloc[72:96]
gs = GridSearchCV(LogisticRegression(max_iter=500), {"C":[0.1,1,10]}, cv=3)
gs.fit(tr[["distance_km","weight_kg","is_cod"]], tr["late_flag"])
print(gs.best_params_["C"], round(gs.score(va[["distance_km","weight_kg","is_cod"]], va["late_flag"]),3))
```

**Output**

```
10 0.792
```

#### <font color='#c2410c'>Code Explanation</font>

- GridSearchCV tries three C values.
- validation score checks generalisation.

> <font color='green'>**Result**</font> Bounded search beats guessing hyperparameters.

<p align="center"><img src="images/03_best_c.png" alt="03 best c.png" width="900"></p>

### <font color='purple'>Quiz 2</font>

**Question:** Hyperparameter tuning should be checked on?

**Options:**
- A) Validation after search
- B) Test every iteration
- C) Random labels
- D) File names

**Correct Answer:** A

**Explanation:**
- **A)** Validation guards tuning.
- **B)** Test is final.
- **C)** Labels are real.
- **D)** Names are not metrics.
## <font color='blue'>Topic 3: Error Analysis</font> `32 min`

> <font color='purple'>**Which missed late rows share long distances?**</font>

### <font color='green'>Example: missed lates</font>

> <font color='purple'>**How many missed late rows in head and mean distance?**</font>

```python
import pandas as pd
from sklearn.linear_model import LogisticRegression
df = pd.read_csv("data/flipkart_last_mile.csv")
tr, va = df.iloc[:72], df.iloc[72:96]
m = LogisticRegression(max_iter=500).fit(tr[["distance_km","weight_kg","is_cod"]], tr["late_flag"])
p = m.predict_proba(va[["distance_km","weight_kg","is_cod"]])[:,1]
pred = (p>=0.5).astype(int)
miss = va[(va["late_flag"]==1) & (pred==0)][["distance_km","weight_kg"]].head(2)
print(len(miss), round(float(miss["distance_km"].mean()),1))
```

**Output**

```
2 8.7
```

#### <font color='#c2410c'>Code Explanation</font>

- slice false negatives on validation.
- mean distance shows pattern.

> <font color='green'>**Result**</font> Error tables turn metrics into fixes.

### <font color='purple'>Quiz 3</font>

**Question:** Error analysis should start from?

**Options:**
- A) Confusion matrix mistakes
- B) Plot title font
- C) Git branch name
- D) IDE theme

**Correct Answer:** A

**Explanation:**
- **A)** Mistakes drive fixes.
- **B)** Fonts are cosmetic.
- **C)** Branches unrelated.
- **D)** Theme unrelated.
## <font color='blue'>Topic 4: Pipeline Object</font> `20 min`

> <font color='purple'>**Can scaling and modelling live in one reusable object?**</font>

### <font color='green'>Example: sklearn pipeline</font>

> <font color='purple'>**What classifier name and step count print?**</font>

```python
import pandas as pd
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
df = pd.read_csv("data/flipkart_last_mile.csv")
tr = df.iloc[:72]
pipe = Pipeline([("sc", StandardScaler()), ("clf", LogisticRegression(max_iter=500))])
pipe.fit(tr[["distance_km","weight_kg","is_cod"]], tr["late_flag"])
print(pipe.named_steps["clf"].__class__.__name__, len(pipe.steps))
```

**Output**

```
LogisticRegression 2
```

#### <font color='#c2410c'>Code Explanation</font>

- Pipeline chains scaler then classifier.
- same object transforms and predicts.

> <font color='green'>**Result**</font> Pipelines ship prep and model together.

<p align="center"><img src="images/04_pipeline_steps.png" alt="04 pipeline steps.png" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** Pipelines help serving because?

**Options:**
- A) One call applies prep and model
- B) They delete validation
- C) They remove CSV
- D) They skip metrics

**Correct Answer:** A

**Explanation:**
- **A)** Serving needs frozen prep.
- **B)** Validation still matters.
- **C)** CSV still loads.
- **D)** Metrics still required.
## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did Omar need leakage checks and a pipeline?**</font>

Yes. Topic 1 showed **delivery_days** correlates with **late_flag**; Topic 4 chained scaler and classifier in one **Pipeline**.

> <font color="red">**🎯 Instructor Note**</font> Poll: **no** — delivery_days leaks late signal.

```python
print("pipeline_ready", True)
```

**Output**

```
pipeline_ready True
```

#### <font color='#c2410c'>Code Explanation</font>

- pipeline ready.

### <font color='green'>Outcome</font>

| Issue | Symptom | Fix |
|:--|:--|:--|
| Leakage | Too-easy train | Drop outcome cols |
| Serving drift | New scale | Pipeline object |

> <font color='green'>**Therefore,**</font> Omar should drop leaky columns, tune on **validation**, study false negatives, and ship a **Pipeline**.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Detect and fix data leakage | Correlation flags leakage. |
| Handle class imbalance with sensible techniques | Class weights address imbalance. |
| Tune hyperparameters with a bounded search checked on the validation set | GridSearchCV tunes with validation check. |
| Run error analysis to find and fix systematic mistakes | Error slices guide fixes. |
| Assemble preprocessing and modelling into a reusable scikit-learn pipeline | Pipeline bundles prep and model. |
| **Practical value** | Production handoffs include one pipeline object, not loose cells. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
