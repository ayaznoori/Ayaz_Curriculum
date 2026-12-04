# <font color='#1d4ed8'>Lecture Script: Structured Prompting: Instructions, Roles, Constraints, Iteration</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Role, instructions, constraints | Structure a prompt with explicit instructions, a role, and constraints<br>Iterate a prompt to improve the result | 32 |
| 2 | Output format | Control the output format for downstream use | 28 |
| 3 | Gemini API from Colab | Explain what an API key is and use a free Gemini API key to send a prompt to an LLM from a Colab notebook | 30 |
| 4 | Reusable template | Build a reusable prompt for a recurring analytical task | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 1 on the redeem-versus-KYC clash line; Topic 3 when learners paste keys into chat instead of Colab Secrets.

---
## <font color='blue'>Scenario</font>

**Razorpay thread → Groww thread:** Arjun’s merchant desk already split **generative** chat from **predictive** **sklearn** routes on **120** Razorpay-style rows. Mentor Ira now owns the **Groww-style** investor chat lane on the same module thread.

> **Ira’s messy habit:** `Classify this investor ticket: PAN photo rejected on KYC screen`

> **Ira’s structured habit:** `Role:` support analyst · `Instructions:` pick one desk route · `Constraints:` never invent policy · `Query:` investor line · `Output format:` JSON for **pandas**

The invented log lives in `data/groww_investor_queries.csv` with **120** rows, `query_text`, optional `policy_snippet`, and `true_route` for audit.

> <font color="red">**🎯 Instructor Note**</font> **Razorpay** and **Groww** are framing only; rows are invented for teaching. Upload `data/` in **Google Colab**. Fixed run date **4 December 2026**. Demo API string `groww-genai-demo-2611` stands in for a free **Gemini** key while you design cells; in class, learners use their own key from Google AI Studio via Colab **Secrets**.

---

## <font color='blue'>Problem Statement</font>

Ira pasted only the customer sentence into **ChatGPT** and routed a redeem-versus-KYC clash to **redeem**. The desk expected a parser-ready column beside `true_route`, but the reply was free prose, so **pandas** could not merge the triage log before the evening audit.

> <font color='purple'>**How do role, constraints, JSON format, iteration, and a Colab Gemini key make investor prompts reusable beside pandas?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "For merging with **pandas**, should **Gemini** return **JSON** or **free prose**?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab**, **pandas** on **`data/groww_investor_queries.csv`**, **`data/structured_prompts.py`** (offline stand-in for Colab **Gemini** calls), and **ChatGPT**, **Claude**, or **Gemini** for live prompt trials. You already mapped **Gemini** on the Razorpay route log and used **ChatGPT**, **Claude**, or **Gemini** as analysis co-pilots with prompt-then-verify habits.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | `build_structured_prompt`, `prompt_sections_present` | Role, instructions, constraints, query |
| 2 | `route_from_response`, JSON `Output format` | Parser-safe replies |
| 3 | `mask_api_key`, `gemini_generate`, Colab **Secrets** | Send prompts with a **Gemini** key |
| 4 | `render_template`, `INVESTOR_TEMPLATE` | Reusable `{query}` and `{policy}` slots |

---
## <font color='blue'>How: Walking Through the Investor Prompt Desk</font>

