        ## <span style="color:#2F7DDE">Tuning an XGBoost Model</span>

        ### <span style="color:#2F7DDE">Mental Map</span>

        ```mermaid
        %%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
        flowchart TB
          CUR["<b>Current Session</b><br/>Tuning an XGBoost Model"]
          Q["<b>The Big Question</b><br/><i>When to stop boosting rounds?</i>"]
          CV["<b>Course use case</b><br/>Tune XGBoost on SHOP-A rows in Colab"]
          RL["<b>Real-world example</b><br/>Stopping exam practice when mock score drops"]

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

        Have you ever kept studying past the point mock scores fell?

        By the end of this session, you will be able to:

        - <span style="color:#D9660B">**practice**</span> one skill from the topic list.
- <span style="color:#D9660B">**read**</span> outputs before trusting a score.
- <span style="color:#D9660B">**explain**</span> the idea in plain words.
- <span style="color:#D9660B">**apply**</span> the step on Seller A rows.

        > <span style="color:#2F7DDE">**Topics you will meet:**</span> Early stopping; Sampling and regularisation settings; Native categorical features; Overfitting curves; XGBoost vs LightGBM.
        >
        > Join the session to learn each of these in detail.

        ---

        ### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

        Training kept climbing while validation stalled.

        A <span style="color:#D9660B">**early stopping**</span> halts when validation stops gaining.

        ---

        ### <span style="color:#2F7DDE">Stop Puzzle</span>

        | round | 40 |
        |:--|:--|


        ---

        ### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

        Which curve should plateau before you stop?
