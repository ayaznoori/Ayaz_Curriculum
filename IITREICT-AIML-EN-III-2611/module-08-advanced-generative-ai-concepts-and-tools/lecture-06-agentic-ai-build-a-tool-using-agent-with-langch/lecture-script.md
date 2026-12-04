# <font color='#1d4ed8'>Lecture Script: Agentic AI: Build a Tool-Using Agent with LangChain</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Agent shape | Explain what an AI agent is and how it differs from a single LLM call<br>Describe the parts of an agent: planning, reasoning, tools, and memory | 30 |
| 2 | LangChain tools | Build a simple tool-using agent in Colab with LangChain from a guided notebook | 32 |
| 3 | Test the loop | Test the agent on a task and spot where its plan or tool use goes wrong | 28 |
| 4 | When to agent | Recognise tasks that suit an agent versus a single prompt, and where CrewAI fits for multi-agent work | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 2 on `StructuredTool` wiring; Topic 3 when the wrong tool name still returns JSON.

---

## <font color='blue'>Scenario</font>

Mentor Dev opens the **Paytm-style** campus merchant desk on a Monday stand-up. The invented export **`data/paytm_merchant_escalations.csv`** holds **120** tickets: tier, issue text, which tool a human would call, settlement id, rupee amount, days pending, ledger status, and six rows flagged for wrong-tool demos. The notebook reuses **`data/mock_langchain.py`** so every cell runs without billing a live model while still importing **`langchain_core.tools`**.

> <font color="red">**🎯 Instructor Note**</font> Paytm is only the setting; tickets are invented for teaching. Upload **`data/`** in **Google Colab**. Fixed review date **4 December 2026**. Install once: `!pip install langchain langchain-core pandas`.

---

## <font color='blue'>Problem Statement</font>

Dev pasted only the customer sentence into a chat box. The model guessed “settlement failed” for **STM0005** without reading the ledger, and a bronze-tier shop missed a same-day credit.

> <font color='purple'>**How do agent planning, tools, memory, and LangChain wiring beat a one-shot prompt on merchant tickets?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "For ticket **STM0005**, should the desk use **one prompt** or **a tool loop**?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab**, **pandas** on **`paytm_merchant_escalations.csv`**, **`langchain_core.tools.StructuredTool`**, and **`mock_langchain.py`** for offline runs. Last session you traced **RAG** retrieval into the prompt; the week before you combined chain-of-thought, few-shot, and injected policy rows on investor queries.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | `agent_parts`, `single_llm_reply` | Name the four agent pieces |
| 2 | `StructuredTool.from_function` | Bind ledger lookups |
| 3 | `run_tool_agent`, `force_wrong` | Run and stress-test the loop |
| 4 | `task_fit`, CrewAI idea | Pick agent versus prompt |

---
## <font color='blue'>How: Walking Through the Merchant Desk</font>

