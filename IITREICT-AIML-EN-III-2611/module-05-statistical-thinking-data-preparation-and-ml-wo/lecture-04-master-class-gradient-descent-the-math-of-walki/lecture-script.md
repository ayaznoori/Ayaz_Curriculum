# <font color='#1d4ed8'>Lecture Script: Master Class: Gradient Descent: The Math of Walking Downhill</font>

---

## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-:|:-:|:-:|
| 1 | Read the error curve | Explain what the lowest point of a curve represents and why the slope is zero there | 28 |
| 2 | Sign of the slope and one step | Explain how the gradient points in the direction of steepest increase<br>Use the gradient to decide which way to move: step opposite to it to reduce error | 32 |
| 3 | Repeat the step | Describe how gradient descent takes small steps towards the minimum | 30 |
| 4 | Size of each step | Explain why a learning rate that is too large or too small causes problems | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 1 on the **U-shaped** $L(w)$ picture; Topic 3 lives on the six-step weight path; Topic 4 contrasts three learning rates on one chart.
> Keep every symbol on the **one-weight** extra-ETA model so no sklearn solver steals the story.

---

## <font color='blue'>Scenario</font>

**Single escalation:** An **Ola-style** campus shuttle desk tries to tune one number — extra minutes per kilometre — from **120** invented trips in `data/cab_eta_extra_minutes.csv`. Route lead Nisha must explain why a too-large **learning rate** made weights jump and ETAs look absurd after automated tuning.

> <font color="red">**🎯 Instructor Note**</font> Ola is only the setting; trips are invented for teaching. **Google Colab** with `data/cab_eta_extra_minutes.csv` uploaded. Fixed run date **4 December 2026**.

---

## <font color='blue'>Problem Statement</font>

After feature engineering kept new columns on the **training split only**, intern Arun still hand-picked **w = 3.8** minutes per km because it looked “close enough.” He pressed **update** with learning rate **0.2** each night. Weights oscillated, errors spiked, and riders saw ETAs **longer than the drive itself**.

> <font color='purple'>**On a one-weight error curve built from 120 campus trips, where is the minimum, which way does the gradient point, how do small opposite steps find that minimum, and what breaks when the learning rate is wrong?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "To **reduce** error, should you step **along** the gradient or **opposite** to it?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

You already load sheets with **pandas** and split data before training. Today the **loss** is mean squared error for one weight $w$ on distance; **gradient descent** is just repeated downhill walking on that curve.

| Term | Plain meaning | Key formula |
|:--|:--|:--|
| Weight $w$ | Minutes added per km | Prediction $\hat{y}_i = w\,x_i$ |
| Error $L(w)$ | Average squared gap | $L(w)=\dfrac{1}{n}\sum_{i=1}^{n}(w x_i - y_i)^2$ |
| Gradient $\dfrac{dL}{dw}$ | Slope of $L$ at $w$ | $\dfrac{dL}{dw}=\dfrac{2}{n}\sum_{i=1}^{n} x_i(w x_i - y_i)$ |
| Update rule | One downhill step | $w_{\text{new}} = w - \alpha\,\dfrac{dL}{dw}$ |
| Learning rate $\alpha$ | Step size | Too big overshoots; too small crawls |

---

## <font color='blue'>How: Walking Through the Shuttle ETA Desk</font>

```mermaid
flowchart LR
    A["Topic 1<br>Error minimum"] --> B["Topic 2<br>Gradient sign"]
    B --> C["Topic 3<br>Many steps"]
    C --> D["Topic 4<br>Learning rate"]
    D --> E["Closing<br>Safe tuning"]
    style A fill:#dbeafe,stroke:#2563eb
    style B fill:#dcfce7,stroke:#16a34a
    style C fill:#fef3c7,stroke:#d97706
    style D fill:#ede9fe,stroke:#7c3aed
    style E fill:#fee2e2,stroke:#dc2626
```

---

## <font color='blue'>Topic 1: Read the Error Curve</font> `28 min`

> <font color='purple'>**After you judged engineered features on the training split, what does the lowest point on $L(w)$ mean for extra minutes per km, and why is the slope zero there?**</font>

### <font color='green'>Example: load trips and scan $L(w)$ on a grid</font>

> <font color='purple'>**How many trips are in the file, and which trial weight on the grid has the smallest average squared error?**</font>

