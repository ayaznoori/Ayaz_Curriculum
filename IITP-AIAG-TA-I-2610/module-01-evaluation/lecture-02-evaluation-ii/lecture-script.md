# <font color='#1d4ed8'>Lecture Script: Evaluation II</font>

---

## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Splits and leakage | Name which split is used for model selection | 30 |
| 2 | Train one sklearn model | Fit a stated estimator with a fixed random seed | 30 |
| 3 | Read metric output | Report one metric from sklearn output | 30 |
| 4 | Short concept item | Explain overfitting in one sentence | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: keep timers visible; stretch tasks are optional if the room is behind.
> Post links in chat after each topic so absent learners can catch up.

---

## <font color='blue'>Scenario</font>

| Stakeholder | Pressure this session |
|:--|:--|
| assessment hall | Module 2 ML check |
| Mentor | Clear timers and rubric columns |
| Learners | One written artefact per topic |



> <font color="red">**🎯 Instructor Note**</font> Data and company names are invented for teaching; do not claim live production numbers.

---

## <font color='blue'>Problem Statement</font>

Teams confused validation scores with test scores. One model looked great on train only.

> <font color='purple'>**Which four tasks prove split discipline, metric reading, and one trained model?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Can you refit on all data before picking hyperparameters? Options: **yes**, **no**." Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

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

## <font color='blue'>How: Walking Through Module 2 Ml Check</font>

