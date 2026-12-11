# Calculation & Execution Trace Test: Building AI Workflows in LangChain (50 Questions)

### 1. Question

Using the 5-row `orders` DataFrame defined in the lesson notes:

```python
orders = pd.DataFrame({
    "order_id": [1, 2, 3, 4, 5],
    "product": ["Keyboard", "Mouse", "Monitor", "Laptop", "Headphones"],
    "quantity": [2, 5, 3, 1, 4],
    "price_each": [1200, 400, 800, 6000, 360],
})
```

What exact scalar value does `orders["quantity"].sum()` return?

- [ ] **A.** `5`
- [ ] **B.** `14`
- [ ] **C.** `15`
- [ ] **D.** `20`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `5` is `len(orders)` (the row count), not the sum of quantities.
- **Option B (Incorrect):** `14` undercounts by `1`.
- **Option C (Correct):** `2 + 5 + 3 + 1 + 4 = 15`.
- **Option D (Incorrect):** `20` is the sum of quantities for the first 5 rows (`orders.head()`) in the notebook's `orders.csv`, not the 5-row DataFrame in the notes.

</details>

---

### 2. Question

Using the 5-row `orders` DataFrame from the lesson notes (`price_each = [1200, 400, 800, 6000, 360]`), what does `orders["price_each"].mean()` evaluate to?

