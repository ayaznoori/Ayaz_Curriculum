# <font color='#1d4ed8'>Lecture Script: Dashboards with KPIs and Chart Choice</font>

---

## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Match chart to question | Select a chart type for a stated question, justifying by the comparison asked for and each variable's measurement type<br>Refactor a cluttered chart to remove elements that carry no data | 30 |
| 2 | Filters and canvas | Configure a filter on a view and set whether it applies to one worksheet or all<br>Build a dashboard combining multiple views on a single canvas at a fixed size | 28 |
| 3 | Actions and headline tile | Configure a dashboard action so selecting a mark filters the other views<br>Build a KPI tile that shows a headline number against a target or prior period | 34 |
| 4 | Write the target line | Write a KPI target stating the metric, a number and a date | 18 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 3 needs live demo time for dashboard actions and the headline tile; keep Topic 1 chart-choice quick with the decision table on screen.

---

## <font color='blue'>Scenario</font>

**The risk:** a **BigBasket-style** slot desk must post one **dashboard** before the Friday review. The first draft stacked a 3-D pie, a map with six layers, and a table with 120 rows on one screen. Hub leads could not see whether the team hit the **92% on-time** goal for February.

> <font color="red">**🎯 Instructor Note**</font> BigBasket is only the setting; invented **bb_slot_orders** rows live in `data/`. **Tableau Public** builds the dashboard; **SQLite** checks the headline rate.

---

## <font color='blue'>Problem Statement</font>

Anika published a dashboard where every decoration hid the message: grey gridlines, dual axes, and a pie with forty slices. The on-time **headline number** used **SUM(delivery_minutes)** instead of a rate, so leadership thought performance was fine. Chennai was selected on a bar, but the orders table still showed all cities. The slide said "improve delivery" with no number and no date.

> <font color='purple'>**How do you pick a chart for the question, strip clutter, filter the right scope, lay out a canvas, link sheets with actions, and show a headline number against a written target?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Overall on-time rate is 33.3% versus a 92% goal. Is a pie chart the best headline tile?" Give learners 30 seconds to respond in chat. Reveal in the Closing.

---

## <font color='blue'>What We Will Use</font>

In Building Charts in Tableau you classified dimensions and changed aggregations. In Analytics Workflow with Metrics and KPIs you wrote target lines with a metric, number and date. Today you assemble **Tableau** worksheets on a **dashboard** and check the headline in **SQLite**.

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | Chart choice table, declutter checklist | Match comparison type to bar, line or scatter |
| 2 | Filter scope, fixed dashboard size | One filter card for all sheets |
| 3 | Dashboard action, KPI number tile | Click a city bar to filter the detail sheet |
| 4 | Target sentence pattern | State metric, value and deadline in prose |

---

## <font color='blue'>How: Walking Through the Friday Review Board</font>

```mermaid
flowchart LR
    A["Topic 1<br>Chart + clutter"] --> B["Topic 2<br>Filter + canvas"]
    B --> C["Topic 3<br>Action + tile"]
    C --> D["Topic 4<br>Target line"]
    D --> E["Closing<br>92% goal"]
    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Match Chart to Question</font> `30 min`

> <font color='purple'>**When the question is "which city has the highest on-time rate," what comparison are you making?**</font>

### <font color='green'>Example: chart choice by question</font>

| Question type | X field type | Y or color | Chart |
|:--|:--|:--|:--|
| Compare cities on one rate | city_name (nominal) | AVG(on_time_flag) | Bar |
| Trend of orders across days | order_date (date) | COUNT(order_id) | Line |
| Typical minutes vs basket size | order_value_rupees (ratio) | delivery_minutes | Scatter |

### <font color='green'>Extending it: remove clutter</font>

Drop chart junk that carries no data: extra gridlines, 3-D effects, redundant labels, and a second axis that duplicates the same measure. Keep one title, one unit, and direct labels on the KPI city bar.

<p align="center"><img src="images/01_on_time_by_city.png" alt="Clean bar chart of on-time rate by city without extra decoration" width="900"></p>

### <font color='green'>Quiz 1</font>

**Question:** Which chart fits comparing on-time rate across five nominal cities?
- A) Line chart of city names over time
- B) Bar chart of city on Columns and rate on Rows
- C) Scatter of city names vs order_id
- D) Pie with 120 slices, one per order

**Correct Answer:** B

**Explanation:**
- **A)** Wrong — cities are categories, not a time series axis.
- **B)** Correct — nominal comparison uses side-by-side bars.
- **C)** Wrong — order_id is a label, not a second measure here.
- **D)** Wrong — one slice per order is unreadable clutter.

---

## <font color='blue'>Topic 2: Filters and Canvas</font> `28 min`

> <font color='purple'>**Should the slot_band filter change only the bar chart or every view on the dashboard?**</font>

### <font color='green'>Example: filter scope</font>

Add **slot_band** as a dashboard filter. Set **Apply to worksheets** → **All using this data source** so the KPI tile, city bars and orders table stay aligned.

### <font color='green'>Extending it: fixed canvas</font>

Set dashboard size to **Fixed** (for example 1280 × 720) so the Friday screenshot matches what managers see on projectors.

<p align="center"><img src="images/05_slot_stack_by_city.png" alt="Stacked bar of order counts by city and delivery slot" width="900"></p>

### <font color='green'>Quiz 2</font>

**Question:** A city filter should update every worksheet on the dashboard. Where do you apply scope?
- A) Only the worksheet where the filter was added
- B) All sheets using this data source
- C) Export to CSV only
- D) Hide the filter card

**Correct Answer:** B

**Explanation:**
- **A)** Wrong — that leaves other views unchanged.
- **B)** Correct — dashboard-level scope keeps charts in sync.
- **C)** Wrong — export does not filter views.
- **D)** Wrong — managers still need the control.

---

## <font color='blue'>Topic 3: Actions and Headline Tile</font> `34 min`

> <font color='purple'>**How does clicking Chennai on the bar limit the detail table without adding another filter card?**</font>

### <font color='green'>Example: filter action</font>

Dashboard → **Actions** → **Filter** → run on **Select** → source sheet city bars → target orders table → **Selected fields**.

### <font color='green'>Example: KPI tile vs target</font>

**Predict before running: What will happen?**

```sql
SELECT ROUND(100.0 * SUM(on_time_flag) / COUNT(*), 1) AS on_time_pct
FROM bb_slot_orders;
```

**Output**

```
+-------------+
| on_time_pct |
+-------------+
| 33.3        |
+-------------+
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** Read the aggregate from the teaching table only.
- **Line 2** Compare the result to the headline tile before publish.

