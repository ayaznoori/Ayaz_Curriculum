# <font color='#1d4ed8'>Lecture Script: Reliable Prompts and Structured Outputs</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-:|
| 1 | Step-by-step reasoning | Explain why step-by-step prompting improves accuracy on multi-step problems<br>Select between chain-of-thought and direct prompting, justifying by the reasoning steps and token cost | 30 |
| 2 | JSON-only shape | Format a prompt so the response returns as JSON with no surrounding prose<br>Construct a JSON schema describing the fields a model response must return | 30 |
| 3 | Schema-constrained calls | Configure an API call to return output conforming to a supplied schema | 32 |
| 4 | Output contracts | Design a structured-output contract naming required fields and fallback behaviour | 18 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 3 on `response_schema`; Topic 4 on fallback dicts before the Monday quote batch.

---
## <font color='blue'>Scenario</font>

A **Delhivery-style** logistics desk quotes shipping for marketplace sellers. **Seller A** ships from warehouse id **SHOP-A** on the same hub screen mentors use for teaching.

| Desk lane | Rows in today batch | Stakes if the parser mis-reads the model |
|:--|:--|:--|
| Express quote widget | **120** pending quote rows for Seller A | Buyer sees wrong fee at checkout |
| Cash-on-delivery hold desk | **14** COD checks mixed into the batch | Warehouse blocks release on bad intent labels |
| Pin-code zone splitter | **4** freight zones summed per multi-piece order | One wrong digit breaks the cart total |

**The single risk:** the widget treats model text like a spreadsheet cell. Friendly prose around a number is not a field.

- **18** of the **120** rows last sprint parsed to **₹0** after the model wrapped fees in sentences
- **102** rows already returned JSON-only bodies and loaded fine
- **29** refund-style tickets from lecture-01 still share the same Colab key pattern; today we fix the quote parser, not the key leak

> <font color="red">**🎯 Instructor Note**</font> Delhivery names the desk layout only; AWB ids, zone fees, and the **120** row batch are invented for teaching with no claim about Delhivery or Seller A.

---
## <font color='blue'>Problem Statement</font>

Rohit wired Seller A Monday quote batch in Colab. He reused the campus **Gemini** helper from the prior LLM API session and asked for shipping fees in plain chat prose. The model answered warmly: fees spelled out in words, extra greetings, and no stable keys. His parser grabbed the first digit run, often empty, and wrote **₹0** into **18** rows while **102** structured rows were fine. Sellers called the hub because checkout showed free shipping on heavy cartons.

> <font color='purple'>**How do step-by-step prompts, JSON-only bodies, schemas, schema-constrained calls, and output contracts keep Seller A SHOP-A fees machine-readable across 120 quote rows?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Parser should read **prose**, **JSON**, or **both in one cell**?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---
## <font color='blue'>What We Will Use</font>

**Google Colab**, uploaded `data/mock_gemini.py`, and **json** tools from your Dictionaries session (`json.loads`, dictionary keys, `.get` with fallbacks).

From **LLM API Calls, Keys and Templates**, you already post `model`, `messages`, and `temperature` through `chat`, read the `text` field, and load `GEMINI_KEY` from the environment instead of a hard-coded cell.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | step-by-step prompt, zone list sum | Trade tokens for multi-step freight totals |
| 2 | JSON-only prompt, `json.loads`, schema dict | Parse a body with no surrounding prose |
| 3 | `response_schema` on `chat` | Force named fields on the response envelope |
| 4 | contract dict, `.get` fallback | Document required keys and safe defaults |

Run the setup cell once before Topic 1. Upload the whole `data/` folder so imports match lecture-01.

> <font color="red">**🎯 Instructor Note**</font> Map Colab secret `GEMINI_KEY` to `os.environ["GEMINI_KEY"]` with the campus demo value before the first structured call.

```python
import sys
sys.path.insert(0, "data")
from pathlib import Path
print("mock_file", Path("data/mock_gemini.py").is_file())
```