- [ ] **A.** `876.0`
- [ ] **B.** `1752.0`
- [ ] **C.** `2848.0`
- [ ] **D.** `8760.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `876.0` divides `8760` by `10` instead of `5`.
- **Option B (Correct):** `1200 + 400 + 800 + 6000 + 360 = 8760`; dividing by `5` rows gives `8760 / 5 = 1752.0`.
- **Option C (Incorrect):** `2848.0` is `14240 / 5` (mean order revenue), not mean unit price `price_each`.
- **Option D (Incorrect):** `8760.0` is `.sum()`, not `.mean()`.

</details>

---

### 3. Question

Using the 5-row `orders` DataFrame from the lesson notes (`quantity = [2, 5, 3, 1, 4]`, `price_each = [1200, 400, 800, 6000, 360]`), what is the result of `(orders["quantity"] * orders["price_each"]).max()`?

- [ ] **A.** `2400`
- [ ] **B.** `4000`
- [ ] **C.** `6000`
- [ ] **D.** `14240`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `2400` is the row revenue for `Keyboard` (`2×1200`) and `Monitor` (`3×800`), which is smaller than `Laptop`.
- **Option B (Incorrect):** No row has a revenue of `4000`.
- **Option C (Correct):** The row revenues are `[2400, 2000, 2400, 6000, 1440]`; the maximum is `Laptop` at `1 × 6000 = 6000`.
- **Option D (Incorrect):** `14240` is `.sum()`, not `.max()`.

</details>

---

### 4. Question

On the 5-row `orders` DataFrame from the lesson notes (`quantity = [2, 5, 3, 1, 4]`, `price_each = [1200, 400, 800, 6000, 360]`), what does the Pandas expression `orders[orders["quantity"] >= 3]["price_each"].sum()` evaluate to?

- [ ] **A.** `1560`
- [ ] **B.** `5840`
- [ ] **C.** `7560`
- [ ] **D.** `8760`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Rows where `quantity >= 3` are `Mouse` (`quantity=5, price_each=400`), `Monitor` (`quantity=3, price_each=800`), and `Headphones` (`quantity=4, price_each=360`). Summing their `price_each` values gives `400 + 800 + 360 = 1560`.
- **Option B (Incorrect):** `5840` is `(quantity * price_each).sum()` for those 3 filtered rows (`2000 + 2400 + 1440 = 5840`), not `price_each.sum()`.
- **Option C (Incorrect):** `7560` incorrectly includes `Laptop` (`6000`, which has `quantity=1 < 3`).
- **Option D (Incorrect):** `8760` is the unfiltered `price_each.sum()` across all 5 rows.

</details>

---

### 5. Question

Using the 5-row `orders` DataFrame from the lesson notes (`quantity = [2, 5, 3, 1, 4]`, `price_each = [1200, 400, 800, 6000, 360]`), compute the exact absolute error `(orders["quantity"] * orders["price_each"].sum()).sum() - (orders["quantity"] * orders["price_each"]).sum()` between the buggy expression sum and the true revenue. (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `117160`

#### Explanations:
1. `orders["price_each"].sum() = 1200 + 400 + 800 + 6000 + 360 = 8760`.
2. `orders["quantity"].sum() = 2 + 5 + 3 + 1 + 4 = 15`.
3. Buggy Series sum = `15 × 8760 = 131400`.
4. True total revenue = `(2×1200) + (5×400) + (3×800) + (1×6000) + (4×360) = 2400 + 2000 + 2400 + 6000 + 1440 = 14240`.
5. Absolute difference = `131400 - 14240 = 117160`.

</details>

---

### 6. Question

In Cell 30 of `Building AI Workflows in LangChain.ipynb`, `df['price_each'].sum()` equals `128574.0`, and row index `4` of the buggy Series `df['quantity'] * df['price_each'].sum()` evaluates to `514296.0`. What is `quantity` on row index `4`?

- [ ] **A.** `2`
- [ ] **B.** `3`
- [ ] **C.** `4`
- [ ] **D.** `5`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `2 × 128574.0 = 257148.0`.
- **Option B (Incorrect):** `3 × 128574.0 = 385722.0`.
- **Option C (Correct):** `514296.0 ÷ 128574.0 = 4` (which also matches `Headphones` `quantity=4` printed in Cell 23).
- **Option D (Incorrect):** `5 × 128574.0 = 642870.0`.

</details>

---

### 7. Question

In Cell 30 of `Building AI Workflows in LangChain.ipynb`, given `df['price_each'].sum() = 128574.0` and row index `7` of `df['quantity'] * df['price_each'].sum()` equals `642870.0`, what is `quantity` on row index `7`?

- [ ] **A.** `4`
- [ ] **B.** `5`
- [ ] **C.** `10`
- [ ] **D.** `15`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `4 × 128574.0 = 514296.0`.
- **Option B (Correct):** `642870.0 ÷ 128574.0 = 5`.
- **Option C (Incorrect):** `10 × 128574.0 = 1285740.0`.
- **Option D (Incorrect):** `15 × 128574.0 = 1928610.0`.

</details>

---

### 8. Question

In `Building AI Workflows in LangChain.ipynb`, `orders` has `12` rows and `orders['price_each'].sum()` equals `128574.0`. What is `orders['price_each'].mean()` across all `12` rows?

- [ ] **A.** `10714.5`
- [ ] **B.** `11866.7`
- [ ] **C.** `12857.4`
- [ ] **D.** `25714.8`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `128574.0 ÷ 12 = 10714.5`.
- **Option B (Incorrect):** `11866.7` corresponds to `142400.0 ÷ 12` (mean order revenue), not mean `price_each`.
- **Option C (Incorrect):** `12857.4` divides by `10` rows instead of `12`.
- **Option D (Incorrect):** `25714.8` divides by `5` rows instead of `12`.

</details>

---

### 9. Question

Given that the 12-row `orders` DataFrame in `Building AI Workflows in LangChain.ipynb` has `orders['quantity'].sum() == 70`, what is `orders['quantity'].mean()` rounded to `2` decimal places?

- [ ] **A.** `5.00`
- [ ] **B.** `5.83`
- [ ] **C.** `6.00`
- [ ] **D.** `14.00`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `5.00` would correspond to `60 ÷ 12`.
- **Option B (Correct):** `70 ÷ 12 = 5.8333... ≈ 5.83`.
- **Option C (Incorrect):** `6.00` would correspond to `72 ÷ 12`.
- **Option D (Incorrect):** `14.00` divides `70` by `5` rows instead of `12`.

</details>

---

### 10. Question

In `Building AI Workflows in LangChain.ipynb`, the first 5 rows (`orders.head()` in Cell 23) have `quantity` values `[3, 10, 1, 2, 4]`, while all `12` rows in `orders` have a total `quantity` of `70`. What percentage of total units ordered comes from the first `5` rows?

- [ ] **A.** `20.00%`
- [ ] **B.** `28.57%`
- [ ] **C.** `41.67%`
- [ ] **D.** `71.43%`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `20` is the raw unit count (`3 + 10 + 1 + 2 + 4 = 20`), not the percentage.
- **Option B (Correct):** `(20 ÷ 70) × 100 = 28.5714...% ≈ 28.57%`.
- **Option C (Incorrect):** `41.67%` is `5 ÷ 12` (the fraction of rows, not units).
- **Option D (Incorrect):** `71.43%` is the remaining `50 ÷ 70` units from rows `5`–`11`.

</details>

---

### 11. Question

A customer support service invokes `extraction_chain` (`SupportTicket` with `order_id`, `category`, `wants_refund`) on `350` customer messages without errors. How many total scalar attribute values are populated across all `350` returned `SupportTicket` objects?

- [ ] **A.** `350`
- [ ] **B.** `700`
- [ ] **C.** `1050`
- [ ] **D.** `1750`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `350` is the number of `SupportTicket` objects, not the total attribute count.
- **Option B (Incorrect):** `700` corresponds to `2` fields per object (`ReviewInsight`), whereas `SupportTicket` has `3`.
- **Option C (Correct):** `350 objects × 3 fields per object = 1050` field values.
- **Option D (Incorrect):** `1750` multiplies by `5` (the number of `Literal` category options), not `3` fields.

</details>

---

### 12. Question

In Cell 17 and Cell 19 of the notebook, `faq_knowledge` contains `5` bulleted facts. Suppose each fact averages `22` tokens and the surrounding `faq_template` system prompt instructions add `48` tokens. After calling `.partial(knowledge=faq_knowledge)`, how many system-prompt tokens are pre-bound inside `faq_template` before any user `{question}` is passed? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `158`

#### Explanations:
1. Tokens from the `5` facts in `faq_knowledge` = `5 × 22 = 110` tokens.
2. Fixed instruction tokens in the system prompt = `48` tokens.
3. Total pre-bound system-prompt tokens = `110 + 48 = 158`.

</details>

---

### 13. Question

Cell 14's `long_text` has an exact length of `410` characters. If `summary_chain.invoke({"text": long_text, "max_sentences": 1})` outputs a `287`-character summary string, what is the character compression percentage `(1 - 287 / 410) × 100`?

- [ ] **A.** `25%`
- [ ] **B.** `30%`
- [ ] **C.** `41%`
- [ ] **D.** `70%`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `25%` compression would yield `307.5` characters.
- **Option B (Correct):** `410 - 287 = 123` characters removed; `(123 ÷ 410) × 100 = 30%`.
- **Option C (Incorrect):** `41%` does not match `123 ÷ 410`.
- **Option D (Incorrect):** `70%` is the retained proportion (`287 ÷ 410`), not the compression percentage.

</details>

---

### 14. Question

Adapting `ask_csv_copilot` to a healthcare DataFrame (as suggested in the notes) with columns `["patient_id", "age", "ward", "diagnosis", "bill_amount", "discharged"]`, what is the exact character length `len(", ".join(df.columns))`?

- [ ] **A.** `47`
- [ ] **B.** `52`
- [ ] **C.** `57`
- [ ] **D.** `62`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `47` counts only the column name characters (`10 + 3 + 4 + 9 + 11 + 10 = 47`) and omits all `", "` separators.
- **Option B (Incorrect):** `52` counts only 1 separator character per gap instead of 2 (`", "`).
- **Option C (Correct):** `47` characters across the 6 column names + `5` separators of length `2` (`", "`) = `47 + 10 = 57` characters (`"patient_id, age, ward, diagnosis, bill_amount, discharged"`).
- **Option D (Incorrect):** `62` overcounts by 5 characters.

</details>

---

### 15. Question

CloudNote's grounded `faq_chain` serves `2,500` user questions per day. Each invocation uses `210` input tokens and produces `35` output tokens. At `$0.15` per `1,000,000` input tokens and `$0.60` per `1,000,000` output tokens, what is the daily API cost?

- [ ] **A.** `$0.05250`
- [ ] **B.** `$0.07875`
- [ ] **C.** `$0.13125`
- [ ] **D.** `$1.31250`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `$0.05250` is only the output token cost (`2,500 × 35 × $0.60 / 1,000,000 = $0.0525`).
- **Option B (Incorrect):** `$0.07875` is only the input token cost (`2,500 × 210 × $0.15 / 1,000,000 = $0.07875`).
- **Option C (Correct):** Input cost (`$0.07875`) + Output cost (`$0.05250`) = `$0.13125`.
- **Option D (Incorrect):** `$1.31250` is `10×` too large (10 days of cost).

</details>

---

### 16. Question

In Cell 35, `analyze_reviews(reviews)` loops sequentially over a list of `60` customer reviews. If each `review_chain.invoke({"review": r})` call takes `0.75` seconds, how many seconds does `analyze_reviews(reviews)` take to return `results`?

- [ ] **A.** `30` seconds
- [ ] **B.** `45` seconds
- [ ] **C.** `60` seconds
- [ ] **D.** `80` seconds

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `30` seconds corresponds to `0.50` s/review.
- **Option B (Correct):** Sequential loop runtime = `60 × 0.75 = 45` seconds.
- **Option C (Incorrect):** `60` seconds corresponds to `1.00` s/review.
- **Option D (Incorrect):** `80` is `60 ÷ 0.75`, dividing instead of multiplying.

</details>

---

### 17. Question

Inspect the five `ChatPromptTemplate` objects defined in `Building AI Workflows in LangChain.ipynb`. Which counts of `(total_placeholders, partial_bound_variables, runtime_invoke_variables)` are exact? Select every correct statement.

- [ ] **A.** `extraction_template`: `(2, 1, 1)`
- [ ] **B.** `summary_template`: `(2, 0, 2)`
- [ ] **C.** `faq_template`: `(2, 1, 1)`
- [ ] **D.** `code_gen_template`: `(3, 0, 3)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** `{format_instructions}` and `{message}` -> `2` total; `format_instructions` bound via `.partial()` -> `1` partial, `1` runtime (`message`).
- **Option B (Correct):** `{max_sentences}` and `{text}` -> `2` total; no `.partial()` -> `0` partial, `2` runtime.
- **Option C (Correct):** `{knowledge}` and `{question}` -> `2` total; `knowledge` bound via `.partial()` -> `1` partial, `1` runtime (`question`).
- **Option D (Correct):** `{columns}`, `{sample_rows}`, and `{question}` -> `3` total; no `.partial()` -> `0` partial, `3` runtime.