$$\boxed{L(w)=\dfrac{1}{n}\sum_{i=1}^{n}(w x_i - y_i)^2}$$

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **120** rows; the loss list bottoms out at **w = 2.5** on the coarse grid with $L(2.5)\approx 1.3994$.

```python
import pandas as pd
import numpy as np
df = pd.read_csv("data/cab_eta_extra_minutes.csv")
n = len(df)
x = df["distance_km"].to_numpy(dtype=float)
y = df["extra_eta_min"].to_numpy(dtype=float)
grid = [1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0]
losses = [round(float(np.mean((w * x - y) ** 2)), 4) for w in grid]
print(n, losses.index(min(losses)), grid[losses.index(min(losses))])
```

**Output**

```
120 3 2.5
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1–4** load **120** invented trips and pull distance $x_i$ and extra minutes $y_i$.
- **Line 5** lists trial weights $w$ (minutes per km).
- **Line 6** evaluates $L(w)$ at each trial; the print line reports the index and weight with smallest loss.

> <font color='green'>**Result**</font> The sample space has **120** trips; the lowest grid point is **w = 2.5** with $L(2.5)=1.3994$ on the printed list.

<p align="center"><img src="images/01_loss_curve.png" alt="Line plot of mean squared error L(w) versus weight w with minimum near 2.5" width="900"></p>

### <font color='green'>Extending it: slope at the best-fit weight</font>

> <font color='purple'>**At the closed-form minimum weight $w^*$, is the gradient exactly zero?**</font>

$$\boxed{\dfrac{dL}{dw}=\dfrac{2}{n}\sum_{i=1}^{n} x_i(w x_i - y_i)}$$

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect gradient **0.0** and $L(w^*)\approx 1.3526$; this is the flat bottom, not Arun's **3.8**.

```python
w_star = (x * y).sum() / (x * x).sum()
err = w_star * x - y
grad = 2 * np.mean(x * err)
print(round(float(w_star), 4), round(float(grad), 4), round(float(np.mean(err ** 2)), 4))
```

**Output**

```
2.5296 0.0 1.3526
```

> <font color='green'>**Result**</font> At $w^*=2.5296$, the gradient is **0.0** and $L(w^*)=1.3526$ — the lowest point of this curve.

> <font color='#b45309'>**Common mistake**</font> Treating a **high** weight like **3.8** as “close” because predictions sometimes look fine on one trip — the **average** squared error still sits far up the bowl.

<p align="center"><img src="images/06_scatter_fit.png" alt="Scatter of 120 trips with best-fit line w equals 2.53 and high start line w equals 3.8" width="900"></p>

### <font color='purple'>Quiz 1</font>

**Question:** On a smooth error curve $L(w)$, what is true at the **minimum**?

**Options:**
- A) The slope is largest there
- B) The slope is zero there
- C) The gradient points uphill fastest there
- D) $L(w)$ is undefined there

**Correct Answer:** B

**Explanation:**
- **A)** Wrong — the steepest slope happens on the **sides** of the bowl, not the bottom.
- **B)** Correct — a flat bottom has zero slope / zero gradient.
- **C)** Wrong — that describes a **steep** point, not the minimum.
- **D)** Wrong — the minimum is a ordinary point on the curve.

---

## <font color='blue'>Topic 2: Sign of the Slope and One Step</font> `32 min`

> <font color='purple'>**Arun's weight is **3.8** — is the gradient positive or negative, and which direction along the number line **reduces** $L(w)$?**</font>

### <font color='green'>Example: gradient at $w=3.8$</font>

> <font color='purple'>**What are $L(3.8)$ and $\dfrac{dL}{dw}$ at that weight?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect loss **87.5636** and gradient **+135.7239** — positive slope on the right side of the bowl.

```python
w = 3.8
err = w * x - y
loss = float(np.mean(err ** 2))
grad = float(2 * np.mean(x * err))
print(round(loss, 4), round(grad, 4))
```

**Output**

```
87.5636 135.7239
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** sets Arun's starting weight on the **right** side of the minimum.
- **Lines 2–4** plug into the boxed formulas for $L(w)$ and $\dfrac{dL}{dw}$.

> <font color='green'>**Result**</font> $L(3.8)=87.5636$ and $\dfrac{dL}{dw}=+135.7239$; the curve still slopes **up** if you increase $w$ further.

<p align="center"><img src="images/02_gradient_sign.png" alt="Bar chart gradient at w equals 2.5 near zero and at w equals 3.8 large positive" width="900"></p>

