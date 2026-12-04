        ## <span style="color:#2F7DDE">Feature Engineering</span>

        ### <span style="color:#2F7DDE">Mental Map</span>

        ```mermaid
        %%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
        flowchart TB
          CUR["<b>Current Session</b><br/>Feature Engineering"]
          Q["<b>The Big Question</b><br/><i>How do you turn dates and categories into numeric columns without leaking test rows?</i>"]
          CV["<b>Course use case</b><br/>In Colab you add weekday numbers, one-hot hubs, and z-scores fit on 72 train rows"]
          RL["<b>Real-world example</b><br/>You rewrite a messy canteen signup sheet into clean columns before sharing"]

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

        - <span style="color:#D9660B">**create**</span> features from dates, categories, and numbers.
- <span style="color:#D9660B">**encode**</span> categories with train-only fits.
- <span style="color:#D9660B">**scale**</span> numeric columns using train stats.
- <span style="color:#D9660B">**apply**</span> the same steps to new shipments.

        > <span style="color:#2F7DDE">**Topics you will meet:**</span> Date features; Encoding; Scaling; Transform.
        >
        > Join the session to learn each of these in detail.

        ---

        ### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

        Engineer Rohan encoded all 120 rows and cheered perfect validation until a new hub code crashed Monday.

        **Train-only fit** means encoders and scalers learn from training rows, then transform everything else.

        > <span style="color:#2F7DDE">**Think about it:**</span> What happens if the desk stops at page one during rush hour?

        ---

        ### <span style="color:#2F7DDE">Feature Prep Split</span>

        | Set | Rows |
        |:----------:|:----------:|
        | train | 72 |
| validation | 24 |
| test | 24 |

        <span style="color:#D9660B">**What you want to happen:**</span>

        - Fit OneHotEncoder on train
- StandardScaler uses train mean
- Transform new rows with saved objects

        > <span style="color:#D9660B">**Wonder about this:**</span>
        >
        > - Why not fit on all rows?
> - What breaks when a new category appears?

        ---

        ### <span style="color:#2F7DDE">Think It Through</span>

        **1. Which split should learn hub codes?**
**2. Do validation rows get their own scaler fit?**

        There is no wrong first try. Bring your guesses to the live session.
