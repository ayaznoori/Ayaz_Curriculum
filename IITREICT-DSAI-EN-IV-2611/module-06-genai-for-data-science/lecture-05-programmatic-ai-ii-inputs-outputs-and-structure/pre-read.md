## <span style="color:#2F7DDE">Programmatic AI II: Inputs, Outputs, and Structured Responses</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Programmatic AI II: Inputs, Outputs, and Structured Responses"]
  Q["<b>The Big Question</b><br/><i>How do you parse JSON labels from mock_llm across every ticket row?</i>"]
  CV["<b>Course use case</b><br/>Request JSON intent labels and loop hostel_help_tickets.csv in Colab"]
  RL["<b>Real-world example</b><br/>You fill a standard invoice form so accounts software can read each field"]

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

Have you ever wondered why free text replies break when you merge columns?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**build**</span> structured inputs that state column names and allowed labels.
- <span style="color:#D9660B">**interpret**</span> JSON text from the model into Python dict fields.
- <span style="color:#D9660B">**check**</span> error replies when JSON is cut off or malformed.
- <span style="color:#D9660B">**apply**</span> a loop that labels each row and appends results to a list.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Structured Inputs and Outputs; JSON Responses; Error Handling.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Merchant desk merged chat paragraphs into pandas and broke sorting.

**JSON** means labeled fields in braces that code can read field by field.

You will loop **mock_llm** on ticket rows.

A <span style="color:#D9660B">**structured output**</span> means a reply shaped as fields like intent and block instead of one paragraph.

> <span style="color:#2F7DDE">**Think about it:**</span> What breaks if the model adds prose outside the braces?

---

### <span style="color:#2F7DDE">JSON Label Puzzle</span>

Target fields for ticket **T-021**:

| Field | Example |
|:--|:--|
| Field | Example |
| intent | billing |
| block | BLOCK-B |

<span style="color:#D9660B">**What you want to happen:**</span>

- Ask for JSON only in the prompt.
- Parse intent into a column.
- Skip or retry rows with bad JSON.

Here is how it might start. You do not need to understand it yet.

```python
import json
data = json.loads('{"intent": "billing"}')
print(data["intent"])
```

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - How do you detect truncated JSON?
> - Why loop rows instead of one giant prompt?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. json.loads turns text into what?**
Hint: Think dict in Python.

**2. Malformed JSON should stop or skip the row?**
Hint: Picture error handling.

**3. Structured output helps pandas how?**
Hint: Columns need consistent fields.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**Which two fields must every ticket JSON include?**</span>
>
> How do you handle one broken row without stopping the loop?
