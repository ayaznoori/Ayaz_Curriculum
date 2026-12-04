# <font color='#1d4ed8'>Lecture Script: Master Class: Vectors and Linear Algebra: The Mathematics of Space and Direction</font>

---

## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-:|:-:|:-:|
| 1 | Row as a vector | Represent a data row as a vector: a list of numbers with a direction and a length | 28 |
| 2 | Add, subtract, scale | Add, subtract, and scale vectors both as arrows and as numbers | 30 |
| 3 | Distance in the plane | Measure the distance between two points, the idea k-means uses to group data | 32 |
| 4 | Dot product and cosine | Calculate the dot product of two vectors and turn it into cosine similarity to judge how closely their directions match<br>Explain why vectors that point the same way are treated as similar, the idea behind embeddings | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 1 on length and arrow picture; Topic 3 keeps Euclidean distance on the whiteboard until it matches the CSV pairs; Topic 4 is the embedding intuition payoff.
> Skim Topic 2 quickly if the room is fluent with component-wise algebra.

---

## <font color='blue'>Scenario</font>

Friday night at a **Meesho-style** campus reseller desk, mentor Tara opens **`meesho_reseller_engagement.csv`**: **120** invented rows with `monthly_orders`, `avg_basket_inr`, `return_rate_pct`, and `wishlist_saves`. Ops wants lookalike bundles before the semester sale, but each row is really a point in number-space — not a single column ranked on a sticky note.

> <font color="red">**🎯 Instructor Note**</font> Meesho is only the setting; do not claim it uses this data. **Google Colab** with `data/meesho_reseller_engagement.csv` uploaded. Fixed run date **4 December 2026**.

---

## <font color='blue'>Problem Statement</font>

Intern Divya sorted resellers by `monthly_orders` alone and dropped **R005** into the same WhatsApp bundle as **R002** because both show roughly **170** orders. Store managers complained: **R002** runs large baskets while **R005** clears mostly low-ticket items. The campaign copy felt wrong in half the towns.

> <font color='purple'>**When each reseller row is a vector, how do length, add/subtract/scale, distance, and cosine similarity describe who is truly close — before k-means groups them next session?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Two resellers with similar **monthly_orders** always sit close in feature space — **yes** or **no**?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

You already load sheets with **pandas**, pull numeric columns with **NumPy**, and tuned models with **grid search** last session. Today a **vector** is the ordered list of features for one row; **distance** is how far two points sit; **cosine similarity** compares direction, not size.

| Term | Plain meaning | Key formula |
|:--|:--|:--|
| Vector $\mathbf{v}$ | One row as an arrow from the origin | $\mathbf{v}=[v_1,v_2]$ from numeric columns |
| Length $\|\mathbf{v}\|$ | Size of the arrow | $\|\mathbf{v}\|=\sqrt{v_1^2+v_2^2}$ |
| Sum / difference | Move or compare arrows | $\mathbf{a}\pm\mathbf{b}$ component-wise |
| Scale | Stretch or shrink | $k\mathbf{v}=[kv_1,kv_2]$ |
| Distance | Straight-line gap (k-means uses this) | $\|\mathbf{a}-\mathbf{b}\|=\sqrt{(a_1-b_1)^2+(a_2-b_2)^2}$ |
| Dot product | Multiply matching parts, then add | $\mathbf{a}\cdot\mathbf{b}=a_1b_1+a_2b_2$ |
| Cosine similarity | Direction match in $[-1,1]$ | $\cos(\theta)=\dfrac{\mathbf{a}\cdot\mathbf{b}}{\|\mathbf{a}\|\|\mathbf{b}\|}$ |

---

## <font color='blue'>How: Walking Through the Reseller Feature Map</font>

```mermaid
flowchart LR
    A["Topic 1<br>Row vector"] --> B["Topic 2<br>Combine & scale"]
    B --> C["Topic 3<br>Distance"]
    C --> D["Topic 4<br>Cosine & embeddings"]
    D --> E["Closing<br>Fix the bundle"]
    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Row as a Vector</font> `28 min`

> <font color='purple'>**After you tuned hyperparameters on numeric arrays, what vector represents reseller **R001** in the $(\text{orders},\text{basket})$ plane, and how long is that arrow?**</font>

### <font color='green'>Example: load the sheet and build one vector</font>

> <font color='purple'>**How many rows are in the file, what are the two components for **R001**, and what is $\|\mathbf{v}\|$?**</font>

$$\boxed{\|\mathbf{v}\|=\sqrt{v_1^2+v_2^2}}$$

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **120** rows; $\mathbf{v}=[12,220]$; $\|\mathbf{v}\|\approx 220.327$.

```python
import pandas as pd
import numpy as np
df = pd.read_csv("data/meesho_reseller_engagement.csv")
r = df.loc[df["reseller_id"] == "R001"].iloc[0]
v = np.array([r["monthly_orders"], r["avg_basket_inr"]], dtype=float)
print(len(df), [int(x) for x in v], round(float(np.linalg.norm(v)), 4))
```

**Output**

```
120 [12, 220] 220.327
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 3** loads the invented engagement sheet beside the notebook.
- **Line 4** picks one reseller id.
- **Line 5** stacks two numeric columns into $\mathbf{v}\in\mathbb{R}^2$.
- **Line 6** prints sample-space size, components, and length.

