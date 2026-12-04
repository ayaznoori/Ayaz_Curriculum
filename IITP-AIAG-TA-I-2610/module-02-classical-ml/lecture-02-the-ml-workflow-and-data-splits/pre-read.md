        ## <span style="color:#2F7DDE">The ML Workflow and Data Splits</span>

        ### <span style="color:#2F7DDE">Mental Map</span>

        ```mermaid
        %%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
        flowchart TB
          CUR["<b>Current Session</b><br/>The ML Workflow and Data Splits"]
          Q["<b>The Big Question</b><br/><i>How do you split rows without leakage?</i>"]
          CV["<b>Course use case</b><br/>Name late_flag and split 120 SHOP-A rows"]
          RL["<b>Real-world example</b><br/>Exam answer sheets kept separate from practice papers"]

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

        Have you ever wondered why coaches keep one unseen mock test?

        By the end of this session, you will be able to:

        - <span style="color:#D9660B">**practice**</span> one skill from the topic list.
- <span style="color:#D9660B">**read**</span> outputs before trusting a score.
- <span style="color:#D9660B">**explain**</span> the idea in plain words.
- <span style="color:#D9660B">**apply**</span> the step on Seller A rows.

        > <span style="color:#2F7DDE">**Topics you will meet:**</span> Business question and row grain;  ML workflow stages;  Train/test split;  Scaler before the split;  Train, validation, test split;  Held-out evaluation.
        >
        > Join the session to learn each of these in detail.

        ---

        ### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

        Vihaan merged test rows into training.

        A <span style="color:#D9660B">**split**</span> separates teaching rows from scoring rows.

        ---

        ### <span style="color:#2F7DDE">Split Puzzle</span>

        | Set | Rows |
        |:--|:--|
        | test | 30 |

        ---

        ### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

        Where do you tune — train, validation, or test?
