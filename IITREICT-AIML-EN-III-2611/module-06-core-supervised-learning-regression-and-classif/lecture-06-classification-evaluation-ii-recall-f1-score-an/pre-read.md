## <span style="color:#2F7DDE">Classification Evaluation II: Recall, F1-Score and Metric Selection</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Classification Evaluation II"]
  Q["<b>The Big Question</b><br/><i>Which metric matches the mistake that hurts — and how do you say it on one slide?</i>"]
  CV["<b>Course use case</b><br/>Quote recall, F1, and a test-line brief on <b>24</b> held-out alerts from the same <b>120</b>-row Airtel-style prepaid table"]
  RL["<b>Real-world example</b><br/>A payment app blocks too few scams and customers lose money; the team argues about catch rate vs wrong blocks"]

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

Have you ever fixed false alarms only to learn the model still missed the fraud that cost real money?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Compute**</span> **recall** and tie it to **false negative** cost.
- <span style="color:#D9660B">**Balance**</span> **precision** and **recall** with **F1**.
- <span style="color:#D9660B">**Choose**</span> the metric that fits the business problem.
- <span style="color:#D9660B">**Report**</span> validation rule plus one **test** read like an analyst.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Recall, F1-Score, Metric Selection, Reporting.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

You already read a **confusion matrix**, named **accuracy** traps, and quoted **precision** at cutoff **0.5** on **24** validation alerts. Ops still needs a scoreboard line for **missed fraud** and one balanced number when both mistake types matter.

A <span style="color:#D9660B">**false negative**</span> means fraud cleared as legit — the customer or wallet feels the pain later.

That is the other half of classification evaluation before tree models next session.

> <span style="color:#2F7DDE">**Think about it:**</span> If only one of four fraud rows is caught at **0.5**, which metric should the risk lead quote first?

---

### <span style="color:#2F7DDE">Metric Snapshot</span>

| Desk question | Metric | Why |
|:--|:--|:--|
| Did we catch real fraud? | Recall | Penalises missed fraud |
| One balanced headline | F1 | Combines precision and recall |
| Which mistake hurts more? | Metric choice | Picks cutoff and slide title |
| Ship to leadership | Short brief | Validation rule + test **n** |

<span style="color:#D9660B">**Wonder about this:**</span> Can recall rise while precision falls — and can F1 tell you which cutoff is saner?

---