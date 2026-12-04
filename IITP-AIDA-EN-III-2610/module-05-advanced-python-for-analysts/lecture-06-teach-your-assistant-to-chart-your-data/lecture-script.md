# <font color='#1d4ed8'>Lecture Script: Teach Your Assistant to Chart Your Data</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Prompt template and chart choice | Build a reusable prompt template with named placeholders for the variable inputs<br>Select a chart type for a stated question, justifying by the comparison asked for and each variable's measurement type | 30 |
| 2 | Takeaway titles | Write a chart title that states the takeaway rather than the chart's subject | 28 |
| 3 | Spot overstated claims | Identify a claim in a report that overstates what the data supports | 32 |
| 4 | Validate every claim | Validate every claim or assumption in a written analysis, draft or forecast against its source facts or figures | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 1 maps measurement type to chart; Topic 4 ties claims back to printed Colab output.

---
## <font color='blue'>Scenario</font>

| Input | Seller A `data/seller_a_daily_units.csv` (**120** rows) |
| Tool | **ChatGPT** or **Claude** project with chart instructions |
| Output | One matplotlib figure spec plus defensible slide title |

> <font color="red">**🎯 Instructor Note**</font> Flipkart-style desk is framing only. Verify every chat claim in Colab.

---

## <font color='blue'>Problem Statement</font>

Seller A's slide said "jeans is always worst" while kurta had lower totals on only three days. The chart title read "Units chart" with no takeaway.

> <font color='purple'>**How do placeholders, chart-choice rules, takeaway titles, and fact checks keep assistant charts honest?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Which title is stronger: **Units chart** or **Kurta leads SHOP-A units in this sample**? Options: first, second." Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

Runs in **Google Colab** with **pandas** and **Matplotlib**. Chat tools draft prompts; Colab confirms numbers.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | Prompt template `{placeholders}` | Reuse chart requests |
| 2 | Nominal vs numeric rules | Pick bar, line, or scatter |
| 3 | Takeaway titles | State insight not subject |
| 4 | Cross-check claims | Match prose to `groupby` output |

---
## <font color='blue'>How: Walking Through Chart Prompt Desk</font>

