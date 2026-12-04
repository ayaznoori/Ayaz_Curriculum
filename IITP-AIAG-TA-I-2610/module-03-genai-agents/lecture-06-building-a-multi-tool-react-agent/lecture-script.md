# <font color='#1d4ed8'>Lecture Script: Building a Multi-Tool ReAct Agent</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Trace loop | Trace a ReAct loop through its thought, action and observation steps<br>Explain how a tool's result re-enters the prompt on the next iteration | 30 |
| 2 | Implement loop | Implement a ReAct loop that calls a tool and feeds the observation back | 28 |
| 3 | Memory | Implement short-term memory carrying conversation state across agent turns | 30 |
| 4 | Framework role | Configure the tool set and role assigned to an agent in a framework | 22 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 2 runs thought-action-observation once.

---
## <font color='blue'>Scenario</font>

**CRED-style** bill split bot uses **LangChain** tool wiring in production; cells simulate the loop.

> <font color="red">**🎯 Instructor Note**</font> CRED is framing only.

---

## <font color='blue'>Problem Statement</font>

The bot answered from memory without calling the ledger tool and wrong splits went to three friends.

> <font color='purple'>**How do ReAct traces, observations in prompts, loops, and short-term memory keep tool results honest?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Observation returns to **prompt**, **kernel**, or **PNG**?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

Python loop plus **LangChain** concepts; Gemini via mock.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | thought-action-obs | Trace steps |
| 2 | observation | Feed tool output back |
| 3 | loop | Repeat until stop |
| 4 | memory list | Carry state |

---
## <font color='blue'>How: Walking Through Bill Split</font>

```mermaid
flowchart LR
    A["Topic 1<br>Trace"] --> B["Topic 2<br>Loop"]
    B --> C["Topic 3<br>Memory"]
    C --> D["Topic 4<br>Tools"]
    D --> E["Closing<br>Ready rows"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: ReAct Trace</font> `30 min`

> <font color='purple'>**Three step names?**</font>

### <font color='green'>Example: trace</font>

> <font color='purple'>**Steps?**</font>

```python
trace=["thought","action","observation"]
print(trace[1])
```

**Output**

```
action
```

#### <font color='#c2410c'>Code Explanation</font>

- Middle step is action.

> <font color='green'>**Result**</font> Action name prints.

### <font color='purple'>Quiz 1</font>

**Question:** Observation is?

**Options:**
- A) Tool output back
- B) PNG dpi
- C) SQL key
- D) Bin count

**Correct Answer:** A

**Explanation:**
- **A)** Tool result returns.
- **B)** PNG unrelated.
- **C)** SQL keys differ.
- **D)** Bins are charts.
## <font color='blue'>Topic 2: Run Loop</font> `28 min`

> <font color='purple'>**One iteration?**</font>

### <font color='green'>Example: loop</font>

> <font color='purple'>**Observation?**</font>

```python
def tool(x): return x*2
obs=tool(3)
print("obs", obs)
```

**Output**

```
obs 6
```

#### <font color='#c2410c'>Code Explanation</font>

- Feed obs into next prompt turn.

> <font color='green'>**Result**</font> Observation six prints.

### <font color='purple'>Quiz 2</font>

**Question:** Loop stops when?

**Options:**
- A) Answer ready
- B) Kernel color
- C) CSV rename
- D) Axis label

**Correct Answer:** A

**Explanation:**
- **A)** Stop on final answer.
- **B)** Kernel color irrelevant.
- **C)** Rename unrelated.
- **D)** Axis label is chart.
## <font color='blue'>Topic 3: Short-Term Memory</font> `30 min`

> <font color='purple'>**Carry state?**</font>

### <font color='green'>Example: memory</font>

> <font color='purple'>**Turns?**</font>

```python
mem=[]
mem.append({"role":"user","content":"split 900"})
mem.append({"role":"assistant","content":"need tool"})
print(len(mem))
```

**Output**

```
2
```

#### <font color='#c2410c'>Code Explanation</font>

- List carries prior turns.

> <font color='green'>**Result**</font> Two turns stored.

### <font color='purple'>Quiz 3</font>

**Question:** Memory holds?

**Options:**
- A) Conversation state
- B) Only loss
- C) GPU temp
- D) Git hash

**Correct Answer:** A

**Explanation:**
- **A)** State for later turns.
- **B)** Loss is training.
- **C)** GPU temp hardware.
- **D)** Git hash version.
## <font color='blue'>Topic 4: Tool Set in Framework</font> `22 min`

> <font color='purple'>**Role string?**</font>

### <font color='green'>Example: role</font>

> <font color='purple'>**Role?**</font>

```python
agent_role="bill_split_helper"
print(agent_role)
```

**Output**

```
bill_split_helper
```

#### <font color='#c2410c'>Code Explanation</font>

- Framework config sets role text.

> <font color='green'>**Result**</font> Role string prints.

### <font color='purple'>Quiz 4</font>

**Question:** LangChain agent needs?

**Options:**
- A) Tools and role
- B) Only pie chart
- C) Only commit
- D) Only index

**Correct Answer:** A

**Explanation:**
- **A)** Tools plus role.
- **B)** Chart optional.
- **C)** Commit is version control.
- **D)** Index is storage.
## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did skips cause wrong splits?**</font>

Yes: observations must re-enter the prompt each turn.

> <font color="red">**🎯 Instructor Note**</font> Poll: **prompt**.

```python
print("react", 3)
```

**Output**

```
react 3
```

#### <font color='#c2410c'>Code Explanation</font>

- Closing cell wraps the desk state.

### <font color='green'>Outcome</font>

| Stage | Risk | Mitigation |
|:--|:--|:--|
| Prompt | Drift | Template |
| Retrieval | Miss | Chunk overlap |
| Agent | Loop | Max steps |

> <font color='green'>**Therefore,**</font> Trace loops, feed observations, keep memory before answering.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Trace a ReAct loop through its thought, action and observation steps | Trace lists thought-action-observation. |
| Explain how a tool's result re-enters the prompt on the next iteration | Observation re-enters prompt. |
| Implement a ReAct loop that calls a tool and feeds the observation back | Loop calls tool once. |
| Implement short-term memory carrying conversation state across agent turns | Memory list persists turns. |
| Configure the tool set and role assigned to an agent in a framework | Tool set and role configured. |
| **Practical value** | Bill splits match ledger rows after tool observations. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
