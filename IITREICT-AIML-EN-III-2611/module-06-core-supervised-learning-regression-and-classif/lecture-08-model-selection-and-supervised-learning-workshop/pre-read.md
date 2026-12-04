## <span style="color:#2F7DDE">Model Selection and Supervised Learning Workshop</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Model Selection and Supervised Learning Workshop"]
  Q["<b>The Big Question</b><br/><i>How do you pick one supervised model when every notebook shows a different score?</i>"]
  CV["<b>Course use case</b><br/>Line up logistic regression and decision trees on <b>120</b> Zomato-style partner SLA rows, choose using <b>24</b> validation orders, then read out one honest test line"]
  RL["<b>Real-world example</b><br/>A sports club coach keeps two drill plans on paper and only trusts the one that still works on players who were not in Monday's practice"]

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

Have you ever watched two teammates claim victory because each one measured a different score on the same list of orders?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Compare**</span> logistic regression and decision trees on the same prepared partner table end to end.
- <span style="color:#D9660B">**Choose**</span> the winner using validation recall, not a perfect training score.
- <span style="color:#D9660B">**Refine**</span> scaling, encoding, depth, and extra columns, keeping only changes that help validation.
- <span style="color:#D9660B">**Present**</span> model choice and proof in a short structured readout for a lead.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Model Selection, Pipeline Refinement, Applied Workshop.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Ravi runs onboarding for a **Zomato-style** quick-food partner desk. He already cleaned **120** order rows, split train, validation, and test, and trained both a smooth logistic model and a branched decision tree. His slide still shouts **100%** training accuracy from the tree while missed SLA flags keep showing up on untouched orders. Leads will not approve a model because it memorised Monday's spreadsheet.

A **model selection** workshop means you score every candidate the same way on the same slices, write the rule that picks the winner, and only then open the locked test folder once.

You prepared model-ready tables in the data workshop and graded classifiers with recall and F1 — today you connect those habits into one supervised pipeline you can defend.

> <span style="color:#2F7DDE">**Think about it:**</span> If training accuracy is perfect but validation recall is lower, which number should go on the decision slide?

---

### <span style="color:#2F7DDE">Partner Scoreboard Puzzle</span>

Each row is one invented delivery order with distance, basket size, rain, zone, and whether the SLA was missed.

| Column | Sample value |
|:--|:--|
| `distance_km` | 5.32 |
| `basket_rupees` | 249 |
| `zone` | North |
| `sla_miss_flag` | 1 |

<span style="color:#D9660B">**What you want to happen:**</span>

- Compare **logistic regression** and **decision trees** on the **same** train and validation slices.
- Pick the model whose **validation recall** best matches SLA pain from missed deliveries.
- Cap tree depth after you see a train–validation gap.
- Paste one sentence with validation and test recall for leadership.

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - Would you ship the tree that scores **1.0** on train or the logistic line that looks weaker there?
> - What happens if you add a new column but validation recall drops?
> - How do you say the winner out loud without hiding the test sample size?

---

### <span style="color:#2F7DDE">Think It Through</span>

| Guess | Why it feels tempting | What the session will check |
|:--|:--|:--|
| Pick the highest training accuracy | The notebook sorts that way by default | Validation recall on **24** held-out rows |
| Always prefer the decision tree | Rules look easy to explain | Compare validation F1 when recall ties |
| Add every engineered column you can think of | More columns feels like more work done | Revert a feature if validation recall falls |
| Run test scores while tuning depth | Test feels like the “real” folder | Tune on validation; test prints once at the end |

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#D9660B">**When two models tie on business pain, what single validation number breaks the tie before you touch the test slice?**</span>

Bring your data preparation log mindset from the integrated workshop — today you attach model names and scores to that same disciplined split.