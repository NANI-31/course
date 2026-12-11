# Quantitative & Execution Trace Test (50 Questions) — LLM Fundamentals: How Language Models Work

---

### 1. Question

A language model has a fixed vocabulary of `100,000` tokens, and each token ID maps to a `150`-dimensional embedding vector.

How many total numerical values (parameters) are contained in the token embedding lookup table? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `15000000`

#### Explanations:
- **Step 1:** Each token in the `100,000`-token vocabulary requires a `150`-element vector.
- **Step 2:** `100,000 × 150 = 15,000,000` numerical values.

</details>

---

### 2. Question

In the Notes and Lecture Summary, an open-weight `Llama 3 7B` model has `7 billion` parameters and `Llama 3 405B` has `405 billion` parameters. Approximately how many times more parameters does `Llama 3 405B` have than `Llama 3 7B`?

- [ ] **A.** `5.79×`
- [ ] **B.** `57.86×`
- [ ] **C.** `398.0×`
- [ ] **D.** `578.6×`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Off by a factor of 10 (`405 / 70` instead of `405 / 7`).
- **Option B (Correct):** `405,000,000,000 / 7,000,000,000 = 405 / 7 ≈ 57.86×`.
- **Option C (Incorrect):** `398` is the additive difference (`405 − 7`), not the multiplicative ratio.
- **Option D (Incorrect):** Off by a factor of 10.

</details>

---

### 3. Question

Given raw next-token logits `[3.0, 2.0, 1.0]` for three candidate tokens at `temperature = 1.0`, what is the softmax probability of the highest-logit token (rounded to 4 decimal places)?

- [ ] **A.** `0.5000`
- [ ] **B.** `0.6652`
- [ ] **C.** `0.7311`
- [ ] **D.** `0.8668`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `0.5000` underestimates the exponential gap between `3.0` and `2.0, 1.0`.
- **Option B (Correct):** Using `e³ ≈ 20.0855`, `e² ≈ 7.3891`, `e¹ ≈ 2.7183`, sum `= 30.1929`. Thus `P(first) = 20.0855 / 30.1929 ≈ 0.6652`.
- **Option C (Incorrect):** `0.7311` is `e¹ / (e¹ + 1)`, which applies only to a 2-class logit gap of 1.
- **Option D (Incorrect):** `0.8668` corresponds to `temperature = 0.5`, not `1.0`.

</details>

---

### 4. Question

Suppose the raw logits for tokens `['Python', 'Java', 'Rust']` are `[4.0, 2.0, 1.0]`. If `temperature = 2.0` is applied before softmax, what are the resulting probabilities (rounded to 4 decimal places)?

- [ ] **A.** `[0.6285, 0.2312, 0.1402]`
- [ ] **B.** `[0.8438, 0.1142, 0.0420]`
- [ ] **C.** `[0.5714, 0.2857, 0.1429]`
- [ ] **D.** `[0.3333, 0.3333, 0.3333]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Dividing logits by `T = 2.0` gives `[2.0, 1.0, 0.5]`. Exponentiating: `e² ≈ 7.3891`, `e¹ ≈ 2.7183`, `e⁰·⁵ ≈ 1.6487`, sum `= 11.7561`. Ratios: `7.3891/11.7561 ≈ 0.6285`, `2.7183/11.7561 ≈ 0.2312`, `1.6487/11.7561 ≈ 0.1402`.
- **Option B (Incorrect):** `[0.8438, 0.1142, 0.0420]` is the `T = 1.0` distribution before dividing by `2.0`.
- **Option C (Incorrect):** `[4/7, 2/7, 1/7]` wrongly normalizes raw logits linearly instead of applying `exp()`.
- **Option D (Incorrect):** `T = 2.0` flattens the distribution somewhat, not all the way to uniform.

</details>

---

### 5. Question

Given raw logits `[2.0, 1.2, 0.4]` at `temperature = 0.5`, what is the softmax probability of the highest-logit token (rounded to 4 decimal places)?

- [ ] **A.** `0.6225`
- [ ] **B.** `0.8047`
- [ ] **C.** `0.9526`
- [ ] **D.** `0.4519`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `0.6225` is the `T = 1.0` probability for the top token (`e² / (e² + e¹·² + e⁰·⁴)`).
- **Option B (Correct):** Dividing `[2.0, 1.2, 0.4]` by `T = 0.5` gives `[4.0, 2.4, 0.8]`. Subtracting `4.0` gives `[0, -1.6, -3.2]`: `e⁰ = 1.0`, `e⁻¹·⁶ ≈ 0.2019`, `e⁻³·² ≈ 0.0408`, sum `= 1.2427`. Top probability `= 1.0 / 1.2427 ≈ 0.8047`.
- **Option C (Incorrect):** `0.9526` corresponds to a much lower temperature or larger logit gap.
- **Option D (Incorrect):** `0.4519` is smaller than the `T = 1.0` probability, which contradicts sharpening at `T = 0.5`.

</details>

---

### 6. Question

A sorted next-token probability distribution over 5 tokens is `[0.38, 0.27, 0.18, 0.10, 0.07]`. You apply `top_p` (nucleus) sampling with `p = 0.80`.

How many tokens remain eligible after the `top_p` cutoff? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `3`

#### Explanations:
- **Step 1:** Token 1 cumulative: `0.38 < 0.80`
- **Step 2:** Token 2 cumulative: `0.38 + 0.27 = 0.65 < 0.80`
- **Step 3:** Token 3 cumulative: `0.65 + 0.18 = 0.83 ≥ 0.80` (cutoff reached!)
- **Result:** `3` tokens survive.

</details>

---

### 7. Question

Given sorted next-token probabilities `[0.42, 0.28, 0.15, 0.15]`, you apply `top_p = 0.65` and renormalize the surviving tokens. What are the renormalized probabilities of the surviving tokens?

- [ ] **A.** `[0.60, 0.40]`
- [ ] **B.** `[0.42, 0.28]`
- [ ] **C.** `[0.4941, 0.3294, 0.1765]`
- [ ] **D.** `[0.65, 0.35]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `0.42 < 0.65`, and `0.42 + 0.28 = 0.70 ≥ 0.65`, so the first 2 tokens survive. Renormalizing: `0.42 / 0.70 = 0.60` and `0.28 / 0.70 = 0.40`.
- **Option B (Incorrect):** `[0.42, 0.28]` sums to `0.70`, not `1.0` (un-renormalized).
- **Option C (Incorrect):** That keeps 3 tokens (`0.85`), which exceeds the first crossing of `0.65`.
- **Option D (Incorrect):** `[0.65, 0.35]` does not preserve the ratio `0.42 : 0.28` (`3 : 2`).

</details>

---

### 8. Question

