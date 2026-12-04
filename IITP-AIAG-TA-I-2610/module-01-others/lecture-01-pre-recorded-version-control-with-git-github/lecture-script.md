# <font color='#1d4ed8'>Lecture Script: [Pre-recorded] Version Control with Git & GitHub</font>

---

## <font color='blue'>Agenda</font>

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Why version control | Explain why an API key must never be hard-coded in a script or notebook | 25 |
| 2 | Init, identity, add | Configure a local repository with git init and the identity used for commit authorship<br>Apply git add to stage only the files that belong in the next commit | 30 |
| 3 | Commit messages | Write a commit message that states what changed and why | 30 |
| 4 | Ignore, remote, push | Configure a .gitignore that excludes secrets, environments and generated files<br>Configure a remote and push a local branch to GitHub for the first time | 25 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> This is a **pre-recorded** walkthrough. Learners pause the video, run each command locally, then resume.

---

## <font color='blue'>Scenario</font>

| Risk | What goes wrong without Git |
|:--|:--|
| Notebook folder | `final_v3_real.ipynb` copies pile up |
| Colab API key | A key pushed to GitHub must be rotated |
| Team review | Mentors cannot see what changed in your capstone |

> <font color="red">**🎯 Instructor Note**</font> All commands assume a course project folder on the learner laptop. Company names are framing only.

---

## <font color='blue'>Problem Statement</font>

A learner pasted a Colab API key into a notebook and emailed the zip to a friend. Another learner overwrote the only good copy of the Seller A cleaning notebook. The mentor could not tell which file was current.

> <font color='purple'>**How do Git commits, .gitignore, and GitHub remotes keep notebooks safe and shareable?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll (async chat): "Should `.env` be committed? **yes**, **no**." Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

Terminal **git** and a **GitHub** empty repository. No Colab code cells are required today.

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | environment variables | Keep keys out of files |
| 2 | `git init`, `git config`, `git add` | Start repo and stage |
| 3 | `git commit -m` | Save a snapshot with why |
| 4 | `.gitignore`, `git remote`, `git push` | Ignore secrets; publish branch |

---

## <font color='blue'>How: Walking Through the Course Repo</font>

```mermaid
flowchart LR
    A["Topic 1<br>Secrets<br>policy"] --> B["Topic 2<br>Init and<br>stage"]
    B --> C["Topic 3<br>Commit<br>message"]
    C --> D["Topic 4<br>Ignore and<br>push"]
    D --> E["Closing<br>Remote<br>ready"]
    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Why Version Control</font> `25 min`

> <font color='purple'>**Why is a key in a notebook worse than a key in an environment variable?**</font>

### <font color='green'>Example: secret policy table</font>

| Do | Do not |
|:--|:--|
| Store keys in Colab secrets or a local `.env` ignored by Git | Paste keys into committed notebooks |
| Rotate a key if it ever touched GitHub | Hope nobody noticed the push |

### <font color='purple'>Quiz 1</font>

**Question:** Hard-coded API keys in repos are risky because?

**Options:**
- A) Anyone with clone access may read them
- B) They speed up plots
- C) Git deletes them automatically
- D) pandas requires them

**Correct Answer:** A

**Explanation:**
- **A)** Correct: history keeps secrets even after deletion.
- **B)** Wrong: keys are not performance tools.
- **C)** Wrong: Git retains history.
- **D)** Wrong: pandas does not require keys in code.

---

## <font color='blue'>Topic 2: Init, Identity, Add</font> `30 min`

> <font color='purple'>**What happens before the first commit?**</font>

### <font color='green'>Example: command sequence</font>

```text
git init
git config user.name "Your Name"
git config user.email "you@example.com"
git add lecture-script.md data/
```

**Output**

```
Initialized empty Git repository...
```

#### <font color='#c2410c'>Logic Explanation</font>

- `git init` creates the hidden `.git` folder.
- `user.name` and `user.email` label every commit.
- `git add` stages only the paths you list.

### <font color='purple'>Quiz 2</font>

**Question:** `git add notebooks/` stages?

**Options:**
- A) Only paths under notebooks
- B) Every file on the laptop
- C) Only remote files
- D) Only `.gitignore`

**Correct Answer:** A

**Explanation:**
- **A)** Correct: paths limit the stage set.
- **B)** Wrong: add is path-scoped.
- **C)** Wrong: remotes are separate.
- **D)** Wrong: ignore file is not auto-staged.

---

## <font color='blue'>Topic 3: Commit Messages</font> `30 min`

> <font color='purple'>**What belongs in the subject line?**</font>

### <font color='green'>Example: good message</font>

```text
git commit -m "Add Seller A listings clean notebook; fix price dtype"
```

#### <font color='#c2410c'>Logic Explanation</font>

- State **what** changed (notebook added) and **why** (dtype fix).
- One commit should be one logical snapshot.

### <font color='purple'>Quiz 3</font>

**Question:** Which message is stronger?

**Options:**
- A) "fix"
- B) "Update pandas notebook after price dtype fix"
- C) "asdfasdf"
- D) "123"

**Correct Answer:** B

**Explanation:**
- **B)** Correct: names the artefact and reason.
- **A)** Wrong: too vague.
- **C)** Wrong: not descriptive.
- **D)** Wrong: not descriptive.

---

## <font color='blue'>Topic 4: Ignore, Remote, Push</font> `25 min`

> <font color='purple'>**What must never enter the first push?**</font>

### <font color='green'>Example: .gitignore lines</font>

```text
.env
.venv/
__pycache__/
.DS_Store
```

```text
git remote add origin https://github.com/you/iitp-aiag-notebooks.git
git push -u origin main
```

### <font color='purple'>Quiz 4</font>

**Question:** `.gitignore` stops Git from tracking?

**Options:**
- A) Listed patterns
- B) Already pushed secrets
- C) Mentor feedback
- D) Your CPU speed

**Correct Answer:** A

**Explanation:**
- **A)** Correct: ignore applies to future adds.
- **B)** Wrong: history may still hold old secrets.
- **C)** Wrong: feedback is separate.
- **D)** Wrong: unrelated.

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='green'>**Therefore,**</font> keep keys out of files, commit small logical snapshots, ignore secrets and env folders, then push `main` to GitHub once.

> <font color="red">**🎯 Instructor Note**</font> Poll answer: **no** — never commit `.env`.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Explain why an API key must never be hard-coded in a script or notebook | Use secrets; rotate if leaked |
| Configure a local repository with git init and the identity used for commit authorship | `init` + `user.name` / `user.email` |
| Apply git add to stage only the files that belong in the next commit | Path-scoped `git add` |
| Write a commit message that states what changed and why | Verb + artefact + reason |
| Configure a .gitignore that excludes secrets, environments and generated files | `.env`, `.venv`, caches |
| Configure a remote and push a local branch to GitHub for the first time | `remote add` + `push -u` |
| **Practical value** | Seller A notebooks become reviewable without email zips |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.