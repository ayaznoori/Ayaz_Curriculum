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

| Piece | Detail (invented for teaching) |
|:--|:--|
| Setting | A **Flipkart-style** marketplace review for Seller A's **SHOP-A** storefront |
| Data file | `data/shop_a_returns_sample.csv` — **120** order lines with `returned_flag` and `week_num` |
| Fixed review window | Weeks **9** through **12** on the file |

Seller A's owner wants "better numbers for the investor call." The analyst must turn that line into one measurable question, define the return metric on paper, and set a target the team can check each Monday.

> <font color="red">**🎯 Instructor Note**</font> Flipkart is only the setting; do not claim it uses this data. Learners need only the printed table and the CSV row counts — no laptop required unless you demo the sheet later.

---

## <font color='blue'>Problem Statement</font>

Seller A's slide deck said "returns are under control" because someone divided **22** by **120** using every row in the file. Investors asked about **last month** only. The true recent window (weeks 9–12) had **29** returns in **53** orders — **54.7%**, not **18.3%**. A second slide called "customer happiness" a KPI but never named a number or a due date.

> <font color='purple'>**How do we walk from a vague owner request to a defined metric, a dated target, and a KPI we can defend in five minutes?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Is **return rate in weeks 9–12** measurable with the CSV alone: yes, partly, or no?" Give learners 30 seconds to respond in chat. Reveal in the Closing.

---

## <font color='blue'>What We Will Use</font>

In CTEs and Views with Indexes you trusted named SQL steps. In Spreadsheet Formulas and Data Cleaning you will soon build the same counts in a sheet. Today you work on paper and with one **120**-row CSV so the definitions stay honest before any tool runs.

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

The workflow moves from a **business question** to a **communicated insight**. Each stage has a deliverable: a one-line question, a row-level table, a draft chart, a chosen summary number, and a slide sentence.

### <font color='green'>Example: stages on the desk</font>

| Stage | Seller A deliverable this week |
|:--|:--|
| Ask | "What was the return rate for SHOP-A orders in weeks 9–12?" |
| Prepare | Filter `week_num` between 9 and 12; keep `returned_flag` |
| Explore | Compare return counts by `return_reason` |
| Model / summarise | Compute returns ÷ orders in the window |
| Share | One slide: rate, target, and gap |

<p align="center"><img src="images/01_workflow_stage_minutes.png" alt="Bar chart of five analytics workflow stages for Seller A with minutes 18 22 28 24 28" width="900"></p>

### <font color='green'>Extending it: vague vs sharp wording</font>

| Owner wording | Sharp question the file answers |
|:--|:--|
| "Make customers happier" | Not answerable until you name a measurable signal |
| "Fix returns" | What return rate in which weeks? |
| "We are doing fine" | Compared to what target on what date? |

> <font color='green'>**Result**</font> The sharp ask references **weeks 9–12**, **SHOP-A**, and **returned_flag**.

### <font color='purple'>Quiz 1</font>

**Question:** Which request can the CSV answer without new columns?

**Options:**
- A) "Improve brand love across India"
- B) "What share of weeks 9–12 orders show `returned_flag = 1`?"
- C) "Predict next year's fashion trend"
- D) "Rewrite the website colours"

**Correct Answer:** B

**Explanation:**
- **A)** Wrong: no love score column exists.
- **B)** Correct: numerator and denominator are in the file.
- **C)** Wrong: forecasting is outside today's table.
- **D)** Wrong: not a data question.

---

## <font color='blue'>Topic 2: Separate Metrics from Targets</font> `32 min`

> <font color='purple'>**Is "return rate" already a KPI, or only a metric until we add a goal?**</font>

A **metric** describes what you count. A **KPI** adds the owner's objective, a target value, and a review date.

### <font color='green'>Example: metric definition card</font>

| Field | Seller A return rate (weeks 9–12) |
|:--|:--|
| Numerator | Orders with `returned_flag = 1` in weeks 9–12 |
| Denominator | All orders with `week_num` from 9 to 12 |
| Population | SHOP-A lines in `shop_a_returns_sample.csv` |
| Time window | Weeks 9–12 inclusive |
| Value | **29 / 53 = 54.7%** |

