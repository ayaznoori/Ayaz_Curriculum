        ## <span style="color:#2F7DDE">Multiple Regression, Overfitting, Ridge and Lasso</span>

        ### <span style="color:#2F7DDE">Mental Map</span>

        ```mermaid
        %%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
        flowchart TB
          CUR["<b>Current Session</b><br/>Multiple Regression, Overfitting, Ridge and Lasso"]
          Q["<b>The Big Question</b><br/><i>Why scale before Ridge?</i>"]
          CV["<b>Course use case</b><br/>Train Ridge and Lasso on SHOP-A parcel rows"]
          RL["<b>Real-world example</b><br/>Comparing apples and oranges on a kitchen scale"]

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

        Have you ever mixed units in one sum?

        By the end of this session, you will be able to:

        - <span style="color:#D9660B">**practice**</span> one skill from the topic list.
- <span style="color:#D9660B">**read**</span> outputs before trusting a score.
- <span style="color:#D9660B">**explain**</span> the idea in plain words.
- <span style="color:#D9660B">**apply**</span> the step on Seller A rows.

        > <span style="color:#2F7DDE">**Topics you will meet:**</span> Multiple linear regression; MAE and RMSE; Overfitting vs underfitting; Bias vs variance; Ridge regression; Lasso regression; Scaling before regularisation.
        >
        > Join the session to learn each of these in detail.

        ---

        ### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

        Dev trusted raw grams and kilometres together.

        A <span style="color:#D9660B">**penalty**</span> shrinks large weights.

        ---

        ### <span style="color:#2F7DDE">Penalty Puzzle</span>

        | Model | Need |
        |:--|:--|
        | Ridge | scale |

        ---

        ### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

        Which penalty uses L1?
