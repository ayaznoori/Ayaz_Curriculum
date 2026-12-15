## <span style="color:#2F7DDE">NumPy Arrays and Vectorisation</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>NumPy Arrays and Vectorisation"]
  Q["<b>The Big Question</b><br/><i>How do you change every daily unit in one step without a typo in a loop?</i>"]
  CV["<b>Course use case</b><br/>Festival bonus on 120 SHOP-A daily unit rows"]
  RL["<b>Real-world example</b><br/>You adjust every test score by the same grace marks in a spreadsheet column"]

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

Have you ever updated five notebook cells and still shown the wrong total on a slide?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Import**</span> NumPy with `import`, `from … import`, and aliases.
- <span style="color:#D9660B">**Build**</span> Arrays from lists and nested tables.
- <span style="color:#D9660B">**Subtract**</span> Matching arrays without a hand loop.
- <span style="color:#D9660B">**Predict**</span> Broadcast shapes before you add zone adjustments.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Import NumPy; Create arrays; Elementwise arithmetic; Vectorised expressions; Indexing and slicing; Broadcasting rules.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Meera on Seller A's Dunzo-style dispatch desk kept daily units in Python lists. One duplicated loop cell made day five disagree with the warehouse count.

NumPy stores counts in blocks with a visible shape, so one `+ 5` line updates every day together.

> <span style="color:#2F7DDE">**Think about it:**</span> Would you rather fix one vector line or hunt for which loop index you mistyped?

---

### <span style="color:#2F7DDE">Seller A desk puzzle</span>

| Piece | What you need |
|:--|:--|
| **120** days in `shop_a_daily_units.csv` | Same file grain for charts and checks |
| Five-day promo sample | Practice import, subtract, slice, broadcast |
| Meera's mistake | Loop typo versus `arr + 5` |

<span style="color:#D9660B">**Wonder about this:**</span>

- What prints for `.shape` on a list versus an `ndarray`?
- When can `(3, 2)` plus `(1, 2)` run without an error?