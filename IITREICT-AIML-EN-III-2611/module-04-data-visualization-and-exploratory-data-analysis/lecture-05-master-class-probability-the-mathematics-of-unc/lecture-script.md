# <font color='#1d4ed8'>Lecture Script: Master Class: Probability: The Mathematics of Uncertainty</font>

---

## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-:|:-:|:-:|
| 1 | Sample space and events | Define sample space, event, and probability as a ratio | 28 |
| 2 | OR and conditional from a table | Compute P(A or B) and P(A given B) from a small table or Venn diagram | 32 |
| 3 | Joint versus conditional in words | Explain in plain language why conditional probability is different from joint probability | 28 |
| 4 | Bayes and the screening numbers | Use Bayes' Theorem as a simple rule to update a probability with new evidence<br>Work through a test-result example (1% of people have a disease and the test is right 90% of the time for both sick and healthy people) to see why a positive result is far from 90% certain | 22 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 2 stays on the whiteboard table until OR and conditional fractions match the file; Topic 4 is the payoff for the rare-disease story.
> Keep Bayes arithmetic on one slide; learners only multiply three rates.

---

## <font color='blue'>Scenario</font>

| Before the mentor chat | After the two-way table |
|:--|:--|
| A **Practo-style** campus wellness desk emails " **90%** of positive rapid tests mean the student is sick" because the kit brochure quotes **90%** accuracy | **120** invented screening rows in `data/campus_wellness_screenings.csv` show how many students have fever, cough, a rare flag, and a positive rapid test |
| Partners panic and send three students home | The mentor answers with ratios, then updates belief after a positive test |

> <font color="red">**🎯 Instructor Note**</font> Practo is only the setting; do not claim it uses this data. **Google Colab** with `data/campus_wellness_screenings.csv` uploaded. Fixed run date **4 December 2026**.

---

## <font color='blue'>Problem Statement</font>

Volunteer Kiran watched last week's storytelling deck and said a bold line on chat: "Positive rapid test → **90%** chance of the rare campus condition." Parents forwarded the message. The next morning the desk pulled **`campus_wellness_screenings.csv`**, counted positives, and found most "+" rows were well students with a false alarm.

> <font color='purple'>**When a test flashes positive, what ratios define the sample space, how do OR and conditional counts differ from joint counts, and what chance of illness remains after Bayes' update when only 1% of people are sick?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "After a positive rapid test, is the student about **90%** likely to have the rare condition — **yes** or **no**?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

You already load sheets with **pandas** and read charts from the storytelling session. Today every probability is a **count ratio** on the same **120** screenings.

| Term | Plain meaning | Key formula |
|:--|:--|:--|
| Sample space $S$ | All outcomes we allow | $P(S)=1$ |
| Event $A$ | A subset of $S$ | $P(A)=\dfrac{\text{count}(A)}{\text{count}(S)}$ |
| Complement $A^c$ | "Not $A$" | $P(A^c)=1-P(A)$ |
| OR (union) | $A$ or $B$ or both | $P(A\cup B)=P(A)+P(B)-P(A\cap B)$ |
| AND (joint) | $A$ and $B$ together | $P(A\cap B)=\dfrac{\text{count}(A\cap B)}{n}$ |
| Conditional | Chance of $A$ **given** $B$ happened | $P(A|B)=\dfrac{P(A\cap B)}{P(B)}$ |
| Bayes update | Flip "test given sick" into "sick given test" | $P(D|+)=\dfrac{P(+|D)P(D)}{P(+)}$ |

---

## <font color='blue'>How: Walking Through the Wellness Desk</font>

```mermaid
flowchart LR
    A["Topic 1<br>Sample space"] --> B["Topic 2<br>OR & conditional"]
    B --> C["Topic 3<br>Joint vs conditional"]
    C --> D["Topic 4<br>Bayes & 1% story"]
    D --> E["Closing<br>Fair alert text"]
    style A fill:#dbeafe,stroke:#2563eb
    style B fill:#dcfce7,stroke:#16a34a
    style C fill:#fef3c7,stroke:#d97706
    style D fill:#ede9fe,stroke:#7c3aed
    style E fill:#fee2e2,stroke:#dc2626
```

---

## <font color='blue'>Topic 1: Sample Space and Events</font> `28 min`

> <font color='purple'>**After you charted delivery times with histograms, what is the sample space for one screening row, and how is an event just a fraction of those rows?**</font>

