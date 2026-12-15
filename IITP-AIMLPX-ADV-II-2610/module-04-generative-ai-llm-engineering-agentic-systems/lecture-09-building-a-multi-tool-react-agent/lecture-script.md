# <font color='#1d4ed8'>Lecture Script: Building a Multi-Tool ReAct Agent</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Read the trace | Trace a ReAct loop through its thought, action and observation steps<br>Explain how a tool's result re-enters the prompt on the next iteration | 30 |
| 2 | Run one loop | Implement a ReAct loop that calls a tool and feeds the observation back | 30 |
| 3 | Carry memory | Implement short-term memory carrying conversation state across agent turns | 28 |
| 4 | Framework roles | Configure the tool set and role assigned to an agent in a framework | 22 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 2 executes thought-action-observation once; Topic 3 stores **120** ledger splits in memory lists.

---
## <font color='blue'>Scenario</font>

**Before / after:** A **CRED-style** bill-split bot either guesses splits or calls the ledger tool each turn.

- **120** friend expenses in `data/split_ledger.csv`
- Production wiring uses **LangChain** tool concepts; Colab simulates the loop with `mock_gemini`

> <font color="red">**🎯 Instructor Note**</font> CRED is framing only. Upload `data/` to **Google Colab**.

---

## <font color='blue'>Problem Statement</font>

The bot answered from memory and sent wrong rupee amounts to **three** friends on a **900** rupee dinner without ever calling `ledger_split`.

> <font color='purple'>**How do ReAct traces, observations in prompts, tool loops, and short-term memory keep splits aligned with the ledger?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Tool observations should return to the **prompt**, the **kernel binary**, or a **PNG file**?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab**, Python lists for memory, **LangChain** agent configuration ideas, and `data/mock_gemini.py` standing in for **Google Gemini**.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | thought, action, observation | Name ReAct steps |
| 2 | `chat` ACTION line | Parse tool calls |
| 3 | while loop | Repeat until answer |
| 4 | messages list | Short-term memory |

---
## <font color='blue'>How: Walking Through Bill Split</font>

```mermaid
flowchart LR
    A["Topic 1<br>Trace"] --> B["Topic 2<br>Loop"]
    B --> C["Topic 3<br>Memory"]
    C --> D["Topic 4<br>Framework"]
    D --> E["Closing<br>Ready rows"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Trace Thought, Action, Observation</font> `30 min`

> <font color='purple'>**What three labels appear in every ReAct turn?**</font>

You already call **Google Gemini** with structured prompts. ReAct adds explicit **thought** and **action** lines before the model speaks again.

### <font color='green'>Example: ledger rows</font>

> <font color='purple'>**How many splits are logged?**</font>

We load the split ledger CSV to anchor later ReAct examples on real row counts.

```python
import csv
from pathlib import Path
splits = list(csv.DictReader(Path("data/split_ledger.csv").open()))
print("ledger_rows", len(splits))
```

**Output**

```
ledger_rows 120
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 3** loads **120** CSV rows.
- **Line 4** prints the count used later.

> <font color='green'>**Result**</font> **120** ledger rows load.

### <font color='green'>Example: order the trace</font>

> <font color='purple'>**Which step sits in the middle?**</font>

```python
react_steps = ["thought", "action", "observation"]
print(react_steps[0], react_steps[1], react_steps[2])
```

**Output**