</details>

---

### 18. Question

For the 12-row, 4-column `orders` DataFrame in `Building AI Workflows in LangChain.ipynb`, what do `eval("df.shape", {"df": orders, "pd": pd})` and `eval("df.size", {"df": orders, "pd": pd})` return?

- [ ] **A.** `(12, 4)` and `48`
- [ ] **B.** `(4, 12)` and `48`
- [ ] **C.** `(5, 4)` and `20`
- [ ] **D.** `(12, 4)` and `16`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `orders` has `12` rows and `4` columns (`order_id`, `product`, `quantity`, `price_each`), so `df.shape` is `(12, 4)` and `df.size` (total cells) is `12 × 4 = 48`.
- **Option B (Incorrect):** Pandas `shape` is `(rows, columns)`, not `(columns, rows)`.
- **Option C (Incorrect):** `(5, 4)` and `20` correspond to `orders.head()`, not the full 12-row `orders` DataFrame.
- **Option D (Incorrect):** `df.size` is `rows × columns` (`48`), not `rows + columns` (`16`).

</details>

---

### 19. Question

In Cell 35 of `Building AI Workflows in LangChain.ipynb`, `sample_reviews` contains `3` review strings, and `ReviewInsight` has `2` fields (`sentiment`, `one_line_summary`). When `results = analyze_reviews(sample_reviews)` completes successfully, what are `len(results)` and the total number of extracted string field values across `results`?

- [ ] **A.** `len(results) = 3`, total extracted field values = `6`
- [ ] **B.** `len(results) = 2`, total extracted field values = `6`
- [ ] **C.** `len(results) = 3`, total extracted field values = `3`
- [ ] **D.** `len(results) = 6`, total extracted field values = `12`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `analyze_reviews` appends one `ReviewInsight` per review (`3` objects), each containing `2` string fields (`sentiment` and `one_line_summary`), yielding `3 × 2 = 6` total field values.
- **Option B (Incorrect):** `len(results)` matches `len(sample_reviews)` (`3`), not the field count (`2`).
- **Option C (Incorrect):** Each `ReviewInsight` has `2` fields, not `1`.
- **Option D (Incorrect):** `sample_reviews` has `3` items, not `6`.

</details>

---

### 20. Question

Suppose `extraction_chain` parses `800` support messages into `SupportTicket` objects. Exactly `65%` of the tickets have a non-null `order_id` (`order_id != None`), and `30%` have `wants_refund == True`. How many tickets have `order_id == None`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `280`

#### Explanations:
1. Percentage of tickets with `order_id == None` = `100% - 65% = 35%`.
2. Count = `0.35 × 800 = 280` tickets (`wants_refund` does not affect the `order_id == None` count).

</details>

---

### 21. Question

Take the 5-row `orders` DataFrame from the lesson notes (whose current `(orders["quantity"] * orders["price_each"]).sum()` is `14240`). If every item's `quantity` doubles and every item's `price_each` receives a `10%` discount, what is the new total revenue?

- [ ] **A.** `25632`
- [ ] **B.** `28480`
- [ ] **C.** `12816`
- [ ] **D.** `27056`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Doubling `quantity` multiplies revenue by `2`, and a `10%` discount multiplies `price_each` by `0.9`. New revenue = `2 × 0.9 × 14240 = 1.8 × 14240 = 25632`.
- **Option B (Incorrect):** `28480` forgets the `10%` price discount (`2 × 14240`).
- **Option C (Incorrect):** `12816` applies the `10%` discount without doubling `quantity` (`0.9 × 14240`).
- **Option D (Incorrect):** `27056` equals `1.9 × 14240`, miscomputing `2 × 0.9`.

</details>

---

### 22. Question

An engineering team benchmarks two prompting strategies for `ask_csv_copilot` across `500` analyst questions:
- **Zero-shot `code_gen_template`**: `120` input tokens per call; `85%` succeed on the first try, while the remaining `15%` fail and trigger `1` retry call (`temperature=0.7`) each.
- **Few-shot `code_gen_template`**: `280` input tokens per call; `100%` succeed on the first try with `0` retries.

How many total LLM calls and total input tokens does each strategy consume across the `500` questions?

- [ ] **A.** Zero-shot: `575` calls (`69,000` input tokens); Few-shot: `500` calls (`140,000` input tokens)
- [ ] **B.** Zero-shot: `500` calls (`60,000` input tokens); Few-shot: `500` calls (`140,000` input tokens)
- [ ] **C.** Zero-shot: `575` calls (`69,000` input tokens); Few-shot: `575` calls (`161,000` input tokens)
- [ ] **D.** Zero-shot: `425` calls (`51,000` input tokens); Few-shot: `500` calls (`140,000` input tokens)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Zero-shot retries = `0.15 × 500 = 75`, so total zero-shot calls = `500 + 75 = 575`, using `575 × 120 = 69,000` input tokens. Few-shot has `0` retries (`500` calls), using `500 × 280 = 140,000` input tokens.
- **Option B (Incorrect):** Zero-shot omits the `75` retry calls.
- **Option C (Incorrect):** Few-shot had `0` retries (`500` calls, not `575`).
- **Option D (Incorrect):** `425` counts only first-try successes instead of all calls plus retries.