**Output**

```
mock_file True
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** Adds the uploaded `data/` folder so `import mock_gemini` resolves the same way as on Colab.
- **Line 3** Confirms the helper file is present before burning call quota on imports.

> <font color='green'>**Result**</font> The mock helper is on the path and ready for Topic 1.

---
## <font color='blue'>How: Walking Through Seller A Freight Desk</font>

```mermaid
flowchart LR
    A["Topic 1<br>Step-by-step<br>reasoning"] --> B["Topic 2<br>JSON-only<br>shape"]
    B --> C["Topic 3<br>Schema<br>calls"]
    C --> D["Topic 4<br>Output<br>contracts"]
    D --> E["Closing<br>120 quotes<br>ready"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

<p align="center"><img src="images/01_seller_a_prose_vs_structured_quotes.png" alt="Bar chart of 18 prose-parser zero fee rows versus 102 structured OK rows totaling 120 quote rows for Seller A SHOP-A" width="900"></p>

---
## <font color='blue'>Topic 1: Step-by-step Reasoning</font> `30 min`

> <font color='purple'>**When does Seller A pay extra tokens so a four-zone freight sum stays correct?**</font>

Last session you pulled generated text from one chat call. Multi-piece orders cross **4** zone rows in today's teaching batch. A direct one-line answer hides addition mistakes; step-by-step prompting makes the model spell intermediate reads before the final rupee total.

### <font color='green'>Example: sum four zone fees in Python first</font>

> <font color='purple'>**What total rupees do the four teaching zones carry before we ask the model?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expected: `4` and `1840`. Common guess: learners forget the east zone row.

We sum four zone fees in Python first so we have a true total to compare with model output later.

```python
zones = [{"zone": "north", "fee_rupees": 420}, {"zone": "west", "fee_rupees": 380},
         {"zone": "south", "fee_rupees": 510}, {"zone": "east", "fee_rupees": 530}]
print(len(zones), sum(z["fee_rupees"] for z in zones))
```

**Output**

```
4 1840
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1–2** Store four zone dictionaries with a named `fee_rupees` field each.
- **Line 3** Counts zones and sums fees the way a careful human desk would before approving a label.

> <font color='green'>**Result**</font> Ground-truth total **1840** rupees anchors later model output checks.

### <font color='green'>Extending it: ask the mock for step-by-step text</font>

> <font color='purple'>**Does the campus helper echo a step prefix before the final total?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expected: `First read`. Tie the phrase to reading zone rows before summing.

```python
import os
from mock_gemini import chat
os.environ["GEMINI_KEY"] = "ixigo-campus-demo-2610"
t = chat(model="gemini-2.0-flash", messages=[{"role": "user", "content": "step by step zone fees"}], temperature=0)["text"]
print(t[:10])
```

**Output**

```
First read
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 3** Reuses the env key pattern from lecture-01 so the mock accepts the call.
- **Line 4** Sends a user message containing the phrase `step by step`, which the helper recognizes.
- **Line 5** Prints only the first ten characters so learners see the ordered reasoning prefix.

> <font color='green'>**Result**</font> Step-by-step prompting surfaces intermediate narration before the **1840** answer inside the full string.

### <font color='green'>Extending it: compare token budget labels</font>

> <font color='purple'>**How many token units does direct versus step-by-step cost in our teaching scale?**</font>

```python
direct_units, cot_units = 1, 3
print("direct", direct_units, "cot", cot_units, "ratio", cot_units / direct_units)
```

**Output**

```
direct 1 cot 3 ratio 3.0
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** Names unit costs mentors draw on the board—not live billing, but relative price.
- **Line 2** Shows chain-of-thought runs about three times longer than a direct label copy task.

> <font color='green'>**Result**</font> You can justify chain-of-thought when reasoning steps reduce costly mistakes on **120** rows.

### <font color='green'>Extending it: when prose hid digits and the fee became zero</font>

> <font color='purple'>**What fee does a digit-stripping parser return on spelled-out amounts?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expected: `0`. This is Rohit's **₹0** bug when amounts are words, not JSON integers.

```python
prose_fee = "Happy to help! Fee: four hundred ninety nine rupees only."
digits = "".join(ch for ch in prose_fee if ch.isdigit())
print(int(digits) if digits else 0)
```

**Output**

```
0
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** Mimics a friendly sentence with no Arabic numerals for the parser to grab.
- **Line 2** Collects digits only; an empty string means the parser has nothing numeric.
- **Line 3** Falls through to zero—the bad checkout value sellers complained about.

> <font color='green'>**Result**</font> Prose wrapping explains why **18** rows broke while JSON-bodied rows stayed correct.

<p align="center"><img src="images/02_seller_a_cot_vs_direct_tokens.png" alt="Bar chart of 1 direct token unit versus 3 step-by-step token units for Seller A SHOP-A four-zone freight sum" width="900"></p>

### <font color='purple'>Quiz 1</font>

**Question:** Chain-of-thought prompting is worth the extra tokens when the desk task needs what?

**Options:**
- A) Copying one static label with no math
- B) Adding zone fees across multiple rows before quoting
- C) Exporting a matplotlib chart to PNG
- D) Sorting a list of city names alphabetically

