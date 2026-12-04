# <font color='#1d4ed8'>Lecture Script: Evaluation I</font>

---

## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Python and Colab mechanics | Run a short Python cell that passes the hidden test | 30 |
| 2 | SQL on one schema | Return correct rows from a single-table SQL filter | 30 |
| 3 | Join or subquery item | Answer a join question without fan-out double counting | 30 |
| 4 | Short interpretation | Explain a provided output without adding new code | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: keep timers visible; stretch tasks are optional if the room is behind.
> Post links in chat after each topic so absent learners can catch up.

---

## <font color='blue'>Scenario</font>

| Stakeholder | Pressure this session |
|:--|:--|
| assessment hall | Module 1 skills check |
| Mentor | Clear timers and rubric columns |
| Learners | One written artefact per topic |



> <font color="red">**🎯 Instructor Note**</font> Data and company names are invented for teaching; do not claim live production numbers.

---

## <font color='blue'>Problem Statement</font>

Some learners mixed SQL clause order with pandas steps. The rubric asks for working cells, not polished slides.

> <font color='purple'>**What four checkpoints show Python, SQL, and chart literacy under time pressure?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Open book or closed? Reveal: **closed** for coding items unless the sheet says otherwise." Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

Whiteboard or slide, chat, timers, and the rubric table below. No new libraries today.

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | Chat and timer | Everyone posts one artefact |
| 2 | Sample solution | Compare to rubric |
| 3 | Pair discussion | Name an owner per blocker |
| 4 | Demo slot | Five-minute share if time allows |

---

## <font color='blue'>How: Walking Through Module 1 Skills Check</font>