An LLM has a maximum context window of `16,384` tokens (input + output combined). A request sends `11,500` input tokens.

What is the maximum number of output tokens the model can generate before hitting the context window ceiling? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `4884`

#### Explanations:
- **Step 1:** Total context capacity = `input_tokens + output_tokens ≤ 16,384`.
- **Step 2:** `16,384 − 11,500 = 4,884` output tokens.

</details>

---

### 9. Question

Using the `gpt-4o` rates from Pre-Read 2 (`$2.50` per 1M input tokens, `$10.00` per 1M output tokens), what is the exact API cost of a single request with `12,000` input tokens and `3,000` output tokens?

- [ ] **A.** `$0.030`
- [ ] **B.** `$0.060`
- [ ] **C.** `$0.075`
- [ ] **D.** `$0.150`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `$0.030` counts only either input cost (`$0.030`) or output cost (`$0.030`), forgetting to add both.
- **Option B (Correct):** Input cost = `(12,000 / 1,000,000) × $2.50 = $0.030`. Output cost = `(3,000 / 1,000,000) × $10.00 = $0.030`. Total = `$0.030 + $0.030 = $0.060`.
- **Option C (Incorrect):** `$0.075` miscalculates input/output weights.
- **Option D (Incorrect):** `$0.150` applies the `$10.00` output rate to all `15,000` tokens.

</details>

---

### 10. Question

Using the `gpt-4o-mini` rates from Pre-Read 2 (`$0.15` per 1M input tokens, `$0.60` per 1M output tokens), what is the cost of a single request with `20,000` input tokens and `5,000` output tokens?

- [ ] **A.** `$0.003`
- [ ] **B.** `$0.006`
- [ ] **C.** `$0.015`
- [ ] **D.** `$0.060`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `$0.003` accounts for only half the total (input alone is `$0.003`, output alone is `$0.003`).
- **Option B (Correct):** Input = `(20,000 / 1e6) × $0.15 = $0.003`. Output = `(5,000 / 1e6) × $0.60 = $0.003`. Total = `$0.006`.
- **Option C (Incorrect):** `$0.015` applies `$0.60/1M` to all `25,000` tokens.
- **Option D (Incorrect):** `$0.060` is off by 10×.

</details>

---

### 11. Question

A technical specification contains `450` words and tokenizes into `630` subword tokens.

What is the average number of tokens per word? (Round to 1 decimal place)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `1.4`

#### Explanations:
- **Step 1:** `tokens_per_word = 630 / 450`
- **Step 2:** `630 / 450 = 7 / 5 = 1.4` tokens per word.

</details>

---

### 12. Question

In an illustrative 2D embedding space, `"king"` is at `(3, 2)`, `"man"` is at `(1, 0)`, and `"woman"` is at `(0, 2)`. Using the Notes' vector arithmetic formula `king - man + woman`, what coordinates does the result land at?

