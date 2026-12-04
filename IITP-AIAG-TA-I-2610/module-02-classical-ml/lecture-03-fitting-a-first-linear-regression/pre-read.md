        ## <span style="color:#2F7DDE">Fitting a First Linear Regression</span>

        ### <span style="color:#2F7DDE">Mental Map</span>

        ```mermaid
        %%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
        flowchart TB
          CUR["<b>Current Session</b><br/>Fitting a First Linear Regression"]
          Q["<b>The Big Question</b><br/><i>How does one straight line predict hours?</i>"]
          CV["<b>Course use case</b><br/>Fit distance to delivery_hours in Colab"]
          RL["<b>Real-world example</b><br/>Estimating auto fare from kilometres on a map"]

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

        Have you ever guessed a cab fare from distance alone?

        By the end of this session, you will be able to:

        - <span style="color:#D9660B">**practice**</span> one skill from the topic list.
- <span style="color:#D9660B">**read**</span> outputs before trusting a score.
- <span style="color:#D9660B">**explain**</span> the idea in plain words.
- <span style="color:#D9660B">**apply**</span> the step on Seller A rows.

        > <span style="color:#2F7DDE">**Topics you will meet:**</span> Linear regression idea; Least-squares fit; Simple regression in scikit-learn; Slope and intercept; Prediction by hand.
        >
        > Join the session to learn each of these in detail.

        ---

        ### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

        Riya drew a line by eye and missed traffic.

        A <span style="color:#D9660B">**slope**</span> tells extra hours per kilometre.

        ---

        ### <span style="color:#2F7DDE">Line Puzzle</span>

        | km | 12 |
        |:--|:--|
        | predict | ? |

        ---

        ### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

        Which two numbers multiply for 12 km?
