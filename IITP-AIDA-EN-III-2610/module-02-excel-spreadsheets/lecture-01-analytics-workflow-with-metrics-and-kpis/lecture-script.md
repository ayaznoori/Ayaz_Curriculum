# <font color='#1d4ed8'>Lecture Script: Analytics Workflow with Metrics and KPIs</font>

---

## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-:|:-:|:-:|
| 1 | Map the workflow and sharpen the ask | Describe the stages of an analytics workflow from business question to communicated insight<br>Rewrite a vague business request as a question the data can answer | 30 |
| 2 | Separate metrics from targets | Classify a measure as a metric or a KPI by whether it tracks a stated business objective<br>Write a metric definition stating numerator, denominator, population and time window | 32 |
| 3 | Set a dated target | Write a KPI target stating the metric, a number and a date | 28 |
| 4 | Stress-test the KPI | Evaluate a proposed KPI against being measurable, attributable and timely | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 1 is mostly discussion; Topic 2 is the definition drill; Topic 4 uses the MAT checklist aloud on two proposals.
> Keep every example on the 120-row `shop_a_returns_sample.csv` counts you compute by hand on the board.

---

## <font color='blue'>Scenario</font>

A **Flipkart-style** marketplace is reviewing Seller A before an investor call. Priya is Seller A's part-time analyst. She keeps one teaching file on her desk: `data/shop_a_returns_sample.csv` with **120** order lines. Each line shows whether the order was returned and which week it landed in. The review window on that file is fixed at weeks **9** through **12**.

Priya's job this week is not to open a new tool first. She must turn the owner's vague wish into one question the CSV can answer, write the return measure on paper, and pin a target with a date so finance can audit the slide in five minutes.

| Piece | Detail (invented for teaching) |
|:--|:--|
| Setting | Seller A's storefront on a large marketplace |
| Data file | `shop_a_returns_sample.csv` — **120** lines with `returned_flag` and `week_num` |
| Fixed review window | Weeks **9** through **12** on the file |

> <font color="red">**🎯 Instructor Note**</font> Flipkart is only the setting; do not claim it uses this data. Learners need only the printed table and the CSV row counts — no laptop required unless you demo the sheet later.

---

## <font color='blue'>Problem Statement</font>

On Monday morning Priya rushed a deck to Seller A's owner. The title slide said "returns are under control." She had divided **22** returned orders by **120** total rows and printed **18.3%**. That fraction used every row in the file, including old weeks the investors were not asking about.

At the call, investors asked about **last month** only — weeks **9** through **12** on the file. Priya opened the same CSV at lunch and counted again. In that window she found **53** orders and **29** returns. The true recent rate was **29 ÷ 53 = 54.7%**, not **18.3%**. A second slide called "customer happiness" a KPI but never named a number, a due date, or which column would prove happiness. The owner left the room with two conflicting stories and no dated target.

> <font color='purple'>**How do we walk from a vague owner request to a defined metric, a dated target, and a KPI we can defend in five minutes?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Is **return rate in weeks 9–12** measurable with the CSV alone: yes, partly, or no?" Give learners 30 seconds to respond in chat. Reveal in the Closing.

---

## <font color='blue'>What We Will Use</font>

Today you work on paper and with one **120**-row CSV so definitions stay honest before any chart or sheet runs. The workflow names the order of work; the metric definition card forces numerator and denominator in writing; a KPI adds a goal number and date; MAT is three yes-or-no checks before a slide goes out.

| Term | Plain meaning |
|:--|:--|
| Analytics workflow | Ask → prepare data → explore → model or summarise → share the answer |
| Metric | A counted or averaged measure with a clear numerator and denominator |
| KPI | A metric pinned to a business goal, a target number, and a date |
| MAT | Measurable, attributable, timely — three checks for a KPI proposal |

---

## <font color='blue'>How: Walking Through the Investor Call</font>

