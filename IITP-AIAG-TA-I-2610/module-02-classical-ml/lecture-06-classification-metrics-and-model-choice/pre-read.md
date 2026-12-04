        ## <span style="color:#2F7DDE">Classification Metrics and Model Choice</span>

        ### <span style="color:#2F7DDE">Mental Map</span>

        ```mermaid
        %%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
        flowchart TB
          CUR["<b>Current Session</b><br/>Classification Metrics and Model Choice"]
          Q["<b>The Big Question</b><br/><i>Why not accuracy alone?</i>"]
          CV["<b>Course use case</b><br/>Compute precision and recall on SHOP-A alerts"]
          RL["<b>Real-world example</b><br/>Spotting rare wrong answers in a long quiz"]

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

        Have you ever scored a test by only counting total marks?

        By the end of this session, you will be able to:

        - <span style="color:#D9660B">**practice**</span> one skill from the topic list.
- <span style="color:#D9660B">**read**</span> outputs before trusting a score.
- <span style="color:#D9660B">**explain**</span> the idea in plain words.
- <span style="color:#D9660B">**apply**</span> the step on Seller A rows.

        > <span style="color:#2F7DDE">**Topics you will meet:**</span> Confusion matrix; Cost of each error; Precision, recall and F1; Decision threshold; Accuracy on imbalanced data; Baseline model to beat; Comparing models on one metric.
        >
        > Join the session to learn each of these in detail.

        ---

        ### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

        High accuracy masked every miss.

        A <span style="color:#D9660B">**confusion matrix**</span> counts four prediction outcomes.

        ---

        ### <span style="color:#2F7DDE">Matrix Puzzle</span>

        | cell | meaning |
        |:--|:--|
        | FN | missed late |

        ---

        ### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

        Which metric punishes false negatives?
