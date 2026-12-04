## <span style="color:#2F7DDE">Feature Engineering Strategies</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Feature Engineering Strategies"]
  Q["<b>The Big Question</b><br/><i>How do you turn messy order rows into numbers a model can learn from?</i>"]
  CV["<b>Course use case</b><br/>Shape <b>120</b> campus fresh-order rows into date, text, and category columns, then fit encoders on the training slice only"]
  RL["<b>Real-world example</b><br/>The railway app tags Saturday journeys before it colours the waitlist bar"]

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

Have you ever wondered why a delivery app does not feed the words *rain delay at gate* straight into a prediction button?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Explain**</span> why a model needs numeric **features** instead of raw text and category labels on **120** orders.
- <span style="color:#D9660B">**Create**</span> new columns from order dates, driver notes, and basket math.
- <span style="color:#D9660B">**Encode**</span> zone and slot names with one-hot and label tricks.
- <span style="color:#D9660B">**Judge**</span> which new columns are safe to keep before training on the train split only.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Feature Engineering, Encoding, Categorical Variables, Feature Creation.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Kavya already knows how to hold out test rows from last session. She still hands a tree four number columns while the sheet also holds dates, zone names, and short driver notes. The tree cannot read words. The desk needs a careful recipe that turns each row into a tidy number grid without peeking at test rows while building that recipe.

A <span style="color:#D9660B">**feature**</span> means one number column the model can add up or split on, built from something raw like a date or a zone name.

That work sits between **prepare** and **train** in the ML workflow you already named.

> <span style="color:#2F7DDE">**Think about it:**</span> Which parts of an order row are already numbers, and which parts still need a conversion step?

---

### <span style="color:#2F7DDE">Campus Parcel Window Puzzle</span>

You stare at three invented fresh orders before the morning stand-up.

| order_id | zone | order_date | driver_note |
|:--------:|:----:|:----------:|:------------|
| AM0001 | North | 2026-10-12 | late handoff |
| AM0002 | East | 2026-10-03 | on time |
| AM0008 | South | 2026-10-20 | rain delay at gate |

<span style="color:#D9660B">**What you want to happen:**</span>

- Turn **order_date** into a weekday number and a weekend flag.
- Turn **driver_note** into a note length and a late-or-delay flag.
- Expand **zone** into separate 0/1 columns without using test rows to learn the zone list.

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - Can a tree split on the word *North* without an encoding step?
> - Should the encoder see all **120** rows or only training rows?

---

### <span style="color:#2F7DDE">Think It Through</span>

1. **Count the types:** How many columns in the full sheet are already numbers versus words or dates?
2. **Pick a conversion:** For **2026-10-12**, what weekday number would you store?
3. **Spot leakage:** If **driver_note** often mentions *late* exactly when the order missed SLA, should that column stay in training?

> <span style="color:#2F7DDE">**Carry this into class:**</span> You are not choosing the final model today; you are shaping honest inputs on the training slice only.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

**When Kavya one-hot encodes zone names, should the encoder fit on training rows only or on all rows including the locked test slice — and how will she know a text flag is too perfect to trust?**

---