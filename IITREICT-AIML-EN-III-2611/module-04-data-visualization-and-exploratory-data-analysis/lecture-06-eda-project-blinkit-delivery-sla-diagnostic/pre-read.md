        ## <span style="color:#2F7DDE">EDA Project: Blinkit Delivery SLA Diagnostic</span>

        ### <span style="color:#2F7DDE">Mental Map</span>

        ```mermaid
        %%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
        flowchart TB
          CUR["<b>Current Session</b><br/>EDA Project: Blinkit Delivery SLA Diagnostic"]
          Q["<b>The Big Question</b><br/><i>Why does an overall SLA miss rate hide which hour and store to fix first?</i>"]
          CV["<b>Course use case</b><br/>You run clean → segment → chart → story on 120 invented Blinkit-style orders"]
          RL["<b>Real-world example</b><br/>A grocery app city lead asks which dark store needs riders after dinner rush"]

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

        Have you ever wondered why a single SLA percentage on a slide sends riders to every store at once?

        By the end of this session, you will be able to:

        - <span style="color:#D9660B">**run**</span> end-to-end exploratory analysis on a quick-commerce delivery sheet.
        - <span style="color:#D9660B">**chain**</span> clean, explore, aggregate, and chart steps in one notebook flow.
        - <span style="color:#D9660B">**segment**</span> delivery times by hour, store, and product category.
        - <span style="color:#D9660B">**name**</span> top drivers behind missed **18-minute** targets and state fixes in a short story.

        > <span style="color:#2F7DDE">**Topics you will meet:**</span> Exploratory Data Analysis; End-to-End Workflow; Segmentation; Root Cause Analysis; Blinkit Delivery SLA Project.
        >
        > Join the session to learn each of these in detail.

        ---

        ### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

        After matplotlib, seaborn, and storytelling practice, partner Anaya still posted one **39%** missed-SLA tile with no hour or store slice.

        The ops desk had **120** invented Blinkit-style rows and needed a diagnostic, not another hero chart.

        **Root cause analysis** here means count misses by slice, rank the gaps, then pick one fix per slice.

        > <span style="color:#2F7DDE">**Think about it:**</span> Would you add riders everywhere if rain and rush hour share the blame?

        ---

        ### <span style="color:#2F7DDE">SLA Desk Puzzle</span>

        | Field | Sample value |
        |:----------:|:----------:|
        | store | DS-Whitefield |
        | order_hour | 20 |
        | category | Grocery |
        | met_sla | no |

        <span style="color:#D9660B">**What you want to happen:**</span>

        - Coerce one bad order-value cell before any basket mean
        - Compare rush **19+** hour misses to off-peak
        - Close with three sentences and ranked fixes

        > <span style="color:#D9660B">**Wonder about this:**</span>
        >
        > - Which slice should you check before blaming a category?
        > - How does rain change the miss rate on the same file?

        ---

        ### <span style="color:#2F7DDE">Think It Through</span>

        **1. Does overall miss rate alone tell you which dark store to staff?**
        **2. Why segment by hour before you rewrite the customer promise?**

        There is no wrong first try. Bring your guesses to the live session.