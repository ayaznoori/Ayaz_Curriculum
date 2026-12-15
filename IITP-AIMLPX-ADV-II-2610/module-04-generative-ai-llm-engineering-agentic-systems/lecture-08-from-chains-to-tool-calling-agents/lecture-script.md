# <font color='#1d4ed8'>Lecture Script: From Chains to Tool-Calling Agents</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Agent vs single call | Describe what makes a system an agent rather than a single LLM call<br>Compare a fixed chain with an agent loop by who decides the next step | 32 |
| 2 | Classify the pattern | Classify a task as suited to a single prompt, a fixed chain or an agent loop | 26 |
| 3 | Pick a tool name | Describe how an agent selects one tool from several offered to it | 34 |
| 4 | Wire the registry | Build a tool registry exposing several Python functions to an agent | 18 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 3 spends time on registry lookup; Topic 2 classifies all 120 desk rows.

---
## <font color='blue'>Scenario</font>

**Story:** A **Zerodha Coin-style** research desk logs **120** investor questions in `data/desk_questions.csv` before the Monday note goes out.

- **42** rows suit a single prompt, **41** suit a fixed chain, **37** need an agent loop
- **78** tickets call an external tool; the rest are prose-only rewrites
- **Single risk:** a fixed chain called the price tool on glossary tickets and wasted quota

> <font color="red">**🎯 Instructor Note**</font> Zerodha is framing only; all 120 rows are invented. Upload `data/` to **Google Colab** before Topic 1.

---

## <font color='blue'>Problem Statement</font>

Analyst Meera hard-coded `fetch_price` as step two for every question. On **42** prose-only tickets the desk burned API calls and still returned Nifty digits beside FAQ definitions.

> <font color='purple'>**What makes an agent different from one call, when do chains beat loops, and how does a registry expose Python tools?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Who picks the next step in an agent loop: **human**, **model**, or **CSV column**?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab** with uploaded `data/mock_gemini.py`, `data/desk_questions.csv`, and **Google AI Studio (Gemini API free tier)** in production.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | message list length, step trace | See multi-step vs single-shot |
| 2 | `pattern` column counts | Label prompt, chain, or agent |
| 3 | `chat`, tool name string | Model names one tool |
| 4 | `dict` of callables | Registry maps name to function |

---
> <font color="red">**🎯 Instructor Note**</font> Upload the entire `data/` folder before the setup cell. Run the cell once; all topics reuse the same namespace.

```python
import os
os.environ.setdefault("GEMINI_KEY", "ixigo-campus-demo-2610")
from pathlib import Path
print("mock", Path("data/mock_gemini.py").is_file())
```

**Output**

