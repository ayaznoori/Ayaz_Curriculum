## <span style="color:#2F7DDE">Classification Evaluation I: Confusion Matrix, Accuracy and Precision</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Classification Evaluation I"]
  Q["<b>The Big Question</b><br/><i>How do you score fraud alerts fairly after a probability cutoff?</i>"]
  CV["<b>Course use case</b><br/>Read a confusion matrix and quote accuracy and precision on <b>24</b> validation alerts from a <b>120</b>-row Airtel-style prepaid table"]
  RL["<b>Real-world example</b><br/>Your bank texts you about a suspicious payment; you want few wrong texts, but you still want real fraud caught"]

  CUR ==> Q
  Q ==>|&nbsp;Used in the course&nbsp;| CV
  Q ==>|&nbsp;Seen in real life&nbsp;| RL

  classDef currSes fill:#ff6f00,stroke:#e65100,color:#ffffff,stroke-width:3px
  classDef ask fill:#1565c0,stroke:#0d47a1,color:#ffffff,stroke-width:3px
  classDef val fill:#2e7d32,stroke:#1b5e20,color:#ffffff

  class CUR currSes
  class Q ask
  class CV,RL val

  linkStyle default stroke-width:3px
```

---

### <span style="color:#2F7DDE">What You'll Learn</span>

Have you ever seen a model praised for “high accuracy” while most rows were one easy label?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Build**</span> and **read** a **confusion matrix** on holdout alerts.
- <span style="color:#D9660B">**Compute**</span> **accuracy** and name when it **misleads**.
- <span style="color:#D9660B">**Compute**</span> **precision** and tie it to **false alarm** cost.
- <span style="color:#D9660B">**Report**</span> classifiers honestly on **imbalanced** validation data.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Confusion Matrix, Accuracy, Precision, Imbalanced Data.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

You already fit **logistic regression**, read predicted probabilities, and picked a **0.5** cutoff for yes-or-no fraud calls. A partner brief still needs a validation scoreboard that shows **which mistakes** happened — not just how many rows looked correct.

A <span style="color:#D9660B">**false positive**</span> means the model cried fraud on a legit recharge and blocked a real customer.

That scoreboard is the **evaluate** step for classification, right before recall and F1 next session.

> <span style="color:#2F7DDE">**Think about it:**</span> If almost every alert is legit, could a lazy “never hold” rule beat your model on accuracy?

---

### <span style="color:#2F7DDE">Metric Snapshot</span>

| Desk question | Metric or view | Why |
|:--|:--|:--|
| Where did calls land? | Confusion matrix | Shows all four mistake types |
| Overall correct share | Accuracy | Hides imbalance |
| Trust a “fraud” ping | Precision | Penalises false alarms |
| How rare is fraud? | Class counts on validation | Context for any single score |

<span style="color:#D9660B">**Wonder about this:**</span> Can accuracy fall while you still catch some fraud — or rise while you annoy many honest users?

---