# <font color='#1d4ed8'>Lecture Script: Classification Evaluation II: Recall, F1-Score and Metric Selection</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Recall and missed fraud | Compute recall and connect it to the cost of false negatives | 30 |
| 2 | F1 balance | Balance precision and recall with the F1-score | 32 |
| 3 | Pick the headline metric | Choose the right metric for a given business problem | 30 |
| 4 | Analyst-style brief | Report classifier performance the way an analyst would | 18 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 1 locks in **3** false negatives at cutoff **0.5**; Topic 3 compares precision-first vs recall-first cutoffs before the test read.

---

## <font color='blue'>Scenario</font>

| | Precision-only fraud brief (last session) | Recall and F1 brief (today) |
|:--|:--|:--|
| **Desk** | **Airtel-style** prepaid recharge risk room | Same **120** invented alerts in `data/airtel_prepaid_alerts.csv` |
| **Pain named** | **3** false alarms when the model says hold | **3** missed fraud rows when the model says all clear |
| **Question** | “When we hold, are we right?” | “When fraud is real, do we catch it?” |

> <font color="red">**🎯 Instructor Note**</font> Airtel is only the setting; alerts are invented for teaching. Upload `data/` in **Google Colab**. Fixed run date **4 December 2026**. Train **72** rows, validation **24** (**73–96**), test **24** (**97–120**), same slices as Classification Evaluation I.

---

## <font color='blue'>Problem Statement</font>

After Karthik logged precision **0.25** on validation, leadership tightened holds and celebrated fewer false alarms. Two weeks later, wallet reversals climbed because **3** of **4** validation fraud rows still cleared at the **0.5** cutoff — and the locked **24** test alerts showed the same blind spot.

> <font color='purple'>**How do recall, F1, metric choice, and a short analyst brief catch missed fraud without hiding false-alarm cost?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: “Missed fraud is costlier than an extra hold. At cutoff **0.5**, which number should Meera watch first — **accuracy**, **precision**, or **recall**?” Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab**, **pandas**, **scikit-learn** `LogisticRegression`, `confusion_matrix`, `recall_score`, `precision_score`, and `f1_score`, plus **`data/airtel_prepaid_alerts.csv`**. You already built the validation matrix and quoted precision at **0.5**; today you add recall, F1, pick the metric that matches wallet pain, and print a one-line test brief.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | `recall_score`, FN count | Score caught fraud vs missed fraud |
| 2 | `f1_score` | One number when precision and recall trade off |
| 3 | cutoff comparison | Match metric to business cost |
| 4 | test holdout print | Ship validation rule, test read only once |

---

## <font color='blue'>How: Walking Through the Recall Scoreboard</font>

