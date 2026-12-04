# <font color='#1d4ed8'>Lecture Script: Unstructured Data to Insights</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Summarise Docs | Extract themes and summaries from documents such as PDFs, policies, and support tickets | 28 |
| 2 | Structured Outputs | Turn a document set into structured, analysable outputs | 30 |
| 3 | Knowledge QA | Combine retrieval and generation to answer questions over a knowledge base | 32 |
| 4 | Report Caveats | Report insights from unstructured data with appropriate caveats | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 2 groupby summary; Topic 4 caveat language is mandatory on slides.

---
## <font color='blue'>Scenario</font>

**BigBasket-style** campus support review turns IIT tickets plus policies into warden slides.

> <font color="red">**🎯 Instructor Note**</font> BigBasket is framing only; text is invented.

---

## <font color='blue'>Problem Statement</font>

A glowing summary hid that half the themes came from only six repeated templates.

> <font color='purple'>**How do summaries, structured tables, knowledge QA, and caveats turn unstructured hostel text into honest insights?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Ship slide **with caveat** or **without**?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**pandas** summaries, **mock_llm** QA hooks, policies JSONL plus tickets CSV.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | summarise | themes |
| 2 | structure | groupby |
| 3 | QA | two sources |
| 4 | caveat | verify |

---
## <font color='blue'>How: Walking Through the Insight Slide Desk</font>

```mermaid
flowchart LR
    A["Topic 1<br>Summarise"] --> B["Topic 2<br>Structure"]
    B --> C["Topic 3<br>QA"]
    C --> D["Topic 4<br>Caveats"]
    D --> E["Closing<br>Ready rows"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Summarise Docs</font> `28 min`

> <font color='purple'>**Policies and tickets are messy text. How do you summarise for the warden slide?**</font>

### <font color='green'>Example: themes</font>

> <font color='purple'>**Unique intents?**</font>

```python
import pandas as pd
df=pd.read_csv("data/hostel_help_tickets.csv")
print(df["intent"].nunique())
```

**Output**

```
5
```

#### <font color='#c2410c'>Code Explanation</font>

- nunique counts intent themes.

> <font color='green'>**Result**</font> Theme count from unstructured tickets.

<p align="center"><img src="images/10_01.png" alt="10 01.png" width="900"></p>

### <font color='purple'>Quiz 1</font>

**Question:** Unstructured includes?

**Options:**
- A) Ticket text
- B) Only int dtype
- C) Only GPU
- D) Only git

**Correct Answer:** A

**Explanation:**
- **A)** Free text tickets.
- **B)** dtype is structured.
- **C)** GPU hardware.
- **D)** Git version.
---

## <font color='blue'>Topic 2: Structured Outputs</font> `30 min`

> <font color='purple'>**What table shape exports to pandas?**</font>

### <font color='green'>Example: table out</font>

> <font color='purple'>**Rows?**</font>

```python
import pandas as pd
df=pd.read_csv("data/hostel_help_tickets.csv")
out=df.groupby("intent").size().reset_index(name="n")
print(len(out))
```

**Output**

```
5
```

#### <font color='#c2410c'>Code Explanation</font>

- groupby builds summary table.

> <font color='green'>**Result**</font> Structured summary for charts.

<p align="center"><img src="images/10_02.png" alt="10 02.png" width="900"></p>

### <font color='purple'>Quiz 2</font>

**Question:** Structured output helps?

**Options:**
- A) pandas charts
- B) Fan speed
- C) Kernel color
- D) SQL only

**Correct Answer:** A

**Explanation:**
- **A)** Tables feed charts.
- **B)** Fan hardware.
- **C)** Kernel meta.
- **D)** SQL optional.
---

## <font color='blue'>Topic 3: Knowledge QA</font> `32 min`

> <font color='purple'>**How do you answer ad-hoc questions over both files?**</font>

### <font color='green'>Example: qa hook</font>

> <font color='purple'>**Combine?**</font>

```python
sources=["policies","tickets"]
print(len(sources))
```

**Output**

```
2
```

#### <font color='#c2410c'>Code Explanation</font>

- Two corpora feed knowledge QA.

> <font color='green'>**Result**</font> Retrieval can union policies and tickets.

<p align="center"><img src="images/10_03.png" alt="10 03.png" width="900"></p>

### <font color='purple'>Quiz 3</font>

**Question:** Knowledge QA needs?

**Options:**
- A) Retrieval plus generation
- B) Only PNG
- C) Only alias
- D) Only loss

**Correct Answer:** A

**Explanation:**
- **A)** RAG pattern.
- **B)** PNG optional.
- **C)** Alias SQL.
- **D)** Loss training.
---

## <font color='blue'>Topic 4: Report Caveats</font> `20 min`

> <font color='purple'>**What caveat belongs on the insight slide?**</font>

### <font color='green'>Example: caveat</font>

> <font color='purple'>**Label?**</font>

```python
caveat="Draft summary; verify counts in notebook"
print(caveat.split()[0])
```

**Output**

```
Draft
```

#### <font color='#c2410c'>Code Explanation</font>

- Caveat line starts with Draft.

> <font color='green'>**Result**</font> Slide carries verification caveat.

<p align="center"><img src="images/10_04.png" alt="10 04.png" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** Insight slide needs?

**Options:**
- A) Verification caveat
- B) Secret key
- C) Full CSV dump
- D) Hidden code

**Correct Answer:** A

**Explanation:**
- **A)** Caveat builds trust.
- **B)** Never publish keys.
- **C)** Dump too large.
- **D)** Code hidden unhelpful.
---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did the slide need caveat and structured counts?**</font>

Yes. Topic 2 built intent table; Topic 4 added verification caveat.

> <font color="red">**🎯 Instructor Note**</font> Poll: **with caveat**.

```python
print("desk_ready", True)
```

**Output**

```
desk_ready True
```

#### <font color='#c2410c'>Code Explanation</font>

- Closing cell confirms desk readiness.

### <font color='green'>Outcome</font>

| Risk | Mitigation |
|:--|:--|
| Overclaim | Caveat + counts |

> <font color='green'>**Therefore,**</font> Summarise text, export structured tables, ground QA, caveat every insight.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Extract themes and summaries from documents such as PDFs, policies, and support tickets | Themes extracted. |
| Turn a document set into structured, analysable outputs | Structured outputs built. |
| Combine retrieval and generation to answer questions over a knowledge base | Knowledge QA described. |
| Report insights from unstructured data with appropriate caveats | Caveats reported. |
| **Practical value** | Warden slides stay honest while using GenAI drafts. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
