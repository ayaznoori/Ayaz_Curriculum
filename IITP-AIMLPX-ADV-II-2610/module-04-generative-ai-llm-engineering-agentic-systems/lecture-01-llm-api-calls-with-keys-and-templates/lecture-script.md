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

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 3 on env keys; Topic 4 on delimiters and the ticket CSV counts.

---

## <font color='blue'>Scenario</font>

A **Flipkart-style** marketplace runs a seller support hub. **Seller A** answers buyers for shop id **SHOP-A**.

- **120** open tickets sit in `data/seller_a_support_tickets.csv`, invented for teaching
- **29** rows carry the **refund** intent; the rest cover track, cancel, warranty, damage, and delay
- Policy snippets for refunds live in `data/policy_lines.txt` for template slots later
- Weekend traffic is low; **Monday** is when agents batch-call the model on the full queue

> <font color="red">**🎯 Instructor Note**</font> The marketplace name is framing only; ticket ids and buyer labels are invented for teaching with no claim about Flipkart or Seller A.

---

## <font color='blue'>Problem Statement</font>

Anika wired a Colab notebook to draft refund replies for Seller A. She pasted a live **Gemini** API key into the first code cell, ran a few tests, then pushed the notebook to a public GitHub repo. Scrapers hit the key overnight and drained the free-tier quota. On Monday, with **120** tickets waiting and **29** refund rows flagged urgent, every `chat` call returned quota errors while buyers still expected answers.

> <font color='purple'>**How do chat request fields, resent roles, env keys, and delimited templates keep Seller A refund replies safe when quota is tight?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Key belongs in **cell**, **secret**, or **comment**?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab**, uploaded `data/mock_gemini.py`, and the **Google Gemini** free tier through our offline helper.

Last session you parsed JSON API text into Python dictionaries with `json.loads` and safe `get`; today those same labelled fields become `role` and `content` pairs inside `messages`.

From **How AI, LLMs and Prompts Work**, recall that the model only sees one request at a time, so your code must resend the thread you want it to read.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | `model`, `messages`, `temperature`, `chat` | Read a chat completion request and pull `text` |
| 2 | `system`, `user`, `assistant` | Build multi-turn history the API can read |
| 3 | `os.environ`, Colab secrets | Load `GEMINI_KEY` without hard-coding |
| 4 | placeholders, delimiter lines | Separate task, ticket, and policy text |

Run the setup cell once before Topic 1. Upload the whole `data/` folder so `mock_gemini.py`, the ticket CSV, and policy lines share one path.

> <font color="red">**🎯 Instructor Note**</font> Map the Colab secret name `GEMINI_KEY` to `os.environ["GEMINI_KEY"]` before the first `chat` call.

```python
import sys
sys.path.insert(0, "data")
from pathlib import Path
print("mock_file", Path("data/mock_gemini.py").is_file())
```

**Output**