```mermaid
flowchart LR
    A["Topic 1<br>Recall"] --> B["Topic 2<br>F1"]
    B --> C["Topic 3<br>Metric choice"]
    C --> D["Topic 4<br>Reporting"]
    D --> E["Closing<br>Balanced brief"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Recall and Missed Fraud</font> `30 min`

> <font color='purple'>**Last session you named false positives. Which matrix cells measure fraud the model never held?**</font>

### <font color='green'>Example: load the alert table</font>

> <font color='purple'>**How many rows and what fraud rate print?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **120** rows and fraud rate near **0.16**.

```python
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix, recall_score
df = pd.read_csv("data/airtel_prepaid_alerts.csv")
tr, va, te = df.iloc[:72], df.iloc[72:96], df.iloc[96:]
f = ["amount_inr", "tenure_months", "is_night", "device_swaps_30d"]
print("rows", len(df), "fraud_rate", round(df["fraud_flag"].mean(), 3))
```

**Output**

```
rows 120 fraud_rate 0.158
```

#### <font color='#c2410c'>Code Explanation</font>

- `iloc` keeps the same **72 / 24 / 24** split as Evaluation I.
- `fraud_rate` shows fraud is rare on the full sheet.
- `te` stays locked until Topic 4.

> <font color='green'>**Result**</font> The desk works on **120** alerts with about **16%** fraud overall.

<p align="center"><img src="images/01_fraud_rate_bar.png" alt="Bar chart of fraud_flag rate near 0.16 on 120 prepaid alerts" width="900"></p>

### <font color='green'>Extending it: matrix at cutoff 0.5</font>

> <font color='purple'>**What validation confusion list prints at the default cutoff?**</font>

$$\boxed{\text{Recall}=\frac{TP}{TP+FN}}$$

```python
m = LogisticRegression(max_iter=500, random_state=2611).fit(tr[f], tr["fraud_flag"])
p_va = m.predict_proba(va[f])[:, 1]
pred = (p_va >= 0.5).astype(int)
print(confusion_matrix(va["fraud_flag"], pred).tolist())
```

**Output**

```
[[17, 3], [3, 1]]
```

#### <font color='#c2410c'>Code Explanation</font>

- Same logistic model and **0.5** cutoff as Evaluation I.
- Inner row ** [3, 1] ** is actual fraud: **3** missed (**FN**), **1** caught (**TP**).
- Outer row ** [17, 3] ** is actual legit.

> <font color='green'>**Result**</font> Three fraud alerts still clear while only one is held correctly.

<p align="center"><img src="images/02_confusion_cells_val_05.png" alt="Bar chart of TN 17 FP 3 FN 3 TP 1 on validation at cutoff 0.5" width="900"></p>

### <font color='green'>Extending it: false negatives and recall</font>

> <font color='purple'>**How many false negatives and what recall at 0.5?**</font>

```python
tn, fp, fn, tp = confusion_matrix(va["fraud_flag"], pred).ravel()
print("false_negatives", fn, "recall_at_05", round(recall_score(va["fraud_flag"], pred), 3))
```

**Output**

```
false_negatives 3 recall_at_05 0.25
```

#### <font color='#c2410c'>Code Explanation</font>

- `fn` counts costly missed fraud on validation.
- Recall **0.25** means **1** of **4** fraud rows caught.
- Low recall fits leadership’s later reversal spike.

> <font color='green'>**Result**</font> Missed fraud is the story precision alone did not emphasise.

### <font color='green'>Extending it: manual recall check</font>

> <font color='purple'>**Does TP/(TP+FN) match `recall_score`?**</font>

```python
manual_recall = round(tp / (tp + fn), 3)
print("manual_recall", manual_recall)
```

**Output**

```
manual_recall 0.25
```

#### <font color='#c2410c'>Logic Explanation</font>

- Numerator is caught fraud; denominator is all real fraud on validation.
- Each **FN** is a recharge that should have been held.

> <font color='green'>**Result**</font> Recall ties directly to the cost of false negatives.

> <font color='#b45309'>**Common mistake**</font> Quoting high accuracy while recall stays near zero on rare fraud — the matrix already showed **17** easy legit wins.

### <font color='purple'>Quiz 1</font>

**Question:** What does a false negative mean on this fraud desk?

**Options:**
- A) Legit recharge wrongly held
- B) Fraud that cleared when the model said legit
- C) Train row used in fit
- D) Night flag turned on

**Correct Answer:** B

**Explanation:**
- **A)** That is a false positive.
- **B)** FN is missed fraud — wallet pain later.
- **C)** Row placement is not a prediction error type.
- **D)** `is_night` is an input feature.

## <font color='blue'>Topic 2: F1 Balance</font> `32 min`

> <font color='purple'>**Precision punishes false alarms; recall punishes misses. What single score balances both?**</font>

### <font color='green'>Example: precision and F1 at 0.5</font>

> <font color='purple'>**What precision and F1 print at the default cutoff?**</font>

$$\boxed{\text{F1}=2\cdot\frac{\text{Precision}\cdot\text{Recall}}{\text{Precision}+\text{Recall}}}$$

```python
from sklearn.metrics import f1_score, precision_score
print("precision_at_05", round(precision_score(va["fraud_flag"], pred, zero_division=0), 3))
print("f1_at_05", round(f1_score(va["fraud_flag"], pred), 3))
```

**Output**

```
precision_at_05 0.25
f1_at_05 0.25
```

#### <font color='#c2410c'>Code Explanation</font>

- Precision and recall are both **0.25** here, so F1 matches.
- F1 is low when either side of the trade-off is weak.

> <font color='green'>**Result**</font> One F1 number flags that the desk is weak on both hold quality and catch rate.

### <font color='green'>Extending it: lower cutoff on validation</font>

> <font color='purple'>**If ops can tolerate more false alarms, what recall and F1 print at cutoff 0.06?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect recall **0.75** and F1 near **0.32** — tune only on validation, not test.

```python
CUT = 0.06
pred_lo = (p_va >= CUT).astype(int)
print("recall_at_06", round(recall_score(va["fraud_flag"], pred_lo), 3))
print("f1_at_06", round(f1_score(va["fraud_flag"], pred_lo), 3))
```

**Output**

```
recall_at_06 0.75
f1_at_06 0.316
```

#### <font color='#c2410c'>Code Explanation</font>

- `CUT` is chosen from validation probabilities only.
- Recall rises because three fraud rows now cross the line.
- F1 improves versus **0.25** even though precision will drop.

> <font color='green'>**Result**</font> F1 helps compare cutoffs when neither precision nor recall alone is enough.

<p align="center"><img src="images/03_metric_compare_cutoffs.png" alt="Grouped bar chart precision recall F1 at cutoff 0.5 versus 0.06 on validation" width="900"></p>

<p align="center"><img src="images/04_recall_f1_vs_threshold.png" alt="Line chart recall and F1 rising as validation cutoff drops toward 0.06" width="900"></p>

### <font color='purple'>Quiz 2</font>

**Question:** When precision and recall both matter, which metric should headline the slide?

**Options:**
- A) Row count in train only
- B) Mean `amount_inr`
- C) F1-score
- D) R-squared from regression

**Correct Answer:** C

**Explanation:**
- **A)** Train size does not balance errors.
- **B)** Amount is a feature, not a classifier score.
- **C)** F1 combines precision and recall.
- **D)** R² is for numeric targets.

## <font color='blue'>Topic 3: Pick the Headline Metric</font> `30 min`

> <font color='purple'>**If wallet reversals hurt more than an extra hold, which metric gets the boldest font on the slide?**</font>

### <font color='green'>Example: precision-first vs recall-first</font>

> <font color='purple'>**What precision at 0.5 and recall at 0.06 print side by side?**</font>

```python
print("precision_focus", round(precision_score(va["fraud_flag"], pred, zero_division=0), 3))
print("recall_focus", round(recall_score(va["fraud_flag"], pred_lo), 3))
```

**Output**

```
precision_focus 0.25
recall_focus 0.75
```

#### <font color='#c2410c'>Logic Explanation</font>

- **Precision-first** at **0.5** keeps false alarms in view for customer experience teams.
- **Recall-first** at **0.06** catches **3** of **4** validation fraud rows when misses are expensive.
- **F1-first** desks pick the cutoff with best validation F1 (**0.316** near **0.06**) when leadership wants balance.

> <font color='green'>**Result**</font> The business problem picks the metric; the metric picks the cutoff.

<p align="center"><img src="images/05_metric_selection_bar.png" alt="Bar chart comparing validation recall precision and F1 scores for three business goals" width="900"></p>

### <font color='green'>Extending it: name the rule before test</font>

> <font color='purple'>**Which cutoff ships to the test read in Topic 4?**</font>

#### <font color='#c2410c'>Logic Explanation</font>

- Meera writes: “If missed fraud dominates, ship recall at **`CUT=0.06`** validated on **24** rows.”
- If false alarms dominate, ship precision at **0.5** and accept recall **0.25**.
- Never tune **`CUT`** on test — test only confirms the rule once.

> <font color='green'>**Result**</font> Metric selection is a written policy, not a gut feeling.

> <font color='#b45309'>**Common mistake**</font> Maximising accuracy while fraud stays rare — the always-legit baseline still beats the model on accuracy from Evaluation I.

### <font color='purple'>Quiz 3</font>

**Question:** Leadership says one missed fraud costs five angry holds. Which metric should lead?

**Options:**
- A) Recall on holdout validation
- B) File byte size
- C) Count of numeric features
- D) Train loss only

**Correct Answer:** A

**Explanation:**
- **A)** Recall tracks caught fraud when FN are costly.
- **B)** Storage is unrelated.
- **C)** Feature count is not a quality score.
- **D)** Train loss ignores holdout mistakes.

## <font color='blue'>Topic 4: Analyst-Style Brief</font> `18 min`

> <font color='purple'>**How does an analyst report validation rule plus one honest test read in one breath?**</font>

### <font color='green'>Example: test metrics at the chosen cutoff</font>

> <font color='purple'>**What test recall and precision print at `CUT=0.06`?**</font>

```python
pred_te = (m.predict_proba(te[f])[:, 1] >= CUT).astype(int)
print("test_recall", round(recall_score(te["fraud_flag"], pred_te), 3))
print("test_precision", round(precision_score(te["fraud_flag"], pred_te, zero_division=0), 3))
```

**Output**

```
test_recall 0.667
test_precision 0.143
```

#### <font color='#c2410c'>Code Explanation</font>

- Test rows were not used to pick **`CUT`**.
- Recall **0.67** on **24** test alerts matches the recall-first policy.
- Precision **0.14** reminds ops that extra holds will appear.

> <font color='green'>**Result**</font> Analysts pair the metric that drove the rule with the holdout score.

<p align="center"><img src="images/06_split_sizes_bar.png" alt="Bar chart train 72 validation 24 test 24 alert split" width="900"></p>

### <font color='green'>Extending it: one-line brief</font>

> <font color='purple'>**What single report string prints for leadership?**</font>

```python
print("report", f"Fraud holds — validation recall {recall_score(va['fraud_flag'], pred_lo):.2f} at cutoff {CUT}; test recall {recall_score(te['fraud_flag'], pred_te):.2f} on {len(te)} alerts.")
```

**Output**

```
report Fraud holds — validation recall 0.75 at cutoff 0.06; test recall 0.67 on 24 alerts.
```

#### <font color='#c2410c'>Code Explanation</font>

- Names the metric, cutoff, validation score, and test sample size.
- Omits claiming test precision is “good” without context — ops can ask follow-up.
- Same sentence could add precision in parentheses when false alarms matter.

> <font color='green'>**Result**</font> A partner brief sounds like an analyst, not a leaderboard screenshot.

### <font color='purple'>Quiz 4</font>

**Question:** What belongs in a classifier performance note to leadership?

**Options:**
- A) Train accuracy only
- B) Hidden test labels used to tune cutoff
- C) Feature names without scores
- D) Holdout metric, cutoff, and sample size on test

**Correct Answer:** D

**Explanation:**
- **A)** Train-only scores overstate quality.
- **B)** Tuning on test leaks future information.
- **C)** Features alone do not prove quality.
- **D)** Transparent reporting names rule and holdout read.

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did Meera need more than precision after missed fraud piled up?**</font>

Yes. Topic 1 counted **3** false negatives and recall **0.25** at **0.5**; Topic 2 raised F1 to **0.316** when recall reached **0.75** at **0.06**; Topic 3 matched recall-first policy to wallet pain; Topic 4 logged test recall **0.667** on **24** locked alerts with a one-line brief.

> <font color="red">**🎯 Instructor Note**</font> Poll answer: **recall** — accuracy and precision hid missed fraud behind legit rows.

```python
print("metric_brief_ready", True)
```

**Output**

```
metric_brief_ready True
```

#### <font color='#c2410c'>Code Explanation</font>

- The desk ships matrix context, recall, F1, chosen cutoff, and one test read.

### <font color='green'>Outcome</font>

| Leadership ask | Weak reply | Analyst reply |
|:--|:-:|:-:|
| “Are we catching fraud?” | Accuracy from train | Validation recall **0.75** at **`CUT=0.06`** |
| “One number for the slide?” | Precision only | F1 **0.316** on validation at that cutoff |
| “Will it hold next week?” | Retune on all rows | Test recall **0.667** on **24** untouched alerts |

> <font color='green'>**Therefore,**</font> Meera should headline recall when false negatives are costly, use F1 when both error types matter, write the metric policy before touching test, and paste validation plus test numbers in one sentence.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Compute recall and connect it to the cost of false negatives | **3** FN and recall **0.25** at **0.5** on validation. |
| Balance precision and recall with the F1-score | F1 rises to **0.316** when recall hits **0.75** at **0.06**. |
| Choose the right metric for a given business problem | Precision-first vs recall-first maps to cutoff **0.5** vs **0.06**. |
| Report classifier performance the way an analyst would | One line: validation recall, cutoff, test recall, **n=24**. |
| **Practical value** | Fraud desks defend revenue and customers with the metric that matches the mistake that hurts. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.