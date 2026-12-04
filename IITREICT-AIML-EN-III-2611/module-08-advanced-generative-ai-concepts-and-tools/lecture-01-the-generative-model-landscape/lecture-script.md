# <font color='#1d4ed8'>Lecture Script: The Generative Model Landscape</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Generative vs predictive routes | Explain what generative models are and how they differ from predictive ML | 28 |
| 2 | Foundation model map | Compare foundation models such as GPT, Gemini, and Llama: text, image, and multimodal, open and closed | 30 |
| 3 | Next-word intuition | Describe at a high level how a large language model produces text | 32 |
| 4 | Analyst guardrails | Recognise what LLMs are good and bad at for analytical work | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 1 on **98** generative versus **22** predictive rows; Topic 2 on vendor and modality mix; Topic 3 on the toy **settlement** follow tokens; Topic 4 on **80** strong-fit routes with **40** caution tags.

---
## <font color='blue'>Scenario</font>

**Single escalation:** On a **Razorpay-style** merchant risk desk, intern Kiran pasted a **ChatGPT** draft where ops expected a **settlement-delay** score from the same **sklearn** lane you used on labeled routes. The desk still tracks **120** invented routing rows in `data/razorpay_merchant_ai_requests.csv`—task type, vendor tag, modality, and an analyst fit label.

> <font color="red">**🎯 Instructor Note**</font> Razorpay is only the setting; routes are invented for teaching. Upload `data/` in **Google Colab**. Fixed run date **4 December 2026**. Mention **ChatGPT**, **Claude**, or **Gemini** only as examples learners already saw in the co-pilot masterclass.

---

## <font color='blue'>Problem Statement</font>

Kiran asked chat to “predict settlement delay” from vibes while finance needed **22** tabular scores that match the warehouse. A growth merchant got a fluent apology email but the hold flag never moved, and reconciliation stalled.

> <font color='purple'>**How do you separate generative routes from predictive ML, map GPT Gemini and Llama capabilities, explain next-word text at a high level, and keep exact counts in pandas?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "For settlement-delay scores, route to **generative chat**, **tabular sklearn**, **image KYC**, or **k-means**?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab**, **pandas** on `data/razorpay_merchant_ai_requests.csv`, and `data/merchant_faq_snippets.txt` for a toy next-token demo. You already split train and validation on labeled desks, compared tree and forest votes, and asked **ChatGPT**, **Claude**, or **Gemini** for cleaning steps you still had to reproduce in cells.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | `model_kind` counts | Split generative from predictive |
| 2 | `vendor_tag`, `modality`, `access_tier` | Map foundation families |
| 3 | token `Counter` | Show next-word guessing |
| 4 | `analyst_fit`, `needs_exact_count` | Guard analytic work |

---

## <font color='blue'>How: Walking Through the Merchant AI Route Desk</font>

