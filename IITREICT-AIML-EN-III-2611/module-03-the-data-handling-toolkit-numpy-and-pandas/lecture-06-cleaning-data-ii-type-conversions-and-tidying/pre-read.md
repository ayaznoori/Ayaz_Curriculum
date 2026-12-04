## <span style="color:#2F7DDE">Cleaning Data II: Type Conversions and Tidying</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Cleaning Data II: Type Conversions and Tidying"]
  Q["<b>The Big Question</b><br/><i>Why does a hostel sheet sort wrong when every date looks filled?</i>"]
  CV["<b>Course use case</b><br/>You load 120 hostel inspection rows and fix scores, dates, block names, and headers"]
  RL["<b>Real-world example</b><br/>You fix exam dates pasted as text before counting how many tests fall in March"]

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

Have you ever wondered why a column full of numbers still refuses to sort or average?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**read**</span> which columns stayed as text after `read_csv` on **120** hostel rows.
- <span style="color:#D9660B">**parse**</span> mixed date text into real date values you can sort.
- <span style="color:#D9660B">**strip**</span> symbols and map block names before math on scores and fees.
- <span style="color:#D9660B">**rename**</span> columns so the warden upload template accepts the file.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Type Conversions; Date Conversion; Tidy Data; Cleaning Workflows.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Meera finished missing-value and duplicate checks on the north hostel inspection export. The sheet still fails the OYO-style ops desk rules: scores carry a **pts** suffix, inspection dates use four different text shapes, and headers like `RoomCode` do not match the upload form.

A <span style="color:#D9660B">**tidy table**</span> means each column has one meaning, one storage type, and one spelling per block name.

This continues the hostel thread on `hostel_inspection_messy.csv` beside `hostel_room_scores.csv`.

> <span style="color:#2F7DDE">**Think about it:**</span> Can you sort rooms by inspection week if dates are still plain text?

---

### <span style="color:#2F7DDE">Messy Hostel Export Puzzle</span>

One row from the **120**-line export:

| Field | Messy example | Risk |
|:--|:--|:--|
| ScoreTxt | ` 88 pts `, `unknown` | Mean score fails |
| InspectDt | `13/01/2025`, `13-Jan-2025` | Sort by week fails |
| blk | `east block`, `EAST BLOCK` | Block counts split |
| mess_fee_rupees | `Rs 3,500`, ` Rs -- ` | Fee compare fails |

<span style="color:#D9660B">**What you want to happen:**</span>

- Turn scores and fees into numbers with clear rules for bad text.
- Parse dates with `dayfirst` where day-month-year order appears.
- Map block spellings to **East**, **North**, **South**, **West**.
- Rename columns to `room_code`, `block`, `inspected_on`, and `mess_fee`.

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - Should you strip **pts** before or after you rename `ScoreTxt`?
> - Why use `errors='coerce'` instead of letting the cell crash the notebook?