# <font color='#1d4ed8'>Lecture Script: Programmatic AI II: Inputs, Outputs, and Structured Responses</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Structured Input | Send structured inputs to an LLM and request structured outputs | 28 |
| 2 | JSON Output | Parse a model response such as JSON for use in code | 32 |
| 3 | Handle Errors | Handle errors and unreliable responses | 30 |
| 4 | Loop Rows | Loop an LLM call over the rows of a dataset | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 4 previews iterating ticket_id; full loop stays small for teaching.

---
## <font color='blue'>Scenario</font>

**BharatPe-style** campus merchant desk parses JSON labels from **mock_llm** across IIT hostel tickets.

> <font color="red">**🎯 Instructor Note**</font> BharatPe is framing only; mock replaces live billing API.

---

## <font color='blue'>Problem Statement</font>

A notebook parsed free text with regex and dropped half the rows when the model added a friendly prefix.

> <font color='purple'>**How do structured inputs, JSON outputs, error branches, and row loops keep parsing reliable?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Parse with **json.loads** or **regex on prose**?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab**, **`mock_llm.chat`**, **json.loads**, **pandas** row iteration.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | dict input | fields |
| 2 | JSON | parse |
| 3 | errors | branch |
| 4 | loop | ticket_id |

---
## <font color='blue'>How: Walking Through the Structured Parse Desk</font>

```mermaid
flowchart LR
    A["Topic 1<br>Input"] --> B["Topic 2<br>JSON"]
    B --> C["Topic 3<br>Errors"]
    C --> D["Topic 4<br>Loop"]
    D --> E["Closing<br>Ready rows"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Structured Input</font> `28 min`

> <font color='purple'>**You called complete() on one string. How do you send row fields?**</font>

### <font color='green'>Example: input dict</font>

> <font color='purple'>**Keys?**</font>

```python
row={"ticket_id":"H0001","text":"AC drip"}
print(sorted(row.keys()))
```

**Output**

```
['text', 'ticket_id']
```

#### <font color='#c2410c'>Code Explanation</font>

- Dict holds structured input.

> <font color='green'>**Result**</font> Structured input before API.

<p align="center"><img src="images/05_01.png" alt="05 01.png" width="900"></p>

### <font color='purple'>Quiz 1</font>

**Question:** Structured input uses?

**Options:**
- A) Dict rows
- B) Only PNG
- C) Only hue
- D) SQL only

**Correct Answer:** A

**Explanation:**
- **A)** Dict rows carry fields.
- **B)** PNG unrelated.
- **C)** Hue unrelated.
- **D)** SQL separate.
---

## <font color='blue'>Topic 2: JSON Output</font> `32 min`

> <font color='purple'>**What if the model wraps JSON with prose?**</font>

### <font color='green'>Example: json parse</font>

> <font color='purple'>**Intent?**</font>

```python
import os,json
os.environ["LLM_KEY"]="hostel-genai-demo-2611"
from mock_llm import chat
t=chat("g",[{"role":"user","content":"return json only block"}],0)["text"]
print(json.loads(t)["block"])
```

**Output**

```
BLOCK-A
```

#### <font color='#c2410c'>Code Explanation</font>

- json.loads on model text.

> <font color='green'>**Result**</font> JSON block field parsed.

<p align="center"><img src="images/05_02.png" alt="05 02.png" width="900"></p>

### <font color='purple'>Quiz 2</font>

**Question:** json.loads expects?

**Options:**
- A) Valid JSON string
- B) Binary image
- C) SQL cursor
- D) GPU temp

**Correct Answer:** A

**Explanation:**
- **A)** String must be JSON.
- **B)** Image wrong type.
- **C)** Cursor wrong.
- **D)** Temp hardware.
---

## <font color='blue'>Topic 3: Handle Errors</font> `30 min`

> <font color='purple'>**What if the key fails mid-loop?**</font>

### <font color='green'>Example: error path</font>

> <font color='purple'>**Error?**</font>

```python
import os
os.environ["LLM_KEY"]="bad"
from mock_llm import chat
print("error" in chat("g",[{"role":"user","content":"hi"}],0))
```

**Output**

```
True
```

#### <font color='#c2410c'>Code Explanation</font>

- Bad key sets error flag.

> <font color='green'>**Result**</font> Errors detected before parse.

<p align="center"><img src="images/05_03.png" alt="05 03.png" width="900"></p>

### <font color='purple'>Quiz 3</font>

**Question:** On bad key you should?

**Options:**
- A) Ignore
- B) Stop and log error
- C) Delete CSV
- D) Hide test

**Correct Answer:** B

**Explanation:**
- **A)** Silent fail hides bugs.
- **B)** Log and branch.
- **C)** CSV stays.
- **D)** Tests required.
---

## <font color='blue'>Topic 4: Loop Rows</font> `20 min`

> <font color='purple'>**How do you walk all 120 ticket rows safely?**</font>

### <font color='green'>Example: loop head</font>

> <font color='purple'>**First id?**</font>

```python
import pandas as pd
df=pd.read_csv("data/hostel_help_tickets.csv")
print(df["ticket_id"].iloc[0])
```

**Output**

```
H0001
```

#### <font color='#c2410c'>Code Explanation</font>

- Loop will walk ticket_id column.

> <font color='green'>**Result**</font> Row loop anchors on ticket_id.

<p align="center"><img src="images/05_04.png" alt="05 04.png" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** Loop over dataset uses?

**Options:**
- A) Row iterator
- B) Only pie chart
- C) Only alias
- D) Only index SQL

**Correct Answer:** A

**Explanation:**
- **A)** Walk rows with pandas.
- **B)** Chart optional.
- **C)** Alias SQL-only.
- **D)** Index optional.
---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did regex need replacing with JSON parse?**</font>

Yes. Topic 2 used json.loads; Topic 3 branched on error flag before parsing.

> <font color="red">**🎯 Instructor Note**</font> Poll: **json.loads**.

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

| Bug | Fix |
|:--|:--|
| Prose wrap | JSON-only prompt |

> <font color='green'>**Therefore,**</font> Send dict inputs, demand JSON, catch errors, loop rows with pandas.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Send structured inputs to an LLM and request structured outputs | Structured inputs sent. |
| Parse a model response such as JSON for use in code | JSON parsed. |
| Handle errors and unreliable responses | Errors handled. |
| Loop an LLM call over the rows of a dataset | Loop over rows planned. |
| **Practical value** | Merchant desks batch-label tickets without hand-copy from chat. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
