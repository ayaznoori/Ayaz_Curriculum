# <font color='#1d4ed8'>Lecture Script: Your Analysis Workflow with ChatGPT or Claude</font>

---

## <font color='blue'>Agenda</font>

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Stages and fit | Classify analytics tasks by workflow stage and by whether generative AI can assist | 26 |
| 2 | Zero-shot vs few-shot | Compare zero-shot and few-shot prompting by the task types each suits | 28 |
| 3 | Standing instructions | Write a system prompt that fixes the assistant's role, scope and constraints | 32 |
| 4 | Grounded summaries and tables | Write a prompt that instructs the model to answer only from supplied reference text<br>Write a prompt that returns a stated summary from a CSV attached in a chat tool<br>Write a prompt that fixes a result table's columns and row grain so the AI returns that layout | 24 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 4 runs three short prompt drills; learners copy prompts into ChatGPT, Claude or Gemini free plans.

---

## <font color='blue'>Scenario</font>

A **BigBasket-style** analyst, **Priya**, gets Monday asks in chat: "Summarise February slots," "Draft SQL," "Rewrite for the hub lead." She must decide where AI helps and where SQLite plus Sheets stay in charge.

> <font color="red">**🎯 Instructor Note**</font> Invented `bb_slot_orders` sample rows in prompts; full file in `data/` for mentors.

---

## <font color='blue'>Problem Statement</font>

Priya pasted no rows and accepted a cheerful summary that named a fake hub. She skipped a system prompt, so the model argued about metrics definitions. A table came back with cities as rows and metrics as rows mixed together. The memo went to leadership with wrong counts.

> <font color='purple'>**At which workflow stages may AI assist, when do you few-shot, what standing instructions do you set, and how do you force grounded tables from a CSV?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Is it safe to publish AI totals without rerunning SQL?" Give learners 30 seconds to respond in chat; reveal in Closing.

---

## <font color='blue'>What We Will Use</font>

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | Workflow map | Question → query → chart → words |
| 2 | ChatGPT / Claude / Gemini | Zero-shot vs pasted example |
| 3 | System or custom instructions box | Role and limits |
| 4 | CSV attach in chat, Google Sheets check | Grounded summary and fixed columns |

---

## <font color='blue'>How: Walking Through Priya's Monday</font>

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

## <font color='blue'>Topic 1: Stages and Fit</font> `26 min`

> <font color='purple'>**Which stages can AI touch without replacing your SQL check?**</font>

| Stage | AI may help | You still verify |
|:--|:--|:--|
| Clarify question | Rewrite vague ask | Stakeholder sign-off |
| Query / sheet | Draft SQL or formula | Run in SQLite / Sheets |
| Visual | Suggest chart type | Tableau build |
| Narrative | Draft memo sentences | Totals vs source |

### <font color='green'>Quiz 1</font>

**Question:** Which task is safest to hand to generative AI without row-level numbers attached?
- A) Summarise a 5-row table pasted in the prompt
- B) Guess tomorrow's sales with no data
- C) Invent a city name not in the file
- D) Certify SQL without running it

**Correct Answer:** A

**Explanation:**
- **A)** Correct — small pasted tables can be summarised with checks.
- **B)** Wrong — forecast needs real history.
- **C)** Wrong — invented entities are hallucinations.
- **D)** Wrong — always run SQL locally.

---

## <font color='blue'>Topic 2: Zero-shot vs Few-shot</font> `28 min`

> <font color='purple'>**When is a worked example worth the extra tokens?**</font>

### <font color='green'>Example: zero-shot classification</font>

Prompt: "List whether each task is clarify, compute, or narrate for February slot data: (1) average minutes by slot (2) polite email to hub lead."

### <font color='green'>Extending it: few-shot table layout</font>

Show one miniature city,rate table then ask for the same columns for five cities from pasted rows.

### <font color='green'>Quiz 2</font>

**Question:** When should you add a worked example to the prompt?
- A) Never
- B) When output layout must match a pattern
- C) Only for images
- D) Only on paper

**Correct Answer:** B

