# <font color='#1d4ed8'>Lecture Script: From Chains to Tool-Calling Agents</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Agent vs call | Describe what makes a system an agent rather than a single LLM call<br>Compare a fixed chain with an agent loop by who decides the next step | 30 |
| 2 | Pick pattern | Classify a task as suited to a single prompt, a fixed chain or an agent loop | 28 |
| 3 | Tool selection | Describe how an agent selects one tool from several offered to it | 32 |
| 4 | Tool registry | Build a tool registry exposing several Python functions to an agent | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 3 builds Python registry dict.

---
## <font color='blue'>Scenario</font>

**Zerodha-style** research desk chooses prompt vs chain vs agent per question.

> <font color="red">**🎯 Instructor Note**</font> Zerodha is framing only.

---

## <font color='blue'>Problem Statement</font>

A fixed three-step chain always called the price tool even for text-only FAQs.

> <font color='purple'>**What makes an agent, when to pick chains, and how does a tool registry expose functions?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Who picks the next step in an agent loop: **human**, **model**, or **CSV**?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab** with `data/mock_gemini.py` and **Google AI Studio** **gemini** in production.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | agent loop | Dynamic steps |
| 2 | chain | Fixed order |
| 3 | tool pick | Model chooses |
| 4 | registry | Name to function |

---
## <font color='blue'>How: Walking Through Research Desk</font>

```mermaid
flowchart LR
    A["Topic 1<br>Agent idea"] --> B["Topic 2<br>Chain vs agent"]
    B --> C["Topic 3<br>Tools"]
    C --> D["Topic 4<br>Registry"]
    D --> E["Closing<br>Ready rows"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Agent Definition</font> `30 min`

> <font color='purple'>**More than one call?**</font>

### <font color='green'>Example: data ready</font>

> <font color='purple'>**Mock present?**</font>

```python
from pathlib import Path
print("data/mock_gemini.py", Path("data/mock_gemini.py").exists())
```

**Output**

```
data/mock_gemini.py True
```

#### <font color='#c2410c'>Code Explanation</font>

- Upload `data/` before running tools.

> <font color='green'>**Result**</font> Exists flag prints.

### <font color='green'>Example: steps</font>

> <font color='purple'>**Agent?**</font>

```python
steps=["think","tool","answer"]
print("agent" if len(steps)>1 else "single")
```

**Output**

```
agent
```

#### <font color='#c2410c'>Code Explanation</font>

- Multiple decisions imply agent loop.

> <font color='green'>**Result**</font> Agent label prints.

### <font color='purple'>Quiz 1</font>

**Question:** Agent loop decides?

**Options:**
- A) Next action
- B) Only color
- C) File hash
- D) Bin width

**Correct Answer:** A

**Explanation:**
- **A)** Dynamic next step.
- **B)** Color irrelevant.
- **C)** Hash unrelated.
- **D)** Bins are for charts.
## <font color='blue'>Topic 2: Chain vs Agent</font> `28 min`

> <font color='purple'>**Fixed order?**</font>

### <font color='green'>Example: chain</font>

> <font color='purple'>**Fixed steps?**</font>

```python
chain=["fetch","summarize"]
print(chain[1])
```

**Output**

```
summarize
```

#### <font color='#c2410c'>Code Explanation</font>

- Chain order is preset.

> <font color='green'>**Result**</font> Second step name prints.

### <font color='purple'>Quiz 2</font>

**Question:** Chain suits?

**Options:**
- A) Stable recipe
- B) Unknown tool count
- C) Random labels
- D) Empty CSV

**Correct Answer:** A

**Explanation:**
- **A)** Stable flows fit chains.
- **B)** Unknown tools need agent.
- **C)** Labels need design.
- **D)** Empty CSV is invalid.
## <font color='blue'>Topic 3: Tool Selection</font> `32 min`

> <font color='purple'>**Several tools?**</font>

### <font color='green'>Example: registry lookup</font>

> <font color='purple'>**Tool name?**</font>

```python
def price(t): return 100
tools={"price":price}
choice="price"
print(tools[choice]("T"))
```

**Output**

```
100
```

#### <font color='#c2410c'>Code Explanation</font>

- Registry maps name to callable.

> <font color='green'>**Result**</font> Function runs.

### <font color='purple'>Quiz 3</font>

**Question:** Registry exposes?

**Options:**
- A) Callable functions
- B) Only PNG
- C) SQL schema
- D) Loss curve

**Correct Answer:** A

**Explanation:**
- **A)** Functions are callable.
- **B)** PNG not enough.
- **C)** Schema is separate.
- **D)** Loss is training.
## <font color='blue'>Topic 4: Build Registry</font> `20 min`

> <font color='purple'>**Multiple tools?**</font>

### <font color='green'>Example: two tools</font>

> <font color='purple'>**Count?**</font>

```python
def a(): return 1
def b(): return 2
reg={"a":a,"b":b}
print(len(reg))
```

**Output**

```
2
```

#### <font color='#c2410c'>Code Explanation</font>

- Several Python functions registered.

> <font color='green'>**Result**</font> Two tools.

### <font color='purple'>Quiz 4</font>

**Question:** Task with unknown steps needs?

**Options:**
- A) Agent
- B) Histogram
- C) LEFT JOIN
- D) PCA

**Correct Answer:** A

**Explanation:**
- **A)** Agent loops handle unknown paths.
- **B)** Histogram visualizes.
- **C)** Join merges tables.
- **D)** PCA reduces columns.
## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did the chain misfire?**</font>

Yes: agent loop should pick tools per question.

> <font color="red">**🎯 Instructor Note**</font> Poll: **model**.

```python
print("registry", 2)
```

**Output**

```
registry 2
```

#### <font color='#c2410c'>Code Explanation</font>

- Closing cell wraps the desk state.

### <font color='green'>Outcome</font>

| Stage | Risk | Mitigation |
|:--|:--|:--|
| Prompt | Drift | Template |
| Retrieval | Miss | Chunk overlap |
| Agent | Loop | Max steps |

> <font color='green'>**Therefore,**</font> Classify tasks, expose tools, let the loop choose names.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Describe what makes a system an agent rather than a single LLM call | Agent decides multiple steps. |
| Compare a fixed chain with an agent loop by who decides the next step | Chain order fixed. |
| Classify a task as suited to a single prompt, a fixed chain or an agent loop | Tasks map to prompt chain or agent. |
| Describe how an agent selects one tool from several offered to it | Model picks tool name. |
| Build a tool registry exposing several Python functions to an agent | Registry exposes callables. |
| **Practical value** | Research bots skip useless price calls on text questions. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
