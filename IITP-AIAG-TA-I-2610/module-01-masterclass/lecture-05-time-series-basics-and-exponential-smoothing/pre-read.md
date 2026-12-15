## <span style="color:#2F7DDE">Time Series Basics and Exponential Smoothing</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Time Series Basics and Exponential Smoothing"]
  Q["<b>The Big Question</b><br/><i>Why can't you shuffle days like random parcel rows?</i>"]
  CV["<b>Course use case</b><br/>Decompose 120 IRCTC-style booking days and forecast with Holt-Winters"]
  RL["<b>Real-world example</b><br/>A rail counter staffs weekends after a weekly seasonal forecast"]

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

Why can't you shuffle days like random parcel rows?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Name**</span> trend, season, cycle, and noise on a daily booking curve
- <span style="color:#D9660B">**Hold out**</span> the last calendar days instead of shuffling
- <span style="color:#D9660B">**Decompose**</span> **96** train days with a weekly period of seven
- <span style="color:#D9660B">**Forecast**</span> with simple ES, Holt, and Holt-Winters while stating smoothing levels

> <span style="color:#2F7DDE">**Topics you will meet:**</span> time-ordered splits; seasonal decomposition; simple exponential smoothing; Holt; Holt-Winters
>
> Join the session to learn each of these in detail.