</details>

---

### 23. Question

A CloudNote workflow processes `1,200` customer inquiries per day sequentially:
1. All `1,200` inquiries pass through `extraction_chain` (`0.9` s per call).
2. `40%` of the inquiries (`480`) are then routed to `faq_chain` (`0.7` s per call).
3. Independently, `25%` of all `1,200` inquiries (`300`) are passed to `summary_chain` (`1.1` s per call).

What are the total LLM calls and total cumulative execution time in seconds?

- [ ] **A.** `1,980` calls and `1,746` seconds
- [ ] **B.** `1,980` calls and `1,416` seconds
- [ ] **C.** `1,680` calls and `1,416` seconds
- [ ] **D.** `2,400` calls and `2,160` seconds

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Total calls = `1,200 + 480 + 300 = 1,980`. Total time = `(1,200 × 0.9) + (480 × 0.7) + (300 × 1.1) = 1,080 + 336 + 330 = 1,746` seconds.
- **Option B (Incorrect):** `1,416` omits the `330` seconds from `summary_chain`.
- **Option C (Incorrect):** `1,680` omits `summary_chain`'s `300` calls.
- **Option D (Incorrect):** `2,400` calls assumes `100%` pass through `faq_chain`.

</details>

---

### 24. Question

Inspect the first `5` rows (`orders.head()`) of `Building AI Workflows in LangChain.ipynb` from Cell 23:
- Row 0: `Notebook`, `quantity=3`, `price_each=50.0`
- Row 1: `Pen`, `quantity=10`, `price_each=8.0`
- Row 2: `Laptop`, `quantity=1`, `price_each=55000.0`
- Row 3: `Notebook`, `quantity=2`, `price_each=50.0`
- Row 4: `Headphones`, `quantity=4`, `price_each=1200.0`

Which quantitative statements about `orders.head()` are exact? Select every correct statement.

- [ ] **A.** `orders.head()["quantity"].sum()` equals `20`
- [ ] **B.** `orders.head()["product"].nunique()` equals `4`
- [ ] **C.** `Laptop` accounts for approximately `91.47%` of `orders.head()`'s total revenue (`60130.0`)
- [ ] **D.** `Notebook` rows (`0` and `3`) contribute `250.0` in combined revenue

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** `3 + 10 + 1 + 2 + 4 = 20`.
- **Option B (Correct):** The distinct products in `orders.head()` are `Notebook`, `Pen`, `Laptop`, and `Headphones` (`4` unique products; the 5th unique product appears in rows `5`–`11`).
- **Option C (Correct):** `55000.0 ÷ 60130.0 × 100 ≈ 91.468% ≈ 91.47%`.
- **Option D (Correct):** Row 0 (`3 × 50.0 = 150.0`) + Row 3 (`2 × 50.0 = 100.0`) = `250.0`.

</details>

---

### 25. Question

In Cell 35, `analyze_reviews` runs `review_chain` on `150` product reviews. Suppose `10%` of the `150` reviews fail `PydanticOutputParser` validation on the first attempt and are retried once (`+1` call each), and `30%` of the `150` reviews are classified as `"negative"`, each triggering `extraction_chain` (`1` call each) to open a `SupportTicket`. How many total LLM invocations occur?

- [ ] **A.** `165`
- [ ] **B.** `195`
- [ ] **C.** `210`
- [ ] **D.** `225`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `165` counts only `review_chain` calls (`150 + 15`) and omits the `45` `extraction_chain` calls.
- **Option B (Incorrect):** `195` omits the `15` retry calls (`150 + 45`).
- **Option C (Correct):** Initial `review_chain` (`150`) + retries (`0.10 × 150 = 15`) + `extraction_chain` on negative reviews (`0.30 × 150 = 45`) = `210` total LLM calls.
- **Option D (Incorrect):** `225` overcounts by `15`.

</details>

### 26. Question

Compare the API cost of processing `10,000` documents with `extraction_chain` (`240` input tokens and `45` output tokens per document) versus `summary_chain` (`650` input tokens and `90` output tokens per document), using `$0.15` per `1,000,000` input tokens and `$0.60` per `1,000,000` output tokens. How much more expensive is `summary_chain` than `extraction_chain`?

- [ ] **A.** `$0.630`
- [ ] **B.** `$0.885`
- [ ] **C.** `$1.515`
- [ ] **D.** `$2.145`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `$0.630` is the total cost of `extraction_chain` (`10,000 × (240×0.15 + 45×0.60) / 1,000,000 = $0.630`), not the difference.
- **Option B (Correct):** `summary_chain` costs `10,000 × (650×0.15 + 90×0.60) / 1,000,000 = $1.515`. Difference = `$1.515 - $0.630 = $0.885`.
- **Option C (Incorrect):** `$1.515` is the total cost of `summary_chain`, not the difference.
- **Option D (Incorrect):** `$2.145` is the sum `$1.515 + $0.630`, not the difference.

</details>

---

### 27. Question

In Cell 30 of `Building AI Workflows in LangChain.ipynb`, `df['price_each'].sum()` equals `128574.0`, and the buggy Series `df['quantity'] * df['price_each'].sum()` evaluates to `385722.0` at row `0`, `1285740.0` at row `1`, and `1928610.0` at row `11`. What is the sum of `quantity` across rows `0`, `1`, and `11`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `28`

#### Explanations:
1. Row `0`: `385722.0 ÷ 128574.0 = 3`.
2. Row `1`: `1285740.0 ÷ 128574.0 = 10`.
3. Row `11`: `1928610.0 ÷ 128574.0 = 15`.
4. Sum of quantities across rows `0`, `1`, and `11` = `3 + 10 + 15 = 28`.

</details>

---

### 28. Question

For the 5-row `orders` DataFrame in the lesson notes (`Keyboard: 2×1200`, `Mouse: 5×400`, `Monitor: 3×800`, `Laptop: 1×6000`, `Headphones: 4×360`), what percentage of total revenue (`14240`) is generated by orders with `quantity < 3`?

- [ ] **A.** `41.01%`
- [ ] **B.** `58.99%`
- [ ] **C.** `40.00%`
- [ ] **D.** `60.00%`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `41.01%` is the share from `quantity >= 3` (`5840 ÷ 14240`).
- **Option B (Correct):** Rows with `quantity < 3` are `Keyboard` (`2 × 1200 = 2400`) and `Laptop` (`1 × 6000 = 6000`), totaling `8400`. Percentage = `(8400 ÷ 14240) × 100 ≈ 58.99%`.
- **Option C (Incorrect):** `40.00%` represents `2 ÷ 5` of the row count, not revenue share.
- **Option D (Incorrect):** `60.00%` represents `3 ÷ 5` of the row count, not revenue share.

