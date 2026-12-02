## <span style="color:#2F7DDE">Self and Cross Joins with Subqueries</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Self and Cross Joins with Subqueries"]
  Q["<b>The Big Question</b><br/><i>How can one list relate to itself, and how do you keep its totals honest?</i>"]
  CV["<b>Course use case</b><br/>Pair Seller A buyers from the same city and list 4 sizes for each of 30 products"]
  RL["<b>Real-world example</b><br/>A fest desk pairs each new volunteer with the buddy who trained them and totals the hours"]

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

Have you ever wondered how a fest desk can show each volunteer beside the buddy who trained them?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Identify**</span> the buddy of each volunteer by reading one name list twice, once for the volunteer and once for the buddy.
- <span style="color:#D9660B">**Explain**</span> why 3 stalls and 2 shifts give 6 duty slots when every stall meets every shift.
- <span style="color:#D9660B">**Calculate**</span> the average of 5 hours and print it beside each volunteer's own hours.
- <span style="color:#D9660B">**Trace**</span> how 15 hours turn into 30 when every volunteer holds two snack coupons.
- <span style="color:#D9660B">**Check**</span> a duty list that loses Kabir because one filter was placed in the wrong spot.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Self join; Cross join; Subquery in SELECT; Join fan-out; A LEFT JOIN quietly turned inner by WHERE.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Your college fest has four volunteers on a duty chart. Each new volunteer was trained by an older one.

The desk wants one sheet with the volunteer and the trainer side by side. Both names live in the same list.

The desk also keeps a snack coupon list. Each volunteer holds two coupons.

A <span style="color:#D9660B">**join**</span> means placing two lists side by side by matching a shared column, such as a volunteer name.

You will join Seller A's tables to themselves and to each other in this course.

> <span style="color:#2F7DDE">**Think about it:**</span> If every volunteer holds two coupons, what happens to the total hours when coupons join the chart?

---

### <span style="color:#2F7DDE">The Volunteer Duty Puzzle</span>

Here is the duty chart for Saturday. Kabir joined late and has no duty yet.

| Volunteer | Trained by | Hours worked | Duty day |
|:---------:|:----------:|:------------:|:--------:|
| Asha | Ravi | 6 | Saturday |
| Ravi | nobody | 4 | Saturday |
| Meera | Asha | 5 | Saturday |
| Kabir | Ravi | blank | blank |

<span style="color:#D9660B">**What you want to happen:**</span>

- One sheet that shows each volunteer next to the name of their trainer.
- The average hours printed beside every volunteer's own hours.
- A Saturday list that still shows Kabir with a blank duty.

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - Why would the 15 total hours print as 30 once the coupons join the chart?
> - What happens to Kabir when the sheet keeps only rows with a Saturday duty?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. Who trained Meera, and how many hours did that person work?**
Hint: Read the same chart twice, once for Meera and once for her trainer.

**2. A stall list holds 3 stalls and a shift list holds 2 shifts. How many duty slots exist when every stall meets every shift?**
Hint: Pair the first stall with each shift, then do the same for the other two.

**3. Asha holds two coupons. How many lines does Asha get when coupons join the chart?**
Hint: One line prints for each coupon.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**How do you make one list talk to itself, and keep every volunteer without counting any hours twice?**</span>
>
> Which line of the Saturday list would you check first to see whether Kabir is still there?
