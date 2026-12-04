# <font color='#1d4ed8'>Lecture Script: Reliable Prompts and Structured Outputs</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Step-by-step | Explain why step-by-step prompting improves accuracy on multi-step problems<br>Select between chain-of-thought and direct prompting, justifying by the reasoning steps and token cost | 30 |
| 2 | JSON only | Format a prompt so the response returns as JSON with no surrounding prose<br>Construct a JSON schema describing the fields a model response must return | 30 |
| 3 | Schema calls | Configure an API call to return output conforming to a supplied schema | 32 |
| 4 | Contracts | Design a structured-output contract naming required fields and fallback behaviour | 18 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 3 on schema-constrained responses.

---
## <font color='blue'>Scenario</font>

Before / after: **Ixigo-style** fare desk — messy prose answer vs JSON row the app can read.

> <font color="red">**🎯 Instructor Note**</font> Ixigo is framing only; numbers invented.

---

## <font color='blue'>Problem Statement</font>

The app parsed free-text fares and showed ₹0 when the model added friendly sentences around the number.

> <font color='purple'>**When do chain-of-thought, JSON-only prompts, schemas, and contracts keep fares machine-readable?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Pick **prose**, **JSON**, or **both in one cell** for the parser?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab** with uploaded `data/mock_gemini.py` and **json** from prior JSON sessions.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | CoT vs direct | Reasoning steps |
| 2 | json.loads | Parse model text |
| 3 | response_schema | Constrain fields |
| 4 | fallback dict | Handle blanks |

---
## <font color='blue'>How: Walking Through Fare Desk</font>