**Correct Answer:** B

**Explanation:**
- **A)** Single-field copy is a direct prompt job.
- **B)** Multi-row sums benefit from spelled-out steps.
- **C)** Chart export is unrelated to prompt shape.
- **D)** Sorting is a Python list skill, not reasoning mode.

---
## <font color='blue'>Topic 2: JSON-only Shape</font> `30 min`

> <font color='purple'>**How do we force the model body to be one parseable object for Seller A checkout code?**</font>

Your Dictionaries session turned JSON text into Python dictionaries with `json.loads`. The quote widget wants the same shape every time: keys like `seller_id`, `city`, and `shipping_fee_rupees`, with no greeting sentences wrapped around them.

### <font color='green'>Example: JSON-only prompt and key list</font>

> <font color='purple'>**Which three keys arrive when we forbid prose padding?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expected sorted keys `city`, `seller_id`, `shipping_fee_rupees`. Common guess: learners expect `text` envelope keys instead.

We ask for JSON only and list the keys the checkout loader expects on every row.

```python
import os, json
from mock_gemini import chat
os.environ["GEMINI_KEY"] = "ixigo-campus-demo-2610"
raw = chat(model="gemini-2.0-flash", messages=[{"role": "user", "content": "return json only shipping"}], temperature=0)["text"]
print(sorted(json.loads(raw).keys()))
```

**Output**

```
['city', 'seller_id', 'shipping_fee_rupees']
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 4** Asks for `return json only`, which the mock answers with a single JSON object string.
- **Line 5** Parses the body and sorts keys so row order in the dict does not confuse the print.

> <font color='green'>**Result**</font> JSON-only prompts yield predictable dictionary keys for **SHOP-A** rows.

### <font color='green'>Extending it: read seller id and fee fields</font>

> <font color='purple'>**What seller id and fee rupees does the JSON body carry?**</font>

```python
row = json.loads(raw)
print(row["seller_id"], row["shipping_fee_rupees"])
```

**Output**

```
SHOP-A 499
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** Reuses `raw` from the prior cell in the shared Colab namespace.
- **Line 2** Reads labeled fields directly—no regex on friendly sentences.

> <font color='green'>**Result**</font> Checkout code can trust **499** rupees instead of guessing from prose.

### <font color='green'>Extending it: sketch a JSON schema dict</font>

> <font color='purple'>**How do we document required response fields before calling the API?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expected: list of three required names. Connect schema to a form template, not Python class syntax yet.

