## <span style="color:#2F7DDE">Ensemble Learning: Random Forests</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Ensemble Learning: Random Forests"]
  Q["<b>The Big Question</b><br/><i>How do noisy trees vote together into one stable late-route score?</i>"]
  CV["<b>Course use case</b><br/>Train a random forest on **late_flag** and read feature importances"]
  RL["<b>Real-world example</b><br/>You ask five friends for movie picks and take the majority vote"]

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

Have you ever wondered why one weird tree stops deciding alone?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**explain**</span> how a forest averages votes from trees built on random row samples.
- <span style="color:#D9660B">**describe**</span> bagging as different bootstrap samples per tree.
- <span style="color:#D9660B">**compare**</span> random forest validation recall with a single deep tree.
- <span style="color:#D9660B">**examine**</span> feature importances and what they cannot prove about causality.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Ensemble Learning; Bagging; Random Forests; Feature Importance.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Meera’s lone deep tree swung with one odd COD week.

A **random forest** means a crowd of trees trained on row subsamples that vote by majority.

You will fit in Colab on the same shipment file.

A <span style="color:#D9660B">**bagging**</span> means training each tree on a different random sample of rows.

> <span style="color:#2F7DDE">**Think about it:**</span> Why might ten medium trees beat one giant tree on new routes?

---

### <span style="color:#2F7DDE">Forest Vote Puzzle</span>

Three trees vote late or on time for route **R-12**:

| Tree | Vote |
|:--|:--|
| Tree | Vote |
| Tree A | late |
| Tree B | on time |
| Tree C | late |

<span style="color:#D9660B">**What you want to happen:**</span>

- Train a forest with more than fifty trees.
- Compare validation F1 to the single tree.
- List top importances for distance and weight.

Here is how it might start. You do not need to understand it yet.

```python
from sklearn.ensemble import RandomForestClassifier
rf = RandomForestClassifier(n_estimators=100)
```

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - Why sample rows with replacement?
> - Can high importance mean a feature causes lates?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. Two of three trees say late. What is the forest label?**
Hint: Think majority vote.

**2. Bagging differs from boosting because each tree sees what?**
Hint: Focus on row sampling.

**3. Single tree overfits. Does the forest usually generalize more stably?**
Hint: Picture averaged votes.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**At what tree count did validation F1 stop improving?**</span>
>
> Which feature ranked first and does that match hub stories?
