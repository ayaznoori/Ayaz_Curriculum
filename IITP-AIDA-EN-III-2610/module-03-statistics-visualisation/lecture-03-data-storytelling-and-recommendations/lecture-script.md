# <font color='#1d4ed8'>Lecture Script: Data Storytelling and Recommendations</font>

---

## <font color='blue'>Agenda</font>

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Layout and narrative | Design a dashboard layout that places the headline metric above supporting detail<br>Construct a narrative layer for a dashboard with headline, context and recommended action | 32 |
| 2 | Story points | Build a sequenced set of views that walks a reader from question to recommendation | 28 |
| 3 | Insight lines | Construct an insight statement pairing an observation with its business implication | 30 |
| 4 | Memo and validation | Construct an analytical memo using a context, insight and recommendation structure<br>Validate dashboard totals against the source data before publishing | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 3 is discussion-heavy; Topic 4 must include the SQLite total check before learners publish Tableau stories.

---

## <font color='blue'>Scenario</font>

Monday storyboard for a **BigBasket-style** hub lead:

1. **Headline:** on-time rate **33.3%** in February vs **92%** goal.
2. **Context:** evening slots average **73.2** minutes; afternoon **53.0**.
3. **Ask:** add riders on evening routes in **Hyderabad** first.

> <font color="red">**🎯 Instructor Note**</font> Invented `data/bb_slot_orders.csv`; do not claim real company performance.

---

## <font color='blue'>Problem Statement</font>

The published dashboard buried the rate at the bottom, showed twenty charts with no order, and the memo said "delivery is bad" with no action. Totals on the story differed from the CSV by **₹12,400** because one sheet used an inner join. Leadership rejected the pack.

> <font color='purple'>**How do you lay out, sequence, state insights, write a memo, and prove totals before sharing?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Which Hyderabad number must match SQLite before publish: bar colour or category total rupees?" Give learners 30 seconds to respond in chat; reveal in Closing.

---

## <font color='blue'>What We Will Use</font>

You already built dashboards with filters and KPI tiles. Today you add **Tableau Story** points plus memo sentences, and you validate with **SQLite**.

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | Dashboard layout zones, text boxes | Headline band then detail |
| 2 | Story points | One question per point |
| 3 | Insight template | Observation + implication |
| 4 | Memo outline, SQL check | Context → insight → recommendation |

---

## <font color='blue'>How: Walking Through the Monday Pack</font>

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

## <font color='blue'>Topic 1: Layout and Narrative</font> `32 min`

> <font color='purple'>**What belongs in the top band versus the lower third?**</font>

### <font color='green'>Example: zoned layout</font>

Top: KPI rate tile and target line. Middle: city bars and slot stack. Bottom: filtered order table.

<p align="center"><img src="images/06_on_time_kpi_tile.png" alt="Headline KPI tile with target reference" width="900"></p>

### <font color='green'>Extending it: narrative text box</font>

**Headline:** On-time rate **33.3%**. **Context:** Evening slots slowest. **Action:** Shift **3** riders to Hyderabad evening routes this week.

### <font color='green'>Quiz 1</font>

**Question:** Where should the headline on-time number sit on the dashboard?
- A) Bottom-right footnote
- B) Top band above detail charts
- C) Hidden tooltip only
- D) Behind the logo

**Correct Answer:** B

**Explanation:**
- **A)** Wrong — eyes land top-first.
- **B)** Correct — headline above supporting detail.
- **C)** Wrong — managers need it visible.
- **D)** Wrong — decoration should not hide metrics.

---

## <font color='blue'>Topic 2: Story Points</font> `28 min`

> <font color='purple'>**What sequence walks from question to recommendation?**</font>

### <font color='green'>Example: four story points</font>

1. Are we hitting the goal? (KPI tile)
2. Which cities lag? (city bar)
3. Which slot drives delay? (slot averages)
4. What should we do? (memo action bullet)

<p align="center"><img src="images/05_slot_stack_by_city.png" alt="Stacked bars by city and slot for story point three" width="900"></p>

### <font color='green'>Quiz 2</font>

**Question:** A narrative layer needs three parts. Which set is complete?
- A) Headline, context, recommended action
- B) Font, colour, border
- C) SQL, Python, JSON
- D) Pie, map, tree

