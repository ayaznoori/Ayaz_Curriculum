# <font color='#1d4ed8'>Lecture Script: Advanced Prompting: Chain-of-Thought, Few-Shot and Context Injection</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Chain-of-thought routes | Elicit step-by-step reasoning with chain-of-thought prompting | 32 |
| 2 | Few-shot shape | Steer output format and quality with few-shot examples | 30 |
| 3 | Inject policy rows | Inject context into prompts to ground responses in your data | 28 |
| 4 | Workflow template | Combine these techniques into a reliable prompting workflow | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 1 on the withdraw-versus-KYC clash; Topic 3 when three rows lack a policy snippet.

---

## <font color='blue'>Scenario</font>

| Desk habit | **Before** advanced prompting | **After** CoT, few-shot, and injected policy |
|:--|:--|:--|
| **Groww-style** investor chat triage | One-line question copied from the CRM | Full prompt with steps, two solved examples, and the `policy_snippet` column |
| Ground truth check | Mentor guesses from memory | `groww_investor_queries.csv` holds **120** invented rows with `true_route` |
| Tooling | Same **Google Colab** notebook from structured prompting | **`data/mock_llm.py`** stands in for **Gemini** while you design the prompt |

> <font color="red">**🎯 Instructor Note**</font> Groww is only the setting; queries are invented for teaching. Upload `data/` in **Google Colab**. Fixed review date **4 December 2026**.

---

## <font color='blue'>Problem Statement</font>

Mentor Ira pasted only the customer sentence into **ChatGPT** and routed a withdraw-KYC clash to **redeem**. The desk had a policy paragraph in `policy_snippet`, but it never reached the prompt, so the investor waited a day for the wrong team.

> <font color='purple'>**How do chain-of-thought, few-shot examples, injected context, and one workflow keep investor routes grounded in your CSV?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "For ambiguous withdraw/KYC tickets, paste **query text only** or **query + policy snippet**?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab**, **pandas** on **`data/groww_investor_queries.csv`**, **`data/mock_llm.py`**, and **ChatGPT**, **Claude**, or **Gemini** for live prompt trials. Last session you set role, output format, and constraints on structured prompts and called **Gemini** with an API key from Colab.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | chain-of-thought | Ask for steps before the route label |
| 2 | few-shot pairs | Paste input→route examples |
| 3 | context injection | Attach `policy_snippet` text |
| 4 | workflow dict | Log CoT, few-shot, and final route |

---
## <font color='blue'>How: Walking Through the Investor Query Desk</font>

