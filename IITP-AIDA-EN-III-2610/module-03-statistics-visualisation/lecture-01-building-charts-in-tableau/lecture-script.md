# <font color='#1d4ed8'>Lecture Script: Building Charts in Tableau</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Connect and classify fields | Configure a connection from a BI tool to a CSV, Excel or database source<br>Classify each field in a loaded table as a dimension or a measure | 30 |
| 2 | Measurement scale | Classify a variable by measurement scale as nominal, ordinal, interval or ratio | 28 |
| 3 | Build view and aggregate | Build a view by assigning fields to rows, columns and marks in a BI tool<br>Apply a non-default aggregation to a measure in a view | 32 |
| 4 | Format the view | Format numbers, titles and tooltips in a view so the values read correctly without explanation | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 2 nominal vs ratio; Topic 4 number and title cleanup in Tableau Public.

---
## <font color='blue'>Scenario</font>

Timeline — Tuesday build for Seller A **SHOP-A** on an **Urban Ladder-style** furniture desk:

| Time | Step |
|:--|:--|
| 10:00 | Connect `shop_a_sheet_orders.csv` in **Tableau Public** |
| 10:30 | Drag fields to Rows, Columns, Color |
| 11:00 | Change SUM to AVG where needed |

> <font color="red">**🎯 Instructor Note**</font> Urban Ladder is only the setting. Use **Tableau Public** 2024.x with the CSV in `data/`.

---

## <font color='blue'>Problem Statement</font>

Seller A opened Tableau and dragged `order_id` to Color, so the chart exploded into 120 colours. Average price used SUM instead of AVG. Axis labels showed raw numbers without rupees, so the owner misread thousands as hundreds.

> <font color='purple'>**How do you connect, tell dimensions from measures, classify scales, build a view, change aggregation, and format for reading?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Is `category_name` a dimension or a measure in Tableau? Options: **dimension**, **measure**, **both**." Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

Slicers and Spreadsheet Dashboards kept headline numbers in Sheets. Tableau Public reads the same CSV for exploratory charts.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | Data connection, metadata | Load CSV; blue vs green fields |
| 2 | Nominal / ratio scale | Pick chart-friendly field types |
| 3 | Rows, Columns, Marks | Build bar or line view; set AVG/SUM |
| 4 | Format pane | Titles, number units, tooltips |

---
## <font color='blue'>How: Walking Through the Urban Ladder Tableau Build</font>

```mermaid
flowchart LR
    A["Topic 1<br>Connect classify"] --> B["Topic 2<br>Scales"]
    B --> C["Topic 3<br>View aggregate"]
    C --> D["Topic 4<br>Format"]
    D --> E["Closing<br>Ready rows"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Connect and Classify</font> `30 min`

> <font color='purple'>**You import the CSV. Why is `qty` green but `category_name` blue?**</font>

### <font color='green'>Example: dimension vs measure lists</font>

> <font color='purple'>**Which fields are numeric measures in the sample schema?**</font>

```python
fields = {'order_id': 'number', 'category_name': 'text', 'qty': 'number'}
meas = [k for k,v in fields.items() if v=='number' and k!='order_id']
print(sorted(meas))
```

**Output**

```
['qty']
```

#### <font color='#c2410c'>Code Explanation</font>

- **Tableau:** dimensions are categories; measures aggregate.
- **Line 3** lists qty as measure-like.

> <font color='green'>**Result**</font> Qty is the main additive measure besides order_id.

<p align="center"><img src="images/03_dimension_measure_bar.png" alt="Bar chart counting four dimension fields and two measure fields in the order schema" width="900"></p>

### <font color='purple'>Quiz 1</font>

**Question:** `shop_code` should be treated as:

**Options:**
- A) Dimension
- B) Measure to SUM
- C) Continuous measure only
- D) Tooltip only always

**Correct Answer:** A

**Explanation:**
- **A)** Shop code is categorical.
- **B)** Summing codes is meaningless.
- **C)** It is discrete dimension.
- **D)** Tooltips optional.
## <font color='blue'>Topic 2: Measurement Scale</font> `28 min`

> <font color='purple'>**Is category nominal and price ratio?**</font>

### <font color='green'>Example: scale labels</font>

> <font color='purple'>**What scale fits category names?**</font>

```python
print('nominal')
```

**Output**

```
nominal
```

#### <font color='#c2410c'>Code Explanation</font>

- **Topic:** category is nominal; qty is ratio.

> <font color='green'>**Result**</font> Category names are nominal labels.

### <font color='purple'>Quiz 2</font>

**Question:** Ratio scale means:

**Options:**
- A) Zero is meaningful and ratios compare
- B) Order of names only
- C) Months are unordered
- D) Color of marks

**Correct Answer:** A

**Explanation:**
- **A)** Ratio supports multiply/divide compare.
- **B)** Nominal is names only.
- **C)** Months ordered ordinal.
- **D)** Color is mark choice.
## <font color='blue'>Topic 3: Build and Aggregate</font> `32 min`

> <font color='purple'>**Bar chart of total qty by category — what aggregation?**</font>

### <font color='green'>Example: sum qty by category</font>

> <font color='purple'>**What totals for kurta and tee?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect `5 1` for kurta and tee totals.

```python
rows = [('kurta', 2), ('tee', 1), ('kurta', 3)]
tot = {}
for c,q in rows:
    tot[c]=tot.get(c,0)+q