```python
schema = {"required": ["seller_id", "city", "shipping_fee_rupees"],
          "types": {"seller_id": "str", "city": "str", "shipping_fee_rupees": "int"}}
print(schema["required"])
```

**Output**

```
['seller_id', 'city', 'shipping_fee_rupees']
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1–2** Build a teaching schema as nested dictionaries—matching how you already store records.
- **Line 3** Prints the required field list mentors compare to live responses.

> <font color='green'>**Result**</font> A JSON schema states which keys must appear in every quote row.

### <font color='green'>Extending it: prose wrap versus JSON-only parse success</font>

> <font color='purple'>**Can json.loads parse the default friendly sentence?**</font>

```python
import json
try:
    json.loads(chat(model="g", messages=[{"role": "user", "content": "quote"}], temperature=0)["text"])
    ok = 1
except json.JSONDecodeError:
    ok = 0
print("json_ok", ok)
```

**Output**

```
json_ok 0
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 3** Calls the mock without JSON-only instructions, returning prose padding.
- **Lines 4–7** Catch decode errors instead of crashing the Colab kernel on **120** rows.

> <font color='green'>**Result**</font> Prose answers fail `json.loads`, which is why JSON-only instructions matter.

<p align="center"><img src="images/03_seller_a_json_only_parse_bar.png" alt="Bar chart of 3 JSON-only parse successes versus 1 prose wrap failure for Seller A SHOP-A mock calls" width="900"></p>

### <font color='purple'>Quiz 2</font>

**Question:** After a JSON-only model body, what does `json.loads` return in Python?

**Options:**
- A) A list of every chat role string
- B) The Gemini API key from the environment
- C) A dictionary you can index by field name
- D) A matplotlib figure handle

**Correct Answer:** C

**Explanation:**
- **A)** Roles live in `messages`, not inside the parsed body.
- **B)** Keys never belong inside model content.
- **C)** JSON objects become dictionaries with labeled fields.
- **D)** Figures come from plotting libraries, not parsing.

---
## <font color='blue'>Topic 3: Schema-constrained Calls</font> `32 min`

> <font color='purple'>**How do we tell the hosted client which fields must appear in the response envelope?**</font>

Topic 2 named required keys on paper. Topic 3 passes a `response_schema` argument into `chat` the same way lecture-01 passed `temperature`—another knob on the request dict.

### <font color='green'>Example: schema call for express quote intent</font>

> <font color='purple'>**Which intent label returns for a standard quote message?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expected: `express_quote`. Mention COD lane when the user message mentions cash on delivery.

We pass a schema dict into `chat` so the mock returns fields with stable names.

```python
import os, json
from mock_gemini import chat
os.environ["GEMINI_KEY"] = "ixigo-campus-demo-2610"
body = chat(model="gemini-2.0-flash", messages=[{"role": "user", "content": "quote SHOP-A express"}],
            temperature=0, response_schema={"intent": "str"})["text"]
print(json.loads(body)["intent"])
```

**Output**

```
express_quote
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 4–5** Add `response_schema` beside `messages`, matching hosted structured-output flags.
- **Line 6** Parses the constrained JSON text and reads the `intent` field.

> <font color='green'>**Result**</font> Schema-constrained calls return machine-readable labels for routing desks.

### <font color='green'>Extending it: COD hold intent on the same schema</font>

> <font color='purple'>**What intent appears when the buyer message mentions COD?**</font>

```python
cod = chat(model="gemini-2.0-flash", messages=[{"role": "user", "content": "cod hold SHOP-A"}],
           temperature=0, response_schema={"intent": "str"})["text"]
print(json.loads(cod)["intent"])
```

**Output**

```
cod_hold
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** Uses the word `cod` so the mock selects the COD branch.
- **Line 3** Shows the same schema path can emit different intent labels for **14** COD checks.

> <font color='green'>**Result**</font> One schema-constrained call pattern covers multiple desk lanes.

