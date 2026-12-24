# <font color='#1d4ed8'>Lecture Script: Pivot Tables and Analysis</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Build the pivot | Build a pivot table that aggregates a measure by one or more categories | 32 |
| 2 | Percent of total | Configure a pivot value field to show a percentage of total or a different summary function | 28 |
| 3 | Group dates | Aggregate pivot rows into date periods or numeric bins using grouping | 30 |
| 4 | Refresh and choose tool | Explain why a pivot table does not reflect newly added source rows until it is refreshed<br>Select between a lookup formula and a pivot table, justifying by whether the output is per-row or summarised | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace Topic 1 on building the first pivot from the **120**-row order sheet. Spend Topic 2 on percent of grand total until shares sum to about **100%**. Use Topic 3 for month grouping on `order_date`. In Topic 4, run the live refresh after pasting **20** new rows and contrast one-row lookup with category totals.

---
## <font color='blue'>Scenario</font>

**Riya** runs the catalog desk for **Seller A** shop **SHOP-A** on a **Pepperfry-style** home-goods board. Her sheet holds **120** order lines: each line has a category name, a quantity, a price, and an order date. The shop owner does not read every line. He asks short questions: how many units sold in each category, what share kurta takes, how March compares to April, and whether yesterday's paste of new orders is in the board yet.

Riya already knows how to pull one price onto one row with a lookup formula. That skill stays useful. Today she learns when to stop copying formulas down and instead drag categories into a **pivot table**, a summary grid that adds quantities for her.

| Question the owner asks | Best tool on this desk | Why |
|:--|:--|:--|
| Price for one product on this row | Lookup on that row | One input row needs one answer |
| Total quantity by category | Pivot table | Many rows roll up to few totals |
| Share of all units per category | Pivot with percent of total | Totals become percentages |
| Orders per month instead of per day | Pivot with date grouping | Daily rows fold into months |

> <font color="red">**🎯 Instructor Note**</font> Pepperfry is only the setting; do not claim it uses this file. Build pivots in **Google Sheets** from `shop_a_sheet_orders.csv`. Keep shop code **SHOP-A** visible so learners see one seller's slice.

---

## <font color='blue'>Problem Statement</font>

On Monday morning Riya pasted **20** new March order lines below row **121** on the order sheet. She opened the category pivot before the owner call and it still showed February-sized totals. The pivot had not been refreshed, and its source range still ended at row **120**. The owner also stared at a percent column that summed to about **101%** because one stray line sat outside the pivot source range and was double-counted in a side cell. Earlier in the week, a volunteer copied a lookup formula down **120** rows when the owner only wanted kurta versus tee totals. The meeting started late while Riya fixed range, refresh, and the wrong tool choice.

> <font color='purple'>**When do you pivot instead of lookup, how do you show percent of total, group dates, refresh the source, and pick the right tool?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "After new rows are pasted below the table, must you refresh the pivot? Options: **yes**, **no**, **delete sheet**." Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

On Riya's desk the order sheet is the source. Lookup formulas still fetch one value per row when the question is "what is the price on this line?" Pivot tables answer "what is the total quantity per category?" without rewriting formulas on every new row.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | Pivot table rows and values | Sum quantity by category name |
| 2 | Show values as percent of grand total | Turn category totals into shares |
| 3 | Group pivot row field by month | Roll daily dates into month buckets |
| 4 | Change data range, refresh | Include new rows; pick pivot vs lookup |

---
## <font color='blue'>How: Walking Through the Pepperfry-Style Pivot Desk</font>