```mermaid
flowchart LR
    A["Topic 1<br>Steps"] --> B["Topic 2<br>JSON"]
    B --> C["Topic 3<br>Schema"]
    C --> D["Topic 4<br>Contract"]
    D --> E["Closing<br>Ready rows"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Reasoning Mode</font> `30 min`

> <font color='purple'>**When pay for extra tokens?**</font>

### <font color='green'>Example: upload check</font>

> <font color='purple'>**Is mock file present?**</font>

```python
from pathlib import Path
print("mock_file", Path("data/mock_gemini.py").is_file())
```

**Output**

```
mock_file True
```

#### <font color='#c2410c'>Code Explanation</font>

- Upload the whole `data/` folder before Topic 1.

> <font color='green'>**Result**</font> Mock file flag prints.

### <font color='green'>Example: step prompt</font>

> <font color='purple'>**Answer snippet?**</font>

```python
import os
os.environ["GEMINI_KEY"]="ixigo-campus-demo-2610"
from mock_gemini import chat
print(chat(model="g", messages=[{"role":"user","content":"step by step fares"}], temperature=0)["text"][:10])
```

**Output**

```
First read
```

#### <font color='#c2410c'>Code Explanation</font>

- Step text improves multi-step sums.

> <font color='green'>**Result**</font> Step prefix prints.

### <font color='purple'>Quiz 1</font>

**Question:** CoT helps when?

**Options:**
- A) One-field copy
- B) Multi-step sum
- C) PNG export
- D) SQL join

**Correct Answer:** B

**Explanation:**
- **A)** Single field needs no steps.
- **B)** Sums benefit.
- **C)** PNG unrelated.
- **D)** SQL separate.
## <font color='blue'>Topic 2: JSON Shape</font> `30 min`

> <font color='purple'>**No surrounding prose?**</font>

### <font color='green'>Example: json only</font>

> <font color='purple'>**Keys?**</font>

```python
import os, json
os.environ["GEMINI_KEY"]="ixigo-campus-demo-2610"
from mock_gemini import chat
t=chat(model="g", messages=[{"role":"user","content":"return json only city"}], temperature=0)["text"]
print(sorted(json.loads(t).keys()))
```

**Output**

```
['city', 'fare_rupees']
```

#### <font color='#c2410c'>Code Explanation</font>

- Parse with json.loads on string.

> <font color='green'>**Result**</font> city and fare keys listed.

### <font color='purple'>Quiz 2</font>

**Question:** Schema describes?

**Options:**
- A) File path
- B) Required response fields
- C) GPU count
- D) Row grain

**Correct Answer:** B

**Explanation:**
- **A)** Paths are separate.
- **B)** Schema lists fields.
- **C)** GPU irrelevant.
- **D)** Grain is data design.
## <font color='blue'>Topic 3: Schema Constrained Call</font> `32 min`

> <font color='purple'>**Force fields?**</font>

### <font color='green'>Example: schema response</font>

> <font color='purple'>**Intent?**</font>

```python
import os, json
os.environ["GEMINI_KEY"]="ixigo-campus-demo-2610"
from mock_gemini import chat
t=chat(model="g", messages=[{"role":"user","content":"refund"}], temperature=0, response_schema={"intent":"str"})["text"]
print(json.loads(t)["intent"])
```

**Output**

```
billing
```

#### <font color='#c2410c'>Code Explanation</font>

- Pass response_schema into mock call.

> <font color='green'>**Result**</font> Intent field prints.

### <font color='green'>Extending it: token cost</font>

> <font color='purple'>**Direct vs CoT?**</font>

```python
print("direct", 1, "cot", 3)
```

**Output**

```
direct 1 cot 3
```

> <font color='green'>**Result**</font> Direct uses fewer tokens when reasoning is short.

### <font color='purple'>Quiz 3</font>

**Question:** Fallback when field missing?

**Options:**
- A) Crash kernel
- B) Default dict value
- C) Delete CSV
- D) Shuffle split

**Correct Answer:** B

**Explanation:**
- **A)** Crash hurts users.
- **B)** Contracts specify defaults.
- **C)** CSV unrelated.
- **D)** Split unrelated.
## <font color='blue'>Topic 4: Output Contract</font> `18 min`

> <font color='purple'>**Name required fields?**</font>

### <font color='green'>Example: contract</font>

> <font color='purple'>**Required keys?**</font>

```python
contract={"required":["city","fare_rupees"],"fallback":{"fare_rupees":0}}
print(contract["required"])
```

**Output**

```
['city', 'fare_rupees']
```

#### <font color='#c2410c'>Code Explanation</font>

- Document fields and fallback.

> <font color='green'>**Result**</font> Two required keys.

### <font color='purple'>Quiz 4</font>

**Question:** Contract purpose?

**Options:**
- A) Style CSS
- B) Parser agreement
- C) Train forest
- D) Index SQL

**Correct Answer:** B

**Explanation:**
- **A)** CSS unrelated.
- **B)** Contracts align parser and model.
- **C)** Forest unrelated.
- **D)** SQL unrelated.
## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did the ₹0 bug need structured output?**</font>

Yes: JSON-only body, schema, and contract prevented prose wrapping.

> <font color="red">**🎯 Instructor Note**</font> Poll: **JSON**.

```python
print("json", True)
```

**Output**

```
json True
```

#### <font color='#c2410c'>Code Explanation</font>

- Closing cell wraps the desk state.

### <font color='green'>Outcome</font>

| Stage | Risk | Mitigation |
|:--|:--|:--|
| Prompt | Drift | Template |
| Retrieval | Miss | Chunk overlap |
| Agent | Loop | Max steps |

> <font color='green'>**Therefore,**</font> Pick reasoning mode, enforce JSON, supply schema, and document fallbacks before shipping parsers.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Explain why step-by-step prompting improves accuracy on multi-step problems | Steps improve multi-step tasks. |
| Select between chain-of-thought and direct prompting, justifying by the reasoning steps and token cost | CoT trades tokens for accuracy. |
| Format a prompt so the response returns as JSON with no surrounding prose | JSON-only eases parsing. |
| Construct a JSON schema describing the fields a model response must return | Schema lists fields. |
| Configure an API call to return output conforming to a supplied schema | Schema call constrains output. |
| Design a structured-output contract naming required fields and fallback behaviour | Contract names fallbacks. |
| **Practical value** | Fare widgets read JSON rows without regex on prose. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