```
mock True
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** loads the campus demo key you used in **LLM API Calls, Keys and Templates**.
- **Line 4** confirms `mock_gemini.py` uploaded before any tool call.

> <font color='green'>**Result**</font> Mock helper is on the path for Topics 3 and 4.

---

## <font color='blue'>How: Walking Through the Research Desk</font>

```mermaid
flowchart LR
    A["Topic 1<br>Agent vs call"] --> B["Topic 2<br>Classify"]
    B --> C["Topic 3<br>Tool pick"]
    C --> D["Topic 4<br>Registry"]
    D --> E["Closing<br>Ready rows"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Agent Loop Versus One Call</font> `32 min`

> <font color='purple'>**How many decisions sit between the user question and the final answer?**</font>

Last session you read `messages` and `temperature` on a **Google Gemini** chat request. An agent still uses those fields, but it may append new turns after a tool runs.

### <font color='green'>Example: load the desk log</font>

> <font color='purple'>**How many labelled questions are in the CSV?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect `desk_rows 120` after upload.

We load the desk CSV so every later example uses the same one hundred twenty rows.

```python
import csv
from pathlib import Path
rows = list(csv.DictReader(Path("data/desk_questions.csv").open()))
print("desk_rows", len(rows))
```

**Output**

```
desk_rows 120
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** opens `data/desk_questions.csv` from the uploaded folder.
- **Line 3** builds a list of dictionaries, one per investor ticket.
- **Line 4** prints the row count so every later topic uses the same **120** tickets.

> <font color='green'>**Result**</font> **120** desk rows are in memory for the rest of the notebook.

### <font color='green'>Example: count agent steps</font>

> <font color='purple'>**When does a trace count as an agent?**</font>

```python
agent_trace = ["plan", "tool", "answer"]
print("steps", len(agent_trace), "agent" if len(agent_trace) > 1 else "single")
```

**Output**

```
steps 3 agent
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** names three stages: plan, tool call, and answer.
- **Line 2** prints the step count and labels the run `agent` when more than one decision appears.

> <font color='green'>**Result**</font> Three steps print and the label `agent` confirms a loop, not a one-shot completion.

### <font color='green'>Extending it: who fixes chain order</font>

> <font color='purple'>**Who chose the second chain step?**</font>

```python
chain_steps = ["fetch", "summarize"]
print("chain_next", chain_steps[1], "fixed_by", "author")
```

**Output**

```
chain_next summarize fixed_by author
```

> <font color='green'>**Result**</font> The author list `chain_steps` shows chains are frozen at build time.

### <font color='purple'>Quiz 1</font>

**Question:** Who chooses the next step in an agent loop?

**Options:**
- A) The CSV file on disk
- B) The language model at runtime
- C) The matplotlib chart
- D) The Colab kernel version

**Correct Answer:** B

**Explanation:**
- **A)** A CSV supplies data, not control flow.
- **B)** The model picks the next action from context.
- **C)** Charts visualize results only.
- **D)** Kernel version is infrastructure.
#### <font color='#c2410c'>Logic Explanation: single call boundary</font>

- One user message and one assistant reply count as a single model decision.
- As soon as the runtime may call a tool and ask the model again, you are in agent territory.

### <font color='green'>Example: one-shot message list</font>

> <font color='purple'>**How many turns are in a single-shot request?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect `turns 1`.

```python
single = [{"role": "user", "content": "rewrite this disclaimer"}]
print("turns", len(single))
```

**Output**

```
turns 1
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** builds the smallest valid chat request for a prose rewrite.
- **Line 2** prints turn count **1**, which marks a prompt-only ticket.

> <font color='green'>**Result**</font> A single user turn confirms prompt-only routing for **42** rows in the desk file.

## <font color='blue'>Topic 2: Prompt, Chain, or Agent</font> `26 min`

> <font color='purple'>**Which pattern fits when the recipe is already known?**</font>

A one-shot prompt fits when the steps never change. A chain runs fixed steps in order without new choices. An agent loops until a tool says stop, which costs more calls but handles surprises.

### <font color='green'>Example: count patterns</font>

> <font color='purple'>**How many tickets per pattern label?**</font>

We count how many tickets were tagged prompt, chain, or agent in the teaching batch.

```python
from collections import Counter
c = Counter(r["pattern"] for r in rows)
print("prompt", c["prompt"], "chain", c["chain"], "agent", c["agent"])
```

**Output**

```
prompt 42 chain 41 agent 37
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** imports `Counter` to tally the `pattern` column.
- **Line 2** walks all **120** rows already loaded as `rows`.
- **Line 3** prints the three counts mentors use when routing work.

<p align="center"><img src="images/03_needs_tool_bar.png" alt="Bar chart of 120 desk tickets split by needs tool versus prose only" width="900"></p>
> <font color='green'>**Result**</font> Counts print as prompt **42**, chain **41**, agent **37**.

### <font color='green'>Extending it: tool-free tickets</font>

> <font color='purple'>**How many rows skip tools entirely?**</font>

```python
needs = sum(1 for r in rows if r["tool"] != "none")
print("needs_tool", needs)
```

**Output**

```
needs_tool 78
```

> <font color='green'>**Result**</font> **42** tickets are prose-only and should not trigger price tools.

<p align="center"><img src="images/01_pattern_mix.png" alt="01 pattern mix.png" width="900"></p>

### <font color='purple'>Quiz 2</font>

