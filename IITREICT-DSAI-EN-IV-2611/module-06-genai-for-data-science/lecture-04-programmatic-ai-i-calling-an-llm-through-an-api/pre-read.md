## <span style="color:#2F7DDE">Programmatic AI I: Calling an LLM through an API</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Programmatic AI I: Calling an LLM through an API"]
  Q["<b>The Big Question</b><br/><i>How does the payments squad label 120 tickets from Python instead of copy-paste?</i>"]
  CV["<b>Course use case</b><br/>Call mock_llm in Colab with a demo key on hostel_help_tickets.csv"]
  RL["<b>Real-world example</b><br/>You tap send on a food app instead of walking to the counter each time"]

  CUR ==> Q
  Q ==>|&nbsp;Used in the course&nbsp;| CV
  Q ==>|&nbsp;Seen in real life&nbsp;| RL

  classDef currSes fill:#ef6c00,stroke:#e65100,color:#ffffff,stroke-width:3px
  classDef ask fill:#1565c0,stroke:#0d47a1,color:#ffffff,stroke-width:3px
  classDef val fill:#2e7d32,stroke:#1b5e20,color:#ffffff,stroke-width:3px

  class CUR currSes
  class Q ask
  class CV,RL val

  linkStyle default stroke-width:3px
```

---

### <span style="color:#2F7DDE">What You'll Learn</span>

Have you ever wondered why the notebook can label tickets while you sleep?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**explain**</span> a web request interface in plain words for sending text and reading replies.
- <span style="color:#D9660B">**apply**</span> one Python call that passes a prompt and returns model text.
- <span style="color:#D9660B">**use**</span> a demo key safely without sharing it in chat screenshots.
- <span style="color:#D9660B">**compare**</span> batch notebook calls with manual chat copy for twenty tickets.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> LLM APIs; API Keys; Calling an LLM from Python.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Paytm-style squad pasted tickets into chat until wrists hurt on **120** rows.

An **API call** means your notebook sends a prompt over the network and stores the reply.

You will use **mock_llm** inside **Google Colab**.

A <span style="color:#D9660B">**API key**</span> means a secret code that proves your notebook may use the model service.

> <span style="color:#2F7DDE">**Think about it:**</span> Why keep keys in Colab secrets instead of the prompt text?

---

### <span style="color:#2F7DDE">Notebook Call Puzzle</span>

One ticket routed through code:

| Input | Value |
|:--|:--|
| Input | Value |
| ticket_text | OTP not arriving |
| demo key | set in env var |

<span style="color:#D9660B">**What you want to happen:**</span>

- Send one prompt from a function.
- Store reply text in a variable.
- Never print the secret key.

Here is how it might start. You do not need to understand it yet.

```python
import os
key = os.environ["LLM_KEY"]
reply = complete("OTP not arriving", key)
```

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - When does code beat chat for twenty similar tickets?
> - What happens if the key is missing?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. API call happens from where versus browser chat?**
Hint: Think notebook versus tab.

**2. Where should the demo key live?**
Hint: Not inside the prompt.

**3. Reply variable holds what type?**
Hint: Picture text string.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**What one function wraps prompt in and text out?**</span>
>
> How would you call it inside a loop next session?