```mermaid
flowchart LR
    A["Topic 1<br>CoT route"] --> B["Topic 2<br>Few-shot"]
    B --> C["Topic 3<br>Inject policy"]
    C --> D["Topic 4<br>Workflow"]
    D --> E["Closing<br>Grounded routes"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Chain-of-Thought Routes</font> `32 min`

> <font color='purple'>**Structured prompting gave you roles and JSON fences. When the ticket mixes withdraw and KYC words, does the model need visible reasoning steps first?**</font>

### <font color='green'>Example: step-by-step route on a clash ticket</font>

> <font color='purple'>**What route does chain-of-thought pick for a withdraw request with nominee KYC pending?**</font>

> <font color='purple'>**Predict before running: What will happen?**</font>

> <font color="red">**🎯 Instructor Note**</font> Expect **kyc**, not **redeem**, because the step prompt weighs compliance cues.

```python
q = "Withdraw after nominee KYC still pending"
from mock_llm import cot_route
print(cot_route(q).split("Answer:")[-1].strip())
```

**Output**

```
kyc
```

#### <font color='#c2410c'>Code Explanation</font>

- `cot_route` returns steps plus an `Answer:` line you can parse.

> <font color='green'>**Result**</font> Chain-of-thought sends the ticket to **kyc**.

<p align="center"><img src="images/01_cot_vs_direct_accuracy_bar.png" alt="Bar chart comparing direct versus chain-of-thought route matches on the first 40 investor query rows" width="900"></p>

### <font color='green'>Extending it: direct answer on the same line</font>

> <font color='purple'>**Does a one-shot label flip when you skip the steps?**</font>

```python
from mock_llm import direct_route
print(direct_route(q))
```

**Output**

```
redeem
```

> <font color='green'>**Result**</font> Direct routing grabs **redeem** first, which is why Ira mis-routed the investor.

### <font color='green'>Extending it: score forty rows in the notebook</font>

> <font color='purple'>**How many of the first forty rows match `true_route` under each style?**</font>

```python
import pandas as pd
subs = pd.read_csv("data/groww_investor_queries.csv").head(40)
ok_cot = sum(
    cot_route(t).split("Answer:")[-1].strip() == r
    for t, r in zip(subs["query_text"], subs["true_route"])
)
ok_dir = sum(direct_route(t) == r for t, r in zip(subs["query_text"], subs["true_route"]))
print(ok_cot, ok_dir)
```

**Output**

```
36 34
```

> <font color='green'>**Result**</font> Chain-of-thought wins two more matches on this slice—small but costly on KYC tickets.

> <font color='#b45309'>**Common mistake**</font> Pasting the final route label without steps hides which keywords the model weighed.

### <font color='purple'>Quiz 1</font>

**Question:** Chain-of-thought prompting mainly adds what to the prompt?

**Options:**
- A) A larger CSV file on disk
- B) A new pandas column dtype
- C) Visible reasoning steps before the final answer
- D) A MySQL window function

**Correct Answer:** C

**Explanation:**
- **A)** File size is separate from prompting.
- **B)** dtypes are pandas concerns, not prompt steps.
- **C)** Steps expose multi-keyword reasoning.
- **D)** SQL windows are unrelated.

---

## <font color='blue'>Topic 2: Few-Shot Shape</font> `30 min`

> <font color='purple'>**CoT fixed the clash ticket. How do you force every reply to use the same `Route:` prefix your parser expects?**</font>

### <font color='green'>Example: copy the Route prefix from examples</font>

> <font color='purple'>**Does the mock model mirror the few-shot format line?**</font>

```python
ex = "Input: ELSS tax slip\nRoute: tax\nInput: redeem index units\nRoute: redeem"
from mock_llm import format_from_examples
print(format_from_examples(ex, "pause SIP on debt fund"))
```

**Output**

```
Route: sip_change
```

#### <font color='#c2410c'>Code Explanation</font>

- Examples carry both labels and the `Route:` shape the desk parser reads.

> <font color='green'>**Result**</font> Few-shot formatting keeps the `Route:` prefix while updating the label.

<p align="center"><img src="images/04_few_shot_format_compliance_bar.png" alt="Bar chart showing twenty sample rows returning a Route colon prefix after few-shot formatting" width="900"></p>

### <font color='green'>Extending it: steer taxonomy with two solved tickets</font>

> <font color='purple'>**Which route do two tax and redeem examples suggest for an ELSS tax proof ask?**</font>

```python
examples = [("ELSS tax on gains", "tax"), ("redeem flexi cap units", "redeem")]
from mock_llm import few_shot_route
print(few_shot_route("Need tax proof for ELSS", examples))
```

**Output**

```
tax
```

> <font color='green'>**Result**</font> Shared ELSS vocabulary steers the label to **tax** without new rules text.

<p align="center"><img src="images/02_route_mix_bar.png" alt="Bar chart of true route counts tax redeem sip_change kyc across 120 investor queries" width="900"></p>

### <font color='purple'>Quiz 2</font>

**Question:** Few-shot examples in this desk primarily steer which part of the reply?

**Options:**
- A) GPU driver version
- B) Matplotlib colour cycle
- C) Train-test row order
- D) Output format and label style

**Correct Answer:** D

**Explanation:**
- **A)** Hardware is unrelated.
- **B)** Chart colours are separate.
- **C)** Split order is ML protocol, not prompting.
- **D)** Examples show both shape and label.

---

## <font color='blue'>Topic 3: Inject Policy Rows</font> `28 min`

> <font color='purple'>**Few-shot sets the shape. What do you paste when the investor sentence alone sounds like redeem but compliance policy says KYC?**</font>

### <font color='green'>Example: count rows that lack policy text</font>

> <font color='purple'>**How many of the 120 invented rows are missing a policy snippet?**</font>

```python
import pandas as pd
df = pd.read_csv("data/groww_investor_queries.csv")
print(int(df.shape[0]), int((df["policy_snippet"] == "-").sum()))
```

**Output**

```
120 3
```

#### <font color='#c2410c'>Code Explanation</font>

- Three rows use `-` so you must decide whether to fetch policy elsewhere before prompting.

> <font color='green'>**Result**</font> Most rows carry injectable policy text; three need a manual policy lookup.

<p align="center"><img src="images/03_policy_snippet_availability_bar.png" alt="Bar chart of rows with policy text versus three rows missing policy snippets" width="900"></p>

### <font color='green'>Extending it: same question with and without injected policy</font>

> <font color='purple'>**Does attaching the KYC policy change the route on a sell-units plus nominee mismatch ask?**</font>

```python
from mock_llm import grounded_route
ctx_q = "Sell units same day form mentions nominee mismatch"
pol = "Policy: KYC must match PAN and Aadhaar name within one character gap."
print(grounded_route(ctx_q, "-"), grounded_route(ctx_q, pol))
```

**Output**

```
redeem kyc
```

> <font color='green'>**Result**</font> Context injection flips **redeem** to **kyc** when the policy paragraph is present.

### <font color='purple'>Quiz 3</font>

**Question:** Context injection here means what?

**Options:**
- A) Pasting your policy snippet column into the prompt with the query
- B) Deleting the query text to save tokens
- C) Running `DROP TABLE` on the CSV
- D) Turning off the Gemini API key

**Correct Answer:** A

**Explanation:**
- **A)** Grounding uses your row-level policy text.
- **B)** You still need the customer sentence.
- **C)** Never drop teaching data mid-notebook.
- **D)** Keys are unrelated to context paste.

---

## <font color='blue'>Topic 4: Workflow Template</font> `20 min`

> <font color='purple'>**Can one function log CoT, few-shot, grounded, and final routes for audit?**</font>

### <font color='green'>Example: workflow dict on row G0001</font>

> <font color='purple'>**What final route and formatted line does the workflow return for a PAN KYC rejection?**</font>

```python
from mock_llm import workflow_reply
row = df.loc[df["query_id"] == "G0001"].iloc[0]
wr = workflow_reply(row["query_text"], row["policy_snippet"], examples)
print(wr["final_route"], wr["format"])
```

**Output**

```
kyc Route: kyc
```

#### <font color='#c2410c'>Code Explanation</font>

- `workflow_reply` bundles the techniques you will paste into **Gemini** or **ChatGPT** as one template.

> <font color='green'>**Result**</font> The workflow keeps **kyc** and a parser-ready `Route:` line.

<p align="center"><img src="images/06_workflow_stages_bar.png" alt="Horizontal bar listing five prompting workflow stages from load CSV to log final route" width="900"></p>

### <font color='green'>Extending it: one paste-ready prompt string</font>

> <font color='purple'>**Does the combined prompt include policy, query, and a step cue?**</font>

```python
prompt = f"Policy: {row['policy_snippet']}\nQuery: {row['query_text']}\nThink step by step."
print(len(prompt), "step" in prompt.lower())
```

**Output**

```
137 True
```

> <font color='green'>**Result**</font> One string carries injection plus chain-of-thought instructions for chat testing.

<p align="center"><img src="images/05_investor_tier_counts_bar.png" alt="Bar chart of beginner active and premium investor tier counts in the query log" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** A reliable prompting workflow should do what last?

**Options:**
- A) Hide the final route from mentors
- B) Log the final route beside pandas ground truth for audit
- C) Email learners the API key
- D) Skip few-shot when format matters

**Correct Answer:** B

**Explanation:**
- **A)** Mentors need the logged route.
- **B)** Audit compares model output to `true_route`.
- **C)** Never share keys in chat.
- **D)** Format steering still needs examples.

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

Ira’s mistake was routing from the customer sentence alone. Topic 1 showed chain-of-thought beats direct on **36** versus **34** matches. Topic 2 kept the `Route:` prefix. Topic 3 flipped **redeem** to **kyc** when policy text was injected. Topic 4 logged the bundle mentors can paste into **Gemini**.

> <font color='purple'>**1. Should withdraw/KYC clashes include the policy snippet?**</font>

Yes. Topic 3 printed **redeem kyc** when policy was added.

> <font color="red">**🎯 Instructor Note**</font> Poll reveal: paste **query + policy snippet** for ambiguous tickets.

> <font color='purple'>**2. Is the desk ready to compare model routes to the CSV?**</font>

```python
print("desk_ready", wr["final_route"] == row["true_route"])
```

**Output**

```
desk_ready True
```

#### <font color='#c2410c'>Code Explanation</font>

- Closing check ties Topic 4 output to the `true_route` column from Topic 3.

### <font color='green'>Outcome</font>

| Habit | Without workflow | With CoT + few-shot + injection |
|:--|:-:|:-:|
| KYC clash route | **redeem** | **kyc** |
| Parser shape | free prose | `Route:` prefix |
| Audit | guesswork | `true_route` comparison |

> <font color='green'>**Therefore,**</font> use chain-of-thought for multi-keyword tickets, few-shot for format, inject `policy_snippet` for grounding, and log the final route beside pandas before you send investors to the wrong team.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Elicit step-by-step reasoning with chain-of-thought prompting | Ask for steps before the route label. |
| Steer output format and quality with few-shot examples | Paste solved `Input`/`Route` pairs. |
| Inject context into prompts to ground responses in your data | Attach `policy_snippet` with the query. |
| Combine these techniques into a reliable prompting workflow | Log CoT, few-shot, injection, and final route. |
| **Practical value** | Investor desks stop mis-routing withdraw-KYC clashes while staying parser-safe. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.