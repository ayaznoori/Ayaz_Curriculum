## <span style="color:#2F7DDE">Clustering for Customer Segments</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Clustering for Customer Segments"]
  Q["<b>The Big Question</b><br/><i>How do you group buyers when there is no label column?</i>"]
  CV["<b>Course use case</b><br/>Scale SHOP-A behaviour columns and compare k-means, linkage, and DBSCAN"]
  RL["<b>Real-world example</b><br/>A beauty app sends three promo tracks instead of one blast coupon"]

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

How do you group buyers when there is no label column?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Scale**</span> mixed units on **120** SHOP-A parcel rows before distance-based clustering
- <span style="color:#D9660B">**Run**</span> k-means with **k=3** and read cluster sizes
- <span style="color:#D9660B">**Read**</span> a silhouette score as cohesion versus separation
- <span style="color:#D9660B">**Fit**</span> agglomerative clustering with ward linkage
- <span style="color:#D9660B">**Mark**</span> sparse parcels as DBSCAN noise

> <span style="color:#2F7DDE">**Topics you will meet:**</span> k-means; silhouette; agglomerative linkage; DBSCAN eps and min_samples
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Supervised models need a target column. Promo desks often only have behaviour numbers—tenure, distance, pack time—and want segments, not predictions. Clustering discovers groups from numeric patterns alone when features are scaled to fair distances.

> <span style="color:#2F7DDE">**Think about it:**</span> What breaks if grams dominate kilometres in a distance calculation?