> <font color='green'>**Result**</font> **R001** is the point $(12,220)$ with length about **220.33** — modest orders, mid basket.

<p align="center"><img src="images/01_orders_basket_scatter.png" alt="Scatter of monthly orders versus basket rupees for 120 resellers with R003 R004 R005 R006 highlighted" width="900"></p>

### <font color='green'>Extending it: length is not the same as any single column</font>

> <font color='purple'>**Could two resellers share the same orders count but sit at different lengths?**</font>

<p align="center"><img src="images/02_vector_lengths.png" alt="Bar chart of vector lengths for resellers R001 R002 R005 R006" width="900"></p>

> <font color='green'>**Result**</font> **R002** stretches farther than **R001** because **both** orders and basket grow; ranking on one column alone hides that joint size.

> <font color='#b45309'>**Common mistake**</font> Treating `monthly_orders` as the whole story — a vector keeps every numeric feature in the same list.

### <font color='purple'>Quiz 1</font>

**Question:** Reseller **R001** has $\mathbf{v}=[12,220]$. What is $\|\mathbf{v}\|$?

**Options:**
- A) $12+220$
- B) $\sqrt{12^2+220^2}$
- C) $|12-220|$
- D) $\sqrt{12\cdot 220}$

**Correct Answer:** B

**Explanation:**
- **A)** Wrong — adds components; length needs squares and a root.
- **B)** Correct — Euclidean norm from the Pythagorean rule.
- **C)** Wrong — uses absolute difference of components, not distance from the origin.
- **D)** Wrong — multiplies inside the root; length sums squared parts.

---

## <font color='blue'>Topic 2: Add, Subtract, and Scale</font> `30 min`

> <font color='purple'>**If **R001** and **R002** are two arrows from the origin, how do we merge or compare them with component-wise algebra?**</font>

### <font color='green'>Example: sum, difference, and scale on the same pair</font>

> <font color='purple'>**What are $\mathbf{v}_1+\mathbf{v}_2$, $\mathbf{v}_2-\mathbf{v}_1$, and $3\mathbf{v}_1$ for **R001** and **R002**?**</font>

$$\boxed{\mathbf{a}+\mathbf{b}=[a_1+b_1,a_2+b_2],\quad k\mathbf{a}=[ka_1,ka_2]}$$

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect sum $[187,1130]$, difference $[163,690]$, triple $[36,660]$.

```python
v1 = np.array([12.0, 220.0])
v2 = np.array([175.0, 910.0])
print([int(x) for x in v1 + v2])
print([int(x) for x in v2 - v1])
print([int(x) for x in 3 * v1])
```

**Output**

```
[187, 1130]
[163, 690]
[36, 660]
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1–2** freeze the two teaching vectors from the CSV.
- **Line 3** adds matching coordinates — like walking both displacements end-to-end.
- **Line 4** subtracts to see how **R002** sits relative to **R001**.
- **Line 5** scales every component by **3**.

> <font color='green'>**Result**</font> Addition stacks behaviour; subtraction highlights the gap **163** orders and **690** rupees apart; scaling changes length but keeps direction for positive $k$.

<p align="center"><img src="images/05_vector_sum_components.png" alt="Grouped bars showing orders and basket components for R001 R002 and their sum" width="900"></p>

### <font color='green'>Extending it: scaling stretches the arrow, not one column</font>

> <font color='purple'>**How does $3\mathbf{v}_1$ change length compared with $\mathbf{v}_1$?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Length should triple: $3\times 220.327 \approx 660.98$. Give learners 30 seconds to respond in chat.

```python
print(round(float(np.linalg.norm(3 * v1)), 4))
```

**Output**

```
660.9811
```

> <font color='green'>**Result**</font> Multiplying by **3** multiplies the length by **3** while pointing the same way — useful when you rescale features before clustering.

### <font color='purple'>Quiz 2</font>

**Question:** $\mathbf{a}=[4,1]$ and $\mathbf{b}=[2,5]$. What is $\mathbf{b}-\mathbf{a}$?

**Options:**
- A) $[6,6]$
- B) $[2,4]$
- C) $[-2,-4]$
- D) $[-2,4]$

**Correct Answer:** D

**Explanation:**
- **A)** Wrong — that would be $\mathbf{a}+\mathbf{b}$, not a difference.
- **B)** Wrong — subtracts the second components in the wrong order.
- **C)** Wrong — flips the sign on the second component.
- **D)** Correct — subtract each matching part: $2-4=-2$, $5-1=4$.

---

## <font color='blue'>Topic 3: Distance in the Plane</font> `32 min`

> <font color='purple'>**Which pairs of resellers are genuinely near each other when both orders and basket define the point?**</font>

### <font color='green'>Example: Euclidean distance between teaching pairs</font>

> <font color='purple'>**What are $\|\mathbf{v}_3-\mathbf{v}_4\|$, $\|\mathbf{v}_5-\mathbf{v}_6\|$, and $\|\mathbf{v}_5-\mathbf{v}_2\|$?**</font>

$$\boxed{d(\mathbf{a},\mathbf{b})=\|\mathbf{a}-\mathbf{b}\|=\sqrt{(a_1-b_1)^2+(a_2-b_2)^2}}$$

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **0.0**, about **807.41**, about **822.06** — identical twins, far-apart patterns, and the Divya mistake pair.

```python
def row_vec(rid):
    r = df.loc[df["reseller_id"] == rid].iloc[0]
    return np.array([r["monthly_orders"], r["avg_basket_inr"]], dtype=float)