**Question:** A stable three-step ETL job should usually be modelled as what?

**Options:**
- A) Agent loop with open-ended stops
- B) Fixed chain with named steps
- C) Empty prompt
- D) Histogram binning

**Correct Answer:** B

**Explanation:**
- **A)** Agents help when paths are unknown.
- **B)** Chains encode known order explicitly.
- **C)** Empty prompts produce no work.
- **D)** Histograms summarize numbers only.
### <font color='green'>Example: spot-check one ticket</font>

> <font color='purple'>**What pattern does the first desk row carry?**</font>

```python
print(rows[0]["pattern"], rows[0]["tool"])
```

**Output**

```
agent glossary
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** reads the first dictionary in `rows` without reloading the CSV.
- Mentors compare this spot check to the `Counter` totals from the earlier cell.

> <font color='green'>**Result**</font> The first row prints its pattern and tool columns for manual inspection.

#### <font color='#c2410c'>Logic Explanation: classification rule of thumb</font>

- Choose **prompt** when the answer is pure language transformation.
- Choose **chain** when the steps are known in advance and never skip.
- Choose **agent** when the tool count depends on the question text.

### <font color='green'>Extending it: mis-tagged prompt rows</font>

> <font color='purple'>**How many prompt rows still name a tool?**</font>

```python
bad = sum(1 for r in rows if r["pattern"] == "prompt" and r["tool"] != "none")
print("prompt_tool_mismatch", bad)
```

**Output**

```
prompt_tool_mismatch 0
```

> <font color='green'>**Result**</font> A non-zero mismatch count is a signal to fix labels before wiring automation.

## <font color='blue'>Topic 3: Tool Selection From a List</font> `34 min`

> <font color='purple'>**How does the model name exactly one tool?**</font>

Tool calling means the model returns a tool name, not final prose. Your code runs that Python function and sends the result back as a new message. The registry lists valid names so the model cannot invent fake tools.

### <font color='green'>Example: mock tool line</font>

> <font color='purple'>**What tool name does the mock return?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect the word `glossary` in the tool line.

We ask the mock to return one tool line from a short tools list.

```python
import os
os.environ["GEMINI_KEY"] = "ixigo-campus-demo-2610"
from mock_gemini import chat
msg = chat("g", [{"role": "user", "content": "tools: pick one tool for glossary"}], 0)["text"]
print(msg)
```

**Output**

```
TOOL glossary
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1 to 2** load the campus demo key used in earlier Gemini cells.
- **Line 4** asks the mock to pick a tool for a glossary ticket.
- **Line 5** prints the tool label the agent loop would parse next.

> <font color='green'>**Result**</font> A `TOOL glossary` style line prints for FAQ-style wording.

### <font color='green'>Extending it: dispatch through registry</font>

> <font color='purple'>**What happens when the choice is glossary?**</font>

```python
def price(_t):
    return 24150.5
def glossary(word):
    return f"define {word}"
TOOLS = {"price": price, "glossary": glossary}
choice = "glossary"
print(TOOLS[choice]("alpha"))
```

**Output**

```
define alpha
```

> <font color='green'>**Result**</font> The registry returns a Python string from the `glossary` function without hard-coding Nifty fetches.

<p align="center"><img src="images/02_tool_vs_none.png" alt="02 tool vs none.png" width="900"></p>

### <font color='purple'>Quiz 3</font>

**Question:** An agent offered `price`, `glossary`, and `news` should pick tools how?

**Options:**
- A) Random shuffle each turn
- B) By matching question text to one name
- C) Always price first
- D) By PNG file size

**Correct Answer:** B

**Explanation:**
- **A)** Random picks waste quota.
- **B)** Selection should follow the user question intent.
- **C)** Always-price caused Meera's incident.
- **D)** Image size is unrelated.
### <font color='green'>Example: parse tool token</font>

> <font color='purple'>**Which tool name is encoded in the mock line?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect `picked glossary`.

```python
tool_line = "TOOL glossary"
print("picked", tool_line.split()[1])
```

