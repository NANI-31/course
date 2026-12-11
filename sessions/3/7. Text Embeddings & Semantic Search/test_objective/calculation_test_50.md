# Calculation & Execution Trace Test — Text Embeddings & Semantic Search (50 Questions)

### 1. Question

Compute the dot product `A · B` for `A = [2, -3, 5, 1]` and `B = [4, 2, -1, 3]`. (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `0`

#### Explanations:
- **Step 1:** Multiply corresponding elements: `(2 × 4) + (-3 × 2) + (5 × -1) + (1 × 3) = 8 - 6 - 5 + 3`.
- **Step 2:** Sum the products: `8 - 6 - 5 + 3 = 0`.

</details>

---

### 2. Question

What is the Euclidean (L2) norm `||u|| = √(∑ uᵢ²)` of the vector `u = [3, -4, 12]`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `13`

#### Explanations:
- **Step 1:** Square each component: `3² + (-4)² + 12² = 9 + 16 + 144 = 169`.
- **Step 2:** Take the square root: `||u|| = √169 = 13`.

</details>

---

### 3. Question

Compute the cosine similarity `cos(θ) = (A · B) / (||A|| × ||B||)` between `A = [1, 2, 2]` and `B = [2, 2, 1]`.

- [ ] **A.** `0.8889` (`8/9`)
- [ ] **B.** `0.6667` (`2/3`)
- [ ] **C.** `0.5000` (`1/2`)
- [ ] **D.** `0.9428` (`√8 / 3`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `A · B = 1×2 + 2×2 + 2×1 = 8`. Both norms equal `√(1² + 2² + 2²) = √9 = 3`. Thus `cos(θ) = 8 / (3 × 3) = 8/9 ≈ 0.8889`.
- **Option B (Incorrect):** `2/3` results from forgetting to multiply by the second vector's norm (`3`).
- **Option C (Incorrect):** `1/2` does not match `8/9`.
- **Option D (Incorrect):** `√8 / 3` miscalculates the numerator or norms.

</details>

---

### 4. Question

In Cell 4 of `Text Embeddings & Semantic Search.ipynb`, the semantic cosine similarity between FAQ 1 (`"How do I reset my password if I forgot it"`) and FAQ 2 (`"I cannot remember my login credentials and need to recover my account"`) is `0.7119`. What is their corresponding cosine distance `1 - cos(θ)`?

- [ ] **A.** `0.2881`
- [ ] **B.** `0.7119`
- [ ] **C.** `-0.2881`
- [ ] **D.** `1.7119`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Cosine distance = `1 - cos(θ) = 1 - 0.7119 = 0.2881`.
- **Option B (Incorrect):** `0.7119` is the cosine similarity, not the cosine distance.
- **Option C (Incorrect):** Cosine distance is `1 - cos(θ)`, not `cos(θ) - 1`.
- **Option D (Incorrect):** `1 + 0.7119 = 1.7119` adds instead of subtracting.

</details>

---

### 5. Question

What is the Euclidean distance `||A - B||₂` between `A = [2, 5, -1]` and `B = [-1, 1, -1]`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `5`

#### Explanations:
- **Step 1:** Compute `A - B = [2 - (-1), 5 - 1, -1 - (-1)] = [3, 4, 0]`.
- **Step 2:** Compute L2 norm: `√(3² + 4² + 0²) = √(9 + 16 + 0) = √25 = 5`.

</details>

---

### 6. Question

If you normalize the 2D vector `v = [6, 8]` into a unit vector `v̂ = v / ||v||`, what is `v̂`?

- [ ] **A.** `[0.6, 0.8]`
- [ ] **B.** `[0.3, 0.4]`
- [ ] **C.** `[0.4286, 0.5714]`
- [ ] **D.** `[0.75, 1.0]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `||v|| = √(6² + 8²) = √(36 + 64) = √100 = 10`. Dividing `[6, 8]` by `10` yields `[0.6, 0.8]` (which satisfies `0.6² + 0.8² = 1`).
- **Option B (Incorrect):** `[0.3, 0.4]` divides by `20` and has norm `0.5`, not `1`.
- **Option C (Incorrect):** `[0.4286, 0.5714]` divides by the L1 sum `6 + 8 = 14` instead of the L2 norm `10`.
- **Option D (Incorrect):** `[0.75, 1.0]` divides by `8` (`max`) instead of `10`.

</details>

---

### 7. Question

Select every true statement for the two unit vectors `u = [0.6, 0.8]` and `v = [5/13, 12/13]`.

- [ ] **A.** Both `||u|| = 1` and `||v|| = 1`
- [ ] **B.** Their cosine similarity equals their dot product `u · v = (3/5)(5/13) + (4/5)(12/13) = 63/65`
- [ ] **C.** Their cosine similarity is approximately `0.9692`
- [ ] **D.** Their cosine similarity equals `63/169`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `√(0.6² + 0.8²) = 1` and `√((5/13)² + (12/13)²) = √(169/169) = 1`.
- **Option B (Correct):** For unit vectors, `cos(θ) = u · v = 15/65 + 48/65 = 63/65`.
- **Option C (Correct):** `63 / 65 ≈ 0.96923`.
- **Option D (Incorrect):** The denominator is `5 × 13 = 65`, not `169`.

</details>

---

### 8. Question

For `u = [1, 0, -1]` and `v = [-2, 0, 2]`, select every accurate metric value.

- [ ] **A.** Dot product `u · v = -4`
- [ ] **B.** Product of norms `||u|| × ||v|| = 4`
- [ ] **C.** Cosine similarity `cos(θ) = -1.0`
- [ ] **D.** Cosine distance `1 - cos(θ) = 0.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `u · v = (1)(-2) + (0)(0) + (-1)(2) = -2 - 2 = -4`.
- **Option B (Correct):** `||u|| = √2`, `||v|| = √8 = 2√2`, so `||u|| × ||v|| = √2 × 2√2 = 4`.
- **Option C (Correct):** `cos(θ) = -4 / 4 = -1.0` (opposite directions, 180° apart).
- **Option D (Incorrect):** Cosine distance is `1 - (-1.0) = 2.0`, not `0.0`.

</details>

---

### 9. Question

In a Naive Bayes spam filter using the formula `P(A | B) = [P(B | A) × P(A)] / P(B)`, suppose `P(Spam) = 0.30`, `P("lottery" | Spam) = 0.50`, and `P("lottery") = 0.20`. What is `P(Spam | "lottery")`?

- [ ] **A.** `0.75`
- [ ] **B.** `0.15`
- [ ] **C.** `0.40`
- [ ] **D.** `0.60`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `(0.50 × 0.30) / 0.20 = 0.15 / 0.20 = 0.75`.
- **Option B (Incorrect):** `0.15` is only the numerator `P("lottery" | Spam) × P(Spam)` before dividing by `0.20`.
- **Option C (Incorrect):** `0.40` does not result from Bayes' theorem here.
- **Option D (Incorrect):** `0.60` is `0.30 / 0.50`, reversing the terms.

</details>

---

### 10. Question

What is the L2 norm of the keyword count vector `v = [2, 1, 0, 2, 0]`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `3`

#### Explanations:
- **Step 1:** Sum of squares: `2² + 1² + 0² + 2² + 0² = 4 + 1 + 0 + 4 + 0 = 9`.
- **Step 2:** Square root: `||v|| = √9 = 3`.

</details>

---

### 11. Question

Two document count vectors over a 4-word vocabulary are `dA = [1, 2, 0, 1]` and `dB = [2, 1, 3, 0]`. What is their dot product `dA · dB`?

- [ ] **A.** `4`
- [ ] **B.** `6`
- [ ] **C.** `3`
- [ ] **D.** `8`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `(1×2) + (2×1) + (0×3) + (1×0) = 2 + 2 + 0 + 0 = 4`.
- **Option B (Incorrect):** `6` is `||dA||² = 1 + 4 + 0 + 1`, not `dA · dB`.
- **Option C (Incorrect):** `3` ignores one of the overlapping positions.
- **Option D (Incorrect):** `8` miscalculates `0 × 3` or `1 × 0` as non-zero.

</details>

---

### 12. Question

What is the cosine similarity between `u = [1, 0, 1]` and `v = [0, 1, 0]`?

- [ ] **A.** `0.0`
- [ ] **B.** `0.5`
- [ ] **C.** `1.0`
- [ ] **D.** `-1.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `u · v = (1×0) + (0×1) + (1×0) = 0`. Since both norms are non-zero (`√2` and `1`), `cos(θ) = 0.0`.
- **Option B (Incorrect):** There are zero overlapping non-zero coordinates.
- **Option C (Incorrect):** `1.0` requires pointing in the same direction.
- **Option D (Incorrect):** `-1.0` requires opposite directions with negative dot product.

</details>

---

### 13. Question

Given `u = [1, -2, 2]` and `v = 4 × u = [4, -8, 8]`, select every true statement.

- [ ] **A.** `||u|| = 3` and `||v|| = 12`
- [ ] **B.** `u · v = 36`
- [ ] **C.** `cosine_similarity(u, v) = 1.0`
- [ ] **D.** `cosine_similarity(u, v) = 4.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `||u|| = √(1 + 4 + 4) = 3`, and scaling by `4` gives `||v|| = 4 × 3 = 12`.
- **Option B (Correct):** `u · v = 1×4 + (-2)×(-8) + 2×8 = 4 + 16 + 16 = 36`.
- **Option C (Correct):** `36 / (3 × 12) = 36 / 36 = 1.0`.
- **Option D (Incorrect):** Cosine similarity is always bounded in `[-1, 1]` and cannot equal `4.0`.

</details>

---

### 14. Question

Compute the cosine similarity between `u = [-2, 0, 0]` and `v = [5, 0, 0]`.

- [ ] **A.** `-1.0`
- [ ] **B.** `1.0`
- [ ] **C.** `-10.0`
- [ ] **D.** `0.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `u · v = -10`, `||u|| = 2`, `||v|| = 5`, so `cos(θ) = -10 / (2 × 5) = -1.0`.
- **Option B (Incorrect):** The vectors point in opposite directions along the first axis (`-x` vs `+x`).
- **Option C (Incorrect):** `-10` is the unnormalized dot product, not cosine similarity.
- **Option D (Incorrect):** The vectors are collinear (180° apart), not perpendicular.

</details>

---

### 15. Question

What is the Euclidean distance `||u - v||₂` between the two unit vectors `u = [1, 0]` and `v = [0, 1]`?

- [ ] **A.** `√2` (`≈ 1.4142`)
- [ ] **B.** `1.0`
- [ ] **C.** `2.0`
- [ ] **D.** `0.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `u - v = [1, -1]`, so `||u - v||₂ = √(1² + (-1)²) = √2 ≈ 1.4142`.
- **Option B (Incorrect):** `1.0` is the cosine distance `1 - 0`, not the Euclidean distance `√2`.
- **Option C (Incorrect):** `2.0` is the squared Euclidean distance `||u - v||₂²` (and the L1 Manhattan distance), not the L2 Euclidean distance.
- **Option D (Incorrect):** `u` and `v` are distinct vectors.

</details>

---

### 16. Question

For any two unit-length embedding vectors `u` and `v` (`||u|| = ||v|| = 1`), the squared Euclidean distance satisfies `||u - v||₂² = 2 - 2 × cos(θ)`. If `cos(θ) = 0.5`, what is the Euclidean distance `||u - v||₂`?

- [ ] **A.** `1.0`
- [ ] **B.** `0.5`
- [ ] **C.** `1.4142`
- [ ] **D.** `2.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `||u - v||₂² = 2 - 2(0.5) = 2 - 1 = 1`, so `||u - v||₂ = √1 = 1.0`.
- **Option B (Incorrect):** `0.5` is the cosine similarity (and cosine distance `1 - 0.5`), not `||u - v||₂`.
- **Option C (Incorrect):** `√2 ≈ 1.4142` occurs when `cos(θ) = 0`.
- **Option D (Incorrect):** `2.0` occurs when `cos(θ) = -1`.

</details>

---

### 17. Question

Compute the cosine similarity between `A = [3, 0, 4]` and `B = [0, 5, 12]`.

- [ ] **A.** `48/65` (`≈ 0.7385`)
- [ ] **B.** `12/17` (`≈ 0.7059`)
- [ ] **C.** `48/169` (`≈ 0.2840`)
- [ ] **D.** `63/65` (`≈ 0.9692`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `A · B = (3×0) + (0×5) + (4×12) = 48`. `||A|| = √(9 + 16) = 5` and `||B|| = √(25 + 144) = 13`. Thus `cos(θ) = 48 / (5 × 13) = 48/65 ≈ 0.7385`.
- **Option B (Incorrect):** `17` is not `||A|| × ||B||`.
- **Option C (Incorrect):** `169 = 13 × 13`, whereas `||A|| = 5`.
- **Option D (Incorrect):** `63/65` belongs to `[0.6, 0.8]` vs `[5/13, 12/13]`, not `[3, 0, 4]`.

</details>

---

### 18. Question

An embedding matrix generated by `all-MiniLM-L6-v2` for `2,500` chunks has shape `(2500, 384)` with `float32` elements (`4 bytes` each). How many bytes does it consume? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `3840000`

#### Explanations:
- **Step 1:** Total elements = `2,500 × 384 = 960,000` floats.
- **Step 2:** Multiply by `4 bytes` per `float32`: `960,000 × 4 = 3,840,000` bytes (3.84 MB).

</details>

---

### 19. Question

In a Naive Bayes spam classification dataset, `20%` of emails are spam (`P(Spam) = 0.20`), `60%` of spam emails contain `"lottery"` (`P("lottery" | Spam) = 0.60`), and `5%` of non-spam emails contain `"lottery"` (`P("lottery" | Not Spam) = 0.05`). Using total probability `P("lottery") = P("lottery"|Spam)P(Spam) + P("lottery"|Not Spam)P(Not Spam)` and Bayes' theorem, what is `P(Spam | "lottery")`?

- [ ] **A.** `0.75`
- [ ] **B.** `0.12`
- [ ] **C.** `0.60`
- [ ] **D.** `0.92`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `P("lottery") = (0.60 × 0.20) + (0.05 × 0.80) = 0.12 + 0.04 = 0.16`. Then `P(Spam | "lottery") = 0.12 / 0.16 = 0.75`.
- **Option B (Incorrect):** `0.12` is only the joint probability `P("lottery" ∩ Spam)`.
- **Option C (Incorrect):** `0.60` is `P("lottery" | Spam)`, not `P(Spam | "lottery")`.
- **Option D (Incorrect):** `0.92` miscalculates `P("lottery")`.

</details>

---

### 20. Question

Select every true comparison between dot product similarity and cosine similarity on `u = [2, 0]`, `v = [5, 0]`, `w = [1, 0]`, and `z = [1, 0]`.

- [ ] **A.** Dot product scores `(u, v)` at `10`, which is `10×` larger than `(w, z)` at `1`
- [ ] **B.** Cosine similarity scores both `(u, v)` and `(w, z)` identically at `1.0` because both pairs point in the exact same direction
- [ ] **C.** Because dot product scales with vector norms, a longer vector can beat a shorter vector even when both align identically with the query
- [ ] **D.** Cosine similarity is `10.0` for `(u, v)` and `1.0` for `(w, z)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `u · v = 2×5 = 10` whereas `w · z = 1×1 = 1`.
- **Option B (Correct):** Cosine similarity divides out `||u|| × ||v|| = 10`, yielding `1.0` for both pairs.
- **Option C (Correct):** Dot product rewards larger magnitudes (`||u||=2, ||v||=5`) even at the same angle `0°`.
- **Option D (Incorrect):** Cosine similarity normalizes by magnitudes and is `1.0` for both pairs.

</details>

---

### 21. Question

Using the lesson notes' 2D/3D vector relationship `king = queen + man − woman`, suppose `queen = [0.9, 0.2, 0.5]`, `man = [0.1, 0.8, 0.4]`, and `woman = [0.9, 0.8, 0.1]`. What vector is produced for `king`?

- [ ] **A.** `[0.1, 0.2, 0.8]`
- [ ] **B.** `[1.7, 0.2, 0.8]`
- [ ] **C.** `[0.1, 1.8, 0.8]`
- [ ] **D.** `[1.9, 1.8, 1.0]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Element-wise: `[0.9 + 0.1 - 0.9, 0.2 + 0.8 - 0.8, 0.5 + 0.4 - 0.1] = [0.1, 0.2, 0.8]`.
- **Option B (Incorrect):** `1.7` results from `0.9 + 0.9 - 0.1` instead of `0.9 + 0.1 - 0.9`.
- **Option C (Incorrect):** `1.8` adds `woman`'s second coordinate (`0.2 + 0.8 + 0.8`) instead of subtracting it.
- **Option D (Incorrect):** `[1.9, 1.8, 1.0]` adds all three vectors together.

</details>

---

### 22. Question

Using the lecture summary's analogy `Woman ≈ King - Queen + Man` with 2D vectors `King = [0.8, 0.8]`, `Queen = [0.8, 0.2]`, and `Man = [0.2, 0.2]`, compute the target vector `T = King - Queen + Man` and find its cosine similarity with candidate vector `C1 = [0.2, 0.8]` vs. candidate vector `C2 = [0.8, 0.2]`.

- [ ] **A.** `T = [0.2, 0.8]`; `cos(T, C1) = 1.0` and `cos(T, C2) ≈ 0.4706`, so `C1` is the closest match
- [ ] **B.** `T = [0.8, 0.2]`; `cos(T, C1) ≈ 0.4706` and `cos(T, C2) = 1.0`
- [ ] **C.** `T = [0.2, 0.8]`; `cos(T, C1) = 0.0` and `cos(T, C2) = 1.0`
- [ ] **D.** `T = [1.8, 1.2]`; `cos(T, C1) = 1.0` and `cos(T, C2) = 1.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `T = [0.8 - 0.8 + 0.2, 0.8 - 0.2 + 0.2] = [0.2, 0.8]`. It matches `C1` identically (`cos = 1.0`), while against `C2 = [0.8, 0.2]`, `T · C2 = 0.16 + 0.16 = 0.32` and `||T||² = 0.04 + 0.64 = 0.68`, giving `0.32 / 0.68 = 8/17 ≈ 0.4706`.
- **Option B (Incorrect):** Subtracting `Queen` from `King` gives `0.8 - 0.2 = 0.6` in y, plus `0.2` gives `0.8`, not `0.2`.
- **Option C (Incorrect):** `T` equals `C1`, so `cos(T, C1)` is `1.0`, not `0.0`.
- **Option D (Incorrect):** `[1.8, 1.2]` adds `Queen` instead of subtracting it.

</details>

---

### 23. Question

A team stores `15,000` chunk embeddings from `all-MiniLM-L6-v2` (dimension `384`). How many extra bytes of memory are required if they store the `(15000, 384)` matrix in `float64` (`8 bytes` per scalar) instead of `float32` (`4 bytes` per scalar)?

- [ ] **A.** `23,040,000` bytes (`23.04 MB`)
- [ ] **B.** `46,080,000` bytes (`46.08 MB`)
- [ ] **C.** `5,760,000` bytes (`5.76 MB`)
- [ ] **D.** `11,520,000` bytes (`11.52 MB`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Total floats = `15,000 × 384 = 5,760,000`. Switching from `4 bytes` (`float32`) to `8 bytes` (`float64`) adds `4 bytes` per float: `5,760,000 × 4 = 23,040,000` bytes (`23.04 MB`).
- **Option B (Incorrect):** `46,080,000` bytes is the total `float64` size, not the difference over `float32`.
- **Option C (Incorrect):** `5,760,000` is the count of scalar floats, not bytes.
- **Option D (Incorrect):** `11,520,000` corresponds to `2 bytes` per float (`float16`), not the `float64 - float32` delta.

</details>

---

### 24. Question

A knowledge base has `80` large manuals, and each manual is split into `12` chunks on average. All chunks are encoded using `SentenceTransformer("all-MiniLM-L6-v2")` into a `float32` matrix. Select every true statement about this embedding matrix.

- [ ] **A.** The matrix has `960` rows and shape `(960, 384)`
- [ ] **B.** The matrix holds `368,640` scalar floating-point values
- [ ] **C.** In `float32` (`4 bytes` per value), the matrix occupies `1,474,560` bytes
- [ ] **D.** Encoding `1` incoming user query adds `960` new dimensions to the matrix

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `80 × 12 = 960` chunks, each 384D -> shape `(960, 384)`.
- **Option B (Correct):** `960 × 384 = 368,640` floats.
- **Option C (Correct):** `368,640 × 4 = 1,474,560` bytes.
- **Option D (Incorrect):** A query becomes a single `(384,)` vector; it does not alter stored chunk matrix dimensionality.

</details>

---

### 25. Question

A query vector `q = [1, 0]` is scored against four candidate chunk vectors:
- `C1 = [3, 4]`
- `C2 = [1, 1]`
- `C3 = [4, 3]`
- `C4 = [0, 5]`
Compare the top-3 ranking produced by unnormalized dot product vs. cosine similarity.

- [ ] **A.** Dot product ranks `C3 (4.0) > C1 (3.0) > C2 (1.0)`, whereas cosine similarity ranks `C3 (0.8000) > C2 (0.7071) > C1 (0.6000)`
- [ ] **B.** Both dot product and cosine similarity produce the exact same order `C3 > C1 > C2`
- [ ] **C.** Cosine similarity ranks `C4 (1.0)` first because `||C4|| = 5`
- [ ] **D.** Dot product ranks `C2 (1.4142)` ahead of `C1 (0.6000)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Dot products with `[1, 0]` are `C3: 4.0`, `C1: 3.0`, `C2: 1.0`, `C4: 0.0`. Norms are `||C3||=5`, `||C1||=5`, `||C2||=√2`, `||C4||=5`, so cosine similarities are `C3: 4/5 = 0.8000`, `C2: 1/√2 ≈ 0.7071`, `C1: 3/5 = 0.6000`, `C4: 0.0`. Thus `C2` overtakes `C1` under cosine similarity.
- **Option B (Incorrect):** `C1` beats `C2` on dot product due to larger magnitude (`5` vs `√2`), while `C2` has a smaller angle (`45°` vs `53.1°`).
- **Option C (Incorrect):** `q · C4 = 0`, so `C4` scores `0.0` on both metrics.
- **Option D (Incorrect):** `q · C2 = 1.0`, not `1.4142`, and `q · C1 = 3.0`, not `0.6000`.

</details>

### 26. Question

A keyword search pipeline constructs a document-term matrix over `500` documents and a `4,000`-word non-stopword vocabulary using `dtype=float` (`float64`, `8 bytes` per entry). How many total matrix entries and how many bytes of memory does this dense NumPy matrix occupy?

- [ ] **A.** `2,000,000` entries occupying `16,000,000` bytes (`16.0 MB`)
- [ ] **B.** `2,000,000` entries occupying `8,000,000` bytes (`8.0 MB`)
- [ ] **C.** `192,000` entries occupying `768,000` bytes (`0.768 MB`)
- [ ] **D.** `4,500` entries occupying `36,000` bytes (`36 KB`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Total entries = `500 × 4,000 = 2,000,000`. In `float64` (`8 bytes` per entry), memory = `2,000,000 × 8 = 16,000,000` bytes.
- **Option B (Incorrect):** `8,000,000` bytes assumes `float32` (`4 bytes`), not `dtype=float` (`float64`, `8 bytes`).
- **Option C (Incorrect):** `192,000` corresponds to `500 × 384`, which is a dense `all-MiniLM-L6-v2` matrix, not a `4,000`-word document-term matrix.
- **Option D (Incorrect):** `4,500` adds `500 + 4,000` instead of multiplying.

</details>

---

### 27. Question

A hybrid retrieval system scores chunks with `hybrid_score = 0.7 × semantic_sim + 0.3 × keyword_sim`. Given three candidate chunks:
- Chunk A: `semantic_sim = 0.80`, `keyword_sim = 0.20`
- Chunk B: `semantic_sim = 0.60`, `keyword_sim = 0.90`
- Chunk C: `semantic_sim = 0.90`, `keyword_sim = 0.00`
Rank the three chunks from highest to lowest `hybrid_score`.

- [ ] **A.** `B (0.69) > C (0.63) > A (0.62)`
- [ ] **B.** `C (0.90) > A (0.80) > B (0.60)`
- [ ] **C.** `A (0.62) > C (0.63) > B (0.69)`
- [ ] **D.** `B (0.75) > A (0.50) > C (0.45)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `A = 0.7(0.80) + 0.3(0.20) = 0.56 + 0.06 = 0.62`; `B = 0.7(0.60) + 0.3(0.90) = 0.42 + 0.27 = 0.69`; `C = 0.7(0.90) + 0.3(0.00) = 0.63`. Descending order is `B > C > A`.
- **Option B (Incorrect):** `C > A > B` ignores keyword scores completely.
- **Option C (Incorrect):** This orders ascending instead of descending.
- **Option D (Incorrect):** `0.75`, `0.50`, and `0.45` are unweighted averages `(sem + kw) / 2`, not `0.7 × sem + 0.3 × kw`.

</details>

---

### 28. Question

Given `u = [3, 4]` and `v = [6, 8]`, select every true statement comparing raw vs. unit-normalized vectors `û = u / ||u||` and `v̂ = v / ||v||`.

- [ ] **A.** `cosine_similarity(u, v) = 1.0`
- [ ] **B.** The Euclidean distance between raw vectors `||u - v||₂` is `5.0`, whereas the Euclidean distance between unit-normalized vectors `||û - v̂||₂` is `0.0`
- [ ] **C.** Both `û` and `v̂` equal `[0.6, 0.8]`
- [ ] **D.** `cosine_similarity(û, v̂) = 0.5`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `v = 2u`, so they point in the same direction and have cosine similarity `1.0`.
- **Option B (Correct):** `||[3, 4] - [6, 8]||₂ = ||[-3, -4]||₂ = 5.0`, while `û = [3/5, 4/5] = [0.6, 0.8]` and `v̂ = [6/10, 8/10] = [0.6, 0.8]`, giving `||û - v̂||₂ = 0.0`.
- **Option C (Correct):** Both normalize to `[0.6, 0.8]`.
- **Option D (Incorrect):** `û · v̂ = 0.6² + 0.8² = 1.0`, not `0.5`.

</details>

---

### 29. Question

A vector database stores `50,000` chunk embeddings from `all-MiniLM-L6-v2` in `float32` (`4 bytes` per float). When `1` incoming user query is compared against all `50,000` chunk vectors via dot products, how many total bytes do the stored embeddings occupy, and how many scalar multiplications occur across the `50,000` dot products?

- [ ] **A.** `76,800,000` bytes (`76.8 MB`) and `19,200,000` scalar multiplications
- [ ] **B.** `19,200,000` bytes (`19.2 MB`) and `76,800,000` scalar multiplications
- [ ] **C.** `153,600,000` bytes (`153.6 MB`) and `384,000` scalar multiplications
- [ ] **D.** `76,800,000` bytes (`76.8 MB`) and `50,000` scalar multiplications

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Total floats = `50,000 × 384 = 19,200,000`. Memory in `float32` = `19,200,000 × 4 = 76,800,000` bytes. Each of the `50,000` dot products performs `384` scalar multiplications, totaling `50,000 × 384 = 19,200,000` multiplications.
- **Option B (Incorrect):** This swaps the byte size and multiplication count.
- **Option C (Incorrect):** `153,600,000` is `float64`, and `384,000` is for `1,000` chunks instead of `50,000`.
- **Option D (Incorrect):** `50,000` counts only 1 multiplication per chunk rather than `384` per chunk.

</details>

---

### 30. Question

A retrieval step computes cosine similarities for 6 chunks: `[0.91, 0.84, 0.79, 0.72, 0.68, 0.45]`. It selects up to `top_k = 4` chunks that satisfy `similarity ≥ 0.75`. What is the mean similarity of the selected chunks? (Enter a decimal rounded to 4 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `0.8467`

#### Explanations:
- **Step 1:** Filter chunks meeting `similarity ≥ 0.75`: `0.91`, `0.84`, and `0.79` (only 3 chunks qualify, fewer than `top_k = 4`).
- **Step 2:** Compute their average: `(0.91 + 0.84 + 0.79) / 3 = 2.54 / 3 ≈ 0.846666...`, which rounds to `0.8467`.

</details>

---

### 31. Question

A corpus has `100` policy documents, each exactly `1,500` words long. Every document is split into non-overlapping `300`-word chunks, and all chunks are embedded with `all-MiniLM-L6-v2` in `float32` (`4 bytes` per float). How many bytes does the resulting chunk embedding matrix occupy? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `768000`

#### Explanations:
- **Step 1:** Chunks per document = `1,500 / 300 = 5`. Total chunks = `100 × 5 = 500`.
- **Step 2:** Matrix shape is `(500, 384)`, holding `500 × 384 = 192,000` floats.
- **Step 3:** Multiply by `4 bytes` per `float32`: `192,000 × 4 = 768,000` bytes.

</details>

---

### 32. Question

Given `x = [1, 1, 1, 1]` and `y = [1, -1, 1, -1]`, select every true statement for `x̂ = x / ||x||` and `ŷ = y / ||y||`.

- [ ] **A.** `||x|| = 2` and `||y|| = 2`
- [ ] **B.** `cosine_similarity(x, y) = 0.0`
- [ ] **C.** `||x̂ - ŷ||₂ = √2` (`≈ 1.4142`)
- [ ] **D.** `||x̂ - ŷ||₂ = 0.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `||x|| = √(1+1+1+1) = 2` and `||y|| = √(1+1+1+1) = 2`.
- **Option B (Correct):** `x · y = 1 - 1 + 1 - 1 = 0`, so `cos(θ) = 0.0`.
- **Option C (Correct):** `x̂ = [0.5, 0.5, 0.5, 0.5]` and `ŷ = [0.5, -0.5, 0.5, -0.5]`, so `x̂ - ŷ = [0, 1, 0, 1]` and `||x̂ - ŷ||₂ = √(0 + 1 + 0 + 1) = √2`.
- **Option D (Incorrect):** `x̂` and `ŷ` are orthogonal unit vectors, not equal.

</details>

---

### 33. Question

In a Naive Bayes text classifier, `40%` of emails are Spam (`P(Spam) = 0.40`) and `60%` are Ham (`P(Ham) = 0.60`). For the word `W = "lottery"`, `P(W | Spam) = 0.50` and `P(W | Ham) = 0.10`. Compute `P(Spam | W)`.

- [ ] **A.** `0.7692` (`10/13`)
- [ ] **B.** `0.2000` (`1/5`)
- [ ] **C.** `0.8333` (`5/6`)
- [ ] **D.** `0.5000` (`1/2`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `P(W) = (0.50 × 0.40) + (0.10 × 0.60) = 0.20 + 0.06 = 0.26`. Then `P(Spam | W) = 0.20 / 0.26 = 10/13 ≈ 0.7692`.
- **Option B (Incorrect):** `0.20` is `P(W ∩ Spam)` before dividing by `P(W)`.
- **Option C (Incorrect):** `5/6` is `0.50 / (0.50 + 0.10)`, ignoring the priors `0.40` and `0.60`.
- **Option D (Incorrect):** `0.50` is `P(W | Spam)`, not `P(Spam | W)`.

</details>

---

### 34. Question

In `Text Embeddings & Semantic Search.ipynb` Cells 7–10, `docs` starts with 3 documents (`"The cat sat on the mat"`, `"A feline rested on the rug"`, `"The stock market crashed today"`), giving a `10`-word `vocab`. Suppose you add `"d4": "The dog sat on the rug"` and rebuild `vocab = sorted(set(w for d in docs.values() for w in tokenize(d)))`. What is the new length of `vocab`, and at what 0-based index does `"dog"` sit?

- [ ] **A.** Length `11`, with `"dog"` at index `2`
- [ ] **B.** Length `12`, with `"dog"` at index `3`
- [ ] **C.** Length `14`, with `"dog"` at index `1`
- [ ] **D.** Length `10`, because `"dog"` is treated as a synonym of `"cat"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Tokenizing `d4` yields `['dog', 'sat', 'rug']`. `'sat'` and `'rug'` are already in `vocab`; only `'dog'` is new, increasing `len(vocab)` from `10` to `11`. Sorted alphabetically: `['cat', 'crashed', 'dog', 'feline', 'market', 'mat', 'rested', 'rug', 'sat', 'stock', 'today']`, placing `'dog'` at index `2`.
- **Option B (Incorrect):** `'sat'` and `'rug'` are deduplicated by `set(...)`.
- **Option C (Incorrect):** Stop words `'the'` and `'on'` are stripped, and `'sat'`/`'rug'` already exist.
- **Option D (Incorrect):** Bag-of-words `vocab` does not merge synonyms.

</details>

---

### 35. Question

In Cell 23 of `Text Embeddings & Semantic Search.ipynb`, `pair3` has semantic cosine similarity `0.8744` (`arccos(0.8744) ≈ 29.0°`) while `pair5` has semantic cosine similarity `0.1717` (`arccos(0.1717) ≈ 80.1°`). Select every accurate geometric statement about these two pairs.

- [ ] **A.** `pair3`'s vectors form a much narrower angle (~`29°`) than `pair5`'s vectors (~`80°`), which are nearly perpendicular
- [ ] **B.** `pair3`'s cosine distance (`1 - 0.8744 = 0.1256`) is roughly `6.6×` smaller than `pair5`'s cosine distance (`1 - 0.1717 = 0.8283`)
- [ ] **C.** Both pairs are still closer than perpendicular (`90°`), since both cosine similarities are positive
- [ ] **D.** `pair5` has an angle greater than `90°` because `0.1717 < 0.5`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `29.0°` is acute and close to `0°`, whereas `80.1°` is close to `90°`.
- **Option B (Correct):** `0.8283 / 0.1256 ≈ 6.59`, so `pair5`'s cosine distance is ~6.6× larger.
- **Option C (Correct):** Angles > `90°` correspond to negative cosine similarities; positive cosines lie in `(0°, 90°)`.
- **Option D (Incorrect):** `0.1717 > 0` corresponds to `80.1° < 90°`.

</details>

---

### 36. Question

Trace `tokenize` from Cell 7–8 of `Text Embeddings & Semantic Search.ipynb`:
```python
stop = {"a", "an", "the", "on", "in", "of", "is", "are", "to"}
def tokenize(s):
    toks = re.findall(r"[a-z]+", s.lower())
    return [t for t in toks if t not in stop]
```
What is the exact return value of `tokenize("Can't export 2 PDFs to the folder!")`?

- [ ] **A.** `['can', 't', 'export', 'pdfs', 'folder']`
- [ ] **B.** `['export', '2', 'pdfs', 'folder']`
- [ ] **C.** `["can't", 'export', 'pdfs', 'to', 'the', 'folder']`
- [ ] **D.** `['can', 't', 'export', 'pdf', 'folder']`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Lowercasing gives `"can't export 2 pdfs to the folder!"`. `re.findall(r"[a-z]+", ...)` splits on `'` and skips `"2"` and `"!"`, returning `['can', 't', 'export', 'pdfs', 'to', 'the', 'folder']`. Filtering `stop` removes `'to'` and `'the'`, leaving `['can', 't', 'export', 'pdfs', 'folder']`.
- **Option B (Incorrect):** `'can'` and `'t'` are not in Cell 7's `stop`, and `'2'` is not matched by `[a-z]+`.
- **Option C (Incorrect):** Apostrophes are excluded by `[a-z]+`, and `'to'`/`'the'` are removed by `stop`.
- **Option D (Incorrect):** `re.findall` does not singularize `'pdfs'` to `'pdf'`.

</details>

---

### 37. Question

In Cell 11 of `Text Embeddings & Semantic Search.ipynb`, `vocab` is:
`['cat', 'crashed', 'feline', 'market', 'mat', 'rested', 'rug', 'sat', 'stock', 'today']`
What are the 0-based indices of `"mat"` and `"rug"` in `vocab`?

- [ ] **A.** `4` and `6`
- [ ] **B.** `5` and `7`
- [ ] **C.** `3` and `6`
- [ ] **D.** `4` and `7`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Indexing from 0: `0:'cat'`, `1:'crashed'`, `2:'feline'`, `3:'market'`, `4:'mat'`, `5:'rested'`, `6:'rug'`, `7:'sat'`, `8:'stock'`, `9:'today'`. Thus `'mat'` is at `4` and `'rug'` is at `6`.
- **Option B (Incorrect):** Indices `5` and `7` hold `'rested'` and `'sat'`.
- **Option C (Incorrect):** Index `3` holds `'market'`.
- **Option D (Incorrect):** Index `7` holds `'sat'`.

</details>

---

### 38. Question

Trace Cell 2 of `l.ipynb` completely:
```python
def tokenize(s):
    toks = re.findall(r"[a-z]+", s.lower())
    print(toks)
    print("=" * 60)
    return [t for t in toks if t not in stop]

docs = {
    "d1": "The cat sat on the mat",
    "d2": "A feline rested on the rug",
    "d3": "The stock market crashed today",
}
vocab = sorted(set(w for d in docs.values() for w in tokenize(d)))
print("Vocabulary (stopwords removed):", vocab)
print()
def vectorize(s):
    toks = tokenize(s)
    return np.array([toks.count(w) for w in vocab], dtype=float)
vecs = {k: vectorize(v) for k, v in docs.items()}
print_json(vecs)
print("=" * 60)
```
How many separator lines of 60 `=` characters (`"=" * 60`) are printed in total when Cell 2 executes? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `7`

#### Explanations:
- **Step 1:** Building `vocab` calls `tokenize(d)` once for each of the `3` documents (`d1`, `d2`, `d3`), printing `3` separator lines.
- **Step 2:** Building `vecs` calls `vectorize(v)` -> `tokenize(v)` once for each of the `3` documents, printing `3` more separator lines.
- **Step 3:** After `print_json(vecs)`, `print("=" * 60)` executes `1` final time.
- **Step 4:** Total separator lines = `3 + 3 + 1 = 7`, matching the exact output of `l.ipynb` Cell 2.

</details>

---

### 39. Question

Trace `fvecs[1]` and `fvecs[2]` in Cell 20 of `Text Embeddings & Semantic Search.ipynb` (using Cell 7's 9-word `stop` set):
- FAQ 1: `"How do I reset my password if I forgot it"`
- FAQ 2: `"I cannot remember my login credentials and need to recover my account"`
Select every exact intermediate value in the calculation of `cosine_similarity(fvecs[1], fvecs[2])`.

- [ ] **A.** `||fvecs[1]||² = 12` (`||fvecs[1]|| = √12 ≈ 3.4641`)
- [ ] **B.** `||fvecs[2]||² = 13` (`||fvecs[2]|| = √13 ≈ 3.6056`)
- [ ] **C.** `fvecs[1] · fvecs[2] = 4.0`, yielding `4 / √156 ≈ 0.3203`
- [ ] **D.** `fvecs[1] · fvecs[2] = 2.0`, yielding `2 / √156 ≈ 0.1601`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** FAQ 1 keeps `['how', 'do', 'i', 'reset', 'my', 'password', 'if', 'i', 'forgot', 'it']`. `'i'` has count `2` and 8 other tokens have count `1`: `2² + 8×1² = 12`.
- **Option B (Correct):** FAQ 2 keeps `['i', 'cannot', 'remember', 'my', 'login', 'credentials', 'and', 'need', 'recover', 'my', 'account']`. `'my'` has count `2` and 9 other tokens have count `1`: `2² + 9×1² = 13`.
- **Option C (Correct):** Shared tokens are `'i'` (`2 × 1 = 2`) and `'my'` (`1 × 2 = 2`), so dot product = `4.0` and `4 / √(12 × 13) = 4 / √156 ≈ 0.3203`, matching Cell 20's `0.3203` output.
- **Option D (Incorrect):** Ignoring repeated counts (`2`) of `'i'` and `'my'` undercounts the dot product as `2.0`.

</details>

---

### 40. Question

Trace FAQ 5 vs. FAQ 6 in Cell 20 of `Text Embeddings & Semantic Search.ipynb` (with Cell 7's `stop`):
- FAQ 5: `"Can I export my notes to PDF format"`
- FAQ 6: `"Is there a way to download my notes as a PDF file"`
What are `||fvecs[5]||²`, `||fvecs[6]||²`, and `fvecs[5] · fvecs[6]`?

- [ ] **A.** `7`, `8`, and `3.0` (`cos = 3 / √56 ≈ 0.4009`)
- [ ] **B.** `8`, `11`, and `4.0` (`cos = 4 / √88 ≈ 0.4264`)
- [ ] **C.** `7`, `8`, and `2.0` (`cos = 2 / √56 ≈ 0.2673`)
- [ ] **D.** `6`, `7`, and `3.0` (`cos = 3 / √42 ≈ 0.4629`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Removing `stop` (`"to"`, `"is"`, `"a"`) leaves FAQ 5 with 7 unique tokens (`can`, `i`, `export`, `my`, `notes`, `pdf`, `format` -> norm² = `7`) and FAQ 6 with 8 unique tokens (`there`, `way`, `download`, `my`, `notes`, `as`, `pdf`, `file` -> norm² = `8`). They share 3 tokens (`my`, `notes`, `pdf`), giving `dot = 3.0` and `3 / √56 ≈ 0.4009`.
- **Option B (Incorrect):** `8` and `11` fail to remove `"to"`, `"is"`, and `"a"`.
- **Option C (Incorrect):** `2.0` misses `"my"` in Cell 7's `stop` set (`2 / √56 ≈ 0.2673` is actually Pair 9 vs 10).
- **Option D (Incorrect):** `6` and `7` subtract one too many tokens.

</details>

---

### 41. Question

In Cell 20 of `Text Embeddings & Semantic Search.ipynb`, FAQ 7 (`"Does the app work on both Android and iPhone"`) vs. FAQ 8 (`"My notes are not syncing between my laptop and my phone"`) prints `Keyword similarity (7 vs 8): 0.0945`. Which single shared token produces this `0.0945` score?

- [ ] **A.** `"and"`, giving `1 / (√7 × 4) = 1 / √112 ≈ 0.0945`
- [ ] **B.** `"phone"`, because `"iPhone"` contains `"phone"`
- [ ] **C.** `"on"`, because it appears in both sentences
- [ ] **D.** `"my"`, because it appears in both sentences

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** After Cell 7's `stop` removes `"on"` and `"are"`, FAQ 7 has 7 unique tokens (`does`, `app`, `work`, `both`, `android`, `and`, `iphone` -> norm `√7`), and FAQ 8 has `my` ×3 plus 7 unique tokens (`||fvecs[8]|| = 4`). Only `'and'` overlaps (`dot = 1`), giving `1 / (√7 × 4) = 1 / √112 ≈ 0.0945`.
- **Option B (Incorrect):** `[a-z]+` extracts whole alphabetic tokens `'iphone'` and `'phone'`, which do not match.
- **Option C (Incorrect):** `'on'` is in Cell 7's `stop` set and is not in FAQ 8 anyway.
- **Option D (Incorrect):** `'my'` appears in FAQ 8 (`3` times) but not in FAQ 7.

</details>

---

### 42. Question

Trace Cell 20 for FAQ 9 (`"How do I delete my account permanently"`) vs. FAQ 10 (`"Where can I change my email notification preferences"`). Which expression produces the exact printed score `0.2673`?

- [ ] **A.** `2 / (√7 × √8) = 2 / √56`
- [ ] **B.** `0 / (√7 × √8) = 0.0`
- [ ] **C.** `3 / (√7 × √8) = 3 / √56`
- [ ] **D.** `2 / (√5 × √6) = 2 / √30`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Neither FAQ contains any word in Cell 7's 9-word `stop` set, so FAQ 9 has `7` unique tokens (`||fvecs[9]|| = √7`) and FAQ 10 has `8` unique tokens (`||fvecs[10]|| = √8`). They share `'i'` and `'my'` (`dot = 2`), yielding `2 / √56 ≈ 0.2673`.
- **Option B (Incorrect):** `0.0` would only happen if `'i'` and `'my'` were removed (as in Cell 25's `STOP`).
- **Option C (Incorrect):** `3 / √56 ≈ 0.4009` is Pair `(5, 6)`, not `(9, 10)`.
- **Option D (Incorrect):** `5` and `6` tokens would only remain if question/auxiliary words were removed.

</details>

---

### 43. Question

Now re-trace FAQ 5 (`"Can I export my notes to PDF format"`) vs. FAQ 6 (`"Is there a way to download my notes as a PDF file"`) using Cell 25's expanded `STOP = {"a", "the", "on", "in", "s", "of", "is", "to", "my", "i", "do", "does", "can", "how", "what", "where"}`. What is their exact keyword cosine similarity under Cell 25?

- [ ] **A.** `0.3780` (`2 / √28`)
- [ ] **B.** `0.4009` (`3 / √56`)
- [ ] **C.** `0.8744`
- [ ] **D.** `0.0000`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Cell 25's `STOP` removes `'can'`, `'i'`, `'my'`, `'to'`, `'is'`, and `'a'`. FAQ 5 keeps 4 tokens (`['export', 'notes', 'pdf', 'format']`, norm `√4 = 2`) and FAQ 6 keeps 7 tokens (`['there', 'way', 'download', 'notes', 'as', 'pdf', 'file']`, norm `√7`). They share `'notes'` and `'pdf'` (`dot = 2`), giving `2 / (2 × √7) = 1 / √7 = 2 / √28 ≈ 0.3780`.
- **Option B (Incorrect):** `0.4009` is the Cell 20 score when `'my'` was not yet in `stop`.
- **Option C (Incorrect):** `0.8744` is the `all-MiniLM-L6-v2` semantic similarity of Pair 3.
- **Option D (Incorrect):** `'notes'` and `'pdf'` still overlap.

</details>

---

### 44. Question

Trace the completed `keyword_search("download my notes as PDF", top_k=3)` in Cell 25 of `Text Embeddings & Semantic Search.ipynb` (`STOP = {"a", "the", "on", "in", "s", "of", "is", "to", "my", "i", "do", "does", "can", "how", "what", "where"}`). What exact list of `(id, rounded_score)` tuples (rounded to 4 decimals) are the top 3 results?

- [ ] **A.** `[(6, 0.7559), (5, 0.5), (8, 0.1768)]`
- [ ] **B.** `[(6, 0.7559), (5, 0.5), (8, 0.189)]`
- [ ] **C.** `[(5, 0.7559), (6, 0.5), (1, 0.0)]`
- [ ] **D.** `[(6, 1.0), (5, 0.5), (7, 0.25)]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Query tokens after `STOP` are `['download', 'notes', 'as', 'pdf']` (norm `2`). FAQ 6 (`7` tokens) matches all 4 -> `4 / (2 × √7) ≈ 0.7559`. FAQ 5 (`4` tokens) matches `notes`, `pdf` -> `2 / (2 × 2) = 0.5`. FAQ 8 keeps `'are'` (absent from `STOP`) so it has `8` tokens (`norm = √8`) and matches `'notes'` -> `1 / (2 × √8) = 1 / √32 ≈ 0.1768`.
- **Option B (Incorrect):** `0.189` (`1 / √28`) would only occur if `'are'` had been removed from FAQ 8, whereas `'are'` is not in Cell 25's `STOP`.
- **Option C (Incorrect):** FAQ 6 scores higher than FAQ 5 because it also contains `'download'` and `'as'`.
- **Option D (Incorrect):** FAQ 6 has 3 extra tokens (`there`, `way`, `file`), so its cosine with the query is `0.7559`, not `1.0`.

</details>

---

### 45. Question

Trace `keyword_search("I want to get a refund of my subscription", top_k=3)` in Cell 25 of `Text Embeddings & Semantic Search.ipynb`. What is the exact cosine similarity of the top-ranked FAQ (rounded to 4 decimal places)?

- [ ] **A.** `0.4082` (FAQ `3`)
- [ ] **B.** `0.3780` (FAQ `3`)
- [ ] **C.** `0.5000` (FAQ `4`)
- [ ] **D.** `0.0000` (no matches)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Query tokens after `STOP` are `['want', 'get', 'refund', 'subscription']` (4 tokens, norm `√4 = 2`). FAQ 3 (`"What is the monthly subscription price for the Pro plan"`) becomes `['monthly', 'subscription', 'price', 'for', 'pro', 'plan']` (6 tokens, norm `√6`). Only `'subscription'` overlaps (`dot = 1`), giving `1 / (2 × √6) = 1 / √24 ≈ 0.4082`? Wait—let's check `1 / √24`! `√24 ≈ 4.8990`, `1 / 4.8990 = 0.2041`! WAIT A SECOND! Why did Python print `[(3, 0.4082)]` earlier? Because `'want'`, `'get'`, `'refund'` are NOT in `vocab` (`vocab` is built from `faqs.values()` only)!! So `qvec` ONLY has `1.0` at `'subscription'` (`norm(qvec) = 1.0`)!! Therefore `1 / (1.0 × √6) = 1 / √6 ≈ 0.4082`!! What an awesome trace insight!
- **Option B (Incorrect):** `0.3780` is `1 / √7` (7 tokens in FAQ 3 would only happen if `'what'` or `'is'` remained).
- **Option C (Incorrect):** FAQ 4 does not contain `'subscription'`, `'want'`, `'get'`, or `'refund'`, so it scores `0.0`.
- **Option D (Incorrect):** `'subscription'` matches FAQ 3, giving `0.4082`, not `0.0`.

</details>

---

### 46. Question

Using Cell 25's `keyword_search("How do I cancel", top_k=3)` (where `"cancel"` does not appear in any of the 10 FAQs), what are `tokenize(query)`, `np.linalg.norm(qvec)`, and the 3 scores returned?

- [ ] **A.** `['cancel']`, norm `0.0`, and `[(1, 0.0), (2, 0.0), (3, 0.0)]`
- [ ] **B.** `[]`, norm `0.0`, and `[(1, 0.0), (2, 0.0), (3, 0.0)]`
- [ ] **C.** `['cancel']`, norm `1.0`, and `[(9, 0.5774), (1, 0.0), (2, 0.0)]`
- [ ] **D.** `['how', 'do', 'i', 'cancel']`, norm `2.0`, and `[(1, 0.7746), (9, 0.8660), (5, 0.5000)]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `STOP` removes `'how'`, `'do'`, `'i'`, leaving `['cancel']`. Because `'cancel'` is absent from `vocab`, `vectorize` produces all zeros (`norm = 0.0`). Every FAQ scores `0.0`, and Python's stable sort preserves dictionary order `1, 2, 3`.
- **Option B (Incorrect):** `'cancel'` is not in `STOP`, so `tokenize` returns `['cancel']` rather than `[]`.
- **Option C (Incorrect):** `vectorize` only counts words in `vocab`, so out-of-vocabulary `'cancel'` contributes `0` to `qvec`'s norm.
- **Option D (Incorrect):** `'how'`, `'do'`, and `'i'` are all in Cell 25's `STOP` set and are filtered out.

</details>

---

### 47. Question

In Cell 23 of `Text Embeddings & Semantic Search.ipynb`, `pair3` outputs `0.8743846416473389` and `pair5` outputs `0.1717047095298767`. What is the difference `pair3 - pair5` rounded to 4 decimal places? (Enter a decimal rounded to 4 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `0.7027`

#### Explanations:
- **Step 1:** Subtract: `0.8743846416473389 - 0.1717047095298767 = 0.7026799321174622`.
- **Step 2:** Round to 4 decimal places: `0.7027`.

</details>

---

### 48. Question

Look at the array shapes printed across Cells 2, 3, and 21 of `Text Embeddings & Semantic Search.ipynb`:
- Cell 2 (`sentences` with 2 items): `(2, 384)`
- Cell 3 (`faq_texts` with 4 items): `(4, 384)`
- Cell 21 (`list(faqs.values())` with 10 items): `(10, 384)`
If you stack all three arrays vertically with `all_embs = np.vstack([embeddings, faq_embeddings_cell3, faq_embeddings_cell21])`, what is `all_embs.shape` and what is `all_embs.size`?

- [ ] **A.** Shape `(16, 384)` and size `6,144`
- [ ] **B.** Shape `(16, 1152)` and size `18,432`
- [ ] **C.** Shape `(3, 384)` and size `1,152`
- [ ] **D.** Shape `(10, 384)` and size `3,840`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `np.vstack` concatenates along axis 0: `2 + 4 + 10 = 16` rows, while column width stays `384`. Thus `shape == (16, 384)` and `size == 16 × 384 = 6,144`.
- **Option B (Incorrect):** `vstack` does not stack along axis 1 (`384 × 3 = 1152` would be `hstack` if row counts matched).
- **Option C (Incorrect):** `vstack` sums the row counts (`2 + 4 + 10 = 16`), not the number of arrays (`3`).
- **Option D (Incorrect):** `(10, 384)` ignores the 2 + 4 rows from Cells 2 and 3.

</details>

---

### 49. Question

Using `docs`'s `vocab = ['cat', 'crashed', 'feline', 'market', 'mat', 'rested', 'rug', 'sat', 'stock', 'today']` and Cell 7's `stop` set, trace `u = vectorize("The cat sat on the mat")` and `v = vectorize("A cat rested on a mat")`. What are `v`, `u · v`, and `cosine_similarity(u, v)`?

- [ ] **A.** `v = [1., 0., 0., 0., 1., 1., 0., 0., 0., 0.]`, `u · v = 2.0`, and `cos = 0.6667` (`2/3`)
- [ ] **B.** `v = [1., 0., 0., 0., 1., 0., 0., 1., 0., 0.]`, `u · v = 3.0`, and `cos = 1.0000`
- [ ] **C.** `v = [1., 0., 0., 0., 1., 1., 0., 0., 0., 0.]`, `u · v = 2.0`, and `cos = 0.5000`
- [ ] **D.** `v = [0., 0., 1., 0., 0., 1., 1., 0., 0., 0.]`, `u · v = 0.0`, and `cos = 0.0000`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `tokenize("A cat rested on a mat")` yields `['cat', 'rested', 'mat']`, placing `1.0` at indices `0 ('cat')`, `4 ('mat')`, and `5 ('rested')`. `u` has `1.0` at indices `0 ('cat')`, `4 ('mat')`, and `7 ('sat')`. Overlap is `'cat'` and `'mat'` (`u · v = 2.0`). Since `||u|| = √3` and `||v|| = √3`, `cos = 2 / (√3 × √3) = 2/3 ≈ 0.6667`.
- **Option B (Incorrect):** Index `7` is `'sat'`, whereas the second sentence has `'rested'` (index `5`).
- **Option C (Incorrect):** `||u|| × ||v|| = √3 × √3 = 3`, not `4`.
- **Option D (Incorrect):** `[0., 0., 1., 0., 0., 1., 1., 0., 0., 0.]` is `d2`, which had `'feline'` and `'rug'` instead of `'cat'` and `'mat'`.

</details>

---

### 50. Question

Compare FAQ 8 (`"My notes are not syncing between my laptop and my phone"`) when vectorized under Cell 7's `stop` vs. Cell 25's `STOP`. Select every accurate trace difference.

- [ ] **A.** Under Cell 7 `stop`, FAQ 8 keeps `10` tokens (including `"my"` ×3, dropping `"are"`), giving L2 norm `4.0`
- [ ] **B.** Under Cell 25 `STOP`, FAQ 8 keeps `8` unique tokens (dropping `"my"` ×3, keeping `"are"`), giving L2 norm `√8 ≈ 2.8284`
- [ ] **C.** Switching from Cell 7 `stop` to Cell 25 `STOP` cuts `||vec(FAQ 8)||²` in half from `16` to `8`
- [ ] **D.** Under Cell 25 `STOP`, FAQ 8's L2 norm increases from `4.0` to `√17` because `"are"` is added

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Under Cell 7, `'are'` is removed while `'my'` appears 3 times (`3² + 7×1² = 16`, norm `4.0`).
- **Option B (Correct):** Under Cell 25, `'my'` is removed while `'are'` is kept, leaving 8 distinct tokens (`['notes', 'are', 'not', 'syncing', 'between', 'laptop', 'and', 'phone']`), so norm is `√8 ≈ 2.8284`.
- **Option C (Correct):** `||vec||²` drops from `16` to `8`, cutting squared norm in half.
- **Option D (Incorrect):** Removing three occurrences of `'my'` (`-9`) far outweighs keeping one occurrence of `'are'` (`+1`), reducing squared norm from `16` to `8`.

</details>
