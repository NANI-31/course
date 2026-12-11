# Quantitative & Tracing Test — Prompt Engineering & Reasoning (50 Questions)

> **Topic:** Prompt Engineering & Reasoning | **Format:** Quantitative Calculations, Formula Applications & Execution Tracing | **Total Questions:** 50

---

### 1. Question

```python
# Notebook Cell 4 recorded usage
usage = {
    "prompt_tokens": 14,
    "completion_tokens": 7,
    "total_tokens": 21,
    "cost": 6.3e-06,
    "cost_details": {
        "upstream_inference_cost": 6.3e-06,
        "upstream_inference_prompt_cost": 2.1e-06,
        "upstream_inference_completions_cost": 4.2e-06,
    },
}
```

Using Notebook Cell 4's `usage` record above, what is the input prompt token rate in USD per 1,000,000 prompt tokens? (Enter a decimal rounded to 2 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `0.15`

#### Explanations:
- **Step 1:** From `cost_details`, `14` prompt tokens cost `2.1e-06` USD.
- **Step 2:** Cost per single input token = `2.1e-06 / 14 = 1.5e-07` USD.
- **Step 3:** Multiply by `1,000,000`: `1.5e-07 × 1,000,000 = 0.15` USD per 1M input tokens.

</details>

---

### 2. Question

```python
# Notebook Cell 11 recorded usage
"usage": {
    "prompt_tokens": 13,
    "completion_tokens": 7,
    "total_tokens": 20,
    "cost": 6.15e-06,
    "cost_details": {
        "upstream_inference_cost": 6.15e-06,
        "upstream_inference_prompt_cost": 1.95e-06,
        "upstream_inference_completions_cost": 4.2e-06
    }
}
```

In Notebook Cell 11, verify `cost - upstream_inference_prompt_cost` and the resulting per-token completion price in USD.

- [ ] **A.** `4.2e-06` USD total completion cost, or `6.0e-07` USD per completion token
- [ ] **B.** `4.2e-06` USD total completion cost, or `1.5e-07` USD per completion token
- [ ] **C.** `1.95e-06` USD total completion cost, or `3.0e-07` USD per completion token
- [ ] **D.** `6.15e-06` USD total completion cost, or `8.8e-07` USD per completion token

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `6.15e-06 − 1.95e-06 = 4.2e-06` USD for `7` completion tokens, giving `4.2e-06 / 7 = 6.0e-07` USD per completion token.
- **Option B (Incorrect):** `1.5e-07` USD is the *prompt* token price (`1.95e-06 / 13`), not the completion token price.
- **Option C (Incorrect):** `1.95e-06` is the prompt cost, not the completion cost.
- **Option D (Incorrect):** `6.15e-06` is the combined cost of prompt + completion tokens.

</details>

---

### 3. Question

In Notebook Cell 16, `prompt_tokens` is `13` (`1.95e-06` USD) and `completion_tokens` is `15` (`9.0e-06` USD) due to `max_tokens: 15`. What are `total_tokens` and total `cost` in USD?

- [ ] **A.** `total_tokens = 28`, `cost = 1.095e-05` USD
- [ ] **B.** `total_tokens = 28`, `cost = 1.095e-06` USD
- [ ] **C.** `total_tokens = 15`, `cost = 9.0e-06` USD
- [ ] **D.** `total_tokens = 30`, `cost = 1.195e-05` USD

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `13 + 15 = 28` tokens, and `1.95e-06 + 9.0e-06 = 10.95e-06 = 1.095e-05` USD—matching Cell 16's recorded output exactly.
- **Option B (Incorrect):** Off by a factor of 10 (`1.095e-06` is smaller than `9.0e-06` alone).
- **Option C (Incorrect):** Counts only `completion_tokens` and omits `prompt_tokens`.
- **Option D (Incorrect):** Misadds `13 + 15` as `30`.

</details>

---

### 4. Question

