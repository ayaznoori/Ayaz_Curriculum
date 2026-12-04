        ## <span style="color:#2F7DDE">Decision Trees and Random Forests</span>

        ### <span style="color:#2F7DDE">Mental Map</span>

        ```mermaid
        %%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
        flowchart TB
          CUR["<b>Current Session</b><br/>Decision Trees and Random Forests"]
          Q["<b>The Big Question</b><br/><i>Why limit tree depth?</i>"]
          CV["<b>Course use case</b><br/>Train a tree and forest on parcel rows"]
          RL["<b>Real-world example</b><br/>Twenty questions game with too many personal questions"]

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

        Have you ever over-fit a story with too many details?

        By the end of this session, you will be able to:

        - <span style="color:#D9660B">**practice**</span> one skill from the topic list.
- <span style="color:#D9660B">**read**</span> outputs before trusting a score.
- <span style="color:#D9660B">**explain**</span> the idea in plain words.
- <span style="color:#D9660B">**apply**</span> the step on Seller A rows.

        > <span style="color:#2F7DDE">**Topics you will meet:**</span> Decision tree splits; Training a decision tree; Limiting tree depth; Parameter vs hyperparameter; Bagging: many samples, one vote; Random forest.
        >
        > Join the session to learn each of these in detail.

        ---

        ### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

        Deep tree sang on train only.

        A <span style="color:#D9660B">**split**</span> sends rows left or right by a cutoff.

        ---

        ### <span style="color:#2F7DDE">Depth Puzzle</span>

        | max_depth | 3 |
        |:--|:--|


        ---

        ### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

        Parameter or hyperparameter: split threshold?
