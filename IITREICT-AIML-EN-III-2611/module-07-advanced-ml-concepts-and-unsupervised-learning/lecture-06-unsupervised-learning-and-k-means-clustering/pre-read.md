## <span style="color:#2F7DDE">Unsupervised Learning and K-Means Clustering</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Unsupervised Learning & K-Means"]
  Q["<b>The Big Question</b><br/><i>How do you group customers when there is no label to predict?</i>"]
  CV["<b>Course use case</b><br/>Scale four behaviour columns on <b>120</b> invented Meesho-style resellers, pick <b>k=3</b> with the elbow, and name promo bands"]
  RL["<b>Real-world example</b><br/>Your music app creates playlists by what you play, not by a teacher marking each song “like” or “skip”"]

  CUR ==> Q
  Q ==>|&nbsp;Used in the course&nbsp;| CV
  Q ==>|&nbsp;Seen in real life&nbsp;| RL

  classDef currSes fill:#ff6f00,stroke:#e65100,color:#ffffff,stroke-width:3px
  classDef ask fill:#1565c0,stroke:#0d47a1,color:#ffffff,stroke-width:3px
  classDef val fill:#2e7d32,stroke:#1b5e20,color:#ffffff

  class CUR currSes
  class Q ask
  class CV,RL val

  linkStyle default stroke-width:3px
```

---

### <span style="color:#2F7DDE">What You'll Learn</span>

Have you ever tried to “predict” a column that was never in the export?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Frame**</span> tasks with **no target** to predict on a behaviour sheet.
- <span style="color:#D9660B">**Cluster**</span> scaled numeric rows with **k-means** and read cluster sizes.
- <span style="color:#D9660B">**Choose**</span> **k** using the **elbow method** on inertia.
- <span style="color:#D9660B">**Profile**</span> and **name** segments from cluster means.
- <span style="color:#D9660B">**Judge**</span> usefulness with a **silhouette** score and a business story.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Unsupervised Learning; K-Means; Elbow Method; Segmentation.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

You already trained **supervised** models with labels, scaled mixed units before distance models, and compared ensemble votes on labeled routes. Growth teams still ask for **segments** when no churn or fraud flag exists—only behaviour columns.

<span style="color:#D9660B">**Unsupervised learning**</span> finds groups in numeric space without a column to predict.

**K-means** alternates between assigning rows to centroids and moving centroids to cluster averages.

> <span style="color:#2F7DDE">**Think about it:**</span> If every reseller gets the same Diwali coupon, which high-return stalls might cost you more next month?

---

### <span style="color:#2F7DDE">Reseller Desk Snapshot</span>

Growth lead Neha holds **120** invented reseller rows: active days, monthly orders, return rate, and average order value. There is **no** `churn_flag`. Her mistake was hunting for a label instead of scaling behaviour and clustering.

Bring **Google Colab**, upload `data/meesho_reseller_activity.csv`, and recall how **StandardScaler** rebalanced units on the pick desk.

---

### <span style="color:#2F7DDE">Warm-Up Questions</span>

1. Which column on Neha’s sheet is a **target** for supervised learning?
2. Why might **return_rate** and **orders_30** need scaling before k-means?
3. What does a bend in an **elbow plot** suggest about **k**?

We answer these live with runnable Colab cells and charts tied to the same numbers.