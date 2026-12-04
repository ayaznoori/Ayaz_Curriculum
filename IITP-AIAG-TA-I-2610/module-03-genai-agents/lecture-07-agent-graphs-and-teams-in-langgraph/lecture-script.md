# <font color='#1d4ed8'>Lecture Script: Agent Graphs and Teams in LangGraph</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Graph nodes | Construct an agent graph with nodes and edges in LangGraph<br>Implement a conditional route that sends a run down a different branch | 30 |
| 2 | Team choice | Select a single agent or a multi-agent team, justifying by the count of independent subtasks | 32 |
| 3 | Supervisor | Build a multi-agent team where a supervisor delegates subtasks to specialist agents | 30 |
| 4 | Handoff | Configure the handoff between two agents so context passes with the task | 18 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 4 on passing context between agents.

---
## <font color='blue'>Scenario</font>

**Lenskart-style** ops graph routes lens prescriptions vs delivery questions.

> <font color="red">**🎯 Instructor Note**</font> Lenskart is framing only; **LangGraph** draws nodes and edges.

---

## <font color='blue'>Problem Statement</font>

One monolithic agent mixed prescription parsing with courier tracking and customers got nonsense combos.

> <font color='purple'>**How do graphs, conditional edges, supervisor teams, and handoffs route subtasks?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Two independent subtasks need **one agent** or **team**?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab**, **LangGraph**, and **Google AI Studio gemini** free tier for specialist bots.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | nodes/edges | Graph shape |
| 2 | conditional | Branch routes |
| 3 | supervisor | Delegates work |
| 4 | handoff | Pass context |

---
## <font color='blue'>How: Walking Through Ops Graph</font>

```mermaid
flowchart LR
    A["Topic 1<br>Nodes"] --> B["Topic 2<br>Branch"]
    B --> C["Topic 3<br>Supervisor"]
    C --> D["Topic 4<br>Handoff"]
    D --> E["Closing<br>Ready rows"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Nodes and Edges</font> `30 min`

> <font color='purple'>**Start to end?**</font>

### <font color='green'>Example: graph</font>

> <font color='purple'>**Edges?**</font>

```python
edges=[("start","route"),("route","end")]
print(len(edges))
```

**Output**

```
2
```

#### <font color='#c2410c'>Code Explanation</font>

- Edges connect nodes.

> <font color='green'>**Result**</font> Two edges.

### <font color='purple'>Quiz 1</font>

**Question:** Conditional route sends run?

**Options:**
- A) Down one branch
- B) To GPU
- C) To git
- D) To loss

**Correct Answer:** A

**Explanation:**
- **A)** Branch selection.
- **B)** GPU hardware.
- **C)** Git version control.
- **D)** Loss is training.
## <font color='blue'>Topic 2: Single vs Team</font> `32 min`

> <font color='purple'>**Independent subtasks?**</font>

### <font color='green'>Example: count tasks</font>

> <font color='purple'>**Team?**</font>

```python
tasks=["rx","courier"]
print("team" if len(tasks)>1 else "solo")
```

**Output**

```
team
```

#### <font color='#c2410c'>Code Explanation</font>

- Multiple tasks favour team.

> <font color='green'>**Result**</font> Team label.

### <font color='purple'>Quiz 2</font>

**Question:** Supervisor does?

**Options:**
- A) Delegates
- B) Trains CNN
- C) Formats SQL
- D) Sets dpi

**Correct Answer:** A

**Explanation:**
- **A)** Delegation role.
- **B)** CNN is vision.
- **C)** SQL formatting separate.
- **D)** dpi is image.
## <font color='blue'>Topic 3: Supervisor Pattern</font> `30 min`

> <font color='purple'>**Who calls whom?**</font>

### <font color='green'>Example: delegate</font>

> <font color='purple'>**Agent?**</font>

```python
route="rx"
agent="rx_bot" if route=="rx" else "ship_bot"
print(agent)
```

**Output**

```
rx_bot
```

#### <font color='#c2410c'>Code Explanation</font>

- Supervisor picks specialist name.

> <font color='green'>**Result**</font> Specialist id prints.

### <font color='purple'>Quiz 3</font>

**Question:** Team when?

**Options:**
- A) Many subtasks
- B) Zero data
- C) One char
- D) No edges

**Correct Answer:** A

**Explanation:**
- **A)** Several subtasks.
- **B)** Zero data useless.
- **C)** One char too small.
- **D)** Edges define graph.
## <font color='blue'>Topic 4: Handoff Context</font> `18 min`

> <font color='purple'>**Pass bundle?**</font>

### <font color='green'>Example: handoff</font>

> <font color='purple'>**Keys?**</font>

```python
bundle={"task":"courier","ctx":"PNR AB12"}
print(sorted(bundle.keys()))
```

**Output**

```
['ctx', 'task']
```

#### <font color='#c2410c'>Code Explanation</font>

- Context travels with task.

> <font color='green'>**Result**</font> task and ctx keys.

### <font color='purple'>Quiz 4</font>

**Question:** Handoff must carry?

**Options:**
- A) Task context
- B) Only color
- C) Only font
- D) Only bin

**Correct Answer:** A

**Explanation:**
- **A)** Context required.
- **B)** Color cosmetic.
- **C)** Font cosmetic.
- **D)** Bin is histogram.
## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did monolith fail?**</font>

Yes: supervisor team separates rx and courier paths.

> <font color="red">**🎯 Instructor Note**</font> Poll: **team**.

```python
print("graph", 2)
```

**Output**

```
graph 2
```

#### <font color='#c2410c'>Code Explanation</font>

- Closing cell wraps the desk state.

### <font color='green'>Outcome</font>

| Stage | Risk | Mitigation |
|:--|:--|:--|
| Prompt | Drift | Template |
| Retrieval | Miss | Chunk overlap |
| Agent | Loop | Max steps |

> <font color='green'>**Therefore,**</font> Draw graph, branch, supervise, hand off with context.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Construct an agent graph with nodes and edges in LangGraph | Graph built with nodes and edges. |
| Implement a conditional route that sends a run down a different branch | Conditional branch chosen. |
| Select a single agent or a multi-agent team, justifying by the count of independent subtasks | Team when subtasks independent. |
| Build a multi-agent team where a supervisor delegates subtasks to specialist agents | Supervisor delegates. |
| Configure the handoff between two agents so context passes with the task | Handoff passes context. |
| **Practical value** | Customers reach the right specialist without mash-up replies. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
