# <font color='#1d4ed8'>Lecture Script: Slicers and Spreadsheet Dashboards</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Slicer filters | Configure a slicer so a pivot table filters interactively | 28 |
| 2 | Pivot chart and flags | Build a pivot chart linked to a pivot table so it updates with the pivot<br>Apply conditional formatting that highlights rows meeting a stated rule | 30 |
| 3 | Key numbers dashboard | Build a KPI dashboard sheet driven by pivots and lookup formulas | 32 |
| 4 | Debug sheet errors | Debug a formula returning #VALUE!, #DIV/0! or a circular reference | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace Topic 1 on wiring one slicer to every pivot on the dashboard tab. In Topic 2, refresh a pivot and show the linked chart move together, then apply a row rule on quantity. Topic 3 builds the headline row (total qty, average price, order count). Topic 4 triggers **#DIV/0!** with an empty slicer selection and fix it with an **IF** guard live.

---
## <font color='blue'>Scenario</font>

**Arjun** maintains the Monday eyewear sales dashboard for **Seller A** shop **SHOP-A** on a **Lenskart-style** one-screen board. The tab holds category pivots, a slicer the owner can click, a pivot chart, conditional highlights on the order table, and a top row of headline numbers. The underlying order sheet carries categories such as kurta and tee, plus quantity and price on each line—raw detail in the back, summaries and tiles on the front for a five-minute owner meeting.

Three pieces must work together every Monday:

| Piece | What the owner sees | What breaks if miswired |
|:--|:--|:--|
| Slicer on category | Only kurta, or only tee, across every pivot | One pivot shows kurta while another still shows all categories |
| Pivot chart tied to pivot | Bars move when the pivot refreshes | Chart frozen on last week's shape while numbers changed |
| Headline tiles | Sum quantity **6**, order count **3**, average price | **#DIV/0!** when a filter leaves zero rows |

> <font color="red">**🎯 Instructor Note**</font> Lenskart is only the setting. Build in **Google Sheets** on the dashboard tab with links from slicers to every pivot. Shop code **SHOP-A** keeps one seller in view.

---

## <font color='blue'>Problem Statement</font>

Last Monday Arjun opened the dashboard while the category slicer still highlighted **last week's category**—the filter state from the previous calendar week on the board, not an old class handout. Pivots looked fine at a glance, but the headline tile for average price showed **#DIV/0!** because a helper cell divided by an empty filter result when the slicer excluded every row. The pivot chart beside the table did not move after Arjun refreshed the pivot until he noticed it was not linked to the same pivot cache. Conditional formatting painted column **E** green even when the rule was about quantity in column **D**, because only column **E** was selected when the rule was created. The owner saw zero average price, a stale chart, and the wrong highlights. Arjun fixed slicer links, chart source, the format range, and an **IF** guard before the next call.

> <font color='purple'>**How do you wire slicers, pivot charts, row flags, headline numbers, and fix #VALUE!, #DIV/0!, and circular references?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Does a slicer on category filter every connected pivot on the dashboard? Options: **yes when linked**, **never**, **only charts**." Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

Arjun's dashboard sits on top of category summaries and the order table. Today you wire a slicer into every pivot, link a pivot chart, paint rows that meet a quantity rule, build headline tiles from formulas that read pivots and lookups, and trace common errors when tiles go red.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | Slicer connected to pivots | Click category to filter all linked pivots |
| 2 | Pivot chart, conditional format | Chart follows pivot; highlight rows by rule |
| 3 | SUMIFS headline tiles | Top row driven by pivot and lookup results |
| 4 | Error types and tracing | Fix **#VALUE!**, **#DIV/0!**, circular references |

---
## <font color='blue'>How: Walking Through the Lenskart-Style Dashboard</font>