</details>

---

### 29. Question

An analyst runs `30` queries through `ask_csv_copilot` on a `5,000`-row DataFrame where each dictionary in `to_dict(orient="records")` requires `18` tokens. Compare the standard `df.head(2).to_dict(orient="records")` implementation against a buggy version that passes `df.to_dict(orient="records")` (all `5,000` rows). Which quantitative statements are true? Select every correct statement.

- [ ] **A.** The standard `df.head(2)` implementation sends `36` sample-row tokens per query and `1,080` sample-row tokens across all `30` queries
- [ ] **B.** The buggy all-rows implementation sends `90,000` sample-row tokens per query and `2,700,000` sample-row tokens across all `30` queries
- [ ] **C.** Using `df.head(2)` saves `2,698,920` sample-row tokens across the `30` queries
- [ ] **D.** Both implementations send the exact same number of tokens because `eval()` ignores `sample_rows`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `2 rows × 18 tokens = 36` tokens/query; `36 × 30 = 1,080` tokens total.
- **Option B (Correct):** `5,000 rows × 18 tokens = 90,000` tokens/query; `90,000 × 30 = 2,700,000` tokens total.
- **Option C (Correct):** `2,700,000 - 1,080 = 2,698,920` tokens saved.
- **Option D (Incorrect):** `sample_rows` is injected directly into `code_gen_template`'s system prompt on every `.invoke(...)` call.

</details>

---

### 30. Question

Each complex escalation ticket flows sequentially through three workflows from the lesson:
1. `extraction_chain`: `160` input tokens, `30` output tokens
2. `summary_chain`: `500` input tokens, `50` output tokens
3. `faq_chain`: `240` input tokens, `40` output tokens

At `$0.15` per `1,000,000` input tokens and `$0.60` per `1,000,000` output tokens, what is the total API cost for `5,000` such escalation tickets?

- [ ] **A.** `$0.675`
- [ ] **B.** `$0.360`
- [ ] **C.** `$1.035`
- [ ] **D.** `$1.200`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `$0.675` counts only input tokens (`5,000 × 900 × $0.15 / 1,000,000 = $0.675`).
- **Option B (Incorrect):** `$0.360` counts only output tokens (`5,000 × 120 × $0.60 / 1,000,000 = $0.360`).
- **Option C (Correct):** Per ticket: `160 + 500 + 240 = 900` input tokens and `30 + 50 + 40 = 120` output tokens. Across `5,000` tickets: `$0.675 + $0.360 = $1.035`.
- **Option D (Incorrect):** `$1.200` overestimates the cost.

</details>

---

### 31. Question

Cell 14's `long_text` has `60` words. Suppose `summary_chain.invoke({"text": long_text, "max_sentences": 1})` outputs a `42`-word summary (`30%` reduction), whereas `summary_chain.invoke({"text": long_text, "max_sentences": 2})` outputs a `51`-word summary (`15%` reduction). By what percentage is the `max_sentences=2` summary longer in words than the `max_sentences=1` summary?

- [ ] **A.** `15.00%`
- [ ] **B.** `17.65%`
- [ ] **C.** `21.43%`
- [ ] **D.** `30.00%`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `15.00%` is the reduction of `max_sentences=2` relative to `60`, not its percentage increase over `42`.
- **Option B (Incorrect):** `17.65%` computes `(51 - 42) ÷ 51` instead of dividing by the baseline `42`.
- **Option C (Correct):** `51 - 42 = 9` extra words; `(9 ÷ 42) × 100 ≈ 21.43%`.
- **Option D (Incorrect):** `30.00%` is the reduction of `max_sentences=1` relative to `60`.

</details>

---

### 32. Question

Compare `orders["product"].value_counts()` and `orders["product"].nunique()` on the 12-row `orders` DataFrame in `Building AI Workflows in LangChain.ipynb` (where Cell 34 confirms `nunique() == 5`, and `orders.head()` shows `Notebook` twice and `Pen`, `Laptop`, `Headphones` once each). Which statements are guaranteed true? Select every correct statement.

- [ ] **A.** `orders["product"].value_counts()` returns a `Series` of length `5`
- [ ] **B.** `orders["product"].value_counts().sum()` equals `12`
- [ ] **C.** `orders["product"].nunique()` returns `5`
- [ ] **D.** `orders["product"].value_counts()["Notebook"]` equals `1`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `value_counts()` produces one entry per unique non-null product, so its length equals `nunique() == 5`.
- **Option B (Correct):** Assuming non-null product names across the 12 rows (`orders.head()` has no nulls), summing all product counts equals the total row count `12`.
- **Option C (Correct):** Cell 34 explicitly outputs `Answer: 5` for `df['product'].nunique()`.
- **Option D (Incorrect):** `Notebook` already appears twice in just the first 5 rows (`orders.head()` indices `0` and `3`), so its count is at least `2`, never `1`.

</details>

---

### 33. Question

A team needs to run Cell 35's `analyze_reviews` on `2,000` product reviews where each `review_chain.invoke()` call takes `0.5` seconds. They compare running a single `analyze_reviews(reviews)` call on all `2,000` reviews sequentially versus splitting the `2,000` reviews evenly across `4` independent Python processes each calling `analyze_reviews` on `500` reviews concurrently. How many wall-clock seconds does the 4-process split save?

- [ ] **A.** `250` seconds
- [ ] **B.** `500` seconds
- [ ] **C.** `750` seconds
- [ ] **D.** `1,000` seconds

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `250` seconds is the wall-clock time of the 4-process run (`500 × 0.5 = 250` s), not the time saved.
- **Option B (Incorrect):** `500` seconds would be saved with `2` processes, not `4`.
- **Option C (Correct):** Single sequential run = `2,000 × 0.5 = 1,000` s; 4-process run = `(2,000 ÷ 4) × 0.5 = 250` s; wall-clock time saved = `1,000 - 250 = 750` seconds.
- **Option D (Incorrect):** `1,000` seconds is the full sequential runtime.

</details>

---

### 34. Question

In `Building AI Workflows in LangChain.ipynb`, the first 5 rows (`orders.head()` in Cell 23) have `price_each` values `[50.0, 8.0, 55000.0, 50.0, 1200.0]` (summing to `56308.0`), while all `12` rows have `orders['price_each'].sum() == 128574.0`. What is `orders.iloc[5:]['price_each'].sum()`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `72266`

