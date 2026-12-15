        ## <span style="color:#2F7DDE">Building a Multi-Tool ReAct Agent</span>

        ### <span style="color:#2F7DDE">Mental Map</span>

        ```mermaid
        %%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
        flowchart TB
          CUR["<b>Current Session</b><br/>Building a Multi-Tool ReAct Agent"]
          Q["<b>The Big Question</b><br/><i>How does a bill-split bot prove it called the ledger?</i>"]
          CV["<b>Course use case</b><br/>Simulate thought-action-observation loops on 120 expenses"]
          RL["<b>Real-world example</b><br/>A payments app splits restaurant bills only after a ledger tool runs"]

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

        - <span style="color:#D9660B">**Trace**</span> thought, action, and observation labels on one turn.
- <span style="color:#D9660B">**Feed**</span> tool output back into the next prompt turn.
- <span style="color:#D9660B">**Store**</span> prior turns in a short-term memory list.

        > <span style="color:#2F7DDE">**Topics you will meet:**</span> ReAct traces, tool loops, memory lists, LangChain roles.
        >
        > Join the session to learn each of these in detail.

        ---

        ### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

        You classified agent versus chain patterns last session. ReAct is the loop shape those agent rows use.

        An <span style="color:#D9660B">**observation**</span> is the tool output text that must re-enter the model prompt.

        > <span style="color:#2F7DDE">**Think about it:**</span> What happens if the desk stops at page one during rush hour?

        ---

        ### <span style="color:#2F7DDE">Split dinner puzzle</span>

        | Total | Friends |
        |:----------:|:----------:|
        | 900 | 3 |

        <span style="color:#D9660B">**What you want to happen:**</span>

        - Each friend should see ledger-backed shares.
- Skipping the tool must be visible in the trace.

        > <span style="color:#D9660B">**Wonder about this:**</span>
        >
        > - Where do observations go after a tool runs?
> - When should the loop stop?

        ---

        ### <span style="color:#2F7DDE">Think It Through</span>

        **1. What breaks if the desk always runs the price tool?**
**2. Who should pick the next step when questions differ?**

        There is no wrong first try. Bring your guesses to the live session.
