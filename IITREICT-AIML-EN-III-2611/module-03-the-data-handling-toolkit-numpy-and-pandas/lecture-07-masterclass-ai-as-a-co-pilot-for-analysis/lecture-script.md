# <font color='#1d4ed8'>Lecture Script: MasterClass: AI as a Co-Pilot for Analysis</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Profile before prompts | Use AI-assisted tools and automated frameworks to accelerate data cleaning and pre-processing | 28 |
| 2 | Parse and verify | Apply a prompt-then-verify habit to AI-cleaned data | 30 |
| 3 | Draft questions | Use AI to generate data-driven questions and hypotheses | 28 |
| 4 | Surface odd cities | Use AI to surface non-obvious patterns worth investigating | 24 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 2 on verifying `n/a` loaded as missing; Topic 4 links Chennai’s low mean rating to four high-order outlets.

---

## <font color='blue'>Scenario</font>

**The risk:** A **Swiggy-style** partner onboarding desk must refresh metro scorecards before the Friday ops call. Arjun has **120** invented outlet rows in `data/food_partner_outlets_messy.csv`. He may ask **ChatGPT**, **Claude**, or **Gemini** for cleaning steps, but the desk signs only numbers his Colab cells reproduce.

**After you renamed hostel columns** in **Cleaning Data II: Type Conversions and Tidying**, the same habit applies here: AI suggests, pandas proves.

> <font color="red">**🎯 Instructor Note**</font> Swiggy is only the setting; the export is invented for teaching. Upload `data/food_partner_outlets_messy.csv` in **Google Colab**. Chat review date **4 December 2025**.

---

## <font color='blue'>Problem Statement</font>

Arjun pasted the CSV into chat with no dtypes and accepted a summary that said “all ratings are numeric.” `read_csv` had already turned ten `n/a` order cells into missing values, but the memo claimed zero gaps. Leadership almost re-ranked **Pune** using a mean that still mixed `PUN` with `Pune`.

> <font color='purple'>**How do you let AI speed up cleaning while you verify every column before hypotheses and pattern hunts go to the ops call?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "After AI lists cleaning steps, do you **rerun `isna().sum()` in Colab** or **trust the chat summary**?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

Runs in **Google Colab** with **pandas** on uploaded **`data/food_partner_outlets_messy.csv`**, plus **ChatGPT**, **Claude**, or **Gemini** for draft prompts. You already load CSV files, strip text, and map labels from **Cleaning Data I** and **Cleaning Data II**.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | `read_csv`, `dtypes`, `isna` | One audit table before any AI plan |
| 2 | `str` accessors, `to_numeric`, chat paste-back | Verify ratings and orders after AI hints |
| 3 | `groupby`, `mean`, hypothesis bullets | Turn tidy metrics into plain questions |
| 4 | `agg`, sort, bar check | Flag a city that is low-rated yet busy |

---
## <font color='blue'>How: Walking Through the Partner Outlet Export</font>