```mermaid
flowchart LR
    A["Topic 1<br>Slicers"] --> B["Topic 2<br>Chart and flags"]
    B --> C["Topic 3<br>Headline row"]
    C --> D["Topic 4<br>Debug errors"]
    D --> E["Closing<br>Ready rows"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Slicers</font> `28 min`

> <font color='purple'>**The owner clicks Kurta on the slicer. What should every linked pivot show?**</font>

A **slicer** is a clickable filter bar for pivot tables. Instead of digging through pivot filter menus, the owner taps **Kurta** or **Tee** and every **connected** pivot hides other categories at once. The desk needs slicers because Monday meetings are live: the owner asks "show me kurta only" while Arjun is sharing screen. If one pivot is not linked, the room sees two different stories.

Walkthrough on three tiny rows: categories **kurta**, **tee**, **kurta**. When the slicer selects kurta, only the two kurta lines count. That is **2** rows; the tee line drops out. The bar chart for row counts should show **Kurta** at **2** and **Other** at **1** when the slicer is cleared or showing the tee slice—here the class focuses on the kurta filter giving **2** matching rows.

### <font color='green'>Example: filter simulation</font>

> <font color='purple'>**How many sample rows match category kurta?**</font>

The next cell counts how many category labels equal **kurta**, mimicking what a linked pivot keeps after the slicer click.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **2**. After the cell runs, open **02_slicer_bar.png** and confirm the **Kurta** bar hits **2** on the row axis while **Other** shows **1** when both groups are visible.

```python
cats = ['kurta', 'tee', 'kurta']
print(sum(1 for c in cats if c == 'kurta'))
```

**Output**

```
2
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** lists three order lines by category: kurta, tee, kurta.
- **Line 2** counts positions where the label is exactly **kurta**, giving **2**, matching a slicer set to kurta only.

> <font color='green'>**Result**</font> The slicer chart shows the **Kurta** bar at **2** rows and the **Other** bar at **1** row when both slices are plotted from the three-line toy sample.

<p align="center"><img src="images/02_slicer_bar.png" alt="Bar chart of row counts with Kurta at 2 rows and Other at 1 row" width="900"></p>

### <font color='green'>Extending it: connect every pivot</font>

> <font color='purple'>**If the quantity pivot is linked but the amount pivot is not, what does the owner see when he picks Tee?**</font>

The quantity pivot would show tee only while the amount pivot might still total all categories. Arjun uses **Slicer settings → Report connections** (or the Sheets equivalent) so **every** pivot on the dashboard shares the same slicer. One click, one story.

> <font color='green'>**Result**</font> Linked slicers filter; unlinked pivots ignore the click and cause the "last week's category" trap when an old filter state lingers on one block only.

### <font color='purple'>Quiz 1</font>

**Question:** A slicer connected to a pivot table:

**Options:**
- A) Filters pivot rows interactively
- B) Deletes source data
- C) Replaces VLOOKUP
- D) Unshares the file

**Correct Answer:** A

**Explanation:**
- **A)** A connected slicer hides and shows pivot rows when someone clicks a category button.
- **B)** Source data on the order sheet stays intact; only the pivot view filters.
- **C)** Lookup formulas can still sit on the sheet for per-row fields beside the pivots.
- **D)** File sharing is a separate permission setting, not controlled by a slicer.

---
## <font color='blue'>Topic 2: Charts and Row Flags</font> `30 min`

> <font color='purple'>**Which rows had qty above 3 in the sample?**</font>

A **pivot chart** is a chart fed by a pivot table's cache. When the pivot refreshes or the slicer narrows rows, the chart should reshape without rebuilding from scratch. **Conditional formatting** paints cells that meet a rule—here, quantity at least **3**—so the owner spots heavy lines without reading every number. The desk needs both because charts carry the meeting narrative and row flags catch outliers in the detail table behind the pivots.

Walkthrough on quantities **2**, **4**, **1**, **3**: values **4** and **3** meet **≥ 3**; **2** and **1** do not. On the sheet, a custom formula such as `$D2>=3` applied down column **D** marks the right rows when the selection includes the full quantity column, not just column **E**.

### <font color='green'>Example: conditional flag</font>

> <font color='purple'>**List qty values at least 3**</font>

The next cell builds the list of quantities that pass the **≥ 3** rule, matching what conditional formatting should highlight.

```python
qtys = [2, 4, 1, 3]
print([q for q in qtys if q >= 3])
```

**Output**