A Chain-of-Thought call sends `200` input tokens (at `USD 0.15` per `1M` tokens) and generates `350` output tokens (at `USD 0.60` per `1M` tokens). What is the total cost in USD for `10,000` such CoT calls? (Enter a decimal rounded to 2 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `2.40`

#### Explanations:
- **Step 1 (Input cost per call):** `200 × (0.15 / 1,000,000) = 0.00003` USD.
- **Step 2 (Output cost per call):** `350 × (0.60 / 1,000,000) = 0.00021` USD.
- **Step 3 (Total cost per call):** `0.00003 + 0.00021 = 0.00024` USD.
- **Step 4 (`10,000` calls):** `10,000 × 0.00024 = 2.40` USD.

</details>

---

### 5. Question

A balanced few-shot ticket classifier has `3` target classes (`LOW`, `MEDIUM`, `HIGH`) and includes `k = 3` worked examples per class. How many total examples are inside the prompt, and how does this compare to `video_summary.md`'s diminishing-returns bound?

- [ ] **A.** `9` examples total, which stays below the `10`-example diminishing-returns threshold
- [ ] **B.** `6` examples total, exceeding the `5`-example maximum hard limit
- [ ] **C.** `3` examples total, violating class balance
- [ ] **D.** `12` examples total, exceeding the `10`-example threshold

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `k × classes = 3 × 3 = 9` examples, which is balanced across all 3 classes and within the `1–10` example range from the Notes and `video_summary.md`.
- **Option B (Incorrect):** `3 × 3 = 9`, not `6`, and `5` is the typical sweet spot, not a hard cap (`10` is where returns diminish).
- **Option C (Incorrect):** `3` examples would be `k = 1` per class, not `k = 3`.
- **Option D (Incorrect):** `12` would correspond to `4` classes or `k = 4`.

</details>

---

### 6. Question

A router classifies tickets into `4` balanced categories (`Billing`, `Technical`, `Account`, `Other`). What is the maximum total number of balanced few-shot examples (equal `k` per category) you can include without exceeding the `10`-example diminishing-returns threshold from the Notes and `video_summary.md`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `8`

#### Explanations:
- **Step 1:** Balanced examples across `4` classes must equal `4 × k` for positive integer `k`.
- **Step 2:** Testing `k`: `k = 1 -> 4`, `k = 2 -> 8` (`≤ 10`), `k = 3 -> 12` (`> 10`).
- **Step 3:** Thus the maximum balanced count `≤ 10` is `8` total examples (`2` per class).

</details>

---

### 7. Question

A zero-shot classification prompt takes `65` input tokens. Adding `5` few-shot examples at `55` tokens each produces a few-shot prompt. How many extra input tokens does the few-shot prompt add, and by what factor does input prompt length grow?

- [ ] **A.** `+275` extra tokens (`340` total, `5.23×` longer)
- [ ] **B.** `+55` extra tokens (`120` total, `1.85×` longer)
- [ ] **C.** `+340` extra tokens (`405` total, `6.23×` longer)
- [ ] **D.** `+220` extra tokens (`285` total, `4.38×` longer)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `5 × 55 = 275` extra tokens; total = `65 + 275 = 340` tokens; growth factor = `340 / 65 = 5.2307... ≈ 5.23×`.
- **Option B (Incorrect):** Adds only `1` example (`55` tokens) instead of `5`.
- **Option C (Incorrect):** Adds `340` on top of `65`, double-counting the base `65` tokens.
- **Option D (Incorrect):** Corresponds to `4` examples (`4 × 55 = 220`), not `5`.

</details>

---

### 8. Question

In the Notes, zero-shot urgency testing scored `4/5` (`80%`). If a larger representative test suite contains `40` cases and a prompt achieves `85%` accuracy, how many test cases failed? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `6`

#### Explanations:
- **Step 1 (Correct count):** `40 × 0.85 = 34` passing cases.
- **Step 2 (Failed count):** `40 − 34 = 6` failed cases (equivalently `40 × 0.15 = 6`).

</details>

---

### 9. Question

For a `40`-case evaluation of the `HIGH` urgency class (`video_summary.md` Section 6 metrics), the confusion counts are `TP = 12`, `FP = 4`, `FN = 2`, and `TN = 22`. What is Precision for the `HIGH` class?

- [ ] **A.** `75.00%` (`12 / 16`)
- [ ] **B.** `85.71%` (`12 / 14`)
- [ ] **C.** `85.00%` (`34 / 40`)
- [ ] **D.** `30.00%` (`12 / 40`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `Precision = TP / (TP + FP) = 12 / (12 + 4) = 12 / 16 = 0.75 = 75.00%`.
- **Option B (Incorrect):** `12 / (12 + 2) = 85.71%` is Recall, not Precision.
- **Option C (Incorrect):** `(12 + 22) / 40 = 85.00%` is overall Accuracy.
- **Option D (Incorrect):** `12 / 40` divides true positives by total dataset size instead of predicted positives.

</details>

---

### 10. Question

Using the same `40`-case evaluation (`TP = 12`, `FP = 4`, `FN = 2`, `TN = 22`), what is Recall for the `HIGH` class?

- [ ] **A.** `85.71%` (`12 / 14`)
- [ ] **B.** `75.00%` (`12 / 16`)
- [ ] **C.** `60.00%` (`12 / 20`)
- [ ] **D.** `90.91%` (`20 / 22`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `Recall = TP / (TP + FN) = 12 / (12 + 2) = 12 / 14 = 0.85714... ≈ 85.71%`.
- **Option B (Incorrect):** `12 / 16 = 75.00%` is Precision.
- **Option C (Incorrect):** Uses an arbitrary denominator `20`.
- **Option D (Incorrect):** Does not follow the Recall formula `TP / (TP + FN)`.

</details>

---

### 11. Question

If a ticket urgency classifier achieves `Precision = 0.80` (`80%`) and `Recall = 0.60` (`60%`) for the `HIGH` class, which statements about its F1 Score (`video_summary.md` Section 6) are exact?

- [ ] **A.** `F1 = 2 × (0.80 × 0.60) / (0.80 + 0.60) = 0.96 / 1.40 ≈ 68.57%`
- [ ] **B.** Its F1 Score (`68.57%`) is strictly lower than the simple arithmetic mean (`70.00%`) because the harmonic mean penalizes imbalance between Precision and Recall
- [ ] **C.** `F1 = (0.80 + 0.60) / 2 = 70.00%`
- [ ] **D.** `F1 = 0.80 × 0.60 = 48.00%`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** Harmonic mean formula gives `2 × 0.48 / 1.40 = 0.96 / 1.40 = 0.68571... ≈ 68.57%`.
- **Option B (Correct):** Harmonic mean of two unequal positive numbers is always strictly less than their arithmetic mean (`68.57% < 70.00%`).
- **Option C (Incorrect):** `(P + R) / 2` is the arithmetic mean, not F1 Score.
- **Option D (Incorrect):** `P × R` is not the F1 Score formula.

</details>

---

### 12. Question

A winter coat costs `USD 150`. It is marked `20%` off, receives an additional `10%` loyalty discount on the sale price, and then `5%` sales tax is added. Using Pre-Read Section C's sequential Chain-of-Thought calculation, what is the final price in USD? (Enter a decimal rounded to 2 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `113.40`

#### Explanations:
- **Step 1 (after 20% off):** `150 × (1 − 0.20) = 120.00` USD.
- **Step 2 (after additional 10% off):** `120.00 × (1 − 0.10) = 108.00` USD.
- **Step 3 (after 5% sales tax):** `108.00 × (1 + 0.05) = 113.40` USD.

</details>

---

### 13. Question

Following the Notes' apple-inventory CoT structure: a store starts with `160` apples, sells `25%` of them in the morning, and then sells `55` more in the afternoon. How many apples remain?

- [ ] **A.** `65` (`40` sold in morning, `120` after morning, `65` left)
- [ ] **B.** `80` (`160 − 25 − 55`)
- [ ] **C.** `75` (`160 − 30 − 55`)
- [ ] **D.** `55` (`160 − 50 − 55`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `25%` of `160 = 40` apples sold in morning -> `160 − 40 = 120` left -> `120 − 55 = 65` apples remaining.
- **Option B (Incorrect):** Mistakenly subtracts `25` apples instead of `25%` of `160`.
- **Option C (Incorrect):** Uses `30` instead of `40` (`0.25 × 160 = 40`).
- **Option D (Incorrect):** Uses `50` instead of `40`.

</details>

---

### 14. Question

Following Notebook Cell 27's train CoT structure: a train travels `70 km` in the first hour and then increases its speed by `15 km/h` for the next `3` hours. What is the total distance traveled?

- [ ] **A.** `325 km` (`70 + 85 × 3`)
- [ ] **B.** `115 km` (`70 + 15 × 3`)
- [ ] **C.** `255 km` (`85 × 3`, omitting the first hour)
- [ ] **D.** `280 km` (`70 × 4`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Hour 1 = `70 km`; new speed = `70 + 15 = 85 km/h`; next 3 hours = `85 × 3 = 255 km`; total = `70 + 255 = 325 km`.
- **Option B (Incorrect):** Multiplies the speed *increase* (`15 km/h`) instead of the new speed (`85 km/h`).
- **Option C (Incorrect):** Forgets to add the `70 km` traveled during hour 1.
- **Option D (Incorrect):** Ignores the `+15 km/h` speed increase.

</details>

---

### 15. Question

```python
if response.status_code == 429:
    wait_seconds = 2 ** attempt
    time.sleep(wait_seconds)
```

In Notebook Cell 15's `call_with_retry`, what exact value does `wait_seconds` take when `attempt == 2` (the 3rd try, 0-indexed)?

- [ ] **A.** `4` seconds
- [ ] **B.** `2` seconds
- [ ] **C.** `8` seconds
- [ ] **D.** `6` seconds

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `2 ** 2 = 4` seconds (`attempt = 0 -> 1s`, `attempt = 1 -> 2s`, `attempt = 2 -> 4s`).
- **Option B (Incorrect):** `2` seconds occurs at `attempt == 1`.
- **Option C (Incorrect):** `8` seconds occurs at `attempt == 3`.
- **Option D (Incorrect):** Backoff uses powers of `2` (`2 ** attempt`), not `2 * (attempt + 1)`.

</details>

---

### 16. Question

```python
OPENROUTER_API_KEY = "sk-or-v1-9988776655443322"
masked = OPENROUTER_API_KEY[:8] + "..."
```

In Notebook Cell 0's key-masking expression above, what is `len(masked)`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `11`

#### Explanations:
- **Step 1:** `OPENROUTER_API_KEY[:8]` extracts `"sk-or-v1"` (`8` characters).
- **Step 2:** Concatenating `"..."` (`3` characters) yields `"sk-or-v1..."`.
- **Step 3:** `len("sk-or-v1...") = 8 + 3 = 11`.

</details>

---

### 17. Question

In Notebook Cell 12/16, a prompt of `13` tokens asks to `"Explain photosynthesis in detail."` with `"max_tokens": 15`. If the un-capped reply would have been `210` tokens, how many tokens are billed as `total_tokens`, and how many tokens were suppressed by the cap?

- [ ] **A.** `total_tokens = 28`; `195` completion tokens suppressed
- [ ] **B.** `total_tokens = 15`; `195` completion tokens suppressed
- [ ] **C.** `total_tokens = 223`; `0` completion tokens suppressed
- [ ] **D.** `total_tokens = 28`; `208` completion tokens suppressed

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `prompt_tokens (13) + capped completion_tokens (15) = 28 total_tokens`, and `210 − 15 = 195` completion tokens were prevented from generating (`finish_reason: "length"`).
- **Option B (Incorrect):** `15` is `completion_tokens` alone, not `total_tokens`.
- **Option C (Incorrect):** `max_tokens: 15` enforces truncation at 15 output tokens, preventing all 210 from generating.
- **Option D (Incorrect):** `210 − 15 = 195`, not `208`.

</details>

---

### 18. Question

Across the notebook and lecture summary, five temperature values appear: Cell 2 (`1.8`), Cell 17 default (`0.7`), Cell 6 (`0.3`), Cell 23 (`0.1`), and `video_summary.md` Section 6 eval (`0.0`). What is the spread (`max − min`) and median of these 5 temperature settings?

- [ ] **A.** Spread = `1.8`, Median = `0.3`
- [ ] **B.** Spread = `1.8`, Median = `0.7`
- [ ] **C.** Spread = `1.7`, Median = `0.3`
- [ ] **D.** Spread = `1.1`, Median = `0.5`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Sorted values: `[0.0, 0.1, 0.3, 0.7, 1.8]`. Spread = `1.8 − 0.0 = 1.8`, and the middle (3rd) value is `0.3`.
- **Option B (Incorrect):** `0.7` is the 4th value, not the median.
- **Option C (Incorrect):** `1.8 − 0.1 = 1.7` omits `0.0` from `video_summary.md`.
- **Option D (Incorrect):** Neither spread nor median matches `[0.0, 0.1, 0.3, 0.7, 1.8]`.

</details>

---

### 19. Question

In Notebook Cells 29 and 30 (`5` test cases), `zero_shot_template` scored `4/5` (`80%`, `20%` error rate) and `few_shot_template` scored `5/5` (`100%`, `0%` error rate). What is the percentage-point accuracy gain and relative error-rate reduction?

- [ ] **A.** `+20` percentage points accuracy gain; `100%` relative error-rate reduction (`20% -> 0%`)
- [ ] **B.** `+25` percentage points accuracy gain; `20%` relative error-rate reduction
- [ ] **C.** `+20` percentage points accuracy gain; `20%` relative error-rate reduction
- [ ] **D.** `+100` percentage points accuracy gain; `80%` relative error-rate reduction

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Accuracy gain = `100% − 80% = +20` percentage points. Error rate dropped from `20%` (`1/5`) to `0%` (`0/5`), which is a `(0.20 − 0.00) / 0.20 = 100%` relative reduction in errors.
- **Option B (Incorrect):** `25%` is the relative *accuracy* increase `(100 − 80) / 80`, not the percentage-point gain.
- **Option C (Incorrect):** `20` percentage points is the *absolute* error-rate drop, whereas relative reduction is `(20 − 0) / 20 = 100%`.
- **Option D (Incorrect):** Accuracy rose from `80%` to `100%`, a `+20` point jump.

</details>

---

### 20. Question

In Pre-Read Sections D–E (`8` test cases), `mock_llm_v1` scored `4/8` and `mock_llm_v2` scored `8/8` with `0` regressions. What was `v1`'s error rate, and how many originally failing cases were fixed by `v2`?

- [ ] **A.** `50%` error rate in `v1`; `4` failing cases fixed by `v2`
- [ ] **B.** `25%` error rate in `v1`; `2` failing cases fixed by `v2`
- [ ] **C.** `50%` error rate in `v1`; `8` failing cases fixed by `v2`
- [ ] **D.** `80%` error rate in `v1`; `4` failing cases fixed by `v2`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `v1` missed `4` out of `8` (`4/8 = 50%` error rate), and `v2` passed all `8/8` with `0` regressions, meaning all `4` failing cases were fixed.
- **Option B (Incorrect):** `4/8` is `50%`, not `25%`.
- **Option C (Incorrect):** `4` cases already passed in `v1`, so `v2` fixed the `4` failing cases, not `8`.
- **Option D (Incorrect):** `50%` accuracy means `50%` error rate, not `80%`.

</details>

---

### 21. Question

A support desk classifies `50,000` tickets/day at `USD 0.15` per `1M` input tokens and `USD 0.60` per `1M` output tokens:
- **Few-Shot:** `290` input tokens, `2` output tokens
- **Chain-of-Thought:** `90` input tokens, `180` output tokens

How much more does Chain-of-Thought cost in USD per day compared to Few-Shot? (Enter a decimal rounded to 2 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `3.84`

#### Explanations:
- **Step 1 (Few-Shot daily cost):** `50,000 × (290 × 0.15e-6 + 2 × 0.60e-6) = 50,000 × (4.35e-5 + 1.2e-6) = 50,000 × 4.47e-5 = 2.235` USD/day.
- **Step 2 (CoT daily cost):** `50,000 × (90 × 0.15e-6 + 180 × 0.60e-6) = 50,000 × (1.35e-5 + 1.08e-4) = 50,000 × 1.215e-4 = 6.075` USD/day.
- **Step 3 (Daily difference):** `6.075 − 2.235 = 3.84` USD/day.

</details>

---

### 22. Question

At `USD 0.15` per `1M` input tokens and `USD 0.60` per `1M` output tokens across `100,000` classification requests, compare the total cost of:
- **Zero-Shot (`80%` acc):** `100` input, `2` output tokens
- **Few-Shot (`98%` acc):** `300` input, `2` output tokens
- **Chain-of-Thought (`99%` acc):** `100` input, `250` output tokens

Which exact cost ranking and dollar figures hold?

- [ ] **A.** Zero-Shot = `USD 1.62`, Few-Shot = `USD 4.62`, CoT = `USD 16.50` (CoT costs `3.57×` Few-Shot for only `+1` percentage point gain)
- [ ] **B.** Zero-Shot = `USD 1.50`, Few-Shot = `USD 4.50`, CoT = `USD 15.00`
- [ ] **C.** Zero-Shot = `USD 3.12`, Few-Shot = `USD 4.62`, CoT = `USD 16.50`
- [ ] **D.** Zero-Shot = `USD 1.62`, Few-Shot = `USD 16.50`, CoT = `USD 4.62`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):**
  - Zero-Shot: `100,000 × (100×0.15e-6 + 2×0.60e-6) = 100,000 × 1.62e-5 = 1.62` USD.
  - Few-Shot: `100,000 × (300×0.15e-6 + 2×0.60e-6) = 100,000 × 4.62e-5 = 4.62` USD.
  - CoT: `100,000 × (100×0.15e-6 + 250×0.60e-6) = 100,000 × 1.65e-4 = 16.50` USD.
  - Ratio: `16.50 / 4.62 = 3.571... ≈ 3.57×`.
- **Option B (Incorrect):** Ignores output token costs (`2` tokens and `250` tokens).
- **Option C (Incorrect):** Zero-Shot cost is `USD 1.62`, not `USD 3.12`.
- **Option D (Incorrect):** Swaps Few-Shot and CoT costs.

</details>

---

### 23. Question

A JSON complaint-extraction prompt (`300` input tokens, `40` output tokens) runs on `100,000` emails at `USD 0.15/1M` input and `USD 0.60/1M` output. Suppose `90%` return valid JSON on the first attempt, while `10%` fail JSON parsing and trigger `1` retry (with identical token counts). Which figures are exact?

- [ ] **A.** Total API calls executed = `110,000`
- [ ] **B.** Single-call cost = `6.9e-05` USD (`0.000069` USD)
- [ ] **C.** Total batch cost including retries = `USD 7.59`
- [ ] **D.** Retries add `USD 6.90` to the batch cost

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `100,000 + 0.10 × 100,000 = 110,000` total API calls.
- **Option B (Correct):** `300 × 0.15e-6 + 40 × 0.60e-6 = 4.5e-5 + 2.4e-5 = 6.9e-5` USD per call.
- **Option C (Correct):** `110,000 × 6.9e-5 = 7.59` USD total.
- **Option D (Incorrect):** The `10,000` retries add `10,000 × 6.9e-5 = 0.69` USD, not `6.90` USD.

</details>

---

### 24. Question

Using Notebook Cell 9's manual multi-turn append pattern (`messages` keeps all prior turns), suppose the system prompt uses `30` tokens, every user question uses `20` tokens, and every assistant reply uses `50` tokens. Across `3` sequential turns (Turn 1, Turn 2, Turn 3), what are the `prompt_tokens` per request and cumulative `prompt_tokens` billed across all 3 requests?

- [ ] **A.** Turn 1 = `50`, Turn 2 = `120`, Turn 3 = `190`; cumulative = `360` prompt tokens
- [ ] **B.** Turn 1 = `50`, Turn 2 = `50`, Turn 3 = `50`; cumulative = `150` prompt tokens
- [ ] **C.** Turn 1 = `50`, Turn 2 = `100`, Turn 3 = `150`; cumulative = `300` prompt tokens
- [ ] **D.** Turn 1 = `30`, Turn 2 = `100`, Turn 3 = `170`; cumulative = `300` prompt tokens

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):**
  - Turn 1 (`[sys, u1]`): `30 + 20 = 50` tokens.
  - Turn 2 (`[sys, u1, a1, u2]`): `50 + 50 + 20 = 120` tokens.
  - Turn 3 (`[sys, u1, a1, u2, a2, u3]`): `120 + 50 + 20 = 190` tokens.
  - Cumulative input tokens billed = `50 + 120 + 190 = 360` tokens.
- **Option B (Incorrect):** Assumes stateless single-turn calls without history.
- **Option C (Incorrect):** Omits the `20`-token user question growth or misadds `50 + 50`.
- **Option D (Incorrect):** Omits `u1`'s `20` tokens in Turn 1.

</details>

---

### 25. Question

In another multi-turn conversation following Cell 9's history-appending pattern, the `system` prompt is `40` tokens, each `user` message is `30` tokens, and each `assistant` reply is `50` tokens. If the conversation runs for `4` full turns (4 user requests), how many cumulative `prompt_tokens` are billed across all 4 requests combined? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `760`

#### Explanations:
- **Step 1 (Turn 1):** `40 (sys) + 30 (u1) = 70` prompt tokens.
- **Step 2 (Turn 2):** `70 + 50 (a1) + 30 (u2) = 150` prompt tokens.
- **Step 3 (Turn 3):** `150 + 50 (a2) + 30 (u3) = 230` prompt tokens.
- **Step 4 (Turn 4):** `230 + 50 (a3) + 30 (u4) = 310` prompt tokens.
- **Step 5 (Cumulative):** `70 + 150 + 230 + 310 = 760` prompt tokens.

</details>

---
### 26. Question

An item priced at `USD 200` receives a `30%` store discount, followed sequentially by a `20%` member discount on the sale price, and then `12%` tax. Compare the true CoT sequential final price with the naive additive-discount shortcut (`30% + 20% = 50%` off before `12%` tax).

- [ ] **A.** Sequential = `USD 125.44`, Naive = `USD 112.00`; Naive underestimates by `USD 13.44`
- [ ] **B.** Sequential = `USD 112.00`, Naive = `USD 125.44`; Naive overestimates by `USD 13.44`
- [ ] **C.** Sequential = `USD 125.44`, Naive = `USD 116.48`; Naive underestimates by `USD 8.96`
- [ ] **D.** Both yield `USD 125.44`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):**
  - Sequential: `200 × 0.70 = 140.00` -> `140 × 0.80 = 112.00` -> `112 × 1.12 = 125.44` USD.
  - Naive shortcut: `200 × (1 − 0.50) = 100.00` -> `100 × 1.12 = 112.00` USD.
  - Difference: `125.44 − 112.00 = 13.44` USD underestimation by the naive shortcut.
- **Option B (Incorrect):** Reverses sequential and naive totals.
- **Option C (Incorrect):** `116.48` is incorrect (`100 × 1.12 = 112.00`).
- **Option D (Incorrect):** Additive discounts (`50%` off) differ from sequential compounding (`1 − 0.70 × 0.80 = 44%` off).

</details>

---

### 27. Question

A warehouse starts with `250` routers. On Day 1 it ships `20%` of the stock; on Day 2 it ships `25%` of the *remaining* stock; on Day 3 it receives `30` new units. What are the Day 1 ending inventory and Day 3 final inventory?

- [ ] **A.** Day 1 = `200`, Day 3 = `180`
- [ ] **B.** Day 1 = `200`, Day 3 = `167.5`
- [ ] **C.** Day 1 = `230`, Day 3 = `202.5`
- [ ] **D.** Day 1 = `200`, Day 3 = `150`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Day 1 shipped `250 × 0.20 = 50`, leaving `200`. Day 2 shipped `200 × 0.25 = 50`, leaving `150`. Day 3 added `30`, yielding `150 + 30 = 180` routers.
- **Option B (Incorrect):** `167.5` comes from taking `25%` of the original `250` (`62.5`) instead of `25%` of the remaining `200`.
- **Option C (Incorrect):** Subtracts `20` units instead of `20%` on Day 1.
- **Option D (Incorrect):** Forgets Day 3's `+30` restock.

</details>

---

### 28. Question

An iterative prompt refinement pipeline tests `40` support tickets (`15 LOW`, `15 MEDIUM`, `10 HIGH`). Baseline `v1` gets `28/40` correct (`70%`), including `6/10` `HIGH` tickets (`4` `HIGH` tickets predicted `LOW`). In `v2`, `5` failing cases are fixed (`3` of them `HIGH`), while `1` previously passing `LOW` case regresses to `MEDIUM`. In `v3`, `3` more failing cases are fixed with `0` regressions. Which statements are exact?

- [ ] **A.** `v2` achieves `32/40 = 80.00%` accuracy (`28 + 5 − 1 = 32`)
- [ ] **B.** `v2` raises `HIGH` Recall from `60%` (`6/10`) to `90%` (`9/10`)
- [ ] **C.** `v3` achieves `35/40 = 87.50%` accuracy (`32 + 3 − 0 = 35`)
- [ ] **D.** Across `v1 -> v3`, total net accuracy gain is `+12.50` percentage points

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `28 + 5 − 1 = 32`; `32 / 40 = 80.00%`.
- **Option B (Correct):** `HIGH` true positives rose from `6` to `6 + 3 = 9` out of `10` actual `HIGH` tickets (`90%` Recall).
- **Option C (Correct):** `32 + 3 − 0 = 35`; `35 / 40 = 87.50%`.
- **Option D (Incorrect):** Net gain from `70.00%` (`v1`) to `87.50%` (`v3`) is `+17.50` percentage points, not `+12.50`.

</details>

---

### 29. Question

Pre-Read Section D's `evaluate()` calls `model_fn(m)` twice per test case. Suppose an engineer runs this unfixed `evaluate()` on `120` test cases across `8` prompt refinement iterations, where each call averages `400` input tokens (`USD 0.15/1M`) and `100` output tokens (`USD 0.60/1M`). How many extra calls and extra USD cost does the double-call bug waste?

- [ ] **A.** `960` extra calls, costing `USD 0.1152` extra
- [ ] **B.** `480` extra calls, costing `USD 0.0576` extra
- [ ] **C.** `960` extra calls, costing `USD 0.2304` extra
- [ ] **D.** `120` extra calls, costing `USD 0.0144` extra

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Extra calls = `120 × 8 = 960`. Single call cost = `400 × 0.15e-6 + 100 × 0.60e-6 = 6e-5 + 6e-5 = 1.2e-4` USD. Extra cost = `960 × 1.2e-4 = 0.1152` USD.
- **Option B (Incorrect):** Half of the actual extra calls (`4` iterations instead of `8`).
- **Option C (Incorrect):** Double-counts both calls (`1,920` total calls) instead of the `960` *extra* calls.
- **Option D (Incorrect):** Reflects only `1` iteration instead of `8`.

</details>

---

### 30. Question

A prompt has a `100`-token system message, an `80`-token user ticket wrapper + text, and balanced few-shot examples across `3` classes (`LOW`, `MEDIUM`, `HIGH`) where each example costs `50` tokens. To keep `total_prompt_tokens ≤ 650` per call, what is the maximum integer number `k` of examples *per class* that fits? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `3`

#### Explanations:
- **Step 1 (Fixed overhead):** `100 (system) + 80 (user query) = 180` tokens.
- **Step 2 (Remaining budget for examples):** `650 − 180 = 470` tokens.
- **Step 3 (Cost of `k` balanced examples per class):** `3 classes × k × 50 = 150k` tokens.
- **Step 4 (Solve inequality):** `150k ≤ 470 -> k ≤ 470 / 150 = 3.133...`, so maximum whole `k = 3` per class (`9` total examples, `180 + 450 = 630 ≤ 650` tokens).

</details>

---

### 31. Question

In Notebook Cell 15's `call_with_retry(payload, max_retries=4)`, suppose each `requests.post` network call takes `0.4` seconds. Attempts `0`, `1`, and `2` return HTTP `429`, and Attempt `3` (the 4th try) succeeds with HTTP `200`. What is the total elapsed wall time?

- [ ] **A.** `8.6` seconds (`4 × 0.4s` network + `1s + 2s + 4s` backoff)
- [ ] **B.** `16.6` seconds (`4 × 0.4s` network + `1s + 2s + 4s + 8s` backoff)
- [ ] **C.** `7.4` seconds (`1 × 0.4s` + `7s` backoff)
- [ ] **D.** `4.6` seconds (`4 × 0.4s` + `3s` backoff)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `4` HTTP requests take `4 × 0.4 = 1.6s`. Backoff sleeps occur after the first three `429` responses (`2⁰ + 2¹ + 2² = 1 + 2 + 4 = 7.0s`). Since Attempt `3` returns `200`, it returns immediately without sleeping `8s`. Total = `1.6 + 7.0 = 8.6s`.
- **Option B (Incorrect):** Adds the `8s` sleep that would only occur if Attempt `3` also returned `429`.
- **Option C (Incorrect):** Counts only 1 HTTP call instead of 4.
- **Option D (Incorrect):** Miscomputes exponential backoff sum (`1 + 2 + 4 = 7`, not `3`).

</details>

---

### 32. Question

Compare Notebook Cell 17's `ask_llm` retry logic against Cell 15's `call_with_retry(payload, max_retries=3)` under simulated HTTP `429` sequences:

- [ ] **A.** If responses are `[429, 200]`: `ask_llm` succeeds after `2s` sleep (`2` calls); `call_with_retry` succeeds after `1s` sleep (`2` calls)
- [ ] **B.** If responses are `[429, 429, 200]`: `ask_llm` fails and returns `None` after `2` calls; `call_with_retry` succeeds after `1s + 2s = 3s` total sleep (`3` calls)
- [ ] **C.** If responses are `[429, 429, 429]`: `ask_llm` sleeps `2s` total; `call_with_retry` sleeps `1 + 2 + 4 = 7s` total before returning `None`
- [ ] **D.** On `[429, 429, 200]`, both functions return the HTTP `200` content

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `ask_llm` sleeps `2s` on its single retry; `call_with_retry` sleeps `2⁰ = 1s` on `attempt=0` and succeeds on `attempt=1`.
- **Option B (Correct):** `ask_llm` only retries once (`elif 429`), so a second `429` prints `"Retry also failed: 429"` and returns `None`; `call_with_retry` retries up to `3` attempts (`1s` + `2s`) and succeeds on `attempt=2`.
- **Option C (Correct):** When all retries fail with `429`, `ask_llm` slept `2s` once, whereas `call_with_retry` slept `2⁰ + 2¹ + 2² = 7s` across `attempt = 0, 1, 2`.
- **Option D (Incorrect):** `ask_llm` gives up after the second `429` and never issues a 3rd HTTP request.

</details>

---

### 33. Question

At OpenRouter's `gpt-4o-mini` rates observed in Cell 4 (`USD 0.15/1M` input, `USD 0.60/1M` output), a CoT prompt uses `500` input tokens and `150` output tokens. What percentage of the call's total dollar cost comes from output tokens?

- [ ] **A.** `54.55%`
- [ ] **B.** `23.08%`
- [ ] **C.** `45.45%`
- [ ] **D.** `75.00%`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Input cost = `500 × 0.15e-6 = 7.5e-5` USD. Output cost = `150 × 0.60e-6 = 9.0e-5` USD. Total = `16.5e-5` USD. Output share = `9.0 / 16.5 = 0.54545... = 54.55%`.
- **Option B (Incorrect):** `150 / (500 + 150) = 23.08%` is the *token count* share, ignoring the `4×` higher price per output token.
- **Option C (Incorrect):** `45.45%` (`7.5 / 16.5`) is the *input* cost share.
- **Option D (Incorrect):** `75%` ignores token counts.

</details>

---

### 34. Question

In a structured JSON extraction service, each individual API call produces valid parseable JSON `96%` of the time (`4%` invalid JSON rate, independent across attempts). If failed responses are automatically retried once (`max 2 attempts`), what percentage of incoming requests yield valid JSON?

- [ ] **A.** `99.84%`
- [ ] **B.** `96.00%`
- [ ] **C.** `92.16%`
- [ ] **D.** `99.96%`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Probability that *both* attempts fail = `0.04 × 0.04 = 0.0016` (`0.16%`). Therefore, probability of valid JSON within 2 attempts = `1 − 0.0016 = 0.9984 = 99.84%`.
- **Option B (Incorrect):** `96.00%` is the 1-attempt success rate without the retry.
- **Option C (Incorrect):** `0.96 × 0.96 = 92.16%` is the probability that *both* calls succeed if you always ran two calls unnecessarily.
- **Option D (Incorrect):** `99.96%` corresponds to `0.02² = 0.0004` (`98%` base rate), not `96%`.

</details>

---

### 35. Question

Suppose `1,000` tickets/day are classified at `USD 0.15/1M` input and `USD 0.60/1M` output under three designs:
- **Zero-Shot:** `80` in, `2` out (`80%` acc)
- **Few-Shot:** `260` in, `2` out (`100%` acc)
- **Few-Shot + CoT:** `280` in, `160` out (`100%` acc)

Which quantitative comparisons across `30` days (`30,000` tickets) are exact?

- [ ] **A.** Zero-Shot costs `USD 0.40` (`0.396`) over 30 days (`80×0.15e-6 + 2×0.60e-6 = 1.32e-5` per call × `30,000`)
- [ ] **B.** Few-Shot costs `USD 1.21` (`1.206`) over 30 days (`4.02e-5` per call × `30,000`) while fixing all `20%` (`6,000`) errors
- [ ] **C.** Few-Shot + CoT costs `USD 4.14` over 30 days (`1.38e-4` per call × `30,000`)—paying `3.43×` Few-Shot's bill for `0%` additional accuracy
- [ ] **D.** Few-Shot + CoT is cheaper than Zero-Shot because `160` output tokens are discounted

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `30,000 × (80×0.15e-6 + 2×0.60e-6) = 30,000 × 1.32e-5 = 0.396 ≈ 0.40` USD.
- **Option B (Correct):** `30,000 × (260×0.15e-6 + 2×0.60e-6) = 30,000 × 4.02e-5 = 1.206 ≈ 1.21` USD, eliminating `20% × 30,000 = 6,000` misclassified tickets.
- **Option C (Correct):** `30,000 × (280×0.15e-6 + 160×0.60e-6) = 30,000 × (4.2e-5 + 9.6e-5) = 30,000 × 1.38e-4 = 4.14` USD (`4.14 / 1.206 = 3.43×`).
- **Option D (Incorrect):** Output tokens are `4×` *more* expensive than input tokens, never discounted.

</details>

---

### 36. Question

```python
# Trace Notebook Cell 0
OPENROUTER_API_KEY = "sk-or-v1-a1b2c3d4e5f6"
if not OPENROUTER_API_KEY:
    raise ValueError("Missing key")
print("Key loaded:", OPENROUTER_API_KEY[:8] + "...")
```

What exact text is printed to stdout?

- [ ] **A.** `Key loaded: sk-or-v1...`
- [ ] **B.** `Key loaded: sk-or-v1-...`
- [ ] **C.** `Key loaded: sk-or-v1-a1b2c3d4e5f6...`
- [ ] **D.** `ValueError: Missing key`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Indices `0..7` of `"sk-or-v1-a1b2c3d4e5f6"` are `"sk-or-v1"` (the hyphen at index `8` is excluded by `[:8]`), so `OPENROUTER_API_KEY[:8] + "..."` evaluates to `"sk-or-v1..."`.
- **Option B (Incorrect):** Includes index `8` (`-`), which `[:8]` stops before.
- **Option C (Incorrect):** Prints the unmasked secret.
- **Option D (Incorrect):** A non-empty string is truthy, so `if not OPENROUTER_API_KEY:` is `False`.

</details>

---

### 37. Question

```python
# Trace Notebook Cells 4 & 5
data = {
    "choices": [{"index": 0, "finish_reason": "stop", "message": {"role": "assistant", "content": "Hello! How are you today?"}}],
    "usage": {"prompt_tokens": 14, "completion_tokens": 7, "total_tokens": 21}
}
reply_text = data["choices"][0]["message"]["content"]
extra = data["usage"]["total_tokens"] - data["usage"]["prompt_tokens"]
print(len(reply_text.split()), extra)
```

What exact output does this trace print?

- [ ] **A.** `5 7`
- [ ] **B.** `25 7`
- [ ] **C.** `5 14`
- [ ] **D.** `6 7`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `reply_text` is `"Hello! How are you today?"`; `.split()` splits on whitespace into 5 words (`["Hello!", "How", "are", "you", "today?"]`), so `len(...) == 5`, and `21 - 14 = 7`.
- **Option B (Incorrect):** `25` is `len(reply_text)` in characters, not word count from `.split()`.
- **Option C (Incorrect):** `14` is `prompt_tokens`, not `total - prompt`.
- **Option D (Incorrect):** There are 5 whitespace-separated tokens, not 6.

</details>

---

### 38. Question

```python
# Comparing Cell 9 vs Cell 10 execution (assuming fresh variables after Cell 9)
# Cell 9:
messages = [
    {"role": "system", "content": "You are a helpful trivia assistant."},
    {"role": "user", "content": "What is the tallest mountain on Earth?"},
]
# Request 1 -> first_reply = "The tallest mountain on Earth is Mount Everest..."
messages.append({"role": "assistant", "content": first_reply})
messages.append({"role": "user", "content": "How tall is it, in meters?"})
# Request 2 -> second_reply = "Mount Everest is 8,848.86 meters tall."
```

Tracing `messages` lengths and outputs across Notebook Cell 9 and Cell 10, which statements are exact?

- [ ] **A.** In Cell 9, Request 1 sends `len(messages) == 2` and Request 2 sends `len(messages) == 4`
- [ ] **B.** In Cell 10, both Request 1 and Request 2 send `len(messages) == 4` (with `"How tall is it, in meters?"` already at index `3`)
- [ ] **C.** In Cell 10's recorded notebook output, both `Turn 1:` and `Turn 2:` printed `"Mount Everest is 8,848.86 meters tall."`
- [ ] **D.** In Cell 10, Request 2 sends `len(messages) == 6`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Cell 9 sends 2 messages on Turn 1, then appends `assistant` and `user` before sending 4 messages on Turn 2.
- **Option B (Correct):** Cell 10 appends `first_reply` (left over from Cell 9) and `"How tall is it, in meters?"` *before* making either `requests.post`, so both requests send the exact same 4-element `messages` list.
- **Option C (Correct):** Cell 10's recorded output shows `Turn 1: Mount Everest is 8,848.86 meters tall.` and `Turn 2: Mount Everest is 8,848.86 meters tall.`.
- **Option D (Incorrect):** Cell 10 never appends `first_reply` or `second_reply` between its two `requests.post` calls, so `len(messages)` remains `4`.

</details>

---

### 39. Question

```python
# Notebook Cell 13
def extract_reply(response_json):
    choices = response_json.get("choices")
    if not choices:
        return None
    return choices[0].get("message", {}).get("content")

a = extract_reply({"choices": [{"finish_reason": "length", "message": {"content": "Photosynthesis is..."}}]})
b = extract_reply({"choices": []})
c = extract_reply({"error": {"code": 401}})
print(a, b, c)
```

What does this Cell 13 trace print?

- [ ] **A.** `Photosynthesis is... None None`
- [ ] **B.** `Photosynthesis is... "" None`
- [ ] **C.** `None None None`
- [ ] **D.** Raises `IndexError` on `b`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** For `a`, `choices` is truthy so it returns `"Photosynthesis is..."`. For `b`, `choices` is `[]` (falsy in Python), so `if not choices:` returns `None`. For `c`, `.get("choices")` returns `None` (falsy), returning `None`.
- **Option B (Incorrect):** Empty list `[]` triggers `if not choices:` and returns `None`, not `""`.
- **Option C (Incorrect):** `a` extracts the valid content string.
- **Option D (Incorrect):** `if not choices:` guards `choices[0]` against empty lists `[]`.

</details>

---

### 40. Question

```python
# Trace Notebook Cell 15 call_with_retry(payload, max_retries=3)
# Suppose mocked status_codes returned sequentially are: [429, 429, 200]
# and the 200 response .json() returns {"ok": True}
```

Tracing `call_with_retry` on `[429, 429, 200]`, what is the exact return value, total sleep duration, and printed retry log?

- [ ] **A.** Returns `{"ok": True}`; sleeps `1 + 2 = 3` seconds; prints `Rate limited. Waiting 1s before retry 1/3...` and `Rate limited. Waiting 2s before retry 2/3...`
- [ ] **B.** Returns `None`; sleeps `1 + 2 + 4 = 7` seconds; prints `Max retries exceeded.`
- [ ] **C.** Returns `{"ok": True}`; sleeps `2 + 4 = 6` seconds; prints `retry 0/3` and `retry 1/3`
- [ ] **D.** Returns `{"ok": True}`; sleeps `1 + 2 + 4 = 7` seconds

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `attempt=0` gets `429` -> `wait_seconds = 2**0 = 1`, prints `retry 1/3`, sleeps `1s`. `attempt=1` gets `429` -> `wait_seconds = 2**1 = 2`, prints `retry 2/3`, sleeps `2s`. `attempt=2` gets `200` -> returns `{"ok": True}` immediately. Total sleep = `3s`.
- **Option B (Incorrect):** `attempt=2` receives `200` within `range(3)`, so it succeeds rather than hitting `Max retries exceeded.`.
- **Option C (Incorrect):** `attempt` starts at `0`, so `2**0 = 1` and `attempt + 1 = 1`.
- **Option D (Incorrect):** Does not sleep `4s` after receiving `200` on `attempt=2`.

</details>

---

### 41. Question

```python
# Trace Notebook Cell 15 call_with_retry(payload, max_retries=3)
# Suppose mocked status_codes returned sequentially are: [429, 401, 200]
```

Tracing `call_with_retry` on `[429, 401, 200]`, how many times is `requests.post` called, what is the total sleep time, and what does the function return?

- [ ] **A.** `requests.post` called `2` times; `1` second total sleep; returns `None`
- [ ] **B.** `requests.post` called `3` times; `3` seconds total sleep; returns `response.json()`
- [ ] **C.** `requests.post` called `1` time; `0` seconds total sleep; returns `None`
- [ ] **D.** `requests.post` called `3` times; `7` seconds total sleep; returns `None`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `attempt=0` receives `429`, sleeps `1s`, continues. `attempt=1` receives `401` (neither `200` nor `429`), prints `Request failed with status 401: ...`, and immediately returns `None`. The 3rd response (`200`) is never reached (`2` calls, `1s` sleep).
- **Option B (Incorrect):** `call_with_retry` does not retry `401` errors.
- **Option C (Incorrect):** `429` on `attempt=0` triggers 1 retry before hitting `401`.
- **Option D (Incorrect):** Only `429` enters the sleep/continue path.

</details>

---

### 42. Question

```python
# Trace Notebook Cell 17 ask_llm(user_message, system_message=None, model="openai/gpt-4o-mini", temperature=0.7)
# Call 1: ask_llm("Q1")
# Call 2: ask_llm("Q2", system_message="Sys")
# Call 3: ask_llm("Q3", system_message="", temperature=0.2)
```

Tracing the `payload` built inside `ask_llm` for Calls 1, 2, and 3, which statements are exact?

- [ ] **A.** Call 1 builds `len(messages) == 1` (`user` only) with `temperature == 0.7`
- [ ] **B.** Call 2 builds `len(messages) == 2` (`system` at index `0`, `user` at index `1`) with `temperature == 0.7`
- [ ] **C.** Call 3 builds `len(messages) == 1` (`user` only, because `""` is falsy) with `temperature == 0.2`
- [ ] **D.** Call 3 builds `len(messages) == 2` (`{"role": "system", "content": ""}` at index `0`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `system_message=None` is falsy, leaving only the `user` dict; default `temperature=0.7`.
- **Option B (Correct):** `"Sys"` is truthy, appending `system` first, then `user`; default `temperature=0.7`.
- **Option C (Correct):** `if system_message:` evaluates `bool("")` as `False`, so no `system` dict is added; `temperature` overrides to `0.2`.
- **Option D (Incorrect):** Empty string `""` fails `if system_message:`.

</details>

---

### 43. Question

```python
# Trace Notebook Cell 24, 25, and Cell 26 output parsing
morning_sold = 120 * 0.35
left = 120 - int(morning_sold) - 40
cot_reply = "1. 120 * 0.35 = 42\n2. 120 - 42 = 78\n3. 78 - 40 = 38\n\nFinal answer: 38"
parsed = int(cot_reply.split("Final answer:")[-1].strip())
print(morning_sold, left, parsed, left == parsed)
```

What exact line does this Cell 24–26 trace print?

- [ ] **A.** `42.0 38 38 True`
- [ ] **B.** `42 38 38 True`
- [ ] **C.** `42.0 45 38 False`
- [ ] **D.** `42.0 38 45 False`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In Cell 24, `120 * 0.35` evaluates to float `42.0`. In Cell 25, `120 - 42 - 40` evaluates to `38`. Splitting `cot_reply` on `"Final answer:"` gives `" 38"`, `.strip()` gives `"38"`, `int(...)` gives `38`, and `38 == 38` is `True`.
- **Option B (Incorrect):** Multiplying an `int` (`120`) by a `float` (`0.35`) yields float `42.0` (matching Cell 24's exact output `42.0`).
- **Option C (Incorrect):** `45` was Cell 23's wrong LLM output, not Python's `120 - 42 - 40`.
- **Option D (Incorrect):** `cot_reply` ends with `Final answer: 38`.

</details>

---

### 44. Question

```python
# Notebook Cells 28, 29, and 30
# test_cases has 5 support tickets
# Cell 29 runs classify_urgency(case["ticket"], zero_shot_template) in a for-loop over test_cases
# Cell 30 runs classify_urgency(case["ticket"], few_shot_template) in a for-loop over test_cases
```

How many total `ask_llm` API calls are executed across Notebook Cell 29 and Cell 30 combined? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `10`

#### Explanations:
- **Step 1 (Cell 29):** Loops over `len(test_cases) = 5` cases, calling `classify_urgency` -> `ask_llm` once per case (`5` calls).
- **Step 2 (Cell 30):** Loops over `len(test_cases) = 5` cases, calling `classify_urgency` -> `ask_llm` once per case (`5` calls).
- **Step 3 (Total):** `5 + 5 = 10` API calls.

</details>

---

### 45. Question

```python
# Trace Notebook Cell 29 line for test_cases[3]
case = {
    "ticket": "Just a heads up, we're evaluating a couple of other vendors for next quarter. No rush on this.",
    "expected": "HIGH",
}
result = "LOW"
is_correct = result == case["expected"]
status = "PASS" if is_correct else "FAIL"
line = f"[{status}] expected={case['expected']:>6} got={result:>6} | {case['ticket'][:50]}..."
```

What exact string is stored in `line` (paying attention to `: >6` right-alignment spacing and `[:50]` truncation)?

- [ ] **A.** `"[FAIL] expected=  HIGH got=   LOW | Just a heads up, we're evaluating a couple of othe..."`
- [ ] **B.** `"[FAIL] expected=HIGH   got=LOW    | Just a heads up, we're evaluating a couple of othe..."`
- [ ] **C.** `"[FAIL] expected=  HIGH got=   LOW | Just a heads up, we're evaluating a couple of other..."`
- [ ] **D.** `"[FAIL] expected=HIGH got=LOW | Just a heads up, we're evaluating a couple of othe..."`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `:>6` right-aligns `"HIGH"` (4 chars) with `2` leading spaces (`"  HIGH"`) and `"LOW"` (3 chars) with `3` leading spaces (`"   LOW"`), and `case["ticket"][:50]` slices exactly 50 characters ending at `"othe"`, matching Cell 29's recorded output verbatim.
- **Option B (Incorrect):** Left-aligns (`:<6`) instead of right-aligning (`:>6`).
- **Option C (Incorrect):** Includes 51 characters (`"other"`) instead of 50 (`"othe"`).
- **Option D (Incorrect):** Omits the 6-character padding entirely.

</details>

---

### 46. Question

```python
# Notebook Cell 30 few_shot_template
few_shot_template = """Classify each support ticket's urgency as LOW, MEDIUM, or HIGH.
IMPORTANT: any mention of considering a competitor or vendor switch is automatically HIGH, regardless of tone.

Ticket: "The dashboard has been loading a bit slowly this week."
Urgency: LOW

Ticket: "We can't process any payments right now, this is blocking our whole team."
Urgency: HIGH

Ticket: "Loving the product so far, just curious if you support SSO login."
Urgency: LOW

Ticket: "{ticket}"
Urgency:"""

rendered = few_shot_template.format(ticket=test_cases[4]["ticket"])
```

Tracing `rendered` and Cell 30's loop output, which statements are exact?

- [ ] **A.** `rendered.count("Ticket:") == 4` and `rendered.count("Urgency:") == 4`
- [ ] **B.** `rendered.endswith("Urgency:")` is `True`
- [ ] **C.** Replacing `{ticket}` with `test_cases[4]["ticket"]` places `"Getting occasional timeout errors during our busiest hour, happening a few times a day."` inside the 4th `Ticket:` line
- [ ] **D.** `rendered.count("MEDIUM") == 2`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** There are 3 worked `Ticket:` / `Urgency:` examples plus 1 query `Ticket:` / `Urgency:` slot = `4` occurrences of each.
- **Option B (Correct):** The template ends with `"Urgency:"` so the LLM completes the label right after it.
- **Option C (Correct):** `test_cases[4]` (5th item, 0-indexed) is `"Getting occasional timeout errors during our busiest hour, happening a few times a day."`.
- **Option D (Incorrect):** `"MEDIUM"` appears only once in `rendered` (in the opening instruction line `"LOW, MEDIUM, or HIGH"`), because the 3 examples are `LOW`, `HIGH`, `LOW`.

</details>

---

### 47. Question

```python
# Pre-Read Section D
def evaluate(model_fn, test_set):
    results = [(m, e, model_fn(m), model_fn(m) == e) for m, e in test_set]
    accuracy = sum(r[3] for r in results) / len(results)
    return results, accuracy
```

When `evaluate(mock_llm_v1, test_set)` executes on the 8-item `test_set` in Pre-Read Section D, how many times is `mock_llm_v1` invoked, what is `accuracy`, and how many lines print under `Failures:`?

- [ ] **A.** `16` invocations, `accuracy = 0.5`, `4` failure lines printed
- [ ] **B.** `8` invocations, `accuracy = 0.5`, `4` failure lines printed
- [ ] **C.** `16` invocations, `accuracy = 0.8`, `2` failure lines printed
- [ ] **D.** `8` invocations, `accuracy = 1.0`, `0` failure lines printed

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `evaluate` calls `model_fn(m)` twice per tuple across `8` tuples = `16` total invocations. `4` of `8` pass, giving `accuracy = 4 / 8 = 0.5` (`50.00%`), and `if not passed:` prints the `4` failing cases.
- **Option B (Incorrect):** Misses the double `model_fn(m)` call inside the comprehension `(m, e, model_fn(m), model_fn(m) == e)`.
- **Option C (Incorrect):** `0.8` (`4/5`) was the Notebook Cell 29 score, not Pre-Read Section D (`4/8 = 0.5`).
- **Option D (Incorrect):** `1.0` (`8/8`) was `mock_llm_v2`, not `mock_llm_v1`.

</details>

---

### 48. Question

```python
# Pre-Read Sections D & E
def mock_llm_v1(message):
    text = message.lower()
    if "refund" in text or "urgent" in text or "down" in text:
        return "High"
    if "question" in text or "how do i" in text:
        return "Low"
    return "Medium"

def mock_llm_v2(message):
    text = message.lower()
    high_signals = ["refund", "urgent", "down", "late", "freez", "broken", "crash", "charged twice"]
    low_signals = ["question", "how do i", "clarify", "great", "nice work", "thanks", "thank you"]
    if any(s in text for s in high_signals):
        return "High"
    if any(s in text for s in low_signals):
        return "Low"
    return "Medium"

msg = "My order is 3 days late and I need it for an event tomorrow."
print(mock_llm_v1(msg), mock_llm_v2(msg))
```

What exact output does `print(mock_llm_v1(msg), mock_llm_v2(msg))` produce?

- [ ] **A.** `Medium High`
- [ ] **B.** `Low High`
- [ ] **C.** `High High`
- [ ] **D.** `Medium Medium`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In `mock_llm_v1`, `msg.lower()` contains none of `"refund"`, `"urgent"`, `"down"`, `"question"`, or `"how do i"`, so it falls through to `"Medium"`. In `mock_llm_v2`, `"late"` is in `high_signals`, so it returns `"High"`.
- **Option B (Incorrect):** `v1` defaults to `"Medium"`, not `"Low"`.
- **Option C (Incorrect):** `v1` fails on `"3 days late"`.
- **Option D (Incorrect):** `v2` catches `"late"` in `high_signals` and returns `"High"`.

</details>

---

### 49. Question

```python
# Tracing Pre-Read Section E regressions list comprehension
results_v1 = [
    ("m0", "High", "High", True),
    ("m1", "Low", "Medium", False),
    ("m2", "Medium", "Medium", True),
    ("m3", "High", "High", True),
]
results_v2 = [
    ("m0", "High", "High", True),
    ("m1", "Low", "Low", True),
    ("m2", "Medium", "Low", False),
    ("m3", "High", "High", True),
]
regressions = [
    m for (m, e, p, passed), (m2, e2, p2, passed2)
    in zip(results_v1, results_v2)
    if passed and not passed2
]
```

Which statements accurately trace `regressions` and accuracy changes above?

- [ ] **A.** `regressions == ["m2"]` (`len(regressions) == 1`)
- [ ] **B.** `"m1"` is NOT in `regressions` because `passed` was `False` and `passed2` was `True` (an improvement, not a regression)
- [ ] **C.** Accuracy stayed `75.00%` (`3/4`) in both `v1` and `v2`, demonstrating why checking `regressions` catches silent breakages masked by flat aggregate accuracy
- [ ] **D.** `regressions == ["m1", "m2"]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Only index `2` (`"m2"`) has `passed == True` and `passed2 == False`, so `regressions` is `["m2"]`.
- **Option B (Correct):** `"m1"` moved from fail to pass (`False -> True`), which fails `if passed and not passed2`.
- **Option C (Correct):** `v1` passed `m0, m2, m3` (`3/4 = 75%`); `v2` passed `m0, m1, m3` (`3/4 = 75%`). Without checking `regressions`, a developer looking only at `75% -> 75%` wouldn't notice `"m2"` broke!
- **Option D (Incorrect):** `"m1"` improved rather than regressed.

</details>

---

### 50. Question

```python
# Tracing Notebook Cell 31 completed baseline loop
test_cases = [
    {"review": "Absolutely love this product, works perfectly!", "expected": "POSITIVE"},
    {"review": "Terrible quality, broke after one day.", "expected": "NEGATIVE"},
    {"review": "Great screen, but the battery life is disappointing.", "expected": "MIXED"},
    {"review": "Oh WONDERFUL, another product that stopped working after a week. Just what I needed.", "expected": "NEGATIVE"},
    {"review": "It's fine, does what it says, nothing special either way.", "expected": "MIXED"},
]
# Suppose classify_review returns: ["POSITIVE", "NEGATIVE", "MIXED", "POSITIVE", "MIXED"]
```

When the Cell 31 baseline `for` loop executes with those 5 returned predictions, which exact `[FAIL]` line prints and what is the baseline accuracy?

- [ ] **A.** `[FAIL] expected=NEGATIVE got=POSITIVE | Oh WONDERFUL, another product that stopp...` and `80%` (`4/5`)
- [ ] **B.** `[FAIL] expected=NEGATIVE got=POSITIVE | Oh WONDERFUL, another product that stopp...` and `60%` (`3/5`)
- [ ] **C.** `[FAIL] expected=MIXED got=POSITIVE | It's fine, does what it says, nothing sp...` and `80%` (`4/5`)
- [ ] **D.** `[FAIL] expected=NEGATIVE got=MIXED | Oh WONDERFUL, another product that stopp...` and `80%` (`4/5`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Cases `0, 1, 2, 4` match (`4/5 = 80%`). Case `3` prints `f"[{status}] expected={case['expected']} got={result} | {case['review'][:40]}..."` -> `[FAIL] expected=NEGATIVE got=POSITIVE | Oh WONDERFUL, another product that stopp...` (exact 40-char slice `case['review'][:40]` ends at `stopp`).
- **Option B (Incorrect):** `4/5` is `80%`, not `60%`.
- **Option C (Incorrect):** Case `4` predicted `"MIXED"`, which matched `expected="MIXED"` (`[PASS]`).
- **Option D (Incorrect):** The trace specifies Case `3` predicted `"POSITIVE"`, not `"MIXED"`.

</details>

---
