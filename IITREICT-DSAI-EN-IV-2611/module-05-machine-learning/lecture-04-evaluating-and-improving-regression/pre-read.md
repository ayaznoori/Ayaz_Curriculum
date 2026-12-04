## <span style="color:#2F7DDE">Evaluating and Improving Regression</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Evaluating and Improving Regression"]
  Q["<b>The Big Question</b><br/><i>How do you read regression errors so Meera fixes the right weakness?</i>"]
  CV["<b>Course use case</b><br/>Score **delivery_days** with MAE, RMSE, and R-squared on validation rows"]
  RL["<b>Real-world example</b><br/>You judge a cook by burnt edges, not only the average bite temperature"]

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

Have you ever wondered why one lucky route hides a model that fails on COD lanes?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**calculate**</span> MAE, MSE, RMSE, and R-squared on validation **delivery_days**.
- <span style="color:#D9660B">**examine**</span> residual plots for curved or fan-shaped patterns on route types.
- <span style="color:#D9660B">**apply**</span> new numeric or encoded features after the feature-engineering session.
- <span style="color:#D9660B">**judge**</span> whether MAE or RMSE matches the cost of a late promise.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Regression Metrics; MAE; MSE; RMSE; R-squared; Residuals.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Meera celebrated a low average error while COD rows still landed two days late.

Residuals are the gap between promised and actual **delivery_days** per row.

You will read metrics and plots in Colab on the same **120**-row shipment file.

A <span style="color:#D9660B">**residual**</span> means actual minus predicted delivery days on one shipment row.

> <span style="color:#2F7DDE">**Think about it:**</span> Does a single average error number show which lanes fail?

---

### <span style="color:#2F7DDE">Validation Error Board Puzzle</span>

Snapshot for three validation routes:

| Lane | Error (days) |
|:--|:--|
| Lane | Error (days) |
| Urban | -0.5 |
| COD hill | +2.1 |
| Hub swap | +1.8 |

<span style="color:#D9660B">**What you want to happen:**</span>

- Report one MAE number for the validation slice.
- Spot a fan shape when distance grows.
- Pick the metric Meera should quote to finance.

Here is how it might start. You do not need to understand it yet.

```python
from sklearn.metrics import mean_absolute_error
mae = mean_absolute_error(y_val, pred)
```

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - When is RMSE harsher than MAE on big misses?
> - What pattern in residuals hints you need a new feature?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. Residual +2.1 means prediction was too low or too high?**
Hint: Subtract predicted from actual.

**2. R-squared near zero with low MAE—what might that mean?**
Hint: Think about variance explained.

**3. Would you trust only MAE if residuals fan out by distance?**
Hint: Picture spread growing with km.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**Which metric should finance see when two-day misses are costly?**</span>
>
> What plot would you show before adding another feature?
