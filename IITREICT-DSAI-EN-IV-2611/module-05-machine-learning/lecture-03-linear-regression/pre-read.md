## <span style="color:#2F7DDE">Linear Regression</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Linear Regression"]
  Q["<b>The Big Question</b><br/><i>How does the hub turn distance and weight into promised delivery days?</i>"]
  CV["<b>Course use case</b><br/>Fit simple and multiple lines on 72 train rows in Colab with flipkart_last_mile.csv"]
  RL["<b>Real-world example</b><br/>You sketch a straight trend on a wall chart before quoting courier dates"]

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

Have you ever wondered why one extra kilometre adds more days on long COD routes?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**explain**</span> how a straight line links distance, weight, and **delivery_days** on train rows.
- <span style="color:#D9660B">**apply**</span> simple then multiple linear regression in scikit-learn on **flipkart_last_mile.csv**.
- <span style="color:#D9660B">**interpret**</span> each slope and the intercept as rupee-free hub language for planners.
- <span style="color:#D9660B">**predict**</span> validation **delivery_days** and read error sizes on held-out rows.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Linear Regression; Coefficients; Prediction.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Planner Meera drew a trend line by eye on a wall chart.

Finance trusted the promise until long COD routes missed by two days.

You will fit the line on **72** train rows only in **Google Colab**.

A <span style="color:#D9660B">**linear regression**</span> means a straight-line rule from input numbers to one target number.

> <span style="color:#2F7DDE">**Think about it:**</span> Should slopes learn from all **120** rows or from train rows only?

---

### <span style="color:#2F7DDE">Last-Mile Line Puzzle</span>

Three invented shipments from the desk log:

| Item | Value |
|:--|:--|
| Route km | 18 |
| Parcel kg | 3.2 |
| Promised days | 4 |

<span style="color:#D9660B">**What you want to happen:**</span>

- Read how one more km changes days from the slope.
- Combine weight and distance in one multi-feature line.
- Check validation guesses against real **delivery_days**.

Here is how it might start. You do not need to understand it yet.

```python
from sklearn.linear_model import LinearRegression
lr = LinearRegression()
lr.fit(X_train, y_train)
```

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - Why fit on train rows before touching validation?
> - What does a negative slope on weight mean for planners?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. Meera fits on all **120** rows. What risk appears on new routes?**
Hint: Think about rows saved for the final check.

**2. Target is **delivery_days**. Are distance and weight labels or inputs?**
Hint: Name which column you predict.

**3. Validation error is large for COD lanes. What would you inspect first?**
Hint: Picture residual signs on a plot.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**Which feature moves **delivery_days** more on your validation slice?**</span>
>
> How would you explain that slope to Meera without saying “coefficient”?
