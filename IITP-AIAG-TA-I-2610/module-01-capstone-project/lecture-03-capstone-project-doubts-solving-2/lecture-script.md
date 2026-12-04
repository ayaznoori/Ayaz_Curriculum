# <font color='#1d4ed8'>Lecture Script: Capstone Project: Doubts Solving 2</font>

---

## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Pipeline order | Run cells top to bottom without manual skips | 30 |
| 2 | Environment parity | Pin one library version in the setup cell | 30 |
| 3 | Error messages | Fix one import or name error from a traceback | 30 |
| 4 | Final rehearsal | Deliver a timed five-minute walkthrough | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: keep timers visible; stretch tasks are optional if the room is behind.
> Post links in chat after each topic so absent learners can catch up.

---

## <font color='blue'>Scenario</font>

| Stakeholder | Pressure this session |
|:--|:--|
| Seller A | capstone office hours 2 |
| Mentor | Clear timers and rubric columns |
| Learners | One written artefact per topic |



> <font color="red">**🎯 Instructor Note**</font> Data and company names are invented for teaching; do not claim live production numbers.

---

## <font color='blue'>Problem Statement</font>

Integration week: models work alone but the notebook crashes when cells merge.

> <font color='purple'>**How do we debug end-to-end flow in four checkpoints?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Merge notebooks by **copy all cells** or **import functions**? Prefer **import functions**." Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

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

## <font color='blue'>How: Walking Through Capstone Office Hours 2</font>