- [ ] **A.** `(4, 4)`
- [ ] **B.** `(2, 4)`
- [ ] **C.** `(2, 0)`
- [ ] **D.** `(4, 0)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `(4, 4)` adds `man` instead of subtracting `man`.
- **Option B (Correct):** `(3 − 1 + 0, 2 − 0 + 2) = (2, 4)`.
- **Option C (Incorrect):** `(2, 0)` subtracts `woman` instead of adding it.
- **Option D (Incorrect):** `(4, 0)` swaps signs on both `man` and `woman`.

</details>

---

### 13. Question

Using the Notes' Gini impurity formula `Gini = 1 - ∑ (pᵢ)²`, a 3-class distribution has probabilities `[0.70, 0.20, 0.10]`.

What is the Gini impurity? (Round to 2 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `0.46`

#### Explanations:
- **Step 1:** `0.70² + 0.20² + 0.10² = 0.49 + 0.04 + 0.01 = 0.54`.
- **Step 2:** `Gini = 1 − 0.54 = 0.46`.

</details>

---

### 14. Question

Using the Notes' Shannon entropy formula `Entropy = - ∑ pᵢ × log₂(pᵢ)`, what is the exact entropy in bits of a uniform 4-token distribution `[0.25, 0.25, 0.25, 0.25]`?

- [ ] **A.** `0.75` bits
- [ ] **B.** `1.00` bit
- [ ] **C.** `2.00` bits
- [ ] **D.** `4.00` bits

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `0.75` is the Gini impurity (`1 − 4 × 0.25² = 0.75`), not Entropy!
- **Option B (Incorrect):** `1.00` bit is the entropy of a 2-token uniform distribution `[0.5, 0.5]`.
- **Option C (Correct):** `log₂(0.25) = −2`, so `−4 × (0.25 × −2) = 2.00` bits.
- **Option D (Incorrect):** `4.00` exceeds the maximum possible entropy (`log₂(4) = 2`) for 4 outcomes.

</details>

---

### 15. Question

Using the binary cross-entropy formula from the Notes `BCE = -[ y × ln(p) + (1 - y) × ln(1 - p) ]` (with natural logarithm `ln`), what is the loss when the true label is `y = 1` and the predicted probability is `p = 0.8`? (Use `ln(0.8) ≈ -0.2231`)

- [ ] **A.** `0.2231`
- [ ] **B.** `0.8000`
- [ ] **C.** `1.6094`
- [ ] **D.** `-0.2231`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Since `y = 1`, `(1 − y) = 0`, so `BCE = −[ 1 × ln(0.8) + 0 ] = −(−0.2231) = 0.2231`.
- **Option B (Incorrect):** `0.8000` is the predicted probability `p`, not the cross-entropy loss.
- **Option C (Incorrect):** `1.6094` is `−ln(0.2)`, which would be the loss if `y = 0` (`−ln(1 − 0.8)`).
- **Option D (Incorrect):** Cross-entropy loss is non-negative due to the leading minus sign.

</details>

---

### 16. Question

In Step 5 of the Notes pipeline, a 3D context-aware embedding `[1.0, -2.0, 3.0]` is compared via dot product with a vocabulary token embedding `[2.0, 1.0, 0.5]`. What is the resulting raw logit score?

- [ ] **A.** `1.5`
- [ ] **B.** `5.5`
- [ ] **C.** `-1.5`
- [ ] **D.** `3.5`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `(1.0 × 2.0) + (−2.0 × 1.0) + (3.0 × 0.5) = 2.0 − 2.0 + 1.5 = 1.5`.
- **Option B (Incorrect):** `5.5` adds `+2.0` instead of `−2.0` for the middle term.
- **Option C (Incorrect):** `−1.5` reverses the sign of `1.5`.
- **Option D (Incorrect):** `3.5` drops the `−2.0` contribution.

</details>

---

### 17. Question

An LLM receives a `50`-token prompt and generates `120` output tokens autoregressively (one token per step). Which statements are quantitatively true? (Select all that apply.)

- [ ] **A.** The model performs `120` sequential output-generation steps.
- [ ] **B.** After all `120` output tokens are generated, the combined sequence length is `170` tokens.
- [ ] **C.** On the very first generation step (generating output token 1), the model processes `50` input tokens.
- [ ] **D.** On the 120th generation step, the model processes `170` input tokens before emitting token 120.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Generating `120` tokens one at a time takes `120` sequential steps.
- **Option B (Correct):** `50` prompt tokens `+ 120` generated tokens `= 170` total tokens.
- **Option C (Correct):** Step 1 starts from the `50`-token prompt.
- **Option D (Incorrect):** On the 120th step, `119` output tokens have been appended so far (`50 + 119 = 169` tokens go in); `170` is the length *after* appending token 120.

</details>

---

### 18. Question

In the Notes' token-pricing example, an advanced model costs `$10` per 1M tokens while a simpler older model costs `$2` per 1M tokens. For an application processing `25 million` tokens total, how much money is saved by using the simpler model?

- [ ] **A.** `$50`
- [ ] **B.** `$200`
- [ ] **C.** `$250`
- [ ] **D.** `$8`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `$50` is the total cost of the simpler model (`25 × $2 = $50`), not the savings.
- **Option B (Correct):** Advanced cost = `25 × $10 = $250`; simpler cost = `25 × $2 = $50`; savings = `$250 − $50 = $200` (or `25 × $8 = $200`).
- **Option C (Incorrect):** `$250` is the total cost of the advanced model.
- **Option D (Incorrect):** `$8` is the savings per 1 million tokens, not for 25 million tokens.

</details>

---

### 19. Question

Per Pre-Read 2 Section D, output generation latency scales roughly proportionally with output token count. If generating `50` output tokens takes `1.2` seconds on a hosted model, approximately how long will generating `500` output tokens take under the same load conditions?

- [ ] **A.** `1.2` seconds
- [ ] **B.** `6.0` seconds
- [ ] **C.** `12.0` seconds
- [ ] **D.** `24.0` seconds

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Latency is not constant across 10× more sequential output tokens.
- **Option B (Incorrect):** `6.0` seconds is only `5×` longer, whereas `500` is `10×` as many output tokens as `50`.
- **Option C (Correct):** `(500 / 50) × 1.2s = 10 × 1.2s = 12.0` seconds (assuming comparable input prefill overhead).
- **Option D (Incorrect):** `24.0` seconds corresponds to `20×` (`1,000` output tokens).

</details>

---

### 20. Question

A prompt of `12` tokens is mapped to `256`-dimensional token embeddings, and `256`-dimensional positional embeddings are added element-wise. What are the dimensions and total number of floating-point values in the resulting position-aware embedding matrix?

- [ ] **A.** Shape `(12, 256)` containing `3,072` floats
- [ ] **B.** Shape `(12, 512)` containing `6,144` floats
- [ ] **C.** Shape `(24, 256)` containing `6,144` floats
- [ ] **D.** Shape `(1, 256)` containing `256` floats

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Positional embeddings are *added* element-wise (not concatenated), preserving the `(12, 256)` shape and totaling `12 × 256 = 3,072` values.
- **Option B (Incorrect):** `512` would occur only if vectors were concatenated instead of added.
- **Option C (Incorrect):** Adding positional vectors does not double the sequence length from `12` to `24`.
- **Option D (Incorrect):** `(1, 256)` describes the single context-aware embedding *after* self-attention, not the 12-token sequence before self-attention.

</details>

---

### 21. Question

Compare `temperature = 0.5` versus `temperature = 2.0` on raw logits `[2.0, 0.0, -2.0]`. Which quantitative statements are true? (Select all that apply.)

- [ ] **A.** At `T = 0.5`, the scaled logits become `[4.0, 0.0, -4.0]`, giving top-token probability `≈ 0.9817`.
- [ ] **B.** At `T = 2.0`, the scaled logits become `[1.0, 0.0, -1.0]`, giving probabilities `[0.6652, 0.2447, 0.0900]`.
- [ ] **C.** Increasing `T` from `0.5` to `2.0` boosts the lowest-logit token's probability by `300×` (from `~0.0003` to `0.0900`).
- [ ] **D.** At `T = 0.5`, the third token's probability is higher than at `T = 2.0`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `e⁴ / (e⁴ + 1 + e⁻⁴) = 54.598 / (54.598 + 1 + 0.0183) ≈ 0.9817`.
- **Option B (Correct):** `[1.0, 0.0, -1.0]` differs from `[3, 2, 1]` by a constant `-2`, yielding exact softmax `[0.6652, 0.2447, 0.0900]`.
- **Option C (Correct):** At `T = 0.5`, token 3 is `0.0183 / 55.616 ≈ 0.000329` (`~0.0003`), versus `0.0900` at `T = 2.0` (~273–300× increase).
- **Option D (Incorrect):** Lower temperature *shrinks* tail probabilities, not increases them.

</details>

---

### 22. Question

Consider raw logits `[2.5, 1.5, 0.5, -0.5]` for 4 tokens `[A, B, C, D]`, with `top_p = 0.85` applied after temperature scaling. How many tokens survive `top_p = 0.85` at `T = 1.0` versus `T = 2.0`?

- [ ] **A.** `2` tokens at `T = 1.0`, and `3` tokens at `T = 2.0`
- [ ] **B.** `1` token at `T = 1.0`, and `2` tokens at `T = 2.0`
- [ ] **C.** `3` tokens at `T = 1.0`, and `2` tokens at `T = 2.0`
- [ ] **D.** `2` tokens at both `T = 1.0` and `T = 2.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** At `T = 1.0`, softmax probs are `[0.6439, 0.2369, 0.0871, 0.0321]`; cumulative after 2 tokens is `0.6439 + 0.2369 = 0.8808 ≥ 0.85` → `2` tokens. At `T = 2.0` (logits `[1.25, 0.75, 0.25, -0.25]`), probs flatten to `[0.4551, 0.2760, 0.1674, 0.1015]`; cumulative after 2 tokens is `0.7311 < 0.85`, and after 3 tokens is `0.8985 ≥ 0.85` → `3` tokens!
- **Option B (Incorrect):** At `T = 1.0`, 1 token is `0.6439 < 0.85`.
- **Option C (Incorrect):** Raising temperature flattens the distribution, causing *more* tokens (not fewer) to be needed to reach `p = 0.85`.
- **Option D (Incorrect):** `0.4551 + 0.2760 = 0.7311 < 0.85`, so 2 tokens are insufficient at `T = 2.0`.

</details>

---

### 23. Question