#### Explanations:
1. Total `price_each` across rows `0`–`11` = `128574`.
2. Sum of `price_each` for rows `0`–`4` (`orders.head()`) = `50 + 8 + 55000 + 50 + 1200 = 56308`.
3. `orders.iloc[5:]['price_each'].sum()` (rows `5`–`11`) = `128574 - 56308 = 72266`.

</details>

---

### 35. Question

Suppose a ticketing pipeline processes `1,000` messages. Using `category: str` (as in Cell 4), `4%` of LLM replies output an invalid category `"general_help"`, each causing a downstream system failure costing `$2.50` in manual triage. Switching to `category: Literal["shipping", "refund", "product_defect", "billing", "other"]` (as in the notes) catches those `40` invalid values in `PydanticOutputParser` and retries them once at `$0.0001` per retry call (all `40` succeed on retry). What is the net cost savings?

- [ ] **A.** `$96.000`
- [ ] **B.** `$99.996`
- [ ] **C.** `$100.000`
- [ ] **D.** `$100.004`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `$96.000` does not match `40 × $2.50 - 40 × $0.0001`.
- **Option B (Correct):** Avoided manual triage cost = `40 × $2.50 = $100.000`. Retry LLM cost = `40 × $0.0001 = $0.004`. Net savings = `$100.000 - $0.004 = $99.996`.
- **Option C (Incorrect):** `$100.000` ignores the `$0.004` cost of the 40 retry calls.
- **Option D (Incorrect):** `$100.004` adds the retry cost instead of subtracting it.

</details>

---

### 36. Question

Trace `eval("df['product'].nunique()", {"df": orders, "pd": pd})` first on the 5-row `orders` DataFrame from the lesson notes and second on the 12-row `orders` DataFrame from `Building AI Workflows in LangChain.ipynb`. What tuple of values `(notes_result, notebook_result)` is returned?

- [ ] **A.** `(5, 12)`
- [ ] **B.** `(5, 5)`
- [ ] **C.** `(4, 5)`
- [ ] **D.** `(12, 12)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `12` is the row count of the notebook's `orders.csv`, not `nunique()`.
- **Option B (Correct):** The notes' 5-row DataFrame has `5` unique products (`Keyboard`, `Mouse`, `Monitor`, `Laptop`, `Headphones`), and Cell 34 confirms the notebook's 12-row DataFrame also returns `5` for `df['product'].nunique()`.
- **Option C (Incorrect):** `4` is the number of columns, not unique products.
- **Option D (Incorrect):** Neither dataset has `12` unique products.

</details>

---

### 37. Question

Trace the execution of `sample_rows = orders.head(2).to_dict(orient="records")` on the 5-row `orders` DataFrame from the lesson notes:

```python
orders = pd.DataFrame({
    "order_id": [1, 2, 3, 4, 5],
    "product": ["Keyboard", "Mouse", "Monitor", "Laptop", "Headphones"],
    "quantity": [2, 5, 3, 1, 4],
    "price_each": [1200, 400, 800, 6000, 360],
})
sample_rows = orders.head(2).to_dict(orient="records")
```

Which expressions evaluate to `True`? Select every correct statement.

- [ ] **A.** `isinstance(sample_rows, list) and len(sample_rows) == 2`
- [ ] **B.** `sample_rows[0]["product"] == "Keyboard"`
- [ ] **C.** `sample_rows[1]["price_each"] == 400`
- [ ] **D.** `len(sample_rows[0]) == 5`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `head(2).to_dict(orient="records")` returns a `list` of `2` dictionaries.
- **Option B (Correct):** Row `0` has `"product": "Keyboard"`.
- **Option C (Correct):** Row `1` (`Mouse`) has `"price_each": 400`.
- **Option D (Incorrect):** Each row dictionary has `4` keys (`order_id`, `product`, `quantity`, `price_each`), not `5`.

</details>

---

### 38. Question

Trace what `ask_csv_copilot(orders, "What is total revenue?")` prints and returns on the 5-row `orders` DataFrame from the lesson notes if `code_gen_chain.invoke(...)` returns the string `"  (df['quantity'] * df['price_each']).sum()\n  "`:

```python
code = code_gen_chain.invoke(...).strip()
print("Generated code:", code)
result = eval(code, {"df": df, "pd": pd})
```

Which option shows the exact printed line and return value?

- [ ] **A.** Prints `Generated code: (df['quantity'] * df['price_each']).sum()` and returns `14240`
- [ ] **B.** Prints `Generated code:   (df['quantity'] * df['price_each']).sum()` and raises `SyntaxError`
- [ ] **C.** Prints `Generated code: (df['quantity'] * df['price_each']).sum()` and returns `142400.0`
- [ ] **D.** Prints `Generated code: (orders['quantity'] * orders['price_each']).sum()` and raises `NameError`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `.strip()` removes the leading two spaces and trailing `\n  `, printing `Generated code: (df['quantity'] * df['price_each']).sum()`, and `eval` binds `"df": df` (the 5-row `orders` DataFrame) to return `14240`.
- **Option B (Incorrect):** `.strip()` strips both leading spaces and trailing `\n  `, and `eval()` succeeds cleanly.
- **Option C (Incorrect):** `142400.0` is for the 12-row notebook `orders.csv`, whereas the 5-row notes DataFrame sums to `14240`.
- **Option D (Incorrect):** `.strip()` does not rewrite `df` to `orders`.

</details>

---

### 39. Question

Trace `result = eval("df['quantity'] * df['price_each'].sum()", {"df": orders, "pd": pd})` on the 5-row `orders` DataFrame from the lesson notes (`quantity = [2, 5, 3, 1, 4]`, `price_each = [1200, 400, 800, 6000, 360]`). What are `len(result)` and `result.iloc[4]`?

- [ ] **A.** `len(result) = 5`, `result.iloc[4] = 1440`
- [ ] **B.** `len(result) = 5`, `result.iloc[4] = 35040`
- [ ] **C.** `len(result) = 1`, `result.iloc[4] = 14240`
- [ ] **D.** `len(result) = 5`, `result.iloc[4] = 8760`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `1440` is `4 × 360`, ignoring the `.sum()` precedence bug.
- **Option B (Correct):** `df['price_each'].sum()` evaluates to `8760`. Multiplying the 5-element Series `df['quantity']` by `8760` yields a Series of length `5`, whose index `4` value is `4 × 8760 = 35040`.
- **Option C (Incorrect):** Without outer parentheses around `(df['quantity'] * df['price_each'])`, a Series of length `5` is returned, not a scalar.
- **Option D (Incorrect):** `8760` is `1 × 8760` (at index `3`, `Laptop`), not index `4` (`Headphones`).

</details>

---

### 40. Question

Suppose after running Cell 16 of `Building AI Workflows in LangChain.ipynb`:

```python
summary = summary_chain.invoke({"text": long_text, "max_sentences": 2})
print(summary, end="")
print("DONE")
```

where `summary` is `"First sentence. Second sentence.."` (matching Cell 16's trailing `..`). What exact text appears at the end of the printed output?

- [ ] **A.** `"Second sentence..\nDONE"` across two lines
- [ ] **B.** `"Second sentence..DONE"` on a single line with no newline before `DONE`
- [ ] **C.** `"Second sentence.DONE"` with the extra period removed
- [ ] **D.** `"DONE"` only, because `end=""` erases `summary`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Passing `end=""` to `print(summary, end="")` suppresses the trailing newline `"\n"`.
- **Option B (Correct):** Because `end=""` outputs nothing after `summary`, the subsequent `print("DONE")` immediately appends `"DONE"` on the same line: `"Second sentence..DONE"`.
- **Option C (Incorrect):** `end=""` does not strip characters from `summary`.
- **Option D (Incorrect):** `summary` is still printed in full.

</details>

---

### 41. Question

Trace Cell 21 of `Building AI Workflows in LangChain.ipynb`:

```python
print(faq_chain.invoke({"question": "How much is the Pro plan?"}))
print("---")
print(faq_chain.invoke({"question": "Can I use CloudNote on a Windows desktop app?"}))
print("---")
print(faq_chain.invoke({"question": "Do you support exporting to Microsoft Word?"}))
```

Given that each of the 3 `faq_chain.invoke(...)` replies in Cell 21 is a single line with no embedded `\n`, how many total lines of text are printed to stdout by Cell 21? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `5`

#### Explanations:
1. Line 1: `CloudNote's Pro plan costs 499 rupees per month, billed monthly or annually.`
2. Line 2: `---`
3. Line 3: `I don't know. Please contact human support for assistance.`
4. Line 4: `---`
5. Line 5: `I don't know. Please contact human support for assistance.`
6. Total `print()` statements = `5` lines printed to stdout.