### <font color='green'>Example: load the screenings file</font>

> <font color='purple'>**How many rows are in the sample space, and how many show fever?**</font>

$$\boxed{P(A)=\dfrac{\text{count}(A)}{n}}$$

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **120** rows; **18** with `has_fever=1`, so $P(\text{fever})=18/120=0.15$.

```python
import pandas as pd
df = pd.read_csv("data/campus_wellness_screenings.csv")
n = len(df)
fever = int(df["has_fever"].sum())
print(n, fever, round(fever / n, 4))
```

**Output**

```
120 18 0.15
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** loads the invented wellness sheet you would upload beside the notebook.
- **Line 3** `n` is the sample-space size $|S|$.
- **Line 4** counts event $A$ = fever; the print line is $P(A)$.

> <font color='green'>**Result**</font> Sample space size **120**; event "fever" has probability $18/120 = 0.15$.

<p align="center"><img src="images/01_event_counts.png" alt="Bar chart of fever cough and neither symptom counts out of 120 screenings" width="900"></p>

### <font color='green'>Extending it: complement of fever</font>

> <font color='purple'>**If 18 rows have fever, what is P(no fever)?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Use $1-0.15$ or count **102** well-temperature rows; give learners 30 seconds to respond in chat.

```python
no_fever = n - fever
print(no_fever, round(no_fever / n, 4))
```

**Output**

```
102 0.85
```

> <font color='green'>**Result**</font> $P(\text{no fever}) = 102/120 = 0.85$, matching $1 - 0.15$.

> <font color='#b45309'>**Common mistake**</font> Calling $18/120$ the chance of "*not* fever" — complement uses the other **102** rows.

### <font color='purple'>Quiz 1</font>

**Question:** A fair list has **120** equal rows. **18** rows show fever. What is $P(\text{fever})$?

**Options:**
- A) $18/102$
- B) $18/120$
- C) $102/120$
- D) $18/18$

**Correct Answer:** B

**Explanation:**
- **A)** Wrong — divides by the complement count, not the whole sample space.
- **B)** Correct — probability is favourable count over total outcomes.
- **C)** Wrong — that fraction is $P(\text{no fever})$.
- **D)** Wrong — uses only the fever rows as the denominator.

---

## <font color='blue'>Topic 2: OR and Conditional from a Table</font> `32 min`

> <font color='purple'>**Fever and cough can overlap on the same student — how do we count "fever or cough" and "cough given fever"?**</font>

### <font color='green'>Example: P(fever or cough)</font>

> <font color='purple'>**How many students have fever, cough, or both, and what is the union probability?**</font>

$$\boxed{P(A\cup B)=P(A)+P(B)-P(A\cap B)}$$

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **18** fever, **18** cough, **6** both, union **30**, so $P(\cup)=30/120=0.25$.

```python
cough = int(df["has_cough"].sum())
both = int((df["has_fever"] & df["has_cough"]).sum())
union = fever + cough - both
print(union, round(union / n, 4))
```

**Output**

```
30 0.25
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** counts event $B$ = cough.
- **Line 2** counts the overlap $A\cap B$.
- **Line 3** adds $A$ and $B$ then subtracts the overlap once.

> <font color='green'>**Result**</font> **30** students have fever or cough; $P(A\cup B)=30/120=0.25$.

<p align="center"><img src="images/02_or_union_counts.png" alt="Bar chart fever only cough only both and union counts 12 12 6 30" width="900"></p>

### <font color='green'>Extending it: conditional cough given fever</font>

> <font color='purple'>**Among students with fever only, what share also cough?**</font>

$$\boxed{P(B|A)=\dfrac{P(A\cap B)}{P(A)}=\dfrac{\text{count}(A\cap B)}{\text{count}(A)}}$$

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect $6/18 \approx 0.3333$; numerator is **both**, denominator is **fever** rows only.

```python
print(both, fever, round(both / fever, 4))
```

**Output**

```
6 18 0.3333
```

> <font color='green'>**Result**</font> $P(\text{cough}|\text{fever}) = 6/18 \approx 0.3333$ — we shrink the sample space to fever rows before forming the ratio.

### <font color='green'>Extending it: two-way table for the rapid test</font>

> <font color='purple'>**What is P(rare condition given positive test) from the desk table?**</font>

| | Test + | Test − | Row total |
|:--|:-:|:-:|:-:|
| Rare condition | 1 | 0 | 1 |
| No condition | 12 | 107 | 119 |
| Column total | 13 | 107 | 120 |

