## <span style="color:#2F7DDE">Analytics Workflow with Metrics and KPIs</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
CUR["<b>Current Session</b><br/>Analytics Workflow with Metrics and KPIs"]
Q["<b>The Big Question</b><br/><i>How do you turn a vague fix-returns request into one number investors can audit?</i>"]
CV["<b>Course use case</b><br/>Define return rate on 120 SHOP-A orders for weeks 9–12 before the investor slide"]
RL["<b>Real-world example</b><br/>A school publishes an 85 percent pass rate but forgets whether that means Class 10 or the whole school"]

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

Have you ever seen two slides quote different "return rates" for the same shop?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**List**</span> five workflow stages from question to shared insight.
- <span style="color:#D9660B">**Rewrite**</span> "fix returns" as a weeks 9–12 question.
- <span style="color:#D9660B">**Tell**</span> a metric from a target tied to a date.
- <span style="color:#D9660B">**Write**</span> numerator, denominator, population and window for return rate.
- <span style="color:#D9660B">**Set**</span> a ≤ 12% target by 30 June 2026 on that metric.
- <span style="color:#D9660B">**Score**</span> a KPI proposal on measurable, attributable and timely checks.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Analytics workflow; Vague request to question; Metric vs KPI; Metric definition; Set a KPI target; Check a KPI.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Investors listen for one honest number.
A vague sentence sounds confident but hides the denominator.
Weeks 9–12 on the file hold **53** orders, not all 120 rows.
A sharp question names the window before any chart is drawn.

> <span style="color:#2F7DDE">**Think about it:**</span> If only 22 of 120 rows returned, why might that still be the wrong rate for "last month"?

---

### <span style="color:#2F7DDE">The Investor Slide Puzzle</span>

Two drafts sit in the deck.

| Draft | Sentence |
|:-----:|:---------|
| A | "Returns are 18.3% — we are fine." |
| B | "Weeks 9–12 return rate is 54.7% vs target 12% by June." |

<span style="color:#D9660B">**What you want to happen:**</span>

- Pick the sentence that names weeks and target.
- Define numerator and denominator on paper.
- Score the KPI with three MAT checks.

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - Which draft uses the wrong denominator?
> - What date belongs on a real target line?

---

### <span style="color:#2F7DDE">Think It Through</span>

**1. How many orders in weeks 9–12 appear in the 120-row file?**
Hint: Filter `week_num` between 9 and 12.

**2. Is "customer happiness" measurable from `returned_flag` alone?**
Hint: Check which column answers the question.

Bring your guesses to the live session.
