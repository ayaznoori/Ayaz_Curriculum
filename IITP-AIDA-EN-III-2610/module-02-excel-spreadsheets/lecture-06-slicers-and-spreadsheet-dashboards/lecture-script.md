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

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 3 headline numbers; Topic 4 live #DIV/0! and circular fix.

---
## <font color='blue'>Scenario</font>

Single risk on a **Lenskart-style** eyewear Monday dashboard for Seller A **SHOP-A**: if the slicer stays on last week's category, today's meeting opens with yesterday's story.

> <font color="red">**🎯 Instructor Note**</font> Lenskart is only the setting. **Google Sheets** dashboard tab links pivots, slicers, and one key-numbers row.

---

## <font color='blue'>Problem Statement</font>

The dashboard showed zero average price because a helper cell divided by an empty slicer filter. A pivot chart did not update when the pivot refreshed. Conditional formatting highlighted the wrong column because only column E was selected.

> <font color='purple'>**How do you wire slicers, pivot charts, row flags, headline numbers, and fix #VALUE!, #DIV/0!, and circular references?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Does a slicer on category filter every connected pivot on the dashboard? Options: **yes when linked**, **never**, **only charts**." Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

Pivot Tables and Analysis left category summaries ready. Today slicers, linked pivot charts, conditional formatting, and error tracing on the dashboard sheet.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | Slicer → pivot | Click category to filter pivots |
| 2 | Pivot chart, Conditional format | Chart follows pivot; highlight rule rows |
| 3 | SUMIFS headline tiles | Key numbers driven by pivots and lookups |
| 4 | Error types | Fix #VALUE!, #DIV/0!, circular refs |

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

### <font color='green'>Example: filter simulation</font>

> <font color='purple'>**How many sample rows match category kurta?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> 02_slicer_bar.png

```python
cats = ['kurta', 'tee', 'kurta']
print(sum(1 for c in cats if c == 'kurta'))
```

**Output**

```
2
```

#### <font color='#c2410c'>Code Explanation</font>

- **Sheet:** Insert slicer on category; connect to each pivot.

> <font color='green'>**Result**</font> Two of three sample rows are kurta.

### <font color='purple'>Quiz 1</font>

**Question:** A slicer connected to a pivot table:

**Options:**
- A) Filters pivot rows interactively
- B) Deletes source data
- C) Replaces VLOOKUP
- D) Unshares the file

**Correct Answer:** A

**Explanation:**
- **A)** Slicers filter pivots.
- **B)** Source data stays.
- **C)** Lookups still exist.
- **D)** Sharing is separate.
## <font color='blue'>Topic 2: Charts and Row Flags</font> `30 min`

> <font color='purple'>**Which rows had qty above 3 in the sample?**</font>

### <font color='green'>Example: conditional flag</font>

> <font color='purple'>**List qty values at least 3**</font>

```python
qtys = [2, 4, 1, 3]
print([q for q in qtys if q >= 3])
```

**Output**

```
[4, 3]
```

#### <font color='#c2410c'>Code Explanation</font>

- **Sheet:** Conditional format custom formula `$D2>=3` on the table.

> <font color='green'>**Result**</font> Quantities 4 and 3 meet the rule.

### <font color='purple'>Quiz 2</font>

**Question:** A pivot chart updates when:

**Options:**
- A) Its pivot source refreshes
- B) The file is renamed
- C) Zoom changes
- D) Slicer is deleted only

**Correct Answer:** A

**Explanation:**
- **A)** Charts read pivot cache.
- **B)** Rename unrelated.
- **C)** Zoom cosmetic.
- **D)** Deleting slicer does not auto-fix chart data.
## <font color='blue'>Topic 3: Headline Numbers</font> `32 min`

> <font color='purple'>**What three numbers belong on the top row: total qty, average price, order count?**</font>

### <font color='green'>Example: headline block</font>

> <font color='purple'>**What are sum qty and order count in the sample?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> 01_dashboard_bar.png

```python
qtys = [2, 1, 3]
print(sum(qtys), len(qtys))
```

**Output**

```
6 3
```

#### <font color='#c2410c'>Code Explanation</font>

- **Sheet:** tiles use SUMIFS on the filtered pivot source or direct ranges.

> <font color='green'>**Result**</font> Sum is 6 across 3 orders.

### <font color='purple'>Quiz 3</font>

**Question:** Build a KPI dashboard sheet driven by pivots and lookup formulas means:

**Options:**
- A) Headline cells reference pivot/lookup results
- B) Hard-code yesterday's numbers
- C) Hide all pivots
- D) Remove slicers

**Correct Answer:** A

**Explanation:**
- **A)** Dashboard references live formulas.
- **B)** Hard-code goes stale.
- **C)** Pivots feed tiles.
- **D)** Slicers help filtering.
## <font color='blue'>Topic 4: Debug Errors</font> `20 min`

> <font color='purple'>**A tile shows #DIV/0! because the slicer filtered to zero rows. What do you check first?**</font>

### <font color='green'>Example: safe divide pattern</font>

> <font color='purple'>**What message when denominator is zero?**</font>

```python
den = 0
print('no rows' if den == 0 else 99/den)
```

**Output**

```
no rows
```

#### <font color='#c2410c'>Code Explanation</font>

- **Sheet:** `=IF(COUNTA(A:A)=0,"no rows",SUM()/COUNT())` style guard.

> <font color='green'>**Result**</font> Guard text beats #DIV/0! on the dashboard.

### <font color='purple'>Quiz 4</font>

**Question:** A circular reference warning often means:

**Options:**
- A) A formula refers to its own cell
- B) TRIM was forgotten
- C) Pivot refresh
- D) Chart colour

**Correct Answer:** A

**Explanation:**
- **A)** Circles point to self-reference.
- **B)** TRIM is text.
- **C)** Refresh is separate.
- **D)** Colour cosmetic.
## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did slicers, charts, and guards fix the Monday dashboard?**</font>

Linked slicers filtered pivots; charts followed refresh; headline tiles used live SUMIFS; IF guards replaced #DIV/0!.

> <font color="red">**🎯 Instructor Note**</font> Poll: yes when linked.

```python
qtys=[2,1,3]
print(sum(qtys))
```

**Output**

```
6
```

#### <font color='#c2410c'>Code Explanation</font>

- Headline sum matches tile check.

### <font color='green'>Outcome</font>

| | Risk | Fix |
|:--|:-:|:-:|
| Stale slicer | wrong story | confirm filter + refresh |
| Empty filter | #DIV/0! | IF denominator zero |

> <font color='green'>**Therefore,**</font> Link slicers, refresh pivots before charts, format rows with rules, build headline tiles from formulas, trace circular and divide errors.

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
