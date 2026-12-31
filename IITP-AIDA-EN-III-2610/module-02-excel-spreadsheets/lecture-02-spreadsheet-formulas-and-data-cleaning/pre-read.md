## <span style="color:#2F7DDE">Spreadsheet Formulas and Data Cleaning</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Spreadsheet Formulas and Data Cleaning"]
  Q["<b>The Big Question</b><br/><i>How do you copy one bill rule down a sheet without the locked cell sliding away?</i>"]
  CV["<b>Course use case</b><br/>Build line totals on 120 grocery order rows and keep the tax cell fixed"]
  RL["<b>Real-world example</b><br/>Four roommates split an electricity bill and the meter charge slides when copied"]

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

Have you ever copied a bill rule down a list and watched the wrong cell move?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Calculate**</span> a line amount from 20 units at 10 rupees.
- <span style="color:#D9660B">**Apply**</span> a locked 80 rupee meter charge across 4 copied rows.
- <span style="color:#D9660B">**Determine**</span> the total, average, count, smallest bill, and largest bill.
- <span style="color:#D9660B">**Clean**</span> the names "  nisha " and "ANIL".
- <span style="color:#D9660B">**Convert**</span> an amount and a date stored as text into real values.
- <span style="color:#D9660B">**Remove**</span> the extra row for Anil.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Formulas; Absolute vs relative references; SUM AVERAGE COUNT MIN and MAX; TRIM PROPER and SUBSTITUTE; Text to numbers and dates; Remove duplicates.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Nisha splits one electricity bill with 3 roommates.

The sheet has 4 people.

Each row needs a line amount from units and the price per unit.

A meter charge of 80 rupees sits in one top cell.

Nisha copies the rule down, and the meter cell slides onto a name.

A <span style="color:#D9660B">**formula**</span> means a rule the sheet runs for you.

The same habit fixes a 120-row grocery order sheet.

> <span style="color:#2F7DDE">**Think about it:**</span> If the meter cell slides, which row still shows 80 rupees?

---

### <span style="color:#2F7DDE">The Electricity Bill Puzzle</span>

The shared bill sheet has five problems.

| Row clue | What you see |
|:--------:|:-------------|
| Nisha | 20 units at 10 rupees |
| Name | Written as "  nisha " |
| Amount | The number 200 stored as text |
| Date | 01/03/2026 stored as text |
| Anil | Listed on two rows |

<span style="color:#D9660B">**What you want to happen:**</span>

- Show one line amount on Nisha's row.
- Keep the 80 rupee meter charge fixed on every copied row.
- Keep one row for Anil.

Here is how a line amount might start. You do not need to understand it yet.

```python
units = 20
rate = 10
print(units * rate)
```

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - What is 20 times 10 before the meter charge is added?
> - Why would a plain row count say 5 people when only 4 live there?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. What is the line amount for 20 units at 10 rupees?**

Hint: Multiply the units by the price on that row.

**2. The meter charge lives in one top cell. What should stay the same when you copy the rule down?**

Hint: Every row should still read 80 rupees.

**3. Anil is on two rows. What should the bill list show for him?**

Hint: One person should appear once.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**Should the 80 rupee meter charge stay fixed when you copy the rule down 4 rows?**</span>
>
> What goes wrong on row 3 if that cell slides?
