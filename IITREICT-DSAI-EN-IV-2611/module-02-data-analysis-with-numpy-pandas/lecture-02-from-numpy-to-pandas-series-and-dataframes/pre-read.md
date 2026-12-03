        ## <span style="color:#2F7DDE">From NumPy to Pandas: Series and DataFrames</span>

        ### <span style="color:#2F7DDE">Mental Map</span>

        ```mermaid
        %%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
        flowchart TB
          CUR["<b>Current Session</b><br/>From NumPy to Pandas: Series and DataFrames"]
          Q["<b>The Big Question</b><br/><i>How does a room inspection sheet become a labelled table in Colab?</i>"]
          CV["<b>Course use case</b><br/>You build a three-row hostel table from a dictionary of lists and read mean clean score"]
          RL["<b>Real-world example</b><br/>The warden colours rows on a printed corridor chart"]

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

        - <span style="color:#D9660B">**explain**</span> how Series labels sit on top of arrays.
- <span style="color:#D9660B">**create**</span> a DataFrame with rows, columns, and index.
- <span style="color:#D9660B">**connect**</span> list and dict shapes to column alignment.
- <span style="color:#D9660B">**inspect**</span> a four-room sample with head and mean.

        > <span style="color:#2F7DDE">**Topics you will meet:**</span> Pandas; Series; DataFrames.
        >
        > Join the session to learn each of these in detail.

        ---

        ### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

        Ravi scored windows and floors for north and east blocks before parents' weekend.

        A **DataFrame** means a table with named columns sharing one row index.

        > <span style="color:#2F7DDE">**Think about it:**</span> What happens if the desk stops at page one during rush hour?

        ---

        ### <span style="color:#2F7DDE">Room Inspection Puzzle</span>

        | Room | Block |
        |:----------:|:----------:|
        | H201 | East |
| H202 | East |
| H204 | South |

        <span style="color:#D9660B">**What you want to happen:**</span>

        - Keep room and block on the same row
- Name each column clearly
- See average clean score quickly

        > <span style="color:#D9660B">**Wonder about this:**</span>
        >
        > - Why must list lengths match?
> - What does shape `(3, 3)` mean?

        ---

        ### <span style="color:#2F7DDE">Think It Through</span>

        **1. If one list is longer, which row gets lost?**
**2. Is mean taken down a column or across a row?**

        There is no wrong first try. Bring your guesses to the live session.