### <font color='green'>Extending it: read seller id and confidence together</font>

> <font color='purple'>**Which seller id and confidence score arrive on the schema payload?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expected: `SHOP-A` and `0.91`.

```python
payload = json.loads(body)
print(payload["seller_id"], payload["confidence"])
```

**Output**

```
SHOP-A 0.91
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** Reuses the express quote body parsed earlier in the namespace.
- **Line 2** Reads two schema fields in one print for desk dashboards.

> <font color='green'>**Result**</font> Structured payloads bundle routing label, shop id, and confidence.

### <font color='green'>Extending it: count intent labels in a tiny replay list</font>

> <font color='purple'>**How many express versus COD intents appear in three teaching calls?**</font>

```python
labels = [json.loads(body)["intent"], json.loads(cod)["intent"], json.loads(body)["intent"]]
print(labels.count("express_quote"), labels.count("cod_hold"))
```

**Output**

```
2 1
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** Builds a three-item list reusing prior responses to save quota.
- **Line 2** Counts intents mentors chart in the PNG for desk mix.

> <font color='green'>**Result**</font> Replay lists help validate routing before touching all **120** rows.

<p align="center"><img src="images/04_seller_a_schema_intent_bar.png" alt="Bar chart of 2 express_quote versus 1 cod_hold intent from schema calls for Seller A SHOP-A" width="900"></p>

### <font color='purple'>Quiz 3</font>

**Question:** Which argument slot tells our `chat` helper to enforce a field list on the model body?

**Options:**
- A) The matplotlib `dpi` setting
- B) The Colab notebook file name
- C) The `zones` list length
- D) The `response_schema` keyword on the request

**Correct Answer:** D

**Explanation:**
- **A)** Plot settings do not shape model output.
- **B)** File names are unrelated to request kwargs.
- **C)** Zone lists are teaching data, not API flags.
- **D)** `response_schema` carries the supplied schema object.

---
## <font color='blue'>Topic 4: Output Contracts</font> `18 min`

> <font color='purple'>**What required fields and fallbacks does Seller A document before the parser ships?**</font>

A contract is the desk agreement between model output and Python loader code: names that must appear, plus safe defaults when a field is blank.

Ops and engineering both sign the same contract before launch. If a field is missing, the loader uses the fallback instead of crashing checkout.

### <font color='green'>Example: write the contract dictionary</font>

> <font color='purple'>**Which keys are required and what fallback fee is defined?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expected required list length `3` and fallback fee `0`.

We write the contract dict that names required keys and safe fallback values.

```python
contract = {"required": ["seller_id", "city", "shipping_fee_rupees"],
            "fallback": {"shipping_fee_rupees": 0, "city": "unknown"}}
print(len(contract["required"]), contract["fallback"]["shipping_fee_rupees"])
```

**Output**

```
3 0
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1–2** Name required keys and explicit fallback values when parsing fails.
- **Line 3** Prints how many keys must be present and the default fee documented for ops.

> <font color='green'>**Result**</font> Contracts make fallback behaviour visible before Monday's batch.

### <font color='green'>Extending it: apply fallback with get after a partial row</font>

> <font color='purple'>**What fee prints when the model omits `shipping_fee_rupees`?**</font>

```python
partial = {"seller_id": "SHOP-A", "city": "pune"}
fee = partial.get("shipping_fee_rupees", contract["fallback"]["shipping_fee_rupees"])
print(fee)
```

**Output**

```
0
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** Simulates a incomplete dictionary still keyed by seller and city.
- **Line 2** Uses `.get` with the contract fallback instead of raising a KeyError mid-batch.

> <font color='green'>**Result**</font> Documented fallbacks beat mystery **₹0** from broken prose parsers.

### <font color='green'>Extending it: validate required keys before loading</font>

> <font color='purple'>**Does a JSON row missing `city` fail the contract check?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expected: `False` because `city` is absent.

