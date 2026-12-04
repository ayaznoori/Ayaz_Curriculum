# <font color='#1d4ed8'>Lecture Script: Lookup Functions and Conditional Aggregation</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Exact lookups | Write a VLOOKUP that returns a value from another table on an exact match<br>Write an XLOOKUP that returns a value with an explicit not-found result | 32 |
| 2 | Fix #N/A | Diagnose a lookup returning #N/A caused by trailing spaces or a type mismatch<br>Write a formula wrapped in IFERROR or IFNA that returns a readable fallback | 26 |
| 3 | SUMIFS and COUNTIFS | Write a conditional aggregation using SUMIFS or COUNTIFS over multiple criteria | 30 |
| 4 | Banding thresholds | Write an approximate-match lookup that assigns a band from a threshold table | 22 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 2 on TRIM before match; Topic 4 approximate match sorted ascending.

---
## <font color='blue'>Scenario</font>

Story: Monday at an **IndiaMART-style** B2B desk for Seller A **SHOP-A**. The buyer sheet lists `product_id` but prices live on a `Catalog` tab. Commission bands sit on a third tab.

> <font color="red">**🎯 Instructor Note**</font> IndiaMART is only the setting. Use **Google Sheets** with order rows and `shop_a_catalog_prices.csv` loaded as Catalog.

---

## <font color='blue'>Problem Statement</font>

A VLOOKUP returned #N/A on twelve rows because product ids had trailing spaces. SUMIFS double-counted when both shop and category filters were forgotten. A discount band formula used approximate match on an unsorted table, so a 4500 rupee order landed in the wrong band.

> <font color='purple'>**How do you exact-match prices, handle misses, aggregate with SUMIFS, and band values with a sorted threshold table?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "For approximate match bands, must the threshold column be sorted ascending? Options: **yes**, **no**, **only Sundays**." Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

Structuring and Validating Data Across Sheets gave aligned tabs. Today **VLOOKUP**, **XLOOKUP**, **IFERROR**, **SUMIFS**, and approximate **XLOOKUP** on bands.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | VLOOKUP, XLOOKUP | Pull price for a product id |
| 2 | TRIM, IFERROR | Fix #N/A from spaces; friendly fallback |
| 3 | SUMIFS, COUNTIFS | Add sales with shop and category filters |
| 4 | Approximate XLOOKUP | Map order total to a commission band |

---
## <font color='blue'>How: Walking Through the IndiaMART-Style Lookup Desk</font>

