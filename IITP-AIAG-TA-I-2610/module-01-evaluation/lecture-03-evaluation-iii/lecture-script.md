# <font color='#1d4ed8'>Lecture Script: Evaluation III</font>

---

## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Secrets and environment | State where the API key should be stored | 30 |
| 2 | Prompt plus JSON shape | Write a prompt that demands JSON-only output | 30 |
| 3 | Retrieval sanity | Match an answer sentence to a provided chunk id | 30 |
| 4 | Agent trace reading | Order the steps in a ReAct trace | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: keep timers visible; stretch tasks are optional if the room is behind.
> Post links in chat after each topic so absent learners can catch up.

---

## <font color='blue'>Scenario</font>

| Stakeholder | Pressure this session |
|:--|:--|
| assessment hall | GenAI and agents check |
| Mentor | Clear timers and rubric columns |
| Learners | One written artefact per topic |



> <font color="red">**🎯 Instructor Note**</font> Data and company names are invented for teaching; do not claim live production numbers.

---

## <font color='blue'>Problem Statement</font>

Keys appeared in notebook uploads last term. This sit tests prompts, JSON shape, and safe key handling.

> <font color='purple'>**What four items check API hygiene, structured prompts, and RAG reasoning?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Should the API key live in the notebook? Options: **yes**, **no**." Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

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

## <font color='blue'>How: Walking Through Genai And Agents Check</font>

```mermaid
flowchart LR
    A["Topic 1<br>Secrets and environment"] --> B["Topic 2<br>Prompt plus JSON shape"]
    B --> C["Topic 3<br>Retrieval sanity"]
    C --> D["Topic 4<br>Agent trace reading"]
    D --> E["Closing<br>Ready artefacts"]
    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Secrets and environment</font> `30 min`

> <font color='purple'>**Point to Colab secrets or env vars?**</font>

### <font color='green'>Example: mentor moves</font>

> <font color='purple'>**What do learners do in the first five minutes?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Learners write answers in chat; you cold-call one pair per row.

| Step | Mentor action | Learner output |
|:--|:--|:--|
| 1 | State the timer | One sentence in chat |
| 2 | Show a sample answer | Compare to rubric column |
| 3 | Fix one common mistake | Re-run or rewrite one line |

> <font color='green'>**Result**</font> Every pair leaves with state where the api key should be stored.

### <font color='green'>Extending it: stretch task</font>

> <font color='purple'>**What changes if you halve the time?**</font>

> <font color='green'>**Result**</font> Shorter timers force smaller, testable goals.

### <font color='purple'>Quiz 1</font>

**Question:** What is the main goal of Topic 1?

**Options:**
- A) Secrets and environment
- B) Skip the rubric
- C) Memorise syntax only
- D) Change the dataset grain mid-session

**Correct Answer:** B

**Explanation:**
- **A)** Topic 1 focuses on secrets and environment.
- **B)** Rubrics stay visible.
- **C)** Syntax alone fails project desks.
- **D)** Grain stays fixed for the hour.

## <font color='blue'>Topic 2: Prompt plus JSON shape</font> `30 min`

> <font color='purple'>**Write a template with delimiters?**</font>

### <font color='green'>Example: mentor moves</font>

> <font color='purple'>**What do learners do in the first five minutes?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Learners write answers in chat; you cold-call one pair per row.

| Step | Mentor action | Learner output |
|:--|:--|:--|
| 1 | State the timer | One sentence in chat |
| 2 | Show a sample answer | Compare to rubric column |
| 3 | Fix one common mistake | Re-run or rewrite one line |

> <font color='green'>**Result**</font> Every pair leaves with write a prompt that demands json-only output.

### <font color='green'>Extending it: stretch task</font>

> <font color='purple'>**What changes if you halve the time?**</font>

> <font color='green'>**Result**</font> Shorter timers force smaller, testable goals.

### <font color='purple'>Quiz 2</font>

**Question:** What is the main goal of Topic 2?

**Options:**
- A) Prompt plus JSON shape
- B) Skip the rubric
- C) Memorise syntax only
- D) Change the dataset grain mid-session

**Correct Answer:** C

**Explanation:**
- **A)** Topic 2 focuses on prompt plus json shape.
- **B)** Rubrics stay visible.
- **C)** Syntax alone fails project desks.
- **D)** Grain stays fixed for the hour.

## <font color='blue'>Topic 3: Retrieval sanity</font> `30 min`

> <font color='purple'>**Given three chunks, pick the cited one?**</font>

### <font color='green'>Example: mentor moves</font>

> <font color='purple'>**What do learners do in the first five minutes?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Learners write answers in chat; you cold-call one pair per row.

| Step | Mentor action | Learner output |
|:--|:--|:--|
| 1 | State the timer | One sentence in chat |
| 2 | Show a sample answer | Compare to rubric column |
| 3 | Fix one common mistake | Re-run or rewrite one line |

> <font color='green'>**Result**</font> Every pair leaves with match an answer sentence to a provided chunk id.

### <font color='green'>Extending it: stretch task</font>

> <font color='purple'>**What changes if you halve the time?**</font>

> <font color='green'>**Result**</font> Shorter timers force smaller, testable goals.

### <font color='purple'>Quiz 3</font>

**Question:** What is the main goal of Topic 3?

**Options:**
- A) Retrieval sanity
- B) Skip the rubric
- C) Memorise syntax only
- D) Change the dataset grain mid-session

**Correct Answer:** A

**Explanation:**
- **A)** Topic 3 focuses on retrieval sanity.
- **B)** Rubrics stay visible.
- **C)** Syntax alone fails project desks.
- **D)** Grain stays fixed for the hour.

## <font color='blue'>Topic 4: Agent trace reading</font> `20 min`

> <font color='purple'>**Follow thought, action, observation order?**</font>

### <font color='green'>Example: mentor moves</font>

> <font color='purple'>**What do learners do in the first five minutes?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Learners write answers in chat; you cold-call one pair per row.

| Step | Mentor action | Learner output |
|:--|:--|:--|
| 1 | State the timer | One sentence in chat |
| 2 | Show a sample answer | Compare to rubric column |
| 3 | Fix one common mistake | Re-run or rewrite one line |

> <font color='green'>**Result**</font> Every pair leaves with order the steps in a react trace.

### <font color='green'>Extending it: stretch task</font>

> <font color='purple'>**What changes if you halve the time?**</font>

> <font color='green'>**Result**</font> Shorter timers force smaller, testable goals.

### <font color='purple'>Quiz 4</font>

**Question:** What is the main goal of Topic 4?

**Options:**
- A) Agent trace reading
- B) Skip the rubric
- C) Memorise syntax only
- D) Change the dataset grain mid-session

**Correct Answer:** D

**Explanation:**
- **A)** Topic 4 focuses on agent trace reading.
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
| State where the API key should be stored | Secrets stay out of git and notebooks. |
| Write a prompt that demands JSON-only output | Contracts reduce parse failures. |
| Match an answer sentence to a provided chunk id | Grounding beats guessing. |
| Order the steps in a ReAct trace | Traces debug agent loops. |
| **Practical value** | Seller A squads ship on time when every hour ends with a visible artefact. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