### <font color='green'>Extending it: one opposite step</font>

> <font color='purple'>**With learning rate $\alpha=0.01$, what is $w_{\text{new}}$ after one downhill step?**</font>

$$\boxed{w_{\text{new}} = w - \alpha\,\dfrac{dL}{dw}}$$

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Gradient points **uphill**, so subtract it: $3.8 - 0.01\times 135.7239 \approx 2.4428$. Give learners 30 seconds to respond in chat with **up** or **down** before you reveal the sign.

```python
alpha = 0.01
w_new = w - alpha * grad
print(round(w_new, 4))
```

**Output**

```
2.4428
```

> <font color='green'>**Result**</font> One opposite step lands at **2.4428**, left of **3.8** toward the bowl's bottom.

### <font color='purple'>Quiz 2</font>

**Question:** At current weight $w$, suppose $\dfrac{dL}{dw}>0$. To **lower** $L(w)$, you should move $w$ …

**Options:**
- A) to the right (increase $w$)
- B) stay still
- C) flip the sign of $y$
- D) to the left (decrease $w$)

**Correct Answer:** D

**Explanation:**
- **A)** Wrong — that follows the gradient and **increases** loss.
- **B)** Wrong — a positive slope means loss drops as $w$ **decreases** here.
- **C)** Wrong — targets are fixed; we tune $w$, not labels.
- **D)** Correct — step **opposite** to a positive gradient.

---

## <font color='blue'>Topic 3: Repeat the Step</font> `30 min`

> <font color='purple'>**If the desk repeats the same small opposite step, how does the weight path approach $w^*$ and how does $L(w)$ fall?**</font>

### <font color='green'>Example: six gradient-descent updates</font>

> <font color='purple'>**Starting from **3.8** with $\alpha=0.01$, what weights appear over six steps?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect the path **3.8 → 2.4428 → 2.5355 → 2.5292 → 2.5296** then flat; final $L\approx 1.3526$.

```python
w = 3.8
alpha = 0.01
path = [round(w, 4)]
for _ in range(6):
    err = w * x - y
    grad = 2 * np.mean(x * err)
    w = w - alpha * grad
    path.append(round(w, 4))
print(path[-1], round(float(np.mean((w * x - y) ** 2)), 4))
```

**Output**

```
2.5296 1.3526
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1–3** store the starting weight.
- **Lines 4–8** recompute the gradient at the **current** $w$ and apply the update rule each loop.
- **Line 9** prints the final weight and its loss.

> <font color='green'>**Result**</font> After six steps the weight settles at **2.5296** with $L(w)=1.3526$, matching Topic 1's bottom.

<p align="center"><img src="images/03_weight_path.png" alt="Line plot of weight w over six gradient descent steps converging to 2.53" width="900"></p>

### <font color='green'>Extending it: error along the same path</font>

> <font color='purple'>**Does $L(w)$ drop on every step until it levels at the bottom?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> The first step drops loss from **87.56** to about **1.45**; later steps fine-tune near **1.3526**.

```python
w = 3.8
alpha = 0.01
losses = []
for _ in range(7):
    losses.append(round(float(np.mean((w * x - y) ** 2)), 4))
    grad = 2 * np.mean(x * (w * x - y))
    w = w - alpha * grad
print(losses[0], losses[-1])
```

**Output**

```
87.5636 1.3526
```

> <font color='green'>**Result**</font> Loss falls from **87.5636** to **1.3526** across the walk — downhill in error, not just in weight.

<p align="center"><img src="images/05_loss_vs_step.png" alt="Line plot of L(w) decreasing over six gradient descent steps" width="900"></p>

### <font color='purple'>Quiz 3</font>

**Question:** Gradient descent on one weight means …

**Options:**
- A) repeat: compute gradient, then step opposite to it with small $\alpha$
- B) pick a random new $w$ each time
- C) always increase $w$ until loss is zero
- D) freeze $w$ after the first gradient

**Correct Answer:** A

**Explanation:**
- **A)** Correct — many small opposite steps chase the minimum.
- **B)** Wrong — updates follow the slope, not dice rolls.
- **C)** Wrong — direction depends on the gradient sign.
- **D)** Wrong — one step rarely hits the exact bottom.

---

## <font color='blue'>Topic 4: Size of Each Step</font> `20 min`

> <font color='purple'>**Why did Arun's large learning rate blow up weights while a tiny rate barely moved after ten nights?**</font>

### <font color='green'>Example: three learning rates after ten steps</font>

> <font color='purple'>**From **w=3.8**, where does each $\alpha$ land after **10** updates?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **0.003 → 2.5563** (slow), **0.01 → 2.5296** (good), **0.05 → 3024572.0045** (explodes).

```python
starts = []
for alpha in (0.003, 0.01, 0.05):
    w = 3.8
    for _ in range(10):
        grad = 2 * np.mean(x * (w * x - y))
        w = w - alpha * grad
    starts.append(round(float(w), 4))