**Explanation:**
- **A)** Wrong — few-shot helps shape output.
- **B)** Correct — examples teach format and grain.
- **C)** Wrong — examples are text/table focused here.
- **D)** Wrong — chat tools need digital examples.

---

## <font color='blue'>Topic 3: Standing Instructions</font> `32 min`

> <font color='purple'>**What belongs in a system prompt for an analysis assistant?**</font>

### <font color='green'>Example: system block</font>

"You are an analytics assistant for grocery slot data. Use only numbers I paste. Reply in short bullets. If data is missing, say 'not in file'. Never invent hubs or cities."

### <font color='green'>Quiz 3</font>

**Question:** A system prompt should fix what three things?
- A) Role, scope, constraints
- B) Font, colour, logo
- C) CPU, RAM, disk
- D) Monday, Tuesday, Wednesday

**Correct Answer:** A

**Explanation:**
- **A)** Correct — standing instructions bound behaviour.
- **B)** Wrong — slide design is separate.
- **C)** Wrong — hardware is irrelevant.
- **D)** Wrong — days are not prompt scope.

---

## <font color='blue'>Topic 4: Grounded Summaries and Tables</font> `24 min`

> <font color='purple'>**How do you pin column names and row grain?**</font>

### <font color='green'>Example: CSV summary prompt</font>

Attach `bb_slot_orders.csv` subset or paste 15 rows; ask: "Return three bullets: overall on-time %, slowest slot_band, top category by rupees. Use only attached rows."

**Predict before running: What will happen?**

```sql
SELECT ROUND(100.0 * SUM(on_time_flag) / COUNT(*), 1) AS on_time_pct
FROM bb_slot_orders;
```

**Output**

```
+----------------+----------------+----------------+
| orders         | on_time_orders | on_time_pct    |
+----------------+----------------+----------------+
| 120            | 40             | 33.3           |
+----------------+----------------+----------------+
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** The rate is the sum of on-time flags divided by order count.
- **Line 2** Use this SQL total to correct any AI summary bullet.

### <font color='green'>Extending it: fixed layout table prompt</font>

"Return markdown table with columns city_name, on_time_pct exactly; one row per city; sort on_time_pct descending."

```sql
SELECT city_name, ROUND(100.0 * SUM(on_time_flag) / COUNT(*), 1) AS on_time_pct
FROM bb_slot_orders GROUP BY city_name ORDER BY on_time_pct DESC, city_name;
```

**Output**

```
+-------------+-------------+-------------+
| city_name   | on_time_pct | order_count |
+-------------+-------------+-------------+
| Chennai     | 38.1        | 21          |
| Pune        | 38.1        | 21          |
| Mumbai      | 33.3        | 30          |
| Bengaluru   | 31.3        | 32          |
| Hyderabad   | 25.0        | 16          |
+-------------+-------------+-------------+
```

### <font color='green'>Quiz 4</font>

**Question:** To force answers only from supplied rows, you should:
- A) Ask the model to use outside news
- B) Paste the rows and forbid other sources
- C) Leave the prompt blank
- D) Raise temperature to 2

**Correct Answer:** B

**Explanation:**
- **A)** Wrong — invites hallucination.
- **B)** Correct — reference-only instruction.
- **C)** Wrong — model fills gaps.
- **D)** Wrong — high temperature adds noise.

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

Priya now maps stages, few-shots table layout, sets system scope, and checks SQL before send. Poll answer: **never** publish AI totals without rerunning SQL.

> <font color='green'>**Therefore,**</font> Ship only after checks match the source file.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Classify analytics tasks by workflow stage and by whether generative AI can assist | Narrate yes; compute verify |
| Compare zero-shot and few-shot prompting by the task types each suits | Few-shot for rigid tables |
| Write a system prompt that fixes the assistant's role, scope and constraints | Role + scope + constraints |
| Write a prompt that instructs the model to answer only from supplied reference text | Forbid outside facts |
| Write a prompt that returns a stated summary from a CSV attached in a chat tool | Attach + bullet format |
| Write a prompt that fixes a result table's columns and row grain so the AI returns that layout | Name columns and sort |
| **Practical value** | Faster drafts with human checks |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
