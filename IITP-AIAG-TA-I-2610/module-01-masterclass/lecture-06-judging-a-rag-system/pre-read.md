        ## <span style="color:#2F7DDE">Judging a RAG System</span>

        ### <span style="color:#2F7DDE">Mental Map</span>

        ```mermaid
        %%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
        flowchart TB
          CUR["<b>Current Session</b><br/>Judging a RAG System"]
          Q["<b>The Big Question</b><br/><i>How do you stop fluent grocery answers that cite the wrong clause?</i>"]
          CV["<b>Course use case</b><br/>Score grounding and recall@3 on 120 labelled FAQ rows"]
          RL["<b>Real-world example</b><br/>A supermarket chatbot team blocks launch when recall is low"]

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

        - <span style="color:#D9660B">**Classify**</span> answers as grounded or unsupported against retrieved text.
- <span style="color:#D9660B">**Compute**</span> recall@3 on a labelled question set.
- <span style="color:#D9660B">**Score**</span> faithfulness with simple token overlap.

        > <span style="color:#2F7DDE">**Topics you will meet:**</span> Grounding labels, recall@k, faithfulness, literal keyword checks.
        >
        > Join the session to learn each of these in detail.

        ---

        ### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

        You already chunk policies and cite numbered sources. Judging adds metrics before customers see fluent prose.

        A <span style="color:#D9660B">**recall@k**</span> score is the share of questions whose gold document appears in the top k retrieved ids.

        > <span style="color:#2F7DDE">**Think about it:**</span> What happens if the desk stops at page one during rush hour?

        ---

        ### <span style="color:#2F7DDE">FAQ clause hunt</span>

        | Clause | Topic |
        |:----------:|:----------:|
        | P1 | Refunds |
| P4 | Promo FEST24 |

        <span style="color:#D9660B">**What you want to happen:**</span>

        - Unsupported mango promos must be blocked.
- PNR **AB12CD** must match literally.

        > <span style="color:#D9660B">**Wonder about this:**</span>
        >
        > - Why is fluency not enough?
> - When do vectors miss rare codes?

        ---

        ### <span style="color:#2F7DDE">Think It Through</span>

        **1. What breaks if the desk always runs the price tool?**
**2. Who should pick the next step when questions differ?**

        There is no wrong first try. Bring your guesses to the live session.
