## <span style="color:#2F7DDE">Joins: Combining Multiple Tables</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Joins: Combining Multiple Tables"]
  Q["<b>The Big Question</b><br/><i>How do you pair two lists on one shared code and still see who is left out?</i>"]
  CV["<b>Course use case</b><br/>Match 120 Seller A orders to a 30-product list: 117 find a product and 3 do not"]
  RL["<b>Real-world example</b><br/>A cinema counter matches 5 booking slips to the seat chart before the show"]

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

Have you ever wondered how a cinema counter knows which booking slip belongs to which seat?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Identify**</span> the seat code that links each of the 5 booking slips to the seat chart.
- <span style="color:#D9660B">**Predict**</span> how many ticket lines print when seat A1 appears on 2 slips.
- <span style="color:#D9660B">**Determine**</span> which seats on the chart no slip mentions.
- <span style="color:#D9660B">**Compare**</span> four ways of pairing slips with seats by which unmatched slips or seats stay on the list.
- <span style="color:#D9660B">**Build**</span> one combined list from slips, seats and show times.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Keys and INNER JOIN; LEFT, RIGHT and FULL JOIN; Unmatched rows (IS NULL); Row count after a join; Join three tables.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

You book seats for Friday's show. The counter keeps a pile of booking slips and a seat chart.

Each slip carries a seat code such as A1. The chart carries the same code and the row that seat sits in.

To print your ticket, the clerk matches the slip code to the chart code. Then one slip says C9, and the chart has no C9.

A <span style="color:#D9660B">**join**</span> means pairing each row in one table with its matching rows in another table, using a shared code.

In this course, you pair Seller A's orders with her product list to build one report.

> <span style="color:#2F7DDE">**Think about it:**</span> What should the clerk do with the slip that has no seat?

---

### <span style="color:#2F7DDE">The Cinema Seat Puzzle</span>

The counter holds 5 booking slips. The seat chart is a second list with seats A1, A2, A3, B1 and B2. A third list holds the show times.

| Slip | Name | Seat code |
|:----:|:----:|:---------:|
| S1 | Meera | A1 |
| S2 | Kabir | A2 |
| S3 | Isha | C9 |
| S4 | Dev | A1 |
| S5 | Tara | B1 |

<span style="color:#D9660B">**What you want to happen:**</span>

- Print a ticket line for every slip whose seat is on the chart.
- Show every slip, even one whose seat is missing from the chart.
- List the seats that nobody booked.

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - Why does seat A1 matter when two slips carry it?
> - How would you tell a missing seat from a seat nobody booked?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. How many ticket lines print if you keep only slips whose seat code is on the chart?**
Hint: Check each slip's code against the chart, one slip at a time.

**2. Seat A1 sits once on the chart but appears on 2 slips. How many lines does A1 produce?**
Hint: Each slip pairs with the matching seat once.

**3. Which seats would you list as "nobody booked", and where do you start looking?**
Hint: Start from the chart and look for seats that no slip mentions.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**When two lists share a code, which rows disappear and which rows stay?**</span>
>
> Which row would you hate to lose from Friday's list, and why?
