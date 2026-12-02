## <span style="color:#2F7DDE">Self Joins, Cross Joins and Subqueries</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Self Joins, Cross Joins and Subqueries"]
  Q["<b>The Big Question</b><br/><i>How can one list be matched with itself, with another list, or with its own average?</i>"]
  CV["<b>Course use case</b><br/>Fix a Seller A total that shows ₹157,396 instead of ₹127,850"]
  RL["<b>Real-world example</b><br/>A school quiz league links each team to its mentor team and scores every team in every round"]

  CUR ==> Q
  Q ==>|&nbsp;Used in the course&nbsp;| CV
  Q ==>|&nbsp;Seen in real life&nbsp;| RL

  classDef currSes fill:#ffe0b2,stroke:#ef6c00,color:#4e342e,stroke-width:3px
  classDef ask fill:#e3f2fd,stroke:#1565c0,color:#0d47a1,stroke-width:3px
  classDef val fill:#e8f5e9,stroke:#2e7d32,color:#1b5e20

  class CUR currSes
  class Q ask
  class CV,RL val

  linkStyle default stroke-width:3px
```

---

### <span style="color:#2F7DDE">What You'll Learn</span>

Have you ever wondered how a quiz league can say "Owls are mentored by Falcons" from one single team list?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Describe**</span> how the Eagles row finds its mentor, when the mentor sits in the same list.
- <span style="color:#D9660B">**Explain**</span> why 4 teams and 3 rounds give 12 score-sheet lines, and when you want that.
- <span style="color:#D9660B">**Write**</span> a small question inside a bigger one that shows the league average beside every team.
- <span style="color:#D9660B">**Diagnose**</span> why a points total reads 300 when the four teams scored 100 in all.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Self join; Cross join; Subquery in SELECT; Join fan-out.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Your school runs a quiz league with 4 teams. One list holds each team, its mentor team and its points.

The mentor team is named in the same list. The Falcons mentor the Owls and the Hawks.

The organiser needs a score sheet with one line per team per round. She also wants each team's points next to the league average.

Then she adds the 3 players of each team to the list. The total points suddenly look three times too big.

A <span style="color:#D9660B">**subquery**</span> means a small question asked inside a bigger question, such as "what is the average?"

In this course, you check a Seller A report total before anyone trusts it.

> <span style="color:#2F7DDE">**Think about it:**</span> Why would adding players to the list change the team points?

---

### <span style="color:#2F7DDE">The Quiz League Puzzle</span>

The league list has 4 teams. Each team has 3 players in a separate list.

| Team | Mentor team | Points |
|:----:|:-----------:|:------:|
| Falcons | none | 40 |
| Owls | Falcons | 30 |
| Hawks | Falcons | 20 |
| Eagles | Owls | 10 |

<span style="color:#D9660B">**What you want to happen:**</span>

- Show each team's name next to its mentor team's name.
- Create one score-sheet line for every team in every round.
- Show each team's points beside the league average.

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - How can the mentor name come from the same list as the team?
> - What happens to the total when each team row repeats once per player?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. Who mentors the Eagles, and which row do you read to find the answer?**
Hint: The mentor column holds a team name that also sits in the Team column.

**2. The league plays 3 rounds. How many score-sheet lines come from pairing every team with every round?**
Hint: Multiply the number of teams by the number of rounds.

**3. Which teams score above the league average?**
Hint: Add the four scores, divide by 4, then compare each team.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**When does combining lists give you more lines than you started with?**</span>
>
> Which total in your own life could be counted twice this way?