```mermaid
flowchart LR
    A["Topic 1<br>Generative vs predictive"] --> B["Topic 2<br>Foundation map"]
    B --> C["Topic 3<br>Next-word intuition"]
    C --> D["Topic 4<br>Analyst guardrails"]
    D --> E["Closing<br>Route playbook"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Generative vs Predictive Routes</font> `28 min`

> <font color='purple'>**You tuned random forests on labeled churn and SLA flags. What changes when the desk must draft merchant email instead of predicting a numeric score?**</font>

### <font color='green'>Example: load the route log</font>

> <font color='purple'>**What columns arrive in Colab?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **120** rows and nine columns.

```python
import pandas as pd
df = pd.read_csv("data/razorpay_merchant_ai_requests.csv")
print(df.shape[0], list(df.columns))
```

**Output**

```
120 ['request_id', 'merchant_tier', 'task_type', 'model_kind', 'vendor_tag', 'modality', 'access_tier', 'needs_exact_count', 'analyst_fit']
```

#### <font color='#c2410c'>Code Explanation</font>

- `read_csv` loads the invented Razorpay-style routing sheet.
- `shape[0]` counts merchant AI requests.

> <font color='green'>**Result**</font> Every row names a task, a model family, and how analysts rated the fit.

<p align="center"><img src="images/01_model_kind_mix.png" alt="Horizontal bar chart showing 98 generative requests and 22 predictive ML requests on 120 routes" width="900"></p>

### <font color='green'>Extending it: count model kinds</font>

> <font color='purple'>**How many rows are generative versus predictive?**</font>

**Predict before running: What will happen?**

```python
kind = df["model_kind"].value_counts()
print(kind["generative"], kind["predictive_ml"])
```

**Output**

```
98 22
```

#### <font color='#c2410c'>Code Explanation</font>

- `value_counts` tallies each `model_kind` label.
- Generative routes draft language or multimodal hints; predictive rows score tabular features.

$$\boxed{\text{Predictive ML predicts a label or score from structured rows.}\quad\text{Generative models sample likely new tokens or media.}}$$

> <font color='green'>**Result**</font> Most routes on this desk are generative, but **22** stay on classic predictive ML—where Kiran should not have used chat.

### <font color='green'>Extending it: predictive vendor only</font>

> <font color='purple'>**Which vendor tag appears on every predictive row?**</font>

```python
pred = df[df["model_kind"] == "predictive_ml"]
print(pred["vendor_tag"].unique().tolist(), len(pred))
```

**Output**

```
['sklearn_pipeline'] 22
```

#### <font color='#c2410c'>Code Explanation</font>

- Filtering `predictive_ml` isolates settlement and fraud scoring lanes.
- A single sklearn pipeline tag keeps those tasks off chat pages.

> <font color='green'>**Result**</font> Delay and fraud scores stay on the same supervised toolkit you trained earlier—not on a text generator.

> <font color='#b45309'>**Common mistake**</font> Calling every smart feature “AI” hides that only **generative** routes write new sentences.

### <font color='purple'>Quiz 1</font>

**Question:** On this log, which pair best contrasts generative and predictive work?

**Options:**
- A) Both kinds only sort `request_id` alphabetically
- B) Generative drafts text; predictive scores tabular rows
- C) Both require an image upload
- D) Predictive models never use numeric features

**Correct Answer:** B

**Explanation:**
- **A)** Sorting is bookkeeping, not model behaviour.
- **B)** Matches `model_kind` labels on the sheet.
- **C)** Many generative rows are text-only.
- **D)** Predictive ML relies on numeric or encoded features.

---

## <font color='blue'>Topic 2: Foundation Model Map</font> `30 min`

> <font color='purple'>**Ninety-eight generative rows name GPT, Gemini, or Llama. How do vendor, modality, and access differ?**</font>

### <font color='green'>Example: vendor mix among generative rows</font>

> <font color='purple'>**Which foundation tags appear most often?**</font>

**Predict before running: What will happen?**

```python
gen = df[df["model_kind"] == "generative"]
print(gen["vendor_tag"].value_counts().to_dict())
```

**Output**

```
{'gemini': 40, 'gpt': 32, 'llama': 26}
```

#### <font color='#c2410c'>Code Explanation</font>

- `gen` keeps only generative routes.
- Counts compare **GPT**, **Gemini**, and **Llama** families on the same desk.

> <font color='green'>**Result**</font> All three foundation families show up—closed APIs and open weights both route merchant work.

<p align="center"><img src="images/02_foundation_vendor_mix.png" alt="Horizontal bar chart of Gemini 40, GPT 32, and Llama 26 generative vendor tags" width="900"></p>

### <font color='green'>Extending it: modality and access</font>

> <font color='purple'>**How many routes pair image text with a closed API?**</font>

```python
print(gen.groupby(["modality", "access_tier"]).size().to_dict())
```

**Output**

```
{('image_text', 'closed_api'): 18, ('text', 'closed_api'): 54, ('text', 'open_weights'): 26}
```

#### <font color='#c2410c'>Code Explanation</font>

- `groupby` crosses **modality** with **access_tier**.
- **image_text** rows cover KYC-style hints; **open_weights** marks **Llama**-style self-hosted text routes.

> <font color='green'>**Result**</font> **GPT** and **Gemini** cover closed multimodal and text APIs; **Llama** appears on **26** open text routes.

<p align="center"><img src="images/03_generative_modality.png" alt="Horizontal bar chart of text and image_text modality counts on generative routes" width="900"></p>

<p align="center"><img src="images/05_open_vs_closed_generative.png" alt="Horizontal bar chart comparing 26 open weights Llama routes with 72 closed API GPT and Gemini routes" width="900"></p>

### <font color='green'>Extending it: label stack</font>

> <font color='purple'>**Which word sits at the generative layer in this list?**</font>

```python
stack = ["predictive_ml", "generative"]
print(stack[-1])
```

**Output**

```
generative
```

#### <font color='#c2410c'>Logic Explanation</font>

- Foundation models such as **GPT**, **Gemini**, and **Llama** sit in the generative slice—inside machine learning, not a replacement for every tabular scorer.

> <font color='green'>**Result**</font> Arjun can assign draft and summarize tasks to foundation text models while scores stay on sklearn lanes.

### <font color='purple'>Quiz 2</font>

**Question:** Which route on the log is most clearly multimodal and closed API?

**Options:**
- A) Tabular sklearn settlement score
- B) Open-weight Llama text FAQ
- C) Text-only GPT dispute summary
- D) image_text with closed_api vendor tag

**Correct Answer:** D

**Explanation:**
- **A)** Tabular predictive, not foundation chat.
- **B)** Text-only and open weights.
- **C)** Text-only closed API—no image channel on those rows.
- **D)** Matches the **18** `image_text` closed rows in the groupby output.

---

## <font color='blue'>Topic 3: Next-Word Intuition</font> `32 min`

> <font color='purple'>**After you measured vector directions on the Meesho desk, language models still move one token at a time. What does that look like on FAQ lines?**</font>

### <font color='green'>Example: follow tokens after “settlement”</font>

> <font color='purple'>**Which words follow settlement in the FAQ snippets?**</font>

**Predict before running: What will happen?**

```python
from collections import Counter
text = open("data/merchant_faq_snippets.txt").read().lower()
tokens = text.replace("\n", " ").split()
follow = [tokens[i + 1] for i, t in enumerate(tokens[:-1]) if t == "settlement"]
print(dict(Counter(follow)))
```

**Output**

```
{'usually': 1, 'may': 1, 'failed': 1}
```

#### <font color='#c2410c'>Code Explanation</font>

- The file stores short merchant FAQ lines invented for teaching.
- After the prompt token **settlement**, a model scores likely next words from patterns—here three equal candidates on this tiny corpus.

$$\boxed{\text{An LLM scores the next token from context, then appends it and repeats.}}$$

> <font color='green'>**Result**</font> Text generation is chained local guesses—not one SQL query over your ledger.

### <font color='green'>Extending it: generative share</font>

> <font color='purple'>**What fraction of routes are generative on this sheet?**</font>

```python
print(round(kind["generative"] / len(df), 2))
```

**Output**

```
0.82
```

#### <font color='#c2410c'>Code Explanation</font>

- Divides **98** generative rows by **120** total requests.
- The share reminds mentors most inbox traffic is language-first—even though scores remain predictive.

> <font color='green'>**Result**</font> Roughly four in five routes draft or summarize; one in five stays tabular.

### <font color='purple'>Quiz 3</font>

**Question:** On the toy FAQ counter, what does each count after “settlement” represent?

**Options:**
- A) How many times that next word appeared after settlement in the snippets
- B) The fraud score for each merchant tier
- C) The number of GPT tokens billed yesterday
- D) The k-means cluster id for each route

**Correct Answer:** A

**Explanation:**
- **A)** Matches the `Counter` on follow tokens.
- **B)** Fraud scores live on predictive rows, not this text demo.
- **C)** Billing is outside this invented corpus.
- **D)** Clustering was unsupervised on resellers, not FAQ tokens.

---

## <font color='blue'>Topic 4: Analyst Guardrails</font> `20 min`

> <font color='purple'>**When must Arjun keep pandas as source of truth even if chat sounds confident?**</font>

### <font color='green'>Example: analyst fit labels</font>

> <font color='purple'>**How many routes are strong fit, caution, or wrong tool?**</font>

**Predict before running: What will happen?**

```python
print(
    int((df["analyst_fit"] == "strong_fit").sum()),
    int((df["analyst_fit"] == "caution").sum()),
    int((df["analyst_fit"] == "wrong_tool").sum()),
)
```

**Output**

```
80 40 0
```

#### <font color='#c2410c'>Code Explanation</font>

- Strong fit marks tasks where generative drafts help analysts.
- Caution rows need human review before merchants see text.

> <font color='green'>**Result**</font> **40** routes need a mentor check—even when the model family is correct.

<p align="center"><img src="images/04_analyst_fit_counts.png" alt="Horizontal bar chart with 80 strong fit, 40 caution, and 0 wrong tool analyst labels" width="900"></p>

### <font color='green'>Extending it: exact count rows</font>

> <font color='purple'>**Did any generative route ask for an exact warehouse count?**</font>

```python
risk = df[(df["needs_exact_count"] == 1) & (df["model_kind"] == "generative")]
print(len(risk))
```

**Output**

```
0
```

#### <font color='#c2410c'>Code Explanation</font>

- `needs_exact_count` flags finance tasks that must match SQL or pandas totals.
- Zero generative rows carry that flag—by design on this desk.

> <font color='green'>**Result**</font> LLMs are weak at audited counts; **22** predictive sklearn rows own numeric truth.

### <font color='green'>Extending it: LLM strengths on this log</font>

#### <font color='#c2410c'>Logic Explanation</font>

- **Good for analytics-adjacent work:** draft support replies, summarize disputes, explain policy snippets, and suggest KYC resubmit wording when a human verifies facts.
- **Risky for analytics:** row-exact totals, settlement scores, fraud probabilities, and anything that must match `groupby` output without paste errors.

> <font color='#b45309'>**Common mistake**</font> Trusting a fluent summary when reconciliation still needs `len(df.query(...))` in the notebook.

### <font color='purple'>Quiz 4</font>

**Question:** Finance asks for yesterday’s hold count to match the warehouse. Best primary tool?

**Options:**
- A) Multimodal KYC hint model
- B) Few-shot chat summary of the inbox
- C) pandas count on the loaded CSV after filters
- D) Llama draft of a policy FAQ

**Correct Answer:** C

**Explanation:**
- **A)** Image hints do not count ledger rows.
- **B)** Chat may round or invent counts.
- **C)** Notebook counts reproduce on the same `data/` file.
- **D)** FAQs explain policy; they do not audit totals.

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Can Arjun route drafts to foundation models while scores stay on sklearn?**</font>

Yes. Topic 1 split **98** generative from **22** predictive rows; Topic 2 mapped **GPT**, **Gemini**, and **Llama** across text and **image_text** modalities; Topic 3 showed next-token guesses on FAQ lines; Topic 4 kept **80** strong-fit routes with **40** caution tags and zero generative rows on exact-count work.

> <font color="red">**🎯 Instructor Note**</font> Poll answer: settlement-delay scores belong on **tabular sklearn**, not generative chat.

```python
print(kind["generative"], kind["predictive_ml"], round(kind["generative"] / len(df), 2))
```

**Output**

```
98 22 0.82
```

#### <font color='#c2410c'>Code Explanation</font>

- Closing numbers mirror the route log totals learners counted in Topics 1–3.

### <font color='green'>Outcome</font>

| Task bucket | Row count | Model home | Analyst note |
|:--|:-:|:-:|:-:|
| Draft or summarize merchant text | 98 | GPT / Gemini / Llama families | **40** caution tags |
| Settlement or fraud scores | 22 | sklearn_pipeline | Needs warehouse match |
| Exact-count on generative | 0 | — | Keep counts in pandas |

> <font color='green'>**Therefore,**</font> Kiran should route language work to foundation models with human review, keep tabular scores on supervised pipelines, and never replace `read_csv` counts with chat guesses.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Explain what generative models are and how they differ from predictive ML | **98** generative routes draft; **22** predictive rows score tabular features. |
| Compare foundation models such as GPT, Gemini, and Llama: text, image, and multimodal, open and closed | Vendor counts and modality groups map closed APIs versus open **Llama** text. |
| Describe at a high level how a large language model produces text | FAQ **Counter** shows chained next-token guesses after **settlement**. |
| Recognise what LLMs are good and bad at for analytical work | Drafts help; exact counts and scores stay in pandas and sklearn lanes. |
| **Practical value** | Merchant desks avoid reconciliation stalls when chat and scoring lanes stay separate. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.