<p align="center"><img src="images/02_return_rate_weeks_9_12.png" alt="Bar chart Seller A weeks 9 to 12 showing 29 returned orders and 24 kept orders" width="900"></p>

### <font color='green'>Extending it: metric or KPI?</font>

| Label on slide | Metric or KPI? | Why |
|:--|:-:|:-:|
| "Return rate 18.3% (all 120 rows)" | Metric only | No target or date |
| "Return rate ≤ 12% by 30 June 2026" | KPI | Goal number and deadline |
| "Count of size returns" | Metric | Tracks one reason, not tied to goal |

### <font color='purple'>Quiz 2</font>

**Question:** What turns a metric into a KPI?

**Options:**
- A) Bigger font on the slide
- B) A business target number and a review date on the same metric
- C) Renaming the CSV file
- D) Adding a company logo

**Correct Answer:** B

**Explanation:**
- **A)** Wrong: formatting is not a goal.
- **B)** Correct: KPI ties the measure to an objective and time.
- **C)** Wrong: file names do not set targets.
- **D)** Wrong: branding is not measurement.

---

## <font color='blue'>Topic 3: Set a Dated Target</font> `28 min`

> <font color='purple'>**Owners trust targets they can audit. What exact sentence belongs on the slide?**</font>

### <font color='green'>Example: KPI sentence</font>

> **KPI:** SHOP-A return rate in weeks 9–12 shall be **≤ 12.0%** by the investor call on **30 June 2026**, measured from `shop_a_returns_sample.csv`.

| Piece | Value |
|:--|:--|
| Metric | Return rate (defined in Topic 2) |
| Target number | 12.0% |
| Date | 30 June 2026 |
| Actual today | 54.7% → **gap 42.7 points** |

<p align="center"><img src="images/03_metric_vs_target_gap.png" alt="Bar chart Seller A return rate actual 54.7 percent vs target 12 percent weeks 9 to 12" width="900"></p>

### <font color='purple'>Quiz 3</font>

**Question:** Which target line is complete?

**Options:**
- A) "Be the best shop"
- B) "Reduce returns soon"
- C) "Return rate ≤ 12% by 30 June 2026 for weeks 9–12 orders"
- D) "Returns = bad"

**Correct Answer:** C

**Explanation:**
- **A)** Wrong: no metric.
- **B)** Wrong: no number or date.
- **C)** Correct: metric, number, and date.
- **D)** Wrong: not measurable.

---

## <font color='blue'>Topic 4: Stress-Test the KPI</font> `20 min`

> <font color='purple'>**Will finance accept the KPI, or is a number missing?**</font>

Run **MAT**:

| Check | Question | Seller A return KPI |
|:--|:--|:-:|
| Measurable | Can we compute it from agreed data? | Yes — **53** rows, flag column |
| Attributable | Can SHOP-A actions move it? | Partly — size reasons dominate; share with logistics |
| Timely | Can we refresh it each Monday? | Yes — weekly `week_num` |

<p align="center"><img src="images/04_mat_scorecard.png" alt="Bar chart MAT checklist scores measurable 3 attributable 2 timely 3 for Seller A return KPI" width="900"></p>

### <font color='green'>Extending it: reject a weak KPI</font>

| Proposal | MAT flaw |
|:--|:--|
| "Industry NPS score ≥ 70" | Not in CSV — not measurable with Seller A file |
| "Return rate ≤ 12%" (no date) | Not timely / accountable to a review |
| "Happiness index" | Numerator undefined |

### <font color='purple'>Quiz 4</font>

**Question:** Which issue is **attributability**?

**Options:**
- A) The CSV lacks a return flag column
- B) Courier delays affect returns but are outside SHOP-A control
- C) The slide font is too small
- D) The file has exactly 120 rows

**Correct Answer:** B

**Explanation:**
- **A)** Wrong: that is measurability.
- **B)** Correct: shared drivers blur ownership.
- **C)** Wrong: not MAT.
- **D)** Wrong: row count is fine.

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

The investor slide now shows one sharp question, a definition card, and a dated target. The team stopped quoting **18.3%** from the wrong denominator.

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
