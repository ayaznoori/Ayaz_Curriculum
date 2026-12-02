## <span style="color:#2F7DDE">Self and Cross Joins with Subqueries</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Self and Cross Joins with Subqueries"]
  Q["<b>The Big Question</b><br/><i>How can one list point to itself, and why does a total grow when you add one more list?</i>"]
  CV["<b>Course use case</b><br/>Match 36 Seller A buyers to the buyer who invited them, then fix a report that shows ₹152462 instead of ₹124498"]
  RL["<b>Real-world example</b><br/>A class teacher pins a buddy list where each student writes the roll number of one classmate"]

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

Have you ever wondered how a class list can show your name beside your buddy's name?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Identify**</span> the roll number column that points back to the same list, such as Meera's buddy 02.
- <span style="color:#D9660B">**Explain**</span> why 3 students and 3 shirt sizes make a list of 9 pairs.
- <span style="color:#D9660B">**Write**</span> a small query that shows the class snack money total on every student row.
- <span style="color:#D9660B">**Diagnose**</span> why Ananya's 2 packets push the snack money total to ₹80 instead of ₹60.
- <span style="color:#D9660B">**Debug**</span> a student list that loses Priya after you add a Monday packet filter.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Self join; Cross join; Subquery in SELECT; Join fan-out; A LEFT JOIN quietly turned inner by WHERE.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Every Friday, your class teacher prepares the picnic sheet.
Each student has a roll number, a name and a buddy.
The buddy is written as a roll number from the same sheet.
The teacher wants names, not numbers, so she looks each buddy up in the same sheet.

A <span style="color:#D9660B">**join**</span> means placing two lists side by side by matching a shared column.

Last session you joined two different tables. This session joins a table to itself, pairs every row on purpose, and spots reports that quietly go wrong.

> <span style="color:#2F7DDE">**Think about it:**</span> Ananya brings 2 snack packets, one line each. What is her line count?

---

### <span style="color:#2F7DDE">The Class Picnic Puzzle</span>

The teacher keeps three small lists.

**Class sheet**

| Roll | Name | Buddy roll | Snack money |
|:----:|:----:|:----------:|:-----------:|
| 01 | Ananya | | ₹20 |
| 02 | Priya | 01 | ₹20 |
| 03 | Meera | 02 | ₹20 |

**Shirt sizes:** S, M, L

**Snack packets**

| Roll | Packet | Day |
|:----:|:------:|:---:|
| 01 | P-1 | Mon |
| 01 | P-2 | Mon |
| 03 | P-3 | Tue |

<span style="color:#D9660B">**What you want to happen:**</span>

- Meera's line shows the name Priya as her buddy.
- Every student gets one trial shirt in every size.
- Every line shows the class total of ₹60, and it stays ₹60 after packets are added.

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - What is the trial shirt count for 3 students and 3 sizes?
> - What shows in the buddy box for Ananya, who has no buddy?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. Which column links Meera to her buddy on the class sheet?**
Hint: Find the number that matches another roll in the same list.

**2. Ananya's 2 packets are on 2 lines. What is her line count on a joined list?**
Hint: Count one line per packet, not one line per student.

**3. The teacher lists every student with a Monday packet. Where does Priya go?**
Hint: Priya has no packet on any line.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**When a join adds lines, which total can you still trust?**</span>
>
> How would you check the line count before and after the join?