An engineering team handles `100,000` requests/day, averaging `1,000` input tokens and `500` output tokens per request. They route `80%` of simple requests (`80,000/day`) to `gpt-4o-mini` (`$0.15` in / `$0.60` out per 1M) and `20%` of complex requests (`20,000/day`) to `gpt-4o` (`$2.50` in / `$10.00` out per 1M).

What is the total 30-day monthly API cost in USD for this hybrid routing setup? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `5580`

#### Explanations:
- **Step 1 (`gpt-4o-mini` per request):** `(1,000/1e6)×0.15 + (500/1e6)×0.60 = $0.00015 + $0.00030 = $0.00045`
- **Step 2 (`gpt-4o` per request):** `(1,000/1e6)×2.50 + (500/1e6)×10.00 = $0.0025 + $0.0050 = $0.0075`
- **Step 3 (Daily hybrid cost):** `(80,000 × $0.00045) + (20,000 × $0.0075) = $36.00 + $150.00 = $186.00/day`
- **Step 4 (30-day monthly cost):** `30 × $186.00 = $5,580.00` (`5580`) — saving `$16,920/month` compared to `$22,500/month` if all 100k/day used `gpt-4o`.

</details>

---

### 24. Question

A chatbot has a `4,096`-token context window. Its system prompt takes `200` tokens, and `500` tokens must always be reserved for the assistant's upcoming reply. Each completed conversation turn (user + assistant) adds `400` tokens (`150` user + `250` assistant). What is the maximum number of complete prior turns that can fit before any turn must be dropped?

- [ ] **A.** `7` complete turns
- [ ] **B.** `8` complete turns
- [ ] **C.** `9` complete turns
- [ ] **D.** `10` complete turns

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `7` turns leave `3,396 − 2,800 = 596` tokens unused, enough for an 8th turn.
- **Option B (Correct):** Available budget for past turns `= 4,096 − 500 (reply) − 200 (system) = 3,396` tokens. Integer division `3,396 // 400 = 8` complete turns (`3,200` tokens used, `196` spare). Turn 9 (`3,600`) would overflow.
- **Option C (Incorrect):** `9 × 400 = 3,600 > 3,396`.
- **Option D (Incorrect):** `10 × 400 + 200 + 500 = 4,700 > 4,096`.

</details>

---

### 25. Question

A document-ingestion job sends `50,000` documents (input only, `$2.50` per 1M input tokens on `gpt-4o`). Each document has `1,000` words. In English, the tokenizer averages `1.25` tokens/word; in a rare technical/French batch, it averages `1.85` tokens/word. How much more does the technical/French batch cost in input fees?

- [ ] **A.** `$50.00`
- [ ] **B.** `$75.00`
- [ ] **C.** `$156.25`
- [ ] **D.** `$231.25`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `$50.00` miscalculates the token ratio difference (`0.60` tokens/word, not `0.40`).
- **Option B (Correct):** Extra tokens per doc = `1,000 × (1.85 − 1.25) = 600`. Across `50,000` docs, that is `30,000,000` extra tokens (`30M × $2.50 = $75.00`). Equivalently: `$231.25 − $156.25 = $75.00`.
- **Option C (Incorrect):** `$156.25` is the total cost of the English batch (`62.5M × $2.50`).
- **Option D (Incorrect):** `$231.25` is the total cost of the technical/French batch (`92.5M × $2.50`).

</details>

---

### 26. Question

In a miniature 3-token model, the context-aware embedding is `c = [1.0, 1.0]` and the 3 vocabulary embeddings are `v_A = [2.0, 1.0]`, `v_B = [1.0, 1.0]`, and `v_C = [0.0, 1.0]`. Computing dot products `c · v_i` followed by `temperature = 1.0` softmax, which statements are true? (Select all that apply.)

- [ ] **A.** The raw dot-product logits are `[3.0, 2.0, 1.0]`.
- [ ] **B.** The softmax probabilities are `[0.6652, 0.2447, 0.0900]`.
- [ ] **C.** The Shannon entropy of this distribution is `≈ 1.2009` bits and the Gini impurity is `≈ 0.4895`.
- [ ] **D.** Token `C` gets the highest probability because its dot product is smallest.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `1×2 + 1×1 = 3.0`; `1×1 + 1×1 = 2.0`; `1×0 + 1×1 = 1.0`.
- **Option B (Correct):** `softmax([3.0, 2.0, 1.0]) = [0.6652, 0.2447, 0.0900]`.
- **Option C (Correct):** `Entropy = −∑ p log₂ p ≈ 1.2009` bits; `Gini = 1 − (0.6652² + 0.2447² + 0.0900²) ≈ 0.4895`.
- **Option D (Incorrect):** Larger dot product yields larger logit and higher probability (`A` wins at `0.6652`).

</details>

---

### 27. Question

A company compares building a custom Module 2 Random Forest classifier (one-time training & engineering setup cost `$1,200`, inference compute cost `$0.00001` per prediction) against prompting `gpt-4o-mini` (`$0.00027` per request, as computed in Pre-Read 2 for `600` input / `300` output tokens).

At approximately how many total predictions does the Module 2 classifier break even with `gpt-4o-mini`? (Round to the nearest whole number of requests)

- [ ] **A.** `444,444` requests
- [ ] **B.** `4,615,385` requests
- [ ] **C.** `1,200,000` requests
- [ ] **D.** `12,000,000` requests

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `444,444` divides `$1,200` by `$0.0027` (off by 10×) and ignores the `$0.00001` inference cost.
- **Option B (Correct):** Per-request savings = `$0.00027 − $0.00001 = $0.00026`. Break-even = `$1,200 / $0.00026 = 4,615,384.6... ≈ 4,615,385` requests.
- **Option C (Incorrect):** `1,200,000` divides by `$0.001`.
- **Option D (Incorrect):** `12,000,000` divides by `$0.0001`.

</details>

---

### 28. Question

An LLM uses the `cl100k_base` vocabulary size of `100,277` tokens. Given a `20`-token prompt, the model generates `150` output tokens autoregressively, projecting its context-aware embedding via dot product across every vocabulary token at each generation step.

How many total vocabulary dot products are computed across the 150 generated output tokens? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `15041550`

#### Explanations:
- **Step 1:** Each of the `150` generated tokens requires scoring all `100,277` vocabulary embeddings via dot product.
- **Step 2:** `150 × 100,277 = 15,041,550` dot products.

</details>

---

### 29. Question

A financial report tokenizes to `140,000` tokens. You send it to a medium-context model whose hard limit is `128,000` tokens (input + output combined), and you must reserve `4,000` tokens for the model's generated analysis.

How many input tokens from the report cannot fit inside the window and must be dropped or chunked out? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `16000`

#### Explanations:
- **Step 1:** Maximum input tokens allowed = `128,000 − 4,000 = 124,000` tokens.
- **Step 2:** Excess input tokens dropped = `140,000 − 124,000 = 16,000` tokens.