```mermaid
    flowchart LR
        A["Topic 1<br>Workflow<br>and sharp question"] --> B["Topic 2<br>Metric vs<br>KPI definition"]
        B --> C["Topic 3<br>Target<br>number + date"]
        C --> D["Topic 4<br>MAT<br>checklist"]
        D --> E["Closing<br>One slide<br>the owner trusts"]
        style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
style B fill:#16a34a,stroke:#15803d,color:#ffffff
style C fill:#d97706,stroke:#b45309,color:#ffffff
style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Map the Workflow and Sharpen the Ask</font> `30 min`

> <font color='purple'>**The owner said "fix returns." What is the first written question the CSV can answer?**</font>

**Fix returns** is a wish, not a question. The **analytics workflow** names the order of work so Priya does not jump straight to a percent on a slide. First she must **ask** one line the data can answer. Then she **prepares** rows in the right week window. She **explores** patterns such as return reasons. She **summarises** one number with a clear top and bottom of the fraction. Finally she **shares** one sentence the owner can read aloud.

Why the desk needs this path: Priya's **18.3%** failed at the **ask** and **prepare** steps. She never wrote which weeks counted, so the denominator became all **120** rows. A sharp ask would have named Seller A, weeks **9–12**, and the `returned_flag` column before anyone divided.

| If Priya skips… | What breaks on Seller A's desk |
|:--|:--|
| Ask | Owner hears "fix returns" and assumes the slide is ready |
| Prepare | Old weeks stay in the denominator (**120** instead of **53**) |
| Explore | Size-related reasons stay hidden |
| Summarise | Two different rates (**18.3%** vs **54.7%**) both sound official |
| Share | Investors get a title with no auditable question |

Small walkthrough with the numbers already in the file:

| Stage | What Priya writes or does | Number she should trust |
|:--|:--|:--|
| Ask | "What share of weeks **9–12** orders show a return?" | Question only — no rate yet |
| Prepare | Keep rows where `week_num` is 9, 10, 11, or 12 | **53** orders in the window |
| Explore | Count returns by reason (on the board) | **29** returns in that window |
| Summarise | Returns ÷ orders in the window | **29 ÷ 53 = 54.7%** |
| Share | One slide line with the sharp question and rate | Replaces **18.3%** from **22 ÷ 120** |

### <font color='green'>Example: stages on the desk</font>

> <font color='purple'>**Which workflow stage turns "fix returns" into a row filter for weeks 9–12?**</font>

The table below is Priya's checklist for this week. Each row names one stage and the deliverable she must have before moving on. Read the **Ask** row first: that is where the vague owner line becomes a question with a time window.

| Stage | Seller A deliverable this week |
|:--|:--|
| Ask | "What was the return rate for Seller A orders in weeks 9–12?" |
| Prepare | Filter `week_num` between 9 and 12; keep `returned_flag` |
| Explore | Compare return counts by `return_reason` |
| Model / summarise | Compute returns ÷ orders in the window |
| Share | One slide: rate, target, and gap |

The next chart shows how a **120**-minute analyst block might split across those five stages for this story. Use it to pace the room, not as a rule every project must copy.

<p align="center"><img src="images/01_workflow_stage_minutes.png" alt="Bar chart of five analytics workflow stages for Seller A with planned minutes 18 22 28 24 and 28" width="900"></p>

> <font color='green'>**Result**</font> The blue **Ask** bar sits at **18** minutes — the shortest stage, because one sharp question saves the rest of the day. **Prepare** is **22** minutes, **Explore** is **28**, **Model** is **24**, and **Share** is **28**. Explore and Share tie as the tallest bars at **28** minutes each; the five bars add to **120** minutes.

### <font color='green'>Extending it: vague vs sharp wording</font>

Owners often speak in slogans. Priya's job is to rewrite each slogan into a line that names **who**, **which weeks**, and **which column** — or to admit the file cannot answer yet.

| Owner wording | Sharp question the file answers |
|:--|:--|
| "Make customers happier" | Not answerable until you name a measurable signal |
| "Fix returns" | What return rate in which weeks? |
| "We are doing fine" | Compared to what target on what date? |

For **fix returns**, the sharp form is: "What share of Seller A orders in weeks **9–12** show `returned_flag = 1`?" That line points at **53** rows, not **120**. For **make customers happier**, the CSV has return flags, not a happiness score — Priya must either pick returns as a signal or ask for new data.

> <font color='green'>**Result**</font> The sharp ask references **weeks 9–12**, Seller A's rows in the file, and **`returned_flag`**. Without those three pieces, **18.3%** from **22 ÷ 120** will keep reappearing on slides.

### <font color='purple'>Quiz 1</font>

**Question:** Which request can the CSV answer without new columns?

**Options:**
- A) "Improve brand love across India"
- B) "What share of weeks 9–12 orders show `returned_flag = 1`?"
- C) "Predict next year's fashion trend"
- D) "Rewrite the website colours"

**Correct Answer:** B

**Explanation:**
- **A)** Wrong: the file has no brand-love score or national survey column, so the question cannot be computed from this table alone.
- **B)** Correct: the numerator is returns in the window and the denominator is orders in the window; both come from `returned_flag` and `week_num`.
- **C)** Wrong: forecasting next year's trend needs future data and models outside today's **120**-row sample.
- **D)** Wrong: website colours are a design task, not a question this order file can answer.

---

## <font color='blue'>Topic 2: Separate Metrics from Targets</font> `32 min`

> <font color='purple'>**Is "return rate" already a KPI, or only a metric until we add a goal?**</font>

A **metric** is the math written clearly: what you count on top, what you count on the bottom, for which shop rows, in which weeks. It describes the world as it was. A **KPI** is the same metric plus a **business goal**, a **target number**, and a **date** when the owner will check progress. "Return rate **54.7%**" is a metric until Priya adds "we aim for **≤ 12%** by **30 June 2026**."

Why Seller A needs the split: the investor deck called "customer happiness" a KPI, but happiness had no numerator. Return rate on the wrong denominator looked precise (**18.3%**) while still being the wrong metric for the question. Writing the definition card before the chart stops that trick.

Definition card filled for weeks **9–12**:

| Field | Seller A return rate (weeks 9–12) |
|:--|:--|
| Numerator | Orders with `returned_flag = 1` in weeks 9–12 → **29** |
| Denominator | All orders with `week_num` from 9 to 12 → **53** |
| Population | Seller A lines in `shop_a_returns_sample.csv` |
| Time window | Weeks 9–12 inclusive |
| Value | **29 / 53 = 54.7%** |

Worked walkthrough: Priya counts **29** returns and **24** kept orders in the window (**29 + 24 = 53**). The rate is returns divided by all orders in the window, not returns divided by **120**.

### <font color='green'>Example: metric definition card</font>

> <font color='purple'>**What belongs in the denominator if investors only care about weeks 9–12?**</font>

The definition card above is the example. The denominator row is the guardrail: only **53** orders, not **120**. The next chart splits those **53** orders into returned versus kept so the class can see the **29** and **24** parts before computing **54.7%**.

<p align="center"><img src="images/02_return_rate_weeks_9_12.png" alt="Bar chart for Seller A weeks 9 to 12 showing 29 returned orders and 24 kept orders out of 53" width="900"></p>

> <font color='green'>**Result**</font> The red **Returned** bar reaches **29** orders on the vertical axis. The green **Kept** bar reaches **24** orders. Together they sum to **53** orders in weeks **9–12**, matching the denominator on the definition card.

### <font color='green'>Extending it: metric or KPI?</font>

Slides often label numbers as KPIs when they are only metrics. Priya classifies each line before the investor call.

| Label on slide | Metric or KPI? | Why |
|:--|:-:|:-:|
| "Return rate 18.3% (all 120 rows)" | Metric only | No target or date; wrong window still makes it a weak metric |
| "Return rate ≤ 12% by 30 June 2026" | KPI | Goal number and deadline on the same measure |
| "Count of size returns" | Metric | Tracks one reason, not tied to goal |

**18.3%** from **22 ÷ 120** is a metric without a goal — and it uses the wrong denominator for the investor question. **Return rate ≤ 12% by 30 June 2026** adds the owner's objective and review moment, so it qualifies as a KPI once the metric definition card matches weeks **9–12**.

### <font color='purple'>Quiz 2</font>

**Question:** What turns a metric into a KPI?

**Options:**
- A) Bigger font on the slide
- B) A business target number and a review date on the same metric
- C) Renaming the CSV file
- D) Adding a company logo

**Correct Answer:** B

**Explanation:**
- **A)** Wrong: larger type makes a number visible; it does not state what the owner wants to achieve or when they will check.
- **B)** Correct: a KPI ties one defined metric to a target value and a date, such as **≤ 12%** by **30 June 2026** on the weeks **9–12** return rate.
- **C)** Wrong: changing the file name does not add a goal or review date to the measure.
- **D)** Wrong: a logo is branding; it is not a business objective tied to a number.

---

## <font color='blue'>Topic 3: Set a Dated Target</font> `28 min`

> <font color='purple'>**Owners trust targets they can audit. What exact sentence belongs on the slide?**</font>

A target is not a mood word like **soon** or **better**. It is one sentence an auditor can verify: which **metric**, which **number**, which **date**, and which **rows** in the file count. Priya's happiness slide failed because it had no number and no date. Finance could not tell what to measure or when to look.

Why the desk needs a dated line: Seller A's actual weeks **9–12** rate is **54.7%**. The owner may want **≤ 12.0%** by the investor call. Without the date, the team cannot tell if **54.7%** is a crisis today or an old story. Without the number, **reduce returns** never becomes pass or fail.

Audit pieces for this story:

| Piece | Value |
|:--|:--|
| Metric | Return rate from the Topic 2 card (weeks **9–12**) |
| Target number | **12.0%** |
| Date | **30 June 2026** |
| Actual today | **54.7%** → gap **42.7** percentage points |

### <font color='green'>Example: KPI sentence</font>

> <font color='purple'>**Does this sentence name a metric, a number, and a date?**</font>

Read the KPI line below as the only sentence that should appear above the chart on the investor slide. Every word should map to the definition card or the calendar.

> **KPI:** Seller A return rate in weeks 9–12 shall be **≤ 12.0%** by the investor call on **30 June 2026**, measured from `shop_a_returns_sample.csv`.

| Piece | Value |
|:--|:--|
| Metric | Return rate (defined in Topic 2) |
| Target number | 12.0% |
| Date | 30 June 2026 |
| Actual today | 54.7% → **gap 42.7 points** |

The next chart contrasts today's actual rate with the target so the gap is visible without mental math.

<p align="center"><img src="images/03_metric_vs_target_gap.png" alt="Bar chart comparing Seller A actual return rate about 55 percent with KPI target 12 percent for weeks 9 to 12" width="900"></p>

> <font color='green'>**Result**</font> The blue **Actual %** bar reaches about **55%** on the chart (the table uses **54.7%** from **29 ÷ 53**). The orange **Target %** bar sits at **12%**. The owner can see roughly **43** points of gap between where Seller A is and where the KPI says they need to be by **30 June 2026**.

### <font color='purple'>Quiz 3</font>

**Question:** Which target line is complete?

**Options:**
- A) "Be the best shop"
- B) "Reduce returns soon"
- C) "Return rate ≤ 12% by 30 June 2026 for weeks 9–12 orders"
- D) "Returns = bad"

**Correct Answer:** C

**Explanation:**
- **A)** Wrong: "best shop" does not name a metric, a number, or a date anyone can audit.
- **B)** Wrong: "soon" has no calendar date, and there is no target percent to check against the CSV.
- **C)** Correct: the line names the return-rate metric, a **≤ 12%** goal, **30 June 2026**, and the weeks **9–12** order window.
- **D)** Wrong: judging returns as bad is an opinion, not a measurable target tied to data.

---

## <font color='blue'>Topic 4: Stress-Test the KPI</font> `20 min`

> <font color='purple'>**Will finance accept the KPI, or is a number missing?**</font>

Before the deck goes out, Priya runs **MAT** — three plain checks. **Measurable** means the team can compute the KPI from agreed data. **Attributable** means Seller A actions can plausibly move the number (or the team knows what they cannot control). **Timely** means the metric can refresh on a rhythm the owner already uses, such as each Monday.

Why the desk needs MAT: a slide can look complete while failing one check. Industry NPS might be measurable somewhere, but not in Seller A's **120**-row file. A **≤ 12%** line without a date fails **timely** accountability. MAT catches those gaps before investors do.

| Check | Question Priya asks | Seller A return KPI |
|:--|:--|:-:|
| Measurable | Can we compute it from agreed data? | Yes — **53** window rows, `returned_flag` |
| Attributable | Can Seller A actions move it? | Partly — size reasons dominate; share with logistics |
| Timely | Can we refresh it each Monday? | Yes — weekly `week_num` |

Scoring for discussion (0–3 each): measurable **3**, attributable **2**, timely **3**. The middle score is the talking point — courier delays affect returns but are not fully under Seller A's control.

### <font color='green'>Example: MAT on the proposed return KPI</font>

> <font color='purple'>**Which MAT letter is weakest for Seller A's return KPI?**</font>

The table above is the scorecard. The chart below turns the three checks into bar heights so the class can compare them in one glance.

<p align="center"><img src="images/04_mat_scorecard.png" alt="Bar chart of MAT checklist scores measurable 3 attributable 2 timely 3 for Seller A return KPI" width="900"></p>

> <font color='green'>**Result**</font> The blue **Measurable** bar reaches **3.0**. The green **Attributable** bar stops at **2.0** — the lowest of the three. The orange **Timely** bar reaches **3.0**. Finance will likely ask how Seller A shares ownership when logistics drives part of returns.

### <font color='green'>Extending it: reject a weak KPI</font>

Priya practises saying **no** to lines that fail MAT before they reach the slide master.

| Proposal | MAT flaw |
|:--|:--|
| "Industry NPS score ≥ 70" | Not in CSV — not measurable with Seller A file |
| "Return rate ≤ 12%" (no date) | Not timely / accountable to a review |
| "Happiness index" | Numerator undefined — not measurable as written |

For **Industry NPS**, the file has order returns, not survey scores — measurability fails. For **≤ 12%** without **30 June 2026**, nobody knows when to judge pass or fail — timeliness fails. For **happiness index**, there is no column named happiness — measurability fails on definition.

### <font color='purple'>Quiz 4</font>

**Question:** Which issue is **attributability**?

**Options:**
- A) The CSV lacks a return flag column
- B) Courier delays affect returns but are outside SHOP-A control
- C) The slide font is too small
- D) The file has exactly 120 rows

**Correct Answer:** B

**Explanation:**
- **A)** Wrong: missing a return flag is a **measurable** problem — you cannot compute a return rate without the column.
- **B)** Correct: **attributability** asks whether Seller A can move the KPI; courier delays influence returns but are not fully controlled at the shop desk.
- **C)** Wrong: font size is a design choice, not one of the MAT checks.
- **D)** Wrong: having **120** rows is fine; attributability is about who can act on the drivers of the metric.

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

The investor slide now shows one sharp question, a definition card, and a dated target. Priya stopped quoting **18.3%** from the wrong denominator. The owner can point to **54.7%** in weeks **9–12**, the **≤ 12%** goal, and the **42.7**-point gap.

### <font color='green'>Outcome</font>

| | Before | After |
|:--|:-:|:-:|
| Owner ask | "Fix returns" | Weeks 9–12 return rate question |
| Denominator | All 120 rows | **53** rows in window |
| Rate | 18.3% (wrong window) | **54.7%** |
| KPI | Unnamed happiness | ≤ **12%** by **30 June 2026** |

> <font color='green'>**Therefore,**</font> Walk the workflow, rewrite vague asks, define numerators and denominators, pin a target and date, then score the proposal with MAT before slides go out.

> <font color="red">**🎯 Instructor Note**</font> Reveal poll: **yes** — weeks 9–12 return rate is measurable from the CSV alone.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Describe the stages of an analytics workflow from business question to communicated insight | Ask → prepare → explore → summarise → share |
| Rewrite a vague business request as a question the data can answer | Name population, time window, and column |
| Classify a measure as a metric or a KPI by whether it tracks a stated business objective | KPI adds goal + date |
| Write a metric definition stating numerator, denominator, population and time window | Definition card before any chart |
| Write a KPI target stating the metric, a number and a date | One auditable sentence |
| Evaluate a proposed KPI against being measurable, attributable and timely | MAT checklist |
| **Practical value** | Seller A enters the investor call with one trusted return story |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.