        ## <span style="color:#2F7DDE">Exploratory Data Analysis: An End-to-End Practice</span>

        ### <span style="color:#2F7DDE">Mental Map</span>

        ```mermaid
        %%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
        flowchart TB
          CUR["<b>Current Session</b><br/>Exploratory Data Analysis: An End-to-End Practice"]
          Q["<b>The Big Question</b><br/><i>Why does one bad cell change a zone leaderboard?</i>"]
          CV["<b>Course use case</b><br/>You run question-clean-aggregate-visualise on 120 orders"]
          RL["<b>Real-world example</b><br/>You sanity-check a dashboard before sharing"]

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

        - <span style="color:#D9660B">**run**</span> end-to-end EDA with questions.
- <span style="color:#D9660B">**clean**</span> and aggregate in one flow.
- <span style="color:#D9660B">**surface**</span> rain and zone patterns.
- <span style="color:#D9660B">**summarise**</span> as a short story.

        > <span style="color:#2F7DDE">**Topics you will meet:**</span> Exploratory Data Analysis; Structured Questions; Key Metrics; Data Storytelling; Narrative.
        >
        > Join the session to learn each of these in detail.

        ---

        ### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

        After storytelling, learners own the full Blinkit-style table.

        **EDA** means ask, clean, explore, then narrate.

        > <span style="color:#2F7DDE">**Think about it:**</span> What happens if the desk stops at page one during rush hour?

        ---

        ### <span style="color:#2F7DDE">EDA Loop Puzzle</span>

        | Step | Tool |
        |:----------:|:----------:|
        | clean | coerce |
| pattern | groupby |

        <span style="color:#D9660B">**What you want to happen:**</span>

        - Fix one bad value
- Name slowest zone
- Three-sentence close

        > <span style="color:#D9660B">**Wonder about this:**</span>
        >
        > - Why coerce before mean?
> - What pattern checks rain?

        ---

        ### <span style="color:#2F7DDE">Think It Through</span>

        **1. How many on_time no?**
**2. What is median minutes?**

        There is no wrong first try. Bring your guesses to the live session.