```
mock_file True
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** Adds the uploaded `data/` folder so `import mock_gemini` resolves the same way as on Colab.
- **Line 3** Confirms the helper file is present before burning call quota on imports.

> <font color='green'>**Result**</font> The mock helper is on the path and ready for Topic 1.

---

## <font color='blue'>How: Walking Through Seller A Support Hub</font>

```mermaid
flowchart LR
    A["Topic 1<br>Request"] --> B["Topic 2<br>Roles"]
    B --> C["Topic 3<br>Keys"]
    C --> D["Topic 4<br>Templates"]
    D --> E["Closing<br>Monday queue"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

<p align="center"><img src="images/01_refund_ticket_counts.png" alt="Bar chart of 29 refund intent tickets versus 91 other intent tickets totaling 120 rows for Seller A SHOP-A" width="900"></p>

---

## <font color='blue'>Topic 1: Chat Request</font> `32 min`

> <font color='purple'>**Which request fields name the model, carry buyer words, and tune randomness?**</font>

You already store one ticket row as a dictionary with named fields. A chat completion request wraps similar ideas: a model string, a list of message dictionaries, and sampling parameters such as `temperature`.

### <font color='green'>Example: load campus key and call the helper</font>

> <font color='purple'>**What snippet of refund answer text prints?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expected: first twelve characters of the mock desk answer. Common guess: learners print the whole dict envelope.

We set the campus key and post one short user message through the same `chat` helper you used last week.

```python
import os
from mock_gemini import chat
os.environ["GEMINI_KEY"]="ixigo-campus-demo-2610"
reply=chat(model="gemini-2.0-flash", messages=[{"role":"user","content":"refund"}], temperature=0.2)
print(reply["text"][:12])
```

**Output**

```
Short desk a
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 3** Sets the campus demo secret the mock accepts.
- **Line 4** Posts `model`, `messages`, and `temperature` the way a hosted Gemini client would.
- **Line 5** Reads generated words from the `text` field of the response envelope.

> <font color='green'>**Result**</font> Hosted-style call returns readable text without prose parsing.

### <font color='green'>Extending it: name the three request parts</font>

> <font color='purple'>**Can we label model, messages, and temperature on one request dict?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expected: `gemini-2.0-flash` and `0.2`. Tie labels to the Gemini docs diagram.

```python
request={"model":"gemini-2.0-flash","messages":[{"role":"user","content":"refund"}],"temperature":0.2}
print(request["model"], request["temperature"])
```

**Output**

```
gemini-2.0-flash 0.2
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** Bundles the same three knobs a mentor names on the whiteboard.
- **Line 2** Proves `messages` is not the only top-level field learners must notice.

> <font color='green'>**Result**</font> Model and temperature are explicit request fields separate from buyer content.

### <font color='green'>Extending it: envelope keys after the call</font>

> <font color='purple'>**Besides `text`, what else might the envelope carry when the key is wrong?**</font>

```python
os.environ["GEMINI_KEY"]="wrong"
bad=chat(model="gemini-2.0-flash", messages=[{"role":"user","content":"refund"}], temperature=0)
print(sorted(bad.keys()))
```

**Output**

```
['error', 'text']
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** Reuses the namespace key from earlier cells; with a wrong env key Topic 3 shows the error flag.
- **Line 2** Lists envelope keys so learners know where to look when `text` is empty.

> <font color='green'>**Result**</font> The response envelope is itself a dictionary with predictable keys.

<p align="center"><img src="images/02_intent_mix_bar.png" alt="Bar chart of ticket counts by intent including refund track cancel warranty damage and delay across 120 rows" width="900"></p>

### <font color='purple'>Quiz 1</font>

**Question:** Where do buyer words live inside the request?

**Options:**
- A) `model`
- B) `temperature`
- C) `content` on a user message inside `messages`
- D) `GEMINI_KEY` in the environment

**Correct Answer:** C

**Explanation:**
- **A)** `model` names which weights run.
- **B)** `temperature` tunes randomness.
- **C)** User `content` carries the buyer sentence.
- **D)** The key authenticates; it is not buyer text.

---

## <font color='blue'>Topic 2: Roles and History</font> `28 min`

> <font color='purple'>**Why must Seller A resend prior turns on every call?**</font>

From **How AI, LLMs and Prompts Work**, the hosted model does not remember Colab from five minutes ago. A chat API is **stateless**: only the `messages` list you post on this call exists to the server.

### <font color='green'>Example: four-turn thread for one ticket</font>

> <font color='purple'>**How many role records must travel together?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expected: `4`. Common guess: `3` because learners forget the system policy line.

We build a four-message list in Colab and count how many role records must ride on the next API call.

```python
msgs=[{"role":"system","content":"Seller A refund policy"},{"role":"user","content":"Refund SA006"},
      {"role":"assistant","content":"Checking transit status."},{"role":"user","content":"Buyer wants ETA."}]
print(len(msgs))
```

**Output**

```
4
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1–2** Build `system`, `user`, `assistant`, and a follow-up `user` turn like a real desk thread.
- **Line 3** Counts how many dictionaries must be resent on the next call.

> <font color='green'>**Result**</font> Four roles ride together; dropping one rewrites the conversation.

### <font color='green'>Extending it: read the latest buyer line</font>

> <font color='purple'>**How do we fetch the last user content without guessing list position?**</font>

```python
last_user=next(m["content"] for m in reversed(msgs) if m["role"]=="user")
print(last_user[:12])
```

**Output**

```
Buyer wants 
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** Walks from the end to honor the newest buyer words—the same pattern `mock_gemini` uses internally.
- **Line 2** Prints a short prefix learners can eyeball in chat.

> <font color='green'>**Result**</font> The final user turn is addressable without mutating earlier roles.

### <font color='green'>Extending it: compare thread length after one more turn</font>

> <font color='purple'>**What changes if the assistant answers again?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expected: length `5`. Ask why the API still will not remember turn four on its own.

```python
msgs.append({"role":"assistant","content":"Transit ETA is 48 hours."})
print(len(msgs), msgs[-1]["role"])
```

**Output**

```
5 assistant
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** Appends another assistant dictionary to the in-memory list in Colab.
- **Line 2** Shows the growing list that must be resent wholesale on the following API call.

> <font color='green'>**Result**</font> Stateful notebook, stateless API—history length is your responsibility.

<p align="center"><img src="images/03_roles_in_thread_bar.png" alt="Bar chart showing one system one assistant and two user role records in a four-message thread" width="900"></p>

### <font color='purple'>Quiz 2</font>

**Question:** Because the chat API is stateless, what must your code send on every call?

**Options:**
- A) Only the newest user line
- B) A SQL cache id from last time
- C) The GPU serial number
- D) The full `messages` list built so far