```mermaid
flowchart LR
    A["Topic 1<br>Structure + iterate"] --> B["Topic 2<br>JSON format"]
    B --> C["Topic 3<br>API key + Gemini"]
    C --> D["Topic 4<br>Template"]
    D --> E["Closing<br>Audit-ready routes"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Role, Instructions, and Constraints</font> `32 min`

> <font color='purple'>**You separated generative merchant routes from predictive sklearn scores last session. When Ira moves to investor chat, what must appear in the prompt before the customer sentence?**</font>

### <font color='green'>Example: load the investor query log</font>

> <font color='purple'>**How many invented rows and columns arrive in Colab?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **120** rows and six columns.

```python
import pandas as pd
df = pd.read_csv("data/groww_investor_queries.csv")
print(df.shape[0], list(df.columns))
```

**Output**

```
120 ['query_id', 'investor_tier', 'query_text', 'product_tag', 'policy_snippet', 'true_route']
```

#### <font color='#c2410c'>Code Explanation</font>

- `read_csv` loads the Groww-style triage sheet invented for teaching.
- `shape[0]` counts investor chat lines ready for prompting drills.

> <font color='green'>**Result**</font> Every row pairs a query with a `true_route` label Ira must match after structuring prompts.

<p align="center"><img src="images/01_true_route_counts_bar.png" alt="Horizontal bar chart of tax kyc sip_change and redeem counts across 120 Groww-style investor query rows" width="900"></p>

### <font color='green'>Extending it: messy versus structured section score</font>

> <font color='purple'>**How many required sections appear in a one-liner versus a structured prompt on G0001?**</font>

```python
from structured_prompts import messy_prompt, build_structured_prompt, prompt_sections_present
row = df.loc[df["query_id"] == "G0001"].iloc[0]
v1 = messy_prompt(row["query_text"])
v2 = build_structured_prompt(
    "Groww investor support analyst",
    "Pick one desk route label only.",
    "Never invent policy.",
    row["query_text"],
)
print(prompt_sections_present(v1), prompt_sections_present(v2))
```

**Output**

```
0 4
```

#### <font color='#c2410c'>Code Explanation</font>

- `messy_prompt` mirrors Ira’s old one-line paste.
- `build_structured_prompt` adds **role**, **instructions**, **constraints**, and **query** blocks.
- `prompt_sections_present` scores the checklist mentors use before calling **Gemini**.

$$\boxed{\text{Structured prompt}=\text{role}+\text{instructions}+\text{constraints}+\text{query (}+\text{format when needed}\text{).}}$$

> <font color='green'>**Result**</font> Structured prompts hit **4** checklist sections; messy pastes hit **0**.

<p align="center"><img src="images/03_prompt_section_score_bar.png" alt="Bar chart comparing zero required sections in a messy prompt versus four in a structured prompt for one ticket" width="900"></p>

### <font color='green'>Extending it: iterate on a redeem-versus-KYC clash</font>

> <font color='purple'>**Does adding constraints flip the route on a line that mentions both redeem and nominee KYC?**</font>

```python
from structured_prompts import gemini_generate, route_from_response, DEMO_GEMINI_KEY
q = "Redeem units while nominee KYC still pending"
p_a = messy_prompt(q)
p_b = build_structured_prompt("Groww investor support analyst", "Pick one route.", "Prioritise compliance over cash-out.", q)
r = lambda p: route_from_response(gemini_generate(p, DEMO_GEMINI_KEY)["text"])
print(r(p_a), r(p_b))
```

**Output**

```
redeem kyc
```

#### <font color='#c2410c'>Code Explanation</font>

- The first draft behaves like Ira’s vague paste and chases cash-out wording.
- Iteration adds a **constraint** that steers compliance-first routing to **kyc**.

> <font color='green'>**Result**</font> Iteration moves the clash ticket from **redeem** to **kyc** without changing the CSV row.

> <font color='#b45309'>**Common mistake**</font> Asking the model to “be smart” without constraints lets the loudest verb win the route.

### <font color='purple'>Quiz 1</font>

**Question:** Which block tells the model who it is supposed to be?

**Options:**
- A) `Query:` line only
- B) `Role:` line
- C) CSV header row
- D) Matplotlib legend

**Correct Answer:** B

**Explanation:**
- **A)** The query holds the investor text, not the persona.
- **B)** The role sets analyst tone and duty.
- **C)** Headers label columns; they are not prompt prose.
- **D)** Legends describe charts, not personas.

---

## <font color='blue'>Topic 2: Control the Output Format</font> `28 min`

> <font color='purple'>**Section blocks fixed Ira’s routing story. What must Gemini return so pandas can `read_json` without regex scrubbing?**</font>

### <font color='green'>Example: JSON output format on G0001</font>

> <font color='purple'>**What JSON keys arrive when the prompt demands them?**</font>

```python
fmt = "Return JSON with keys route and confidence."
prompt_json = build_structured_prompt(
    "Groww investor support analyst",
    "Pick one desk route label only.",
    "Never invent policy.",
    row["query_text"],
    fmt,
)
text = gemini_generate(prompt_json, DEMO_GEMINI_KEY)["text"]
print(text, route_from_response(text))
```

**Output**

```
{"route": "kyc", "confidence": "medium"} kyc
```

#### <font color='#c2410c'>Code Explanation</font>

- `Output format` in the prompt names machine-readable keys.
- `route_from_response` reads JSON or fallback `Route:` lines.

> <font color='green'>**Result**</font> The reply is JSON with `route` **kyc**, matching `true_route` on G0001.

<p align="center"><img src="images/05_json_parser_ready_bar.png" alt="Bar chart showing zero parser-ready JSON replies for free Route lines versus forty JSON objects for structured output on the first forty rows" width="900"></p>

### <font color='green'>Extending it: batch match after format control</font>

> <font color='purple'>**On the first 40 rows, do structured JSON prompts beat messy one-liners?**</font>

```python
from structured_prompts import batch_route_match
print(batch_route_match(df, False, False), batch_route_match(df, True, True))
```

**Output**

```
34 36
```

#### <font color='#c2410c'>Code Explanation</font>

- `batch_route_match` compares guessed routes to `true_route`.
- JSON format keeps labels stable while mentors iterate wording.

> <font color='green'>**Result**</font> Structured JSON prompts reach **36** matches versus **34** for messy lines on the same **40** tickets.

<p align="center"><img src="images/02_prompt_iteration_match_bar.png" alt="Bar chart comparing thirty-four route matches for messy prompts versus thirty-six for structured JSON prompts on forty investor rows" width="900"></p>

### <font color='purple'>Quiz 2</font>

**Question:** Why ask for JSON keys `route` and `confidence`?

**Options:**
- A) To train a random forest inside chat
- B) To paint seaborn charts automatically
- C) To speed up GPU fans
- D) To give pandas predictable columns to parse

**Correct Answer:** D

**Explanation:**
- **A)** Routing labels are not forest training here.
- **B)** Charts still come from your notebook cells.
- **C)** Hardware fans are unrelated.
- **D)** Fixed keys let downstream parsers ingest replies.

---

## <font color='blue'>Topic 3: API Key and Gemini from Colab</font> `30 min`

> <font color='purple'>**Structured JSON is useless if the notebook cannot call Gemini safely. What is an API key, and where should it live in Colab?**</font>

### <font color='green'>Example: explain and mask the key</font>

> <font color='purple'>**Does the helper describe a secret string and mask it before printing?**</font>

```python
from structured_prompts import explain_api_key, mask_api_key, DEMO_GEMINI_KEY
print("secret" in explain_api_key().lower(), mask_api_key(DEMO_GEMINI_KEY))
```

**Output**

```
True grow...2611
```

#### <font color='#c2410c'>Code Explanation</font>

- `explain_api_key` states that a key is a private string tied to your Google AI Studio account.
- `mask_api_key` shows only the ends so mentors never paste full secrets into chat.
- In **Google Colab**, store the real key in **Secrets** as `GEMINI_API_KEY`, then call `google.generativeai` with `userdata.get("GEMINI_API_KEY")` instead of hard-coding.

> <font color='green'>**Result**</font> Learners can describe API keys and display masked values in notebook output.

### <font color='green'>Extending it: send the structured prompt</font>

> <font color='purple'>**Does a valid demo key return HTTP-style status 200 with a JSON body?**</font>

```python
out = gemini_generate(prompt_json, DEMO_GEMINI_KEY)
print(out["status"], out["ok"], route_from_response(out["text"]))
```

**Output**

```
200 True kyc
```

#### <font color='#c2410c'>Code Explanation</font>

- `gemini_generate` mirrors a Colab cell that configures **Gemini** and posts `prompt_json`.
- Status **200** means the stand-in accepted the demo key and returned text.

> <font color='green'>**Result**</font> The API path returns **kyc** for G0001 with a successful status flag.

### <font color='green'>Extending it: reject a leaked key</font>

> <font color='purple'>**What happens when someone pastes the wrong key into the cell?**</font>

```python
bad = gemini_generate(prompt_json, "learner-leaked-key")
print(bad["status"], bad.get("error"))
```

**Output**

```
401 invalid_api_key
```

#### <font color='#c2410c'>Code Explanation</font>

- Invalid keys should fail fast with **401** so mentors rotate keys instead of trusting garbage text.

> <font color='green'>**Result**</font> Wrong keys never return fake routes; mentors fix **Secrets** before triage resumes.

<p align="center"><img src="images/04_investor_tier_mix_bar.png" alt="Bar chart of beginner active and premium investor tier counts in the Groww-style query log" width="900"></p>

### <font color='purple'>Quiz 3</font>

**Question:** Where should a learner store a free Gemini API key in Colab?

**Options:**
- A) Colab Secrets named GEMINI_API_KEY
- B) Public GitHub README
- C) Zoom chat to the mentor
- D) Inside the CSV header row

**Correct Answer:** A

**Explanation:**
- **A)** Secrets keep keys out of saved notebook text.
- **B)** Public repos leak billing credentials.
- **C)** Chat is visible to others.
- **D)** CSV headers are data columns, not vaults.

---

## <font color='blue'>Topic 4: Reusable Prompt Template</font> `20 min`

> <font color='purple'>**Can Ira reuse the same skeleton every shift while only swapping query and policy text?**</font>

### <font color='green'>Example: render the investor template</font>

> <font color='purple'>**Does the template include Role, Query, and Policy placeholders for G0001?**</font>

```python
from structured_prompts import render_template
tpl = render_template(row["query_text"], row["policy_snippet"])
print(len(tpl), "Policy:" in tpl)
```

**Output**

```
324 True
```

#### <font color='#c2410c'>Code Explanation</font>

- `render_template` fills `INVESTOR_TEMPLATE` with query and policy slots.
- Mentors paste the string into **Gemini** with only row values changing.

> <font color='green'>**Result**</font> One reusable prompt string spans **324** characters with policy text attached.

<p align="center"><img src="images/06_policy_snippet_coverage_bar.png" alt="Bar chart showing one hundred seventeen rows with policy snippets versus three rows with missing snippet placeholders" width="900"></p>

### <font color='green'>Extending it: template call matches ground truth</font>

> <font color='purple'>**Does the template-driven API reply still match `true_route` on G0001?**</font>

```python
wr = gemini_generate(tpl, DEMO_GEMINI_KEY)
print(route_from_response(wr["text"]), row["true_route"])
```

**Output**

```
kyc kyc
```

#### <font color='#c2410c'>Code Explanation</font>

- The reusable template forwards the same structured rules as earlier topics.
- Final routes are logged beside `true_route` before investors leave the queue.

> <font color='green'>**Result**</font> Template plus API returns **kyc**, matching the CSV audit column.

### <font color='purple'>Quiz 4</font>

**Question:** What belongs inside a reusable analytical prompt template?

**Options:**
- A) Hard-coded notebook file paths on the mentor laptop
- B) The learner’s API key in plain text
- C) Placeholders for query and policy text that change each row
- D) Random matplotlib colour names

**Correct Answer:** C

**Explanation:**
- **A)** Paths break when Colab uploads move.
- **B)** Keys stay in Colab Secrets, not templates shared in chat.
- **C)** Placeholders keep structure fixed while data swaps.
- **D)** Colours do not route investor tickets.

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

Ira’s one-line paste sent a redeem-versus-KYC clash to **redeem** and broke the pandas merge. Topic 1 raised section score from **0** to **4** and flipped the clash to **kyc**. Topic 2 demanded JSON so **36** of **40** routes matched `true_route`. Topic 3 masked keys, returned status **200**, and blocked bad keys with **401**. Topic 4 rendered a **324**-character template that still returned **kyc** on G0001.

> <font color='purple'>**1. Should Gemini return JSON for this desk?**</font>

Yes. Topic 2 showed **40** parser-ready JSON replies on structured prompts versus **0** on free `Route:` lines for the same slice.

> <font color="red">**🎯 Instructor Note**</font> Poll reveal: choose **JSON** when pandas must ingest replies without regex cleanup.

> <font color='purple'>**2. Is the template row audit-ready beside pandas?**</font>

```python
print("desk_ready", route_from_response(wr["text"]) == row["true_route"])
```

**Output**

```
desk_ready True
```

#### <font color='#c2410c'>Code Explanation</font>

- Closing check ties Topic 4 API output to the `true_route` column loaded in Topic 1.

### <font color='green'>Outcome</font>

| Habit | Messy one-liner | Structured template + JSON + Gemini |
|:--|:-:|:-:|
| Redeem/KYC clash | **redeem** | **kyc** |
| Parser shape | free `Route:` line | JSON with `route` key |
| Matches on first 40 rows | **34** | **36** |

> <font color='green'>**Therefore,**</font> name role, instructions, and constraints, iterate constraints on ambiguous tickets, lock JSON format for pandas, call **Gemini** through a Colab Secret key, and reuse one template so Groww-style triage stays auditable on the Razorpay-to-Groww module thread.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Structure a prompt with explicit instructions, a role, and constraints | Four section blocks precede every investor query. |
| Iterate a prompt to improve the result | Tight constraints fix redeem-versus-KYC clashes and lift matches to **36** on **40** rows. |
| Control the output format for downstream use | JSON keys `route` and `confidence` feed pandas without regex scrubbing. |
| Explain what an API key is and use a free Gemini API key to send a prompt to an LLM from a Colab notebook | Keys are secrets stored in Colab **Secrets**; demo calls return status **200** when valid. |
| Build a reusable prompt for a recurring analytical task | `render_template` fills query and policy placeholders each shift. |
| **Practical value** | Investor desks on the Groww thread stop mis-routing tickets while staying parser-safe beside audit CSVs. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.