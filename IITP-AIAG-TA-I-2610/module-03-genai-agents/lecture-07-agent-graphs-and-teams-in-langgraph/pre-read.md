        ## <span style="color:#2F7DDE">Agent Graphs and Teams in LangGraph</span>

        ### <span style="color:#2F7DDE">Mental Map</span>

        ```mermaid
        %%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
        flowchart TB
          CUR["<b>Current Session</b><br/>Agent Graphs and Teams in LangGraph"]
          Q["<b>The Big Question</b><br/><i>How do you stop one agent from mixing prescriptions and courier scans?</i>"]
          CV["<b>Course use case</b><br/>Route 120 support tickets through a LangGraph-style branch"]
          RL["<b>Real-world example</b><br/>An eyewear support desk sends lens queries to a different bot than delivery scans"]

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

        - <span style="color:#D9660B">**List**</span> nodes and edges for a support graph.
- <span style="color:#D9660B">**Choose**</span> a solo agent versus a small team by subtask count.
- <span style="color:#D9660B">**Pass**</span> context dicts when supervisors hand off work.

        > <span style="color:#2F7DDE">**Topics you will meet:**</span> LangGraph nodes, conditional edges, supervisor teams, handoffs.
        >
        > Join the session to learn each of these in detail.

        ---

        ### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

        You built multi-tool ReAct loops previously. Graphs add explicit branches when ticket types diverge.

        A <span style="color:#D9660B">**handoff**</span> is the dict that carries task name and context to the next agent.

        > <span style="color:#2F7DDE">**Think about it:**</span> What happens if the desk stops at page one during rush hour?

        ---

        ### <span style="color:#2F7DDE">Ticket routing puzzle</span>

        | kind | Handler |
        |:----------:|:----------:|
        | rx | Lens parser |
| courier | Tracking bot |

        <span style="color:#D9660B">**What you want to happen:**</span>

        - Rx tickets never answer with courier text.
- Both-type tickets need a supervisor.

        > <span style="color:#D9660B">**Wonder about this:**</span>
        >
        > - When is one agent enough?
> - What keys must a handoff include?

        ---

        ### <span style="color:#2F7DDE">Think It Through</span>

        **1. What breaks if the desk always runs the price tool?**
**2. Who should pick the next step when questions differ?**

        There is no wrong first try. Bring your guesses to the live session.