print(starts)
```

**Output**

```
[2.5563, 2.5296, 3024572.0045]
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** prepares a list for final weights.
- **Lines 2–6** run the same gradient-descent loop with three learning rates.
- **Line 7** prints the ending $w$ for each rate.

> <font color='green'>**Result**</font> Only **$\alpha=0.01$** lands on **2.5296**; **0.003** is still short after ten steps; **0.05** overshoots to nonsense.

<p align="center"><img src="images/04_learning_rate_paths.png" alt="Three weight paths for learning rates 0.003 0.01 and 0.05 over ten steps" width="900"></p>

### <font color='green'>Extending it: plain-language warnings</font>

> <font color='purple'>**How would you explain the two failure modes to Nisha without more code?**</font>

#### <font color='#c2410c'>Logic Explanation</font>

- **Too small $\alpha$** — each step moves only a sliver; error creeps down but nightly jobs need many more passes (**0.003** still at **2.5563** after ten steps).
- **Too large $\alpha$** — each step jumps past the bottom; the next gradient points the wrong way and weights spiral (**0.05** ends at **3024572.0045**).
- **Just right** — opposite steps land near $w^*$ without oscillating (**0.01** → **2.5296**).

### <font color='purple'>Quiz 4</font>

**Question:** If learning rate $\alpha$ is **much too large**, gradient descent often …

**Options:**
- A) converges in one step every time
- B) keeps the weight at exactly $w^*$
- C) overshoots and weights diverge
- D) sets the gradient to zero manually

**Correct Answer:** C

**Explanation:**
- **A)** Wrong — one huge step rarely nails the flat bottom.
- **B)** Wrong — overshoot prevents settling at $w^*$.
- **C)** Correct — big steps bounce past the minimum and explode.
- **D)** Wrong — the gradient is computed from data each step.

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

Arun chased a hand-picked weight and a reckless learning rate. Nisha needed the bowl picture: a bottom at $w^*$, gradient sign telling direction, repeated opposite steps, and a sane $\alpha$.

> <font color='purple'>**1. Where is the minimum on the trip file, and what is the gradient there?**</font>

$w^*=2.5296$ minutes per km with $\dfrac{dL}{dw}=0$ and $L(w^*)=1.3526$.

> <font color='purple'>**2. What opposite step fixes **w=3.8** in one update at $\alpha=0.01$?**</font>

$w_{\text{new}}=3.8-0.01\times 135.7239=2.4428$ toward the bottom.

### <font color='green'>Outcome</font>

| Choice | End weight after 10 steps | Plain read |
|:--|:-:|:-|
| Arun's habit **w=3.8** fixed | **3.8** (no walk) | Stays high on the error curve |
| **$\alpha=0.01$** descent | **2.5296** | Reaches the bowl bottom |
| **$\alpha=0.05$** | **3024572.0045** | Overshoot; ETAs break |

> <font color='green'>**Therefore,**</font> to reduce error you step **opposite** to the gradient with a **small** learning rate — not along the slope and not with giant jumps.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: answer **opposite** to the gradient.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Explain what the lowest point of a curve represents and why the slope is zero there | $w^*=2.5296$ minimises $L(w)$; gradient **0** at the flat bottom |
| Explain how the gradient points in the direction of steepest increase | At **3.8**, $\dfrac{dL}{dw}=+135.7239$ points uphill |
| Use the gradient to decide which way to move: step opposite to it to reduce error | Subtract $\alpha\,\dfrac{dL}{dw}$; one step lands at **2.4428** |
| Describe how gradient descent takes small steps towards the minimum | Six updates settle at **2.5296** with $L=1.3526$ |
| Explain why a learning rate that is too large or too small causes problems | **0.003** crawls; **0.05** diverges; **0.01** works on this file |
| **Practical value** | Set campus ETA tuning to log $w$, $\dfrac{dL}{dw}$, and $\alpha$ before the **feature scaling** session so curves do not fight unequal units |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.