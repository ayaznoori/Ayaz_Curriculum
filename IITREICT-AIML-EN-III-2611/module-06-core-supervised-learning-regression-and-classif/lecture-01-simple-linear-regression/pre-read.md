## <span style="color:#2F7DDE">Simple Linear Regression</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Simple Linear Regression"]
  Q["<b>The Big Question</b><br/><i>How can one straight line turn trip distance into a fair extra-wait guess?</i>"]
  CV["<b>Course use case</b><br/>Fit an <b>Ola-style</b> campus shuttle line on <b>72</b> train trips from <b>distance_km</b> to <b>extra_eta_min</b>, then score held-out rides"]
  RL["<b>Real-world example</b><br/>A metro feeder van posts “about 12 minutes” on the college notice board because longer routes usually wait longer at the gate"]

  CUR ==> Q
  Q ==>|&nbsp;Used in the course&nbsp;| CV
  Q ==>|&nbsp;Seen in real life&nbsp;| RL

  classDef currSes fill:#ef6c00,stroke:#e65100,color:#ffffff,stroke-width:3px
  classDef ask fill:#1565c0,stroke:#0d47a1,color:#ffffff,stroke-width:3px
  classDef val fill:#2e7d32,stroke:#1b5e20,color:#ffffff

  class CUR currSes
  class Q ask
  class CV,RL val

  linkStyle default stroke-width:3px
```

---

### <span style="color:#2F7DDE">What You'll Learn</span>

Have you ever opened a cab app and watched the “extra wait” number jump when the map stretches one more kilometre, yet no one on the desk can say which rule produced it?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Describe**</span> how one straight line links a single input like trip distance to a minutes target on **120** invented shuttle rows.
- <span style="color:#D9660B">**Train**</span> a simple line with **scikit-learn** on train trips only.
- <span style="color:#D9660B">**Translate**</span> slope and intercept into “minutes per km” and “base minutes” that route lead Nisha can defend.
- <span style="color:#D9660B">**Score**</span> fresh distances on the test slice and read how far predictions miss reality.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Linear Regression, Slope, Intercept, Prediction.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Route lead Nisha already walked weights downhill in the gradient master class, yet riders still see flat **3.8** minutes per km with no base minutes and no held-out check. Ops wants a single line they can quote before the evening rush: distance in, extra wait out, errors measured on trips that never trained the model.

A <span style="color:#D9660B">**simple linear regression**</span> means you predict a number by adding a starting value and a slope times one input—here, kilometres to extra ETA minutes.

You split train and test in module 5, scaled on train only, and logged a full prep workshop; today the same split discipline meets `LinearRegression`.

> <span style="color:#2F7DDE">**Think about it:**</span> If every trip gets the same hand-tuned rate, which distance ranges will look unfair on the app?

---

### <span style="color:#2F7DDE">Shuttle ETA Puzzle</span>

Three invented campus trips from `cab_eta_extra_minutes.csv` (the full sheet has **120** rows).

| trip_id | distance_km | extra_eta_min |
|:-------:|:-----------:|:-------------:|
| OL0009 | 0.50 | 1.85 |
| OL0044 | 6.20 | 27.10 |
| OL0104 | 12.00 | 30.45 |

<span style="color:#D9660B">**What you want to happen:**</span>

- Riders see extra minutes that rise smoothly with distance, not a sticky **3.8** rule from a bad starting weight.
- Nisha fits the line on **72** morning trips and checks **48** afternoon trips she never trained on.
- Support can say how many minutes each extra kilometre adds and what base minutes the line includes.

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - Will a straight line fit all three sample trips equally well?
> - Should Nisha use all **120** rows when the learning algorithm runs, or only train rows?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. If distance doubles, what should happen to a sensible extra-wait guess?**
Hint: Think about traffic and gate queues on longer hops.

**2. What does a slope of about **2.5** mean in plain minutes-per-km language?**
Hint: Compare it to Nisha’s old **3.8** hand weight.

**3. Why keep **48** test trips sealed until after the line is fit?**
Hint: Recall the validation lecture’s overfitting story.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**When distance is the only input, how do slope, intercept, and test errors tell Nisha whether riders can trust tomorrow’s ETAs?**</span>

Bring your train-versus-all-rows guess from the puzzle. The session answers it with numbers from Colab.