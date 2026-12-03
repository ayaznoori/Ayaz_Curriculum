        ## <span style="color:#2F7DDE">Loading and Inspecting Data with Pandas</span>

        ### <span style="color:#2F7DDE">Mental Map</span>

        ```mermaid
        %%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
        flowchart TB
          CUR["<b>Current Session</b><br/>Loading and Inspecting Data with Pandas"]
          Q["<b>The Big Question</b><br/><i>What should you check first when a 120-row restaurant file lands in Colab?</i>"]
          CV["<b>Course use case</b><br/>You load campus_restaurants.csv and read shape, dtypes, and median cost"]
          RL["<b>Real-world example</b><br/>You skim a shared Google Sheet before choosing where to eat near college"]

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

        - <span style="color:#D9660B">**load**</span> a 120-row CSV into a DataFrame.
- <span style="color:#D9660B">**inspect**</span> with head, shape, and dtypes.
- <span style="color:#D9660B">**read**</span> mean, median, std, and quartiles from numeric columns.
- <span style="color:#D9660B">**spot**</span> a blank rating and a text cost value.
- <span style="color:#D9660B">**explore**</span> how many restaurants sit in each area.

        > <span style="color:#2F7DDE">**Topics you will meet:**</span> Loading Data; CSV; Inspecting DataFrames; Summary Statistics.
        >
        > Join the session to learn each of these in detail.

        ---

        ### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

        Sneha compared canteens near the main gate and hostel lane for the cultural fest budget.

        **describe** means a quick table of count, mean, spread, and quartiles for numeric columns.

        > <span style="color:#2F7DDE">**Think about it:**</span> What happens if the desk stops at page one during rush hour?

        ---

        ### <span style="color:#2F7DDE">Campus Food Table Puzzle</span>

        | Column | Example |
        |:----------:|:----------:|
        | restaurant_name | Canteen A |
| cost_for_two | 669 |
| rating | 3.5 |

        <span style="color:#D9660B">**What you want to happen:**</span>

        - Know row and column count
- See which columns are text
- Trust median cost after fixing bad cells

        > <span style="color:#D9660B">**Wonder about this:**</span>
        >
        > - Why might median differ from mean on cost?
> - What does `object` dtype suggest?

        ---

        ### <span style="color:#2F7DDE">Think It Through</span>

        **1. If one cost says unknown, should it enter median?**
**2. Which area has the most names?**

        There is no wrong first try. Bring your guesses to the live session.
