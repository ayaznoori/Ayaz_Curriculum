## <span style="color:#2F7DDE">Hyperparameter Tuning: Grid and Randomized Search</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Hyperparameter Tuning: Grid and Randomized Search"]
  Q["<b>The Big Question</b><br/><i>How do you search depth and leaf size without trusting one lucky train week?</i>"]
  CV["<b>Course use case</b><br/>Grid-search a forest on <b>margin_call_flag</b> with five-fold CV F1"]
  RL["<b>Real-world example</b><br/>You try three oven temperatures before baking a cake, not one guess"]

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

Have you ever wondered why two models with the same code print different scores after you change only one number in the constructor?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**distinguish**</span> weights the model learns from knobs you set before `fit`, such as **max_depth**.
- <span style="color:#D9660B">**tune**</span> a random forest with **GridSearchCV** and cross-validated F1 on **120** account rows.
- <span style="color:#D9660B">**apply**</span> **RandomizedSearchCV** when listing every combo would need hundreds of fits.
- <span style="color:#D9660B">**budget**</span> tuning time by checking how much CV F1 improves per extra combo.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Hyperparameters; Grid Search; Randomized Search; Tuning Strategy.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Karan's desk flagged calm accounts after he copied **max_depth=12** from a strong train week on forests and boosters.

A <span style="color:#D9660B">**hyperparameter**</span> is a setting you choose before training, such as tree depth or the number of trees.

You already averaged **k-fold** scores when picking depth on fiber churn; today you let scikit-learn try a grid and report the CV winner on a Zerodha-style margin file.

> <span style="color:#2F7DDE">**Think about it:**</span> Why is one train F1 a weak judge for knobs that control model complexity?

---

### <span style="color:#2F7DDE">Margin Knob Puzzle</span>

Three candidate forest settings for campus accounts:

| Label | max_depth | min_samples_leaf |
|:--|:-:|:-:|
| A | 3 | 5 |
| B | 8 | 1 |
| C | 12 | 1 |

<span style="color:#D9660B">**What you want to happen:**</span>

- Score every row with cross-validated F1, not train F1 alone.
- Pick the combo with the best mean fold score.
- Stop searching when wider grids barely lift F1.

Here is how a grid search might start. You do not need to understand every line yet.

```python
from sklearn.model_selection import GridSearchCV
GridSearchCV(estimator=forest, param_grid=grid, scoring="f1", cv=5)
```

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - Why multiply combo count by fold count to get total fits?
> - When does randomized search beat listing every combo?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. Which row in the table is a hyperparameter pair, not a learned split rule?**
Hint: Look for constructor settings.

**2. Nine grid combos with five folds each — how many fits is that?**
Hint: Multiply combos by folds.

**3. A wide grid needs six hundred fits. What tool samples a subset instead?**
Hint: Name starts with “Randomized”.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**When do you stop adding knobs to the grid?**</span>
>
> What CV F1 gain would justify another afternoon of fits for your desk?