print(tot['kurta'], tot['tee'])
```

**Output**

```
5 1
```

#### <font color='#c2410c'>Code Explanation</font>

- **Tableau:** category on Columns, SUM(qty) on Rows.

> <font color='green'>**Result**</font> Totals 5 and 1 mirror a SUM bar chart.

<p align="center"><img src="images/01_tableau_bar.png" alt="Bar chart of total quantity by category with kurta 5 units and tee 1 unit for Seller A SHOP-A orders" width="900"></p>

### <font color='green'>Extending it: switch to average qty</font>

> <font color='purple'>**What average qty for kurta rows only?**</font>

```python
vals = [2, 3]
print(sum(vals)/len(vals))
```

**Output**

```
2.5
```

> <font color='green'>**Result**</font> Use AVG aggregation when the question asks per-order typical qty.

<p align="center"><img src="images/02_tableau_avg_bar.png" alt="Bar chart of average kurta quantity 2.5 units per order line in the sample" width="900"></p>

### <font color='purple'>Quiz 3</font>

**Question:** To show average price by category, set price to:

**Options:**
- A) AVG
- B) COUNT
- C) YEAR
- D) ATTR only

**Correct Answer:** A

**Explanation:**
- **A)** AVG answers typical price.
- **B)** COUNT counts rows.
- **C)** YEAR is date part.
- **D)** ATTR is single value helper.
## <font color='blue'>Topic 4: Format the View</font> `20 min`

> <font color='purple'>**Axes still show `1234.0000`. What do you change?**</font>

### <font color='green'>Example: round for display</font>

> <font color='purple'>**What readable price string?**</font>

```python
print(f'₹{round(1234.56):,}')
```

**Output**

```
₹1,235
```

#### <font color='#c2410c'>Code Explanation</font>

- **Tableau:** Format numbers → Currency custom rupees.

> <font color='green'>**Result**</font> Formatted ₹1,235 reads clearly.

<p align="center"><img src="images/04_formatted_price_bar.png" alt="Bar chart comparing raw 1234 and formatted 1235 rupee labels on the axis" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** A title that states the takeaway might read:

**Options:**
- A) Kurta outsells tee on qty in March
- B) Sheet1
- C) chart_2_final
- D) untitled

**Correct Answer:** A

**Explanation:**
- **A)** Takeaway titles guide the owner.
- **B)** Sheet1 is default.
- **C)** File names are not titles.
- **D)** Untitled hides insight.
## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did Tableau show category qty with clear units?**</font>

Connected CSV, kept ids as dimensions, summed qty by category, averaged where needed, formatted rupees on axes.

> <font color="red">**🎯 Instructor Note**</font> Poll: dimension.

```python
print(sum([2,1,3]))
```

**Output**

```
6
```

#### <font color='#c2410c'>Code Explanation</font>

- Sanity sum for headline tile.

### <font color='green'>Outcome</font>

| | Mis-drag | Fixed view |
|:--|:-:|:-:|
| order_id on Color | 120 colors | category on Columns |
| Price agg | SUM distortion | AVG when needed |

> <font color='green'>**Therefore,**</font> Connect CSV, classify dimensions and measures, respect scale, build view with deliberate aggregation, format numbers and titles for reading.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Configure a connection from a BI tool to a CSV, Excel or database source | Text to Columns or connector loads CSV. |
| Classify each field in a loaded table as a dimension or a measure | Blue dimensions vs green measures. |
| Classify a variable by measurement scale as nominal, ordinal, interval or ratio | Category nominal; qty ratio. |
| Build a view by assigning fields to rows, columns and marks in a BI tool | Drag fields to Rows and Columns. |
| Apply a non-default aggregation to a measure in a view | Switch SUM to AVG when question changes. |
| Format numbers, titles and tooltips in a view so the values read correctly without explanation | Format currency and write takeaway titles. |
| **Practical value** | Seller A explores order files visually before slides and dashboards. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