```mermaid
flowchart LR
    A["Topic 1<br>Agent shape"] --> B["Topic 2<br>LangChain tools"]
    B --> C["Topic 3<br>Test loop"]
    C --> D["Topic 4<br>When to agent"]
    D --> E["Closing<br>Ledger-safe reply"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Agent Shape</font> `30 min`

> <font color='purple'>**RAG retrieved policy text into the prompt. When the answer needs a live settlement row, what extra moving parts does an agent add?**</font>

### <font color='green'>Example: name the four agent parts</font>

> <font color='purple'>**Which labels describe planning, reasoning, tools, and memory on this desk?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect four keys, not three. Common wrong guess: only "tools" and "prompt".

```python
from mock_langchain import agent_parts, single_llm_reply
print(list(agent_parts().keys()))
print(single_llm_reply("Weekend UPI window?"))
```

**Output**

```
['planning', 'reasoning', 'tools', 'memory']
Weekend UPI settlements batch at 11 am IST.
```

#### <font color='#c2410c'>Code Explanation</font>

- `agent_parts` returns the four vocabulary words you will trace in every trace log.
- `single_llm_reply` is the one-shot path with no ledger call.

> <font color='green'>**Result**</font> Four part names print, then a static policy line with no tool observation.

<p align="center"><img src="images/01_true_tool_mix_bar.png" alt="Bar chart of settlement tool, refund tool, and single-prompt counts on 120 tickets" width="900"></p>

### <font color='green'>Extending it: plan steps on a delayed settlement</font>

> <font color='purple'>**For ticket T0001, does the plan mention a ledger row before the tool call?**</font>

```python
import pandas as pd
from mock_langchain import plan_steps
row = pd.read_csv("data/paytm_merchant_escalations.csv").query("ticket_id=='T0001'").iloc[0]
print(plan_steps(row["issue_text"])[0])
```

**Output**

```
reason: need live ledger row
```

> <font color='green'>**Result**</font> The first plan line states the need for live data, unlike the weekend FAQ path.

### <font color='green'>Extending it: single prompt versus tool ticket counts</font>

> <font color='purple'>**How many tickets need an agent loop versus a single prompt in this CSV?**</font>

```python
from mock_langchain import task_fit
texts = pd.read_csv("data/paytm_merchant_escalations.csv")["issue_text"]
agent_n = sum(task_fit(t) == "agent_loop" for t in texts)
single_n = sum(task_fit(t) == "single_prompt" for t in texts)
print(agent_n, single_n)
```

**Output**

```
86 34
```

> <font color='green'>**Result**</font> **86** tickets carry a settlement or refund id; **34** are policy-only FAQ lines.

> <font color='#b45309'>**Common mistake**</font> Treating every message that mentions "settlement" as a tool call. Without an **STM** id, the desk should stay on a single prompt.

### <font color='purple'>Quiz 1</font>

**Question:** How is an AI agent different from one LLM call on this desk?

**Options:**
- A) The agent can run a plan, call tools, and reuse memory across turns
- B) The agent always costs zero tokens
- C) The agent replaces pandas reads of the CSV
- D) The agent cannot read ticket text

**Correct Answer:** A

**Explanation:**
- **A)** Correct: multiple steps and tool observations.
- **B)** Tool loops often cost more tokens, not zero.
- **C)** You still load the CSV for ground truth.
- **D)** The agent starts from ticket text.

---

## <font color='blue'>Topic 2: LangChain Tools</font> `32 min`

> <font color='purple'>**Topic 1 named the parts. How do you bind settlement and refund lookups the LangChain way?**</font>

### <font color='green'>Example: build two StructuredTool objects</font>

> <font color='purple'>**What tool names does Colab register for the ledger?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect two snake_case names matching the CSV `true_tool` column.

```python
import pandas as pd
from mock_langchain import build_refund_tool, build_settlement_tool
df = pd.read_csv("data/paytm_merchant_escalations.csv")
ledger = {r.settlement_id: {"ledger_status": r.ledger_status, "amount_rupees": int(r.amount_rupees)} for _, r in df.iterrows() if r.settlement_id != "-"}
tools = [build_settlement_tool(ledger), build_refund_tool(ledger)]
print([t.name for t in tools])
```

**Output**

```
['settlement_lookup', 'refund_lookup']
```

#### <font color='#c2410c'>Code Explanation</font>

- The dict comprehension turns each CSV row into ledger JSON the tools return.
- `StructuredTool.from_function` is the LangChain pattern learners mirror in Colab.

> <font color='green'>**Result**</font> Two registered tools match the escalation sheet vocabulary.

<p align="center"><img src="images/02_tier_counts_bar.png" alt="Bar chart of gold, silver, and bronze ticket counts" width="900"></p>

### <font color='green'>Extending it: first agent run on T0001</font>

> <font color='purple'>**After binding tools, what status does STM0001 return?**</font>

```python
from mock_langchain import AgentMemory, run_tool_agent
mem = AgentMemory()
row = df.loc[df["ticket_id"] == "T0001"].iloc[0]
out = run_tool_agent(row["issue_text"], tools, mem)
print(out["tool"], out["answer"])
```

**Output**

```
settlement_lookup pending
```

> <font color='green'>**Result**</font> The agent picks the settlement tool and surfaces **pending**, matching `ledger_status` for **STM0001**.

### <font color='green'>Extending it: memory string on a follow-up</font>

> <font color='purple'>**Does memory carry the prior ticket text into the next run?**</font>

```python
m = AgentMemory()
m.add("Follow-up on T0009 settlement STM0009")
row10 = df.loc[df["ticket_id"] == "T0010"].iloc[0]
mem_out = run_tool_agent(row10["issue_text"], tools, m)
print(len(mem_out["memory"]) > 10)
```

**Output**

```
True
```

> <font color='green'>**Result**</font> The memory summary is non-empty, so the mentor can show multi-turn context in the notebook.

### <font color='purple'>Quiz 2</font>

**Question:** What does `StructuredTool.from_function` give the agent loop?

**Options:**
- A) A typed Python callable the runtime can invoke by name
- B) A matplotlib chart file
- C) A SQL window function
- D) A k-means cluster label

**Correct Answer:** A

**Explanation:**
- **A)** Correct: name, schema, and invoke path.
- **B)** Charts are separate PNGs in `images/`.
- **C)** SQL belongs to earlier SQL modules.
- **D)** Clustering was unsupervised learning.

---

## <font color='blue'>Topic 3: Test the Loop</font> `28 min`

> <font color='purple'>**Topic 2 returned pending for STM0001. How do you catch a wrong tool name before merchants act?**</font>

### <font color='green'>Example: force a wrong tool on a flagged ticket</font>

> <font color='purple'>**On ticket T0005, what tool name appears when you deliberately derail the plan?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect `refund_lookup` even though the issue mentions settlement words.

```python
bad = df.loc[df["plan_fail_flag"] == 1].iloc[0]
wrong = run_tool_agent(bad["issue_text"], tools, AgentMemory(), force_wrong=True)
print(wrong["tool"], wrong["answer"])
```

**Output**

```
refund_lookup pending
```

#### <font color='#c2410c'>Code Explanation</font>

- `plan_fail_flag` rows are mentor demos, not production truth.
- `force_wrong` swaps the tool to show learners how to read trace logs.

> <font color='green'>**Result**</font> The trace shows a refund tool on a settlement-shaped sentence—time to halt auto-send.

<p align="center"><img src="images/03_plan_fail_bar.png" alt="Bar chart of correct tool path versus six forced wrong-tool demo rows" width="900"></p>

### <font color='green'>Extending it: score tool choice on all 120 rows</font>

> <font color='purple'>**When the plan is not forced wrong, how many tickets match `true_tool`?**</font>

```python
ok = sum(
    run_tool_agent(r.issue_text, tools, AgentMemory())["tool"]
    == (r.true_tool if r.true_tool != "none" else "none")
    for _, r in df.iterrows()
)
print(ok, int(df.shape[0]))
```

**Output**

```
120 120
```

> <font color='green'>**Result**</font> Every row aligns when the planner follows id rules—your regression check before live Gemini.

### <font color='green'>Extending it: ledger status mix</font>

> <font color='purple'>**Why log `ledger_status` beside the model phrase?**</font>

#### <font color='#c2410c'>Logic Explanation</font>

- Mentors compare tool JSON to `ledger_status` in the CSV before trusting the final chat reply.
- A pending status with confident wording is the same class of bug as RAG confident errors.

<p align="center"><img src="images/04_ledger_status_bar.png" alt="Bar chart of settled, pending, and failed ledger statuses" width="900"></p>

> <font color='#b45309'>**Common mistake**</font> Shipping the assistant message when only the tool JSON was checked. Require both to agree.

### <font color='purple'>Quiz 3</font>

**Question:** What is the fastest signal that T0005’s run used the wrong tool?

**Options:**
- A) The trace lists `refund_lookup` while the ticket asks for settlement STM0005
- B) The CSV has 120 rows
- C) The chart dpi is 200
- D) Merchant tier is bronze

**Correct Answer:** A

**Explanation:**
- **A)** Correct: tool name mismatch in the trace.
- **B)** Row count is metadata, not a per-ticket signal.
- **C)** dpi is for slides, not runtime checks.
- **D)** Tier does not pick the tool.

---

## <font color='blue'>Topic 4: When to Agent</font> `20 min`

> <font color='purple'>**Topic 3 proved trace review. When should Dev skip the loop entirely, and when does CrewAI appear?**</font>

### <font color='green'>Example: classify agent loop versus single prompt</font>

> <font color='purple'>**Which path fits a weekend UPI policy question with no STM id?**</font>

```python
faq = df.loc[df["true_tool"] == "none"].iloc[0]["issue_text"]
print(task_fit(faq), single_llm_reply(faq)[:32])
```

**Output**

```
single_prompt Weekend UPI settlements batch at
```

#### <font color='#c2410c'>Code Explanation</font>

- `task_fit` returns `single_prompt` when no settlement id is present.
- The reply text is static policy, suitable for one call.

> <font color='green'>**Result**</font> FAQ tickets stay on one prompt; id-backed tickets stay on the agent loop.

<p align="center"><img src="images/06_agent_vs_single_bar.png" alt="Bar chart comparing 86 agent-loop tickets to 34 single-prompt tickets" width="900"></p>

### <font color='green'>Extending it: CrewAI-style multi-agent label</font>

> <font color='purple'>**When would you split analyst and compliance roles across agents?**</font>

```python
row = df.loc[df["ticket_id"] == "T0001"].iloc[0]
print(task_fit(row["issue_text"], multi_agent=True))
```

**Output**

```
crew: analyst + compliance roles
```

> <font color='green'>**Result**</font> High-value delayed settlements are the narrative hook for CrewAI hand-offs, not tonight’s Colab scope.

### <font color='green'>Extending it: days pending histogram</font>

> <font color='purple'>**Do high `days_pending` values cluster enough to trigger a multi-agent review?**</font>

<p align="center"><img src="images/05_days_pending_hist.png" alt="Histogram of days pending across 120 merchant tickets" width="900"></p>

> <font color='green'>**Result**</font> The tail near **14** days is where mentors discuss splitting research and compliance across CrewAI roles.

### <font color='purple'>Quiz 4</font>

**Question:** Where does CrewAI fit relative to tonight’s single-notebook agent?

**Options:**
- A) Multiple role-based agents coordinating on one workflow
- B) Replacing pandas CSV reads
- C) Training a random forest churn model
- D) Computing cosine similarity by hand

**Correct Answer:** A

**Explanation:**
- **A)** Correct: multi-agent orchestration.
- **B)** Data loading stays in pandas.
- **C)** Churn was a supervised workshop.
- **D)** Similarity was the embeddings session.

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

Dev’s miss on **STM0005** came from answering without a tool observation. Tonight’s loop reads the ledger, keeps memory on follow-ups, and flags wrong tool names before send.

> <font color='purple'>**1. What parts does an agent add beyond one LLM call?**</font>

Planning, reasoning, tools, and memory—the four keys from Topic 1—turn a guess into a trace you can audit.

> <font color='purple'>**2. What is the ledger-safe reply for STM0005 with the correct tool path?**</font>

```python
row5 = df.loc[df["ticket_id"] == "T0005"].iloc[0]
good = run_tool_agent(row5["issue_text"], tools, AgentMemory())
print(good["tool"], good["answer"])
```

**Output**

```
settlement_lookup pending
```

#### <font color='#c2410c'>Code Explanation</font>

- Topic 2 tool binding plus Topic 3 trace review yields `settlement_lookup` and status **pending**.

> <font color='purple'>**3. When is a single prompt enough?**</font>

The **34** FAQ-style rows with `true_tool` **none** should not invoke STM lookups.

### <font color='green'>Outcome</font>

| | One-shot chat | Tool-using agent |
|:--|:-:|:-:|
| STM0005 status source | Model guess | Ledger JSON via `settlement_lookup` |
| Wrong-tool detection | None | Trace shows `refund_lookup` on forced demos |
| Weekend UPI policy | Works in one call | Unnecessary tool loop |

> <font color='green'>**Therefore,**</font> use an agent loop when an **STM** id needs live ledger JSON; keep weekend policy on a single prompt; use CrewAI when analyst and compliance roles must split work.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: ticket **STM0005** needs the **tool loop**, not one prompt alone.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Explain what an AI agent is and how it differs from a single LLM call | Agents run plans, call tools, and reuse memory; one call cannot fetch STM rows. |
| Describe the parts of an agent: planning, reasoning, tools, and memory | Trace logs should name all four pieces on every demo. |
| Build a simple tool-using agent in Colab with LangChain from a guided notebook | `StructuredTool.from_function` registers settlement and refund lookups. |
| Test the agent on a task and spot where its plan or tool use goes wrong | Compare trace tool names to ticket ids before sending merchant replies. |
| Recognise tasks that suit an agent versus a single prompt, and where CrewAI fits for multi-agent work | **86** id-backed tickets need loops; **34** FAQs stay single prompt; CrewAI splits roles. |
| **Practical value** | You can ship a mentor-checkable agent notebook that fails loudly on wrong tools instead of silent ledger guesses. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.