> <font color="red">**🎯 Instructor Note**</font> Draw the table before the code cell. Stress that the denominator for $P(\text{sick}|+)$ is the **+** column total **13**, not **120**.

```python
pos = int(df["rapid_test_positive"].sum())
pos_sick = int(
    ((df["has_rare_condition"] == 1) & (df["rapid_test_positive"] == 1)).sum()
)
print(pos, round(pos_sick / pos, 4))
```

**Output**

```
13 0.0769
```

> <font color='green'>**Result**</font> $P(\text{sick}|+) = 1/13 \approx 0.0769$, far below the brochure's **90%** headline accuracy.

### <font color='purple'>Quiz 2</font>

**Question:** Using the table above, which fraction is $P(\text{positive}|\text{rare condition})$?

**Options:**
- A) $1/120$
- B) $1/13$
- C) $12/119$
- D) $1/1$

**Correct Answer:** D

**Explanation:**
- **A)** Wrong — that would be the joint probability $P(\text{sick and +})$.
- **B)** Wrong — that is $P(\text{sick}|+)$, not $P(+|\text{sick})$.
- **C)** Wrong — that is the false-positive rate among well students ($12/119$), not sensitivity.
- **D)** Correct — the only rare row tests positive, so $1/1$.

---

## <font color='blue'>Topic 3: Joint versus Conditional in Plain Words</font> `28 min`

> <font color='purple'>**Why is "sick and positive" a different question from "sick given positive"?**</font>

### <font color='green'>Example: compare the two fractions</font>

> <font color='purple'>**What are the joint and conditional probabilities for sick and positive on the campus file?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Joint uses $n=120$; conditional uses the **13** positive rows as the new sample space.

```python
joint = pos_sick
print(joint, round(joint / n, 4), round(pos_sick / pos, 4))
```

**Output**

```
1 0.0083 0.0769
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** `joint` is the count in $A\cap B$ (sick **and** +).
- **Line 2** first ratio is joint probability; second is conditional $P(\text{sick}|+)$.

> <font color='green'>**Result**</font> Joint $1/120 \approx 0.0083$ asks "pick a random screening"; conditional $1/13 \approx 0.0769$ asks "we already know the test was +".

<p align="center"><img src="images/03_joint_test_counts.png" alt="Bar chart joint counts sick and positive 1 sick and negative 0 well and positive 12 well and negative 107" width="900"></p>

### <font color='green'>Extending it: say it without symbols</font>

> <font color='purple'>**How would you warn a parent in one sentence?**</font>

#### <font color='#c2410c'>Logic Explanation</font>

- **Joint** counts the whole campus sheet: "Out of everyone tested, about **0.8%** were sick and positive."
- **Conditional** counts only the alarmed group: "Among the **13** students who tested positive, about **7.7%** actually had the rare flag."
- The test is still useful — it **narrows** risk from $1/120$ to $1/13$ — but a "+" is **not** a **90%** sickness ticket because most positives come from the **119** well students.

> <font color="red">**🎯 Instructor Note**</font> Give learners 30 seconds to respond in chat with their own plain sentence, then show the bullets.

### <font color='purple'>Quiz 3</font>

**Question:** Which sentence describes a **conditional** probability?

**Options:**
- A) "Among positive tests, **1** of **13** had the rare condition."
- B) "**1** screening out of **120** was sick and positive."
- C) "**12** well students tested positive."
- D) "**18** students had fever."

**Correct Answer:** A

**Explanation:**
- **A)** Correct — the group is already filtered to positive tests.
- **B)** Wrong — that is a joint probability over the full sample space.
- **C)** Wrong — a raw count, not conditioned on another event.
- **D)** Wrong — describes fever event size, not a conditional test statement.

---

## <font color='blue'>Topic 4: Bayes and the Screening Numbers</font> `22 min`

> <font color='purple'>**When only 1% of people have a disease and the test is 90% accurate for sick and healthy groups, what is P(sick | positive)?**</font>

### <font color='green'>Example: textbook rates with Bayes</font>

> <font color='purple'>**Apply the update rule with $P(D)=0.01$, $P(+|D)=0.9$, and $P(+|\text{not }D)=0.1$.**</font>

$$\boxed{P(D|+)=\dfrac{P(+|D)\,P(D)}{P(+|D)\,P(D)+P(+|\text{not }D)\,P(\text{not }D)}}$$

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect about **8.33%**, not **90%**. Common wrong guess: learners echo test accuracy.

```python
p_d, p_pos_d, p_pos_nd = 0.01, 0.9, 0.1
top = p_d * p_pos_d
bot = top + (1 - p_d) * p_pos_nd
print(round(top / bot, 4))
```

**Output**

```
0.0833
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** sets prior $P(D)$ and the two test error rates from the LO story.
- **Line 2** `top` is $P(+|D)P(D)$.
- **Line 3** `bot` adds false positives from the healthy **99%**.

