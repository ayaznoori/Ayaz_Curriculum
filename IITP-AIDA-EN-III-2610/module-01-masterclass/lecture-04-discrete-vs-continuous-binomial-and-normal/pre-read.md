## <span style="color:#2F7DDE">Discrete vs Continuous: Binomial and Normal</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
CUR["<b>Current Session</b><br/>Discrete vs Continuous: Binomial and Normal"]
Q["<b>The Big Question</b><br/><i>When do you count successes, and when do you measure a smooth time?</i>"]
CV["<b>Course use case</b><br/>Binomial chance for 10 of 12 on-time ships; normal curve for 120 delivery hours"]
RL["<b>Real-world example</b><br/>Board exam marks are whole numbers; your phone battery % feels smooth between whole values"]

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

- <span style="color:#D9660B">**Classify**</span> coupon counts vs delivery hours.
- <span style="color:#D9660B">**Compute**</span> binomial probability for 10 successes in 12 trials.
- <span style="color:#D9660B">**Standardise**</span> 72 hours with mean near **49.31**.
- <span style="color:#D9660B">**Apply**</span> the 68–95 empirical bands.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Discrete vs continuous; Binomial; Normal and z-scale; Empirical rule.
