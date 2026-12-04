## <span style="color:#2F7DDE">Classification Evaluation: Confusion Matrix to F1</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Classification Evaluation: Confusion Matrix to F1"]
  Q["<b>The Big Question</b><br/><i>How do you count late calls saved versus false alarms on imbalanced routes?</i>"]
  CV["<b>Course use case</b><br/>Build a confusion matrix for **late_flag** and tune threshold on validation"]
  RL["<b>Real-world example</b><br/>You tally quiz items as true miss, false alarm, hit, and correct reject"]

  CUR ==> Q
  Q ==>|&nbsp;Used in the course&nbsp;| CV
  Q ==>|&nbsp;Seen in real life&nbsp;| RL

  classDef currSes fill:#ef6c00,stroke:#e65100,color:#ffffff,stroke-width:3px
  classDef ask fill:#1565c0,stroke:#0d47a1,color:#ffffff,stroke-width:3px
  classDef val fill:#2e7d32,stroke:#1b5e20,color:#ffffff,stroke-width:3px

  class CUR currSes
  class Q ask
  class CV,RL val

  linkStyle default stroke-width:3px
```

---

### <span style="color:#2F7DDE">What You'll Learn</span>

Have you ever wondered why 95 percent accuracy still misses every real late route?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**trace**</span> true positive, false positive, false negative, and true negative counts from scores.
- <span style="color:#D9660B">**calculate**</span> precision, recall, and F1 for **late_flag** with hub cost language.
- <span style="color:#D9660B">**determine**</span> a threshold that trades false alarms against missed lates.
- <span style="color:#D9660B">**check**</span> classifier reports when late rows are fewer than on-time rows.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Confusion Matrix; Precision; Recall; F1; Threshold Tuning.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Meera cheered high accuracy while real lates stayed hidden in the minority class.

A **confusion matrix** means a four-box count of hits and mistakes for each label.

You will read counts from validation on the shipment table.

A <span style="color:#D9660B">**recall**</span> means share of real lates your model catches before calling.

> <span style="color:#2F7DDE">**Think about it:**</span> If missing a late costs more than one false alarm, which rate should rise?

---

### <span style="color:#2F7DDE">Late Route Tally Puzzle</span>

Validation counts after one threshold:

| Cell | Count |
|:--|:--|
| Cell | Count |
| Caught real lates | 8 |
| Missed real lates | 4 |
| False alarms | 6 |

<span style="color:#D9660B">**What you want to happen:**</span>

- Fill four boxes without using accuracy alone.
- Quote precision and recall for the late class.
- Move threshold and watch recall on COD lanes.

Here is how it might start. You do not need to understand it yet.

```python
from sklearn.metrics import confusion_matrix
tn, fp, fn, tp = confusion_matrix(y_val, pred).ravel()
```

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - Why can accuracy stay high when lates are rare?
> - When does F1 help more than precision alone?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. Missed real lates sit in which error box?**
Hint: Picture false negative for the late class.

**2. Precision uses which two counts in its fraction?**
Hint: Think predicted late that were correct.

**3. Imbalanced data means which class has fewer rows?**
Hint: Look at **late_flag** rates.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**Which threshold matches Meera if she must catch nine in ten real lates?**</span>
>
> Which box grows when threshold drops?
