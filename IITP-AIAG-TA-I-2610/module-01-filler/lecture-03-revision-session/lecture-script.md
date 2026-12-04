# <font color='#1d4ed8'>Lecture Script: Revision Session</font>

---

## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Python and files quick fixes | Re-run a failing Colab cell after fixing the import or path | 30 |
| 2 | SQL patterns that fail twice | Write one SQL query that answers a doubt from chat | 30 |
| 3 | Pandas cleaning checkpoints | Show head() and shape after a cleaning step | 30 |
| 4 | ML metrics on one slide | Read precision and recall from a printed confusion matrix | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: keep timers visible; stretch tasks are optional if the room is behind.
> Post links in chat after each topic so absent learners can catch up.

---

## <font color='blue'>Scenario</font>

| Stakeholder | Pressure this session |
|:--|:--|
| Seller A | weekend doubt clinic |
| Mentor | Clear timers and rubric columns |
| Learners | One written artefact per topic |



> <font color="red">**🎯 Instructor Note**</font> Data and company names are invented for teaching; do not claim live production numbers.

---

## <font color='blue'>Problem Statement</font>

Twelve learners queued the same three doubts: split leakage, blank keys after a join, and a chart that disagreed with SQL. The mentor repeated answers until the room lost the thread.

> <font color='purple'>**How do we march through four doubt buckets so every learner leaves with one fixed notebook cell?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Which doubt is most common today: **split**, **join**, or **chart**? Give learners 30 seconds to respond in chat." Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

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

## <font color='blue'>How: Walking Through Weekend Doubt Clinic</font>