```
[4, 3]
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** stores four order quantities from the detail table.
- **Line 2** keeps only values **3** or larger, producing **4** and **3**.

> <font color='green'>**Result**</font> Rows with quantity **4** and **3** should carry the highlight; **2** and **1** stay plain when the rule points at the quantity column.

### <font color='green'>Extending it: pivot chart refresh</font>

> <font color='purple'>**Arjun refreshed the pivot but the chart stayed flat. What link is missing?**</font>

The chart must be a **pivot chart** bound to that pivot, not a static chart on old cell addresses. After refresh, the pivot cache updates first; the linked chart reads the new cache. Arjun also confirms the slicer filter applied before judging the chart shape.

> <font color='green'>**Result**</font> Pivot chart and pivot move together; a regular chart on stale ranges is what Arjun fixed Monday.

### <font color='purple'>Quiz 2</font>

**Question:** A pivot chart updates when:

**Options:**
- A) Its pivot source refreshes
- B) The file is renamed
- C) Zoom changes
- D) Slicer is deleted only

**Correct Answer:** A

**Explanation:**
- **A)** Linked pivot charts read the pivot cache, which updates on refresh or filter changes.
- **B)** Renaming the file does not reload pivot numbers by itself.
- **C)** Zoom is display only; it does not change summarized values.
- **D)** Deleting a slicer removes a filter control but does not automatically refresh a broken chart link.

---
## <font color='blue'>Topic 3: Headline Numbers</font> `32 min`

> <font color='purple'>**What three numbers belong on the top row: total qty, average price, order count?**</font>

A **KPI dashboard** row is the owner's at-a-glance strip: total quantity sold, average price, and how many orders sit in the current filter. Tiles should be formulas—**SUMIFS**, pivot getters, or lookups—not numbers typed from memory. The desk needs live formulas so when the slicer picks kurta only, all three tiles shrink together.

Walkthrough on three orders with quantities **2**, **1**, and **3**: total quantity is **2+1+3 = 6**, and order count is **3** lines. Average price would divide total amount by **3**, but only when the denominator is not zero—Topic 4 covers the guard.

### <font color='green'>Example: headline block</font>

> <font color='purple'>**What are sum qty and order count in the sample?**</font>

The next cell adds the three quantities and counts how many orders are in the slice, matching two headline tiles before average price is wired in.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **6** and **3**. Open **01_dashboard_bar.png** after the run so learners see **Sum** at **6** and **Count** at **3** on the headline scale.

```python
qtys = [2, 1, 3]
print(sum(qtys), len(qtys))
```

**Output**

```
6 3
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** holds three order quantities for the filtered slice.
- **Line 2** prints total quantity **6** and order count **3**, two of the three headline tiles.

> <font color='green'>**Result**</font> The dashboard bar chart shows the **Sum** bar at **6** and the **Count** bar at **3** on the headline axis, so the owner sees total units and number of orders side by side.

<p align="center"><img src="images/01_dashboard_bar.png" alt="Bar chart of headline tiles with Sum at 6 and Count at 3" width="900"></p>

### <font color='green'>Extending it: average price tile</font>

> <font color='purple'>**If total amount is **900** rupees across those **3** orders, what should the average price tile show?**</font>

Divide **900** by **3** to get **300** rupees per order on average, as long as the slicer left **3** rows. If the slicer excludes every category, count drops to **0** and the tile must not divide—that is the **#DIV/0!** Arjun hit.

> <font color='green'>**Result**</font> Headline cells reference pivot or **SUMIFS** results so they track slicer changes; hard-coded yesterday numbers go stale by Tuesday.

### <font color='purple'>Quiz 3</font>

**Question:** Build a KPI dashboard sheet driven by pivots and lookup formulas means:

**Options:**
- A) Headline cells reference pivot/lookup results
- B) Hard-code yesterday's numbers
- C) Hide all pivots
- D) Remove slicers

**Correct Answer:** A

**Explanation:**
- **A)** Tiles point at live pivot and lookup cells so filters and refresh flow into the top row.
- **B)** Typing yesterday's values breaks as soon as new orders land or the slicer moves.
- **C)** Pivots can stay on the tab—they often feed the headline formulas.
- **D)** Slicers help the owner filter; removing them makes live meetings harder, not cleaner.

---
## <font color='blue'>Topic 4: Debug Errors</font> `20 min`

> <font color='purple'>**A tile shows #DIV/0! because the slicer filtered to zero rows. What do you check first?**</font>

