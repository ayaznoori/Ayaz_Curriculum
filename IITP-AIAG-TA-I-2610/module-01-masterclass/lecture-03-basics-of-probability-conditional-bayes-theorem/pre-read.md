## <span style="color:#2F7DDE">Basics of Probability, Conditional & Bayes Theorem</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Basics of Probability, Conditional & Bayes Theorem"]
  Q["<b>The Big Question</b><br/><i>When a quick test fails, how rare are true defects?</i>"]
  CV["<b>Course use case</b><br/>Read 120 SHOP-A quality checks and update defect risk after a fail flag"]
  RL["<b>Real-world example</b><br/>A weather app says rain: you update your carry-umbrella chance, not start over"]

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

Have you ever heard "the test failed" and assumed the item must be bad?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Compute**</span> defect and good chances as complements on 120 rows.
- <span style="color:#D9660B">**Multiply**</span> chances for independent promos and for picks without replacement.
- <span style="color:#D9660B">**Read**</span> a two-way table of fail flags and true defects.
- <span style="color:#D9660B">**Update**</span> defect risk after a fail using Bayes' rule.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Probability and complement; Multiplication rule; Conditional probability; Bayes' theorem.

---

### <span style="color:#2F7DDE">The Fail Test Puzzle</span>

| Group | Count |
|:------|:-----:|
| Test fail and truly defective | 14 |
| Test fail but good item | 6 |

> <span style="color:#D9660B">**Wonder about this:**</span> Is a fail closer to a 70% defect chance or 85%?

Bring guesses to the session.
