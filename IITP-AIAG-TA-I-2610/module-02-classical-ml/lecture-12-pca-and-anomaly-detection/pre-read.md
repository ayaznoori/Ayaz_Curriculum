## <span style="color:#2F7DDE">PCA and Anomaly Detection</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>PCA and Anomaly Detection"]
  Q["<b>The Big Question</b><br/><i>How do you shrink many parcel columns and still catch weird rows?</i>"]
  CV["<b>Course use case</b><br/>PCA to two axes on SHOP-A parcel rows then isolation forest flags"]
  RL["<b>Real-world example</b><br/>A marketplace trust desk reviews six flagged parcels instead of scanning every column"]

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

How do you shrink many parcel columns and still catch weird rows?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Project**</span> scaled parcel columns to two principal components
- <span style="color:#D9660B">**Justify**</span> keeping two axes with cumulative explained variance near **0.645**
- <span style="color:#D9660B">**Explain**</span> how isolation forests separate outliers with fewer splits
- <span style="color:#D9660B">**Flag**</span> about six anomalies at five percent contamination

> <span style="color:#2F7DDE">**Topics you will meet:**</span> PCA; explained variance; isolation forest; contamination rate
>
> Join the session to learn each of these in detail.