        ## <span style="color:#2F7DDE">Data Storytelling: Turning Charts into Business Insights</span>

        ### <span style="color:#2F7DDE">Mental Map</span>

        ```mermaid
        %%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
        flowchart TB
          CUR["<b>Current Session</b><br/>Data Storytelling: Turning Charts into Business Insights"]
          Q["<b>The Big Question</b><br/><i>Why can two charts of the same SLA numbers tell opposite stories?</i>"]
          CV["<b>Course use case</b><br/>You rebuild a four-slide deck from the same 120 campus delivery rows"]
          RL["<b>Real-world example</b><br/>You pause before approving a quick-commerce promo chart in the rain"]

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

        Have you ever nodded at a chart in a stand-up, then noticed the y-axis did not start at zero?

        By the end of this session, you will be able to:

        - <span style="color:#D9660B">**turn**</span> a chart into an insight sentence with a metric and direction.
        - <span style="color:#D9660B">**structure**</span> a four-slide narrative for a stakeholder.
        - <span style="color:#D9660B">**avoid**</span> truncated axes and chart clutter.
        - <span style="color:#D9660B">**present**</span> a recommendation with a named owner.

        > <span style="color:#2F7DDE">**Topics you will meet:**</span> Data Storytelling; Chart Selection; Business Insights.
        >
        > Join the session to learn each of these in detail.

        ---

        ### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

        After **matplotlib** histograms and **seaborn** relationship plots on `campus_delivery_stats.csv`, campus lead Meera must ship slides the partner trusts—not another pretty picture with no ask.

        A **truncated axis** means the y-axis does not start at zero on a share or rate chart.

        > <span style="color:#2F7DDE">**Think about it:**</span> What happens if ops approves rider budget from a chart whose axis starts at forty?

        ---

        ### <span style="color:#2F7DDE">Deck Honesty Puzzle</span>

        | Slide | Role |
        |:----------:|:----------:|
        | context | why we look at SLA this week |
        | chart | evidence from the export |
        | insight | one sentence with numbers |
        | ask | owner plus action |

        <span style="color:#D9660B">**What you want to happen:**</span>

        - Zero baseline on SLA share bars
        - Rain called out before the ask
        - One chart message per slide

        > <span style="color:#D9660B">**Wonder about this:**</span>
        >
        > - Does a 61.7% to 45.0% drop look bigger when the axis starts at 40?
        > - Should insight text come before or after the chart?

        ---

        ### <span style="color:#2F7DDE">Think It Through</span>

        **1. What is one insight sentence for the 28-minute SLA on this file?**
        **2. Which zone has the lowest SLA share?**

        There is no wrong first try. Bring your guesses to the live session.