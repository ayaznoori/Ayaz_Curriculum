        ## <span style="color:#2F7DDE">Cross-Validation, Tuning, Pipelines and Rare Classes</span>

        ### <span style="color:#2F7DDE">Mental Map</span>

        ```mermaid
        %%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
        flowchart TB
          CUR["<b>Current Session</b><br/>Cross-Validation, Tuning, Pipelines and Rare Classes"]
          Q["<b>The Big Question</b><br/><i>Why cross-validate?</i>"]
          CV["<b>Course use case</b><br/>Run stratified CV and a pipeline grid on SHOP-A rows"]
          RL["<b>Real-world example</b><br/>Five short quizzes instead of one lucky guess"]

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

        Have you ever trusted one practice test score?

        By the end of this session, you will be able to:

        - <span style="color:#D9660B">**practice**</span> one skill from the topic list.
- <span style="color:#D9660B">**read**</span> outputs before trusting a score.
- <span style="color:#D9660B">**explain**</span> the idea in plain words.
- <span style="color:#D9660B">**apply**</span> the step on Seller A rows.

        > <span style="color:#2F7DDE">**Topics you will meet:**</span> k-fold cross-validation; Stratified splitting; Grid search tuning; Scikit-learn Pipeline; Class weights and resampling.
        >
        > Join the session to learn each of these in detail.

        ---

        ### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

        One split overstated quality.

        A <span style="color:#D9660B">**pipeline**</span> chains scaler and model steps.

        ---

        ### <span style="color:#2F7DDE">CV Puzzle</span>

        | folds | 5 |
        |:--|:--|


        ---

        ### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

        Where does the scaler fit in CV?
