## <span style="color:#2F7DDE">Introduction to Classification</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Introduction to Classification"]
  Q["<b>The Big Question</b><br/><i>When should a hub predict late yes-or-no instead of counting delivery days?</i>"]
  CV["<b>Course use case</b><br/>Fit <b>logistic regression</b> on <b>72</b> train rows from a <b>120</b>-row Flipkart-style last-mile table, then read probabilities and move a cutoff on <b>24</b> validation rows"]
  RL["<b>Real-world example</b><br/>A bank texts “suspicious login?” from a score, not from guessing a rupee amount"]

  CUR ==> Q
  Q ==>|&nbsp;Used in the course&nbsp;| CV
  Q ==>|&nbsp;Seen in real life&nbsp;| RL

  classDef currSes fill:#ffe0b2,stroke:#ef6c00,color:#4e342e,stroke-width:3px
  classDef ask fill:#e3f2fd,stroke:#1565c0,color:#0d47a1,stroke-width:3px
  classDef val fill:#e8f5e9,stroke:#2e7d32,color:#1b5e20

  class CUR currSes
  class Q ask
  class CV,RL val

  linkStyle default stroke-width:3px
```

---

### <span style="color:#2F7DDE">What You'll Learn</span>

Have you ever seen an alert fire for everyone, or for no one, because someone picked the wrong cutoff on a score?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Frame**</span> tasks where the target is a **category** like **late_flag**, not a day count.
- <span style="color:#D9660B">**Fit**</span> a **logistic regression** classifier on train features and read **predict_proba** outputs.
- <span style="color:#D9660B">**Move**</span> the decision threshold and see how many rows flip to “late.”
- <span style="color:#D9660B">**Contrast**</span> when **LinearRegression** on **delivery_days** fits better than a late classifier.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Classification, Logistic Regression, Probabilities, Thresholds.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

You already split the same hub export, scaled features on train only, and graded day predictions with MAE and R² on validation. The ops lead now wants a **late banner** for riders, not another average-days chart.

A <span style="color:#D9660B">**classification**</span> target is a label bucket such as on-time versus late, not a number you average like delivery days.

Logistic regression turns feature rows into **probabilities** first; only after you pick a cutoff do you get hard 0/1 flags.

> <span style="color:#2F7DDE">**Think about it:**</span> To catch **more** late shipments, should you **raise** or **lower** the probability cutoff?

---

### <span style="color:#2F7DDE">Late Alert Lane Snapshot</span>

| Desk question | Model family | Column you predict |
|:--|:--|:--|
| How many days until delivery? | Linear regression | delivery_days |
| Will this shipment be late? | Logistic regression | late_flag (probability → flag) |

<span style="color:#D9660B">**Wonder about this:**</span> Can two shipments share the same predicted days but different late probabilities?

---

### <span style="color:#2F7DDE">Before the Live Session</span>

Open **Google Colab**, upload **`data/flipkart_last_mile.csv`**, and skim **distance_km**, **weight_kg**, **is_cod**, **delivery_days**, and **late_flag**.

Have **pandas** and **scikit-learn** available—the same stack you used for regression fits.

Bring one guess for the poll: to flag more lates, **raise** or **lower** the cutoff?