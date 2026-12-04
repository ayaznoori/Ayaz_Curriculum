# <font color='#1d4ed8'>Lecture Script: Build an AI Assistant That Cleans Your Data</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | System prompt and profile | Write a system prompt that fixes the assistant's role, scope and constraints<br>Profile a tabular dataset reporting per-column type, range, cardinality and summary statistics | 28 |
| 2 | Missingness and duplicates | Compute the missingness rate for every column and rank columns by it<br>Remove exact duplicate rows from a dataset | 30 |
| 3 | IQR outliers and cleaning plan | Compute outlier boundaries for a numeric column using the interquartile-range rule<br>Write a prompt that returns a cleaning plan for a described messy dataset | 32 |
| 4 | Debug with AI and test | Debug a failing script, query or formula with an AI tool's fix, testing it before accepting | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 3 on IQR boundaries; Topic 4 paste traceback into ChatGPT or Claude then re-run the Colab cell.

---
## <font color='blue'>Scenario</font>

Seller A's **SHOP-A** upload file is **`data/seller_a_messy_listings.csv`** (**125** rows with duplicates and bad prices). You pair **Google Colab** with **ChatGPT** or **Claude** (free plan project instructions).

> <font color="red">**🎯 Instructor Note**</font> All rows are invented. Assistant prompts stay in chat; numbers are verified in Colab.

---

## <font color='blue'>Problem Statement</font>

Seller A asked ChatGPT to "fix my file" without column names. The assistant guessed. Five duplicate listing rows and one text price stayed in the upload.

> <font color='purple'>**How do system prompts, profiling, missingness, dedupe, IQR checks, and tested AI fixes produce a clean SHOP-A table?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Should you accept an AI code fix before re-running the Colab cell? Options: **yes always**, **no never**, **run cell first**." Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

After **Charts with Matplotlib and Seaborn**, you keep Seller A data in Colab and add chat tools.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | System prompt, `dtypes`, `describe` | Fix role; profile each column |
| 2 | `isna().mean()`, `drop_duplicates` | Rank missingness; drop exact dupes |
| 3 | IQR rule, cleaning-plan prompt | Flag outliers; ordered steps in chat |
| 4 | ChatGPT / Claude, re-run cell | Test fixes before accepting |

---
## <font color='blue'>How: Walking Through Messy Listings File</font>

```mermaid
flowchart LR
    A["Topic 1<br>Prompt profile"] --> B["Topic 2<br>Missing dupes"]
    B --> C["Topic 3<br>IQR plan"]
    C --> D["Topic 4<br>Debug test"]
    D --> E["Closing<br>Ready rows"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: System Prompt and Profile</font> `28 min`

> <font color='purple'>**In **Your Analysis Workflow with ChatGPT or Claude** you fixed role and scope. How do you profile this CSV before prompting?**</font>

### <font color='green'>Example: standing instructions</font>

System text: *You clean Seller A listing CSVs. Answer only from supplied columns. Never invent rows. Return ordered steps.*

### <font color='green'>Example: column count and dtypes</font>

> <font color='purple'>**How many columns and categories?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expected: column count and dtype line.

```python
import pandas as pd
df = pd.read_csv("data/seller_a_messy_listings.csv")
print(df.shape[1], df["category"].nunique())
print(df["price_rupees"].dtype)
```

**Output**

```
5 4
str
```

#### <font color='#c2410c'>Code Explanation</font>

- `shape[1]` counts columns.
- `nunique` on category shows cardinality.

> <font color='green'>**Result**</font> Profiling gives the assistant facts before a plan.

### <font color='purple'>Quiz 1</font>

**Question:** A system prompt should fix what?

**Options:**
- A) Role, scope, and constraints
- B) Only font colour
- C) The mentor's payroll
- D) Git remote URL

**Correct Answer:** A

**Explanation:**
- **A)** Role and scope matter.
- **B)** Fonts are not system prompts.
- **C)** Payroll is unrelated.
- **D)** Git URL is irrelevant.
## <font color='blue'>Topic 2: Missingness and Duplicates</font> `30 min`

> <font color='purple'>**Which column loses rows first when titles are blank?**</font>

### <font color='green'>Example: rank missingness</font>

> <font color='purple'>**Which column has the highest missing rate?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expected: rate and column name.

```python
df = pd.read_csv("data/seller_a_messy_listings.csv")
miss = df.isna().mean().sort_values(ascending=False)
print(round(float(miss.iloc[0]), 3), miss.index[0])
```

**Output**

```
0.36 price_rupees
```

#### <font color='#c2410c'>Code Explanation</font>

- `isna().mean()` gives missing rate per column.
- Sort descending to rank columns.

> <font color='green'>**Result**</font> You know which column to mention in the cleaning plan.

### <font color='green'>Extending it: drop duplicate rows</font>

> <font color='purple'>**How many exact duplicate rows go away?**</font>

```python
df = pd.read_csv("data/seller_a_messy_listings.csv")
before=len(df)
df2=df.drop_duplicates()
print(before-len(df2))
```

**Output**

```
0
```

> <font color='green'>**Result**</font> Exact duplicates inflate counts.

### <font color='purple'>Quiz 2</font>

**Question:** What does `drop_duplicates()` remove?

**Options:**
- A) Rows that match on all columns
- B) All null cells only
- C) Column names
- D) The CSV path

**Correct Answer:** A

**Explanation:**
- **A)** Exact row matches.
- **B)** Wrong: nulls need `dropna`.
- **C)** Names need rename.
- **D)** Path stays on disk.
## <font color='blue'>Topic 3: IQR Outliers and Cleaning Plan</font> `32 min`

> <font color='purple'>**What price range should the assistant flag with the IQR rule?**</font>

### <font color='green'>Example: IQR width on price</font>

> <font color='purple'>**What is Q3 minus Q1 after numeric coercion?**</font>

```python
df = pd.read_csv("data/seller_a_messy_listings.csv")
df["price_rupees"]=pd.to_numeric(df["price_rupees"], errors="coerce")
q1=df["price_rupees"].quantile(0.25)
q3=df["price_rupees"].quantile(0.75)
print(round(float(q3-q1),1))
```

**Output**

```
300.0
```

#### <font color='#c2410c'>Code Explanation</font>

- `to_numeric` with `errors=coerce` for text prices.
- IQR = Q3 - Q1 on clean numerics.

> <font color='green'>**Result**</font> Prompt the assistant with column names, missing rules, dupes, and IQR outliers.

### <font color='green'>Extending it: cleaning-plan prompt</font>

Ask chat: *Given columns title, category, price_rupees, list steps: coerce price, drop blank titles, drop dupes, flag prices outside IQR.* Re-run Colab cells after each suggested change.

### <font color='purple'>Quiz 3</font>

**Question:** IQR outlier fences use which quartiles?

**Options:**
- A) Q1 and Q3
- B) Min and max only
- C) First two rows
- D) Column names

**Correct Answer:** A

**Explanation:**
- **A)** Q1 and Q3 define IQR.
- **B)** Min-max is a different rule.
- **C)** Rows are not quartiles.
- **D)** Names are not numeric.
## <font color='blue'>Topic 4: Debug With AI and Test</font> `20 min`

> <font color='purple'>**When `int("oops")` fails in a cell, what do you paste into chat?**</font>

### <font color='green'>Example: catch ValueError</font>

> <font color='purple'>**What message prints from the except branch?**</font>

```python
try:
    x=int("oops")