**Correct Answer:** D

**Explanation:**
- **A)** Older turns would vanish for the model.
- **B)** SQL storage is unrelated to chat roles.
- **C)** Hardware ids do not replace history.
- **D)** Resending the full list is required.

---

## <font color='blue'>Topic 3: Secret Keys</font> `26 min`

> <font color='purple'>**Why did Anika lose the weekend quota before the Monday rush?**</font>

Hard-coding `GEMINI_KEY` in a cell turns a teaching notebook into a public password. GitHub bots scan for key-shaped strings; every discovered key becomes billable traffic.

### <font color='green'>Example: wrong secret shape in the environment</font>

> <font color='purple'>**Does the mock flag an error without printing the secret?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expected: `True`. Stress that we never log the literal key value in class output.

We break the key on purpose so you can see the error flag without printing the secret string.

```python
import os
from mock_gemini import chat
os.environ["GEMINI_KEY"]="wrong"
print("error" in chat(model="gemini-2.0-flash", messages=[{"role":"user","content":"hi"}], temperature=0))
```

**Output**

```
True
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 3** Simulates a leaked or rotated key that no longer matches the campus demo value.
- **Line 4** Checks the error flag on the envelope instead of exposing the bad secret.

> <font color='green'>**Result**</font> Invalid keys fail fast with a structured error, not mystery blank text.

### <font color='green'>Extending it: restore the campus demo key</font>

> <font color='purple'>**How do we recover once the secret is loaded from Colab?**</font>

```python
os.environ["GEMINI_KEY"]="ixigo-campus-demo-2610"
ok="error" not in chat(model="gemini-2.0-flash", messages=[{"role":"user","content":"refund"}], temperature=0)
print(ok)
```

**Output**

```
True
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** Mirrors mapping a Colab secret into `os.environ` before any call.
- **Line 2** Confirms the envelope is healthy again for Monday batching.

> <font color='green'>**Result**</font> Environment variables let mentors rotate keys without editing every cell.

### <font color='green'>Extending it: never echo the secret</font>

> <font color='purple'>**What safe check can we print for learners?**</font>

```python
print("key_loaded", os.environ.get("GEMINI_KEY") is not None)
```

**Output**

```
key_loaded True
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** Reports presence only, avoiding accidental key display in chat logs.

> <font color='green'>**Result**</font> Mentors verify configuration without leaking credentials.

<p align="center"><img src="images/04_quota_drain_bar.png" alt="Bar chart comparing invented weekend API calls after a key leak versus zero calls when the key stays in a Colab secret" width="900"></p>

### <font color='purple'>Quiz 3</font>

**Question:** Where should the campus demo key live for Seller A notebooks?

**Options:**
- A) Colab secret mapped into `GEMINI_KEY`
- B) First code cell as a plain string pushed to Git
- C) Issue title on GitHub
- D) Y-axis label on a chart

**Correct Answer:** A

**Explanation:**
- **A)** Secrets become env vars without appearing in saved cells.
- **B)** Git history keeps leaked strings forever.
- **C)** Titles are public metadata.
- **D)** Chart labels are not key stores.

---

## <font color='blue'>Topic 4: Templates</font> `24 min`

> <font color='purple'>**How do placeholders keep instructions separate from ticket text?**</font>

Seller A reuses one refund prompt for **29** rows. Named placeholders mirror dictionary keys: the template string stays fixed while `<<TICKET>>` and `<<POLICY>>` swap per row.

### <font color='green'>Example: multiline template skeleton</font>

> <font color='purple'>**Does the template span multiple lines before filling?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expected: words `template` and `multiline`. Common guess: single-line only.

We define a multiline template string with placeholders before filling any ticket row.

```python
template="TASK: refund reply\n<<TICKET>>\n<<POLICY>>\nEND"
print("template", "multiline" if template.count("\n")>=2 else "single")
```

**Output**

```
template multiline
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** Uses newline delimiters so tasks, ticket text, and policy snippets occupy separate visual blocks.
- **Line 2** Prints a tag mentors can grep during peer review.

> <font color='green'>**Result**</font> Multiline templates mirror how policy and buyer data should not blur together.

### <font color='green'>Extending it: fill ticket placeholder</font>

> <font color='purple'>**What string replaces `<<TICKET>>` for SA006?**</font>

```python
filled=template.replace("<<TICKET>>","SA006 refund in transit").replace("<<POLICY>>","P1 refund window")
print(filled.split("\n")[1])
```

**Output**

