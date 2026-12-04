## <span style="color:#2F7DDE">Ensemble Learning: Gradient Boosting</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Ensemble Learning: Gradient Boosting"]
  Q["<b>The Big Question</b><br/><i>How does each new tree focus on rows the forest still mislabels?</i>"]
  CV["<b>Course use case</b><br/>Train gradient boosting on **late_flag** and compare to random forest F1"]
  RL["<b>Real-world example</b><br/>You correct spelling errors line by line instead of rereading the whole essay once"]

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

Have you ever wondered why the second model fixes only the mistakes the first missed?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**explain**</span> boosting as sequential trees that chase leftover errors.
- <span style="color:#D9660B">**differentiate**</span> bagging’s parallel trees from boosting’s stepwise corrections.
- <span style="color:#D9660B">**apply**</span> gradient boosting on train rows and score validation **late_flag**.
- <span style="color:#D9660B">**identify**</span> when boosting gains recall yet starts overfitting shallow noise.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Boosting; Gradient Boosting; Bagging vs Boosting.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Meera’s forest was stable but still missed the same COD ids.

**Gradient boosting** means trees added one after another to shrink remaining loss.

You will compare models on validation in Colab.

A <span style="color:#D9660B">**boosting**</span> means building models in order so each one fixes prior mistakes.

> <span style="color:#2F7DDE">**Think about it:**</span> Why must boosting not peek at test rows when adding trees?

---

### <span style="color:#2F7DDE">Boosting Step Puzzle</span>

Error focus after round one on three ids:

| Route | Still wrong? |
|:--|:--|
| Route | Still wrong? |
| R-3 | yes |
| R-9 | no |
| R-14 | yes |

<span style="color:#D9660B">**What you want to happen:**</span>

- Fit a booster with a modest tree count.
- Contrast validation recall with the forest.
- Stop adding trees when validation F1 falls.

Here is how it might start. You do not need to understand it yet.

```python
from sklearn.ensemble import GradientBoostingClassifier
gb = GradientBoostingClassifier(n_estimators=50)
```

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - How is the second tree’s target different from the first?
> - When does boosting overfit faster than bagging?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. Bagging trains trees in parallel. Boosting trains how?**
Hint: Picture one after another.

**2. If round one misses **R-3**, what should round two emphasise?**
Hint: Think residual errors.

**3. Validation F1 drops after tree 80. What action fits?**
Hint: Consider stopping early.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**Where did boosting beat the forest on COD recall?**</span>
>
> At which tree count did validation stop gaining?