```mermaid
flowchart LR
    A["Topic 1<br>Build pivot"] --> B["Topic 2<br>Percent total"]
    B --> C["Topic 3<br>Group dates"]
    C --> D["Topic 4<br>Refresh choice"]
    D --> E["Closing<br>Ready rows"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Build the Pivot</font> `32 min`

> <font color='purple'>**The owner wants total quantity by category from 120 rows. Is a pivot faster than 120 XLOOKUPs?**</font>

A **pivot table** is a summary view. You tell the sheet which column holds categories (for example `category_name`) and which column holds numbers to add (for example `qty`). The pivot groups all kurta lines together, adds their quantities, and does the same for tee, bag, and every other category. You get one total per group instead of one formula per input row.

The desk needs this because the owner asks group questions every week. Reading **120** lines by eye is slow and easy to get wrong. A pivot rebuilds totals when you refresh, while a long column of sum formulas breaks when rows move.

Small walkthrough with the same numbers as the live sheet toy sample: suppose three lines show kurta quantity **2**, tee quantity **1**, and kurta again quantity **3**. The pivot logic adds both kurta lines to get **5** and leaves tee at **1**. That is exactly what dragging `category_name` to Rows and `qty` to Values should show on the board.

### <font color='green'>Example: group sums like pivot</font>

> <font color='purple'>**What kurta and tee qty totals appear in the sample?**</font>

The next cell loops through three category-and-quantity pairs the way a pivot sums in memory. It stores running totals in a small dictionary, then prints kurta and tee only.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **5** for kurta and **1** for tee. Tie this to Insert → Pivot table in Sheets before learners run the cell.

```python
rows = [('kurta', 2), ('tee', 1), ('kurta', 3)]
tot = {}
for c, q in rows:
    tot[c] = tot.get(c, 0) + q
print(tot['kurta'], tot['tee'])
```

**Output**

```
5 1
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** holds three pairs: kurta **2**, tee **1**, kurta **3**. That is three source rows like the order sheet, shrunk for class.
- **Line 2** starts an empty tally map. Each category name will collect a running sum.
- **Lines 3–4** visit every pair. `tot.get(c, 0)` reads the old sum for category `c`, adds quantity `q`, and writes it back. The second kurta line adds **3** to the earlier **2**.
- **Line 5** prints kurta total then tee total, separated by a space. On the sheet you would set pivot **Rows** to `category_name` and **Values** to **SUM** of `qty`.

> <font color='green'>**Result**</font> In the bar chart, the **Kurta** bar reaches **5** on the quantity scale and the **Tee** bar reaches **1**. Together they account for **6** units in this slice, matching the printed totals.

<p align="center"><img src="images/01_pivot_bar.png" alt="Bar chart of total quantity by category with Kurta at 5 and Tee at 1" width="900"></p>

### <font color='green'>Extending it: two categories on the full sheet</font>

> <font color='purple'>**If the owner adds `order_id` to the pivot as a filter, does kurta total **5** change in the toy sample?**</font>

Filters hide rows but the kurta lines still sum to **5** when both kurta rows stay included. If the filter kept only one kurta line, the total would drop to **2** or **3**. The lesson: row fields set the groups; filters narrow which rows enter the sum.

> <font color='green'>**Result**</font> On the full **120**-row file, the pivot might list many categories, but the mechanic is the same—one sum per group, not one formula copied **120** times.

### <font color='purple'>Quiz 1</font>

**Question:** A pivot table is best when the answer is:

**Options:**
- A) One value per input row
- B) Summarised by category
- C) A chart title
- D) A macro virus

**Correct Answer:** B

**Explanation:**
- **A)** One value per row is lookup or plain cell math on that row, not a pivot roll-up.
- **B)** Pivots shine when many rows must become fewer totals grouped by category or another field.
- **C)** A chart title is formatting. It does not replace building the pivot values.
- **D)** Macros are unrelated automation. A pivot is a built-in summary tool.

---
## <font color='blue'>Topic 2: Percent of Total</font> `28 min`

> <font color='purple'>**What share of all qty is kurta in the sample?**</font>

**Percent of total** turns each category sum into a slice of the whole. You divide kurta's total by the grand total of all categories, then multiply by **100**. The owner reads "kurta is most of the volume" without doing mental division. The desk needs this when comparing categories of different sizes on one slide.

Walkthrough with the toy totals: kurta sum is **5**, tee sum is **1**, so grand total is **6**. Kurta share is **5 ÷ 6 × 100**, which rounds to **83.3%**. Tee takes the remaining **16.7%**. In the pivot, you open the value field settings and choose **Show as percent of grand total** instead of plain sum.

### <font color='green'>Example: percent of grand total</font>

> <font color='purple'>**What percent is kurta of 6 total units?**</font>

The next cell divides kurta quantity **5** by all **6** units and rounds to one decimal place, matching the pivot percent display.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **83.3**. Ask learners why tee percent is not on screen yet before you extend to the second bar.

```python
kurta = 5
total = 6
print(round(100 * kurta / total, 1))
```

**Output**

