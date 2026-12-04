        ## <span style="color:#2F7DDE">Probability and Distributions</span>

        ### <span style="color:#2F7DDE">Mental Map</span>

        ```mermaid
        %%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
        flowchart TB
          CUR["<b>Current Session</b><br/>Probability and Distributions"]
          Q["<b>The Big Question</b><br/><i>Why can city drop rate differ from national?</i>"]
          CV["<b>Course use case</b><br/>You compute P(drop) and P(drop|metro)"]
          RL["<b>Real-world example</b><br/>You judge a network outage headline"]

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

        - <span style="color:#D9660B">**reason**</span> with basic and conditional probability.
- <span style="color:#D9660B">**read**</span> variability in signal values.
- <span style="color:#D9660B">**recognise**</span> Bernoulli drops.
- <span style="color:#D9660B">**connect**</span> probability to confidence.

        > <span style="color:#2F7DDE">**Topics you will meet:**</span> Probability; Randomness; Variability; Conditional Probability; Distributions.
        >
        > Join the session to learn each of these in detail.

        ---

        ### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

        Airtel-style towers after math vectors session.

        **Conditional probability** means within a subset only.

        > <span style="color:#2F7DDE">**Think about it:**</span> What happens if the desk stops at page one during rush hour?

        ---

        ### <span style="color:#2F7DDE">Drop Rate Puzzle</span>

        | Event | Rate |
        |:----------:|:----------:|
        | P(drop) | 0.083 |
| Delhi | 0.075 |

        <span style="color:#D9660B">**What you want to happen:**</span>

        - Slice by metro
- Report n
- Name Bernoulli

        > <span style="color:#D9660B">**Wonder about this:**</span>
        >
        > - What changes denominator?
> - Why 0/1 mean?

        ---

        ### <span style="color:#2F7DDE">Think It Through</span>

        **1. Is Delhi higher?**
**2. How wide is signal?**

        There is no wrong first try. Bring your guesses to the live session.
