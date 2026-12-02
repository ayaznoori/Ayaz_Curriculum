## <span style="color:#2F7DDE">Subqueries Contd and CASE WHEN</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Subqueries Contd and CASE WHEN"]
  Q["<b>The Big Question</b><br/><i>How do you label, compare and fill in your data when cells are blank?</i>"]
  CV["<b>Course use case</b><br/>Label 120 Seller A orders Small, Medium or Large, and handle 18 blank discounts"]
  RL["<b>Real-world example</b><br/>A tea stall owner marks each day Busy, Normal or Slow in a weekly notebook"]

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

Have you ever wondered how a tea stall owner decides which days were Busy without counting every cup again?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Predict**</span> whether a blank cell equals 5, differs from 5, or stays unknown.
- <span style="color:#D9660B">**Select**</span> the days that beat the notebook's average, using a small question inside the main question.
- <span style="color:#D9660B">**Apply**</span> a rule that labels each day Busy, Normal or Slow.
- <span style="color:#D9660B">**Demonstrate**</span> how to show 0 instead of a blank for free cups on Wednesday.
- <span style="color:#D9660B">**Use**</span> a small table built from the notebook as the source of a bigger question.
- <span style="color:#D9660B">**Write**</span> one question that matches milk suppliers to days, keeps busy days and totals the cups.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Subquery in WHERE; Subquery in FROM; CASE WHEN and bucketing; NULL in comparisons; COALESCE and NULLIF; Join, filter, aggregate in one query.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

A tea stall owner writes one line per day in a notebook. Each line holds the cups sold and the free cups given.

On Wednesday she forgot to write the free cups. The cell stays blank.

She wants to find out which days beat the average and which days were Busy. She must also decide what a blank means.

A <span style="color:#D9660B">**subquery**</span> means a small question asked inside a bigger question, such as "what is the average?"

In this course, you label Seller A's orders and handle blank discounts in the same way.

> <span style="color:#2F7DDE">**Think about it:**</span> Does a blank cell mean 0 free cups, or does it mean nobody checked?

---

### <span style="color:#2F7DDE">The Tea Stall Notebook Puzzle</span>

The notebook holds 5 days. A second page lists which supplier brought the milk each day.

| Day | Cups sold | Free cups given |
|:---:|:---------:|:---------------:|
| Monday | 80 | 5 |
| Tuesday | 120 | 0 |
| Wednesday | 200 | blank |
| Thursday | 60 | 5 |
| Friday | 140 | blank |

<span style="color:#D9660B">**What you want to happen:**</span>

- Keep only the days that sold more cups than the average day.
- Label each day Busy, Normal or Slow.
- Show 0 in place of every blank free-cups cell.

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - Is Wednesday's blank equal to 5, not equal to 5, or neither?
> - Where would the average come from if you never write it down?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. Which days sold more cups than the average day?**
Hint: Add the five days, divide by 5, then compare each day.

**2. Busy means 150 cups or more, Slow means under 100, and every other day is Normal. How do you label Thursday and Friday?**
Hint: Check the rules one at a time, from Busy down to Slow.

**3. Wednesday's free-cups cell is blank. Is it equal to 5, not equal to 5, or unknown?**
Hint: Think about a cell that nobody filled in.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**How can one question label every row, compare it with an average and treat blanks fairly?**</span>
>
> Which blank in your own notes would you fill with 0, and which would you leave empty?
