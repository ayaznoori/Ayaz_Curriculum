        ## <span style="color:#2F7DDE">From Bagging to Boosting</span>

        ### <span style="color:#2F7DDE">Mental Map</span>

        ```mermaid
        %%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
        flowchart TB
          CUR["<b>Current Session</b><br/>From Bagging to Boosting"]
          Q["<b>The Big Question</b><br/><i>How is boosting different from bagging?</i>"]
          CV["<b>Course use case</b><br/>Train gradient boosting on SHOP-A rows"]
          RL["<b>Real-world example</b><br/>Coaching drill that fixes yesterday's missed shots first"]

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

        Have you ever practiced only the moves you missed?

        By the end of this session, you will be able to:

        - <span style="color:#D9660B">**practice**</span> one skill from the topic list.
- <span style="color:#D9660B">**read**</span> outputs before trusting a score.
- <span style="color:#D9660B">**explain**</span> the idea in plain words.
- <span style="color:#D9660B">**apply**</span> the step on Seller A rows.

        > <span style="color:#2F7DDE">**Topics you will meet:**</span> Boosting idea; Bagging vs boosting; AdaBoost reweighting; Gradient boosting model; Boosting learning rate.
        >
        > Join the session to learn each of these in detail.

        ---

        ### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

        Parallel trees plateaued.

        A <span style="color:#D9660B">**learning rate**</span> scales each new tree.

        ---

        ### <span style="color:#2F7DDE">Boost Puzzle</span>

        | rate | 0.1 |
        |:--|:--|


        ---

        ### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

        What gets reweighted in AdaBoost?
