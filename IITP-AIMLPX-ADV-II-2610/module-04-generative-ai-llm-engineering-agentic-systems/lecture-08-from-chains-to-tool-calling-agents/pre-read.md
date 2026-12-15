        ## <span style="color:#2F7DDE">From Chains to Tool-Calling Agents</span>

        ### <span style="color:#2F7DDE">Mental Map</span>

        ```mermaid
        %%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
        flowchart TB
          CUR["<b>Current Session</b><br/>From Chains to Tool-Calling Agents"]
          Q["<b>The Big Question</b><br/><i>How does a research desk stop calling the price tool on every FAQ?</i>"]
          CV["<b>Course use case</b><br/>Label 120 desk tickets as prompt, chain, or agent before wiring tools"]
          RL["<b>Real-world example</b><br/>A brokerage chat assistant routes simple definitions without market fetches"]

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

        - <span style="color:#D9660B">**Describe**</span> what makes a system an agent rather than a single LLM call.
- <span style="color:#D9660B">**Compare**</span> a fixed chain with an agent loop by who decides the next step.
- <span style="color:#D9660B">**Classify**</span> a task as suited to a single prompt, a fixed chain or an agent loop.
- <span style="color:#D9660B">**Explain**</span> how an agent selects one tool from several offered to it.
- <span style="color:#D9660B">**Build**</span> a tool registry exposing several Python functions to an agent.

        > <span style="color:#2F7DDE">**Topics you will meet:**</span> Agent loops, fixed chains, tool lists, and Python registries.
        >
        > Join the session to learn each of these in detail.

        ---

        ### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

        You already call **Google Gemini** with roles and templates from the prior module sessions. Today the desk must decide whether each investor question needs one shot, a fixed pipeline, or a looping agent.

        A <span style="color:#D9660B">**tool registry**</span> is a dictionary whose values are functions the model can invoke by name.

        > <span style="color:#2F7DDE">**Think about it:**</span> What happens if the desk stops at page one during rush hour?

        ---

        ### <span style="color:#2F7DDE">Desk routing puzzle</span>

        | Ticket type | Example |
        |:----------:|:----------:|
        | Glossary | Define alpha in mutual funds |
| Chain | Fetch filing then summarize |
| Agent | Compare two funds with live prices |

        <span style="color:#D9660B">**What you want to happen:**</span>

        - Glossary tickets never call `price`.
- Chain tickets keep the same step order.
- Agent tickets let the model choose the next tool.

        > <span style="color:#D9660B">**Wonder about this:**</span>
        >
        > - What happens if step two is always `price`?
> - Where should tool names live in code?

        ---

        ### <span style="color:#2F7DDE">Think It Through</span>

        **1. What breaks if the desk always runs the price tool?**
**2. Who should pick the next step when questions differ?**

        There is no wrong first try. Bring your guesses to the live session.
