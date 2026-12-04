## <span style="color:#2F7DDE">Project Workshop: Customer-Churn Predictor</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Project Workshop: Customer-Churn Predictor"]
  Q["<b>The Big Question</b><br/><i>How do you tune, compare, threshold, and rank members before a save campaign goes live?</i>"]
  CV["<b>Course use case</b><br/>End-to-end <b>Pipeline</b> on <b>120</b> Netflix-style members with tuned forest vs booster and an at-risk ranking"]
  RL["<b>Real-world example</b><br/>A gym texts members who skipped three weeks—but texting everyone who opened the app once annoys loyal regulars"]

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

Have you ever wondered why a churn model that looks great on a slide still spams happy members with “we miss you” coupons?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**build**</span> a customer churn pipeline end to end: prepare features, train, and tune models.
- <span style="color:#D9660B">**compare**</span> tuned models fairly and select one with evidence on validation rows.
- <span style="color:#D9660B">**weigh**</span> catching more churners against raising false alarms when choosing a cutoff.
- <span style="color:#D9660B">**produce**</span> a ranked list of customers most at risk of leaving.
- <span style="color:#D9660B">**present**</span> the final model choice as a structured recommendation.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Customer-Churn Predictor; Pipelines; Hyperparameter Tuning; Model Selection; Precision-Recall Trade-off; At-Risk Ranking.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Retention lead Isha reused last week's unsupervised reseller clusters on a labeled churn export and then quoted train accuracy from an untuned forest.

A <span style="color:#D9660B">**pipeline**</span> keeps preprocessing and the model in one object so every candidate sees the same scaled features.

You already grid-searched forests with cross-validated F1 on margin accounts, picked models on validation recall at the Zomato partner desk, and read precision beside recall on prepaid alerts—today you ship one churn workshop on **120** invented **Netflix India-style** members.

> <span style="color:#2F7DDE">**Think about it:**</span> Why is a probability cutoff a business choice, not just a default **0.5**?

---

### <span style="color:#2F7DDE">Save-Campaign Cutoff Puzzle</span>

Two probability cutoffs on the same validation slice:

| Cutoff | Recall on likely churners | Precision on save offers |
|:--|:-:|:-:|
| **0.25** | Higher | Lower |
| **0.55** | Lower | Higher |

<span style="color:#D9660B">**What you want to happen:**</span>

- Tune at least two model families with the same train split and preprocessing.
- Pick the winner using validation evidence, not a lucky train week.
- Slide the cutoff to balance coupons sent against churners missed.
- Rank members by `predict_proba` and paste one leadership sentence with sample sizes.

Here is how a shared prep step might look. You do not need to understand every line yet.

```python
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
Pipeline([("pre", ColumnTransformer([...])), ("clf", model)])
```

---

### <span style="color:#2F7DDE">Before You Join</span>

- Open **Google Colab** and be ready to upload `data/netflix_subscription_members.csv`.
- Install once if needed: `!pip install scikit-learn pandas`.
- Fixed run date for the script: **4 December 2026**.
- Stratified split seed **2624** yields train **72**, validation **24**, test **24** — same habit as the partner model selection workshop.