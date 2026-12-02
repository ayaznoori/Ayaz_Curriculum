## <span style="color:#2F7DDE">Subqueries Contd and CASE WHEN</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Subqueries Contd and CASE WHEN"]
  Q["<b>The Big Question</b><br/><i>How do you ask a smaller question inside a bigger one, and trust an answer that shows no error?</i>"]
  CV["<b>Course use case</b><br/>Label 30 Seller A products as Budget, Mid or Premium and fix 5 report lines that ran but were wrong"]
  RL["<b>Real-world example</b><br/>A teacher turns test marks into grades A, B and C and flags students above the class average"]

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

Have you ever wondered how a teacher spots the students above the class average without checking each mark by hand?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Calculate**</span> the class average of 60 and name the one student who scored above it.
- <span style="color:#D9660B">**Classify**</span> the marks 80, 60 and 40 into grades A, B and C.
- <span style="color:#D9660B">**Predict**</span> what happens when Meera's blank mark meets a test such as "below 50".
- <span style="color:#D9660B">**Apply**</span> a rule that shows Meera's blank mark as "Absent" instead of 0.
- <span style="color:#D9660B">**Write**</span> one question that joins marks to subject names, keeps Maths and adds the marks.
- <span style="color:#D9660B">**Debug**</span> a Maths total that looks fine but says 100 instead of 180.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Subquery in WHERE; Subquery in FROM; CASE WHEN and bucketing; NULL in comparisons; COALESCE and NULLIF; Join filter and aggregate in one query; Fixing a query that runs but gives the wrong answer.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

After a Maths test, your teacher fills one marks sheet.
She wants a grade for each student and a list of students above the class average.
First she needs the average, and then she needs the students who beat it.
One question sits inside the other.
Meera was absent, so her mark box is empty.

A <span style="color:#D9660B">**blank**</span> means the sheet holds no value for that box, which is different from a mark of 0.

This session shows how to ask these nested questions, label each row, and handle blanks.

> <span style="color:#2F7DDE">**Think about it:**</span> Should the class average count Meera as 0, or leave her out?

---

### <span style="color:#2F7DDE">The Class Marks Puzzle</span>

The teacher keeps two small lists.

**Marks sheet**

| Student | Subject code | Marks |
|:-------:|:------------:|:-----:|
| Ananya | M | 80 |
| Priya | M | 60 |
| Meera | M | blank |
| Karthik | M | 40 |

**Subject list**

| Subject code | Subject name |
|:------------:|:------------:|
| M | Maths |
| S | Science |

<span style="color:#D9660B">**What you want to happen:**</span>

- Only Ananya appears on the list of students above the class average of 60.
- Each mark gets a grade: A for 75 or more, B for 50 or more, C below that.
- Meera's line shows "Absent", and the Maths total stays 180.

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - Does Meera belong on a list of students with marks below 50?
> - Would the class average change if the blank counted as 0?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. What is the class average if only the three real marks count?**
Hint: Add 80, 60 and 40, then divide by 3.

**2. Which grade does Priya's mark of 60 get under the rule above?**
Hint: Check the rules from the top and stop at the first one that fits.

**3. The teacher asks for every student whose mark is not 60. Is Meera on the list?**
Hint: Think about what a blank box says about the mark.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**When a report shows no error, how do you know the number is right?**</span>
>
> Which simple total could you check it against?
