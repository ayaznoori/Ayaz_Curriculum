## <span style="color:#2F7DDE">Decision Tree Implementation</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Decision Tree Implementation"]
  Q["<b>The Big Question</b><br/><i>How do yes-no feature cuts predict late lanes without hiding the rules?</i>"]
  CV["<b>Course use case</b><br/>Fit a **DecisionTreeClassifier** on **late_flag**, compare train vs validation accuracy, cap **max_depth**"]
  RL["<b>Real-world example</b><br/>Airport security asks short yes-no questions before opening a bag"]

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

Have you ever wanted a model scoreboard that also prints the checklist behind each decision?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**explain**</span> how each tree split picks a feature cutoff for **late_flag**.
- <span style="color:#D9660B">**demonstrate**</span> fitting a tree and printing its text shape on train lanes.
- <span style="color:#D9660B">**control**</span> **max_depth** and describe how validation accuracy moves.
- <span style="color:#D9660B">**interpret**</span> nodes as plain hub sentences planners can audit.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Decision Trees; Splits; Tree Depth; Interpretability.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

You already scored classifiers with confusion matrices, precision, recall, and F1 on prepaid alerts. Hub planners now ask for **readable if-then rules** on parcel lanes, not only a probability cutoff.

A **decision tree** means nested yes-no questions on features until a leaf picks the label.

> <span style="color:#2F7DDE">**Think about it:**</span> Would you paste a rule wall that needs Python to decode?

---

### <span style="color:#2F7DDE">Warm-Up Checklist</span>

| Check | You are ready if… |
|:--|:--|
| Slices | You can name **72** train rows and **24** validation rows on a **120**-row CSV |
| Labels | You know **late_flag** is 0 or 1 |
| Toolkit | You have used **Google Colab**, **pandas**, and **scikit-learn** models before |
| Metrics | You remember accuracy can mislead but still tracks share correct |

---

### <span style="color:#2F7DDE">Come Prepared</span>

Upload **`data/delhivery_lane_manifest.csv`** beside your notebook. Skim the column names **distance_km**, **weight_kg**, **is_cod**, and **late_flag** so tree splits land in familiar units.