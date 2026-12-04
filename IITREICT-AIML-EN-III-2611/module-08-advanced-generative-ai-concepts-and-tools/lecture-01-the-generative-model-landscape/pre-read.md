## <span style="color:#2F7DDE">The Generative Model Landscape</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>The Generative Model Landscape"]
  Q["<b>The Big Question</b><br/><i>Which model family fits merchant tasks—and which ones need your notebook for exact counts?</i>"]
  CV["<b>Course use case</b><br/>Tag <b>120</b> invented Razorpay-style AI routes as generative or predictive, map <b>GPT</b>, <b>Gemini</b>, and <b>Llama</b>, and watch a toy next-word step on FAQ lines"]
  RL["<b>Real-world example</b><br/>Your phone keyboard suggests the next word while you text a friend—it guesses language, it does not run a spreadsheet total"]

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

Have you ever watched a chat bot draft a polite reply while a separate dashboard still shows yesterday’s settlement delay score?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Separate**</span> **generative** routes that create text from **predictive** models that score tabular rows.
- <span style="color:#D9660B">**Compare**</span> **foundation models** such as **GPT**, **Gemini**, and **Llama** on text, image, and open versus closed access.
- <span style="color:#D9660B">**Describe**</span> how a large language model picks likely next words from patterns in training text.
- <span style="color:#D9660B">**Judge**</span> when an LLM helps an analyst draft and when only **pandas** counts are safe.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Generative AI; Foundation Models; GPT; Gemini; Llama; Capabilities and Limits.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

You already trained **supervised** models with labels, used **ChatGPT**, **Claude**, or **Gemini** as analysis co-pilots, and clustered behaviour without targets. Merchant desks now mix both worlds in one inbox.

<span style="color:#D9660B">**Generative models**</span> draft language or multimodal hints. **Predictive machine learning** still owns numeric scores from structured rows.

> <span style="color:#2F7DDE">**Think about it:**</span> If settlement-delay scores came from a chat draft instead of a trained pipeline, which merchants might get the wrong hold message?

---

### <span style="color:#2F7DDE">Merchant Route Log Snapshot</span>

Risk lead Arjun reviews **120** invented AI routing rows: task type, vendor tag, modality, and whether finance needs an **exact row count** before sign-off. He must not treat a fluent paragraph as a ledger total.

Bring **Google Colab**, upload `data/razorpay_merchant_ai_requests.csv`, and keep **pandas** ready for the rows chat cannot count for you.

---

### <span style="color:#2F7DDE">Warm-Up Questions</span>

1. Which tasks in Arjun’s log **create new wording** instead of predicting a numeric label?
2. Why might **Llama** show up beside **GPT** and **Gemini** on the same desk?
3. When finance asks “how many settlement holds yesterday,” should the mentor trust chat or a notebook cell?

We answer these live with runnable Colab cells and charts tied to the same numbers.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> When a merchant asks for both a **delay risk score** and a **polite email draft**, which model families should Arjun route first—and where must the analyst keep counting rows by hand?