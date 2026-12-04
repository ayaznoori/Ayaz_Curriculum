# <font color='#1d4ed8'>Lecture Script: Meet the LLM: What It Is and How to Prompt It</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | LLM in One Picture | Explain what a large language model is and does, at a high level | 28 |
| 2 | Chat for Analysis | Use an LLM such as ChatGPT or Claude through a chat interface for an analytical task | 30 |
| 3 | First Prompt Shape | Write a clear, specific first prompt | 32 |
| 4 | Good vs Risky for Data | Recognise what LLMs are good and bad at for data work | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 2 uploads `data/hostel_help_tickets.csv`; Topic 4 counts billing rows in pandas.

---
## <font color='blue'>Scenario</font>

| Desk | IIT **north hostel** tickets with **PhonePe-style** wallet squad |
| Rows | **120** in `data/hostel_help_tickets.csv` |
| Tool | **ChatGPT** or **Claude** chat plus **Google Colab** |

> <font color="red">**🎯 Instructor Note**</font> PhonePe is only the setting; tickets are invented for teaching.

---

## <font color='blue'>Problem Statement</font>

Intern Isha asked chat how many duplicate UPI mess charges hit BLOCK-A without pasting data. The warden acted on a guess eleven tickets away from pandas.

> <font color='purple'>**How do you place an LLM, use chat, write a first prompt, and keep exact counts in the notebook?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Duplicate counts from **chat**, **pandas**, or **both in one cell**?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab**, **ChatGPT** / **Claude** chat, **pandas** on `data/hostel_help_tickets.csv`.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | labels | AI ML GenAI |
| 2 | chat | language |
| 3 | prompt | task data format |
| 4 | pandas | exact counts |

---
## <font color='blue'>How: Walking Through the Hostel Help Desk</font>

```mermaid
flowchart LR
    A["Topic 1<br>LLM layer"] --> B["Topic 2<br>Chat task"]
    B --> C["Topic 3<br>Prompt shape"]
    C --> D["Topic 4<br>Data limits"]
    D --> E["Closing<br>Ready rows"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: LLM in One Picture</font> `28 min`

> <font color='purple'>**You framed **late_flag** and metrics in ML. Language models draft text; they do not replace honest splits.**</font>

### <font color='green'>Example: layer index</font>

> <font color='purple'>**What prints?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect genai.

```python
stack=["ai","ml","genai"]
print(stack[-1])
```

**Output**

```
genai
```

#### <font color='#c2410c'>Code Explanation</font>

- Last list item is generative slice.

> <font color='green'>**Result**</font> GenAI label prints.

<p align="center"><img src="images/01_genai_stack_bar.png" alt="01 genai stack bar.png" width="900"></p>

### <font color='purple'>Quiz 1</font>

**Question:** Chat page drafts replies. Precise label?

**Options:**
- A) SQL only
- B) Generative AI
- C) GPU driver
- D) Git commit

**Correct Answer:** B

**Explanation:**
- **A)** SQL queries tables.
- **B)** Language generation fits chat drafting.
- **C)** Hardware unrelated.
- **D)** Version control unrelated.
---

## <font color='blue'>Topic 2: Chat for Analysis</font> `30 min`

> <font color='purple'>**Which interface needs no API key in the notebook today?**</font>

### <font color='green'>Example: row count</font>

> <font color='purple'>**How many rows?**</font>

```python
import pandas as pd
print(len(pd.read_csv("data/hostel_help_tickets.csv")))
```

**Output**

```
120
```

#### <font color='#c2410c'>Code Explanation</font>

- read_csv loads tickets.

> <font color='green'>**Result**</font> 120 invented rows back the desk.

<p align="center"><img src="images/02_ticket_rows.png" alt="02 ticket rows.png" width="900"></p>

### <font color='purple'>Quiz 2</font>

**Question:** Chat helps first with?

**Options:**
- A) Train forests
- B) Replace DB
- C) Draft or summarise text
- D) Compile CUDA

**Correct Answer:** C

**Explanation:**
- **A)** ML training is separate.
- **B)** Database stays source of truth.
- **C)** Language tasks fit chat.
- **D)** CUDA unrelated.
---

## <font color='blue'>Topic 3: First Prompt Shape</font> `32 min`

> <font color='purple'>**What three parts belong in the first prompt to the warden bot?**</font>

### <font color='green'>Example: prompt parts</font>

> <font color='purple'>**Keys?**</font>

```python
p={"task":"label","data":"ticket","format":"one line"}
print(len(p))
```

**Output**

```
3
```

#### <font color='#c2410c'>Code Explanation</font>

- Dict holds three parts.

> <font color='green'>**Result**</font> Three named parts before enter.

<p align="center"><img src="images/03_prompt_parts.png" alt="03 prompt parts.png" width="900"></p>

### <font color='purple'>Quiz 3</font>

**Question:** Clearest prompt?

**Options:**
- A) fix
- B) sql
- C) 42
- D) Classify ticket; labels billing/mess; data: …

**Correct Answer:** D

**Explanation:**
- **A)** Too vague.
- **B)** Wrong tool.
- **C)** Not a prompt.
- **D)** Names task, labels, and data.
---

## <font color='blue'>Topic 4: Good vs Risky for Data</font> `20 min`

> <font color='purple'>**When must the desk still trust pandas on the CSV?**</font>

### <font color='green'>Example: billing count</font>

> <font color='purple'>**How many billing?**</font>

```python
import pandas as pd
df=pd.read_csv("data/hostel_help_tickets.csv")
print(int((df["intent"]=="billing").sum()))
```

**Output**

```
29
```

#### <font color='#c2410c'>Code Explanation</font>

- Boolean mask on intent.

> <font color='green'>**Result**</font> Exact count from CSV, not chat.

<p align="center"><img src="images/04_chat_vs_code.png" alt="04 chat vs code.png" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** Weakest for exact CSV counts?

**Options:**
- A) Chat guess
- B) Summary
- C) Tone edit
- D) Column name idea

**Correct Answer:** A

**Explanation:**
- **A)** Counts need deterministic code.
- **B)** Summaries are fine in chat.
- **C)** Tone edits are fine.
- **D)** Naming suggestions are drafts only.
---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did Isha need chat and pandas roles separated?**</font>

Yes. Topics 1–3 used chat for language; Topic 4 counted billing rows in pandas.

> <font color="red">**🎯 Instructor Note**</font> Poll: **pandas** for counts; chat for language only.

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

| Risk | Fix |
|:--|:--|
| Guessed counts | Paste data or use CSV |
| Vague prompt | Task + data + format |

> <font color='green'>**Therefore,**</font> Isha should draft in chat, compute in pandas, and paste ticket text with explicit labels.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Explain what a large language model is and does, at a high level | LLM as generative language. |
| Use an LLM such as ChatGPT or Claude through a chat interface for an analytical task | Chat UI for analytical language. |
| Write a clear, specific first prompt | Clear first prompt. |
| Recognise what LLMs are good and bad at for data work | Limits for numeric truth. |
| **Practical value** | Hostel desks pair chat drafts with notebook math on the same CSV. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
