        ## <span style="color:#2F7DDE">The ML Workflow and Problem Framing</span>

        ### <span style="color:#2F7DDE">Mental Map</span>

        ```mermaid
        %%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
        flowchart TB
          CUR["<b>Current Session</b><br/>The ML Workflow and Problem Framing"]
          Q["<b>The Big Question</b><br/><i>How do you turn a late-delivery worry into a labelled ML task with honest splits?</i>"]
          CV["<b>Course use case</b><br/>In Colab you name late_flag, pick a metric, and split 120 invented shipments"]
          RL["<b>Real-world example</b><br/>A Flipkart-style hub lead sketches train and test boxes on a whiteboard before models run"]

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

        Have you ever wondered what keeps a notebook running when one cell hits a bad value?

        By the end of this session, you will be able to:

        - <span style="color:#D9660B">**convert**</span> a business worry into a column to predict.
- <span style="color:#D9660B">**choose**</span> a success metric before fitting.
- <span style="color:#D9660B">**split**</span> train validation and test rows.
- <span style="color:#D9660B">**keep**</span> the test set unseen until the final check.

        > <span style="color:#2F7DDE">**Topics you will meet:**</span> ML Workflow; Problem Framing; Success Metrics; Data Splits.
        >
        > Join the session to learn each of these in detail.

        ---

        ### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

        Planner Anya merged this week's deliveries into training and cheered high accuracy.

        **Train validation test** means three disjoint row sets with separate jobs.

        > <span style="color:#2F7DDE">**Think about it:**</span> What happens if the desk stops at page one during rush hour?

        ---

        ### <span style="color:#2F7DDE">Late Delivery Split Puzzle</span>

        | Set | Rows |
        |:----------:|:----------:|
        | train | 72 |
| validation | 24 |
| test | 24 |

        <span style="color:#D9660B">**What you want to happen:**</span>

        - Name late_flag before models
- Write recall when late is costly
- Freeze 24 test rows

        > <span style="color:#D9660B">**Wonder about this:**</span>
        >
        > - Why not tune on test?
> - What happens if test rows enter training?

        ---

        ### <span style="color:#2F7DDE">Think It Through</span>

        **1. If 24 rows stay for the final check, where do you tune a threshold?**
**2. Which column is the label: distance or late_flag?**

        There is no wrong first try. Bring your guesses to the live session.