```mermaid
flowchart LR
    A["Topic 1<br>Python and files quick fixes"] --> B["Topic 2<br>SQL patterns that fail twice"]
    B --> C["Topic 3<br>Pandas cleaning checkpoints"]
    C --> D["Topic 4<br>ML metrics on one slide"]
    D --> E["Closing<br>Ready artefacts"]
    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Python and files quick fixes</font> `30 min`

> <font color='purple'>**Re-run imports, paths, and one list comprehension example?**</font>

### <font color='green'>Example: mentor moves</font>

> <font color='purple'>**What do learners do in the first five minutes?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Learners write answers in chat; you cold-call one pair per row.

| Step | Mentor action | Learner output |
|:--|:--|:--|
| 1 | State the timer | One sentence in chat |
| 2 | Show a sample answer | Compare to rubric column |
| 3 | Fix one common mistake | Re-run or rewrite one line |

> <font color='green'>**Result**</font> Every pair leaves with re-run a failing colab cell after fixing the import or path.

### <font color='green'>Extending it: stretch task</font>

> <font color='purple'>**What changes if you halve the time?**</font>

> <font color='green'>**Result**</font> Shorter timers force smaller, testable goals.

### <font color='purple'>Quiz 1</font>

**Question:** What is the main goal of Topic 1?

**Options:**
- A) Python and files quick fixes
- B) Skip the rubric
- C) Memorise syntax only
- D) Change the dataset grain mid-session

**Correct Answer:** B

**Explanation:**
- **A)** Topic 1 focuses on python and files quick fixes.
- **B)** Rubrics stay visible.
- **C)** Syntax alone fails project desks.
- **D)** Grain stays fixed for the hour.

## <font color='blue'>Topic 2: SQL patterns that fail twice</font> `30 min`

> <font color='purple'>**Trace WHERE vs HAVING and NULL joins with one query each?**</font>

### <font color='green'>Example: mentor moves</font>

> <font color='purple'>**What do learners do in the first five minutes?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Learners write answers in chat; you cold-call one pair per row.

| Step | Mentor action | Learner output |
|:--|:--|:--|
| 1 | State the timer | One sentence in chat |
| 2 | Show a sample answer | Compare to rubric column |
| 3 | Fix one common mistake | Re-run or rewrite one line |

> <font color='green'>**Result**</font> Every pair leaves with write one sql query that answers a doubt from chat.

### <font color='green'>Extending it: stretch task</font>

> <font color='purple'>**What changes if you halve the time?**</font>

> <font color='green'>**Result**</font> Shorter timers force smaller, testable goals.

### <font color='purple'>Quiz 2</font>

**Question:** What is the main goal of Topic 2?

**Options:**
- A) SQL patterns that fail twice
- B) Skip the rubric
- C) Memorise syntax only
- D) Change the dataset grain mid-session

**Correct Answer:** C

**Explanation:**
- **A)** Topic 2 focuses on sql patterns that fail twice.
- **B)** Rubrics stay visible.
- **C)** Syntax alone fails project desks.
- **D)** Grain stays fixed for the hour.

## <font color='blue'>Topic 3: Pandas cleaning checkpoints</font> `30 min`

> <font color='purple'>**read_csv, dtypes, dropna, and one groupby sanity check?**</font>

### <font color='green'>Example: mentor moves</font>

> <font color='purple'>**What do learners do in the first five minutes?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Learners write answers in chat; you cold-call one pair per row.

| Step | Mentor action | Learner output |
|:--|:--|:--|
| 1 | State the timer | One sentence in chat |
| 2 | Show a sample answer | Compare to rubric column |
| 3 | Fix one common mistake | Re-run or rewrite one line |

> <font color='green'>**Result**</font> Every pair leaves with show head() and shape after a cleaning step.

### <font color='green'>Extending it: stretch task</font>

> <font color='purple'>**What changes if you halve the time?**</font>

> <font color='green'>**Result**</font> Shorter timers force smaller, testable goals.

### <font color='purple'>Quiz 3</font>

**Question:** What is the main goal of Topic 3?

**Options:**
- A) Pandas cleaning checkpoints
- B) Skip the rubric
- C) Memorise syntax only
- D) Change the dataset grain mid-session

**Correct Answer:** A

**Explanation:**
- **A)** Topic 3 focuses on pandas cleaning checkpoints.
- **B)** Rubrics stay visible.
- **C)** Syntax alone fails project desks.
- **D)** Grain stays fixed for the hour.

## <font color='blue'>Topic 4: ML metrics on one slide</font> `20 min`

> <font color='purple'>**Confusion matrix, precision, recall on a toy two-by-two table?**</font>

### <font color='green'>Example: mentor moves</font>

> <font color='purple'>**What do learners do in the first five minutes?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Learners write answers in chat; you cold-call one pair per row.

| Step | Mentor action | Learner output |
|:--|:--|:--|
| 1 | State the timer | One sentence in chat |
| 2 | Show a sample answer | Compare to rubric column |
| 3 | Fix one common mistake | Re-run or rewrite one line |

> <font color='green'>**Result**</font> Every pair leaves with read precision and recall from a printed confusion matrix.

### <font color='green'>Extending it: stretch task</font>

> <font color='purple'>**What changes if you halve the time?**</font>

> <font color='green'>**Result**</font> Shorter timers force smaller, testable goals.

### <font color='purple'>Quiz 4</font>

**Question:** What is the main goal of Topic 4?

**Options:**
- A) ML metrics on one slide
- B) Skip the rubric
- C) Memorise syntax only
- D) Change the dataset grain mid-session

**Correct Answer:** D

**Explanation:**
- **A)** Topic 4 focuses on ml metrics on one slide.
- **B)** Rubrics stay visible.
- **C)** Syntax alone fails project desks.
- **D)** Grain stays fixed for the hour.

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did the room leave with four artefacts?**</font>

Yes. Each topic produced a chat artefact tied to the rubric.

> <font color="red">**🎯 Instructor Note**</font> Poll answer: depends on the week; reveal the top vote.

### <font color='green'>Outcome</font>

| | Start of session | End of session |
|:--|:-:|:-:|
| Shared understanding | Low | High |
| Named blockers | Few | Every pair logged one |

> <font color='green'>**Therefore,**</font> mentors should enforce timers, cold-call pairs, and capture blockers before logout.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Re-run a failing Colab cell after fixing the import or path | Imports and paths cause most reopen tickets. |
| Write one SQL query that answers a doubt from chat | One live query beats a long slide. |
| Show head() and shape after a cleaning step | Shape checks catch silent row loss. |
| Read precision and recall from a printed confusion matrix | Metrics story fits on one slide. |
| **Practical value** | Seller A squads ship on time when every hour ends with a visible artefact. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