</details>

---

### 30. Question

Consider raw logits `[4.0, 4.0, 2.0, 0.0]` where the top two candidate tokens tie exactly. Which statements hold when comparing `temperature = 1.0` vs `temperature = 0.5`? (Select all that apply.)

- [ ] **A.** At `T = 1.0`, the two tied top tokens each get probability `≈ 0.4643` (combined `0.9286`), while tokens 3 and 4 get `0.0628` and `0.0085`.
- [ ] **B.** At `T = 0.5`, the two tied top tokens each rise to `≈ 0.4954` (combined `0.9908`), squeezing tokens 3 and 4 down to `0.0091` and `0.0002`.
- [ ] **C.** Lowering `T` from `1.0` to `0.5` preserves the exact tie between tokens 1 and 2 (`P(1) == P(2)`), so either one can still be picked when sampling.
- [ ] **D.** Lowering `T` to `0.5` forces token 1 to become `1.0` and token 2 to drop to `0.0`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `e⁴ / (2e⁴ + e² + 1) = 54.598 / 117.585 ≈ 0.4643` each; `e² / 117.585 ≈ 0.0628`; `1 / 117.585 ≈ 0.0085`.
- **Option B (Correct):** At `T = 0.5` (`[8, 8, 4, 0]`), `e⁸ / (2e⁸ + e⁴ + 1) = 2980.96 / 6017.51 ≈ 0.4954` each.
- **Option C (Correct):** Equal logits remain equal after dividing by any positive `T`.
- **Option D (Incorrect):** Tied top logits share the probability mass equally (`~0.4954` each) rather than assigning `1.0` to index 0 alone.

</details>

---

### 31. Question

Using the exact Pre-Read 2 logits `[4.2, 3.9, 3.1, 2.8, 1.5, -2.0]` for `["practice", "immerse", "study", "travel", "memorize", "give up"]` and `top_p = 0.80`, how many tokens survive at `T = 0.3`, `T = 1.0`, and `T = 2.0` respectively?

- [ ] **A.** `2`, `3`, and `4` tokens
- [ ] **B.** `1`, `2`, and `3` tokens
- [ ] **C.** `2`, `2`, and `4` tokens
- [ ] **D.** `3`, `4`, and `5` tokens

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):**
  - At `T = 0.3`, probabilities are `[0.7128, 0.2622, ...]`: 1st is `0.7128 < 0.80`, 2nd reaches `0.9750 ≥ 0.80` → `2` tokens.
  - At `T = 1.0`, probabilities are `[0.4185, 0.3100, 0.1393, ...]`: cumulative `0.4185`, `0.7285 < 0.80`, `0.8678 ≥ 0.80` → `3` tokens.
  - At `T = 2.0`, probabilities are `[0.3088, 0.2658, 0.1782, 0.1533, ...]`: cumulative `0.3088`, `0.5746`, `0.7527 < 0.80`, `0.9060 ≥ 0.80` → `4` tokens.
- **Option B (Incorrect):** At `T = 0.3`, `0.7128 < 0.80`, so 1 token is not enough.
- **Option C (Incorrect):** At `T = 1.0`, 2 tokens only sum to `0.7285 < 0.80`.
- **Option D (Incorrect):** Every temperature tier needs one fewer token than listed here.

</details>

---

### 32. Question

An API endpoint processes prompts averaging `2,000` input tokens and `400` output tokens. Input prefill takes `0.1` seconds (parallel), and output generation streams at `80` output tokens/second. Which statements accurately quantify total request latency and daily compute time for `1,000` sequential requests? (Select all that apply.)

- [ ] **A.** Output generation takes `400 / 80 = 5.0` seconds per request, making total latency `0.1 + 5.0 = 5.1` seconds per request.
- [ ] **B.** Output generation accounts for `98.04%` (`5.0 / 5.1`) of total request latency.
- [ ] **C.** Running `1,000` such requests back-to-back takes `5,100` seconds (`85` minutes).
- [ ] **D.** Doubling input tokens from `2,000` to `4,000` doubles total latency from `5.1`s to `10.2`s.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `0.1s` prefill + `(400 / 80)s = 5.0s` decoding `= 5.1s`.
- **Option B (Correct):** `5.0 / 5.1 = 0.98039... ≈ 98.04%`.
- **Option C (Correct):** `1,000 × 5.1s = 5,100s = 85` minutes.
- **Option D (Incorrect):** Input is processed largely in parallel (`0.1s → ~0.2s`), whereas output length (`5.0s`) dominates latency.

</details>

---

### 33. Question

A production LLM uses `cl100k_base`'s vocabulary size `V = 100,277` and an embedding dimension `d = 4,096` (as cited in the Lecture Summary). Storing every embedding weight as a 4-byte (`32`-bit) float, approximately how much memory does just the token embedding table require?

- [ ] **A.** `~15.3 MB`
- [ ] **B.** `~156.7 MB`
- [ ] **C.** `~1.53 GB` (`~1,566.8 MB`)
- [ ] **D.** `~15.3 GB`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Off by 100×.
- **Option B (Incorrect):** Off by 10×.
- **Option C (Correct):** `100,277 × 4,096 × 4 bytes = 1,642,938,368 bytes`. Dividing by `1,024²` gives `1,566.83 MB`, and dividing by `1,024³` gives `1.53 GB`.
- **Option D (Incorrect):** Off by 10×.

</details>

---

### 34. Question

For a uniform 4-token distribution `probs = [0.25, 0.25, 0.25, 0.25]`, compare the Notes' Shannon Entropy (`-∑ pᵢ log₂ pᵢ`) and Gini Impurity (`1 - ∑ pᵢ²`). Which statement is exact?

- [ ] **A.** `Entropy = 2.00` bits and `Gini = 0.75`
- [ ] **B.** `Entropy = 0.75` bits and `Gini = 2.00`
- [ ] **C.** `Entropy = 1.00` bit and `Gini = 0.50`
- [ ] **D.** `Entropy = 2.00` bits and `Gini = 0.50`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `Entropy = −4 × (0.25 × −2) = 2.00` bits; `Gini = 1 − 4 × (0.25²) = 1 − 0.25 = 0.75`.
- **Option B (Incorrect):** Swaps Entropy and Gini values.
- **Option C (Incorrect):** `1.00` and `0.50` apply to a *2-class* uniform split (`[0.5, 0.5]`), not 4 classes.
- **Option D (Incorrect):** Gini for 4 equal classes is `0.75`, not `0.50`.

</details>

---

### 35. Question

Using binary cross-entropy `BCE = -[ y × ln(p) + (1 - y) × ln(1 - p) ]` from the Notes when the true class is `y = 1`, compare a confident correct prediction (`p = 0.9`, `ln(0.9) ≈ -0.1054`) against a confident wrong prediction (`p = 0.1`, `ln(0.1) ≈ -2.3026`). How much larger is the penalty for `p = 0.1`?

