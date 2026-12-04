## <span style="color:#2F7DDE">Zero-Shot and Few-Shot Prompting for Analysis</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Zero-Shot and Few-Shot Prompting for Analysis"]
  Q["<b>The Big Question</b><br/><i>How do labeled ticket examples steer chat before you paste the full CSV?</i>"]
  CV["<b>Course use case</b><br/>Classify CRED-style rewards lines on hostel_help_tickets.csv with zero then three examples"]
  RL["<b>Real-world example</b><br/>You show two solved math problems before asking a third similar one"]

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

Have you ever wondered why one example line changes how chat labels wifi complaints?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**explain**</span> zero-shot versus few-shot prompting on ticket text.
- <span style="color:#D9660B">**demonstrate**</span> three labeled lines inside the prompt before new tickets.
- <span style="color:#D9660B">**compare**</span> zero-shot and few-shot on the same intent label set.
- <span style="color:#D9660B">**apply**</span> few-shot labels to classify or extract fields from ticket rows.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Zero-Shot; Few-Shot Prompting.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Isha labeled wifi outages with no examples and chat mixed billing words.

**Few-shot** means you paste solved examples before the new ticket lines.

You will log prompts beside pandas checks in Colab.

A <span style="color:#D9660B">**zero-shot**</span> means asking the model with instructions only and no labeled examples.

> <span style="color:#2F7DDE">**Think about it:**</span> When would one example beat a long rule paragraph?

---

### <span style="color:#2F7DDE">Ticket Label Puzzle</span>

Example lines you might paste:

| Ticket text | Label |
|:--|:--|
| Ticket text | Label |
| WiFi down in wing 2 | network |
| Mess charge twice | billing |

<span style="color:#D9660B">**What you want to happen:**</span>

- Try zero-shot on five unseen lines.
- Add three examples and relabel the same five.
- Record which labels improved.

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - Can examples contradict each other?
> - What example count fits before the prompt gets too long?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. Zero-shot means what labeled example count?**
Hint: Count examples in prompt.

**2. Examples placed before or after the new ticket?**
Hint: Picture teaching order.

**3. When might zero-shot be enough?**
Hint: Think simple single-word labels.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**Which three examples best teach the billing versus network split?**</span>
>
> Did few-shot beat zero-shot on ticket **T-044**?