**Correct Answer:** A

**Explanation:**
- **A)** Correct — story states fact, why it matters, what to do.
- **B)** Wrong — style is not narrative.
- **C)** Wrong — tools are not the story layer.
- **D)** Wrong — chart types alone are not narrative.

---

## <font color='blue'>Topic 3: Insight Lines</font> `30 min`

> <font color='purple'>**How do you write one sentence leadership can repeat?**</font>

### <font color='green'>Example: evening insight</font>

**Observation:** Evening **avg_delivery_min** is **73.2**. **Implication:** Dinner-slot promises miss the **45**-minute rule most often.

```sql
SELECT slot_band, ROUND(AVG(delivery_minutes),1) AS avg_delivery_min
FROM bb_slot_orders
GROUP BY slot_band
ORDER BY avg_delivery_min DESC, slot_band;
```

**Output**

```
+------------------+------------------+------------------+
| slot_band        | avg_delivery_min | order_count      |
+------------------+------------------+------------------+
| Morning          | 58.6             | 44               |
| Afternoon        | 53.0             | 45               |
| Evening          | 73.2             | 31               |
+------------------+------------------+------------------+
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** **AVG** answers typical minutes per order in each slot band.
- **Line 2** Sort puts the slowest slot first for the insight sentence.

### <font color='green'>Quiz 3</font>

**Question:** Which insight sentence pairs observation and business implication?
- A) delivery_minutes is a field
- B) Evening slots average 73.2 minutes, so riders miss dinner promises
- C) Tableau is blue
- D) 120 rows

**Correct Answer:** B

**Explanation:**
- **A)** Wrong — schema fact only.
- **B)** Correct — number plus consequence.
- **C)** Wrong — tool colour is irrelevant.
- **D)** Wrong — row count without implication.

---

## <font color='blue'>Topic 4: Memo and Validation</font> `20 min`

> <font color='purple'>**Does the vegetable total on the dashboard match the source file?**</font>

### <font color='green'>Example: memo skeleton</font>

**Context:** February slot export, five cities. **Insight:** Rate **33.3%**; evening slowest. **Recommendation:** Reassign riders in Hyderabad evenings; recheck in seven days.

```sql
SELECT category_name, SUM(order_value_rupees) AS total_value_rs
FROM bb_slot_orders
GROUP BY category_name
ORDER BY total_value_rs DESC, category_name;
```

**Output**

+----------------+----------------+----------------+
| category_name  | total_value_rs | total_items    |
+----------------+----------------+----------------+
| Vegetables     | 51134          | 293            |
| Fruit          | 45148          | 236            |
| Dairy          | 43389          | 235            |
| Snacks         | 24541          | 283            |
| Grocery        | 15193          | 156            |
+----------------+----------------+----------------+

### <font color='green'>Quiz 4</font>

**Question:** Before publish, how do you validate dashboard totals?
- A) Trust the tallest bar
- B) Compare aggregates to SQLite on the source table
- C) Refresh the browser only
- D) Ask chat to guess

**Correct Answer:** B

**Explanation:**
- **A)** Wrong — visual height can be mis-scaled.
- **B)** Correct — rerun SQL totals on bb_slot_orders.
- **C)** Wrong — refresh does not prove maths.
- **D)** Wrong — chat must not replace arithmetic.

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

The pack now opens with the rate, walks through story points, states implications, and matches SQLite totals. Poll answer: **category total rupees** must match, not bar colour alone.

> <font color='green'>**Therefore,**</font> put the headline first, sequence views, pair facts with implications, write memos in three blocks, and validate totals before publish.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Design a dashboard layout that places the headline metric above supporting detail | KPI band on top |
| Construct a narrative layer for a dashboard with headline, context and recommended action | Text box with three beats |
| Build a sequenced set of views that walks a reader from question to recommendation | Tableau Story points |
| Construct an insight statement pairing an observation with its business implication | Number + consequence |
| Construct an analytical memo using a context, insight and recommendation structure | Three-paragraph memo |
| Validate dashboard totals against the source data before publishing | SQL equals chart totals |
| **Practical value** | Leaders act on checked stories |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