```
SA006 refund in transit
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** Chains `replace` for each named slot instead of concatenating ad hoc strings.
- **Line 2** Shows the second line now holds buyer-specific text only.

> <font color='green'>**Result**</font> Placeholders make variable inputs obvious during code review.

### <font color='green'>Extending it: count Monday queue rows</font>

> <font color='purple'>**How many tickets and refund intents are waiting in CSV?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expected: `120` and `29`. Link counts to Anika's Monday batch plan.

```python
from pathlib import Path
rows=Path("data/seller_a_support_tickets.csv").read_text().strip().split("\n")
body=[ln.split(",") for ln in rows[1:]]
refund=sum(1 for p in body if p[2]=="refund")
print(len(body), refund)
```

**Output**

```
120 29
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** Reads the uploaded CSV without `open()` in learner cells—`Path.read_text` matches other GenAI lectures.
- **Line 4** Counts rows whose intent column equals `refund`.

> <font color='green'>**Result**</font> Template batch size is grounded in the same counts shown in the Scenario bullets.

<p align="center"><img src="images/05_closing_ready_bar.png" alt="Bar chart showing 29 refund tickets aligned with four API guard stages request roles secret and template" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** Why add delimiter lines such as `<<TICKET>>` in a template?

**Options:**
- A) Hide GPU type
- B) Split instructions from input data
- C) Delete JSON keys
- D) Train a random forest

**Correct Answer:** B

**Explanation:**
- **A)** Hardware is unrelated to prompt layout.
- **B)** Sections show the model what is policy versus buyer text.
- **C)** JSON keys remain when responses are structured later.
- **D)** Training classical models is a different module.

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Could Anika safely drain quota on 29 refund templates Monday morning?**</font>

Yes, when four guards line up: name `model`, `messages`, and `temperature`; resend the full role list; load `GEMINI_KEY` from a Colab secret; and fill delimiter-separated templates per ticket row.

> <font color="red">**🎯 Instructor Note**</font> Reveal the opening poll: **secret**. Compare weekend quota loss with today's env-based calls.

```python
os.environ["GEMINI_KEY"]="ixigo-campus-demo-2610"
print("ready", len(body)==120 and refund==29)
```

**Output**

```
ready True
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** Restores the demo secret after Topic 3's wrong-key demo.
- **Line 2** Reuses `body` and `refund` from Topic 4 to confirm queue counts before live calls.

> <font color='purple'>**Walk the four guards on one refund row**</font>

```python
prompt=template.replace("<<TICKET>>",body[5][4]).replace("<<POLICY>>","P1")
msg=[{"role":"system","content":"Seller A SHOP-A desk"},{"role":"user","content":prompt}]
text=chat(model="gemini-2.0-flash", messages=msg, temperature=0.2)["text"][:12]
print(text)
```

**Output**

```
Short desk a
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** Fills placeholders with a real question cell from the CSV row index used in class.
- **Line 3** Posts system plus user roles and reads `text` from the envelope—Topic 1 and Topic 2 together.

<p align="center"><img src="images/01_refund_ticket_counts.png" alt="Bar chart closing reminder of 29 refund tickets among 120 Seller A support rows" width="900"></p>

### <font color='green'>Outcome</font>

| Stage | Risk on Seller A desk | Mitigation |
|:--|:--|:--|
| Chat request | Wrong field named | Call `chat` with `model`, `messages`, `temperature`; read `text` |
| Roles | Lost buyer context | Resend full `system`, `user`, `assistant` history each call |
| Secret | Quota drain from Git leak | Map Colab secret to `GEMINI_KEY`; never hard-code in cells |
| Template | Policy mixed with PII | Multiline template with `<<TICKET>>` and `<<POLICY>>` delimiters |

> <font color='green'>**Therefore,**</font> structured requests, resent roles, env keys, and delimiter templates let Seller A answer **29** refund tickets inside a **120**-row Monday queue without repeating Anika's weekend quota loss.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Identify the model, messages and sampling parameters in a chat completion request | `model`, `messages`, and `temperature` are explicit top-level fields. |
| Call a hosted LLM API, extracting the generated text from the response envelope | Generated words live under `text`; errors surface on the same envelope. |
| Construct a multi-turn message list using system, user and assistant roles | Four roles travel together; append turns in Colab, resend all to the API. |
| Explain why a chat API is stateless and prior turns must be resent | The server keeps no chat memory; only the posted `messages` list counts. |
| Explain why an API key must never be hard-coded in a script or notebook | Public repos and bots spend keys; env vars and secrets rotate safely. |
| Build a reusable prompt template with named placeholders for the variable inputs | `<<TICKET>>` and `<<POLICY>>` swap per row without rewriting instructions. |
| Construct a prompt that separates instructions from input data using delimiters | Newline sections keep task, buyer text, and policy visually distinct. |
| **Practical value** | One template and one secret-backed notebook can draft refund replies for every SHOP-A ticket without leaking keys or blending policy with buyer text. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.