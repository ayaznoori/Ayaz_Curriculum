## <span style="color:#2F7DDE">Model Improvement, Debugging and ML Pipelines</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Model Improvement, Debugging and ML Pipelines"]
  Q["<b>The Big Question</b><br/><i>How do you stop leakage and pack preprocessing with modeling in one pipeline?</i>"]
  CV["<b>Course use case</b><br/>Grid-search a pipeline on train, tune on validation, keep test frozen"]
  RL["<b>Real-world example</b><br/>You seal exam papers before grading so answer keys never mix with practice sheets"]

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

Have you ever wondered why validation looked perfect until Monday’s live routes arrived?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**trace**</span> leakage when test statistics sneak into train features.
- <span style="color:#D9660B">**apply**</span> class weights or sampling when **late_flag** rows are fewer.
- <span style="color:#D9660B">**determine**</span> hyperparameters with grid search checked only on validation.
- <span style="color:#D9660B">**examine**</span> error slices to find COD or hub codes that fail together.
- <span style="color:#D9660B">**build**</span> one scikit-learn pipeline that chains scaling, encoding, and the model.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Leakage; Class Imbalance; Tuning; Error Analysis; Pipelines.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Meera scaled all **120** rows before splitting and cheered until test week collapsed.

A **pipeline** means one object that runs preprocess steps then the model in order.

You will assemble steps in Colab without touching the test split.

A <span style="color:#D9660B">**data leakage**</span> means using test information during training or preprocessing.

> <span style="color:#2F7DDE">**Think about it:**</span> If encoders see test categories, what breaks on Monday?

---

### <span style="color:#2F7DDE">Pipeline Seal Puzzle</span>

Split discipline on the desk:

| Set | Rows |
|:--|:--|
| Set | Rows |
| train | 72 |
| validation | 24 |
| test | 24 |

<span style="color:#D9660B">**What you want to happen:**</span>

- Fit encoders inside the pipeline on train only.
- Search depth and class weight on validation.
- Slice errors by hub code after tuning.

Here is how it might start. You do not need to understand it yet.

```python
from sklearn.pipeline import Pipeline
pipe = Pipeline([("scale", scaler), ("clf", model)])
```

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - Why must grid search never use test rows?
> - What symptom shows leakage from global scaling?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. Scaler fit on all rows before split. Is that leakage?**
Hint: Think which rows informed mean.

**2. Where do you pick hyperparameters: test or validation?**
Hint: Recall the frozen set.

**3. Pipeline.fit on train then transform val in one call—why help?**
Hint: Picture chained steps.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**Which preprocessing step caused leakage in Meera’s first notebook?**</span>
>
> What one pipeline object would you save for Monday scoring?