```mermaid
flowchart LR
    A["Topic 1<br>Pipeline order"] --> B["Topic 2<br>Environment parity"]
    B --> C["Topic 3<br>Error messages"]
    C --> D["Topic 4<br>Final rehearsal"]
    D --> E["Closing<br>Ready artefacts"]
    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Pipeline order</font> `30 min`

> <font color='purple'>**Load, clean, feature, split, train?**</font>

### <font color='green'>Example: mentor moves</font>

> <font color='purple'>**What do learners do in the first five minutes?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Learners write answers in chat; you cold-call one pair per row.

| Step | Mentor action | Learner output |
|:--|:--|:--|
| 1 | State the timer | One sentence in chat |
| 2 | Show a sample answer | Compare to rubric column |
| 3 | Fix one common mistake | Re-run or rewrite one line |

> <font color='green'>**Result**</font> Every pair leaves with run cells top to bottom without manual skips.

### <font color='green'>Extending it: stretch task</font>

> <font color='purple'>**What changes if you halve the time?**</font>

> <font color='green'>**Result**</font> Shorter timers force smaller, testable goals.

### <font color='purple'>Quiz 1</font>

**Question:** What is the main goal of Topic 1?

**Options:**
- A) Pipeline order
- B) Skip the rubric
- C) Memorise syntax only
- D) Change the dataset grain mid-session

**Correct Answer:** B

**Explanation:**
- **A)** Topic 1 focuses on pipeline order.
- **B)** Rubrics stay visible.
- **C)** Syntax alone fails project desks.
- **D)** Grain stays fixed for the hour.

## <font color='blue'>Topic 2: Environment parity</font> `30 min`

> <font color='purple'>**Matching library versions across pairs?**</font>

### <font color='green'>Example: mentor moves</font>

> <font color='purple'>**What do learners do in the first five minutes?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Learners write answers in chat; you cold-call one pair per row.

| Step | Mentor action | Learner output |
|:--|:--|:--|
| 1 | State the timer | One sentence in chat |
| 2 | Show a sample answer | Compare to rubric column |
| 3 | Fix one common mistake | Re-run or rewrite one line |

> <font color='green'>**Result**</font> Every pair leaves with pin one library version in the setup cell.

### <font color='green'>Extending it: stretch task</font>

> <font color='purple'>**What changes if you halve the time?**</font>

> <font color='green'>**Result**</font> Shorter timers force smaller, testable goals.

### <font color='purple'>Quiz 2</font>

**Question:** What is the main goal of Topic 2?

**Options:**
- A) Environment parity
- B) Skip the rubric
- C) Memorise syntax only
- D) Change the dataset grain mid-session

**Correct Answer:** C

**Explanation:**
- **A)** Topic 2 focuses on environment parity.
- **B)** Rubrics stay visible.
- **C)** Syntax alone fails project desks.
- **D)** Grain stays fixed for the hour.

## <font color='blue'>Topic 3: Error messages</font> `30 min`

> <font color='purple'>**Read traceback bottom to top together?**</font>

### <font color='green'>Example: mentor moves</font>

> <font color='purple'>**What do learners do in the first five minutes?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Learners write answers in chat; you cold-call one pair per row.

| Step | Mentor action | Learner output |
|:--|:--|:--|
| 1 | State the timer | One sentence in chat |
| 2 | Show a sample answer | Compare to rubric column |
| 3 | Fix one common mistake | Re-run or rewrite one line |

> <font color='green'>**Result**</font> Every pair leaves with fix one import or name error from a traceback.

### <font color='green'>Extending it: stretch task</font>

> <font color='purple'>**What changes if you halve the time?**</font>

> <font color='green'>**Result**</font> Shorter timers force smaller, testable goals.

### <font color='purple'>Quiz 3</font>

**Question:** What is the main goal of Topic 3?

**Options:**
- A) Error messages
- B) Skip the rubric
- C) Memorise syntax only
- D) Change the dataset grain mid-session

**Correct Answer:** A

**Explanation:**
- **A)** Topic 3 focuses on error messages.
- **B)** Rubrics stay visible.
- **C)** Syntax alone fails project desks.
- **D)** Grain stays fixed for the hour.

## <font color='blue'>Topic 4: Final rehearsal</font> `20 min`

> <font color='purple'>**Five-minute dry run with timer?**</font>

### <font color='green'>Example: mentor moves</font>

> <font color='purple'>**What do learners do in the first five minutes?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Learners write answers in chat; you cold-call one pair per row.

| Step | Mentor action | Learner output |
|:--|:--|:--|
| 1 | State the timer | One sentence in chat |
| 2 | Show a sample answer | Compare to rubric column |
| 3 | Fix one common mistake | Re-run or rewrite one line |

> <font color='green'>**Result**</font> Every pair leaves with deliver a timed five-minute walkthrough.

### <font color='green'>Extending it: stretch task</font>

> <font color='purple'>**What changes if you halve the time?**</font>

> <font color='green'>**Result**</font> Shorter timers force smaller, testable goals.

### <font color='purple'>Quiz 4</font>

**Question:** What is the main goal of Topic 4?

**Options:**
- A) Final rehearsal
- B) Skip the rubric
- C) Memorise syntax only
- D) Change the dataset grain mid-session

**Correct Answer:** D

**Explanation:**
- **A)** Topic 4 focuses on final rehearsal.
- **B)** Rubrics stay visible.
- **C)** Syntax alone fails project desks.
- **D)** Grain stays fixed for the hour.

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did the room leave with four artefacts?**</font>

Yes. Each topic produced a chat artefact tied to the rubric.

> <font color="red">**🎯 Instructor Note**</font> Poll answer: **import functions**.

### <font color='green'>Outcome</font>

| | Start of session | End of session |
|:--|:-:|:-:|
| Shared understanding | Low | High |
| Named blockers | Few | Every pair logged one |

> <font color='green'>**Therefore,**</font> mentors should enforce timers, cold-call pairs, and capture blockers before logout.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Run cells top to bottom without manual skips | Order matters for grading. |
| Pin one library version in the setup cell | Versions explain it works on my machine. |
| Fix one import or name error from a traceback | Tracebacks are maps not walls. |
| Deliver a timed five-minute walkthrough | Rehearsal exposes slide gaps. |
| **Practical value** | Seller A squads ship on time when every hour ends with a visible artefact. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
