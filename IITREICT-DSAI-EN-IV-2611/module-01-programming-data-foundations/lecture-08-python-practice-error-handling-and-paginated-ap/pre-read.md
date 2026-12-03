        ## <span style="color:#2F7DDE">Python Practice: Error Handling and Paginated API Data</span>

        ### <span style="color:#2F7DDE">Mental Map</span>

        ```mermaid
        %%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
        flowchart TB
          CUR["<b>Current Session</b><br/>Python Practice: Error Handling and Paginated API Data"]
          Q["<b>The Big Question</b><br/><i>How can the hostel desk load every shuttle page without stopping at the first error?</i>"]
          CV["<b>Course use case</b><br/>In Colab you page through eight invented ST04 shuttle rows in groups of three"]
          RL["<b>Real-world example</b><br/>The warden scrolls attendance sheets page by page in the office PDF"]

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

        - <span style="color:#D9660B">**handle**</span> a bad key or bad page text without closing the whole notebook.
- <span style="color:#D9660B">**loop**</span> through `page` and `has_next` until every departure is collected.
- <span style="color:#D9660B">**merge**</span> pages into one flat list ready for a mean wait time.
- <span style="color:#D9660B">**reuse**</span> one helper function for two stop codes and a small summary dict.

        > <span style="color:#2F7DDE">**Topics you will meet:**</span> Error Handling; try and except; Pagination; Practice Problems.
        >
        > Join the session to learn each of these in detail.

        ---

        ### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

        Kiran at the IIT hostel gate refresh screen froze after one bad cell. The live board still showed buses arriving in pages of three.

        **Pagination** means the server sends one slice of rows at a time with a page number.

        > <span style="color:#2F7DDE">**Think about it:**</span> What happens if the desk stops at page one during rush hour?

        ---

        ### <span style="color:#2F7DDE">Hostel Gate Shuttle Puzzle</span>

        | Page | Rows you expect |
        |:----------:|:----------:|
        | 1 | 3 |
| 2 | 3 |
| 3 | 2 |

        <span style="color:#D9660B">**What you want to happen:**</span>

        - Keep the notebook running after a 401
- Collect all eight ST04 rows
- Drop cancelled buses before a chart

        > <span style="color:#D9660B">**Wonder about this:**</span>
        >
        > - Why might `has_next` stay True on page one?
> - What should happen after a wrong API key?

        ---

        ### <span style="color:#2F7DDE">Think It Through</span>

        **1. If page one has three rows and eight exist, how many pages do you expect?**
**2. Should you append rows when the status code is 401?**

        There is no wrong first try. Bring your guesses to the live session.
