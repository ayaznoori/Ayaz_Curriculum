# <font color='#1d4ed8'>Lecture Script: Agent Graphs and Teams in LangGraph</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Nodes and edges | Construct an agent graph with nodes and edges in LangGraph<br>Implement a conditional route that sends a run down a different branch | 32 |
| 2 | Pick team shape | Select a single agent or a multi-agent team, justifying by the count of independent subtasks | 30 |
| 3 | Supervisor delegates | Build a multi-agent team where a supervisor delegates subtasks to specialist agents | 30 |
| 4 | Handoff bundle | Configure the handoff between two agents so context passes with the task | 18 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 3 routes **120** tickets; Topic 4 passes `task` and `ctx` keys on handoff.

---
## <font color='blue'>Scenario</font>

| Routing desk | **Lenskart-style** post-order support |
| Tickets | **120** rows in `data/ops_tickets.csv` |
| Paths | Prescription parsing vs courier tracking vs both |
| Runtime | **LangGraph** nodes with conditional edges in production Colab demos |

> <font color="red">**🎯 Instructor Note**</font> Lenskart is framing only. Use **LangGraph** vocabulary for nodes, edges, and branches.

---

## <font color='blue'>Problem Statement</font>

One monolithic agent answered prescription questions with courier tracking text, confusing **22** customers who filed both-type tickets in the same hour.

> <font color='purple'>**How do graphs, conditional edges, supervisor teams, and handoffs route independent subtasks?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Two independent subtasks on one ticket need a **single** agent or a **team**?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab**, **LangGraph** graph ideas, and **Google AI Studio (Gemini API free tier)** for specialist replies via `mock_gemini`.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | nodes, edges list | Draw graph shape |
| 2 | ticket `kind` counts | Choose solo vs team |
| 3 | supervisor route string | Delegate to specialists |
| 4 | handoff dict | Pass task plus context |

---
## <font color='blue'>How: Walking Through Ops Graph</font>

```mermaid
flowchart LR
    A["Topic 1<br>Graph"] --> B["Topic 2<br>Team choice"]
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

## <font color='blue'>Topic 1: Graph Nodes and Conditional Edges</font> `32 min`

> <font color='purple'>**How does a run walk from start to end?**</font>

A LangGraph run is a walk through nodes connected by edges. Some edges always fire; others fire only when a condition is true. You draw the map first, then code each node as a small function.

### <font color='green'>Example: ticket load</font>

> <font color='purple'>**How many ops tickets?**</font>

We load ops tickets from CSV before drawing the graph walk.

```python
import csv
from pathlib import Path
tickets = list(csv.DictReader(Path("data/ops_tickets.csv").open()))
print("tickets", len(tickets))
```

**Output**

```
tickets 120
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 3** loads **`data/ops_tickets.csv`**.
- **Line 4** prints **120** rows.

> <font color='green'>**Result**</font> **120** tickets are ready to route.

### <font color='green'>Example: list edges</font>

> <font color='purple'>**How many edges are wired?**</font>

```python
edges = [("start", "route"), ("route", "rx"), ("route", "courier"), ("rx", "end"), ("courier", "end")]
print("edges", len(edges))
```

**Output**

```
edges 5
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** names start, route, specialists, and end nodes.
- **Line 2** prints edge count.

> <font color='green'>**Result**</font> Five edges define the teaching graph.

### <font color='green'>Extending it: conditional branch</font>

> <font color='purple'>**Which node follows a pure rx ticket?**</font>

```python
kind = tickets[0]["kind"]
next_node = "rx" if kind == "rx" else "courier" if kind == "courier" else "supervisor"
print("branch", next_node)
```

**Output**

```
branch supervisor
```

> <font color='green'>**Result**</font> Branch prints `rx` when `kind` is rx.

### <font color='purple'>Quiz 1</font>

**Question:** A conditional edge sends a run?

**Options:**
- A) Down one branch based on state
- B) To a random GPU
- C) To git history
- D) To a loss curve

**Correct Answer:** A

**Explanation:**
- **A)** Branches depend on ticket kind.
- **B)** GPU is hardware.
- **C)** Git stores code.
- **D)** Loss curves train models.
#### <font color='#c2410c'>Logic Explanation: graph vocabulary</font>

- Nodes are functions or agents; edges are allowed transitions.
- Conditional edges read state such as `kind` before picking the next node.

### <font color='green'>Example: list node names</font>

> <font color='purple'>**Which nodes appear as edge endpoints?**</font>

```python
nodes = sorted({n for e in edges for n in e})
print("nodes", nodes)
```

**Output**

```
nodes ['courier', 'end', 'route', 'rx', 'start']
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** collects unique node names from the edge list.
- **Line 2** prints the routing vocabulary mentors draw on the whiteboard.

> <font color='green'>**Result**</font> Nodes `courier`, `end`, `route`, `rx`, and `start` appear in the teaching graph.

## <font color='blue'>Topic 2: Single Agent Versus Team</font> `30 min`

> <font color='purple'>**When are two specialists cheaper than one monolith?**</font>

One big agent must learn every skill at once. Two specialists each handle rx or courier work with shorter prompts. Teams cost an extra routing step but make fewer wrong tool picks.

### <font color='green'>Example: count kinds</font>

> <font color='purple'>**How many rx, courier, and both tickets?**</font>

We tally rx, courier, and both kinds to see when teams help.

```python
from collections import Counter
c = Counter(t["kind"] for t in tickets)
print("rx", c["rx"], "courier", c["courier"], "both", c["both"])
```

**Output**

