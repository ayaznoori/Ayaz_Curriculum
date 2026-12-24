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

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 2 on TRIM before match; Topic 4 approximate match sorted ascending. Live-fill one order row from the **Catalog** tab before SUMIFS.

---

## <font color='blue'>Scenario</font>

Arjun runs a Monday-morning desk modeled on **IndiaMART-style** B2B listings for **Seller A** with shop code **SHOP-A**. His buyer sheet lists **product_id** on each order line, but list prices live on a separate **Catalog** tab. Commission rates depend on order totals stored on a third tab with threshold bands.

| Sheet piece | What it holds | What Arjun needs from it |
|:--|:--|:--|
| Orders | **product_id**, shop, category, amount | Fill missing prices from **Catalog** |
| **Catalog** | id and price columns loaded from `shop_a_catalog_prices.csv` | Exact match for each id |
| Bands | Sorted thresholds and commission labels | Map each order total to one band |

When lookups stay clean, the owner sees rupee totals that match the catalog. When they break, #N/A spreads down the price column and SUMIFS either double-counts or leaves money on the table.

> <font color="red">**🎯 Instructor Note**</font> IndiaMART is only the setting; do not claim it uses this data. Use **Google Sheets** with order rows and `shop_a_catalog_prices.csv` loaded as **Catalog**.

---

## <font color='blue'>Problem Statement</font>

Arjun pasted a **VLOOKUP** down the price column. **Twelve** rows showed #N/A even though the ids looked correct on screen. The keys carried trailing spaces, so exact match failed against the catalog tab.

He ran **SUMIFS** for **SHOP-A** kurta sales but forgot the category filter. The total pulled in tee rows too, so the owner saw an inflated kurta number. A discount band formula used approximate match on a threshold table that was not sorted. A **4500** rupee order landed in the wrong commission band on the slide.

> <font color='purple'>**How do you exact-match prices, handle misses, aggregate with SUMIFS, and band values with a sorted threshold table?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "For approximate match bands, must the threshold column be sorted ascending? Options: **yes**, **no**, **only Sundays**." Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

Arjun stays inside **Google Sheets** on the buyer workbook: **VLOOKUP**, **XLOOKUP**, **TRIM**, **IFERROR**, **SUMIFS**, **COUNTIFS**, and approximate **XLOOKUP** on a sorted band table.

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

An **exact lookup** searches the catalog for a **product_id** that matches the order row character for character. **VLOOKUP** and **XLOOKUP** both can return the price column when the match mode is exact—not "closest smaller value."

Arjun's desk keeps ids on the order sheet and prices on **Catalog**. The formula walks to the catalog range, finds the row with the same id, and brings back the price cell. If the id is **3**, the sheet should show whatever price the catalog holds for **3**.

| Piece | Role on the desk |
|:--|:--|
| Lookup key | **product_id** on the order row |
| Table | **Catalog** columns for id and price |
| Exact flag | **FALSE** in **VLOOKUP**, or default exact **XLOOKUP** |

Walk-through with ids **1** and **3** in a tiny catalog: id **3** maps to **799** rupees in the Python stand-in below—the same number the exact formula should paste into the order row.

### <font color='green'>Example: dict as VLOOKUP stand-in</font>

> <font color='purple'>**What price matches product_id 3?**</font>

The next cell treats a Python dict like a two-column catalog. It will print the price stored for key **3**.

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

