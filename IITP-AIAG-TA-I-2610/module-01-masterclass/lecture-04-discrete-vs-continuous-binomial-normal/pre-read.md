## <span style="color:#2F7DDE">Discrete vs Continuous, Binomial, Normal</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Discrete vs Continuous, Binomial, Normal"]
  Q["<b>The Big Question</b><br/><i>When do you count successes versus measure minutes?</i>"]
  CV["<b>Course use case</b><br/>Model late stops with binomial and delivery minutes with normal z-scores"]
  RL["<b>Real-world example</b><br/>You count how many of five free throws go in versus measuring throw speed"]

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

Have you ever stared at a messy table and wondered what to fix first?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Classify**</span> Counts versus measured minutes.
- <span style="color:#D9660B">**Compute**</span> Binomial probability for k successes.
- <span style="color:#D9660B">**Standardise**</span> A minute value to z.
- <span style="color:#D9660B">**Apply**</span> The 68 percent rule within one sd.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Discrete vs continuous; Binomial; Normal and z-scale; Empirical rule.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Seller A ships many small parcels each week. One missing note or duplicate row can change a zone summary.

This session gives you a checklist before any chart or model.

> <span style="color:#2F7DDE">**Think about it:**</span> Would you trust a average computed on duplicate rows?

---

### <span style="color:#2F7DDE">Seller A desk puzzle</span>

| Step | You want |
|:--|:--|
| 1 | Know what one row means |
| 2 | See which columns have blanks |
| 3 | Send a clean table forward |

<span style="color:#D9660B">**Wonder about this:**</span>

- How many rows disappear when duplicates leave?
- Which fill value keeps typical pack times honest?
