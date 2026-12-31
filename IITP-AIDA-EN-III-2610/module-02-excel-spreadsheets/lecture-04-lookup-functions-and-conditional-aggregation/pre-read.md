## <span style="color:#2F7DDE">Lookup Functions and Conditional Aggregation</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Lookup Functions and Conditional Aggregation"]
  Q["<b>The Big Question</b><br/><i>How do you fill missing prices when the key almost matches but spaces hide the link?</i>"]
  CV["<b>Course use case</b><br/>Pull catalog prices onto Seller A order rows and band a 4500 rupee total"]
  RL["<b>Real-world example</b><br/>A caterer matches dish codes to a price list and twelve rows stay blank"]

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

Have you ever typed an id correctly yet the sheet still shows an empty price cell?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Match**</span> an order line to a catalog row on an exact id.
- <span style="color:#D9660B">**Return**</span> a clear not-found message when the id is missing.
- <span style="color:#D9660B">**Spot**</span> a blank price caused by extra spaces in the key.
- <span style="color:#D9660B">**Show**</span> a readable fallback instead of a red error cell.
- <span style="color:#D9660B">**Total**</span> sales with shop and category filters together.
- <span style="color:#D9660B">**Assign**</span> a commission band from a sorted threshold table.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> VLOOKUP; XLOOKUP; Fixing #N/A in lookups; IFERROR; SUMIFS and COUNTIFS; Banding with a lookup.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Ibrahim plans a family dinner with a caterer price list.

His order sheet lists dish codes in one column.

Prices live on a second tab keyed by the same code.

Twelve rows show blank prices though the codes look right on screen.

Hidden spaces after a code stop an exact match.

He also wants only veg dishes totaled, not every line on the sheet.

A <span style="color:#D9660B">**lookup**</span> means fetch a value from another table when keys match.

The same skill fills prices on a Seller A order sheet before a Monday call.

> <span style="color:#2F7DDE">**Think about it:**</span> Would trimming spaces change whether two ids match?

---

### <span style="color:#2F7DDE">The Caterer Price List Puzzle</span>

The dinner sheet has five clues.

| Row clue | What you see |
|:--------:|:-------------|
| Code | DAL-01 on the order tab |
| Catalog | DAL-01 price on a second tab |
| Miss | Twelve ids with trailing spaces |
| Sum | Need veg sales only, not all dishes |
| Bands | Order total 4500 rupees needs one commission label |

<span style="color:#D9660B">**What you want to happen:**</span>

- Fill each price from the catalog tab.
- Show a friendly message when a code is missing.
- Sum only rows that pass two rules at once.

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - Why might DAL-01 and DAL-01 with a space fail to match?
> - If you sum every dish, why would veg totals look too high?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. The catalog tab holds prices by dish code. What should each order row gain?**

Hint: One price cell tied to the code on that row.

**2. Twelve rows look correct but stay blank. What tiny difference might hide in the key?**

Hint: Spaces at the end of a code do not show on screen.

**3. You need veg sales only. Why is one filter on dish type not enough?**

Hint: You may still need a shop or date rule in the same total.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**For commission bands, must the threshold column be sorted low to high?**</span>
>
> What could go wrong for a 4500 rupee row if the order is random?