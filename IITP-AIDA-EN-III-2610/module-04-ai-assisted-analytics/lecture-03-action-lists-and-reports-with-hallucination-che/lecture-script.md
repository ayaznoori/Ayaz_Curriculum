# <font color='#1d4ed8'>Lecture Script: Action Lists and Reports with Hallucination Checks</font>

---

## <font color='blue'>Agenda</font>

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Action list prompts | Write a prompt that turns an analysis finding into a prioritised list of next actions | 28 |
| 2 | Spot fake entities | Analyze a generated answer to identify hallucinated entities and citations | 30 |
| 3 | Validate claims | Validate every claim or assumption in a written analysis, draft or forecast against its source facts or figures | 32 |
| 4 | Plain language and action test | Rewrite a technical finding in language a non-specialist reader can act on<br>Evaluate a draft insight against whether it names an action the reader can take | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Keep `bb_slot_orders` SQL handy for every number check.

---

## <font color='blue'>Scenario</font>

**Before / after:** **BigBasket-style** lead **Meera** receives an AI draft memo. Before: cites **Hub Central** (not in file), says **60%** on-time. After: three numbered actions, **33.3%** checked, plain verbs.

> <font color="red">**🎯 Instructor Note**</font> Invented data only.

---

## <font color='blue'>Problem Statement</font>

Leadership nearly funded a fake hub because the model invented a name and inflated the rate. The insight paragraph had no verb anyone could execute.

> <font color='purple'>**How do you prompt actions, catch hallucinations, validate figures, and rewrite for non-specialists with clear next steps?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Which line must you check first: hub name or chart colour?" 30 seconds to respond in chat. Reveal in Closing.

---

## <font color='blue'>What We Will Use</font>

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | ChatGPT, Claude or Gemini prompts | Finding → numbered actions |
| 2 | Entity cross-check vs CSV | Hub and city names |
| 3 | SQLite totals | Match every percent |
| 4 | Plain-English rewrite | Action verb test |

---

## <font color='blue'>How: Walking Through Meera's Memo</font>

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

## <font color='blue'>Topic 1: Action List Prompts</font> `28 min`

Prompt: "Given: on-time 33.3%, evening avg 73.2 min, Hyderabad lowest city rate. Return 3 numbered actions, most urgent first, each starting with a verb, no new entities."

### <font color='green'>Quiz 1</font>

**Question:** A prompt for next actions should include:
- A) Prioritised verbs tied to metrics
- B) Made-up hub names
- C) Random quotes
- D) Empty output

**Correct Answer:** A

**Explanation:**
- **A)** Correct — ordered actions from findings.
- **B)** Wrong — entities must be checked.
- **C)** Wrong — noise.
- **D)** Wrong — no guidance.

---

## <font color='blue'>Topic 2: Spot Fake Entities</font> `30 min`

Cross-check every hub and city in the draft against:

```sql
SELECT DISTINCT hub_name, city_name FROM bb_slot_orders ORDER BY hub_name, city_name;
```

**Output**

```
+-----------+-------------+
| hub_name  | city_name   |
+-----------+-------------+
| Hub-East  | Bengaluru   |
| Hub-East  | Chennai     |
| Hub-East  | Hyderabad   |
| Hub-East  | Mumbai      |
| Hub-East  | Pune        |
| Hub-North | Bengaluru   |
| Hub-North | Chennai     |
| Hub-North | Hyderabad   |
| Hub-North | Mumbai      |
| Hub-North | Pune        |
| Hub-South | Bengaluru   |
| Hub-South | Hyderabad   |
| Hub-South | Mumbai      |
| Hub-South | Pune        |
| Hub-West  | Bengaluru   |
| Hub-West  | Chennai     |
| Hub-West  | Hyderabad   |
| Hub-West  | Mumbai      |
| Hub-West  | Pune        |
+-----------+-------------+
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** Read the aggregate from the teaching table only.
- **Line 2** Compare the result to the headline tile before publish.

### <font color='green'>Quiz 2</font>

**Question:** A citation to 'Internal Report 99' with no file attached is likely:
- A) Hallucinated source
- B) Always true
- C) SQL syntax
- D) A chart type

**Correct Answer:** A

**Explanation:**
- **A)** Correct — verify sources exist.
- **B)** Wrong — could be invented.
- **C)** Wrong — unrelated.
- **D)** Wrong — not a citation.

---

## <font color='blue'>Topic 3: Validate Claims</font> `32 min`

```sql
SELECT ROUND(100.0 * SUM(on_time_flag) / COUNT(*), 1) AS on_time_pct FROM bb_slot_orders;
```

**Output**

+----------------+----------------+----------------+
| orders         | on_time_orders | on_time_pct    |
+----------------+----------------+----------------+
| 120            | 40             | 33.3           |
+----------------+----------------+----------------+

Replace any draft claiming **60%** with **33.3%**.

<p align="center"><img src="images/06_on_time_kpi_tile.png" alt="On-time rate KPI near thirty-three percent" width="900"></p>

### <font color='green'>Quiz 3</font>

**Question:** Claim: 'On-time rate is 60%.' File shows 33.3%. You should:
- A) Fix claim to match SQL
- B) Keep 60%
- C) Delete the file
- D) Add emoji

**Correct Answer:** A

**Explanation:**
- **A)** Correct — validate every figure.
- **B)** Wrong — misstates fact.
- **C)** Wrong — file is source.
- **D)** Wrong — style only.

---

## <font color='blue'>Topic 4: Plain Language and Action Test</font> `20 min`

Rewrite: "Evening slot_band mean delivery_minutes elevated" → "Evening deliveries average **73** minutes; add riders on evening routes."

### <font color='green'>Quiz 4</font>

**Question:** Which insight is actionable for a hub lead?
- A) Delivery has variance
- B) Add 3 riders to Hyderabad evening routes by Friday
- C) Data is big
- D) Charts are pretty

**Correct Answer:** B

**Explanation:**
- **A)** Wrong — vague.
- **B)** Correct — names action and owner context.
- **C)** Wrong — not action.
- **D)** Wrong — aesthetic only.

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

Check **hub names** before colours. Memo ships with verified **33.3%** and actionable verbs.

> <font color='green'>**Therefore,**</font> Ship only after checks match the source file.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Write a prompt that turns an analysis finding into a prioritised list of next actions | Verb-led numbered list |
| Analyze a generated answer to identify hallucinated entities and citations | Crosswalk to DISTINCT lists |
| Validate every claim or assumption in a written analysis, draft or forecast against its source facts or figures | SQL reruns |
| Rewrite a technical finding in language a non-specialist reader can act on | Short sentences, units |
| Evaluate a draft insight against whether it names an action the reader can take | Verb + owner + date |
| **Practical value** | Memos leaders can fund |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