**Output**

```
picked glossary
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** stores the model-facing tool line in plain text.
- **Line 2** splits on spaces and prints the tool name your executor will call.

> <font color='green'>**Result**</font> The token `glossary` is what the registry lookup must use as a dict key.

<p align="center"><img src="images/04_agent_share.png" alt="Bar chart showing 37 desk tickets tagged as agent loops" width="900"></p>
## <font color='blue'>Topic 4: Build the Tool Registry</font> `18 min`

> <font color='purple'>**How do several Python functions share one front door?**</font>

A registry is a dictionary from tool name to function. The agent front door reads the model pick and dispatches to the right callable. Every desk ticket shares the same three tools instead of three separate notebooks.

### <font color='green'>Example: count agent tickets</font>

> <font color='purple'>**How many rows already expect a loop?**</font>

We count agent-pattern rows that will need the shared registry on Monday.

```python
agent_calls = sum(1 for r in rows if r["pattern"] == "agent")
print("agent_ready", agent_calls)
```

**Output**

```
agent_ready 37
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** filters the in-memory `rows` list by `pattern == "agent"`.
- **Line 2** prints how many tickets need dynamic decisions before Monday.

> <font color='green'>**Result**</font> **37** tickets are tagged `agent` for the registry you built.

### <font color='purple'>Quiz 4</font>

**Question:** A registry dict maps tool names to what Python values?

**Options:**
- A) Callable functions
- B) Only matplotlib figures
- C) SQL primary keys
- D) Git commit hashes

**Correct Answer:** A

**Explanation:**
- **A)** Callables execute when the agent picks a name.
- **B)** Figures are outputs, not registry entries.
- **C)** SQL keys live in databases.
- **D)** Git hashes identify versions only.
### <font color='green'>Extending it: add a third tool</font>

> <font color='purple'>**How many registry entries after adding news?**</font>

```python
def news(_):
    return "headline ok"
TOOLS["news"] = news
print("tool_count", len(TOOLS))
```

**Output**

```
tool_count 3
```

> <font color='green'>**Result**</font> Three callable tools share one registry dict before the Monday note job runs.

#### <font color='#c2410c'>Logic Explanation: registry contract</font>

- Keys must match the tool names the model is allowed to speak.
- Values must be functions that accept the argument payload and return text or numbers.
- Keep the registry in one module so Colab uploads stay reproducible.

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did Meera's fixed chain waste quota on prose tickets?**</font>

Yes: **120** labelled rows show **41** chain-safe tickets but **42** prose-only rows should never call `price`, and **37** agent rows need the model—not the CSV—to pick the next tool.

> <font color="red">**🎯 Instructor Note**</font> Poll answer: the **model** chooses the next step; reveal after the Outcome table.

```python
print("registry_tools", len(TOOLS), "desk_rows", len(rows))
```

**Output**

```
registry_tools 3 desk_rows 120
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** prints registry size and desk row count so mentors can echo the poll numbers in chat.

### <font color='green'>Outcome</font>

| Stage | Risk | Mitigation |
|:--|:--|:--|
| Single prompt | Missing tools | Add agent loop |
| Fixed chain | Wrong tool order | Classify pattern first |
| Agent | Runaway loop | Cap steps and log tool names |
| Registry | Name drift | Keep dict keys stable |

> <font color='green'>**Therefore,**</font> Classify all **120** tickets, expose tools once, and let the agent pick names per question.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Describe what makes a system an agent rather than a single LLM call | More than one model decision marks an agent trace. |
| Compare a fixed chain with an agent loop by who decides the next step | Chains fix order; agents defer to the model. |
| Classify a task as suited to a single prompt, a fixed chain or an agent loop | Counters on `pattern` separate prompt, chain, and agent tickets. |
| Describe how an agent selects one tool from several offered to it | Mock Gemini returns a single tool name to parse. |
| Build a tool registry exposing several Python functions to an agent | `TOOLS` dict wires names to Python callables. |
| **Practical value** | Monday research notes skip pointless Nifty calls on glossary rewrites. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
