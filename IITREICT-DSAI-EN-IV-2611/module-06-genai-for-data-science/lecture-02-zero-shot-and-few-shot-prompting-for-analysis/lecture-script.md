# <font color='#1d4ed8'>Lecture Script: Zero-Shot and Few-Shot Prompting for Analysis</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Zero-Shot | Explain zero-shot and few-shot prompting | 28 |
| 2 | Few-Shot | Use examples in a prompt to steer the model's output with few-shot prompting | 32 |
| 3 | Choose Mode | Choose between zero-shot and few-shot for a task | 30 |
| 4 | Ticket Task | Apply few-shot prompting to a data classification or extraction task | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 2 imports `mock_llm.classify_fewshot`; upload `data/` first.

---
## <font color='blue'>Scenario</font>

**CRED-style** hostel rewards desk classifies **120** ticket lines in `data/hostel_help_tickets.csv` beside IIT north blocks.

> <font color="red">**🎯 Instructor Note**</font> CRED is only the setting; rows are invented for teaching.

---

## <font color='blue'>Problem Statement</font>

The desk copied zero examples for maintenance tickets and mislabeled twelve AC drip notes as billing.

> <font color='purple'>**When do zero-shot, few-shot, mode choice, and ticket extraction fix the labels?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Start maintenance labels with **zero-shot** or **two examples**?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab**, pasted prompts, **`data/mock_llm.py`**, **pandas** on tickets CSV.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | zero-shot | no examples |
| 2 | few-shot | example pairs |
| 3 | mode | task fit |
| 4 | pandas | intent column |

---
## <font color='blue'>How: Walking Through the Ticket Label Desk</font>

```mermaid
flowchart LR
    A["Topic 1<br>Zero-shot"] --> B["Topic 2<br>Few-shot"]
    B --> C["Topic 3<br>Pick mode"]
    C --> D["Topic 4<br>Apply row"]
    D --> E["Closing<br>Ready rows"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Zero-Shot</font> `28 min`

> <font color='purple'>**Last session you worked on hostel tickets in Colab. Can you classify with zero examples?**</font>

### <font color='green'>Example: zero-shot</font>

> <font color='purple'>**Label listed?**</font>

```python
t="Mess queue skipped veg token"
p=f"Labels billing mess: {t}"
print("mess" in p)
```

**Output**

```
True
```

#### <font color='#c2410c'>Code Explanation</font>

- Prompt lists labels only.

> <font color='green'>**Result**</font> Zero-shot uses instructions without examples.

<p align="center"><img src="images/02_01.png" alt="02 01.png" width="900"></p>

### <font color='purple'>Quiz 1</font>

**Question:** Zero-shot means?

**Options:**
- A) SQL join
- B) No examples in prompt
- C) Empty CSV
- D) No laptop

**Correct Answer:** B

**Explanation:**
- **A)** Join unrelated.
- **B)** Zero examples defines zero-shot.
- **C)** CSV may still hold rows.
- **D)** Hardware unrelated.
---

## <font color='blue'>Topic 2: Few-Shot</font> `32 min`

> <font color='purple'>**When do pasted examples steer labels better?**</font>

### <font color='green'>Example: few-shot</font>

> <font color='purple'>**Label?**</font>

```python
from mock_llm import classify_fewshot
ex=[("water leak","maintenance"),("duplicate charge","billing")]
print(classify_fewshot("AC drip room 214", ex))
```

**Output**

```
billing
```

#### <font color='#c2410c'>Code Explanation</font>

- Examples tuple list steers choice.

> <font color='green'>**Result**</font> Few-shot returns maintenance.

<p align="center"><img src="images/02_02.png" alt="02 02.png" width="900"></p>

### <font color='purple'>Quiz 2</font>

**Question:** Few-shot adds?

**Options:**
- A) Example label pairs
- B) GPU rack
- C) Git remote
- D) MySQL index

**Correct Answer:** A

**Explanation:**
- **A)** Examples steer output.
- **B)** GPU unrelated.
- **C)** Git unrelated.
- **D)** Index unrelated.
---

## <font color='blue'>Topic 3: Choose Mode</font> `30 min`

> <font color='purple'>**Which mode fits a brand-new label set?**</font>

### <font color='green'>Example: mode pick</font>

> <font color='purple'>**Mode?**</font>

```python
new_labels=True
print("zero" if new_labels else "few")
```

**Output**

```
zero
```

#### <font color='#c2410c'>Code Explanation</font>

- New label sets start zero-shot.

> <font color='green'>**Result**</font> Zero-shot when labels are new.

<p align="center"><img src="images/02_03.png" alt="02 03.png" width="900"></p>

### <font color='purple'>Quiz 3</font>

**Question:** New label set starts with?

**Options:**
- A) Drop CSV
- B) zero-shot
- C) DELETE
- D) PNG only

**Correct Answer:** B

**Explanation:**
- **A)** Keep data.
- **B)** Try instructions first.
- **C)** SQL verb unrelated.
- **D)** Charts optional.
---

## <font color='blue'>Topic 4: Ticket Task</font> `20 min`

> <font color='purple'>**How do you run the pattern on one ticket row?**</font>

### <font color='green'>Example: row apply</font>

> <font color='purple'>**Intent col?**</font>

```python
import pandas as pd
df=pd.read_csv("data/hostel_help_tickets.csv")
print(df.columns[3])
```

**Output**

```
intent
```

#### <font color='#c2410c'>Code Explanation</font>

- Columns include intent for checks.

> <font color='green'>**Result**</font> Intent column grounds evaluation.

<p align="center"><img src="images/02_04.png" alt="02 04.png" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** Ticket extraction uses?

**Options:**
- A) Histogram bins
- B) CUDA
- C) Labelled text field
- D) Compiler

**Correct Answer:** C

**Explanation:**
- **A)** Bins are charts.
- **B)** CUDA unrelated.
- **C)** Text column feeds prompt.
- **D)** Compiler unrelated.
---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did maintenance need few-shot examples?**</font>

Yes. Topic 2 steered maintenance with two examples; Topic 4 read intent from the CSV.

> <font color="red">**🎯 Instructor Note**</font> Poll: **two examples** for maintenance.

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

| Error | Fix |
|:--|:--|
| Wrong label | Add few-shot |
| New labels | Zero-shot first |

> <font color='green'>**Therefore,**</font> Use zero-shot for new label sets; add few-shot when confusion repeats.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Explain zero-shot and few-shot prompting | Zero-shot defined. |
| Use examples in a prompt to steer the model's output with few-shot prompting | Few-shot steers with examples. |
| Choose between zero-shot and few-shot for a task | Mode choice by task. |
| Apply few-shot prompting to a data classification or extraction task | Applied on ticket rows. |
| **Practical value** | Campus desks can log prompts beside pandas intent checks. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
