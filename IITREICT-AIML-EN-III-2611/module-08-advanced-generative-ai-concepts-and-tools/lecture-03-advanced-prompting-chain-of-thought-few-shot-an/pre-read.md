## <span style="color:#2F7DDE">Advanced Prompting: Chain-of-Thought, Few-Shot and Context Injection</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Advanced Prompting: Chain-of-Thought, Few-Shot and Context Injection"]
  Q["<b>The Big Question</b><br/><i>How do reasoning steps, solved examples, and policy text keep investor chat routes honest?</i>"]
  CV["<b>Course use case</b><br/>Triage Groww-style investor lines on groww_investor_queries.csv with CoT, few-shot Route pairs, and policy_snippet injection"]
  RL["<b>Real-world example</b><br/>You show two worked refund cases before asking how to handle a third mixed case"]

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

Have you ever watched chat pick the wrong team because the policy paragraph never left the spreadsheet?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**ask**</span> the model to show reasoning steps before it names a route.
- <span style="color:#D9660B">**paste**</span> two solved input-to-route examples so replies keep the same shape.
- <span style="color:#D9660B">**attach**</span> policy text from your sheet beside the customer question.
- <span style="color:#D9660B">**combine**</span> those pieces into one prompt you can re-run and audit in Colab.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Chain-of-Thought; Few-Shot Prompting; Context Injection.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Ira copied only the angry investor sentence into chat and sent a KYC clash to the redeem desk.

**Chain-of-thought** means you ask for visible reasoning before the final route label.

**Few-shot** means you paste solved ticket lines that show the label style you want.

You will log prompts beside pandas checks, the same habit you used when structured prompts fed Gemini last session.

A <span style="color:#D9660B">**context injection**</span> means pasting the policy paragraph from your row into the prompt with the query.

> <span style="color:#2F7DDE">**Think about it:**</span> When would policy text matter more than another example pair?

---

### <span style="color:#2F7DDE">Investor Route Puzzle</span>

Picture a campus investing help desk beside IIT hostels. Each row stores the customer words and a short policy note.

| Customer line | Policy note on file |
|:--|:--|
| Sell units today; nominee name mismatched | KYC must match PAN and Aadhaar within one character |
| Need ELSS tax proof before March | ELSS gains taxed at slab after lock-in |

<span style="color:#D9660B">**What you want to happen:**</span>

- Try a one-line prompt and note the route chat picks.
- Add reasoning steps and two solved examples.
- Paste the policy note and compare the new route.

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - Can steps fix a ticket that mentions both withdraw and KYC words?
> - What breaks if examples disagree with the policy note?

---

### <span style="color:#2F7DDE">Think It Through</span>

**1. Steps before the label**

If chat must choose between redeem and KYC, would you rather see its steps or only the final word?

**2. Example pair count**

How many solved tickets would you paste before the prompt feels too long for a phone screen?

**3. Missing policy rows**

If the spreadsheet cell is blank, should chat guess policy or should the mentor pause the ticket?

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**When a withdraw request and a KYC policy note disagree, what must appear in the prompt so the route lands on the right desk?**</span>

Bring your Colab notebook from structured prompting. Upload the session `data/` folder before Topic 1 so `mock_llm.py` and the CSV sit beside your cells.