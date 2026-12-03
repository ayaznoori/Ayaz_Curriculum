# <font color='#1d4ed8'>Lecture Script: Python Practice: Error Handling and Paginated API Data</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Catch bad reads | Handle errors with try and except so a script keeps running when a request or value fails | 32 |
| 2 | Walk every page | Loop through a paginated API to collect every page of results | 30 |
| 3 | Flatten one table | Combine the collected pages into one dataset ready for analysis | 28 |
| 4 | Practice on two stops | Solve practice problems that combine loops, functions, lists, and dictionaries | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 1 on status codes and ValueError; Topic 2 on the while loop with has_next; Topic 4 reuses fetch_stop.

---
## <font color='blue'>Scenario</font>

The IIT hostel commute desk pulls shuttle rows for stop **ST04** at the main gate.

- **120** departures in `data/bus_departures.csv` (same shuttle catalog as session 4.1)
- The practice service on `http://127.0.0.1:18766` now returns **pages** of three rows
- Upload the full **`data/`** folder to Colab before Topic 1

> <font color="red">**🎯 Instructor Note**</font> The setting is a campus gate board only; numbers are invented for teaching. Run `boot_background()` from `data/mock_bus_api.py` once per notebook.

---

## <font color='blue'>Problem Statement</font>

During rains, intern Kiran refreshed stop **ST04** in Colab. Page one looked fine. On page two the notebook stopped with a traceback because a helper tried `int("next")` on the page counter. The hostel desk showed only three buses while eight were live.

> <font color='purple'>**How do you keep paging shuttle rows when a request or value fails, then merge every page into one clean list?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "After a 401 from a bad key, should you still append rows to the combined list? Options: **yes always**, **no skip that page**, **restart the kernel**." Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

Everything runs in **Google Colab** with **`requests`** or the local **`route_get`** helper from **`data/mock_bus_api.py`**, plus **`try` / `except`**.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | try, except, status code | Read errors without killing the whole notebook |
| 2 | page, page_size, has_next | Ask for one page at a time until has_next is false |
| 3 | extend, for loop | Grow one Python list from every page |
| 4 | def, dict summary | Reuse fetch logic for two stop codes |

---
## <font color='blue'>How: Walking Through the Hostel Gate Shuttle Desk</font>

```mermaid
flowchart LR
    A["Topic 1<br>Catch bad reads"] --> B["Topic 2<br>Walk every page"]
    B --> C["Topic 3<br>Flatten one table"]
    C --> D["Topic 4<br>Practice on two stops"]
    D --> E["Closing<br>Ready rows"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Catch Bad Reads</font> `32 min`

> <font color='purple'>**Last session you sent GET with a bus key and read JSON. What should happen when the key fails or a cell passes text into `int()`?**</font>

### <font color='green'>Example: read 401 without crashing</font>

> <font color='purple'>**What status appears when the key is wrong?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expected: `401 missing_or_bad_key`.

```python
import sys
sys.path.insert(0, "data")
from mock_bus_api import route_get, VALID_KEY as KEY
code, body = route_get("/v1/stops/ST04/departures", {"X-Bus-Key": "wrong"}, {})
print(code, body.get("error"))
```

**Output**

```
401 missing_or_bad_key
```

#### <font color='#c2410c'>Code Explanation</font>

- Line 3 `route_get` mirrors the paginated practice service without HTTP.
- Line 4 sends a wrong key in the header dict.
- Line 5 prints status **401** and the error string.

> <font color='green'>**Result**</font> The notebook stayed alive and reported **401**, not live rows.

<p align="center"><img src="images/01_st04_eta_bar.png" alt="01 st04 eta bar.png" width="900"></p>

### <font color='green'>Extending it: catch ValueError on page text</font>

> <font color='purple'>**What happens when page text is not a number?**</font>

```python
try:
    page = int("three")
except ValueError:
    print("bad_page_skip")
else:
    print("ok", page)
