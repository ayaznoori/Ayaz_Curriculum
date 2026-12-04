# <font color='#1d4ed8'>Lecture Script: AI-Assisted SQL and Excel: Write and Debug</font>

---

## <font color='blue'>Agenda</font>

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Prompt for SQL | Write a prompt that generates a SQL query from a schema and a business question | 28 |
| 2 | Validate SQL | Validate an AI-generated SQL query against the schema and the question asked | 32 |
| 3 | Validate Sheets formulas | Validate an AI-suggested spreadsheet formula against the stated calculation before using it | 30 |
| 4 | Debug with AI | Debug a failing script, query or formula with an AI tool's fix, testing it before accepting | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Load `data/shop_a_products.sql` in SQLite; Sheets checks run on a copied tab.

---

## <font color='blue'>Scenario</font>

| 9:00 | **Myntra-style** Seller A analyst **Kiran** asks AI for SHOP-A March category totals. |
| 9:05 | Query runs clean in Workbench. |
| 9:10 | Slide shows kurta total ₹9,386. |
| 9:20 | Hand check shows ₹6,042 for March SHOP-A kurta. |

> <font color="red">**🎯 Instructor Note**</font> Invented products table; AI drafts in this script are teaching examples.

---

## <font color='blue'>Problem Statement</font>

The AI omitted the March date filter. A Sheets formula divided by the wrong range. Kiran almost sent both to the review. The fix was schema-first prompts, filter checks, and rerunning after AI patches.

> <font color='purple'>**How do you prompt, validate SQL and formulas, and test AI fixes before trusting them?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Query runs with zero errors. Safe for slides?" 30 seconds to respond in chat. Reveal in Closing.

---

## <font color='blue'>What We Will Use</font>

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | ChatGPT / Claude / Gemini | Schema + question prompt |
| 2 | SQLite or MySQL Workbench | Run and compare filters |
| 3 | Google Sheets | Test AI formulas on sample cells |
| 4 | Chat + Workbench | Patch loop with rerun |

---

## <font color='blue'>How: Walking Through Kiran's Fix</font>

```mermaid
flowchart LR
    A["Topic 1"] --> B["Topic 2"]
    B --> C["Topic 3"]
    C --> D["Topic 4"]
    D --> E["Closing"]
    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Prompt for SQL</font> `28 min`

### <font color='green'>Example: prompt skeleton</font>

"Table shop_a_products columns: product_id, shop_code, category, price_rupees, listed_date. Question: total price_rupees and product count per category for SHOP-A listings in March 2025, only categories with total >= 1000, top 3 by total. SQLite syntax."

### <font color='green'>Quiz 1</font>

**Question:** A good SQL-generation prompt must include:
- A) Schema columns and business question
- B) Your favourite colour
- C) Empty prompt
- D) Only ORDER BY

**Correct Answer:** A

**Explanation:**
- **A)** Correct — schema plus question.
- **B)** Wrong — irrelevant.
- **C)** Wrong — model guesses.
- **D)** Wrong — incomplete.

---

## <font color='blue'>Topic 2: Validate SQL</font> `32 min`

**Predict before running: What will happen?**

```sql
SELECT category, COUNT(*) AS product_count, SUM(price_rupees) AS total_rs
FROM shop_a_products
WHERE shop_code = 'SHOP-A'
  AND listed_date BETWEEN '2025-03-01' AND '2025-03-31'
GROUP BY category
HAVING SUM(price_rupees) >= 1000
ORDER BY total_rs DESC, category
LIMIT 3;
```

**Output**

```
+----------+---------------+----------+
| category | product_count | total_rs |
+----------+---------------+----------+
| kurta    | 9             | 6042     |
| dupatta  | 6             | 4045     |
| bag      | 6             | 3995     |
+----------+---------------+----------+
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** Read the aggregate from the teaching table only.
- **Line 2** Compare the result to the headline tile before publish.

> <font color='green'>**Result**</font> True March kurta total **6042**, not **9386** without the date filter.

### <font color='green'>Quiz 2</font>

**Question:** AI SQL shows shop_code = 'SHOP-B' but the question was SHOP-A. First fix step?
- A) Change slide title
- B) Match filter to question before running
- C) Delete the table
- D) Email everyone

**Correct Answer:** B

**Explanation:**
- **A)** Wrong — filter error remains.
- **B)** Correct — validate against question.
- **C)** Wrong — data is fine.
- **D)** Wrong — does not fix SQL.

---

## <font color='blue'>Topic 3: Validate Sheets Formulas</font> `30 min`

### <font color='green'>Example: average order value</font>

Question: average price in column C for rows where column B = "SHOP-A". AI suggests `=AVERAGEIF(B:B,"SHOP-A",C:C)`. Test on three known rows in Sheets against manual `(c1+c2+c3)/3`.

### <font color='green'>Quiz 3</font>

**Question:** Sheets AI suggests =SUM(A:A)/COUNT(A:A) for average of column A. Sanity check?
- A) Compare to AVERAGE(A:A) on sample cells
- B) Trust without test
- C) Hide column A
- D) Merge all sheets

**Correct Answer:** A

**Explanation:**
- **A)** Correct — test formula on known cells.
- **B)** Wrong — AI formulas can divide by wrong count.
- **C)** Wrong — hides issue.
- **D)** Wrong — unrelated.

---

## <font color='blue'>Topic 4: Debug with AI</font> `20 min`

Paste the error or wrong row count, include schema, apply the patch, rerun LIMIT 3 check above.

### <font color='green'>Quiz 4</font>

**Question:** After AI fixes a failing query, you should:
- A) Run it and compare row counts to a check query
- B) Ship to production instantly
- C) Never run it
- D) Only share in chat

**Correct Answer:** A

**Explanation:**
- **A)** Correct — test before accept.
- **B)** Wrong — unchecked fix risky.
- **C)** Wrong — must execute.
- **D)** Wrong — run locally first.

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

No error does not mean correct. Poll: **not safe** without filter validation.

> <font color='green'>**Therefore,**</font> Ship only after checks match the source file.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Write a prompt that generates a SQL query from a schema and a business question | Schema + question + dialect |
| Validate an AI-generated SQL query against the schema and the question asked | Filters match ask |
| Validate an AI-suggested spreadsheet formula against the stated calculation before using it | Test on known cells |
| Debug a failing script, query or formula with an AI tool's fix, testing it before accepting | Rerun after patch |
| **Practical value** | AI drafts, you certify |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
