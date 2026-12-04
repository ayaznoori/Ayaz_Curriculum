        ## <span style="color:#2F7DDE">Visualising Data I: Matplotlib and Distributions</span>

        ### <span style="color:#2F7DDE">Mental Map</span>

        ```mermaid
        %%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
        flowchart TB
          CUR["<b>Current Session</b><br/>Visualising Data I: Matplotlib and Distributions"]
          Q["<b>The Big Question</b><br/><i>How does a wall of delivery minutes become one chart a city lead trusts?</i>"]
          CV["<b>Course use case</b><br/>You bar-chart zones and histogram delivery minutes on 120 invented orders"]
          RL["<b>Real-world example</b><br/>You check a food app promise banner before ordering dinner"]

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

        - <span style="color:#D9660B">**create**</span> bar and histogram plots with matplotlib.
- <span style="color:#D9660B">**compare**</span> spread with a boxplot.
- <span style="color:#D9660B">**label**</span> titles and axes for clarity.
- <span style="color:#D9660B">**state**</span> one ops recommendation from the chart.

        > <span style="color:#2F7DDE">**Topics you will meet:**</span> Matplotlib; Distributions; Chart Anatomy.
        >
        > Join the session to learn each of these in detail.

        ---

        ### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

        Meera tracks Blinkit-style zone minutes after learners finished pandas and SQL summaries.

        A **histogram** means a bar view of how often values fall into minute bands.

        > <span style="color:#2F7DDE">**Think about it:**</span> What happens if the desk stops at page one during rush hour?

        ---

        ### <span style="color:#2F7DDE">Zone Promise Puzzle</span>

        | Column | Example |
        |:----------:|:----------:|
        | zone | HSR |
| delivery_min | 16.2 |
| rain | 1 |

        <span style="color:#D9660B">**What you want to happen:**</span>

        - See which zone is slowest
- Spot orders past 25 minutes
- Share a labeled chart

        > <span style="color:#D9660B">**Wonder about this:**</span>
        >
        > - Why might rain push delivery_min up?
> - When is a boxplot better than a bar of means?

        ---

        ### <span style="color:#2F7DDE">Think It Through</span>

        **1. Does on_time use the 18 minute cut?**
**2. Which plot shows outliers fastest?**

        There is no wrong first try. Bring your guesses to the live session.