```
83.3
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** stores kurta units **5** from the grouped pivot.
- **Line 2** stores the grand total **6** (kurta **5** plus tee **1**).
- **Line 3** multiplies the fraction by **100** and rounds to one decimal, the same shape as a percent field on the sheet.

> <font color='green'>**Result**</font> The percent chart shows **Kurta%** near **83** on the vertical scale and **Tee%** near **17**, so the two bars add to about **100%** for the six units.

<p align="center"><img src="images/02_pivot_pct_bar.png" alt="Bar chart of percent of grand total with Kurta near 83 percent and Tee near 17 percent" width="900"></p>

### <font color='green'>Extending it: tee share and the 101% mistake</font>

> <font color='purple'>**What is tee's percent of the same six units?**</font>

Tee has **1** of **6**, so **100 × 1 ÷ 6** rounds to **16.7%**. Kurta **83.3%** plus tee **16.7%** lands near **100%**. If Riya's sheet summed to **101%**, she should check for a row outside the pivot range or a manual percent typed beside the pivot.

> <font color='green'>**Result**</font> Percent of grand total is a pivot setting on the value field, not a second manual column that might drift.

### <font color='purple'>Quiz 2</font>

**Question:** Percent of grand total across categories should sum to about:

**Options:**
- A) 50%
- B) 100%
- C) 0%
- D) 200%

**Correct Answer:** B

**Explanation:**
- **A)** **50%** would mean only half the volume is counted, not a full set of category shares.
- **B)** Shares of one whole should add to about **100%** when every row is in the pivot once.
- **C)** **0%** would mean no quantity was summed, which is not a normal category breakdown.
- **D)** **200%** often means double-counting rows or mixing two different totals.

---
## <font color='blue'>Topic 3: Group Dates</font> `30 min`

> <font color='purple'>**Daily dates clutter the view. How do you roll to March weeks or months?**</font>

**Grouping** in a pivot folds many date rows into buckets such as months or weeks. Each order line might carry a full date like **2026-03-15**, but the owner wants "how many orders in March?" not **31** daily lines. Right-click a date in the pivot row area and choose **Group by month** (or use the grouping menu). The desk needs grouping when the story is trend over time, not individual checkout timestamps.

Walkthrough on three sample dates: **2026-03-01** and **2026-03-15** fall in March; **2026-04-02** falls in April. March count is **2**, April is **1**. That matches rolling daily rows up before charting.

### <font color='green'>Example: count rows per month prefix</font>

> <font color='purple'>**How many orders in March 2026 sample dates?**</font>

The next cell counts how many date strings start with **2026-03**, standing in for month grouping before the pivot does it visually.

```python
dates = ['2026-03-01', '2026-03-15', '2026-04-02']
print(sum(1 for d in dates if d.startswith('2026-03')))
```

**Output**

```
2
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** lists three order dates: two in March **2026** and one in April **2026**.
- **Line 2** walks the list and counts dates whose text begins with **2026-03**, giving March order count **2**.

> <font color='green'>**Result**</font> The month chart places **Mar** at **2** orders on the vertical axis and **Apr** at **1** order, so March shows twice April's volume in this toy slice.

<p align="center"><img src="images/03_pivot_month_bar.png" alt="Bar chart of orders per month with March at 2 and April at 1" width="900"></p>

### <font color='green'>Extending it: why not leave daily rows</font>

> <font color='purple'>**Would the owner see **31** March rows clearly if grouping stayed off?**</font>

Daily rows are faithful but noisy on a call. Month grouping keeps **2** March orders visible as one bar while the underlying **120** lines stay on the source sheet. If Riya needs week buckets, she picks week grouping instead—same idea, different bucket size.

> <font color='green'>**Result**</font> Grouping changes the row labels in the pivot only; it does not delete source dates.

### <font color='purple'>Quiz 3</font>

**Question:** Grouping daily dates in a pivot helps when:

**Options:**
- A) You need month totals
- B) You need one cell VLOOKUP
- C) You need uninstall
- D) You need TRIM

**Correct Answer:** A

**Explanation:**
- **A)** Grouping rolls many days into month or week totals the owner can scan quickly.
- **B)** **VLOOKUP** answers one row at a time; it does not replace date buckets in a pivot.
- **C)** Uninstalling software does not summarize dates.
- **D)** **TRIM** cleans extra spaces in text; it is not date grouping.