```mermaid
flowchart LR
    A["Topic 1<br>Audit"] --> B["Topic 2<br>Verify"]
    B --> C["Topic 3<br>Questions"]
    C --> D["Topic 4<br>Pattern"]
    D --> E["Closing<br>113 verified ratings"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Profile before prompts</font> `28 min`

> <font color='purple'>**Before you ask AI to “fix the file,” what does your notebook already know about dtypes and missing cells?**</font>

### <font color='green'>Example: six text columns and ten hidden order gaps</font>

> <font color='purple'>**How many columns load as text, and how many order cells are already missing?**</font>

> <font color='purple'>**Predict before running: What will happen?**</font>

> <font color="red">**🎯 Instructor Note**</font> Expect **6** text columns and **10** missing order cells because `read_csv` treats `n/a` as missing.

```python
import pandas as pd
df = pd.read_csv("data/food_partner_outlets_messy.csv")
miss = df.isna().sum()
print(int((df.dtypes == "str").sum()), int(miss["monthly_orders_txt"]), int(df.shape[0]))
```

**Output**

```
6 10 120
```

#### <font color='#c2410c'>Code Explanation</font>

- Line 2 loads all **120** partner rows from the uploaded CSV.
- Line 4 counts string columns and missing order cells before any AI plan.

<p align="center"><img src="images/01_missing_by_column_v1.png" alt="Bar chart of missing cell counts per column after read_csv on 120 partner outlets" width="900"></p>

> <font color='green'>**Result**</font> Every column still arrives as text storage, and ten order cells are already missing on load.

### <font color='green'>Extending it: paste a co-pilot cleaning brief</font>

Draft this into **ChatGPT**, **Claude**, or **Gemini** after the audit line prints:

> Columns: `outlet_code`, `city_name`, `zone_label`, `rating_text`, `monthly_orders_txt`, `live_since`. All six dtypes are text; ten order cells are missing; ratings include the word `stars` and seven `unknown` labels. List five cleaning steps in order and say which step must be verified with `to_numeric`.

Ask learners to compare the model’s order to your Topic 2 cells before they accept any step.

### <font color='purple'>Quiz 1</font>

**Question:** What should you run before trusting an AI cleaning plan?

**Options:**
- A) Publish the chat summary to leadership
- B) Profile dtypes and missing counts in your notebook
- C) Delete the CSV
- D) Sort by outlet code only

**Correct Answer:** B

**Explanation:**
- **A)** Wrong — summaries need notebook checks first.
- **B)** Correct — audit frames a grounded prompt.
- **C)** Wrong — you need the source file.
- **D)** Wrong — sort alone does not verify types.

---

## <font color='blue'>Topic 2: Parse and verify</font> `30 min`

> <font color='purple'>**When the chat says “strip stars and parse orders,” what counts prove the fix actually worked?**</font>

### <font color='green'>Example: ratings after strip and to_numeric</font>

> <font color='purple'>**How many rating cells fail to parse, and what is the median?**</font>

> <font color='purple'>**Predict before running: What will happen?**</font>

> <font color="red">**🎯 Instructor Note**</font> Expect **7** bad ratings (six `unknown` rows plus one blank edge) and median **3.9**.

```python
rat = df["rating_text"].astype(str).str.replace("stars", "", regex=False).str.strip()
rat_num = pd.to_numeric(rat, errors="coerce")
print(int(rat_num.isna().sum()))
print(round(float(rat_num.median()), 1))
```

**Output**

```
7
3.9
```

#### <font color='#c2410c'>Code Explanation</font>

- Lines 1–2 remove the word `stars`, then coerce text to numbers with `errors="coerce"`.
- Lines 3–4 count failures and print the median of parsed ratings.

<p align="center"><img src="images/02_rating_parse_bar_v1.png" alt="Bar chart comparing parsed partner ratings versus bad rating text on 120 rows" width="900"></p>

### <font color='green'>Extending it: orders and a standard city column</font>

> <font color='purple'>**Do order totals match after you strip commas and the word orders?**</font>

```python
ord_raw = df["monthly_orders_txt"].astype(str).str.replace("orders", "", regex=False)
ord_raw = ord_raw.str.replace(",", "", regex=False).str.strip()
orders = pd.to_numeric(ord_raw, errors="coerce")
city = df["city_name"].astype(str).str.strip().str.lower()
city_map = {"bangalore": "Bengaluru", "bengaluru": "Bengaluru", "blr": "Bengaluru",
            "hyderabad": "Hyderabad", "hyd": "Hyderabad", "pune": "Pune", "pun": "Pune",
            "chennai": "Chennai", "chn": "Chennai"}