<p align="center"><img src="images/06_on_time_kpi_tile.png" alt="Horizontal bar showing 33.3 percent on-time rate against 92 percent target line" width="900"></p>

> <font color='green'>**Result**</font> Headline **33.3%** sits far below the **92%** goal line in the teaching tile.

### <font color='green'>Quiz 3</font>

**Question:** Clicking a bar should filter a detail table on another sheet. Which feature is that?
- A) Dashboard filter action from a selected mark
- B) Changing default SUM to AVG
- C) Renaming the workbook file
- D) Adding a trend line

**Correct Answer:** A

**Explanation:**
- **A)** Correct — filter actions pass the selection to other views.
- **B)** Wrong — aggregation is not cross-sheet filtering.
- **C)** Wrong — file name does not wire interactions.
- **D)** Wrong — trend lines do not filter tables.

---

## <font color='blue'>Topic 4: Write the Target Line</font> `18 min`

> <font color='purple'>**What sentence would leadership accept as a February goal?**</font>

### <font color='green'>Example: KPI target format</font>

Pattern: **Metric + number + date**. Example: **On-time delivery rate 92% by 28 February 2026**, where on-time means delivered within **45 minutes** on the **bb_slot_orders** export.

### <font color='green'>Quiz 4</font>

**Question:** Which is a well-formed target for February on-time delivery?
- A) Be faster soon
- B) On-time rate 92% by 28 Feb 2026
- C) delivery_minutes
- D) Improve Chennai

**Correct Answer:** B

**Explanation:**
- **A)** Wrong — no number or date.
- **B)** Correct — names metric, number and deadline.
- **C)** Wrong — field name is not a target.
- **D)** Wrong — no measurable threshold.

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

Anika replaced the cluttered pie with a bar and a KPI tile, scoped filters to all sheets, and wired a city click to the detail table. The poll answer: a pie is a poor headline for **33.3% vs 92%**; use a large number or bullet bar.

> <font color='green'>**Therefore,**</font> choose the chart by the comparison, remove non-data ink, share filters across the canvas, add actions for drill-down, and pair the tile with a dated target sentence.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Select a chart type for a stated question, justifying by the comparison asked for and each variable's measurement type | Bars for cities; lines for dates |
| Refactor a cluttered chart to remove elements that carry no data | Drop 3-D, duplicate axes, slice overload |
| Configure a filter on a view and set whether it applies to one worksheet or all | Dashboard filter → all sheets |
| Build a dashboard combining multiple views on a single canvas at a fixed size | Fixed 1280×720 layout |
| Configure a dashboard action so selecting a mark filters the other views | Filter action on Select |
| Build a KPI tile that shows a headline number against a target or prior period | 33.3% vs 92% reference |
| Write a KPI target stating the metric, a number and a date | 92% by 28 Feb 2026 |
| **Practical value** | Review meetings read one honest board |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