```

**Output**

```
bad_page_skip
```

> <font color='green'>**Result**</font> The except branch ran, so the loop can continue with a safe default page number.

<p align="center"><img src="images/03_error_types_bar.png" alt="03 error types bar.png" width="900"></p>

### <font color='purple'>Quiz 1</font>

**Question:** A GET returns status **401**. What should the next line do before you trust rows?

**Options:**
- A) Append `r.json()['departures']` to the master list
- B) Print the status and skip adding rows for that call
- C) Call `int(r.text)` on the HTML body
- D) Delete `data/` and re-upload

**Correct Answer:** B

**Explanation:**
- **A)** Status **401** means the server refused the key; rows are not trustworthy.
- **B)** Checking status before append is the safe pattern today.
- **C)** The response body is JSON here, not HTML, but still not bus rows.
- **D)** Re-uploading files does not fix a wrong key in the cell.
## <font color='blue'>Topic 2: Walk Every Page</font> `30 min`

> <font color='purple'>**The desk wants all eight ST04 rows but the service sends three per page. How do you ask for the next slice?**</font>

### <font color='green'>Example: first page metadata</font>

> <font color='purple'>**How many rows arrive on page one when page_size is 3?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expected: `1 3 3 True`.

```python
code, b = route_get("/v1/stops/ST04/departures", {"X-Bus-Key": KEY}, {"page": 1, "page_size": 3})
print(b["page"], b["total_pages"], len(b["departures"]), b["has_next"])
```

**Output**

```
1 3 3 True
```

#### <font color='#c2410c'>Code Explanation</font>

- Line 4 params set `page` and `page_size` for pagination.
- Line 5 `b['total_pages']` is 3 because ST04 has eight rows at size three.
- Line 6 `has_next` True means another GET is needed.

> <font color='green'>**Result**</font> Page one delivered three rows and signalled more pages.

<p align="center"><img src="images/02_pages_fetched_bar.png" alt="02 pages fetched bar.png" width="900"></p>

### <font color='green'>Extending it: while loop through has_next</font>

> <font color='purple'>**How many rows are collected after three pages?**</font>

```python
all_rows, page = [], 1
while True:
    _, b = route_get("/v1/stops/ST04/departures", {"X-Bus-Key": KEY}, {"page": page, "page_size": 3})
    all_rows.extend(b["departures"])
    if not b["has_next"]: break
    page += 1
print(page, len(all_rows), b["total_count"])
```

**Output**

```
3 8 8
```

> <font color='green'>**Result**</font> Eight rows match the catalog count for ST04.

### <font color='purple'>Quiz 2</font>

**Question:** Which loop condition best matches paging until the server says stop?

**Options:**
- A) `while page < 999`
- B) `while b['has_next']`
- C) `for _ in all_rows`
- D) `while True` with a `break` when `has_next` is false

**Correct Answer:** D

**Explanation:**
- **A)** A huge fixed upper bound may do extra empty calls.
- **B)** `has_next` alone is not defined until after each GET.
- **C)** Iterating collected rows does not fetch new pages.
- **D)** Read `has_next` after each response, then `break` when it is false.
## <font color='blue'>Topic 3: Flatten One Table</font> `28 min`

> <font color='purple'>**You have eight dicts in `all_rows`. How do you drop cancelled buses and keep trip, route, and eta?**</font>

### <font color='green'>Example: usable dict rows</font>

> <font color='purple'>**How many buses stay after skipping cancelled status?**</font>

```python
usable = []
for item in all_rows:
    if item.get("status") == "cancelled":
        continue
    usable.append({"trip": item["trip_id"], "eta": item["eta_min"], "route": item["route_name"]})
