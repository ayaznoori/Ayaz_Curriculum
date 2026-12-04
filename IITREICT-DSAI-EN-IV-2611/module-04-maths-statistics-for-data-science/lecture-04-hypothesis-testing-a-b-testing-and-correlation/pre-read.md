        ## <span style="color:#2F7DDE">Hypothesis Testing, A/B Testing, and Correlation vs Causation</span>

        ### <span style="color:#2F7DDE">Mental Map</span>

        ```mermaid
        %%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
        flowchart TB
          CUR["<b>Current Session</b><br/>Hypothesis Testing, A/B Testing, and Correlation vs Causation"]
          Q["<b>The Big Question</b><br/><i>Why is higher booking rate not proof B causes uplift?</i>"]
          CV["<b>Course use case</b><br/>You read variant means and a p-value on 120 riders"]
          RL["<b>Real-world example</b><br/>You judge an app experiment post"]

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

        - <span style="color:#D9660B">**frame**</span> H0 and p-value.
- <span style="color:#D9660B">**read**</span> A/B without false wins.
- <span style="color:#D9660B">**distinguish**</span> correlation from causation.
- <span style="color:#D9660B">**communicate**</span> limitations.

        > <span style="color:#2F7DDE">**Topics you will meet:**</span> Hypothesis Testing; A/B Testing; Correlation vs Causation.
        >
        > Join the session to learn each of these in detail.

        ---

        ### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

        Ola-style ETA test after sampling.

        **p-value** means how often we would see this gap if H0 were true.

        > <span style="color:#2F7DDE">**Think about it:**</span> What happens if the desk stops at page one during rush hour?

        ---

        ### <span style="color:#2F7DDE">A/B Puzzle</span>

        | Variant | Rate |
        |:----------:|:----------:|
        | A | 0.500 |
| B | 0.467 |

        <span style="color:#D9660B">**What you want to happen:**</span>

        - State H0
- Report p
- Warn confounders

        > <span style="color:#D9660B">**Wonder about this:**</span>
        >
        > - What is H0?
> - Does low p prove cause?

        ---

        ### <span style="color:#2F7DDE">Think It Through</span>

        **1. Is B higher?**
**2. What limits n=120?**

        There is no wrong first try. Bring your guesses to the live session.