- **Sheet:** `=VLOOKUP(B2,Catalog!A:B,2,FALSE)` or `=XLOOKUP(B2,Catalog!A:A,Catalog!B:B)` pulls column **2** price when the id matches exactly.
- **Line 1** holds two ids and prices the way the **Catalog** tab does.
- **Line 2** prints the price for id **3**, which is the value **VLOOKUP**/**XLOOKUP** should return in the order sheet.

> <font color='green'>**Result**</font> Product **3** price is **799** rupees in the code output. The chart bars show **Pid1** near **500** rupees and **Pid3** near **800** rupees on the price scale—slightly rounded bar heights for the same two ids **1** and **3**.

<p align="center"><img src="images/01_lookup_bar.png" alt="Bar chart of catalog prices in rupees for product ids 1 and 3" width="900"></p>

### <font color='green'>Extending it: XLOOKUP with not found text</font>

> <font color='purple'>**What string returns when id 99 is missing?**</font>

Exact match fails when the id is not in the catalog. **XLOOKUP** can return plain text instead of leaving #N/A on screen. The next cell looks up id **99** and prints the fallback phrase when the key is missing.

```python
catalog = {3: 799}
print(catalog.get(99, 'not listed'))
```

**Output**

```
not listed
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** is a catalog with only id **3**, so **99** is absent.
- **Line 2** uses `.get` with a fallback string, matching how **XLOOKUP** accepts a "not found" message argument.

> <font color='green'>**Result**</font> **XLOOKUP** lets you set a not-found message without #N/A on screen. Arjun can show **not listed** to the owner while he fixes the catalog row.

### <font color='purple'>Quiz 1</font>

**Question:** VLOOKUP with FALSE (exact match) means:

**Options:**
- A) Closest smaller value
- B) Identical key required
- C) Random row
- D) First row always

**Correct Answer:** B

**Explanation:**
- **A)** Closest smaller value is approximate match, not **FALSE** exact mode.
- **B)** Exact match means the lookup key must equal a catalog key; that is why Arjun's trimmed ids matter.
- **C)** The function does not pick a random row; it searches for a definite key.
- **D)** The first row is not returned unless it happens to match the key.

---

## <font color='blue'>Topic 2: Fix #N/A</font> `26 min`

> <font color='purple'>**Why did id `'3 '` fail to match 3 in the catalog?**</font>

**#N/A** on an exact lookup usually means "no equal key found." A common cause is invisible text: a trailing space after **3** makes `'3 '` different from **3** even though they look the same in the cell.

**TRIM** removes leading and trailing spaces from text keys before the match. **IFERROR** or **IFNA** wraps the lookup so the sheet shows readable words—such as **check id**—instead of an error code. Those twelve failed rows on Arjun's sheet fit this pattern until keys are cleaned.

| Symptom | Likely cause | Fix on the desk |
|:--|:--|:--|
| #N/A with ids that "look" right | Trailing spaces in the order column | **TRIM** the key, then lookup |
| #N/A after trim | Id missing from **Catalog** | **IFERROR** with a fallback message |

Walk-through: text `'3 '` becomes **3** after strip/trim, then the catalog returns **799**.

### <font color='green'>Example: trim then lookup</font>

> <font color='purple'>**What price after trimming id text?**</font>

The next cell strips spaces from `'3 '`, turns it into a number, and looks up the price. It will print the catalog price for id **3**.

```python
catalog = {3: 799}
print(catalog[int('3 '.strip())])
```

**Output**

```
799
```

#### <font color='#c2410c'>Code Explanation</font>

- **Sheet:** `=XLOOKUP(TRIM(B2),...)` cleans the key before the match; **IFERROR** can wrap the whole expression.
- **Line 1** holds the price for numeric id **3**.
- **Line 2** strips spaces from `'3 '`, converts to int, and prints **799**, which is what a cleaned sheet row should show.

> <font color='green'>**Result**</font> Trimmed id **3** resolves to **799**. That is why Arjun clears the twelve #N/A rows once **TRIM** sits inside the formula.

### <font color='green'>Extending it: IFERROR fallback</font>

> <font color='purple'>**What displays when lookup fails?**</font>

When trim is not enough—such as a true missing id—the wrapper should show a clear message. The next cell treats a failed lookup as **None** and prints fallback text instead.

```python
val = None
print(val if val is not None else 'check id')
```

**Output**

```
check id
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** stands in for a lookup that found no value.
- **Line 2** prints **check id** when the value is missing, matching the second argument of **IFERROR** in the sheet.

> <font color='green'>**Result**</font> **IFERROR** wraps the lookup with readable text so the owner sees **check id** rather than #N/A on the buyer sheet.

### <font color='purple'>Quiz 2</font>

**Question:** Trailing spaces in the lookup key cause:

**Options:**
- A) #N/A on exact match
- B) Auto TRIM in Sheets
- C) Higher price
- D) Circular ref

**Correct Answer:** A

**Explanation:**
- **A)** Exact match compares full text; a space makes the key unequal, so the lookup returns #N/A.
- **B)** **Google Sheets** does not automatically trim keys inside **VLOOKUP**; Arjun must add **TRIM**.
- **C)** Trailing spaces change the match, not the catalog price stored for a real id.
- **D)** A circular reference is a different error where a formula points back to itself.

---

## <font color='blue'>Topic 3: Conditional Aggregation</font> `30 min`

> <font color='purple'>**How many rupees came from SHOP-A kurta rows in the sample?**</font>

**SUMIFS** adds amount cells only when every criterion is true—such as shop equals **SHOP-A** and category equals **kurta**. **COUNTIFS** counts rows the same way without adding rupees.

Arjun's double-count mistake came from summing with only the shop filter. Tee rows from **SHOP-A** crept into what was supposed to be a kurta-only total. With both filters, only kurta lines contribute.

| Row in sample | Shop | Category | Amount |
|:--|:--|:--|:--|
| 1 | **SHOP-A** | kurta | **499** |
| 2 | **SHOP-A** | tee | **299** |
| 3 | **SHOP-A** | kurta | **650** |

Walk-through: kurta rows on **SHOP-A** are **499** and **650**, which sum to **1149**. The tee row **299** stays out when both criteria apply.

### <font color='green'>Example: SUMIFS style filter</font>

> <font color='purple'>**What is the sum of amounts matching shop SHOP-A and category kurta?**</font>

The next cell loops the three sample rows and adds amounts only when shop and category both match. It will print one rupee total.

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

- **Sheet:** `=SUMIFS(amount, shop, "SHOP-A", category, "kurta")` uses the same "all criteria true" rule.
- **Line 1** lists three **SHOP-A** rows with mixed categories.
- **Line 2** adds **499** and **650** and skips the tee line **299**.

> <font color='green'>**Result**</font> **SHOP-A** kurta subtotal is **1149** rupees. The chart shows a **Kurta** bar near **1150** on the **SHOP-A** rupees scale and a **Tee** bar at **300**, separating kurta totals from tee totals for the same shop.

<p align="center"><img src="images/02_sumifs_bar.png" alt="Bar chart of SHOP-A rupee totals for kurta versus tee categories" width="900"></p>

### <font color='green'>Extending it: COUNTIFS orders</font>

> <font color='purple'>**How many SHOP-A kurta lines?**</font>

The owner may ask how many lines—not just how many rupees. **COUNTIFS** uses the same filters but counts rows. The next cell counts lines where shop is **SHOP-A** and category is **kurta**.

```python
rows = [('SHOP-A', 'kurta'), ('SHOP-B', 'kurta'), ('SHOP-A', 'kurta')]
print(sum(1 for s, c in rows if s == 'SHOP-A' and c == 'kurta'))
```

**Output**

```
2
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** is three order lines with shop and category only.
- **Line 2** counts rows where both **SHOP-A** and **kurta** are true, matching **COUNTIFS** logic.

> <font color='green'>**Result**</font> **COUNTIFS** counts rows meeting every criterion. Here **2** lines qualify, which pairs with the two kurta amounts that built **1149** rupees.

### <font color='purple'>Quiz 3</font>

**Question:** SUMIFS with two criteria sums rows where:

**Options:**
- A) Any criterion matches
- B) All criteria match
- C) No criteria
- D) Only headers match

**Correct Answer:** B

**Explanation:**
- **A)** "Any criterion" would let tee rows into a kurta total; **SUMIFS** requires every test to pass.
- **B)** All criteria must be true on the same row, which is how Arjun fixes the owner subtotal.
- **C)** **SUMIFS** always needs at least one criterion range and rule.
- **D)** Header cells are labels; **SUMIFS** runs on data rows beneath them.

---

## <font color='blue'>Topic 4: Banding</font> `22 min`

> <font color='purple'>**Commission depends on order total thresholds 0, 1000, 5000. Where does 4500 land?**</font>

**Approximate match** on a sorted threshold table finds the largest break value that is still less than or equal to the order total. Commission bands are not exact id lookups; they are "which bucket does this rupee amount fall into?"

Arjun's wrong slide came from an unsorted threshold column. Once the breaks sort ascending—**0**, then **1000**, then **5000**, then higher—the same formula lands on a stable label.

| Threshold (sorted) | Label in toy table |
|:--|:--|
| **0** | **A** |
| **1000** | **B** |
| **5000** | **C** |
| **10000** | **D** |

Walk-through for amount **4500**: the highest break still below **4500** is **1000**, not **5000**, because **5000** is greater than **4500**. In the sample labels list, index for break **1000** is band **B**.

### <font color='green'>Example: approximate band walk</font>

> <font color='purple'>**Which band label for amount 4500?**</font>

The next cell walks the sorted breaks and picks the label for amount **4500**. It will print one letter.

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

- **Sheet:** Use a sorted threshold table; approximate **XLOOKUP** or **MATCH** reads the same "largest break not above the amount" rule.
- **Line 1** lists ascending breaks starting at **0**, **1000**, and **5000**.
- **Line 2** holds the band letters aligned to those breaks.
- **Line 3** sets the order total **4500** rupees from Arjun's problem slide.
- **Line 4** finds the last break still at or below **4500**, which is **1000** at index **1**.
- **Line 5** prints label **B**.

> <font color='green'>**Result**</font> Amount **4500** lands in band **B** when breaks sort ascending. That differs from the wrong band Arjun showed when the threshold column was out of order.

### <font color='purple'>Quiz 4</font>

**Question:** Approximate match on bands requires the threshold column to be:

**Options:**
- A) Sorted ascending
- B) Random order
- C) Text only
- D) Empty

**Correct Answer:** A

**Explanation:**
- **A)** Ascending thresholds define clean intervals; approximate match walks upward until the next break.
- **B)** Random order makes the same **4500** rupee order jump between bands depending on row order.
- **C)** Band tables use numeric thresholds; text-only columns cannot define rupee cuts.
- **D)** An empty threshold column leaves no breaks to match against.

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did lookups and SUMIFS fix the buyer sheet?**</font>

Arjun can walk the owner through the fixes: exact **XLOOKUP** with **TRIM** and **IFERROR** fills prices without #N/A clutter; **SUMIFS** with shop and category restores the **SHOP-A** kurta total; sorted thresholds make band **B** stable for **4500** rupees.

> <font color="red">**🎯 Instructor Note**</font> Poll: yes ascending.

The closing cell sums one kurta line as a quick owner check mirroring **SUMIFS**.

```python
rows = [('SHOP-A', 'kurta', 499)]
print(sum(a for s,c,a in rows if s=='SHOP-A' and c=='kurta'))
```

**Output**

```
499
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** is a single **SHOP-A** kurta row.
- **Line 2** prints **499**, showing one-row **SUMIFS** logic before Arjun copies the formula down.

### <font color='green'>Outcome</font>

| | Broken | Fixed |
|:--|:-:|:-:|
| Price column | #N/A | TRIM + XLOOKUP |
| Category total | all shops | SUMIFS both criteria |

> <font color='green'>**Therefore,**</font> Match exact ids, wrap friendly errors, sum and count with multiple criteria, and band with sorted approximate lookup.

Poll reveal: approximate match bands need thresholds **sorted ascending**—not random order and not only on Sundays.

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