- [ ] **A.** `9×` larger
- [ ] **B.** `~21.85×` larger (`2.3026` vs `0.1054`)
- [ ] **C.** `0.80×` larger
- [ ] **D.** `100×` larger

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `0.9 / 0.1 = 9`, which ignores the logarithmic penalty of cross-entropy.
- **Option B (Correct):** At `p = 0.9`, `BCE = 0.1054`. At `p = 0.1`, `BCE = 2.3026`. Ratio `= 2.3026 / 0.1054 ≈ 21.85×`!
- **Option C (Incorrect):** `0.80` is just `0.9 − 0.1`.
- **Option D (Incorrect):** Ratio of logs is `~21.85`, not `100`.

</details>

---

### 36. Question

Trace the exact notebook execution from `LLM Fundamentals How Language Models Work.ipynb` (Cells 2–4):

```python
encoding = tiktoken.get_encoding("cl100k_base")
text = "Language models predict the next token."
tokens = encoding.encode(text)
```

Which values match the exact execution trace of `tokens`? (Select all that apply.)

- [ ] **A.** `len(tokens)` equals `7`.
- [ ] **B.** `tokens[0]` is `14126` (`'Language'`) and `tokens[-1]` is `13` (`'.'`).
- [ ] **C.** `tokens[3]` is `279`, which decodes to `' the'`.
- [ ] **D.** `tokens[1]` decodes to `'models'` without any leading space.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Observed output in Cell 4 has 7 lines (`14126, 4211, 7168, 279, 1828, 4037, 13`).
- **Option B (Correct):** Index `0` is `14126 -> 'Language'` and index `-1` is `13 -> '.'`.
- **Option C (Correct):** Index `3` (`tokens[3]`) is `279 -> ' the'`.
- **Option D (Incorrect):** `tokens[1]` (`4211`) decodes to `' models'` *with* a leading space.

</details>

---

### 37. Question

Trace Cells 5–7 of `LLM Fundamentals How Language Models Work.ipynb`:

```python
text2 = "language is the mode of communication and language."
tokens2 = encoding.encode(text2)
```

What are `len(tokens2)`, `tokens2[0]`, and `tokens2[7]` respectively?

- [ ] **A.** `9`, `11789`, `4221`
- [ ] **B.** `8`, `14126`, `14126`
- [ ] **C.** `9`, `11789`, `11789`
- [ ] **D.** `10`, `4221`, `13`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Cell 7 output is `[11789, 374, 279, 3941, 315, 10758, 323, 4221, 13]`: length is `9`, index `0` is `11789` (`'language'`), and index `7` is `4221` (`' language'`).
- **Option B (Incorrect):** Length is `9` (including `'.'`), and `14126` is capitalized `'Language'`.
- **Option C (Incorrect):** Index `7` has a leading space (`' language'`), so it gets `4221`, not `11789`.
- **Option D (Incorrect):** There are `9` tokens, not `10`.

</details>

---

### 38. Question

Trace Cell 8 of `LLM Fundamentals How Language Models Work.ipynb`:

```python
my_sentence = "I like to program in "
tokens = encoding.encode(my_sentence)
print("Number of tokens:", tokens)
```

What are the exact values of `len(tokens)` and `tokens[-1]`?

- [ ] **A.** `len(tokens) == 5`, `tokens[-1] == 304`
- [ ] **B.** `len(tokens) == 6`, `tokens[-1] == 220`
- [ ] **C.** `len(tokens) == 6`, `tokens[-1] == 13`
- [ ] **D.** `len(tokens) == 220`, `tokens[-1] == 6`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** That misses the trailing space `' '` in `"I like to program in "`.
- **Option B (Correct):** Cell 8 prints `[40, 1093, 311, 2068, 304, 220]`, which has length `6`, with `tokens[-1] == 220` decoding to `' '`.
- **Option C (Incorrect):** `13` is `'.'`, which is not in `my_sentence`.
- **Option D (Incorrect):** `220` is the last token ID, not the length.

</details>

---

### 39. Question

Trace `tokenize_word("lowest", merges)` using the 8 merges from Pre-Read 2:
```rust
1: ('w', 'e') -> 'we'
2: ('l', 'o') -> 'lo'
3: ('r', '</w>') -> 'r</w>'
4: ('s', 't') -> 'st'
5: ('st', '</w>') -> 'st</w>'
6: ('n', 'e') -> 'ne'
7: ('w', 'i') -> 'wi'
8: ('wi', 'd') -> 'wid'
```

What is the exact length of `tokenize_word("lowest", merges)` after all 8 merges are applied, and what is the token at index `1`?

- [ ] **A.** Length `3`, index `1` is `'we'`
- [ ] **B.** Length `4`, index `1` is `'o'`
- [ ] **C.** Length `3`, index `1` is `'st</w>'`
- [ ] **D.** Length `7`, index `1` is `'o'`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Starting from `['l', 'o', 'w', 'e', 's', 't', '</w>']`: Merge 1 → `'we'`; Merge 2 → `'lo'`; Merge 4 → `'st'`; Merge 5 → `'st</w>'`. Final list: `['lo', 'we', 'st</w>']` (length `3`, index `1` is `'we'`).
- **Option B (Incorrect):** `'l'` and `'o'` merge via Merge 2 (`'lo'`).
- **Option C (Incorrect):** `'st</w>'` is at index `2`, not index `1`.
- **Option D (Incorrect):** Length `7` is before any merges run.

</details>

---

### 40. Question

Trace `get_word_freqs` and `get_pair_counts` from Pre-Read 2 on `corpus = "cat car cart"`:

```python
word_freqs = get_word_freqs("cat car cart")
pairs = get_pair_counts(word_freqs)
```

Which pair has the highest count in `pairs`, and what is its exact count?

- [ ] **A.** `('c', 'a')` with count `3`
- [ ] **B.** `('a', 'r')` with count `3`
- [ ] **C.** `('t', '</w>')` with count `3`
- [ ] **D.** `('a', 't')` with count `2`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Words are `'c a t </w>'` (1), `'c a r </w>'` (1), `'c a r t </w>'` (1). Pair counts: `('c', 'a'): 3`, `('a', 'r'): 2`, `('t', '</w>'): 2`, `('a', 't'): 1`, `('r', '</w>'): 1`, `('r', 't'): 1`. Thus `('c', 'a')` wins with count `3`.
- **Option B (Incorrect):** `('a', 'r')` appears only in `"car"` and `"cart"` (count `2`).
- **Option C (Incorrect):** `('t', '</w>')` appears only in `"cat"` and `"cart"` (count `2`).
- **Option D (Incorrect):** `('a', 't')` appears only in `"cat"` (count `1`).

