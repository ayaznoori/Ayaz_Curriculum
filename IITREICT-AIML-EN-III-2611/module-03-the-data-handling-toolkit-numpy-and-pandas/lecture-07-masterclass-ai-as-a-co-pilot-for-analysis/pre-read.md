## <span style="color:#2F7DDE">MasterClass: AI as a Co-Pilot for Analysis</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>MasterClass: AI as a Co-Pilot for Analysis"]
  Q["<b>The Big Question</b><br/><i>When can chat help you clean data without sneaking in wrong counts?</i>"]
  CV["<b>Course use case</b><br/>You profile **120** partner-outlet rows, ask an AI tool for cleaning ideas, and verify every fix in Colab"]
  RL["<b>Real-world example</b><br/>A club secretary asks a friend for help fixing a signup sheet but still recounts paid members by hand"]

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

Have you ever wondered why a smart chat reply still needs you to rerun one cell before you trust a total?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**speed up**</span> a first-pass profile on **120** messy partner rows with an AI co-pilot beside your notebook.
- <span style="color:#D9660B">**check**</span> every AI cleaning step with your own `isna`, strip, and `to_numeric` counts.
- <span style="color:#D9660B">**draft**</span> plain-language questions your data can answer once columns are tidy.
- <span style="color:#D9660B">**spot**</span> one city or zone pattern that deserves a deeper look.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> AI Co-Pilot; AI-assisted Data Cleaning; Prompt-then-Verify; Hypothesis Generation.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Arjun finished type fixes on the hostel inspection sheet last week. Monday he inherits a partner-outlet export for a **Swiggy-style** onboarding desk: ratings carry the word **stars**, order counts arrive with commas, and city names disagree (`bangalore` vs `Bengaluru` vs `BLR`).

An <span style="color:#D9660B">**AI co-pilot**</span> means a chat tool such as **ChatGPT**, **Claude**, or **Gemini** that suggests steps while you keep the notebook in charge.

You already load CSV files with pandas and tidy text columns; this masterclass adds a **prompt-then-verify** habit so speed does not trade away accuracy.

> <span style="color:#2F7DDE">**Think about it:**</span> If the chat says “all ratings are fixed,” what one line in Colab would you rerun first?

---

### <span style="color:#2F7DDE">Messy Outlet Export Puzzle</span>

Three rows from the invented **120**-line `food_partner_outlets_messy.csv`:

| outlet_code | city_name | rating_text | monthly_orders_txt |
|:--|:--|:--|:--|
| OUT-001 | bangalore | 4.1 | 813 |
| OUT-005 | Bengaluru | 4.5 stars | 865 |
| OUT-011 | PUN | 3.6 | n/a |

<span style="color:#D9660B">**What you want to happen:**</span>

- See which columns are still text before you ask AI for a cleaning plan.
- Turn ratings and orders into numbers you can average and sum.
- Map city spellings to one label per metro.
- List two honest questions for the ops lead once the frame is tidy.

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - Will `read_csv` treat the text `n/a` as missing before you strip anything?
> - Which city has the lowest mean rating after you standardise names?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. Where should AI help first on this file?**
Hint: Think profile and ordered cleaning steps, not final sign-off.

**2. What must you rerun locally after the chat proposes a fix?**
Hint: Count missing ratings and orders yourself.

**3. What makes a good follow-up question for leadership?**
Hint: Name a city and a number the groupby can support.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

<span style="color:#D9660B">**If the chat drafts a perfect paragraph but your `isna().sum()` disagrees, whom do you trust — and what do you paste back into the chat?**</span>

Bring your guess to class. The lecture answers it with a full prompt-then-verify loop on the partner export.