```mermaid
flowchart LR
    A["Topic 1<br>Splits and leakage"] --> B["Topic 2<br>Train one sklearn model"]
    B --> C["Topic 3<br>Read metric output"]
    C --> D["Topic 4<br>Short concept item"]
    D --> E["Closing<br>Ready artefacts"]
    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Splits and leakage</font> `30 min`

> <font color='purple'>**Identify train, validation, and test roles?**</font>

### <font color='green'>Example: mentor moves</font>

> <font color='purple'>**What do learners do in the first five minutes?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Learners write answers in chat; you cold-call one pair per row.

| Step | Mentor action | Learner output |
|:--|:--|:--|
| 1 | State the timer | One sentence in chat |
| 2 | Show a sample answer | Compare to rubric column |
| 3 | Fix one common mistake | Re-run or rewrite one line |

> <font color='green'>**Result**</font> Every pair leaves with name which split is used for model selection.

### <font color='green'>Extending it: stretch task</font>

> <font color='purple'>**What changes if you halve the time?**</font>

> <font color='green'>**Result**</font> Shorter timers force smaller, testable goals.

### <font color='purple'>Quiz 1</font>

**Question:** What is the main goal of Topic 1?

**Options:**
- A) Splits and leakage
- B) Skip the rubric
- C) Memorise syntax only
- D) Change the dataset grain mid-session

**Correct Answer:** B

**Explanation:**
- **A)** Topic 1 focuses on splits and leakage.
- **B)** Rubrics stay visible.
- **C)** Syntax alone fails project desks.
- **D)** Grain stays fixed for the hour.

## <font color='blue'>Topic 2: Train one sklearn model</font> `30 min`

> <font color='purple'>**Fit on X_train, predict on X_valid?**</font>

### <font color='green'>Example: mentor moves</font>

> <font color='purple'>**What do learners do in the first five minutes?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Learners write answers in chat; you cold-call one pair per row.

| Step | Mentor action | Learner output |
|:--|:--|:--|
| 1 | State the timer | One sentence in chat |
| 2 | Show a sample answer | Compare to rubric column |
| 3 | Fix one common mistake | Re-run or rewrite one line |

> <font color='green'>**Result**</font> Every pair leaves with fit a stated estimator with a fixed random seed.

### <font color='green'>Extending it: stretch task</font>

> <font color='purple'>**What changes if you halve the time?**</font>

> <font color='green'>**Result**</font> Shorter timers force smaller, testable goals.

### <font color='purple'>Quiz 2</font>

**Question:** What is the main goal of Topic 2?

**Options:**
- A) Train one sklearn model
- B) Skip the rubric
- C) Memorise syntax only
- D) Change the dataset grain mid-session

**Correct Answer:** C

**Explanation:**
- **A)** Topic 2 focuses on train one sklearn model.
- **B)** Rubrics stay visible.
- **C)** Syntax alone fails project desks.
- **D)** Grain stays fixed for the hour.

## <font color='blue'>Topic 3: Read metric output</font> `30 min`

> <font color='purple'>**Precision, recall, or RMSE from printed report?**</font>

### <font color='green'>Example: mentor moves</font>

> <font color='purple'>**What do learners do in the first five minutes?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Learners write answers in chat; you cold-call one pair per row.

| Step | Mentor action | Learner output |
|:--|:--|:--|
| 1 | State the timer | One sentence in chat |
| 2 | Show a sample answer | Compare to rubric column |
| 3 | Fix one common mistake | Re-run or rewrite one line |

> <font color='green'>**Result**</font> Every pair leaves with report one metric from sklearn output.

### <font color='green'>Extending it: stretch task</font>

> <font color='purple'>**What changes if you halve the time?**</font>

> <font color='green'>**Result**</font> Shorter timers force smaller, testable goals.

### <font color='purple'>Quiz 3</font>

**Question:** What is the main goal of Topic 3?

**Options:**
- A) Read metric output
- B) Skip the rubric
- C) Memorise syntax only
- D) Change the dataset grain mid-session

**Correct Answer:** A

**Explanation:**
- **A)** Topic 3 focuses on read metric output.
- **B)** Rubrics stay visible.
- **C)** Syntax alone fails project desks.
- **D)** Grain stays fixed for the hour.

## <font color='blue'>Topic 4: Short concept item</font> `20 min`

> <font color='purple'>**Bias-variance or regularisation in words?**</font>

### <font color='green'>Example: mentor moves</font>

> <font color='purple'>**What do learners do in the first five minutes?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Learners write answers in chat; you cold-call one pair per row.

| Step | Mentor action | Learner output |
|:--|:--|:--|
| 1 | State the timer | One sentence in chat |
| 2 | Show a sample answer | Compare to rubric column |
| 3 | Fix one common mistake | Re-run or rewrite one line |

> <font color='green'>**Result**</font> Every pair leaves with explain overfitting in one sentence.

### <font color='green'>Extending it: stretch task</font>

> <font color='purple'>**What changes if you halve the time?**</font>

> <font color='green'>**Result**</font> Shorter timers force smaller, testable goals.

### <font color='purple'>Quiz 4</font>

**Question:** What is the main goal of Topic 4?

**Options:**
- A) Short concept item
- B) Skip the rubric
- C) Memorise syntax only
- D) Change the dataset grain mid-session

**Correct Answer:** D

**Explanation:**
- **A)** Topic 4 focuses on short concept item.
- **B)** Rubrics stay visible.
- **C)** Syntax alone fails project desks.
- **D)** Grain stays fixed for the hour.

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did the room leave with four artefacts?**</font>

Yes. Each topic produced a chat artefact tied to the rubric.

> <font color="red">**🎯 Instructor Note**</font> Poll answer: **no**.

### <font color='green'>Outcome</font>

| | Start of session | End of session |
|:--|:-:|:-:|
| Shared understanding | Low | High |
| Named blockers | Few | Every pair logged one |

> <font color='green'>**Therefore,**</font> mentors should enforce timers, cold-call pairs, and capture blockers before logout.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Name which split is used for model selection | Validation picks models; test is once. |
| Fit a stated estimator with a fixed random seed | Seeds make grading fair. |
| Report one metric from sklearn output | Metrics must match the business cost. |
| Explain overfitting in one sentence | Words plus numbers both count. |
| **Practical value** | Seller A squads ship on time when every hour ends with a visible artefact. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
