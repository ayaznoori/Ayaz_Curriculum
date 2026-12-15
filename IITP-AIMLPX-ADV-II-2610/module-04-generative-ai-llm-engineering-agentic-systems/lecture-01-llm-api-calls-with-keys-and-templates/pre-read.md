## <span style="color:#2F7DDE">LLM API Calls with Keys and Templates</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>LLM API Calls, Keys and Templates"]
  Q["<b>The Big Question</b><br/><i>How does a seller desk call Gemini without leaking keys or mixing policy with buyer text?</i>"]
  CV["<b>Course use case</b><br/>Draft refund replies for Seller A SHOP-A from 120 support tickets in Colab"]
  RL["<b>Real-world example</b><br/>Campus API club rotates keys after a posted screenshot hits a public channel"]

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

Have you ever wondered why the same buyer question works in a browser chat but breaks the moment your notebook hard-codes a live API key?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Identify**</span> the model name, messages list, and temperature field on one Gemini chat request.
- <span style="color:#D9660B">**Call**</span> a hosted chat API and read generated text from the response envelope.
- <span style="color:#D9660B">**Construct**</span> a multi-turn thread with system, user, and assistant roles for Seller A replies.
- <span style="color:#D9660B">**Explain**</span> why the API is stateless and you must resend prior turns each call.
- <span style="color:#D9660B">**Store**</span> the campus demo key in a Colab secret mapped to `GEMINI_KEY`, not in a cell you push to Git.
- <span style="color:#D9660B">**Build**</span> a reusable prompt template with named placeholders for ticket text.
- <span style="color:#D9660B">**Separate**</span> instructions from buyer data using clear delimiter lines in the prompt.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Chat completion request; Roles and stateless history; API keys and environment variables; Prompt templates and delimiters.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Last module you turned JSON API text into Python dictionaries and read fields with safe `get`.

Earlier you saw in **How AI, LLMs and Prompts Work** that the model only sees the tokens you send in one request, not your whole laptop.

Seller **A** on a **Flipkart-style** marketplace runs a support hub for shop id **SHOP-A**.

Monday brings **120** open tickets, including **29** refund intents.

If the notebook sends the wrong shape, burns quota on a leaked key, or drops an earlier buyer turn, the desk answers the wrong order.

A **chat completion request** is the structured bundle your code posts: model, messages, sampling knobs, and the text answer returned.

> <span style="color:#2F7DDE">**Think about it:**</span> What breaks if buyer text and policy paragraphs share one undelimited blob?

---

### <span style="color:#2F7DDE">Campus API Club Key Puzzle</span>

The API club shares one teaching Gemini key for weekend experiments.

| Situation | What happened |
|:--|:--|
| Friday | A member pasted the key into a public Colab cell |
| Saturday | Bots found the GitHub repo and spammed chat calls |
| Sunday | Quota read zero remaining |
| Monday | Seller A backlog still lists **120** tickets |

<span style="color:#D9660B">**What you want to happen:**</span>

- Load the key from a Colab secret into `os.environ`, never from a committed cell.
- Resend system policy plus buyer turns on every call because the server forgets last time.
- Keep instructions, ticket text, and policy snippets in separate template slots.

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - Which request field holds the buyer sentence versus the model name?
> - Why must a four-turn chat history travel again on the fifth call?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. A request dict lists `model`, `messages`, and `temperature`. Which one is a list of role-content pairs?**
Hint: You built labelled records as dictionaries last session; this list is a sequence of speaker records.

**2. After three successful replies, you add a fourth user message. What must travel with it?**
Hint: Recall the stateless reading limit story from the LLM overview session.

**3. You reuse the same refund template for ticket SA006 and SA009. What changes between calls?**
Hint: Named placeholders mirror dictionary keys you filled from JSON.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**How do request fields, resent roles, env keys, and delimited templates keep Seller A refund replies safe on Monday morning?**</span>
>
> Where would you put the API key so GitHub bots cannot spend your weekend quota?