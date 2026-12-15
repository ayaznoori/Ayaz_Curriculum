## <span style="color:#2F7DDE">Reliable Prompts and Structured Outputs</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Reliable Prompts and Structured Outputs"]
  Q["<b>The Big Question</b><br/><i>How does a shipping desk turn model words into a fee the checkout screen can read?</i>"]
  CV["<b>Course use case</b><br/>Quote Seller A SHOP-A fees from 120 rows using JSON shapes you parse in Colab"]
  RL["<b>Real-world example</b><br/>Your food delivery app shows ₹0 delivery when the coupon text mixes words and numbers"]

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

Have you ever wondered why a friendly model sentence breaks your notebook the moment you call `json.loads`?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Explain**</span> why step-by-step prompting helps when a desk task adds fees across more than one row.
- <span style="color:#D9660B">**Select**</span> chain-of-thought or direct prompting by counting reasoning steps and token cost.
- <span style="color:#D9660B">**Format**</span> a prompt so the model body returns as JSON with no greeting prose around it.
- <span style="color:#D9660B">**Construct**</span> a JSON schema dictionary that lists required response field names.
- <span style="color:#D9660B">**Configure**</span> a schema-constrained chat call that passes `response_schema` on the request.
- <span style="color:#D9660B">**Design**</span> an output contract that names required fields and fallback values when a key is missing.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Why step-by-step helps; Choosing chain-of-thought; JSON-only prompts; JSON schema; Schema-constrained calls; Output contract and fallback.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

In the **LLM API Calls, Keys and Templates** session you posted `model`, `messages`, and `temperature` to a hosted chat helper and read text from the response envelope.

In **Dictionaries, JSON, Tuples and Sets** you turned JSON text into Python dictionaries and read fields with safe `.get`.

Seller **A** runs a **Delhivery-style** freight desk for shop id **SHOP-A**. Monday’s batch lists **120** quote rows. **18** rows last sprint showed **₹0** because the model wrapped fees in warm sentences and the parser could not find digits.

A **structured output** is a response shape your code agrees on up front—field names, types, and fallbacks—so checkout never guesses from prose.

> <span style="color:#2F7DDE">**Think about it:**</span> What breaks if the model says “four hundred ninety nine rupees” but your parser only hunts for digit characters?

---

### <span style="color:#2F7DDE">Seller A Freight Desk Puzzle</span>

The teaching batch mixes express quotes, COD holds, and four zone fees that must sum to **1840** rupees in the demo.

| Desk lane | Rows in the teaching batch | What goes wrong without structure |
|:--|:--|:--|
| Express quote widget | **120** pending quotes | Checkout shows **₹0** when prose hides numbers |
| COD hold lane | **14** mixed checks | Wrong label blocks warehouse release |
| Zone fee splitter | **4** zones per multi-piece order | One missed row under-charges freight |

<span style="color:#D9660B">**What you want to happen:**</span>

- Ask for JSON-only bodies you can parse with `json.loads`, not regex on greetings.
- Pass a schema on the chat request when intent labels must be stable.
- Write a contract dict that lists required keys and fallback fees before loading all **120** rows.

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - When is chain-of-thought worth about three times the tokens of a direct answer?
> - Which request keyword constrains the response field list besides `temperature`?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. Four zone fees must add to 1840 rupees before Seller A prints a label. Which prompting mode spells intermediate reads first?**
Hint: Think about the difference between a one-line guess and numbered steps.

**2. You receive the string `{"seller_id":"SHOP-A","shipping_fee_rupees":499}` with no extra sentences. What Python type does `json.loads` give you?**
Hint: You built labelled records with curly braces in the dictionaries session.

**3. A row is missing `city` but still has `seller_id` and `shipping_fee_rupees`. What should your contract supply instead of crashing?**
Hint: Recall `.get` with a fallback when a key is absent.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**How do step-by-step prompts, JSON-only bodies, schemas, and contracts work together on one Seller A quote row?**</span>
>
> Which piece would you ship first to prevent another **₹0** checkout bug?