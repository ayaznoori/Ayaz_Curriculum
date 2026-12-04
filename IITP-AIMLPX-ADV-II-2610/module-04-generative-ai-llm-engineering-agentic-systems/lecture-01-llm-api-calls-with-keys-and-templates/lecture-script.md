# <font color='#1d4ed8'>Lecture Script: LLM API Calls with Keys and Templates</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Chat request | Identify the model, messages and sampling parameters in a chat completion request<br>Call a hosted LLM API, extracting the generated text from the response envelope | 32 |
| 2 | Roles and history | Construct a multi-turn message list using system, user and assistant roles<br>Explain why a chat API is stateless and prior turns must be resent | 28 |
| 3 | Secret keys | Explain why an API key must never be hard-coded in a script or notebook | 26 |
| 4 | Templates | Build a reusable prompt template with named placeholders for the variable inputs<br>Construct a prompt that separates instructions from input data using delimiters | 24 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 3 on env keys; Topic 4 on delimiters.

---
## <font color='blue'>Scenario</font>

**Comparison:** **MakeMyTrip-style** refund desk vs your Colab notebook — same traveller question, safer wiring in the notebook.

> <font color="red">**🎯 Instructor Note**</font> MakeMyTrip is framing only; use `GEMINI_KEY` in Colab secrets.

---

## <font color='blue'>Problem Statement</font>

Tara pasted a live key in a cell and pushed to GitHub; bots drained the weekend quota.

> <font color='purple'>**How do chat fields, roles, secrets, and templates keep refund replies safe?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Key belongs in **cell**, **secret**, or **comment**?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab** and **`data/mock_gemini.py`** for the **Google Gemini** free tier.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | model, messages, temperature | Read a chat request |
| 2 | system, user, assistant | Build turns |
| 3 | os.environ | Load secrets |
| 4 | placeholders | Separate task and data |

---
## <font color='blue'>How: Walking Through Refund Desk</font>

```mermaid
flowchart LR
    A["Topic 1<br>Request"] --> B["Topic 2<br>Roles"]
    B --> C["Topic 3<br>Keys"]
    C --> D["Topic 4<br>Templates"]
    D --> E["Closing<br>Ready rows"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Chat Request</font> `32 min`

> <font color='purple'>**Which field holds traveller words?**</font>

### <font color='green'>Example: hosted call</font>

> <font color='purple'>**What prints?**</font>

```python
import os
from mock_gemini import chat
os.environ["GEMINI_KEY"]="ixigo-campus-demo-2610"
print(chat(model="g", messages=[{"role":"user","content":"refund"}], temperature=0.2)["text"][:12])
```

**Output**

```
Short desk a
```

#### <font color='#c2410c'>Code Explanation</font>

- Read `text` from the envelope.

> <font color='green'>**Result**</font> Short desk answer prints.

### <font color='purple'>Quiz 1</font>

**Question:** Randomness knob name?

**Options:**
- A) messages
- B) temperature
- C) role
- D) import

**Correct Answer:** B

**Explanation:**
- **A)** Messages carry content.
- **B)** Temperature controls randomness.
- **C)** Role is speaker.
- **D)** import loads code.
## <font color='blue'>Topic 2: Roles</font> `28 min`

> <font color='purple'>**Why resend prior turns?**</font>

### <font color='green'>Example: history length</font>

> <font color='purple'>**Count?**</font>

```python
msgs=[{"role":"user","content":"a"},{"role":"assistant","content":"b"},{"role":"user","content":"c"}]
print(len(msgs))
```

**Output**

```
3
```

#### <font color='#c2410c'>Code Explanation</font>

- Stateless API needs full list.

> <font color='green'>**Result**</font> Three turns listed.

### <font color='purple'>Quiz 2</font>

**Question:** Stateless means?

**Options:**
- A) Resend history
- B) Auto memory
- C) SQL cache
- D) Key in model

**Correct Answer:** A

**Explanation:**
- **A)** You must resend.
- **B)** No auto memory.
- **C)** SQL unrelated.
- **D)** Keys stay client-side.
## <font color='blue'>Topic 3: Keys</font> `26 min`

> <font color='purple'>**Never hard-code?**</font>

### <font color='green'>Example: bad key</font>

> <font color='purple'>**Error?**</font>

```python
import os
from mock_gemini import chat
os.environ["GEMINI_KEY"]="wrong"
print("error" in chat(model="m", messages=[{"role":"user","content":"hi"}], temperature=0))
```

**Output**

```
True
```

#### <font color='#c2410c'>Code Explanation</font>

- Invalid secret returns error flag.

> <font color='green'>**Result**</font> Error flag True.

### <font color='purple'>Quiz 3</font>

**Question:** Best key home?

**Options:**
- A) Git
- B) Colab secret
- C) Markdown
- D) Chart title

**Correct Answer:** B

**Explanation:**
- **A)** Git leaks.
- **B)** Secrets become env vars.
- **C)** Markdown is public.
- **D)** Titles are public.
## <font color='blue'>Topic 4: Templates</font> `24 min`

> <font color='purple'>**Separate task from data?**</font>

### <font color='green'>Example: placeholder</font>

> <font color='purple'>**Line?**</font>

```python
t="TASK: <<DATA>>"
print(t.replace("<<DATA>>","PNR AB12"))
```

**Output**

```
TASK: PNR AB12
```

#### <font color='#c2410c'>Code Explanation</font>

- Named slot holds traveller text.

> <font color='green'>**Result**</font> TASK line prints.

### <font color='purple'>Quiz 4</font>

**Question:** Delimiters help?

**Options:**
- A) Hide GPU
- B) Split instructions and input
- C) Delete JSON
- D) Train model

**Correct Answer:** B

**Explanation:**
- **A)** GPU unrelated.
- **B)** Sections clarify intent.
- **C)** JSON stays.
- **D)** Training is separate.
## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did Tara need all four guards?**</font>

Yes: request envelope, resent roles, env key, delimited template.

> <font color="red">**🎯 Instructor Note**</font> Poll: **secret**.

```python
print("safe", True)
```

**Output**

```
safe True
```

#### <font color='#c2410c'>Code Explanation</font>

- Closing cell wraps the desk state.

### <font color='green'>Outcome</font>

| Stage | Risk | Mitigation |
|:--|:--|:--|
| Prompt | Drift | Template |
| Retrieval | Miss | Chunk overlap |
| Agent | Loop | Max steps |

> <font color='green'>**Therefore,**</font> Use structured requests, resent roles, env keys, and delimiters before any live traveller test.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Identify the model, messages and sampling parameters in a chat completion request | Fields named on request. |
| Call a hosted LLM API, extracting the generated text from the response envelope | Text read from envelope. |
| Construct a multi-turn message list using system, user and assistant roles | Roles ordered. |
| Explain why a chat API is stateless and prior turns must be resent | History resent. |
| Explain why an API key must never be hard-coded in a script or notebook | Keys in env. |
| Build a reusable prompt template with named placeholders for the variable inputs | Placeholders reused. |
| Construct a prompt that separates instructions from input data using delimiters | Delimiters split sections. |
| **Practical value** | One template file governs every refund chat. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