</details>

---

### 41. Question

Trace `fit_to_context(conversation, limit=45)` on the Pre-Read 2 airline conversation whose per-message token counts (from oldest to newest) are `[10, 11, 8, 10, 14, 11]`.

What exact `(len(kept), total)` tuple does `fit_to_context` return?

- [ ] **A.** `(3, 35)`
- [ ] **B.** `(4, 43)`
- [ ] **C.** `(5, 54)`
- [ ] **D.** `(2, 25)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `(3, 35)` is for `limit = 40`.
- **Option B (Correct):** Walking backward: `11` (`11 ≤ 45`) → `+ 14 = 25 ≤ 45` → `+ 10 = 35 ≤ 45` → `+ 8 = 43 ≤ 45` → `+ 11 = 54 > 45` (`break`). Result: `4` messages kept, `43` tokens used.
- **Option C (Incorrect):** `54 > 45` triggers `break` before appending the 5th message from the end.
- **Option D (Incorrect):** `(2, 25)` is for `limit = 25`.

</details>

---

### 42. Question

Trace this modified context-window simulation from Pre-Read 1:

```python
context_window_limit = 6
full_sequence = list(range(1, 21))  # 20 tokens
visible = full_sequence[-context_window_limit:]
invisible = full_sequence[:-context_window_limit]
```

Which statements accurately describe `visible` and `invisible`? (Select all that apply.)

- [ ] **A.** `visible` is `[15, 16, 17, 18, 19, 20]`.
- [ ] **B.** `invisible` is `[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14]`.
- [ ] **C.** `len(invisible)` equals `14` and `visible[0]` equals `15`.
- [ ] **D.** `visible` is `[1, 2, 3, 4, 5, 6]`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `full_sequence` holds `1..20` (length 20). `[-6:]` slices the last 6 elements: `[15, 16, 17, 18, 19, 20]`.
- **Option B (Correct):** `[:-6]` slices the first `20 − 6 = 14` elements: `[1..14]`.
- **Option C (Correct):** `len(invisible) == 14` and `visible[0] == 15`.
- **Option D (Incorrect):** `[1..6]` are the oldest tokens and are dropped into `invisible`.

</details>

---

### 43. Question

Trace `top_p_filter(vocab, probs, p)` from Pre-Read 2 on `vocab = ['a', 'b', 'c', 'd']`, `probs = np.array([0.12, 0.55, 0.08, 0.25])`, and `p = 0.75`:

```python
order = np.argsort(-probs)
sorted_words = [vocab[i] for i in order]
sorted_probs = probs[order]
cumulative = np.cumsum(sorted_probs)
cutoff = min(int(np.searchsorted(cumulative, p)) + 1, len(vocab))
```

What are the exact values of `sorted_words[:cutoff]` and `round(float(cumulative[cutoff-1]), 2)`?

- [ ] **A.** `['b', 'd']` and `0.80`
- [ ] **B.** `['a', 'b', 'c']` and `0.75`
- [ ] **C.** `['b']` and `0.55`
- [ ] **D.** `['b', 'd', 'a']` and `0.92`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `order` sorts descending: `['b', 'd', 'a', 'c']` with `sorted_probs = [0.55, 0.25, 0.12, 0.08]`. `cumulative = [0.55, 0.80, 0.92, 1.00]`. `np.searchsorted(cumulative, 0.75)` returns index `1` (`0.80 >= 0.75`), so `cutoff = 2`, returning `['b', 'd']` and `0.80`.
- **Option B (Incorrect):** `probs` are sorted descending first, not left in `[0.12, 0.55, ...]` order.
- **Option C (Incorrect):** `0.55 < 0.75`, so `'b'` alone does not reach `p = 0.75`.
- **Option D (Incorrect):** `0.80 >= 0.75` already stops at index `1` (`cutoff = 2`), so `'a'` is excluded.

</details>

---

### 44. Question

Trace the `training_text` bigram builder from Pre-Read 2:

```python
training_text = """
the cat sat on the mat the dog sat on the floor
the cat ran to the door the dog ran to the park
the cat sat on the chair the dog sat on the mat
""".split()

bigram_counts = defaultdict(Counter)
for i in range(len(training_text) - 1):
    bigram_counts[training_text[i]][training_text[i+1]] += 1
```

What exact dictionary does `dict(bigram_counts['sat'])` evaluate to, and how many total tokens are in `training_text`?

- [ ] **A.** `{'on': 4}` and `len(training_text) == 36`
- [ ] **B.** `{'on': 3, 'to': 1}` and `len(training_text) == 36`
- [ ] **C.** `{'on': 4}` and `len(training_text) == 35`
- [ ] **D.** `{'the': 4}` and `len(training_text) == 36`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** There are 3 lines × 12 words/line = `36` words in `training_text`. Across the text, `"sat"` appears 4 times (`"cat sat on"`, `"dog sat on"`, `"cat sat on"`, `"dog sat on"`), and every single time it is immediately followed by `"on"` (`{'on': 4}`).
- **Option B (Incorrect):** `"to"` follows `"ran"` (twice), never `"sat"`.
- **Option C (Incorrect):** `35` is the number of loop iterations (`len - 1`), whereas `len(training_text)` is `36`.
- **Option D (Incorrect):** `"the"` follows `"on"`, not `"sat"`.

</details>

---

### 45. Question

Trace `estimate_cost` from Pre-Read 2 with `input_tokens = 3200` and `output_tokens = 1200`:

```python
PRICING = {
    "gpt-4o-mini": {"input": 0.15, "output": 0.60},
    "gpt-4o":      {"input": 2.50, "output": 10.00},
}

def estimate_cost(model, input_tokens, output_tokens):
    rates = PRICING[model]
    cost = (input_tokens / 1_000_000) * rates["input"] + (output_tokens / 1_000_000) * rates["output"]
    return round(cost, 6)
```

What exact pair `(estimate_cost("gpt-4o-mini", 3200, 1200), estimate_cost("gpt-4o", 3200, 1200))` is returned?

- [ ] **A.** `(0.0012, 0.02)`
- [ ] **B.** `(0.00048, 0.008)`
- [ ] **C.** `(0.00072, 0.012)`
- [ ] **D.** `(0.012, 0.2)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** For `gpt-4o-mini`: `0.0032×0.15 + 0.0012×0.60 = 0.00048 + 0.00072 = 0.0012`. For `gpt-4o`: `0.0032×2.50 + 0.0012×10.00 = 0.008 + 0.012 = 0.02`.
- **Option B (Incorrect):** `(0.00048, 0.008)` includes only the input costs.
- **Option C (Incorrect):** `(0.00072, 0.012)` includes only the output costs.
- **Option D (Incorrect):** Off by a factor of 10×.

