## <span style="color:#2F7DDE">Generalisation: The Bias-Variance Trade-off and Cross-Validation</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Generalisation: Bias-Variance & CV"]
  Q["<b>The Big Question</b><br/><i>How do you know a model will work on new rows—not just the ones it memorised?</i>"]
  CV["<b>Course use case</b><br/>Sweep tree depth on <b>120</b> invented fiber accounts and average five cross-validation scores before the test week"]
  RL["<b>Real-world example</b><br/>Your phone plan app offers a discount after one good month, then churns anyway because the rule never saw your support calls"]

  CUR ==> Q
  Q ==>|&nbsp;Used in the course&nbsp;| CV
  Q ==>|&nbsp;Seen in real life&nbsp;| RL

  classDef currSes fill:#ff6f00,stroke:#e65100,color:#ffffff,stroke-width:3px
  classDef ask fill:#1565c0,stroke:#0d47a1,color:#ffffff,stroke-width:3px
  classDef val fill:#2e7d32,stroke:#1b5e20,color:#ffffff

  class CUR currSes
  class Q ask
  class CV,RL val

  linkStyle default stroke-width:3px
```

---

### <span style="color:#2F7DDE">What You'll Learn</span>

Have you ever watched a model score perfectly on practice rows, then stumble on the next week’s data?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Explain**</span> **underfitting** and **overfitting** using **bias** and **variance** on tree depth.
- <span style="color:#D9660B">**Diagnose**</span> whether a model is too simple or memorising from train versus validation scores.
- <span style="color:#D9660B">**Apply**</span> **k-fold cross-validation** to average five held-out scores on **120** accounts.
- <span style="color:#D9660B">**Compare**</span> train and validation accuracy as depth grows and pick a sensible **max_depth**.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Bias-Variance, Underfitting, Overfitting, Cross-Validation, k-fold.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

You already held out train, validation, and test slices, trained decision trees with **max_depth**, and compared models on validation in the supervised workshop. Leadership still asks for one accuracy number without saying whether the tree memorised noise.

A <span style="color:#D9660B">**generalisation**</span> score tells you how the model behaves on rows it did not train on—not only on rows it has already seen.

Cross-validation averages several honest held-out scores so one lucky split does not pick the depth.

> <span style="color:#2F7DDE">**Think about it:**</span> If train accuracy is **1.0** but validation drops, is the tree ready for next week’s accounts?

---

### <span style="color:#2F7DDE">Fiber Desk Snapshot</span>

| Desk question | Idea | Why it matters |
|:--|:--|:--|
| Too simple? | High **bias** / underfit | Misses at-risk lines |
| Memorising? | High **variance** / overfit | Great train, weak validation |
| One lucky split? | Single validation slice | k-fold mean smooths luck |
| Pick depth | Train vs validation vs CV | Choose before test week |

<span style="color:#D9660B">**Wonder about this:**</span> Can train accuracy rise while cross-validation mean falls as depth grows?

---

### <span style="color:#2F7DDE">Before You Join</span>

| Puzzle | Your job in the live session |
|:--|:--|
| **120** account rows | Load `jio_fiber_accounts.csv` in Colab |
| Depth **1** vs **12** | Read train and validation accuracy pairs |
| Five folds | Print fold scores and the mean |
| Coupon brief | Choose depth from CV, not train alone |

No new libraries beyond **pandas** and **scikit-learn** you already used for trees and splits.