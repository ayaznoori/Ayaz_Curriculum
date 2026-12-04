## <span style="color:#2F7DDE">Structured Prompting: Instructions, Roles, Constraints, Iteration</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Structured Prompting: Instructions, Roles, Constraints, Iteration"]
  Q["<b>The Big Question</b><br/><i>How do maintenance coordinators reuse one prompt template across hostel tickets?</i>"]
  CV["<b>Course use case</b><br/>Build Urban Company-style role and format templates on recurring ticket types"]
  RL["<b>Real-world example</b><br/>You fill the same club event form each year with updated dates only"]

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

Have you ever wondered why chat drifts when you skip the role line?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**design**</span> a prompt with explicit instructions role and constraints.
- <span style="color:#D9660B">**plan**</span> iteration steps when the first reply misses the format.
- <span style="color:#D9660B">**build**</span> a fixed output format such as a three-line summary block.
- <span style="color:#D9660B">**check**</span> edge cases like empty ticket text or extra-long complaints.
- <span style="color:#D9660B">**write**</span> one reusable template for nightly BLOCK-A billing triage.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Structured Prompting; Instructions; Roles; Constraints; Output Format; Edge Cases.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Coordinators rewrote prompts nightly until billing summaries mixed hostel blocks.

**Structured prompting** means separating role task limits and output shape in one template.

You will test templates against **hostel_help_tickets.csv** rows in Colab.

A <span style="color:#D9660B">**constraint**</span> means a hard rule such as max words or allowed labels in the reply.

> <span style="color:#2F7DDE">**Think about it:**</span> What breaks if you omit max length on a one-line summary task?

---

### <span style="color:#2F7DDE">Template Block Puzzle</span>

Sections in one reusable prompt:

| Section | Content |
|:--|:--|
| Section | Content |
| Role | north hostel analyst |
| Format | three bullets |
| Constraint | no invented roll numbers |

<span style="color:#D9660B">**What you want to happen:**</span>

- Add role line before task.
- Force bullet format in output.
- Retry once when format breaks.

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - Which section stops invented student rolls?
> - How do you test an empty ticket body?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. Role line tells the model what?**
Hint: Think job hat.

**2. Output format section controls what?**
Hint: Picture bullet versus paragraph.

**3. Empty ticket text is what type of case?**
Hint: Recall edge-case testing.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**What constraint stops chat from inventing roll numbers?**</span>
>
> Which iteration changed the billing summary most?
