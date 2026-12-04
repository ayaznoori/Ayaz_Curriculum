        ## <span style="color:#2F7DDE">PCA and Anomaly Detection</span>

        ### <span style="color:#2F7DDE">Mental Map</span>

        ```mermaid
        %%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
        flowchart TB
          CUR["<b>Current Session</b><br/>PCA and Anomaly Detection"]
          Q["<b>The Big Question</b><br/><i>How to spot odd rows?</i>"]
          CV["<b>Course use case</b><br/>Run PCA and isolation forest on SHOP-A parcels"]
          RL["<b>Real-world example</b><br/>Finding one wildly different answer sheet in a pile"]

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

        Have you ever spotted one outlier mark in a class histogram?

        By the end of this session, you will be able to:

        - <span style="color:#D9660B">**practice**</span> one skill from the topic list.
- <span style="color:#D9660B">**read**</span> outputs before trusting a score.
- <span style="color:#D9660B">**explain**</span> the idea in plain words.
- <span style="color:#D9660B">**apply**</span> the step on Seller A rows.

        > <span style="color:#2F7DDE">**Topics you will meet:**</span> PCA projection; Reducing to components; Choosing component count; Isolation forest idea; Flagging anomalies.
        >
        > Join the session to learn each of these in detail.

        ---

        ### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

        Weight spikes blended until PCA and isolation forest.

        A <span style="color:#D9660B">**component**</span> is a new combined column from PCA.

        ---

        ### <span style="color:#2F7DDE">Anomaly Puzzle</span>

        | contamination | 0.05 |
        |:--|:--|


        ---

        ### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

        Does isolation forest need labels?