</details>

---

### 42. Question

Trace Cell 4 of `Building AI Workflows in LangChain.ipynb`:

```python
class SupportTicket(BaseModel):
    order_id: Optional[str] = Field(description="The order number mentioned, if any, otherwise null")
    category: str = Field(description="One of: shipping, refund, product_defect, billing, other")
    wants_refund: bool = Field(description="True if the customer explicitly asks for a refund")

keys = SupportTicket.model_fields.keys()
print(len(keys), list(keys))
```

What exact output does that `print` statement produce?

- [ ] **A.** `3 ['order_id', 'category', 'wants_refund']`
- [ ] **B.** `5 ['shipping', 'refund', 'product_defect', 'billing', 'other']`
- [ ] **C.** `3 ['Optional', 'str', 'bool']`
- [ ] **D.** `2 ['order_id', 'wants_refund']`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `SupportTicket.model_fields` has `3` keys in definition order: `'order_id'`, `'category'`, and `'wants_refund'`, so `len(keys)` is `3` and `list(keys)` is `['order_id', 'category', 'wants_refund']`.
- **Option B (Incorrect):** Those `5` strings are category values inside the description, not model field names.
- **Option C (Incorrect):** `keys()` returns field names, not type annotations.
- **Option D (Incorrect):** `category` is also a field in `SupportTicket.model_fields`.

</details>

---

### 43. Question

Trace the state of `ticket` (Cell 9) and `ticket2` (Cell 10) after both cells execute in `Building AI Workflows in LangChain.ipynb`:

```python
# Cell 9 output: order_id='A1092' category='product_defect' wants_refund=True
# Cell 10 output: order_id=None category='shipping' wants_refund=False
```

Which Python expressions evaluate to `True`? Select every correct statement.

- [ ] **A.** `type(ticket) is type(ticket2)`
- [ ] **B.** `ticket.wants_refund and not ticket2.wants_refund`
- [ ] **C.** `len(ticket.order_id) == 5 and ticket2.order_id is None`
- [ ] **D.** `ticket.category == ticket2.category`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Both `ticket` and `ticket2` are instances of `SupportTicket`.
- **Option B (Correct):** `ticket.wants_refund` is `True` and `ticket2.wants_refund` is `False`, so `True and not False` is `True`.
- **Option C (Correct):** `len('A1092') == 5` and `ticket2.order_id is None` are both `True`.
- **Option D (Incorrect):** `'product_defect' != 'shipping'`.

</details>

---

### 44. Question

Trace Cell 2 of `Building AI Workflows in LangChain.ipynb` when executed on a local workstation (where `google.colab` is NOT installed) and `os.environ["OPENROUTER_API_KEY"] = "sk-or-demo-123"`:

```python
import os
from langchain_openai import ChatOpenAI
try:
    from google.colab import userdata
    OPENROUTER_API_KEY = userdata.get("OPENROUTER_API_KEY")
except Exception:
    OPENROUTER_API_KEY = os.environ.get("OPENROUTER_API_KEY")

if not OPENROUTER_API_KEY:
  raise ValueError("OPENROUTER_API_KEY not found in environment.")
```

What happens when Cell 2 finishes?

- [ ] **A.** `ModuleNotFoundError` is caught by `except Exception:`, `OPENROUTER_API_KEY` is assigned `"sk-or-demo-123"`, and no `ValueError` is raised
- [ ] **B.** `from google.colab import userdata` crashes the cell with an uncaught `ModuleNotFoundError`
- [ ] **C.** `OPENROUTER_API_KEY` becomes `None` and `ValueError` is raised
- [ ] **D.** `ChatOpenAI` raises an authentication error inside Cell 2

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `try:` catches the `ModuleNotFoundError` for `google.colab`, the `except Exception:` block reads `"sk-or-demo-123"` from `os.environ.get("OPENROUTER_API_KEY")`, and `if not OPENROUTER_API_KEY:` is `False`, completing cleanly.
- **Option B (Incorrect):** The import is wrapped inside `try ... except Exception:`.
- **Option C (Incorrect):** `"OPENROUTER_API_KEY"` is set to `"sk-or-demo-123"` (truthy), so no `ValueError` is raised.
- **Option D (Incorrect):** Cell 2 only imports `ChatOpenAI`; it does not instantiate or invoke it.

</details>

---

### 45. Question

Trace `eval("df[df['order_id'] > 1002]['quantity'].sum()", {"df": orders.head(), "pd": pd})` using the exact `orders.head()` output from Cell 23 of `Building AI Workflows in LangChain.ipynb`:

