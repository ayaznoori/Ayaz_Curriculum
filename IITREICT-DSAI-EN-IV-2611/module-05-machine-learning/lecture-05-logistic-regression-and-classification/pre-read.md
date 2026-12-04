## <span style="color:#2F7DDE">Logistic Regression and Classification</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Logistic Regression and Classification"]
  Q["<b>The Big Question</b><br/><i>How does the desk turn route signals into late-or-on-time labels?</i>"]
  CV["<b>Course use case</b><br/>Fit logistic regression for **late_flag** on train rows and read probabilities"]
  RL["<b>Real-world example</b><br/>A clinic labels appointments as kept or missed from wait-time bands"]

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

Have you ever wondered why a route at 49 percent late still counts as on time?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**classify**</span> shipment problems where the target is **late_flag**, not days.
- <span style="color:#D9660B">**apply**</span> logistic regression and read predicted on-time probability per row.
- <span style="color:#D9660B">**determine**</span> how moving the cutoff changes which rows count as late.
- <span style="color:#D9660B">**compare**</span> classification with last session’s continuous **delivery_days** target.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Classification; Logistic Regression; Probabilities; Thresholds.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Meera tracked **delivery_days** until the warden asked only who will be late tomorrow.

A **probability** means the model’s score between zero and one for the late class.

You will train on **72** rows and inspect scores in Colab.

A <span style="color:#D9660B">**decision threshold**</span> means the cutoff probability where a row flips to predicted late.

> <span style="color:#2F7DDE">**Think about it:**</span> Should a 0.49 score count as late if recall matters more than precision?

---

### <span style="color:#2F7DDE">Late Flag Puzzle</span>

Three validation rows after scoring:

| Route id | P(late) |
|:--|:--|
| Route id | P(late) |
| R-88 | 0.72 |
| R-91 | 0.49 |
| R-94 | 0.51 |

<span style="color:#D9660B">**What you want to happen:**</span>

- Name the label column before fitting.
- Read probabilities without rounding to labels too soon.
- Move threshold and watch recall on COD rows.

Here is how it might start. You do not need to understand it yet.

```python
proba = clf.predict_proba(X_val)[:, 1]
labels = (proba >= 0.5).astype(int)
```

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - Why keep probabilities when the warden wants yes or no?
> - What happens to false alarms when threshold drops?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. At threshold 0.5, does **R-91** count as late?**
Hint: Compare 0.49 to the cutoff.

**2. Which column is categorical: distance or **late_flag**?**
Hint: Picture yes-no versus number.

**3. Higher threshold usually raises or lowers precision?**
Hint: Think about fewer predicted lates.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**Where would you set the threshold if each missed late costs ten calls?**</span>
>
> How is **late_flag** different from predicting **delivery_days**?