> <font color='green'>**Result**</font> $P(D|+) \approx 0.0833$ (**8.33%**): a positive test raises belief, but certainty is nowhere near **90%**.

<p align="center"><img src="images/04_bayes_posterior_bar.png" alt="Bar chart before test 1 percent sick versus after positive 8.33 percent" width="900"></p>

### <font color='green'>Extending it: tie the story to the campus file</font>

> <font color='purple'>**Does the file's positive row count show the same surprise?**</font>

<p align="center"><img src="images/05_positive_means_compare.png" alt="Bar chart naive 90 percent test accuracy versus actual 7.7 percent sick given positive" width="900"></p>

> <font color='green'>**Result**</font> The invented sheet gives $P(\text{sick}|+) \approx 7.7\%$ because **12** of **13** positives are false alarms — same lesson as the **1%** arithmetic, with real counts you can `groupby` next week on the Blinkit SLA project.

### <font color='purple'>Quiz 4</font>

**Question:** Rare disease rate **1%**; test positive **90%** of sick people and **10%** of healthy people. After a **+** result, $P(\text{sick}|+)$ is closest to:

**Options:**
- A) $90\%$
- B) $50\%$
- C) $8\%$
- D) $1\%$

**Correct Answer:** C

**Explanation:**
- **A)** Wrong — confuses $P(+|\text{sick})$ with $P(\text{sick}|+)$.
- **B)** Wrong — would ignore how rare the disease is.
- **C)** Correct — Bayes gives about **8.33%**, matching the computed cell.
- **D)** Wrong — that was the **before-test** prior, not after seeing "+".

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

Kiran's chat line treated test accuracy as the answer. The desk needed sample-space counts, an OR row for symptoms, a joint versus conditional sentence, and Bayes to calm parents.

> <font color='purple'>**1. What is the sample-space size and $P(\text{fever})$ on the file?**</font>

$|S|=120$ and $P(\text{fever})=18/120=0.15$.

> <font color='purple'>**2. What are $P(\text{fever}\cup\text{cough})$ and $P(\text{sick}|+)$?**</font>

```python
print(round(union / n, 4), round(pos_sick / pos, 4))
```

**Output**

```
0.25 0.0769
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** reuses Topic 2 counts: union **0.25**, conditional sick-given-positive **0.0769**.

### <font color='green'>Outcome</font>

| Story | Chance student is sick after "+" | Plain read |
|:--|:-:|:-|
| Brochure guess ("accuracy = **90%**") | **90%** | Treats the test like a verdict |
| **1%** population Bayes math | **8.33%** | Rare illness stays rare even after "+" |
| Campus file counts | **7.7%** ($1/13$) | Most "+" rows are well students |

> <font color='green'>**Therefore,**</font> a positive rapid test **raises** concern but does **not** mean a **90%** chance of illness; mentors should quote **conditional** or Bayes-updated rates, not the kit's accuracy alone.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: answer **no** — positives are mostly false alarms here and in the **1%** story.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Define sample space, event, and probability as a ratio | $|S|=120$; $P(A)=\text{count}(A)/n$ |
| Compute P(A or B) and P(A given B) from a small table or Venn diagram | Union subtracts overlap; conditional divides by the given column |
| Explain in plain language why conditional probability is different from joint probability | Joint uses everyone; conditional uses only the rows that match the "given" clue |
| Use Bayes' Theorem as a simple rule to update a probability with new evidence | Multiply prior by likelihood, then divide by total "+" rate |
| Work through a test-result example (1% of people have a disease and the test is right 90% of the time for both sick and healthy people) to see why a positive result is far from 90% certain | $P(\text{sick}|+)\approx 8\%$, not $90\%$ |
| **Practical value** | Write alert copy and parent FAQs with updated odds before the Blinkit SLA diagnostic project next session |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.