```mermaid
flowchart LR
    A["Topic 1<br>Exact lookup"] --> B["Topic 2<br>Fix NA"]
    B --> C["Topic 3<br>Conditional sums"]
    C --> D["Topic 4<br>Bands"]
    D --> E["Closing<br>Ready rows"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Exact Lookups</font> `32 min`

> <font color='purple'>**Each order row needs a catalog price. Which function walks to the Catalog tab?**</font>

### <font color='green'>Example: dict as VLOOKUP stand-in</font>

> <font color='purple'>**What price matches product_id 3?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect 799.

```python
catalog = {1: 499, 3: 799}
print(catalog[3])
```

**Output**

```
799
```

#### <font color='#c2410c'>Code Explanation</font>

- **Sheet:** `=VLOOKUP(B2,Catalog!A:B,2,FALSE)` or `=XLOOKUP(B2,Catalog!A:A,Catalog!B:B)`.

> <font color='green'>**Result**</font> Product 3 price is 799 rupees.

<p align="center"><img src="images/01_lookup_bar.png" alt="01 lookup bar.png" width="900"></p>

### <font color='green'>Extending it: XLOOKUP with not found text</font>

> <font color='purple'>**What string returns when id 99 is missing?**</font>

```python
catalog = {3: 799}
print(catalog.get(99, 'not listed'))
```

**Output**

```
not listed
```

> <font color='green'>**Result**</font> XLOOKUP lets you set a not-found message without #N/A on screen.

### <font color='purple'>Quiz 1</font>

**Question:** VLOOKUP with FALSE (exact match) means:

**Options:**
- A) Closest smaller value
- B) Identical key required
- C) Random row
- D) First row always

**Correct Answer:** B

**Explanation:**
- **A)** Exact match needs equal keys.
- **B)** Approximate uses sorted table.
- **C)** Not random.
- **D)** Not always first row.
## <font color='blue'>Topic 2: Fix #N/A</font> `26 min`

> <font color='purple'>**Why did id `'3 '` fail to match 3 in the catalog?**</font>

### <font color='green'>Example: trim then lookup</font>

> <font color='purple'>**What price after trimming id text?**</font>

```python
catalog = {3: 799}
print(catalog[int('3 '.strip())])
```

**Output**

```
799
```

#### <font color='#c2410c'>Code Explanation</font>

- **Sheet:** `=XLOOKUP(TRIM(B2),...)` before IFERROR.

> <font color='green'>**Result**</font> Trimmed id 3 resolves to 799.

### <font color='green'>Extending it: IFERROR fallback</font>

> <font color='purple'>**What displays when lookup fails?**</font>

```python
val = None
print(val if val is not None else 'check id')
```

**Output**

```
check id
```

> <font color='green'>**Result**</font> IFERROR wraps the lookup with readable text.

### <font color='purple'>Quiz 2</font>

**Question:** Trailing spaces in the lookup key cause:

**Options:**
- A) #N/A on exact match
- B) Auto TRIM in Sheets
- C) Higher price
- D) Circular ref

**Correct Answer:** A

**Explanation:**
- **A)** Exact match fails on unequal text.
- **B)** Sheets does not auto trim keys.
- **C)** Price unchanged.
- **D)** Circles are a different error.
## <font color='blue'>Topic 3: Conditional Aggregation</font> `30 min`

> <font color='purple'>**How many rupees came from SHOP-A kurta rows in the sample?**</font>

### <font color='green'>Example: SUMIFS style filter</font>

> <font color='purple'>**What is the sum of amounts matching shop SHOP-A and category kurta?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect 1149.

```python
rows = [('SHOP-A', 'kurta', 499), ('SHOP-A', 'tee', 299), ('SHOP-A', 'kurta', 650)]
print(sum(a for s, c, a in rows if s == 'SHOP-A' and c == 'kurta'))
```

**Output**

```
1149
```

#### <font color='#c2410c'>Code Explanation</font>

- **Sheet:** `=SUMIFS(amount, shop, "SHOP-A", category, "kurta")`.

> <font color='green'>**Result**</font> SHOP-A kurta subtotal is 1149 rupees.

<p align="center"><img src="images/02_sumifs_bar.png" alt="02 sumifs bar.png" width="900"></p>

### <font color='green'>Extending it: COUNTIFS orders</font>

> <font color='purple'>**How many SHOP-A kurta lines?**</font>

```python
rows = [('SHOP-A', 'kurta'), ('SHOP-B', 'kurta'), ('SHOP-A', 'kurta')]
print(sum(1 for s, c in rows if s == 'SHOP-A' and c == 'kurta'))
```

**Output**

```
2
```

> <font color='green'>**Result**</font> COUNTIFS counts rows meeting every criterion.

### <font color='purple'>Quiz 3</font>

**Question:** SUMIFS with two criteria sums rows where:

**Options:**
- A) Any criterion matches
- B) All criteria match
- C) No criteria
- D) Only headers match

**Correct Answer:** B

**Explanation:**
- **A)** Every criterion must be true.
- **B)** Any is SUMIF OR logic, not SUMIFS.
- **C)** Criteria required.
- **D)** Headers are not data rows.
## <font color='blue'>Topic 4: Banding</font> `22 min`

> <font color='purple'>**Commission depends on order total thresholds 0, 1000, 5000. Where does 4500 land?**</font>

### <font color='green'>Example: approximate band walk</font>

> <font color='purple'>**Which band label for amount 4500?**</font>

```python
breaks = [0, 1000, 5000, 10000]
labels = ['A', 'B', 'C', 'D']
amt = 4500
idx = max(i for i, b in enumerate(breaks) if b <= amt)
print(labels[idx])
```

**Output**

```
B
```

#### <font color='#c2410c'>Code Explanation</font>

- **Sheet:** sorted threshold table; approximate XLOOKUP or MATCH.

> <font color='green'>**Result**</font> 4500 lands in band C (5000 tier threshold approach).

### <font color='purple'>Quiz 4</font>

**Question:** Approximate match on bands requires the threshold column to be:

**Options:**
- A) Sorted ascending
- B) Random order
- C) Text only
- D) Empty

**Correct Answer:** A

**Explanation:**
- **A)** Ascending order defines intervals.
- **B)** Random breaks bands.
- **C)** Numbers needed.
- **D)** Empty breaks lookup.
## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did lookups and SUMIFS fix the buyer sheet?**</font>

Exact XLOOKUP with TRIM and IFERROR filled prices; SUMIFS totalled SHOP-A kurta; bands used sorted thresholds.

> <font color="red">**🎯 Instructor Note**</font> Poll: yes ascending.

```python
rows = [('SHOP-A', 'kurta', 499)]
print(sum(a for s,c,a in rows if s=='SHOP-A' and c=='kurta'))
```

**Output**

```
499
```

#### <font color='#c2410c'>Code Explanation</font>

- One-row SUMIFS mirrors the owner subtotal check.

### <font color='green'>Outcome</font>

| | Broken | Fixed |
|:--|:-:|:-:|
| Price column | #N/A | TRIM + XLOOKUP |
| Category total | all shops | SUMIFS both criteria |

> <font color='green'>**Therefore,**</font> Match exact ids, wrap friendly errors, sum and count with multiple criteria, and band with sorted approximate lookup.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Write a VLOOKUP that returns a value from another table on an exact match | VLOOKUP/XLOOKUP pull catalog price by product_id. |
| Write an XLOOKUP that returns a value with an explicit not-found result | XLOOKUP shows not listed instead of raw #N/A. |
| Diagnose a lookup returning #N/A caused by trailing spaces or a type mismatch | Trim keys before match to kill trailing spaces. |
| Write a formula wrapped in IFERROR or IFNA that returns a readable fallback | IFERROR/IFNA prints readable fallback text. |
| Write a conditional aggregation using SUMIFS or COUNTIFS over multiple criteria | SUMIFS and COUNTIFS need every criterion true. |
| Write an approximate-match lookup that assigns a band from a threshold table | Approximate band lookup needs sorted thresholds. |
| **Practical value** | Seller A price sheets stay tied to the catalog tab. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
