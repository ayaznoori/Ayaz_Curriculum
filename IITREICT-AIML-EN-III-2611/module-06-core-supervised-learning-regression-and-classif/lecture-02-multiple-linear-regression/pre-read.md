## <span style="color:#2F7DDE">Multiple Linear Regression</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Multiple Linear Regression"]
  Q["<b>The Big Question</b><br/><i>When should a beauty pack desk add more than one input to the same prediction line?</i>"]
  CV["<b>Course use case</b><br/>Fit **Nykaa-style** pack minutes from distance, item count, and gift-wrap on **72** train rows, then read slopes on held-out packs"]
  RL["<b>Real-world example</b><br/>A courier partner quotes handling time from lane distance and carton count, not distance alone"]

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

Have you ever wondered why a planner’s spreadsheet adds a second column beside distance, yet the fitted line still looks fine until you add a third column that copies the second?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Extend**</span> one-feature regression to several numeric inputs on the same **pack_minutes** target.
- <span style="color:#D9660B">**Interpret**</span> each slope in minutes per unit of distance, items, or gift-wrap.
- <span style="color:#D9660B">**Spot**</span> when two size columns move together and blur coefficient meaning.
- <span style="color:#D9660B">**Compare**</span> a single-feature line against a multi-feature line on the same held-out packs.
- <span style="color:#D9660B">**Choose**</span> columns with judgement instead of dumping every export field into the fit.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Multiple Regression, Coefficients, Multicollinearity.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

You already fitted a **simple** line last session: one slope linked one input to pack minutes. Real desks rarely stop at one column. Distance, item count, and a gift-wrap flag all nudge handling time, yet two size columns may tell almost the same story. The mentor needs a multi-feature line that stays readable on **training rows only**, before the next session turns errors into MAE and RMSE scores.

A <span style="color:#D9660B">**coefficient**</span> means how many minutes the prediction moves when one input steps up by one unit while the others stay fixed.

> <span style="color:#2F7DDE">**Think about it:**</span> Which two columns in a fulfilment export might rise together when a basket grows?

---

### <span style="color:#2F7DDE">Gift-Wrap Lane Puzzle</span>

A **Nykaa-style** campus fulfilment desk lists four numbers per pack: **distance_km**, **item_count**, **units_volume_cm3**, **gift_wrap_flag**, and the target **pack_minutes**. Train on the first **72** rows; keep the last **48** for a honest check.

1. If you keep only **distance_km**, does test **R²** stay below **0.55**?
2. If **item_count** and **units_volume_cm3** correlate above **0.95** on train, what happens to their slopes when both enter the same fit?
3. Which column would you drop first so gift-wrap time stays visible?

Bring your guesses to class; the live notebook prints the rounded slopes.