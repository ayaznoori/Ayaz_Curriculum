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

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 3 month grouping; Topic 4 compare per-row XLOOKUP vs summarised pivot.

---
## <font color='blue'>Scenario</font>

**Comparison** for Seller A **SHOP-A** on a **Pepperfry-style** catalog desk:

| Question | Per-row formula | Pivot table |
|:--|:--|:--|
| Price for one product id | XLOOKUP on the row | Overkill |
| Total qty by category | SUMIFS copy-down | One drag to refresh |

> <font color="red">**🎯 Instructor Note**</font> Pepperfry is only the setting. Build pivots in **Google Sheets** from `shop_a_sheet_orders.csv`.

---

## <font color='blue'>Problem Statement</font>

Seller A added twenty new March rows but the pivot still showed February totals until someone hit refresh. A percent-of-total column summed to 101% because one row sat outside the pivot source range. Someone built a VLOOKUP per row when the owner only asked for category totals.

> <font color='purple'>**When do you pivot instead of lookup, how do you show percent of total, group dates, refresh the source, and pick the right tool?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "After new rows are pasted below the table, must you refresh the pivot? Options: **yes**, **no**, **delete sheet**." Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

Lookup Functions gave per-row prices and conditional sums. Pivot tables summarise many rows without copying formulas down.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | Pivot table rows/values | Aggregate qty or amount by category |
| 2 | Show as % of grand total | Share per category |
| 3 | Group by month | Roll daily dates up |
| 4 | Change range, refresh | Pick pivot vs lookup |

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

### <font color='green'>Example: group sums like pivot</font>

> <font color='purple'>**What kurta and tee qty totals appear in the sample?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect 5 1.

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

- **Sheet:** Pivot rows = category_name, Values = SUM of qty.

> <font color='green'>**Result**</font> Kurta sums to 5 and tee to 1 in the toy sample.

<p align="center"><img src="images/01_pivot_bar.png" alt="01 pivot bar.png" width="900"></p>

### <font color='purple'>Quiz 1</font>

**Question:** A pivot table is best when the answer is:

**Options:**
- A) One value per input row
- B) Summarised by category
- C) A chart title
- D) A macro virus

**Correct Answer:** B

**Explanation:**
- **A)** Pivots aggregate groups.
- **B)** Per-row needs lookup.
- **C)** Titles are formatting.
- **D)** Macros are unrelated.
## <font color='blue'>Topic 2: Percent of Total</font> `28 min`

> <font color='purple'>**What share of all qty is kurta in the sample?**</font>

### <font color='green'>Example: percent of grand total</font>

> <font color='purple'>**What percent is kurta of 6 total units?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect 83.3.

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

- **Sheet:** Value field → Show as percent of grand total.

> <font color='green'>**Result**</font> Kurta is 83.3% of the six units.

<p align="center"><img src="images/02_pivot_pct_bar.png" alt="02 pivot pct bar.png" width="900"></p>

### <font color='purple'>Quiz 2</font>

**Question:** Percent of grand total across categories should sum to about:

**Options:**
- A) 50%
- B) 100%
- C) 0%
- D) 200%

**Correct Answer:** B

**Explanation:**
- **A)** Shares of a whole add to 100%.
- **B)** 50% is only one category.
- **C)** Zero means no data.
- **D)** 200% double counts.
## <font color='blue'>Topic 3: Group Dates</font> `30 min`

> <font color='purple'>**Daily dates clutter the view. How do you roll to March weeks or months?**</font>

### <font color='green'>Example: count rows per month prefix</font>

> <font color='purple'>**How many orders in March 2026 sample dates?**</font>

```python
dates = ['2026-03-01', '2026-03-15', '2026-04-02']
print(sum(1 for d in dates if d.startswith('2026-03')))
```

**Output**

```
2
```

#### <font color='#c2410c'>Code Explanation</font>

- **Sheet:** Group pivot row date by month.

> <font color='green'>**Result**</font> Two of three sample dates are in March.

### <font color='purple'>Quiz 3</font>

**Question:** Grouping daily dates in a pivot helps when:

**Options:**
- A) You need month totals
- B) You need one cell VLOOKUP
- C) You need uninstall
- D) You need TRIM

**Correct Answer:** A

**Explanation:**
- **A)** Grouping rolls dates up.
- **B)** VLOOKUP is per row.
- **C)** Uninstall unrelated.
- **D)** TRIM is text cleaning.
## <font color='blue'>Topic 4: Refresh and Tool Choice</font> `20 min`

> <font color='purple'>**Twenty new rows sit below row 121. Why did the pivot ignore them?**</font>

### <font color='green'>Example: range growth check</font>

> <font color='purple'>**Old range 120 rows vs new 140 rows — difference?**</font>

```python
print(140 - 120)
```

**Output**

```
20
```

#### <font color='#c2410c'>Code Explanation</font>

- **Sheet:** Data → Pivot table → Change range, then refresh.

> <font color='green'>**Result**</font> Twenty new rows require expanding the source range.

### <font color='purple'>Quiz 4</font>

**Question:** Use XLOOKUP instead of a pivot when:

**Options:**
- A) You need one price on this row
- B) You need category totals only
- C) You need % of total by group
- D) You need month grouping

**Correct Answer:** A

**Explanation:**
- **A)** Per-row price is lookup work.
- **B)** Totals are pivot work.
- **C)** Pivot handles percent.
- **D)** Pivot groups dates.
## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did refresh and the right tool fix the report?**</font>

Pivot refreshed after range change; percent shares sum to 100%; lookup kept for single-row price only.

> <font color="red">**🎯 Instructor Note**</font> Poll: yes refresh.

```python
kurta, total = 5, 6
print(round(100*kurta/total, 1))
```

**Output**

```
83.3
```

#### <font color='#c2410c'>Code Explanation</font>

- Repeats kurta share for the owner slide.

### <font color='green'>Outcome</font>

| | Stale pivot | Refreshed pivot |
|:--|:-:|:-:|
| New rows | missing | included after range change |

> <font color='green'>**Therefore,**</font> Pivot for summaries, refresh when the source grows, percent of total for shares, grouping for dates, lookup for per-row fields.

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
