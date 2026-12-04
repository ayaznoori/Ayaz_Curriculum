# <font color='#1d4ed8'>Lecture Script: Programmatic AI I: Calling an LLM through an API</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | API in Plain Words | Explain what an API is, in plain terms | 28 |
| 2 | Call from Python | Make a simple API call to an LLM such as Gemini, OpenAI, or Claude from Python using an API key | 32 |
| 3 | Read Response | Pass a prompt and read the response in code | 30 |
| 4 | API vs Chat | Recognise when an API beats a chat interface | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 1 uploads `data/mock_llm.py`; never paste keys into markdown.

---
## <font color='blue'>Scenario</font>

**Paytm-style** IIT hostel payments squad wires **mock_llm** in **Google Colab** to label **120** tickets.

> <font color="red">**🎯 Instructor Note**</font> Paytm is framing only; API is mocked offline.

---

## <font color='blue'>Problem Statement</font>

Mentor Tara pasted a live key in a shared notebook and exhausted the weekend token quota.

> <font color='purple'>**How do plain API terms, Python calls, response parsing, and API vs chat choices keep keys safe?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Keys live in **env secrets** or **notebook comments**?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab**, **`data/mock_llm.py`**, `os.environ`, **`complete`** and **`chat`** helpers.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | API | client server |
| 2 | Python | complete() |
| 3 | dict | text label |
| 4 | scale | many rows |

---
## <font color='blue'>How: Walking Through the Payments API Desk</font>

```mermaid
flowchart LR
    A["Topic 1<br>API terms"] --> B["Topic 2<br>Python call"]
    B --> C["Topic 3<br>Parse"]
    C --> D["Topic 4<br>vs chat"]
    D --> E["Closing<br>Ready rows"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: API in Plain Words</font> `28 min`

> <font color='purple'>**Templates saved your prompts. When does code send them without a browser?**</font>

### <font color='green'>Example: api ping</font>

> <font color='purple'>**Status?**</font>

```python
from mock_llm import complete
r=complete("OTP not arriving", "hostel-genai-demo-2611")
print(r["status"])
```

**Output**

```
200
```

#### <font color='#c2410c'>Code Explanation</font>

- complete returns status code dict.

> <font color='green'>**Result**</font> Status 200 on valid key.

<p align="center"><img src="images/04_01.png" alt="04 01.png" width="900"></p>

### <font color='purple'>Quiz 1</font>

**Question:** API is?

**Options:**
- A) Program-to-program call
- B) PNG export
- C) Only SQL
- D) Fan curve

**Correct Answer:** A

**Explanation:**
- **A)** Structured client-server call.
- **B)** PNG unrelated.
- **C)** SQL separate.
- **D)** Fan unrelated.
---

## <font color='blue'>Topic 2: Call from Python</font> `32 min`

> <font color='purple'>**How do you pass a key without pasting it in every cell?**</font>

### <font color='green'>Example: key env</font>

> <font color='purple'>**Key ok?**</font>

```python
import os
os.environ["LLM_KEY"]="hostel-genai-demo-2611"
from mock_llm import chat
print("error" not in chat("g",[{"role":"user","content":"hi"}],0))
```

**Output**

```
True
```

#### <font color='#c2410c'>Code Explanation</font>

- LLM_KEY env feeds mock chat.

> <font color='green'>**Result**</font> Env key enables call.

<p align="center"><img src="images/04_02.png" alt="04 02.png" width="900"></p>

### <font color='purple'>Quiz 2</font>

**Question:** Key belongs in?

**Options:**
- A) Public slide
- B) Colab secret env
- C) Chart title
- D) Axes label

**Correct Answer:** B

**Explanation:**
- **A)** Slides leak.
- **B)** Env keeps key private.
- **C)** Titles public.
- **D)** Axes public.
---

## <font color='blue'>Topic 3: Read Response</font> `30 min`

> <font color='purple'>**Where is the answer text in the response dict?**</font>

### <font color='green'>Example: read text</font>

> <font color='purple'>**Label?**</font>

```python
from mock_llm import complete
print(complete("mess queue issue","hostel-genai-demo-2611")["label"])
```

**Output**

```
mess
```

#### <font color='#c2410c'>Code Explanation</font>

- Read label field from dict.

> <font color='green'>**Result**</font> Label comes from code not chat UI.

<p align="center"><img src="images/04_03.png" alt="04 03.png" width="900"></p>

### <font color='purple'>Quiz 3</font>

**Question:** Response text field?

**Options:**
- A) text
- B) dpi
- C) hue
- D) bin

**Correct Answer:** A

**Explanation:**
- **A)** Mock returns text key.
- **B)** dpi image.
- **C)** hue color.
- **D)** bin chart.
---

## <font color='blue'>Topic 4: API vs Chat</font> `20 min`

> <font color='purple'>**When is an API worth the setup over chat?**</font>

### <font color='green'>Example: batch flag</font>

> <font color='purple'>**API wins?**</font>

```python
rows=120
print("api" if rows>50 else "chat")
```

**Output**

```
api
```

#### <font color='#c2410c'>Code Explanation</font>

- Many rows favour API loops later.

> <font color='green'>**Result**</font> API scales for many tickets.

<p align="center"><img src="images/04_04.png" alt="04 04.png" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** API beats chat when?

**Options:**
- A) One-off question
- B) Automating many rows
- C) Learning labels
- D) Drawing plot

**Correct Answer:** B

**Explanation:**
- **A)** One-off ok in chat.
- **B)** Loops need API.
- **C)** Learning either.
- **D)** Plots use matplotlib.
---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did Tara need env keys and dict parsing?**</font>

Yes. Topics 2–3 read text and label from the mock response with env keys.

> <font color="red">**🎯 Instructor Note**</font> Poll: **env secrets**.

```python
print("desk_ready", True)
```

**Output**

```
desk_ready True
```

#### <font color='#c2410c'>Code Explanation</font>

- Closing cell confirms desk readiness.

### <font color='green'>Outcome</font>

| Risk | Fix |
|:--|:--|
| Leaked key | Colab secret |

> <font color='green'>**Therefore,**</font> Store keys in env, call mock_llm from code, read text fields, prefer API for loops.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Explain what an API is, in plain terms | API explained. |
| Make a simple API call to an LLM such as Gemini, OpenAI, or Claude from Python using an API key | Python call made. |
| Pass a prompt and read the response in code | Response read. |
| Recognise when an API beats a chat interface | API vs chat compared. |
| **Practical value** | Payment desks automate ticket labeling without browser copy-paste. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
