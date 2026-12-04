## <span style="color:#2F7DDE">Decision Trees and Overfitting</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Decision Trees and Overfitting"]
  Q["<b>The Big Question</b><br/><i>How do yes-no rules on distance split late routes without memorising noise?</i>"]
  CV["<b>Course use case</b><br/>Train a decision tree on **late_flag** and cap depth on train rows"]
  RL["<b>Real-world example</b><br/>You play twenty questions to guess a snack by yes-no clues"]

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

Have you ever wondered why a perfect train score fails on next week’s routes?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**explain**</span> how each tree split picks a feature cut for **late_flag**.
- <span style="color:#D9660B">**demonstrate**</span> fitting and plotting a shallow tree on train shipments.
- <span style="color:#D9660B">**identify**</span> overfitting when train recall beats validation recall by a wide gap.
- <span style="color:#D9660B">**interpret**</span> leaf rules as plain hub sentences planners can audit.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Decision Trees; Splits; Overfitting; Interpretability.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Meera trained a deep tree that scored every train row right.

Validation COD lanes still failed.

A **decision tree** means nested if-then rules from feature cuts to a label.

A <span style="color:#D9660B">**overfitting**</span> means memorising train quirks that do not repeat on new routes.

> <span style="color:#2F7DDE">**Think about it:**</span> Would you trust a tree with one leaf per train row?

---

### <span style="color:#2F7DDE">Tree Rule Puzzle</span>

Plain-language splits from a shallow tree:

| Rule | Prediction |
|:--|:--|
| Rule | Prediction |
| km &gt; 40 | late |
| km ≤ 40 and COD | late |
| else | on time |

<span style="color:#D9660B">**What you want to happen:**</span>

- Draw one split on distance for planners.
- Limit depth and compare validation recall.
- Read one leaf as a spoken rule.

Here is how it might start. You do not need to understand it yet.

```python
from sklearn.tree import DecisionTreeClassifier
tree = DecisionTreeClassifier(max_depth=3)
```

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - What happens to leaves when depth is unlimited?
> - Why are trees quick to read but quick to overfit?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. Train recall 1.0 and validation recall 0.5 suggests what?**
Hint: Name the failure mode.

**2. Is distance a strong first split for **late_flag**?**
Hint: Think which feature separates classes.

**3. Would pruning change leaf count?**
Hint: Picture shallower branches.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**What max depth keeps COD recall high without memorising ids?**</span>
>
> Which feature would you split first on your train slice?