```
thought action observation
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** lists the three canonical ReAct stages.
- **Line 2** prints them in order.

> <font color='green'>**Result**</font> Thought, action, observation print in sequence.

### <font color='purple'>Quiz 1</font>

**Question:** The observation step carries?

**Options:**
- A) Tool output back to the model
- B) Only chart dpi
- C) SQL schema
- D) Git remote url

**Correct Answer:** A

**Explanation:**
- **A)** Observations are tool results.
- **B)** dpi is visualization.
- **C)** Schema is database.
- **D)** Git hosts code.
#### <font color='#c2410c'>Logic Explanation: observation flow</font>

- Thought text is for mentors and logs; action text triggers the tool executor.
- Observation text must be copied into the next user or tool message so the model cannot guess.

### <font color='green'>Example: max split amount</font>

> <font color='purple'>**What is the largest amount_inr in the ledger sample?**</font>

```python
amounts = [int(r["amount_inr"]) for r in splits]
print("max_inr", max(amounts))
```

**Output**

```
max_inr 2373
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** builds a list of integers from the **120** ledger rows.
- **Line 2** prints the maximum dinner total that stress-tests the split tool.

> <font color='green'>**Result**</font> The ledger contains realistic large tickets mentors can use in story telling.

## <font color='blue'>Topic 2: Implement One ReAct Iteration</font> `30 min`

> <font color='purple'>**How does the tool result re-enter the prompt?**</font>

One ReAct loop is thought, then action, then observation. The action line names the tool; your code runs it and writes the observation into memory. The next model call sees that observation as if it were chat history.

### <font color='green'>Example: parse action</font>

> <font color='purple'>**What prefix does the mock action line use?**</font>

We ask the mock for a thought-action style line and read its first token.

```python
import os
os.environ["GEMINI_KEY"] = "ixigo-campus-demo-2610"
from mock_gemini import chat
text = chat("g", [{"role": "user", "content": "thought then action ledger"}], 0)["text"]
print("action_line", text.split()[0])
```

**Output**

```
action_line THOUGHT
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 4** asks the mock for a thought-action style reply.
- **Line 5** prints the first token of that line.

> <font color='green'>**Result**</font> The first token shows the model chose an action stage.

### <font color='green'>Example: ledger tool</font>

> <font color='purple'>**What observation dict prints for 900 rupees?**</font>

```python
def ledger_split(total_inr):
    return {"each": round(total_inr / 3, 2)}
obs = ledger_split(900)
print("observation", obs)
```

**Output**

```
observation {'each': 300.0}
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1 to 2** emulate the ledger tool dividing by three friends.
- **Line 3** prints the observation payload.

> <font color='green'>**Result**</font> Each friend share prints near **300.0** rupees.

### <font color='purple'>Quiz 2</font>

**Question:** A ReAct loop should stop when?

**Options:**
- A) The model can answer without another tool
- B) The PNG exports
- C) The CSV renames itself
- D) The kernel upgrades

**Correct Answer:** A

**Explanation:**
- **A)** Stop when no tool is needed.
- **B)** PNG export is unrelated.
- **C)** CSV names are static.
- **D)** Kernel upgrades are ops.
<p align="center"><img src="images/02_memory_turns.png" alt="Bar chart of memory length after each ReAct turn appends observations" width="900"></p>
### <font color='green'>Extending it: feed observation string</font>

> <font color='purple'>**How does the observation look in the next prompt?**</font>

```python
prompt = "OBS: " + str(obs)
print(prompt[:20])
```

**Output**

```
OBS: {'each': 300.0}
```

> <font color='green'>**Result**</font> Prefixing `OBS:` makes tool output easy to spot inside the resent messages list.

## <font color='blue'>Topic 3: Short-Term Memory Across Turns</font> `28 min`

> <font color='purple'>**Where do prior observations live between iterations?**</font>

The API still forgets old turns unless you resend them. Store each observation in a list of message dicts. Append after every tool run so the next thought step knows what already happened.

### <font color='green'>Example: append observations</font>

> <font color='purple'>**How many memory rows after two turns?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect `memory_len 2`.

We append two fake observations into a memory list like chat history.

```python
turn = 0
memory = []
while turn < 2:
    memory.append({"role": "assistant", "content": f"obs {obs}"})
    turn += 1
print("turns", turn, "memory_len", len(memory))
```

**Output**