```rust
   order_id     product  quantity  price_each
0      1001    Notebook         3        50.0
1      1002         Pen        10         8.0
2      1003      Laptop         1     55000.0
3      1004    Notebook         2        50.0
4      1005  Headphones         4      1200.0
```

What integer value is returned?

- [ ] **A.** `6`
- [ ] **B.** `7`
- [ ] **C.** `17`
- [ ] **D.** `20`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `6` sums only rows `3` and `4` (`2 + 4`), missing row `2` (`1003 > 1002`).
- **Option B (Correct):** Rows with `order_id > 1002` are indices `2` (`1003`, `quantity=1`), `3` (`1004`, `quantity=2`), and `4` (`1005`, `quantity=4`). Their `quantity` sum is `1 + 2 + 4 = 7`.
- **Option C (Incorrect):** `17` uses `>= 1002` instead of `> 1002` (incorrectly including `1002` with `quantity=10`).
- **Option D (Incorrect):** `20` sums all 5 rows (`3 + 10 + 1 + 2 + 4`).

</details>

---

### 46. Question

Using the same Cell 23 `orders.head()` DataFrame (`1001 Notebook 3 50.0`, `1002 Pen 10 8.0`, `1003 Laptop 1 55000.0`, `1004 Notebook 2 50.0`, `1005 Headphones 4 1200.0`), what does `eval("df[df['product'] == 'Notebook']['price_each'].sum()", {"df": orders.head(), "pd": pd})` evaluate to?

- [ ] **A.** `50.0`
- [ ] **B.** `100.0`
- [ ] **C.** `250.0`
- [ ] **D.** `5.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `50.0` is the `price_each` of a single `Notebook` row, not the sum across both `Notebook` rows.
- **Option B (Correct):** `Notebook` appears at indices `0` and `3`, each with `price_each = 50.0`; `50.0 + 50.0 = 100.0`.
- **Option C (Incorrect):** `250.0` is `(quantity * price_each).sum()` for `Notebook` (`3×50 + 2×50`), not `price_each.sum()`.
- **Option D (Incorrect):** `5.0` is `quantity.sum()` for `Notebook` (`3 + 2`).

</details>

---

### 47. Question

Trace Cell 35 of `Building AI Workflows in LangChain.ipynb` after filling in the blanks properly (`review_chain = review_template | llm | parser`):

```python
def analyze_reviews(reviews):
    results = []
    for r in reviews:
        insight = review_chain.invoke({"review": r})
        results.append(insight)
    return results

sample_reviews = [
    "This laptop is amazing, fast, and the battery lasts all day. Best purchase this year.",
    "Arrived with a cracked screen and customer support never responded. Very disappointed.",
    "Good sound quality but the battery life is way shorter than advertised.",
]
```

Which execution trace statements are true when calling `out = analyze_reviews(sample_reviews)`? Select every correct statement.

- [ ] **A.** `review_chain.invoke` executes `3` times inside the `for` loop
- [ ] **B.** `isinstance(out, list)` is `True` and `len(out) == 3`
- [ ] **C.** `isinstance(out[0], ReviewInsight)` is `True`
- [ ] **D.** Running `for insight in analyze_reviews(sample_reviews): print(insight)` after `out = analyze_reviews(sample_reviews)` triggers `3` total LLM calls across both calls combined

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `len(sample_reviews) == 3`, so the loop invokes `review_chain` `3` times.
- **Option B (Correct):** `results` is a `list` of length `3`.
- **Option C (Correct):** `review_chain` ends with `PydanticOutputParser(pydantic_object=ReviewInsight)`, so each appended `insight` is a `ReviewInsight` instance.
- **Option D (Incorrect):** Calling `analyze_reviews(sample_reviews)` a second time runs the 3-iteration loop again, totaling `3 + 3 = 6` LLM calls across both calls combined.

</details>

---

### 48. Question

Using Cell 23's `orders.head()` DataFrame (`quantity = [3, 10, 1, 2, 4]` at indices `0, 1, 2, 3, 4`), what whole number does `eval("df.loc[0:2, 'quantity'].sum()", {"df": orders.head(), "pd": pd})` return? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `14`

#### Explanations:
1. In Pandas, label-based `.loc[0:2, 'quantity']` is inclusive of BOTH start (`0`) and stop (`2`) labels.
2. Rows `0`, `1`, and `2` have `quantity` values `3`, `10`, and `1`.
3. `3 + 10 + 1 = 14`.

</details>

---

### 49. Question

Using the same Cell 23 `orders.head()` DataFrame (`quantity = [3, 10, 1, 2, 4]` at positions `0, 1, 2, 3, 4`), what does `eval("df.iloc[0:2]['quantity'].sum()", {"df": orders.head(), "pd": pd})` return?

- [ ] **A.** `10`
- [ ] **B.** `13`
- [ ] **C.** `14`
- [ ] **D.** `16`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `10` is only position `1` (`Pen`), omitting position `0` (`3`).
- **Option B (Correct):** Unlike `.loc`, position-based `.iloc[0:2]` is half-open (exclusive of stop index `2`), selecting only positions `0` and `1`: `3 + 10 = 13`.
- **Option C (Incorrect):** `14` is `.loc[0:2, 'quantity'].sum()`, which includes index `2` (`1`).
- **Option D (Incorrect):** `16` sums indices `0, 1, 2, 3` (`3 + 10 + 1 + 2`).

</details>

---

### 50. Question

Trace the two lines below on Cell 23's `orders` DataFrame (`columns = ['order_id', 'product', 'quantity', 'price_each']`):

```python
col_str = ", ".join(orders.columns)
print(col_str)
print(len(orders.columns), len(col_str.split(", ")))
```

What exact output is printed?

- [ ] **A.** Line 1: `order_id, product, quantity, price_each`; Line 2: `4 4`
- [ ] **B.** Line 1: `order_id,product,quantity,price_each`; Line 2: `4 1`
- [ ] **C.** Line 1: `order_id, product, quantity, price_each`; Line 2: `12 4`
- [ ] **D.** Line 1: `['order_id', 'product', 'quantity', 'price_each']`; Line 2: `4 4`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `", ".join(orders.columns)` joins the 4 column names with `", "` (comma + space), printing `order_id, product, quantity, price_each`. Splitting `col_str` back on `", "` yields 4 elements, matching `len(orders.columns) == 4`, so Line 2 prints `4 4`.
- **Option B (Incorrect):** The separator is `", "` (with a space), not `","`.
- **Option C (Incorrect):** `len(orders.columns)` is `4`, whereas `12` is `len(orders)` (row count).
- **Option D (Incorrect):** `", ".join(...)` returns a plain joined string, not a Python list representation with brackets and quotes.

</details>