work = df.assign(rating=rat_num, orders=orders, city=city.map(city_map))
print(int(orders.isna().sum()), int(orders.sum()))
```

**Output**

```
10 132215
```

#### <font color='#c2410c'>Code Explanation</font>

- Lines 1–3 parse order text the same way you would after an AI suggests stripping commas.
- Lines 4–7 map city spellings, then build one working frame with numeric rating and order columns.

<p align="center"><img src="images/03_orders_parse_bar_v1.png" alt="Bar chart of parsed monthly orders versus still-missing order cells" width="900"></p>

> <font color='green'>**Result**</font> Ten order cells stay missing and the verified sum is **132215** — paste that pair back if the chat claims a different total.

### <font color='purple'>Quiz 2</font>

**Question:** In prompt-then-verify, what do you paste back when the chat’s order sum disagrees?

**Options:**
- A) A screenshot of your slide theme
- B) The chat’s own paragraph again
- C) Your `isna().sum()` and `orders.sum()` from Colab
- D) Nothing — accept the difference

**Correct Answer:** C

**Explanation:**
- **A)** Wrong — visuals do not prove totals.
- **B)** Wrong — repeating the error does not verify.
- **C)** Correct — notebook counts ground the next prompt.
- **D)** Wrong — disagreements must be resolved before sharing.

---

## <font color='blue'>Topic 3: Draft questions</font> `28 min`

> <font color='purple'>**Once cities share one label each, what questions can you ask leadership without inventing facts?**</font>

### <font color='green'>Example: lowest mean rating and high-order outlets</font>

> <font color='purple'>**Which city has the lowest mean rating, and how many outlets cross 1500 orders?**</font>

> <font color='purple'>**Predict before running: What will happen?**</font>

> <font color="red">**🎯 Instructor Note**</font> Expect **Chennai** at **3.8** and **14** outlets above **1500** orders.

```python
means = work.groupby("city")["rating"].mean()
print(means.idxmin(), round(float(means.min()), 2))
print(int(work.loc[work["orders"] > 1500].shape[0]))
```

**Output**

```
Chennai 3.8
14
```

#### <font color='#c2410c'>Code Explanation</font>

- Line 1 averages ratings per standard city label.
- Lines 2–3 name the lowest city mean and count busy outlets for a hypothesis list.

<p align="center"><img src="images/04_mean_rating_by_city_v1.png" alt="Bar chart of mean partner rating by city after standard city labels" width="900"></p>

### <font color='green'>Extending it: ask AI for hypotheses you can test</font>

Prompt after the cell output:

> Given: Chennai mean rating **3.8**, fourteen outlets with orders above **1500**, four cities with **30** outlets each. Write three data-driven questions an ops lead could ask. Do not invent new cities or counts.

Keep only questions your `groupby` lines could answer in one or two cells.

### <font color='purple'>Quiz 3</font>

**Question:** Which question is safe to send leadership after the groupby above?

**Options:**
- A) Why is Chennai’s mean rating **3.8** while fourteen outlets exceed **1500** orders?
- B) What will revenue be in 2030 with no data?
- C) Rename every outlet to City Z
- D) Skip verification because the chat sounded confident

**Correct Answer:** A

**Explanation:**
- **A)** Correct — it cites verified means and counts.
- **B)** Wrong — forecasts need history not in the file.
- **C)** Wrong — inventing labels breaks the export.
- **D)** Wrong — verification comes before narrative.

---

## <font color='blue'>Topic 4: Surface odd cities</font> `24 min`

> <font color='purple'>**Which city pairs a low mean rating with several high-order outlets — a pattern worth a deeper dive?**</font>

### <font color='green'>Example: Chennai low rating with four busy outlets</font>

> <font color='purple'>**What city sorts lowest on mean rating while still showing multiple high-order rows?**</font>

> <font color='purple'>**Predict before running: What will happen?**</font>

> <font color="red">**🎯 Instructor Note**</font> Expect **Chennai**, mean **3.8**, **4** outlets at or above **1500** orders.

```python
band = work.assign(high_orders=work["orders"] >= 1500)
pat = band.groupby("city").agg(mean_rating=("rating", "mean"), high_order_rows=("high_orders", "sum"))
pat = pat.sort_values("mean_rating")
print(pat.index[0], round(float(pat.iloc[0]["mean_rating"]), 2), int(pat.iloc[0]["high_order_rows"]))
```

**Output**

```
Chennai 3.8 4
```

#### <font color='#c2410c'>Code Explanation</font>

- Line 1 flags outlets with at least **1500** monthly orders.
- Lines 2–4 aggregate mean rating and high-order counts per city, then surface the lowest-rated city.

<p align="center"><img src="images/05_high_order_outlets_v1.png" alt="Bar chart of outlets with at least 1500 monthly orders grouped by city" width="900"></p>

### <font color='green'>Extending it: co-pilot pattern prompt</font>

Paste the Chennai line into chat and ask:

> Suggest two non-obvious follow-up slices (zone, live_since, or order band) to explain low ratings with busy outlets. I will run each slice in pandas before adding it to the deck.

Reject any slice that needs columns or counts not in the file.

### <font color='purple'>Quiz 4</font>

**Question:** What makes Chennai worth a pattern investigation in this file?

**Options:**
- A) It has zero outlets
- B) It has the highest mean rating
- C) It was not in the CSV
- D) It has the lowest mean rating while four outlets still show high orders

**Correct Answer:** D

**Explanation:**
- **A)** Wrong — Chennai has **30** outlets.
- **B)** Wrong — its mean **3.8** is the lowest.
- **C)** Wrong — Chennai labels appear throughout.
- **D)** Correct — low rating plus busy outlets is the tension to explore.

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

Arjun profiles the export, lets AI draft cleaning and question lists, and verifies every number in Colab before the ops call. Chennai’s **3.8** mean with **4** high-order outlets becomes a grounded follow-up — not a chat hallucination.

> <font color="red">**🎯 Instructor Note**</font> Poll answer: **rerun `isna().sum()` in Colab** — never trust the chat summary alone.

```python
print(int(work["rating"].notna().sum()), int(work["orders"].notna().sum()), int(work.shape[0]))
```

**Output**

```
113 110 120
```

### <font color='green'>Outcome</font>

| | Chat-only memo | Prompt-then-verify |
|:--|:-:|:-:|
| Order gaps found | No | Yes — ten on load |
| City means trusted | No | Yes — Chennai **3.8** verified |
| Pattern for ops call | Guess | Chennai busy-outlet follow-up |

> <font color='green'>**Therefore,**</font> Use AI to speed cleaning ideas and hypotheses, but let pandas counts be the sign-off before you share tables or stories.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Use AI-assisted tools and automated frameworks to accelerate data cleaning and pre-processing | Audit dtypes and missing cells, then paste that profile into a co-pilot prompt. |
| Apply a prompt-then-verify habit to AI-cleaned data | Strip and `to_numeric` ratings and orders; paste **132215** and missing counts back when chat drifts. |
| Use AI to generate data-driven questions and hypotheses | Ground questions in verified means — Chennai **3.8** and **14** outlets above **1500** orders. |
| Use AI to surface non-obvious patterns worth investigating | Flag Chennai: lowest mean rating with **4** high-order outlets for a deeper slice. |
| **Practical value** | Partner desks avoid wrong metro rankings when co-pilot speed meets notebook proof. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.