**#DIV/0!** means a formula divided by zero. On this dashboard, average price is total amount divided by order count. When the slicer clears every category, count becomes **0** and the sheet shows **#DIV/0!** instead of a number. **#VALUE!** means text sat where a number was expected—often a bad lookup type mix. A **circular reference** means a formula points back to its own cell, so the sheet cannot finish calculating.

Arjun checks in order: read the slicer state, confirm row count, then wrap divides in **IF** so empty filters show plain words like **no rows** instead of red errors. Circular refs need the formula edited so the tile cell is not part of its own range.

Walkthrough when denominator is **0**: do not divide; print **no rows**, matching a sheet guard pattern.

### <font color='green'>Example: safe divide pattern</font>

> <font color='purple'>**What message when denominator is zero?**</font>

The next cell chooses a friendly message when the count is **0** instead of attempting division.

```python
den = 0
print('no rows' if den == 0 else 99/den)
```

**Output**

```
no rows
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** sets denominator **0**, like an empty slicer filter with no orders.
- **Line 2** prints **no rows** when **den** is **0**, otherwise it would divide **99** by **den**. On the sheet, `=IF(COUNTA(range)=0,"no rows",SUM()/COUNT())` follows the same idea.

> <font color='green'>**Result**</font> The headline tile shows readable text instead of **#DIV/0!** while Arjun resets the slicer to a category that has orders.

### <font color='green'>Extending it: circular reference on a tile</font>

> <font color='purple'>**A headline cell contains `=AVERAGE(B2:B10)` but **B5** points back at that same headline cell. What warning appears?**</font>

The sheet flags a **circular reference** because the tile depends on **B5**, and **B5** depends on the tile. Arjun breaks the loop by moving the average inputs to a helper block that does not include the tile address.

> <font color='green'>**Result**</font> Guards fix divide-by-zero; breaking the loop fixes circles. **TRIM** and colors do not solve either error.

### <font color='purple'>Quiz 4</font>

**Question:** A circular reference warning often means:

**Options:**
- A) A formula refers to its own cell
- B) TRIM was forgotten
- C) Pivot refresh
- D) Chart colour

**Correct Answer:** A

**Explanation:**
- **A)** The formula chain loops back to the same cell, so the sheet cannot settle on one value.
- **B)** **TRIM** cleans spaces in text and does not create circular logic.
- **C)** Pivot refresh updates summaries; it is not itself a circular reference.
- **D)** Chart colour is visual only and does not change formula dependencies.

---
## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did slicers, charts, and guards fix the Monday dashboard?**</font>

Arjun linked the category slicer to every pivot, reset the filter from last week's category to this week's mix, and watched kurta-only views drop to **2** rows in the toy check. He relinked the pivot chart so it moved when the pivot refreshed. Conditional formatting on quantity flagged **4** and **3**, not the wrong column. Headline tiles showed sum **6** and count **3** from formulas, and an **IF** guard printed **no rows** instead of **#DIV/0!** when the filter emptied. The owner opened the meeting with live numbers.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: **yes when linked**—a slicer filters every pivot it is connected to, not charts alone.

```python
qtys=[2,1,3]
print(sum(qtys))
```

**Output**

```
6
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** lists the three quantities behind the headline sum tile.
- **Line 2** prints **6**, confirming the total quantity tile matches the pivot slice.

### <font color='green'>Outcome</font>

| | Risk | Fix |
|:--|:-:|:-:|
| Stale slicer | wrong story | confirm filter + refresh |
| Empty filter | #DIV/0! | IF denominator zero |

> <font color='green'>**Therefore,**</font> Link slicers to all pivots, refresh before trusting charts, apply rules on the correct column, build headline tiles from formulas, and guard divides when filters can hit zero rows.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Configure a slicer so a pivot table filters interactively | Slicers filter connected pivots. |
| Build a pivot chart linked to a pivot table so it updates with the pivot | Pivot charts track their pivot. |
| Apply conditional formatting that highlights rows meeting a stated rule | Conditional formatting flags rows by rule. |
| Build a KPI dashboard sheet driven by pivots and lookup formulas | Dashboard tiles pull pivot and lookup results. |
| Debug a formula returning #VALUE!, #DIV/0! or a circular reference | IF guards prevent #DIV/0! and circular refs. |
| **Practical value** | Seller A opens meetings with live numbers, not stale filters. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.