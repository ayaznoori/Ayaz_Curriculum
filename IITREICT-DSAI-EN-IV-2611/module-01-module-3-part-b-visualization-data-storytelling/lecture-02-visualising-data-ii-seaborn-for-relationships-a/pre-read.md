        ## <span style="color:#2F7DDE">Visualising Data II: Seaborn for Relationships and Categories</span>

        ### <span style="color:#2F7DDE">Mental Map</span>

        ```mermaid
        %%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
        flowchart TB
          CUR["<b>Current Session</b><br/>Visualising Data II: Seaborn for Relationships and Categories"]
          Q["<b>The Big Question</b><br/><i>When does hue on a scatter change the story?</i>"]
          CV["<b>Course use case</b><br/>You scatter order value against minutes with rain hue"]
          RL["<b>Real-world example</b><br/>You compare two numbers before blaming one"]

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

        - <span style="color:#D9660B">**use**</span> seaborn scatter and bar plots.
- <span style="color:#D9660B">**spot**</span> weak correlations.
- <span style="color:#D9660B">**compare**</span> categories with bars.
- <span style="color:#D9660B">**pick**</span> the chart for the question.

        > <span style="color:#2F7DDE">**Topics you will meet:**</span> Seaborn; Relationships; Categorical Plots.
        >
        > Join the session to learn each of these in detail.

        ---

        ### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

        Meera continues the Blinkit-style desk after matplotlib.

        **hue** means color groups for a third column.

        > <span style="color:#2F7DDE">**Think about it:**</span> What happens if the desk stops at page one during rush hour?

        ---

        ### <span style="color:#2F7DDE">Rain Hue Puzzle</span>

        | hue | rain |
        |:----------:|:----------:|
        | x | order_value_inr |
| y | delivery_min |

        <span style="color:#D9660B">**What you want to happen:**</span>

        - See rain delays separately
- Name slowest category
- Avoid blaming order value

        > <span style="color:#D9660B">**Wonder about this:**</span>
        >
        > - When is corr near zero?
> - Bar or scatter for zones?

        ---

        ### <span style="color:#2F7DDE">Think It Through</span>

        **1. Does Personal category lead?**
**2. What does hue add?**

        There is no wrong first try. Bring your guesses to the live session.