```
turns 2 memory_len 2
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1 to 4** append observation text into a `memory` list each loop.
- **Line 5** prints turn count and memory length.

> <font color='green'>**Result**</font> Two memory rows store observations for the next prompt.

### <font color='purple'>Quiz 3</font>

**Question:** Short-term memory is usually stored as?

**Options:**
- A) A growing messages list
- B) Only a histogram bin
- C) A SQL view
- D) A matplotlib axis

**Correct Answer:** A

**Explanation:**
- **A)** Messages lists carry prior turns.
- **B)** Histograms summarize numbers.
- **C)** SQL views are databases.
- **D)** Axes plot charts.
### <font color='green'>Example: ledger row count check</font>

> <font color='purple'>**Do we still have 120 splits after memory loop?**</font>

```python
print("splits", len(splits), "memory", len(memory))
```

**Output**

```
splits 120 memory 2
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** confirms the ledger list was not mutated when memory grew.
- Short-term memory should append messages, not delete business data.

> <font color='green'>**Result**</font> **120** splits remain while memory holds prior observations.

## <font color='blue'>Topic 4: Tool Set and Role in Framework</font> `22 min`

> <font color='purple'>**What strings does LangChain-style config need?**</font>

Framework configs need a role string and a tool name list. The role tells the model its job title on the split desk. Tool names must match the registry keys exactly.

### <font color='green'>Example: role and tools</font>

> <font color='purple'>**What role name and tool count print?**</font>

We set a role string and tool name list the way a framework config expects.

```python
agent_role = "bill_split_helper"
tool_names = ["ledger_split", "remind_friend"]
print(agent_role, len(tool_names))
```

**Output**

```
bill_split_helper 2
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** sets human-readable agent role text.
- **Line 2** lists allowed tool names.
- **Line 3** prints both for framework config.

> <font color='green'>**Result**</font> Role string and tool count print for supervisors.

### <font color='purple'>Quiz 4</font>

**Question:** A framework agent needs at minimum?

**Options:**
- A) Named tools and a role
- B) Only pie chart colors
- C) Only a git tag
- D) Only font size

**Correct Answer:** A

**Explanation:**
- **A)** Tools and role configure agents.
- **B)** Colors decorate charts.
- **C)** Git tags versions.
- **D)** Font size is CSS.
#### <font color='#c2410c'>Logic Explanation: framework mapping</font>

- LangChain-style agents read the same role string you print in Colab.
- Tool names in framework config must match registry keys from the prior session.

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did skipping the ledger tool cause wrong splits?**</font>

Yes: observations from `ledger_split` must return inside the `memory` list before the model answers, especially on **900** rupee tickets drawn from **120** logged rows.

> <font color="red">**🎯 Instructor Note**</font> Poll answer: observations return to the **prompt** via the messages list.

```python
print("react_memory", len(memory), "ledger_rows", len(splits))
```

**Output**

```
react_memory 2 ledger_rows 120
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** prints memory length and ledger row count for poll reveal.

### <font color='green'>Outcome</font>

| Step | Risk | Mitigation |
|:--|:--|:--|
| Thought | Skipping tools | Log action lines |
| Action | Wrong tool | Registry names |
| Observation | Not resent | Append to memory |
| Memory | Lost context | Resend messages list |

> <font color='green'>**Therefore,**</font> Trace ReAct, run tools once, append observations, then configure role and tools.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Trace a ReAct loop through its thought, action and observation steps | Traces list thought, action, observation in order. |
| Explain how a tool's result re-enters the prompt on the next iteration | Tool output becomes the observation string. |
| Implement a ReAct loop that calls a tool and feeds the observation back | A while loop can repeat until an answer is ready. |
| Implement short-term memory carrying conversation state across agent turns | Lists store short-term memory across turns. |
| Configure the tool set and role assigned to an agent in a framework | Framework config names tools and a role string. |
| **Practical value** | Friends receive ledger-backed amounts instead of guesses. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
