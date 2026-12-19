## <span style="color:#2F7DDE">Window Functions and Ranking</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Window Functions and Ranking"]
  Q["<b>The Big Question</b><br/><i>How do you keep every row, show its group's total beside it, and rank rows fairly when two tie?</i>"]
  CV["<b>Course use case</b><br/>Rank 24 Seller A products inside 7 categories and fix a report that shows 173 units on every row"]
  RL["<b>Real-world example</b><br/>A cricket tournament points table ranks teams inside each group, and two teams tie on points"]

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

Have you ever wondered how a points table shows each team, its group total and its place?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Explain**</span> why one total per group hides the teams, while a total beside each team keeps them.
- <span style="color:#D9660B">**Compute**</span> Group A's total of 22 points and place it on each of its four team rows.
- <span style="color:#D9660B">**Rank**</span> Falcons, Tigers, Royals and Comets inside Group A, starting again at 1 for Group B.
- <span style="color:#D9660B">**Compare**</span> a rank list that goes 1, 2, 2, 4 with a list that goes 1, 2, 2, 3.
- <span style="color:#D9660B">**Select**</span> the teams that stay when you keep the top 2 of Group A.
- <span style="color:#D9660B">**Diagnose**</span> why a total of 34 on every row ignores the two groups.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> OVER clause; Aggregate window functions; ROW_NUMBER, RANK and DENSE_RANK; Ties; Top N per group; Missing PARTITION BY.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

A points table lists every team, not only the winners.
Next to each team, it shows the group total and the team's place.
Two teams can finish with equal points, so they share a place.
The next place then needs a clear rule.

A <span style="color:#D9660B">**tie**</span> means two rows hold the same value, so neither can be placed above the other.

This session shows how to keep every row, add a group total, and give fair places.

> <span style="color:#2F7DDE">**Think about it:**</span> If two teams share second place, should the next team be third or fourth?

---

### <span style="color:#2F7DDE">The Points Table Puzzle</span>

The tournament desk keeps one list of results.

| Team | Group | Points |
|:----:|:-----:|:------:|
| Falcons | A | 8 |
| Tigers | A | 6 |
| Royals | A | 6 |
| Comets | A | 2 |
| Lions | B | 8 |
| Hawks | B | 4 |

<span style="color:#D9660B">**What you want to happen:**</span>

- Every team row shows its own group's total: 22 for Group A and 12 for Group B.
- Each group has its own places, and Lions and Falcons both start at place 1.
- Tigers and Royals share place 2, and the table shows how Comets is placed.

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - If the desk keeps only the top 2 of Group A, is Royals dropped?
> - What would the total show if the desk forgot the groups?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. What is Group A's total, and what does Comets' row show for it?**
Hint: Add 8, 6, 6 and 2, then repeat the total on each row.

**2. Tigers and Royals both have 6 points. Are they placed 2 and 3, or both 2?**
Hint: Equal points should not get different places.

**3. If the desk adds every team into one total, what number appears on each row?**
Hint: Add the points of Group A and Group B together.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**When two rows tie, which rule decides who stays on a top 2 list?**</span>
>
> Would you rather keep both tied rows or cut one?