```mermaid
flowchart LR
    A["Topic 1<br>Template"] --> B["Topic 2<br>Chart pick"]
    B --> C["Topic 3<br>Titles"]
    C --> D["Topic 4<br>Validate"]
    D --> E["Closing<br>Ready rows"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Prompt Template and Chart Choice</font> `30 min`

> <font color='purple'>**How do placeholders stop you from retyping column names each week?**</font>

### <font color='green'>Example: measurement types</font>

> <font color='purple'>**What dtypes are category and units?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expected: two dtype lines.

```python
import pandas as pd
df = pd.read_csv("data/seller_a_daily_units.csv")
print(df["category"].dtype, df["units_sold"].dtype)
```

**Output**

```
str int64
```

#### <font color='#c2410c'>Code Explanation</font>

- Nominal category vs numeric units guides chart choice.
- Bar compares categories; line tracks dates.

> <font color='green'>**Result**</font> Template slots hold `chart_type`, `metric`, `group`, `x_col`.

### <font color='green'>Extending it: print filled template</font>

> <font color='purple'>**What string prints for a bar on units by category?**</font>

```python
template = "Chart {chart_type} for {metric} by {group} using column {x_col}."
print(template.format(chart_type="bar", metric="units", group="category", x_col="category"))
```

**Output**

```
Chart bar for units by category using column category.
```

> <font color='green'>**Result**</font> Filled template becomes the user message to chat.

### <font color='purple'>Quiz 1</font>

**Question:** Which chart fits category versus total units?

**Options:**
- A) Bar chart
- B) Line of index
- C) Scatter of one column
- D) Blank slide

**Correct Answer:** A

**Explanation:**
- **A)** Bar compares categories.
- **B)** Line needs ordered x.
- **C)** Scatter needs two numerics.
- **D)** Blank shows nothing.
## <font color='blue'>Topic 2: Takeaway Titles</font> `28 min`

> <font color='purple'>**Why is "Units chart" weaker than naming the leader category?**</font>

### <font color='green'>Example: which category leads</font>

> <font color='purple'>**Which category has the highest total units?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expected: category name.

```python
df = pd.read_csv("data/seller_a_daily_units.csv")
print(df.groupby("category")["units_sold"].sum().idxmax())
```

**Output**

```
kurta
```

#### <font color='#c2410c'>Code Explanation</font>

- `groupby` sum finds the leader for the title.

> <font color='green'>**Result**</font> Title states takeaway: leader category in this sample.

### <font color='purple'>Quiz 2</font>

**Question:** A takeaway title should do what?

**Options:**
- A) State the insight
- B) Hide the metric
- C) List file paths
- D) Remove axis labels

**Correct Answer:** A

**Explanation:**
- **A)** Insight in title.
- **B)** Hiding metric hides meaning.
- **C)** Paths are not insights.
- **D)** Labels stay on chart.
## <font color='blue'>Topic 3: Spot Overstated Claims</font> `32 min`

> <font color='purple'>**Does "always worst" match a few days or every day?**</font>

### <font color='green'>Example: compare claim to counts</font>

If chat writes "jeans is always lowest," run `groupby` totals and daily filters in Colab. One lower day does not prove "always."

### <font color='purple'>Quiz 3</font>

**Question:** "Always" in a slide means what evidence bar?

**Options:**
- A) True for every row in scope
- B) True for one screenshot
- C) True for chat memory
- D) True without data

**Correct Answer:** A

**Explanation:**
- **A)** Needs all rows in scope.
- **B)** One screenshot is weak.
- **C)** Wrong: chat memory is not evidence.
- **D)** Guessing fails.
## <font color='blue'>Topic 4: Validate Every Claim</font> `20 min`

> <font color='purple'>**How do you tie each bullet on the slide to a Colab print?**</font>

### <font color='green'>Example: recompute leader</font>

> <font color='purple'>**Re-run groupby for the closing claim**</font>

```python
df = pd.read_csv("data/seller_a_daily_units.csv")
print(df.groupby("category")["units_sold"].sum().idxmax())
```

**Output**

```
kurta
```

#### <font color='#c2410c'>Code Explanation</font>

- Same cell output must match slide numbers.

> <font color='green'>**Result**</font> Every claim traces to a cell output.

### <font color='purple'>Quiz 4</font>

**Question:** Before sharing a chart prompt result, you should?

**Options:**
- A) Match numbers to Colab output
- B) Trust chat without numbers
- C) Skip axis labels
- D) Delete the CSV

**Correct Answer:** A

**Explanation:**
- **A)** Colab confirms facts.
- **B)** Chat can hallucinate.
- **C)** Labels stay.
- **D)** CSV is source data.
## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Do templates, chart rules, takeaway titles, and Colab checks stop overstated SHOP-A slides?**</font>

Template filled with columns; bar chosen for category totals; title names leader; claims checked against groupby.

> <font color="red">**🎯 Instructor Note**</font> Poll answer: second title with the leader category.

```python
df = pd.read_csv("data/seller_a_daily_units.csv")
print(df.groupby("category")["units_sold"].sum().idxmax())
```

**Output**

```
kurta
```

#### <font color='#c2410c'>Code Explanation</font>

- idxmax on groupby sum supports the slide title.

### <font color='green'>Outcome</font>

| Claim | Risk | Check |
|:--|:--|:--|
| Always worst | Overstates | Filter all days |
| Units chart | Vague | Add takeaway |

> <font color='green'>**Therefore,**</font> Use placeholders, justify chart types, write takeaway titles, flag "always" claims, and validate against Colab prints.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Build a reusable prompt template with named placeholders for the variable inputs | Template with named placeholders. |
| Select a chart type for a stated question, justifying by the comparison asked for and each variable's measurement type | Bar for category vs metric; line for dates. |
| Write a chart title that states the takeaway rather than the chart's subject | Title states insight not subject. |
| Identify a claim in a report that overstates what the data supports | Flag absolutes like always. |
| Validate every claim or assumption in a written analysis, draft or forecast against its source facts or figures | Re-run groupby to validate bullets. |
| **Practical value** | Assistants chart faster when every slide number traces to a cell. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