```mermaid
flowchart LR
    A["Topic 1<br>Python and Colab mechanics"] --> B["Topic 2<br>SQL on one schema"]
    B --> C["Topic 3<br>Join or subquery item"]
    C --> D["Topic 4<br>Short interpretation"]
    D --> E["Closing<br>Ready artefacts"]
    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Python and Colab mechanics</font> `30 min`

> <font color='purple'>**Variables, loops, functions on a tiny list task?**</font>

### <font color='green'>Example: mentor moves</font>

> <font color='purple'>**What do learners do in the first five minutes?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Learners write answers in chat; you cold-call one pair per row.

| Step | Mentor action | Learner output |
|:--|:--|:--|
| 1 | State the timer | One sentence in chat |
| 2 | Show a sample answer | Compare to rubric column |
| 3 | Fix one common mistake | Re-run or rewrite one line |

> <font color='green'>**Result**</font> Every pair leaves with run a short python cell that passes the hidden test.

### <font color='green'>Extending it: stretch task</font>

> <font color='purple'>**What changes if you halve the time?**</font>

> <font color='green'>**Result**</font> Shorter timers force smaller, testable goals.

### <font color='purple'>Quiz 1</font>

**Question:** What is the main goal of Topic 1?

**Options:**
- A) Python and Colab mechanics
- B) Skip the rubric
- C) Memorise syntax only
- D) Change the dataset grain mid-session

**Correct Answer:** B

**Explanation:**
- **A)** Topic 1 focuses on python and colab mechanics.
- **B)** Rubrics stay visible.
- **C)** Syntax alone fails project desks.
- **D)** Grain stays fixed for the hour.

## <font color='blue'>Topic 2: SQL on one schema</font> `30 min`

> <font color='purple'>**SELECT, WHERE, GROUP BY on provided tables?**</font>

### <font color='green'>Example: mentor moves</font>

> <font color='purple'>**What do learners do in the first five minutes?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Learners write answers in chat; you cold-call one pair per row.

| Step | Mentor action | Learner output |
|:--|:--|:--|
| 1 | State the timer | One sentence in chat |
| 2 | Show a sample answer | Compare to rubric column |
| 3 | Fix one common mistake | Re-run or rewrite one line |

> <font color='green'>**Result**</font> Every pair leaves with return correct rows from a single-table sql filter.

### <font color='green'>Extending it: stretch task</font>

> <font color='purple'>**What changes if you halve the time?**</font>

> <font color='green'>**Result**</font> Shorter timers force smaller, testable goals.

### <font color='purple'>Quiz 2</font>

**Question:** What is the main goal of Topic 2?

**Options:**
- A) SQL on one schema
- B) Skip the rubric
- C) Memorise syntax only
- D) Change the dataset grain mid-session

**Correct Answer:** C

**Explanation:**
- **A)** Topic 2 focuses on sql on one schema.
- **B)** Rubrics stay visible.
- **C)** Syntax alone fails project desks.
- **D)** Grain stays fixed for the hour.

## <font color='blue'>Topic 3: Join or subquery item</font> `30 min`

> <font color='purple'>**One multi-table question with row count sanity check?**</font>

### <font color='green'>Example: mentor moves</font>

> <font color='purple'>**What do learners do in the first five minutes?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Learners write answers in chat; you cold-call one pair per row.

| Step | Mentor action | Learner output |
|:--|:--|:--|
| 1 | State the timer | One sentence in chat |
| 2 | Show a sample answer | Compare to rubric column |
| 3 | Fix one common mistake | Re-run or rewrite one line |

> <font color='green'>**Result**</font> Every pair leaves with answer a join question without fan-out double counting.

### <font color='green'>Extending it: stretch task</font>

> <font color='purple'>**What changes if you halve the time?**</font>

> <font color='green'>**Result**</font> Shorter timers force smaller, testable goals.

### <font color='purple'>Quiz 3</font>

**Question:** What is the main goal of Topic 3?

**Options:**
- A) Join or subquery item
- B) Skip the rubric
- C) Memorise syntax only
- D) Change the dataset grain mid-session

**Correct Answer:** A

**Explanation:**
- **A)** Topic 3 focuses on join or subquery item.
- **B)** Rubrics stay visible.
- **C)** Syntax alone fails project desks.
- **D)** Grain stays fixed for the hour.

## <font color='blue'>Topic 4: Short interpretation</font> `20 min`

> <font color='purple'>**Explain an output paragraph in plain words?**</font>

### <font color='green'>Example: mentor moves</font>

> <font color='purple'>**What do learners do in the first five minutes?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Learners write answers in chat; you cold-call one pair per row.

| Step | Mentor action | Learner output |
|:--|:--|:--|
| 1 | State the timer | One sentence in chat |
| 2 | Show a sample answer | Compare to rubric column |
| 3 | Fix one common mistake | Re-run or rewrite one line |

> <font color='green'>**Result**</font> Every pair leaves with explain a provided output without adding new code.

### <font color='green'>Extending it: stretch task</font>

> <font color='purple'>**What changes if you halve the time?**</font>

> <font color='green'>**Result**</font> Shorter timers force smaller, testable goals.

### <font color='purple'>Quiz 4</font>

**Question:** What is the main goal of Topic 4?

**Options:**
- A) Short interpretation
- B) Skip the rubric
- C) Memorise syntax only
- D) Change the dataset grain mid-session

**Correct Answer:** D

**Explanation:**
- **A)** Topic 4 focuses on short interpretation.
- **B)** Rubrics stay visible.
- **C)** Syntax alone fails project desks.
- **D)** Grain stays fixed for the hour.

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did the room leave with four artefacts?**</font>

Yes. Each topic produced a chat artefact tied to the rubric.

> <font color="red">**🎯 Instructor Note**</font> Poll answer: **closed**.

### <font color='green'>Outcome</font>

| | Start of session | End of session |
|:--|:-:|:-:|
| Shared understanding | Low | High |
| Named blockers | Few | Every pair logged one |

> <font color='green'>**Therefore,**</font> mentors should enforce timers, cold-call pairs, and capture blockers before logout.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Run a short Python cell that passes the hidden test | Runnable cells beat memorised syntax. |
| Return correct rows from a single-table SQL filter | Filters appear in every desk job. |
| Answer a join question without fan-out double counting | Joins need a row-count check. |
| Explain a provided output without adding new code | Reading results is part of the job. |
| **Practical value** | Seller A squads ship on time when every hour ends with a visible artefact. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