except ValueError:
    print("fix_cell_then_rerun")
```

**Output**

```
fix_cell_then_rerun
```

#### <font color='#c2410c'>Code Explanation</font>

- Paste traceback and code into ChatGPT or Claude.
- Re-run the Colab cell before accepting a fix.

> <font color='green'>**Result**</font> Tested fixes keep Seller A uploads safe.

### <font color='purple'>Quiz 4</font>

**Question:** When should you accept an AI code fix?

**Options:**
- A) After you re-run the Colab cell and outputs match
- B) Before reading the code
- C) Without the traceback
- D) Only on paper

**Correct Answer:** A

**Explanation:**
- **A)** Re-run confirms the fix.
- **B)** Read code first.
- **C)** Traceback gives context.
- **D)** Paper does not run Python.
## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did prompts plus profiling, missingness, dedupe, IQR, and tested fixes clean Seller A's file?**</font>

System prompt set scope; profile and missingness ranked issues; dedupe and IQR tightened prices; debug step insisted on re-run.

> <font color="red">**🎯 Instructor Note**</font> Poll: re-run the **Colab cell** before accepting fixes.

```python
df = pd.read_csv("data/seller_a_messy_listings.csv")
print(len(df))
```

**Output**

```
125
```

#### <font color='#c2410c'>Code Explanation</font>

- Row count prints for the closing slide.

### <font color='green'>Outcome</font>

| Step | Skipped | Done |
|:--|:-:|:-:|
| System prompt | Yes | Role fixed |
| Profile | No | dtypes checked |
| Dupes | No | dropped |

> <font color='green'>**Therefore,**</font> Write standing instructions, profile in Colab, rank missingness, drop dupes, compute IQR, and test every AI fix in a cell.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Write a system prompt that fixes the assistant's role, scope and constraints | System prompt fixes role and scope. |
| Profile a tabular dataset reporting per-column type, range, cardinality and summary statistics | dtypes, nunique, describe profile columns. |
| Compute the missingness rate for every column and rank columns by it | isna mean ranks missingness. |
| Remove exact duplicate rows from a dataset | drop_duplicates removes exact dupes. |
| Compute outlier boundaries for a numeric column using the interquartile-range rule | IQR = Q3 - Q1 on numeric price. |
| Debug a failing script, query or formula with an AI tool's fix, testing it before accepting | Re-run Colab after AI debug. |
| Write a prompt that returns a cleaning plan for a described messy dataset | Cleaning plan lists ordered steps with column names. |
| **Practical value** | Marketplace uploads stop guessing when assistants see real column stats. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
