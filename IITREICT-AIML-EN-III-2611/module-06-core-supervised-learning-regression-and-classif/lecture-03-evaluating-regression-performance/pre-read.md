## <span style="color:#2F7DDE">Evaluating Regression Performance</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Evaluating Regression Performance"]
  Q["<b>The Big Question</b><br/><i>How do you score a delivery-days line fairly on held-out shipments?</i>"]
  CV["<b>Course use case</b><br/>Grade simple and multiple regression fits on <b>24</b> validation rows from a <b>120</b>-row Flipkart-style last-mile table"]
  RL["<b>Real-world example</b><br/>A cab app shows riders an average wait, but ops pays per-minute penalties from absolute misses, not squared ones"]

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

Have you ever seen a slide cheer a tiny training error while customers still waited longer than the promise?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Measure**</span> validation error with **MAE**, **MSE**, and **RMSE** in day units.
- <span style="color:#D9660B">**Read**</span> **R-squared** and name what it cannot prove.
- <span style="color:#D9660B">**Pick**</span> the metric that matches how the business pays for a miss.
- <span style="color:#D9660B">**Inspect**</span> residual spread and bias before trusting a line.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Regression Metrics, MAE, MSE, RMSE, R-squared, Residuals.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

You already fit a one-feature line, then a two-feature line, on the same campus hub export. A partner deck still needs one honest scoreboard on **validation** rows only — not the fits you used to train.

A <span style="color:#D9660B">**residual**</span> means actual minus predicted delivery days on one shipment row.

That scoreboard sits in the **evaluate** step of the ML workflow, right before classification topics next week.

> <span style="color:#2F7DDE">**Think about it:**</span> Which error size would you quote if the contract fines **per late day**, not per squared day?

---

### <span style="color:#2F7DDE">Metric Choice Snapshot</span>

| Business question | Metric that fits | Why |
|:--|:--|:--|
| Average late days on validation | MAE | Same units as the target |
| Penalise a few huge misses more | MSE / RMSE | Squaring blows up outliers |
| Share of variance explained | R² | Unitless summary, not a fine |

<span style="color:#D9660B">**Wonder about this:**</span> Can R² rise while residuals still show a tilt against predicted days?

---