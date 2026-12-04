        ## <span style="color:#2F7DDE">NumPy Foundations: Arrays and Vectorised Operations</span>

        ### <span style="color:#2F7DDE">Mental Map</span>

        ```mermaid
        %%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
        flowchart TB
          CUR["<b>Current Session</b><br/>NumPy Foundations: Arrays and Vectorised Operations"]
          Q["<b>The Big Question</b><br/><i>Why does the mess counter store 120 plate counts in one array block?</i>"]
          CV["<b>Course use case</b><br/>In Colab you turn five sample serving counts into a NumPy array and add ten to every value at once"]
          RL["<b>Real-world example</b><br/>The canteen cook ticks one column of numbers on a paper tally sheet"]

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

        - <span style="color:#D9660B">**explain**</span> how an array differs from a list for 120 mess counts.
- <span style="color:#D9660B">**create**</span> and slice a one-dimensional array.
- <span style="color:#D9660B">**apply**</span> vectorised plus and multiply without a manual loop.
- <span style="color:#D9660B">**compute**</span> a mean and a count-above threshold in one step.

        > <span style="color:#2F7DDE">**Topics you will meet:**</span> NumPy; Arrays; Vectorization; Broadcasting.
        >
        > Join the session to learn each of these in detail.

        ---

        ### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

        Meera counted plates for north hostel blocks A through D. Typing 120 sums by hand took all evening.

        A **NumPy array** means one contiguous block of numbers with a fixed dtype.

        > <span style="color:#2F7DDE">**Think about it:**</span> What happens if the desk stops at page one during rush hour?

        ---

        ### <span style="color:#2F7DDE">Mess Count Puzzle</span>

        | Meal | Sample servings |
        |:----------:|:----------:|
        | breakfast | 140 |
| lunch | 185 |
| dinner | 160 |

        <span style="color:#D9660B">**What you want to happen:**</span>

        - Hold five counts in one array
- Add ten plates with one expression
- Report one mean for the warden

        > <span style="color:#D9660B">**Wonder about this:**</span>
        >
        > - Why is `arr + 10` shorter than a for-loop?
> - What does shape `(5,)` mean?

        ---

        ### <span style="color:#2F7DDE">Think It Through</span>

        **1. Which is longer: five list items or shape `(5,)`?**
**2. If every count rises by ten, does mean rise by ten?**

        There is no wrong first try. Bring your guesses to the live session.
