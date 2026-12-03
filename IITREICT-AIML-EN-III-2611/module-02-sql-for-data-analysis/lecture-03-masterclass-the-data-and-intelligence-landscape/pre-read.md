## <span style="color:#2F7DDE">MasterClass: The Data and Intelligence Landscape</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>MasterClass: The Data and Intelligence Landscape"]
  Q["<b>The Big Question</b><br/><i>How does one veg muffin order move from the counter pad to a mentor screen—and where does an analyst sit?</i>"]
  CV["<b>Course use case</b><br/>Name create, store, process, and consume steps for campus_snack_orders before the batch returns to SQL filters"]
  RL["<b>Real-world example</b><br/>A metro card app records each tap in a table and shows your balance on the phone"]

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

Have you ever wondered why the snack desk keeps a table, a payment blob, and sticky notes together?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**list**</span> the four **information lifecycle** stages from counter entry to mentor chat for one **order_id**.
- <span style="color:#D9660B">**classify**</span> **campus_snack_orders** rows, payment JSON snippets, and free-text **special_note** lines by data shape.
- <span style="color:#D9660B">**summarise**</span> where a data analyst sits between stored snack rows, models, and kitchen decisions.
- <span style="color:#D9660B">**explain**</span> at a high level why learning-from-data showed up in analytics after rule-only reports.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Information lifecycle; structured, semi-structured, and unstructured data; AI and analytics ecosystem; rise of machine learning.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Desk mentor Naina could not tell captains which file fed the live snack count on Sunday.

She stored order rows in a spreadsheet.
She pasted payment blobs from a chat app.
She kept allergy notes in one long doc.

On Monday the batch returns to **WHERE** filters in SQL.

This masterclass steps back to four lifecycle stages.
Data is **created** at the counter, **stored** in files, **processed** into totals, and **consumed** on a screen.

An **information lifecycle** means the path from first capture to the moment someone acts on a number.

Google Colab may host two short Python sketches; a whiteboard works too.

> <span style="color:#2F7DDE">**Think about it:**</span> Which lifecycle stage is “save **120** snack rows in **campus_snack_orders**”?

---

### <span style="color:#2F7DDE">The Snack Insight Desk Puzzle</span>

| Shape at the Haldiram-style desk | Example you might see |
|:--|:--|
| Structured table rows | **order_id** 7, **veg muffin**, qty **3**, **BLOCK-A** |
| Semi-structured payment snippet | pay_id **P88**, amount **135** in one message blob |
| Unstructured note | “Parent called—no peanuts on **order_id** 41” |

<span style="color:#D9660B">**What you want to happen:**</span>

- Tell sponsors which stream feeds the live order count.
- Place the analyst role between raw snack files and a fair block report.
- Separate rule-only totals from patterns that need learning-from-data.

Here is how it might start. You do not need to understand it yet.

```python
lifecycle = ["create", "store", "process", "consume"]
row = {"order_id": 7, "snack_name": "veg muffin"}
print(lifecycle[1], row)
```

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - Which data shape is the **campus_snack_orders** table?
> - At which lifecycle stage does “**BLOCK-A** spent ₹**420** tonight” appear on a phone?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. A volunteer types one snack line into **campus_snack_orders**. Which lifecycle stage is that?**

Hint: The row did not exist in the table until someone entered it.

- A) **consume**
- B) **create**
- C) **process**
- D) **delete**

**2. A payment app returns a JSON blob with **pay_id** and **amount**. Which shape label fits?**

Hint: It has named fields but is not a fixed SQL table.

- A) Structured only
- B) Semi-structured
- C) Unstructured only
- D) No shape at all

**3. Who turns stored snack rows into a fair block total before captains argue?**

Hint: Think about the role between the table and the decision chat.

- A) Only the printer
- B) A data analyst framing the question
- C) The ceiling fan
- D) A blank **special_note** cell

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**Where does your snack-table work from last week sit inside the bigger intelligence map?**</span>
>
> What changes for the mentor if learning-from-data joins rule-based SQL totals?