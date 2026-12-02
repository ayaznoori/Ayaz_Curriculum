## <span style="color:#2F7DDE">Types and Scales of Data</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Types and Scales of Data"]
  Q["<b>The Big Question</b><br/><i>How do you tell whether a column is a label, a rank, or a true measurement?</i>"]
  CV["<b>Course use case</b><br/>Classify 11 columns in Seller A's 120-row listing sheet before any chart"]
  RL["<b>Real-world example</b><br/>A school report stores roll numbers as digits, but roll number is not a math score"]

  CUR ==> Q
  Q ==>|&nbsp;Used in the course&nbsp;| CV
  Q ==>|&nbsp;Seen in real life&nbsp;| RL

  classDef currSes fill:#ffe0b2,stroke:#ef6c00,color:#4e342e,stroke-width:3px
  classDef ask fill:#e3f2fd,stroke:#1565c0,color:#0d47a1,stroke-width:3px
  classDef val fill:#e8f5e9,stroke:#2e7d32,color:#1b5e20,stroke-width:3px

  class CUR currSes
  class Q ask
  class CV,RL val

  linkStyle default stroke-width:3px
```

---

### <span style="color:#2F7DDE">What You'll Learn</span>

Have you ever seen someone average house door numbers and call it the "typical door"?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**classify**</span> a column as nominal, ordinal, interval or ratio using three simple questions.
- <span style="color:#D9660B">**separate**</span> identifiers, category labels and free text using unique-value counts.
- <span style="color:#D9660B">**explain**</span> why a mean is valid for price but not for warehouse pincode.
- <span style="color:#D9660B">**spot**</span> one chart choice that misleads because the data type was ignored.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Nominal, ordinal, interval and ratio; IDs versus categories; summaries that fit the type; misleading charts.
>
> Join the session to learn each in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Seller A uploads `seller_a_listings.csv` with 120 rows.

Some columns look numeric but behave like names.

If you treat every number the same, your summary and your chart can lie without any error message.

> <span style="color:#2F7DDE">**Think about it:**</span> Can you add two star ratings and get a meaningful total?

---

### <span style="color:#2F7DDE">The Listing Sheet Puzzle</span>

| Column | Looks like | Question to ask first |
|:--|:--|:--|
| `category` | text labels | Can you swap labels without changing meaning? |
| `star_rating` | 1 to 5 | Is there order without equal steps? |
| `price_rupees` | rupees | Does zero mean none, and can you divide fairly? |

<span style="color:#D9660B">**What you want to happen:**</span>

- Place each column on the right scale before you summarise.
- Pick a count, a median, or a mean only when the scale allows it.
- Choose a bar or a line chart that matches the scale.

---

### <span style="color:#2F7DDE">Think It Through</span>

**1. Two warehouse pincodes differ. Is their difference a distance on a map?**

- A) Yes, always
- B) No, they are names for places

**2. Star rating goes from 1 to 5. Can you say rating 4 is exactly twice rating 2?**

- A) Yes
- B) No, the steps are ordered but not necessarily equal

**3. Why should category counts use a bar chart, not a connected line?**

- A) Categories have no natural order for a slope to mean anything
- B) Lines are always wrong in Colab