## <span style="color:#2F7DDE">Structured Prompting: Instructions, Roles, Constraints, Iteration</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Structured Prompting: Instructions, Roles, Constraints, Iteration"]
  Q["<b>The Big Question</b><br/><i>How do you turn a vague chat paste into a prompt pandas can parse—and call Gemini safely from Colab?</i>"]
  CV["<b>Course use case</b><br/>Triage <b>120</b> invented Groww-style investor lines with role/instruction/constraint blocks, iterate messy to structured prompts, return JSON routes, and send the bundle through a free <b>Gemini</b> API key in <b>Google Colab</b>"]
  RL["<b>Real-world example</b><br/>A support lead rewrites “fix this ticket” into clear steps before handing work to a new teammate"]

  CUR ==> Q
  Q ==>|&nbsp;Used in the course&nbsp;| CV
  Q ==>|&nbsp;Seen in real life&nbsp;| RL

  classDef currSes fill:#ff6f00,stroke:#e65100,color:#ffffff,stroke-width:3px
  classDef ask fill:#1565c0,stroke:#0d47a1,color:#ffffff,stroke-width:3px
  classDef val fill:#2e7d32,stroke:#1b5e20,color:#ffffff

  class CUR currSes
  class Q ask
  class CV,RL val

  linkStyle default stroke-width:3px
```

---

### <span style="color:#2F7DDE">What You'll Learn</span>

Have you ever watched a chat reply read beautifully while your notebook still cannot turn it into a column?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Structure**</span> a prompt with explicit **instructions**, a **role**, and **constraints**.
- <span style="color:#D9660B">**Iterate**</span> a prompt draft to improve route quality on messy investor tickets.
- <span style="color:#D9660B">**Control**</span> the **output format** so downstream **pandas** jobs can parse replies.
- <span style="color:#D9660B">**Explain**</span> what an **API key** is and use a free **Gemini** API key to send a prompt from **Colab**.
- <span style="color:#D9660B">**Build**</span> a reusable prompt template for recurring investor triage.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Prompt Engineering; Instructions; Roles; Constraints; Iteration; LLM API Basics.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Last session you tagged **Razorpay-style** merchant routes as generative or predictive and mapped **Gemini** beside **GPT** and **Llama**. Investor desks on the **Groww-style** thread now need the same discipline: the model must read like an analyst, not a poet.

A <span style="color:#D9660B">**structured prompt**</span> names who the model is, what to do, what to avoid, and which shape the answer must take.

> <span style="color:#2F7DDE">**Think about it:**</span> If Ira pastes only the customer sentence into chat, can your notebook still merge the reply with `true_route` in the CSV?

---

### <span style="color:#2F7DDE">Investor Desk Prompt Habit</span>

Mentor Ira triages invented investor chat lines in `groww_investor_queries.csv`—**120** rows with `query_text`, optional `policy_snippet`, and `true_route` for audit.

Bring **Google Colab**, upload `data/`, store a free **Gemini** API key in Colab **Secrets** as `GEMINI_API_KEY`, and keep **pandas** ready to validate parser-ready JSON.

---

### <span style="color:#2F7DDE">Warm-Up Questions</span>

1. Which four labels should every structured prompt include before the investor question?
2. Why mask an API key before printing it in a notebook cell?
3. When a ticket mentions both **redeem** and **KYC**, which prompt part steers compliance-first routing?

We answer these live with runnable cells that mirror the offline `structured_prompts.py` helpers and charts tied to the same counts.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> How do role, constraints, JSON format, iteration, and a Colab **Gemini** key turn Ira’s one-line paste into a reusable investor triage template you can audit beside **pandas**?