v3, v4 = row_vec("R003"), row_vec("R004")
v5, v6, v2 = row_vec("R005"), row_vec("R006"), row_vec("R002")
print(round(float(np.linalg.norm(v3 - v4)), 4))
print(round(float(np.linalg.norm(v5 - v6)), 4))
print(round(float(np.linalg.norm(v5 - v2)), 4))
```

**Output**

```
0.0
807.4113
822.0608
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1–3** rebuild vectors straight from the sheet.
- **Line 5–7** measure straight-line gaps — the same idea k-means uses when it assigns centroids.

> <font color='green'>**Result**</font> **R003** and **R004** sit on top of each other; **R005** versus **R006** is hundreds of units apart even though both looked "active" on one slide; **R005** versus **R002** stays far (**822**) despite similar order counts.

<p align="center"><img src="images/03_pairwise_distances.png" alt="Bar chart of Euclidean distances for pairs R003-R004 R005-R006 R005-R002 R006-R001" width="900"></p>

### <font color='green'>Extending it: tie distance back to Divya's sort</font>

> <font color='purple'>**Why did sorting on `monthly_orders` hide the **R005** versus **R002** gap?**</font>

#### <font color='#c2410c'>Logic Explanation</font>

- **Orders alone** puts **R005** (**165**) beside **R002** (**175**) — only **10** apart on one axis.
- **Basket** pulls them apart: **88** versus **910** rupees, so the 2-D distance stays **822**.
- k-means will use this full distance, not whichever column looked largest in a pivot.

> <font color='green'>**Result**</font> One-column sorts are risky; distance on the full numeric row matches how clustering sees the map.

### <font color='purple'>Quiz 3</font>

**Question:** Points $\mathbf{a}=(1,2)$ and $\mathbf{b}=(1,2)$ in the plane. What is $\|\mathbf{a}-\mathbf{b}\|$?

**Options:**
- A) $0$
- B) $1$
- C) $2$
- D) $\sqrt{5}$

**Correct Answer:** A

**Explanation:**
- **A)** Correct — identical points have zero gap.
- **B)** Wrong — there is no unit step between equal coordinates.
- **C)** Wrong — mixes up distance with a coordinate value.
- **D)** Wrong — that would be the length of one vector from the origin, not the difference.

---

## <font color='blue'>Topic 4: Dot Product and Cosine</font> `20 min`

> <font color='purple'>**When baskets and orders pull in opposite directions, how can we score whether two vectors point the same way — the idea embeddings use later?**</font>

### <font color='green'>Example: dot product and cosine on reseller pairs</font>

> <font color='purple'>**What are $\mathbf{v}_5\cdot\mathbf{v}_6$ and $\cos(\mathbf{v}_5,\mathbf{v}_6)$, and how do **R006** versus **R001** compare?**</font>

$$\boxed{\cos(\theta)=\dfrac{\mathbf{a}\cdot\mathbf{b}}{\|\mathbf{a}\|\|\mathbf{b}\|}}$$

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Dot about **78760**; cosines about **0.479** (mixed directions), **0.999** (near parallel low-orders/high-basket), **1.0** for duplicates and scaled copies.

```python
def cosine(a, b):
    return float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b)))

v1 = row_vec("R001")
print(round(float(np.dot(v5, v6)), 1), round(cosine(v5, v6), 3))
print(round(cosine(v6, v1), 3), round(cosine(v3, v4), 3))
print(round(cosine(v1, 2 * v1), 3))
```

