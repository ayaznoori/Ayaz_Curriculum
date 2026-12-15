## <span style="color:#2F7DDE">Pandas: Grouping and Merging</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Pandas: Grouping and Merging"]
  Q["<b>The Big Question</b><br/><i>How do you total orders per city without double counting?</i>"]
  CV["<b>Course use case</b><br/>Group 120 SHOP-A orders and attach 30 product rows"]
  RL["<b>Real-world example</b><br/>You merge two event attendance sheets by member id for a report"]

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

Have you ever pasted a city total that was twice the real warehouse count?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Group**</span> City totals with split-apply-combine.
- <span style="color:#D9660B">**Aggregate**</span> More than one metric per city with `.agg`.
- <span style="color:#D9660B">**Merge**</span> Orders to products on `product_id`.
- <span style="color:#D9660B">**Reshape**</span> A city-by-category grid with `pivot_table`.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Split-apply-combine; groupby; Several aggregations; Merge; Join types; pivot_table.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Anika on an Ajio-style marketplace desk showed Mumbai at **184** units because Excel double-counted a subtotal. Cleaned orders need **92** from `groupby`, and product categories must attach without dropping order rows on messier files.

> <span style="color:#2F7DDE">**Think about it:**</span> Which join keeps every order row when a product id might be missing?

---

### <span style="color:#2F7DDE">Before and after the fix</span>

| City | Wrong slide | After `groupby` |
|:--|:-:|:-:|
| Mumbai | 184 | 92 |
| Pune | 70 | 70 |
| Delhi | 61 | 61 |

<span style="color:#D9660B">**Wonder about this:**</span>

- How does `pivot_table` differ from copying cells in Excel?
- When would `inner` merge drop orders that `left` keeps?