```python
row = {"seller_id": "SHOP-A", "shipping_fee_rupees": 499}
ok = all(k in row for k in contract["required"])
print(ok)
```

**Output**

```
False
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** Builds a row missing `city` even though fee is present.
- **Line 2** Checks every required name before the widget writes checkout values.

> <font color='green'>**Result**</font> Contract validation catches incomplete structured rows early.

### <font color='green'>Extending it: merge a repaired row for the widget</font>

> <font color='purple'>**Can we fill missing city from the fallback and mark the row loadable?**</font>

```python
if not ok:
    row["city"] = contract["fallback"]["city"]
print(row["city"], all(k in row for k in contract["required"]))
```

**Output**

```
unknown True
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1–2** Apply the documented fallback city when validation fails.
- **Line 3** Shows the row now satisfies the required key list.

> <font color='green'>**Result**</font> Fallback plus validation beats stopping the **120** row job on one blank field.

<p align="center"><img src="images/05_seller_a_closing_structured_ready.png" alt="Bar chart showing JSON-only schema call and fallback dict stages ready for Seller A SHOP-A closing" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** A structured-output contract for the quote widget should name what?

**Options:**
- A) Required response fields and fallback values when keys are missing
- B) The CSS colour of the Delhivery landing page
- C) The random seed inside matplotlib
- D) The SQL primary key of a warehouse table

**Correct Answer:** A

**Explanation:**
- **A)** Contracts document required keys and safe defaults.
- **B)** Page styling is unrelated to parser agreements.
- **C)** Plot seeds do not govern model output.
- **D)** SQL keys belong to database sessions, not this Colab desk.

---
## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did Rohit's ₹0 bug need JSON-only bodies plus contracts, not another regex on prose?**</font>

Yes. **18** rows broke on prose wrapping; JSON-only prompts, schema calls, and written fallbacks align the model with the same dictionary shapes you practiced in the Dictionaries session.

> <font color="red">**🎯 Instructor Note**</font> Poll reveal: parsers should read **JSON**, not prose wrappers.

```python
ready = {"json_only": True, "schema": True, "contract": True}
print(sum(ready.values()), len(ready))
```

**Output**

```
3 3
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** Tracks the three mitigations enabled after lecture fixes.
- **Line 2** Confirms all three flags are true before Monday's **120** row push.

> <font color='green'>**Result**</font> Seller A can rerun the quote batch without silent zero fees.

### <font color='green'>Outcome</font>

| Stage | Risk on **120** rows | Mitigation |
|:--|:--|:--|
| Prompt mode | Wrong sum across **4** zones | Step-by-step when math is multi-row |
| Body shape | Prose hides digits (**18** zeros) | JSON-only instructions |
| API call | Extra keys or missing intent | `response_schema` on `chat` |
| Loader | KeyError mid-batch | Contract with `.get` fallbacks |

> <font color='green'>**Therefore,**</font> Pick reasoning mode with token cost in mind, forbid prose around fees, pass a schema on the request, and document required fields plus fallbacks before the checkout parser ships.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Explain why step-by-step prompting improves accuracy on multi-step problems | Steps surface zone reads before quoting **1840** rupees. |
| Select between chain-of-thought and direct prompting, justifying by the reasoning steps and token cost | Chain-of-thought trades about **3** token units for safer sums. |
| Format a prompt so the response returns as JSON with no surrounding prose | JSON-only bodies parse with `json.loads` into dictionaries. |
| Construct a JSON schema describing the fields a model response must return | Schema dicts list required keys like `seller_id` and fee fields. |
| Configure an API call to return output conforming to a supplied schema | `response_schema` constrains intent labels such as `express_quote`. |
| Design a structured-output contract naming required fields and fallback behaviour | Contracts pair required keys with `.get` fallbacks like fee **0**. |
| **Practical value** | Seller A SHOP-A checkout reads stable JSON rows instead of regex on friendly shipping prose. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
