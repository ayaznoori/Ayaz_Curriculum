## <span style="color:#2F7DDE">Integrated Data Preparation Workshop</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Integrated Data Preparation Workshop"]
  Q["<b>The Big Question</b><br/><i>How do you turn a messy campus delivery export into model-ready rows without peeking at the test slice?</i>"]
  CV["<b>Course use case</b><br/>Clean <b>122</b> messy campus fresh orders, split them, engineer features, scale on train only, and save a prep log"]
  RL["<b>Real-world example</b><br/>You rewrite a lab notebook so a classmate can repeat your steps without guessing what you fixed"]

  CUR ==> Q
  Q ==>|&nbsp;Used in the course&nbsp;| CV
  Q ==>|&nbsp;Seen in real life&nbsp;| RL

  classDef currSes fill:#ef6c00,stroke:#e65100,color:#ffffff,stroke-width:3px
  classDef ask fill:#1565c0,stroke:#0d47a1,color:#ffffff,stroke-width:3px
  classDef val fill:#2e7d32,stroke:#1b5e20,color:#ffffff

  class CUR currSes
  class Q ask
  class CV,RL val

  linkStyle default stroke-width:3px
```

---

### <span style="color:#2F7DDE">What You'll Learn</span>

Have you ever wondered why a model notebook looks fine until a teammate opens the same sheet and every third row is a different type?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Run**</span> a full cleaning-and-split workflow on a messy campus fresh export before any model trains.
- <span style="color:#D9660B">**Defend**</span> why you impute missing basket totals on training rows only and drop duplicate order ids.
- <span style="color:#D9660B">**Produce**</span> a numeric feature matrix with a written prep log a peer can audit.
- <span style="color:#D9660B">**Review**</span> a classmate's preparation choices with a short rubric instead of a vague “looks okay.”

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Data Preparation Workshop, Applied Practice, Model-Ready Data.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Kavya already charted missed delivery targets and engineered date columns for the campus fresh desk. Monday she stitched every step into one notebook but skipped the messy export, fit a scaler on all rows, and handed leadership a score that looked too perfect.

A <span style="color:#D9660B">**model-ready table**</span> means every column is numeric, every statistic was learned from training rows only, and every fix is written down so someone else can repeat it.

This workshop is where split rules, encoding, and scaling meet the same **sla_miss_flag** target you have been chasing since the validation lecture.

> <span style="color:#2F7DDE">**Think about it:**</span> If your test rows quietly helped fill missing basket totals, would your teammate ever catch it from the final accuracy alone?

---

### <span style="color:#2F7DDE">Campus Fresh Prep Puzzle</span>

Below are three glimpses from the invented messy export `campus_fresh_raw_messy.csv` (full file in `data/`).

| order_id | distance_km | basket_rupees | rain_flag |
|:--------:|:-----------:|:-------------:|:---------:|
| AM0001 | 5.32 km | 249 | 0 |
| AM0003 | 4.46 | NA | yes |
| AM0005 | 2.11 | 149 | 1 |

<span style="color:#D9660B">**What you want to happen:**</span>

- One row per **order_id** after duplicates drop.
- Numeric **distance_km** without the word “km.”
- Missing basket totals filled with a rule you can explain to a peer.

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - Should the median for missing baskets use **all rows** or **train rows only**?
> - Where should **StandardScaler** learn means — before or after the train or test split?

---

### <span style="color:#2F7DDE">Think It Through</span>

You already held out test rows with seed **2615** and engineered weekday columns from order dates. Imagine you also scaled distance and basket columns using every row’s mean. The test slice would have shaped those means before you scored the tree.

If you write each fix in a prep log — dedupe count, median value, split sizes — a peer can spot leakage without rerunning your whole notebook.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**When you hand a teammate a “ready” feature matrix, what three lines in your prep log prove the test slice never trained the scalers or encoders?**</span>