---
## <font color='blue'>Topic 4: Refresh and Tool Choice</font> `20 min`

> <font color='purple'>**Twenty new rows sit below row 121. Why did the pivot ignore them?**</font>

A pivot reads a **fixed source range** you set when it was created. It does not watch for new pasted rows by itself. Until Riya expands the range to include rows **121** through **140** and hits **Refresh**, the pivot cache still reflects only the first **120** lines. That is why Monday's board looked like February totals even though March lines were already on the sheet.

Choosing the tool: if the question needs **one price on this row**, a lookup formula on that row is right. If the question needs **category totals across all rows**, a pivot is right. Mixing them wastes time—**120** lookups when only two category totals were needed is what Riya's volunteer did wrong.

Walkthrough on row count: old range covered **120** rows, new data brings **140** rows. The gap is **20** new lines—the same **20** Riya pasted Monday.

### <font color='green'>Example: range growth check</font>

> <font color='purple'>**Old range 120 rows vs new 140 rows — difference?**</font>

The next cell subtracts the old row count from the new row count so the class sees how many lines the pivot must include after a range change.

```python
print(140 - 120)
```

**Output**

```
20
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** prints **140 − 120**. That is the **20** new orders Riya added below the old source end.

> <font color='green'>**Result**</font> After **Data → Pivot table → Change range** (or equivalent) and **Refresh**, the category totals should include those **20** rows; until then the pivot silently ignores them.

### <font color='green'>Extending it: when lookup stays on the sheet</font>

> <font color='purple'>**The owner points at row 40 and asks only for that line's price. Pivot or lookup?**</font>

That question is per-row. A lookup on `product_id` or price column for row **40** is enough. The pivot for category totals stays beside it for the weekly slide. Both tools can live on one desk when each answers a different shape of question.

> <font color='green'>**Result**</font> Refresh fixes stale **summaries**; lookup fixes **single-row** fetches. Neither replaces the other.

### <font color='purple'>Quiz 4</font>

**Question:** Use XLOOKUP instead of a pivot when:

**Options:**
- A) You need one price on this row
- B) You need category totals only
- C) You need % of total by group
- D) You need month grouping

**Correct Answer:** A

**Explanation:**
- **A)** One price on the current row is a classic lookup job—one key in, one value out.
- **B)** Category totals across many rows are pivot work, not **120** repeated lookups.
- **C)** Percent of total by group comes from pivot value settings after grouping categories.
- **D)** Month grouping is a pivot row action on dates, not a lookup feature.

---
## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did refresh and the right tool fix the report?**</font>

Riya widened the pivot source through row **140**, refreshed, and the March quantities appeared. She set percent of grand total so kurta and tee shares summed to about **100%** instead of **101%** from the stray line. She kept lookup formulas only for single-row price checks and left category totals to the pivot. The owner slide showed kurta at **83.3%** of the six-unit toy slice and the live **120+** row board matched the pasted **20** new lines after refresh.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll answer: **yes**—new rows require an updated range and refresh before the pivot is trustworthy.

```python
kurta, total = 5, 6
print(round(100*kurta/total, 1))
```

**Output**

```
83.3
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** sets kurta **5** and whole **6** again for the closing slide check.
- **Line 2** prints kurta's share **83.3%**, the headline number the owner expects on the percent view.

### <font color='green'>Outcome</font>

| | Stale pivot | Refreshed pivot |
|:--|:-:|:-:|
| New rows | missing | included after range change |

> <font color='green'>**Therefore,**</font> Use a pivot when the answer is summarised by category or time bucket. Refresh and expand the source when rows grow. Show percent of grand total for shares. Use lookup when only one row needs one value.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Build a pivot table that aggregates a measure by one or more categories | Drag category to rows and qty to values. |
| Configure a pivot value field to show a percentage of total or a different summary function | Show values as percent of grand total. |
| Aggregate pivot rows into date periods or numeric bins using grouping | Group order_date by month in the pivot. |
| Explain why a pivot table does not reflect newly added source rows until it is refreshed | Change source range then refresh. |
| Select between a lookup formula and a pivot table, justifying by whether the output is per-row or summarised | Pick lookup for row price; pivot for category totals. |
| **Practical value** | Seller A category boards update without rewriting 120 formulas. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.