```
rx 44 courier 54 both 22
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** tallies the `kind` column across all tickets.
- **Line 2** prints the three counts.

> <font color='green'>**Result**</font> Counts print rx **44**, courier **54**, both **22**.

### <font color='purple'>Quiz 2</font>

**Question:** A ticket with two independent subtasks should use?

**Options:**
- A) A team with routing
- B) A single prompt with no tools
- C) Only a histogram
- D) Only SQL aliases

**Correct Answer:** A

**Explanation:**
- **A)** Teams separate concerns.
- **B)** Single prompt mixes tasks.
- **C)** Histograms visualize.
- **D)** Aliases rename SQL columns.
<p align="center"><img src="images/02_supervisor_load.png" alt="Bar chart of 120 Lenskart-style tickets split by rx courier and both kinds" width="900"></p>
#### <font color='#c2410c'>Logic Explanation: team sizing</font>

- Use one agent when subtasks share context and tools.
- Use a supervisor team when at least two specialists keep different tools.

## <font color='blue'>Topic 3: Supervisor Delegation</font> `30 min`

> <font color='purple'>**Which specialist name should run next?**</font>

The supervisor reads the ticket kind and picks rx_parser or courier_bot. That choice is one graph edge, not a long chat. Wrong routing wastes a tool call, so the label must be explicit.

### <font color='green'>Example: supervisor choice</font>

> <font color='purple'>**Which specialist token prints?**</font>

We ask the mock supervisor which specialist name to route to.

```python
import os
os.environ["GEMINI_KEY"] = "ixigo-campus-demo-2610"
from mock_gemini import chat
route = chat("g", [{"role": "user", "content": "route rx ticket"}], 0)["text"]
print(route.split()[-1])
```

**Output**

```
rx_parser
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 4** asks the mock to route an rx ticket.
- **Line 5** prints the last token as specialist id.

> <font color='green'>**Result**</font> Supervisor text ends with an rx specialist name.

### <font color='purple'>Quiz 3</font>

**Question:** The supervisor role primarily?

**Options:**
- A) Delegates subtasks to specialists
- B) Trains random forests
- C) Formats CSV commas
- D) Sets matplotlib dpi

**Correct Answer:** A

**Explanation:**
- **A)** Delegation is the supervisor job.
- **B)** Forests are ML models.
- **C)** CSV commas are syntax.
- **D)** dpi is image resolution.
### <font color='green'>Extending it: route both-type tickets</font>

> <font color='purple'>**Where should a both-kind ticket go first?**</font>

```python
both = next(t for t in tickets if t["kind"] == "both")
print("supervisor_for", both["kind"])
```

**Output**

```
supervisor_for both
```

> <font color='green'>**Result**</font> Both-type tickets should hit the supervisor node before specialists run.

## <font color='blue'>Topic 4: Handoff Context Bundle</font> `18 min`

> <font color='purple'>**What travels with the subtask?**</font>

A handoff bundle is a tiny dict the supervisor passes downstream. It carries the task name plus any ids the specialist needs. Without it the second agent starts blind.

### <font color='green'>Example: handoff keys</font>

> <font color='purple'>**Which keys are in the bundle?**</font>

We build a handoff dict with task and context keys.

```python
bundle = {"task": "courier", "ctx": "PNR AB12CD"}
print(sorted(bundle.keys()))
```

**Output**

```
['ctx', 'task']
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** builds a dict with task name and context string.
- **Line 2** prints sorted keys.

> <font color='green'>**Result**</font> Keys `ctx` and `task` travel together.

### <font color='purple'>Quiz 4</font>

**Question:** Handoffs must include?

**Options:**
- A) Task label and context text
- B) Only font color
- C) Only image width
- D) Only learning rate

**Correct Answer:** A

**Explanation:**
- **A)** Context must cross agents.
- **B)** Font color is cosmetic.
- **C)** Image width is layout.
- **D)** Learning rate is training.
### <font color='green'>Example: handoff payload size</font>

> <font color='purple'>**How many keys travel in the handoff dict?**</font>

```python
payload = {"task": "courier", "ctx": "PNR AB12CD", "ticket_id": "T001"}
print("keys", len(payload))
```

**Output**

```
keys 3
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** adds a ticket id to the handoff bundle mentors inspect in logs.
- **Line 2** prints key count so learners do not drop context fields.

> <font color='green'>**Result**</font> Three keys travel together so courier bots keep PNR text intact.

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did the monolith mash prescriptions and courier tracking?**</font>

Yes: **22** both-type tickets need a supervisor team, conditional edges, and handoff bundles—not one blended prompt.

> <font color="red">**🎯 Instructor Note**</font> Poll answer: use a **team** when subtasks are independent.

```python
print("graph_edges", len(edges), "tickets", len(tickets))
```

**Output**

```
graph_edges 5 tickets 120
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** prints edge and ticket counts.

### <font color='green'>Outcome</font>

| Piece | Risk | Mitigation |
|:--|:--|:--|
| Graph | Unclear flow | Name nodes and edges |
| Branch | Wrong specialist | Route on `kind` |
| Supervisor | Overload one agent | Delegate |
| Handoff | Lost PNR context | Pass `ctx` key |

> <font color='green'>**Therefore,**</font> Draw the graph, branch on ticket kind, supervise specialists, and hand off context.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Construct an agent graph with nodes and edges in LangGraph | Edges connect start, route, specialists, and end. |
| Implement a conditional route that sends a run down a different branch | Conditional routes depend on ticket kind. |
| Select a single agent or a multi-agent team, justifying by the count of independent subtasks | Counters justify teams when many kinds appear. |
| Build a multi-agent team where a supervisor delegates subtasks to specialist agents | Supervisor text picks specialist ids. |
| Configure the handoff between two agents so context passes with the task | Handoff dicts carry task and context keys. |
| **Practical value** | Customers reach rx or courier bots without blended nonsense. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
