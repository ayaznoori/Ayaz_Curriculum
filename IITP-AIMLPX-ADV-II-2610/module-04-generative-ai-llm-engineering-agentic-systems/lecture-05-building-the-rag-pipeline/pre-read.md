        ## <span style="color:#2F7DDE">Building the RAG Pipeline</span>

        ### <span style="color:#2F7DDE">Mental Map</span>

        ```mermaid
        %%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
        flowchart TB
          CUR["<b>Current Session</b><br/>Building the RAG Pipeline"]
          Q["<b>The Big Question</b><br/><i>How does a refund desk keep every cited clause id honest when 120 policy rows change over the weekend?</i>"]
          CV["<b>Course use case</b><br/>Wire top-k, rerank, numbered context, and citations for Seller A shop SHOP-A on 120 policy rows"]
          RL["<b>Real-world example</b><br/>You stand in an IRCTC ticket counter line while an agent explains which refund rule applies to your PNR"]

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

        Have you ever wondered how a help desk proves which policy sentence an answer came from?

        By the end of this session, you will be able to:

        - <span style="color:#D9660B">**Configure**</span> a retriever's top-k and score threshold for a stated context budget.
- <span style="color:#D9660B">**Explain**</span> how a reranker raises precision over embedding similarity alone.
- <span style="color:#D9660B">**Format**</span> retrieved chunks into a context block with numbered source markers.
- <span style="color:#D9660B">**Implement**</span> citations that attach a source reference to each claim in the answer.
- <span style="color:#D9660B">**Build**</span> a working retrieval-augmented pipeline over the provided document corpus.

        > <span style="color:#2F7DDE">**Topics you will meet:**</span> Top-k and score threshold; Why rerank; Context with source markers; Citations; End-to-end RAG pipeline.
        >
        > Join the session to learn each of these in detail.

        ---

        ### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

        Seller A routes train-kit refunds through the same Monday queue style as a busy rail help desk. When a bot cites the wrong clause id, humans reopen tickets even if the tone sounds polite. This session tightens retrieval before Gemini writes the final reply.

        A <span style="color:#D9660B">**citation**</span> is a numbered source marker in the answer that points back to one clause row.

        > <span style="color:#2F7DDE">**Think about it:**</span> What happens if three refund tickets cite the wrong clause id on Monday morning?

        ---

        ### <span style="color:#2F7DDE">SHOP-A refund citation puzzle</span>

        | Piece | Desk detail |
        |:----------:|:----------:|
        | Corpus | 120 lines in policy_lines.txt |
| Audit | 3 wrong ids in 10 spot checks |
| Shop | SHOP-A |

        <span style="color:#D9660B">**What you want to happen:**</span>

        - Every refund claim should cite a numbered source.
- Rerank should push refund clauses above look-alikes.
- The pipeline should run end to end in one notebook cell.

        > <span style="color:#D9660B">**Wonder about this:**</span>
        >
        > - What happens if k is larger than the budget allows?
> - Why keep an in-memory store before trying Chroma?

        ---

        ### <span style="color:#2F7DDE">Think It Through</span>

        **1. When does cosine similarity alone mis-rank a refund question?**
**2. What makes a citation trustworthy to a human reviewer?**

        There is no wrong first try. Bring your guesses to the live session.
