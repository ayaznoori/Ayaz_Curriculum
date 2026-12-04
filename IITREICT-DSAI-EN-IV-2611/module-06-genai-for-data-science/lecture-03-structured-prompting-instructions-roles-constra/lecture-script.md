# <font color='#1d4ed8'>Lecture Script: Structured Prompting: Instructions, Roles, Constraints, Iteration</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Instructions and role | Structure a prompt with explicit instructions, a role, and constraints<br>Iterate a prompt to improve the result | 30 |
| 2 | Output format | Control the output format for downstream use | 28 |
| 3 | Edge cases | Test a prompt on edge cases such as empty, very long, or unexpected inputs | 32 |
| 4 | Reusable template | Build a reusable prompt for a recurring analytical task | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 3 runs empty and long ticket strings from the CSV.

---
## <font color='blue'>Scenario</font>

**Urban Company-style** maintenance coordinators route IIT hostel tickets using reusable prompt templates.

> <font color="red">**🎯 Instructor Note**</font> Urban Company is framing only; tickets are invented.

---

## <font color='blue'>Problem Statement</font>

A free-form prompt returned paragraphs the pandas job could not parse, stalling BLOCK-C escalations.

> <font color='purple'>**How do role, format, edge tests, and templates make prompts reusable?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Downstream parser prefers **JSON** or **free prose**?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**ChatGPT** or **Claude** for iteration; **Google Colab** stores templates; **pandas** validates outputs.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | role | persona |
| 2 | format | JSON |
| 3 | edge | empty long |
| 4 | template | placeholders |

---
## <font color='blue'>How: Walking Through the Maintenance Prompt Desk</font>

```mermaid
flowchart LR
    A["Topic 1<br>Role"] --> B["Topic 2<br>Format"]
    B --> C["Topic 3<br>Edge test"]
    C --> D["Topic 4<br>Template"]
    D --> E["Closing<br>Ready rows"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Role and Rules</font> `30 min`

> <font color='purple'>**Few-shot helped labels. Who speaks in the prompt—the model or the warden?**</font>

### <font color='green'>Example: role line</font>

> <font color='purple'>**Role prints?**</font>

```python
role="You are IIT north hostel analyst"
print(role.split()[0])
```

**Output**

```
You
```

#### <font color='#c2410c'>Code Explanation</font>

- Role string sets persona.

> <font color='green'>**Result**</font> Role anchors tone.

<p align="center"><img src="images/03_01.png" alt="03 01.png" width="900"></p>

### <font color='purple'>Quiz 1</font>

**Question:** Role line sets?

**Options:**
- A) GPU
- B) Persona
- C) Git
- D) Bin width

**Correct Answer:** B

**Explanation:**
- **A)** Hardware unrelated.
- **B)** Persona guides style.
- **C)** Git unrelated.
- **D)** Bins are charts.
---

## <font color='blue'>Topic 2: Format Control</font> `28 min`

> <font color='purple'>**What format can pandas read without regex scrubbing?**</font>

### <font color='green'>Example: format</font>

> <font color='purple'>**Keys?**</font>

```python
fmt="Return JSON with keys intent, block"
print("JSON" in fmt)
```

**Output**

```
True
```

#### <font color='#c2410c'>Code Explanation</font>

- Format names machine shape.

> <font color='green'>**Result**</font> JSON named for downstream parse.

<p align="center"><img src="images/03_02.png" alt="03 02.png" width="900"></p>

### <font color='purple'>Quiz 2</font>

**Question:** JSON format helps?

**Options:**
- A) Parser
- B) Fan speed
- C) JOIN
- D) Epoch

**Correct Answer:** A

**Explanation:**
- **A)** Downstream parser reads JSON.
- **B)** Fan unrelated.
- **C)** SQL join unrelated.
- **D)** Epoch is training.
---

## <font color='blue'>Topic 3: Edge Cases</font> `32 min`

> <font color='purple'>**What happens on an empty ticket string?**</font>

### <font color='green'>Example: empty edge</font>

> <font color='purple'>**Length?**</font>

```python
ticket=""
print(len(ticket))
```

**Output**

```
0
```

#### <font color='#c2410c'>Code Explanation</font>

- Empty string length zero.

> <font color='green'>**Result**</font> Edge case tests blank ticket.

<p align="center"><img src="images/03_03.png" alt="03 03.png" width="900"></p>

### <font color='purple'>Quiz 3</font>

**Question:** Empty ticket should?

**Options:**
- A) Crash kernel
- B) Return explicit error
- C) Delete CSV
- D) Skip tests

**Correct Answer:** B

**Explanation:**
- **A)** Kernel should survive.
- **B)** Explicit error is professional.
- **C)** CSV stays.
- **D)** Tests matter.
---

## <font color='blue'>Topic 4: Reusable Template</font> `20 min`

> <font color='purple'>**How do you save the winning prompt for Monday?**</font>

### <font color='green'>Example: template</font>

> <font color='purple'>**Slots?**</font>

```python
tpl="ROLE:<<R>> DATA:<<T>>"
print(tpl.count("<<"))
```

**Output**

```
2
```

#### <font color='#c2410c'>Code Explanation</font>

- Placeholders count slots.

> <font color='green'>**Result**</font> Reusable template with two slots.

<p align="center"><img src="images/03_04.png" alt="03 04.png" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** Template uses?

**Options:**
- A) Placeholders
- B) Only emojis
- C) Only hue
- D) Random seed

**Correct Answer:** A

**Explanation:**
- **A)** Slots reuse prompt.
- **B)** Emojis banned in scripts.
- **C)** Hue is chart.
- **D)** Seed is ML.
---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did BLOCK-C need format and template?**</font>

Yes. Topics 2–4 set JSON format, tested empty text, and saved placeholder template.

> <font color="red">**🎯 Instructor Note**</font> Poll: **JSON** for parser.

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

| Gap | Fix |
|:--|:--|
| Prose | JSON format |
| Blank | Edge test |

> <font color='green'>**Therefore,**</font> Iterate role, constrain format, test edges, then save a template.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Structure a prompt with explicit instructions, a role, and constraints | Instructions, role, constraints structured. |
| Iterate a prompt to improve the result | Iteration improves prompt. |
| Control the output format for downstream use | Output format controlled. |
| Test a prompt on edge cases such as empty, very long, or unexpected inputs | Edge cases tested. |
| Build a reusable prompt for a recurring analytical task | Reusable template saved. |
| **Practical value** | Maintenance desks ship one template file per recurring ticket type. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