print("usable", len(usable))
print(usable[0])
```

**Output**

```
usable 7
{'trip': 'T041', 'eta': 4, 'route': 'V-500'}
```

#### <font color='#c2410c'>Code Explanation</font>

- Line 2 walks every merged departure dict.
- Line 3 `continue` skips cancelled rows.
- Lines 4 to 6 build a flat dict list for charts.

> <font color='green'>**Result**</font> Seven rows are ready for a mean wait time.

<p align="center"><img src="images/04_usable_rows_bar.png" alt="04 usable rows bar.png" width="900"></p>

### <font color='green'>Extending it: mean eta across usable rows</font>

> <font color='purple'>**What is the mean eta across the seven kept rows?**</font>

```python
etas = [row["eta"] for row in usable]
mean_eta = round(sum(etas) / len(etas), 1)
print("mean_eta", mean_eta)
```

**Output**

```
mean_eta 16.1
```

> <font color='green'>**Result**</font> One list comprehension feeds a single mean for the gate board.

<p align="center"><img src="images/05_total_collected_bar.png" alt="05 total collected bar.png" width="900"></p>

### <font color='purple'>Quiz 3</font>

**Question:** You merged three pages into `all_rows`. What is the clean next step before a chart?

**Options:**
- A) Loop, pick fields, append small dicts to `usable`
- B) Print only `page` and stop
- C) Divide `total_pages` by `page_size`
- D) Convert `has_next` to a string

**Correct Answer:** A

**Explanation:**
- **A)** Flat dicts match what loops and charts expect.
- **B)** Page numbers are metadata, not rider-facing rows.
- **C)** Division does not reshape departures.
- **D)** Boolean flags are not row data.
## <font color='blue'>Topic 4: Practice on Two Stops</font> `20 min`

> <font color='purple'>**Can one function return all rows for any stop code and a dict summarise counts?**</font>

### <font color='green'>Example: fetch_stop helper</font>

> <font color='purple'>**How many rows live at ST03 versus ST04?**</font>

```python
def fetch_stop(stop_id):
    out, page = [], 1
    while True:
        code, b = route_get(f"/v1/stops/{stop_id}/departures", {"X-Bus-Key": KEY}, {"page": page, "page_size": 3})
        if code != 200: return out
        out.extend(b["departures"])
        if not b["has_next"]: break
        page += 1
    return out
print("ST03", len(fetch_stop("ST03")), "ST04", len(fetch_stop("ST04")))
```

**Output**

```
ST03 9 ST04 8
```

#### <font color='#c2410c'>Code Explanation</font>

- Lines 1 to 9 wrap the paging loop in one function.
- Line 10 calls the helper twice and prints counts.

> <font color='green'>**Result**</font> Two stops are summarised without rewriting the paging loop.

<p align="center"><img src="images/06_route_mix_bar.png" alt="06 route mix bar.png" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** Which structure best holds counts for ST03 and ST04 after paging?

**Options:**
- A) A dict mapping stop code to row count
- B) A single integer equal to page_size
- C) The string `has_next`
- D) One tuple with no labels

**Correct Answer:** A

**Explanation:**
- **A)** Named keys make the summary readable in Colab output.
- **B)** Page size is a request setting, not a per-stop total.
- **C)** A boolean flag is not a count table.
- **D)** Unlabelled tuples are harder to read than dict keys.
## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did Kiran need every page and a safe path when values fail?**</font>

Yes. Topic 1 kept the notebook alive on **401** and bad `int()` input. Topics 2 and 3 merged eight ST04 rows and seven usable buses.

> <font color="red">**🎯 Instructor Note**</font> Poll answer: **no skip that page** for bad keys; do not append untrusted rows.

```python
summary = {"ST03": len(fetch_stop("ST03")), "ST04": len(fetch_stop("ST04"))}
for code in sorted(summary):
    print(code, summary[code])
```

**Output**

```
ST03 9
ST04 8
```

#### <font color='#c2410c'>Code Explanation</font>

- Lines 1 to 2 build a dict from the helper in Topic 4.
- Line 3 prints sorted stop codes for the desk log.

### <font color='green'>Outcome</font>

| | Stop at three rows | All pages merged |
|:--|:-:|:-:|
| Gate board complete | No | Yes |
| Survives bad key read | No | Yes |

> <font color='green'>**Therefore,**</font> Kiran should page with `has_next`, merge into one list, flatten to `usable`, and wrap the loop in `fetch_stop` for other gates.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Handle errors with try and except so a script keeps running when a request or value fails | `try` / `except` and status checks let the notebook continue after bad keys or bad casts. |
| Loop through a paginated API to collect every page of results | A `while` loop with `page` and `has_next` walks every page at ST04. |
| Combine the collected pages into one dataset ready for analysis | `extend` plus a flatten loop builds `usable` rows for analysis. |
| Solve practice problems that combine loops, functions, lists, and dictionaries | `fetch_stop` and a summary dict practise loops, functions, lists, and dictionaries together. |
| **Practical value** | Hostel commute desks can copy the same paging pattern as live bus apps—without stopping at the first error. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
