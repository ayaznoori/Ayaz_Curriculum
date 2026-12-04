## <span style="color:#2F7DDE">Describing Data with Statistics</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Descriptive Statistics"]
  Q["<b>The Big Question</b><br/><i>Which one number describes a typical value, and how far do values stray from it?</i>"]
  CV["<b>Course use case</b><br/>Describe 120 Seller A delivery times: median 38.5 hours, mean 48.98 hours"]
  RL["<b>Real-world example</b><br/>A weekend cricketer's scorecard shows one 115 among scores between 24 and 36"]

  CUR ==> Q
  Q ==>|&nbsp;Used in the course&nbsp;| CV
  Q ==>|&nbsp;Seen in real life&nbsp;| RL

  classDef currSes fill:#ffe0b2,stroke:#ef6c00,color:#4e342e,stroke-width:3px
  classDef ask fill:#e3f2fd,stroke:#1565c0,color:#0d47a1,stroke-width:3px
  classDef val fill:#e8f5e9,stroke:#2e7d32,color:#1b5e20

  class CUR currSes
  class Q ask
  class CV,RL val

  linkStyle default stroke-width:3px
```

---

### <span style="color:#2F7DDE">What You'll Learn</span>

Have you ever wondered why a cricketer's average looks higher than most of his scores?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Identify**</span> the score that appears twice in Arjun's six innings.
- <span style="color:#D9660B">**Classify**</span> his scores as balanced, with a long tail to the right, or with a long tail to the left.
- <span style="color:#D9660B">**Interpret**</span> how far his 115 sits from his average, counted in typical distances, and what that says about his steadiness.
- <span style="color:#D9660B">**Calculate**</span> his average score and his middle score from the six innings.
- <span style="color:#D9660B">**Determine**</span> the gap between his best and worst innings, and his typical distance from the average.
- <span style="color:#D9660B">**Judge**</span> which number, average or middle score, tells his coach the truth about the 115.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Mean, median, mode; Mean or median; Range, variance, standard deviation; Reading standard deviation; Z-score; Skew and shape.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Arjun plays cricket every weekend. In six matches, he scored 24, 27, 27, 31, 36 and 115.

His scorecard says his average is 43.3. His coach shakes his head, because Arjun rarely scores that much.

One huge innings has pulled the average away from his usual scores.

A <span style="color:#D9660B">**mean**</span> means the total of all scores divided by how many scores there are.

In this course, you describe 120 Seller A delivery times the same way and decide which number to trust.

> <span style="color:#2F7DDE">**Think about it:**</span> If you could tell the coach only one number, which would you pick?

---

### <span style="color:#2F7DDE">The Cricket Scores Puzzle</span>

Each row is one of Arjun's six matches.

| Match | Runs |
|:-----:|:----:|
| 1 | 24 |
| 2 | 27 |
| 3 | 27 |
| 4 | 31 |
| 5 | 36 |
| 6 | 115 |

<span style="color:#D9660B">**What you want to happen:**</span>

- Find the one number that describes a usual innings.
- Measure how far his scores stray from that number.
- Spot whether the 115 is an ordinary day or a rare one.

Here is how it might start. You do not need to understand it yet.

```python
scores = [24, 27, 27, 31, 36, 115]
print(round(sum(scores) / len(scores), 1))
```

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - Would the average still be 43.3 without the 115?
> - How many typical distances away from his average does the 115 sit?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. Which score appears twice in the table?**
Hint: Scan the Runs column once and tick each repeat.

**2. Will the middle score land above or below the average?**
Hint: Picture what the 115 does to the total.

**3. What is the gap between his best and worst innings, and does it describe his usual scores?**
Hint: Subtract the lowest score from the highest, then count how many scores sit near the lowest.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**When one huge value appears, which number should you tell the coach?**</span>
>
> How would you describe Arjun's steadiness in one sentence?