</details>

---

### 46. Question

Trace this `tiktoken` snippet based on `LLM Fundamentals How Language Models Work.ipynb`:

```python
encoding = tiktoken.get_encoding("cl100k_base")
s = "Language"
ids = encoding.encode(s)
roundtrip = encoding.decode(ids + [279, 4037, 13])
```

Given the notebook's observed IDs (`14126 -> 'Language'`, `279 -> ' the'`, `4037 -> ' token'`, `13 -> '.'`), what exact string does `roundtrip` evaluate to?

- [ ] **A.** `"Language the token."`
- [ ] **B.** `"Language thetoken."`
- [ ] **C.** `"Language  the  token ."`
- [ ] **D.** `"14126 the token."`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Concatenating the decoded pieces `'Language'` + `' the'` + `' token'` + `'.'` produces `"Language the token."`.
- **Option B (Incorrect):** Token `4037` includes its own leading space (`' token'`), so `' the'` and `' token'` remain separated by a space.
- **Option C (Incorrect):** Neither `'Language'` nor `'.'` has extra spaces, and `' the'` / `' token'` have only one leading space each.
- **Option D (Incorrect):** `ids` is `[14126]`, which `decode()` turns back into `'Language'`.

</details>

---

### 47. Question

Trace the Pre-Read 1 BPE tokenization output on an unseen word:

```python
new_word = "tokenization"
tokens = tokenize(new_word, merges)
print(tokens)
```

Actual output from Pre-Read 1:
```rust
['token', 'i', 'z', 'a', 't', 'i', 'o', 'n', '</w>']
```

What is `len(tokens)` returned for `"tokenization"` under these learned merges? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `9`

#### Explanations:
- **Step 1:** Count elements in `['token', 'i', 'z', 'a', 't', 'i', 'o', 'n', '</w>']`: `'token'` (1), `'i'` (2), `'z'` (3), `'a'` (4), `'t'` (5), `'i'` (6), `'o'` (7), `'n'` (8), `'</w>'` (9).
- **Result:** `9` tokens.

</details>

---

### 48. Question

Trace this buggy `top_p` function that omits sorting:

```python
def buggy_top_p(vocab, probs, p=0.45):
    cumulative = np.cumsum(probs)
    cutoff = np.searchsorted(cumulative, p) + 1
    return [vocab[i] for i in range(cutoff)]

vocab = ['rare1', 'rare2', 'rare3', 'dominant']
probs = np.array([0.05, 0.10, 0.15, 0.70])
print(buggy_top_p(vocab, probs, p=0.45))
```

What exact list does `print(...)` output?

- [ ] **A.** `['dominant']`
- [ ] **B.** `['rare1', 'rare2', 'rare3', 'dominant']`
- [ ] **C.** `['rare1', 'rare2', 'rare3']`
- [ ] **D.** `['rare3', 'dominant']`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `['dominant']` would be returned only if `probs` were sorted descending first (`0.70 >= 0.45`).
- **Option B (Correct):** Without sorting, `np.cumsum([0.05, 0.10, 0.15, 0.70])` is `[0.05, 0.15, 0.30, 1.00]`. `0.30 < 0.45`, so `searchsorted` lands on index `3` (`1.00 >= 0.45`), making `cutoff = 4` and returning all 4 tokens `['rare1', 'rare2', 'rare3', 'dominant']`!
- **Option C (Incorrect):** Cumulative at `'rare3'` is only `0.30 < 0.45`.
- **Option D (Incorrect):** `range(cutoff)` slices from index `0`, not index `2`.

</details>

---

### 49. Question

Trace the numerical-stability trick inside `softmax` from Pre-Read 1 and Pre-Read 2:

```python
def softmax(x, temperature=1.0):
    x = x / temperature
    exp_x = np.exp(x - np.max(x))
    return exp_x / exp_x.sum()

a = softmax(np.array([2.0, 1.0, 0.0]), temperature=1.0)
b = softmax(np.array([102.0, 101.0, 100.0]), temperature=1.0)
```

Which statements accurately describe arrays `a` and `b`? (Select all that apply.)

- [ ] **A.** Arrays `a` and `b` are mathematically identical (`[0.6652, 0.2447, 0.0900]`).
- [ ] **B.** Inside `b`, `x - np.max(x)` shifts `[102.0, 101.0, 100.0]` to `[0.0, -1.0, -2.0]`, keeping every exponent `≤ 1.0`.
- [ ] **C.** Without `- np.max(x)`, large logits like `1000.0` could cause `np.exp(1000.0)` to overflow to `inf` and produce `nan`.
- [ ] **D.** Adding `+100` to every logit multiplies `b[0]` by `e¹⁰⁰`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Softmax is shift-invariant: adding a constant `c = +100` to all logits multiplies numerator and denominator by `eᶜ`, cancelling out cleanly.
- **Option B (Correct):** `np.max([102, 101, 100]) = 102`, shifting `x` to `[0, -1, -2]` so `exp(x - max)` stays in `(0, 1]`.
- **Option C (Correct):** `np.exp(1000)` overflows float64 (`inf / inf = nan`), which `- np.max(x)` prevents.
- **Option D (Incorrect):** `e¹⁰⁰` cancels out between numerator and denominator.

</details>

---

### 50. Question

Trace a complete end-to-end miniature Transformer inference run:
- Input prompt tokenizes to `N = 8` tokens.
- Embedding dimension is `d = 64`.
- Vocabulary size is `V = 50,000`.
- Model generates `10` output tokens autoregressively (using `temperature = 0.8`, `top_p = 0.9`).

Which trace quantities across this full execution are exact? (Select all that apply.)

- [ ] **A.** Initial token embeddings + positional embeddings form an `(8, 64)` matrix (`512` values).
- [ ] **B.** Self-attention collapses/mixes the sequence into a single `(64,)` context-aware embedding vector at each step.
- [ ] **C.** Each of the `10` generation steps computes `50,000` dot products, applies temperature-scaled softmax + `top_p = 0.9` filtering, decodes 1 token ID, and appends it—producing `500,000` total vocabulary dot products and a final sequence of `18` tokens.
- [ ] **D.** The embedding dimension `d` grows from `64` to `50,000` after positional embeddings are added.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `8` tokens × `64` dimensions = `(8, 64)` (`512` floats).
- **Option B (Correct):** Per the Notes, self-attention outputs a single context-aware vector of the same dimension (`64`).
- **Option C (Correct):** `10` steps × `50,000` dot products/step = `500,000` dot products; final length = `8 + 10 = 18` tokens.
- **Option D (Incorrect):** Positional embeddings keep dimension `d = 64`; `V = 50,000` is the number of logits after vocabulary dot products.

</details>