**Output**

```
78760.0 0.479
0.999 1.0
1.0
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1–2** define cosine from dot product and lengths.
- **Line 5** prints raw dot then cosine for **R005** and **R006** — big dot but mediocre direction match.
- **Line 6** shows **R006** and **R001** align (**0.999**) even though distance was large in Topic 3.
- **Line 7** shows duplicates and scaled vectors share cosine **1.0**.

> <font color='green'>**Result**</font> Cosine near **1** means "same direction"; near **0** means unrelated axes; **embedding** models treat direction match as semantic similarity.

<p align="center"><img src="images/04_cosine_similarity.png" alt="Bar chart of cosine similarity for pairs R003-R004 R006-R001 R005-R006 and R001 versus doubled R001" width="900"></p>

### <font color='green'>Extending it: same direction, different length</font>

> <font color='purple'>**Why does doubling **R001** keep cosine at **1.0** even though distance grew?**</font>

#### <font color='#c2410c'>Logic Explanation</font>

- Scaling by a positive constant changes length but not direction.
- Cosine divides by both lengths, cancelling the scale factor.
- Embedding search cares about angle — two paraphrases can have different word counts yet cosine near **1**.

> <font color='green'>**Result**</font> Directional similarity is separate from magnitude — exactly why mentors pair cosine with distance-based clustering.

### <font color='purple'>Quiz 4</font>

**Question:** Vectors $\mathbf{a}=(1,2)$ and $\mathbf{b}=(2,4)$. What is $\cos(\mathbf{a},\mathbf{b})$?

**Options:**
- A) $0$
- B) $0.5$
- C) $1$
- D) $2$

**Correct Answer:** C

**Explanation:**
- **A)** Wrong — they are not perpendicular; the dot product is not zero.
- **B)** Wrong — underestimates alignment; $\mathbf{b}$ is exactly $2\mathbf{a}$.
- **C)** Correct — $\mathbf{b}=2\mathbf{a}$, so the angle is zero and cosine is **1**.
- **D)** Wrong — cosine lives in $[-1,1]$, not raw dot lengths.

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

Divya's one-column sort made **R005** look like **R002**. The desk needed the full row as a vector, distances that match the map, and cosine to spot who truly points the same way.

> <font color='purple'>**1. What vector and length describe **R001**?**</font>

$\mathbf{v}=[12,220]$ with $\|\mathbf{v}\|\approx 220.33$.

> <font color='purple'>**2. What distances show the bundle mistake and the duplicate pair?**</font>

```python
print(round(float(np.linalg.norm(v5 - v2)), 2), round(float(np.linalg.norm(v3 - v4)), 2))
```

**Output**

```
822.06 0.0
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** reuses Topic 3: **R005** to **R002** stays far; **R003** to **R004** is a perfect overlap.

> <font color='purple'>**3. What cosine explains "same shopping style" versus "different axes"?**</font>

**R006** with **R001** scores **0.999** direction match; **R005** with **R006** is only **0.479** — so WhatsApp bundles should not rely on orders alone.

### <font color='green'>Outcome</font>

| Pair | Orders-only read | Full vector read |
|:--|:-:|:-|
| **R005** vs **R002** | "Both ~170 orders — bundle together" | Distance **822** — different baskets |
| **R006** vs **R001** | "8 vs 12 orders — ignore" | Cosine **0.999** — same direction (low orders, high basket) |
| **R003** vs **R004** | Duplicate sticky notes | Distance **0** — k-means centroids will merge them |

> <font color='green'>**Therefore,**</font> treat each numeric row as a vector, use distance for nearness in clustering, and use cosine when direction — the embedding idea — matters more than raw size.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: answer **no** — **R005** and **R002** show similar orders but stay far apart once basket enters the vector.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Represent a data row as a vector: a list of numbers with a direction and a length | Stack features such as $(\text{orders},\text{basket})$; length is $\sqrt{v_1^2+v_2^2}$ |
| Add, subtract, and scale vectors both as arrows and as numbers | Work component-wise; positive scaling stretches without turning |
| Measure the distance between two points, the idea k-means uses to group data | Euclidean $\|\mathbf{a}-\mathbf{b}\|$; identical rows give distance **0** |
| Calculate the dot product of two vectors and turn it into cosine similarity to judge how closely their directions match | Dot then divide by lengths; cosine in $[-1,1]$ |
| Explain why vectors that point the same way are treated as similar, the idea behind embeddings | Scaled copies keep cosine **1**; direction beats raw magnitude for similarity |
| **Practical value** | Fix lookalike bundles and preview why k-means on full numeric rows beats sorting one column |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.