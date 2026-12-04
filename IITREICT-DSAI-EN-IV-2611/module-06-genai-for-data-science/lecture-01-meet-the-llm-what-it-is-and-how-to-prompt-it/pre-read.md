## <span style="color:#2F7DDE">Meet the LLM: What It Is and How to Prompt It</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Meet the LLM: What It Is and How to Prompt It"]
  Q["<b>The Big Question</b><br/><i>How do you use chat for hostel tickets without trusting wrong counts?</i>"]
  CV["<b>Course use case</b><br/>Draft prompts on north hostel tickets then check counts in Colab on 120 rows"]
  RL["<b>Real-world example</b><br/>You ask a friend to summarise lecture notes but still verify dates on the syllabus"]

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

Have you ever wondered why chat guesses duplicate mess charges without seeing your sheet?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**explain**</span> what a large language model does at a high level for desk work.
- <span style="color:#D9660B">**use**</span> ChatGPT or Claude chat for one analytical question on tickets.
- <span style="color:#D9660B">**write**</span> a clear first prompt with task facts and output shape.
- <span style="color:#D9660B">**identify**</span> when chat is risky for exact counts versus rough themes.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> LLMs; Prompting Basics; Capabilities and Limits.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Intern Isha asked chat for duplicate wallet mess charges on BLOCK-A without pasting data.

The warden acted on a guess eleven tickets away from the notebook.

A **large language model** means a text tool trained to continue sentences from your prompt.

You will pair chat with **Google Colab** on **hostel_help_tickets.csv**.

A <span style="color:#D9660B">**prompt**</span> means the full message you send chat including instructions and pasted facts.

> <span style="color:#2F7DDE">**Think about it:**</span> If the reply sounds confident, why still run pandas on the CSV?

---

### <span style="color:#2F7DDE">Hostel Ticket Desk Puzzle</span>

Facts for ticket **T-014**:

| Field | Value |
|:--|:--|
| Field | Value |
| Block | BLOCK-A |
| Issue | duplicate mess charge |
| Amount | ₹120 |

<span style="color:#D9660B">**What you want to happen:**</span>

- State task and block in one chat message.
- Paste three sample rows when asking for themes.
- Match duplicate count between chat guess and notebook.

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - What breaks when you omit the CSV row count?
> - Why keep counts in Colab instead of chat alone?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. Chat gave count 8. Notebook shows 19. Which do you trust?**
Hint: Think exact arithmetic.

**2. A prompt missing block name risks what?**
Hint: Picture invented context.

**3. LLM strength: summarise tickets or sum rupees exactly?**
Hint: Split language versus math.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**What belongs in your first prompt so chat does not invent BLOCK-A counts?**</span>
>
> Which task stays in pandas even if chat drafts text?
