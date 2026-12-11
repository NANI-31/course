# Linear Regression — Calculation & Execution Tracing Test (50 Questions)

> **Topic:** Module 2 — Classical ML | Session 9.1: Linear Regression  
> **Coverage:** Single-Step & Multi-Step Regression Calculations, Residuals, MAE/MSE/RMSE/R², Simple OLS Closed-Form Formulas, Gradient Descent Updates, Coefficient Scaling & VIF Intuition, and Scikit-Learn Pipeline Execution Traces

---

### 1. Question

A simple linear regression model predicts house price (in ₹ lakh) from area (in sq. ft.) using the equation:

```rust
ŷ = 0.04 × x + 12
```

Calculate the predicted price (in ₹ lakh) for a house with area `x = 1,750` sq. ft. (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `82`

#### Explanations:
- Substitute `x = 1750` into `ŷ = 0.04 × x + 12`:
  - `0.04 × 1750 = 70`
  - `70 + 12 = 82` lakh.

</details>

---

### 2. Question

A multiple linear regression model predicts house price (in ₹ lakh) from `sqft` (`x₁`), `bedrooms` (`x₂`), and `age_years` (`x₃`):

```rust
ŷ = 0.05 × x₁ + 3.5 × x₂ - 0.8 × x₃ + 4
```

What is the predicted price (in ₹ lakh) for a `1,400` sqft, `3`-bedroom house that is `5` years old?

- [ ] **A.** `76.5`
- [ ] **B.** `80.5`
- [ ] **C.** `84.5`
- [ ] **D.** `88.5`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `76.5` omits the `+4` intercept.
- **Option B (Correct):** `0.05(1400) + 3.5(3) - 0.8(5) + 4 = 70 + 10.5 - 4 + 4 = 80.5` lakh.
- **Option C (Incorrect):** `84.5` incorrectly adds `+4` instead of subtracting `0.8 × 5 = 4`.
- **Option D (Incorrect):** `88.5` adds `+0.8 × 5` on top of `+4`.

</details>

---

### 3. Question

Given four observed target values `y = [50, 62, 74, 88]` and model predictions `ŷ = [48, 65, 70, 91]`, compute the residuals using the convention `e = y - ŷ`.

Which statements about these residuals are correct? (Select all that apply)

- [ ] **A.** The four residuals are `[2, -3, 4, -3]`.
- [ ] **B.** The algebraic sum of the residuals equals `0`.
- [ ] **C.** The model under-predicted the 1st and 3rd observations (`e > 0`).
- [ ] **D.** The 4th observation has the largest absolute error among the four points.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `50 - 48 = 2`, `62 - 65 = -3`, `74 - 70 = 4`, `88 - 91 = -3`.
- **Option B (Correct):** `2 + (-3) + 4 + (-3) = 0`.
- **Option C (Correct):** Positive residuals (`2` and `4`) mean `y > ŷ` (predicted below actual).
- **Option D (Incorrect):** The 3rd observation has the largest absolute error (`|4| = 4 > |-3| = 3`).

</details>

---

### 4. Question

A test evaluation produces the following four residuals: `[-4, 2, -6, 8]`.

What is the Mean Absolute Error (`MAE`) of these predictions?

- [ ] **A.** `0.0`
- [ ] **B.** `4.0`
- [ ] **C.** `5.0`
- [ ] **D.** `20.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `0.0` is the signed mean `(-4 + 2 - 6 + 8) / 4`, not `MAE`.
- **Option B (Incorrect):** `4.0` underestimates the sum of absolute errors.
- **Option C (Correct):** `MAE = (|-4| + |2| + |-6| + |8|) / 4 = (4 + 2 + 6 + 8) / 4 = 20 / 4 = 5.0`.
- **Option D (Incorrect):** `20.0` is the sum of absolute errors before dividing by `n = 4`.

</details>

---

### 5. Question

A model evaluated on `4` test rows produces residuals `[3, -1, 5, -3]`.

What is the Mean Squared Error (`MSE`)?

- [ ] **A.** `3.0`
- [ ] **B.** `11.0`
- [ ] **C.** `44.0`
- [ ] **D.** `3.32`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `3.0` is `MAE = (3 + 1 + 5 + 3) / 4`.
- **Option B (Correct):** `MSE = (3² + (-1)² + 5² + (-3)²) / 4 = (9 + 1 + 25 + 9) / 4 = 44 / 4 = 11.0`.
- **Option C (Incorrect):** `44.0` is the sum of squared residuals (`SSR`) before dividing by `n = 4`.
- **Option D (Incorrect):** `3.32` is `RMSE = √11`, not `MSE`.

</details>

---

### 6. Question

A house-price regression model yields `MSE = 6.25` (₹ lakh)² on `X_test`.

What is the Root Mean Squared Error (`RMSE`) in ₹ lakh?

- [ ] **A.** `2.5`
- [ ] **B.** `3.125`
- [ ] **C.** `6.25`
- [ ] **D.** `39.06`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `RMSE = √MSE = √6.25 = 2.5` lakh.
- **Option B (Incorrect):** `3.125` divides `6.25` by `2` instead of taking the square root.
- **Option C (Incorrect):** `6.25` is `MSE` in squared units.
- **Option D (Incorrect):** `39.0625` is `MSE²` (`6.25²`), the common squaring bug.

</details>

---

### 7. Question

On a validation set, the total sum of squares around the target mean is `SST = 180` and the model's sum of squared residuals is `SSR = 45`.

What is the `R²` (Coefficient of Determination) score?

- [ ] **A.** `0.25`
- [ ] **B.** `0.75`
- [ ] **C.** `0.80`
- [ ] **D.** `-3.00`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `45 / 180 = 0.25` is the unexplained variance ratio `SSR / SST`, not `R²`.
- **Option B (Correct):** `R² = 1 - (SSR / SST) = 1 - (45 / 180) = 1 - 0.25 = 0.75`.
- **Option C (Incorrect):** `0.80` corresponds to `SSR / SST = 0.20`.
- **Option D (Incorrect):** `-3.00` computes `1 - (180 / 45)` with the fraction inverted.

</details>

---

### 8. Question

Given five actual target values `y = [12, 16, 20, 24, 28]`:

Calculate the Total Sum of Squares `SST = ∑(yᵢ - ȳ)²`. (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `160`

#### Explanations:
- Compute the mean: `ȳ = (12 + 16 + 20 + 24 + 28) / 5 = 100 / 5 = 20`.
- Deviations `(yᵢ - ȳ)`: `[-8, -4, 0, 4, 8]`.
- Squared deviations: `[64, 16, 0, 16, 64]`.
- `SST = 64 + 16 + 0 + 16 + 64 = 160`.

</details>

---

### 9. Question

A straight line connects two housing observations: `(Area = 800 sqft, Price = ₹36 lakh)` and `(Area = 2000 sqft, Price = ₹96 lakh)`.

What is the slope `m` (in ₹ lakh per sqft)?

- [ ] **A.** `0.04`
- [ ] **B.** `0.05`
- [ ] **C.** `20.0`
- [ ] **D.** `0.06`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `0.04` corresponds to `ΔPrice = 48` over `1200 sqft`.
- **Option B (Correct):** `m = (96 - 36) / (2000 - 800) = 60 / 1200 = 0.05` lakh/sqft (₹5,000 per sqft).
- **Option C (Incorrect):** `20.0` is `1200 / 60` (`ΔArea / ΔPrice`), the reciprocal of the slope.
- **Option D (Incorrect):** `0.06` is `60 / 1000`.

</details>

---

### 10. Question

In a simple linear regression dataset, the OLS slope is `m = 2.5`, the mean of `x` is `x̄ = 6`, and the mean of `y` is `ȳ = 22`.

What is the exact OLS intercept `c`?

- [ ] **A.** `7.0`
- [ ] **B.** `15.0`
- [ ] **C.** `13.5`
- [ ] **D.** `-7.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `c = ȳ - m·x̄ = 22 - (2.5 × 6) = 22 - 15 = 7.0`.
- **Option B (Incorrect):** `15.0` is `m·x̄`, not `c`.
- **Option C (Incorrect):** `13.5` subtracts `(2.5 × 6)` incorrectly or swaps `x̄` and `ȳ`.
- **Option D (Incorrect):** `-7.0` flips the subtraction (`m·x̄ - ȳ`).

</details>

---

### 11. Question

For a single-feature dataset, you are given sample covariance `Cov(x, y) = 84` and sample variance `Var(x) = 24`.

What is the simple OLS slope `m`?

- [ ] **A.** `0.29`
- [ ] **B.** `3.5`
- [ ] **C.** `60.0`
- [ ] **D.** `2016.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `24 / 84 ≈ 0.2857` inverts the OLS formula.
- **Option B (Correct):** `m = Cov(x, y) / Var(x) = 84 / 24 = 3.5`.
- **Option C (Incorrect):** `84 - 24 = 60` subtracts instead of dividing.
- **Option D (Incorrect):** `84 × 24 = 2016` multiplies instead of dividing.

</details>

---

### 12. Question

Using the scaled MSE loss function from `Notes.md`:

```rust
L = (1 / 2n) × ∑ (ŷᵢ - yᵢ)²
```

Suppose `n = 3` and the prediction errors `(ŷᵢ - yᵢ)` are `[-2, 4, -2]`.

What is the loss `L`?

- [ ] **A.** `4.0`
- [ ] **B.** `8.0`
- [ ] **C.** `12.0`
- [ ] **D.** `24.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Sum of squared errors `= (-2)² + 4² + (-2)² = 4 + 16 + 4 = 24`. Dividing by `2n = 2 × 3 = 6` gives `L = 24 / 6 = 4.0`.
- **Option B (Incorrect):** `8.0` is `24 / 3` (`MSE` without the `1/2` factor).
- **Option C (Incorrect):** `12.0` divides `24` by `2` without dividing by `n = 3`.
- **Option D (Incorrect):** `24.0` is `∑(ŷᵢ - yᵢ)²` without dividing by `2n`.

</details>

---

### 13. Question

Using the gradient formula from `Notes.md` for `ŷ = m·x`:

```rust
dL/dm = (1 / n) × ∑ (ŷᵢ - yᵢ) · xᵢ
```

Let `x = [1, 2, 3]`, `y = [3, 6, 9]`, and current slope `m = 1.0`.

What is the exact value of the gradient `dL/dm`?

- [ ] **A.** `-9.33` (`-28 / 3`)
- [ ] **B.** `-4.00`
- [ ] **C.** `+9.33` (`+28 / 3`)
- [ ] **D.** `-28.00`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** At `m = 1.0`, `ŷ = [1, 2, 3]`, so `(ŷ - y) = [-2, -4, -6]`. Multiplying by `x = [1, 2, 3]` gives `[-2, -8, -18]`, whose sum is `-28`. Dividing by `n = 3` gives `-28 / 3 ≈ -9.3333`.
- **Option B (Incorrect):** `-4.00` is the mean of `errors` without multiplying each error by `xᵢ`.
- **Option C (Incorrect):** `+9.33` uses `y - ŷ` instead of `ŷ - y`.
- **Option D (Incorrect):** `-28.00` omits dividing by `n = 3`.

</details>

---

### 14. Question

In gradient descent, the parameter update rule is `w_new = w - α · (∂L/∂w)`. Given `w = 2.0`, learning rate `α = 0.05`, and gradient `∂L/∂w = -12.0`:

What is the updated parameter `w_new`?

- [ ] **A.** `1.4`
- [ ] **B.** `2.6`
- [ ] **C.** `14.0`
- [ ] **D.** `2.06`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `1.4` comes from adding `0.05 × (-12.0)` instead of subtracting it.
- **Option B (Correct):** `w_new = 2.0 - 0.05 × (-12.0) = 2.0 + 0.6 = 2.6`.
- **Option C (Incorrect):** `14.0` omits the learning rate `α = 0.05`.
- **Option D (Incorrect):** `2.06` uses `α = 0.005` instead of `0.05`.

</details>

---

### 15. Question

Given intercept `b = 5.0`, learning rate `α = 0.1`, and partial derivative `∂L/∂b = +4.5`:

What is `b_new` after one gradient descent step `b_new = b - α · (∂L/∂b)`?

- [ ] **A.** `5.45`
- [ ] **B.** `4.55`
- [ ] **C.** `0.50`
- [ ] **D.** `4.95`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `5.45` adds the gradient instead of subtracting.
- **Option B (Correct):** `b_new = 5.0 - 0.1 × 4.5 = 5.0 - 0.45 = 4.55`.
- **Option C (Incorrect):** `0.50` omits multiplying `4.5` by `α = 0.1`.
- **Option D (Incorrect):** `4.95` subtracts `0.05` instead of `0.45`.

</details>

---

### 16. Question

An OLS housing model learns `price_lakhs = 0.06 × sqft + 2.5 × bedrooms + 4.0`. Suppose you create a scaled feature `sqft_100 = sqft / 100` (measuring area in units of `100` sq. ft.) and refit `LinearRegression()`.

Which statements about the refitted model are true? (Select all that apply)

- [ ] **A.** The coefficient for `sqft_100` becomes `6.0`.
- [ ] **B.** The coefficient for `bedrooms` remains `2.5`.
- [ ] **C.** The intercept remains `4.0`.
- [ ] **D.** `Test RMSE` shrinks by a factor of `100`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `0.06 × sqft = 0.06 × (100 × sqft_100) = 6.0 × sqft_100`.
- **Option B (Correct):** `bedrooms` was not rescaled, so its slope stays `2.5`.
- **Option C (Correct):** When all features equal `0`, `sqft_100` is also `0`, so the intercept stays `4.0`.
- **Option D (Incorrect):** Target `price_lakhs` was not rescaled, so predictions and `RMSE` remain unchanged.

</details>

---

### 17. Question

To diagnose multicollinearity between two predictors (`sqft` and `bedrooms`), the Variance Inflation Factor is defined as:

```rust
VIF = 1 / (1 - R²_j)
```

where `R²_j` is the squared correlation obtained by regressing one predictor on the other. In a housing sample, `sqft` and `bedrooms` have Pearson correlation `r = 0.90` (`R²_j = 0.90² = 0.81`).

What is the approximate `VIF` (rounded to 2 decimal places)?

- [ ] **A.** `1.11`
- [ ] **B.** `1.23`
- [ ] **C.** `5.26`
- [ ] **D.** `10.00`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `1 / 0.90 = 1.11` forgets to square `r` and subtract from `1`.
- **Option B (Incorrect):** `1 / 0.81 = 1.23` computes `1 / R²_j` instead of `1 / (1 - R²_j)`.
- **Option C (Correct):** `R²_j = 0.90² = 0.81`, so `1 - R²_j = 0.19`, and `VIF = 1 / 0.19 ≈ 5.263 ≈ 5.26` (indicating substantial collinearity).
- **Option D (Incorrect):** `1 / (1 - 0.90) = 10.00` forgets to square `r = 0.90`.

</details>

---

### 18. Question

An overfit polynomial model evaluated on a test split produces `SSR = 300` while the test target has `SST = 100`.

What is the test `R²` score?

- [ ] **A.** `0.67`
- [ ] **B.** `-2.00`
- [ ] **C.** `-3.00`
- [ ] **D.** `2.00`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `1 - 100/300 = 0.67` inverts the ratio `SSR / SST`.
- **Option B (Correct):** `R² = 1 - (300 / 100) = 1 - 3 = -2.00`.
- **Option C (Incorrect):** `-3.00` is `-SSR / SST`, omitting the `1 - ...` term.
- **Option D (Incorrect):** `2.00` flips the sign of `-2.00`.

</details>

---

### 19. Question

A model evaluated on `n = 5` test samples yields `MAE = 4.2`.

What is the exact sum of the five absolute errors `∑ |yᵢ - ŷᵢ|`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `21`

#### Explanations:
- Since `MAE = (1 / n) ∑ |yᵢ - ŷᵢ|`, multiplying both sides by `n = 5` gives:
  `∑ |yᵢ - ŷᵢ| = MAE × n = 4.2 × 5 = 21`.

</details>

---

### 20. Question

A fitted line is `ŷ = 1.5 × x + 4`. At `x = 10`, the residual using `e = y - ŷ` is `-3.5`.

What was the actual observed value `y` at `x = 10`?

- [ ] **A.** `15.5`
- [ ] **B.** `19.0`
- [ ] **C.** `22.5`
- [ ] **D.** `11.5`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** First compute `ŷ = 1.5(10) + 4 = 19.0`. Since `e = y - ŷ = -3.5`, `y = ŷ + e = 19.0 + (-3.5) = 15.5`.
- **Option B (Incorrect):** `19.0` is the predicted value `ŷ`, not actual `y`.
- **Option C (Incorrect):** `22.5` adds `+3.5` instead of `-3.5`.
- **Option D (Incorrect):** `11.5` computes `1.5(10) - 3.5`, dropping the intercept `+4`.

</details>

---

### 21. Question

Compute the simple OLS line `ŷ = m·x + c` from these 4 `(x, y)` observations:

```rust
x = [2, 4, 6, 8]
y = [5, 8, 13, 14]
```

Recall `m = ∑(xᵢ - x̄)(yᵢ - ȳ) / ∑(xᵢ - x̄)²` and `c = ȳ - m·x̄`.

Which statements about this fitted OLS line are correct? (Select all that apply)

- [ ] **A.** `x̄ = 5.0` and `ȳ = 10.0`.
- [ ] **B.** The optimal slope is `m = 1.6`.
- [ ] **C.** The optimal intercept is `c = 2.0`.
- [ ] **D.** For `x = 10`, the predicted value is `ŷ = 18.0`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** `x̄ = (2+4+6+8)/4 = 5.0`, `ȳ = (5+8+13+14)/4 = 40/4 = 10.0`.
- **Option B (Correct):** `xᵢ - x̄ = [-3, -1, 1, 3]`, `yᵢ - ȳ = [-5, -2, 3, 4]`. Numerator `= (-3)(-5) + (-1)(-2) + 1(3) + 3(4) = 15 + 2 + 3 + 12 = 32`. Denominator `= 9 + 1 + 1 + 9 = 20`. Slope `m = 32 / 20 = 1.6`.
- **Option C (Correct):** `c = 10.0 - 1.6 × 5.0 = 10.0 - 8.0 = 2.0`.
- **Option D (Correct):** `ŷ(10) = 1.6(10) + 2.0 = 18.0`.

</details>

---

### 22. Question

A model produces predictions `ŷ = [11, 12, 20, 21]` for actual targets `y = [10, 14, 18, 22]`.

Which metric values are exact for these 4 samples? (Select all that apply)

- [ ] **A.** `MAE = 1.5`
- [ ] **B.** `MSE = 2.5`
- [ ] **C.** `RMSE = √2.5 ≈ 1.58`
- [ ] **D.** `R² = 0.875`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** Residuals `y - ŷ = [-1, 2, -2, 1]`. `MAE = (1 + 2 + 2 + 1) / 4 = 6 / 4 = 1.5`.
- **Option B (Correct):** `MSE = (1² + 2² + (-2)² + 1²) / 4 = (1 + 4 + 4 + 1) / 4 = 10 / 4 = 2.5`.
- **Option C (Correct):** `RMSE = √2.5 ≈ 1.5811`.
- **Option D (Correct):** `ȳ = 16`, `SST = (10-16)² + (14-16)² + (18-16)² + (22-16)² = 36 + 4 + 4 + 36 = 80`. `SSR = 10`, so `R² = 1 - (10 / 80) = 0.875`.

</details>

---

### 23. Question

Run 2 iterations of gradient descent on `ŷ = m·x` starting from `m = 0.0` with `learning_rate = 0.05` on `x = [2, 4]`, `y = [6, 12]`.

What is the value of `m` after Step 2?

- [ ] **A.** `1.50`
- [ ] **B.** `2.25`
- [ ] **C.** `3.00`
- [ ] **D.** `0.75`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `1.50` is the value of `m` after Step 1 (`0 - 0.05 × (-30) = 1.50`), not Step 2.
- **Option B (Correct):**
  - Step 1 (`m = 0`): `errors = [-6, -12]`, `grad = ((-6)(2) + (-12)(4)) / 2 = -60 / 2 = -30.0`. `m₁ = 0 - 0.05(-30) = 1.50`.
  - Step 2 (`m = 1.5`): `preds = [3, 6]`, `errors = [3 - 6, 6 - 12] = [-3, -6]`, `grad = ((-3)(2) + (-6)(4)) / 2 = -30 / 2 = -15.0`. `m₂ = 1.50 - 0.05(-15) = 1.50 + 0.75 = 2.25`.
- **Option C (Incorrect):** `3.00` is the asymptotic optimal slope (`y = 3x`), not yet reached at Step 2.
- **Option D (Incorrect):** `0.75` is only the second step's increment `Δm`, not `m₂`.

</details>

---

### 24. Question

Consider a single step of multivariate gradient descent for `ŷ = w₁x₁ + w₂x₂ + b` minimizing `L = (1/2n) ∑ (ŷ - y)²`:

```rust
x₁ = [1, 2]
x₂ = [2, 1]
y  = [7, 8]
```

Initialize `w₁ = 1.0`, `w₂ = 1.0`, `b = 0.0`, and `learning_rate = 0.1`. Recall:
- `∂L/∂w₁ = (1/n) ∑ (ŷ - y) · x₁`
- `∂L/∂w₂ = (1/n) ∑ (ŷ - y) · x₂`
- `∂L/∂b  = (1/n) ∑ (ŷ - y)`

Which updated parameter values are exact after 1 step? (Select all that apply)

- [ ] **A.** Initial errors `(ŷ - y)` are `[-4, -5]`.
- [ ] **B.** `w₁_new = 1.70`
- [ ] **C.** `w₂_new = 1.65`
- [ ] **D.** `b_new = 0.45`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** Initial `ŷ = [1(1)+1(2)+0, 1(2)+1(1)+0] = [3, 3]`, so `ŷ - y = [3 - 7, 3 - 8] = [-4, -5]`.
- **Option B (Correct):** `∂L/∂w₁ = ((-4)(1) + (-5)(2)) / 2 = -14 / 2 = -7.0`. `w₁_new = 1.0 - 0.1(-7.0) = 1.70`.
- **Option C (Correct):** `∂L/∂w₂ = ((-4)(2) + (-5)(1)) / 2 = -13 / 2 = -6.5`. `w₂_new = 1.0 - 0.1(-6.5) = 1.65`.
- **Option D (Correct):** `∂L/∂b = (-4 + -5) / 2 = -4.5`. `b_new = 0.0 - 0.1(-4.5) = 0.45`.

</details>

---

### 25. Question

Two regression models are evaluated on the exact same test set `y_test = [10, 20, 30]`:
- **Model A** predicts `[12, 18, 32]`
- **Model B** predicts `[10, 20, 24]`

Which statements accurately compare Model A and Model B? (Select all that apply)

- [ ] **A.** Both Model A and Model B have identical `MAE = 2.0`.
- [ ] **B.** Model A has lower `RMSE` (`2.00`) than Model B (`√12 ≈ 3.46`).
- [ ] **C.** Model A achieves higher `R²` (`0.94`) than Model B (`0.82`).
- [ ] **D.** Both models must have identical `MSE` because their `MAE`s are equal.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Model A abs errors `[2, 2, 2]` -> `MAE = 6/3 = 2.0`. Model B abs errors `[0, 0, 6]` -> `MAE = 6/3 = 2.0`.
- **Option B (Correct):** Model A `MSE = (4+4+4)/3 = 4`, `RMSE = 2.0`. Model B `MSE = (0+0+36)/3 = 12`, `RMSE = √12 ≈ 3.464`.
- **Option C (Correct):** `ȳ = 20`, `SST = 100 + 0 + 100 = 200`. Model A `SSR = 12` -> `R² = 1 - 12/200 = 0.94`. Model B `SSR = 36` -> `R² = 1 - 36/200 = 0.82`.
- **Option D (Incorrect):** Model B concentrates all error in one outlier (`6`), tripling its `MSE` (`12` vs `4`) despite having the same `MAE`.

</details>

---
### 26. Question

A model initially has 4 residuals `[2, -2, 2, -2]`. One extreme test point enters, changing the 4th residual from `-2` to `18` (new residuals: `[2, -2, 2, 18]`).

How do `MAE`, `MSE`, and `RMSE` change from the original to the outlier-affected batch? (Select all that apply)

- [ ] **A.** `MAE` triples from `2.0` to `6.0`.
- [ ] **B.** `MSE` jumps `21×`, from `4.0` to `84.0`.
- [ ] **C.** `RMSE` rises from `2.0` to `√84 ≈ 9.17`.
- [ ] **D.** `RMSE` increases by the exact same factor (`3×`) as `MAE`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Original `MAE = (2+2+2+2)/4 = 2.0`. New `MAE = (2+2+2+18)/4 = 24/4 = 6.0` (`3×`).
- **Option B (Correct):** Original `MSE = (4+4+4+4)/4 = 4.0`. New `MSE = (4+4+4+324)/4 = 336/4 = 84.0` (`21×`).
- **Option C (Correct):** Original `RMSE = √4 = 2.0`. New `RMSE = √84 ≈ 9.165 ≈ 9.17`.
- **Option D (Incorrect):** `RMSE` increases by `9.165 / 2.0 ≈ 4.58×`, outpacing `MAE`'s `3×` increase.

</details>

---

### 27. Question

A test set has target values `y = [10, 20, 30, 40]` (`SST = 500`). The first three predictions miss by `4`, `2`, and `4` units respectively (`|e₁| = 4`, `|e₂| = 2`, `|e₃| = 4`).

What must the absolute error `|e₄|` of the 4th sample be so that the overall test `R²` equals `0.80`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `8`

#### Explanations:
- For `R² = 1 - (SSR / SST) = 0.80`, we need `SSR / SST = 0.20`.
- With `SST = 500`, `SSR = 0.20 × 500 = 100`.
- The first three squared errors sum to `4² + 2² + 4² = 16 + 4 + 16 = 36`.
- Therefore, `e₄² = 100 - 36 = 64`, giving `|e₄| = √64 = 8`.

</details>

---

### 28. Question

In a housing dataset, `Area_sqft` (`x₁`) has `mean = 1500` and `std = 500`, while `Bedrooms` (`x₂`) has `mean = 3` and `std = 1`. The unscaled fitted equation is:

```rust
ŷ = 0.05 × x₁ + 2.0 × x₂ + 10
```

When you standardize each feature (`z_j = (x_j - mean_j) / std_j`), a 1-standard-deviation increase in `x_j` shifts `ŷ` by `w_j_std = w_j × std_j`.

Comparing standardized effect sizes `w₁_std` vs. `w₂_std`, what is the ratio `w₁_std / w₂_std`?

- [ ] **A.** `0.025` (Bedrooms is `40×` larger)
- [ ] **B.** `12.5` (a 1-SD change in `Area_sqft` changes predicted price `12.5×` more than a 1-SD change in `Bedrooms`)
- [ ] **C.** `1.0` (both features have equal standardized impact)
- [ ] **D.** `25.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `0.05 / 2.0 = 0.025` compares unstandardized raw slopes without accounting for feature spread (`std`).
- **Option B (Correct):** `w₁_std = 0.05 × 500 = 25.0` lakh per SD; `w₂_std = 2.0 × 1 = 2.0` lakh per SD. Ratio `= 25.0 / 2.0 = 12.5`.
- **Option C (Incorrect):** Their standardized impacts differ sharply (`25.0` vs `2.0`).
- **Option D (Incorrect):** `25.0` is `w₁_std` itself before dividing by `w₂_std = 2.0`.

</details>

---

### 29. Question

Using `VIF = 1 / (1 - R²_j)`, compare two feature pairs:
- **Pair 1:** correlation `r₁ = 0.50` (`R²_1 = 0.25`)
- **Pair 2:** correlation `r₂ = 0.95` (`R²_2 = 0.9025`)

How much larger is `VIF(Pair 2)` compared to `VIF(Pair 1)`?

- [ ] **A.** Roughly `1.9×` larger (`VIF₁ = 0.50`, `VIF₂ = 0.95`)
- [ ] **B.** Roughly `7.7×` larger (`VIF₁ ≈ 1.33`, `VIF₂ ≈ 10.26`)
- [ ] **C.** Roughly `3.6×` larger (`VIF₁ = 1.33`, `VIF₂ = 4.80`)
- [ ] **D.** Identical (`VIF = 1.00` for both)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Compares raw `r` values instead of `VIF`.
- **Option B (Correct):** `VIF₁ = 1 / (1 - 0.25) = 1 / 0.75 = 1.333...`; `VIF₂ = 1 / (1 - 0.9025) = 1 / 0.0975 ≈ 10.256`. Ratio `10.256 / 1.333 ≈ 7.69×` — showing how multicollinearity inflates variance non-linearly as `|r|` approaches `1`.
- **Option C (Incorrect):** `4.80` miscalculates `1 / 0.0975`.
- **Option D (Incorrect):** `VIF = 1` occurs only when `r = 0` (zero correlation).

</details>

---

### 30. Question

Consider `ŷ = m·x` with `x = [3, 4]` and `y = [6, 8]` (so optimal `m* = 2.0`). Starting from `m = 0.0`, run 1 gradient descent step: `m₁ = m - α · gradient`.

What exact learning rate `α` causes `m₁` to land directly on `m* = 2.0` in a single step? (Enter a number rounded to 2 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `0.08`

#### Explanations:
- At `m = 0.0`, `predictions = [0, 0]`, `errors = [-6, -8]`.
- `gradient = ((-6)(3) + (-8)(4)) / 2 = (-18 - 32) / 2 = -50 / 2 = -25.0`.
- Setting `m₁ = 0.0 - α × (-25.0) = 25·α = 2.0` gives `α = 2.0 / 25.0 = 0.08`.

</details>

---

### 31. Question

A polynomial regression experiment records the following sums of squares:
- **Train (`n = 8`):** `SST_train = 2000`, `SSR_train = 20`
- **Test (`n = 4`):** `SST_test = 500`, `SSR_test = 25`

Which statements accurately describe the train and test metrics? (Select all that apply)

- [ ] **A.** `Train R² = 0.99` and `Test R² = 0.95`.
- [ ] **B.** `Train RMSE = √2.5 ≈ 1.58`.
- [ ] **C.** `Test RMSE = 2.50`.
- [ ] **D.** The model is catastrophically overfitting because `Test R²` is negative.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `Train R² = 1 - 20/2000 = 0.99`; `Test R² = 1 - 25/500 = 0.95`.
- **Option B (Correct):** `Train MSE = 20 / 8 = 2.5`, so `Train RMSE = √2.5 ≈ 1.5811`.
- **Option C (Correct):** `Test MSE = 25 / 4 = 6.25`, so `Test RMSE = √6.25 = 2.50`.
- **Option D (Incorrect):** `Test R² = 0.95` is strongly positive and close to `Train R² = 0.99`, indicating good generalization.

</details>

---

### 32. Question

For a simple linear regression dataset, you are given the centered sums:
- `∑(xᵢ - x̄)² = 50`
- `∑(yᵢ - ȳ)² = 500` (`SST`)
- `∑(xᵢ - x̄)(yᵢ - ȳ) = 150`

Recall that for simple OLS, `m = ∑(xᵢ - x̄)(yᵢ - ȳ) / ∑(xᵢ - x̄)²` and `SSR = SST - m · ∑(xᵢ - x̄)(yᵢ - ȳ)`.

What are the exact OLS slope `m` and `R²`?

- [ ] **A.** `m = 3.0`, `R² = 0.90`
- [ ] **B.** `m = 0.33`, `R² = 0.10`
- [ ] **C.** `m = 3.0`, `R² = 0.10`
- [ ] **D.** `m = 10.0`, `R² = 0.95`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `m = 150 / 50 = 3.0`. Then `SSR = 500 - 3.0 × 150 = 500 - 450 = 50`, and `R² = 1 - (50 / 500) = 1 - 0.10 = 0.90`.
- **Option B (Incorrect):** Inverts `m` (`50 / 150`) and confuses `SSR / SST` (`0.10`) with `R²`.
- **Option C (Incorrect):** `0.10` is `SSR / SST`, not `1 - SSR / SST`.
- **Option D (Incorrect):** `10.0` divides `500 / 50` (`SST / ∑(x - x̄)²`).

</details>

---

### 33. Question

A housing model predicts price in **lakhs** (`1 crore = 100 lakhs`):

```rust
price_lakhs = 0.04 × sqft + 2.0 × bedrooms + 5.0
```

with `Test RMSE = 2.0` lakhs and `Test R² = 0.96`. If you convert the target column to **crores** (`price_crores = price_lakhs / 100`) and refit `LinearRegression()` on the exact same split:

Which statements about the new model and evaluation metrics are true? (Select all that apply)

- [ ] **A.** The `sqft` coefficient becomes `0.0004` crores/sqft and `intercept_` becomes `0.05` crores.
- [ ] **B.** `Test RMSE` becomes `0.02` crores.
- [ ] **C.** `Test MSE` becomes `0.0004` (crores)².
- [ ] **D.** `Test R²` shrinks by `100×` to `0.0096`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Dividing `y` by `100` divides all learned slopes and the intercept by `100`: `0.04/100 = 0.0004`, `2.0/100 = 0.02`, `5.0/100 = 0.05`.
- **Option B (Correct):** `RMSE` is in target units, so it scales linearly by `1/100`: `2.0 / 100 = 0.02` crores.
- **Option C (Correct):** `MSE` is in squared target units, so it scales by `(1/100)² = 1/10,000`: `4.0 / 10,000 = 0.0004`.
- **Option D (Incorrect):** `R² = 1 - SSR/SST` is scale-invariant (`(1/10,000)` cancels in numerator and denominator), so `Test R²` stays `0.96`.

</details>

---

### 34. Question

Consider the 5 points `x = [1, 2, 3, 4, 5]`, `y = [2, 4, 5, 4, 5]`, which have `x̄ = 3.0`, `ȳ = 4.0`, and OLS line `ŷ = 0.6x + 2.2`. Suppose you append a 6th point located precisely at the centroid `(x₆, y₆) = (3.0, 4.0)` and refit OLS.

How do the fitted slope `m` and intercept `c` change?

- [ ] **A.** Both `m` and `c` stay completely unchanged (`m = 0.6`, `c = 2.2`).
- [ ] **B.** `m` increases to `0.72` while `c` decreases to `1.84`.
- [ ] **C.** `m` drops to `0.50` because `n` grew from `5` to `6`.
- [ ] **D.** `c` increases by `+4.0`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Adding `(x̄, ȳ)` leaves `x̄ = 3.0` and `ȳ = 4.0` unchanged, and contributes `0` to both `∑(xᵢ - x̄)(yᵢ - ȳ)` and `∑(xᵢ - x̄)²` (and has `0` residual on the existing line `0.6(3)+2.2=4.0`), so OLS `m` and `c` are strictly unchanged!
- **Option B (Incorrect):** Zero residual at `(x̄, ȳ)` exerts zero pull on the line.
- **Option C (Incorrect):** Dividing numerator and denominator by `n` cancels out; the extra zero terms do not change the slope.
- **Option D (Incorrect):** The intercept stays `2.2`.

</details>

---

### 35. Question

Suppose a dataset has `4` input features and you transform `X` using `PolynomialFeatures(degree=2, include_bias=False)`.

How many transformed feature columns are generated? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `14`

#### Explanations:
- With `4` input features (`x₁, x₂, x₃, x₄`) and `include_bias=False`:
  - Linear terms (degree 1): `4`
  - Pure squared terms (degree 2): `4` (`x₁², x₂², x₃², x₄²`)
  - Pairwise interaction terms (degree 2): `C(4, 2) = 6` (`x₁x₂, x₁x₃, x₁x₄, x₂x₃, x₂x₄, x₃x₄`)
- Total = `4 + 4 + 6 = 14` columns (or `C(4 + 2, 2) - 1 = 15 - 1 = 14`).

</details>

---

### 36. Question

Trace Cell 9 of `Linear_Regression.ipynb`:

```python
x_vals = [2,4,6,8,10,12,13,14,15,16,17,18]
y_vals = [3,5,7,9,10,12,13,15,17,19,20,21]
m = 0
predictions = [m*x for x in x_vals]
errors = [p-y for p,y in zip(predictions,y_vals)]
gradients = sum(e*x for e,x in zip(errors,x_vals))/len(x_vals)
```

What exact numerical values do `sum(errors)` and `gradients` equal on this first iteration?

- [ ] **A.** `sum(errors) = -151`, `gradients = -170.0`
- [ ] **B.** `sum(errors) = +151`, `gradients = +170.0`
- [ ] **C.** `sum(errors) = -12`, `gradients = -12.58`
- [ ] **D.** `sum(errors) = -135`, `gradients = -151.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** With `m = 0`, `predictions` are all `0`, so `errors = -y_vals`, and `sum(errors) = -(3+5+7+9+10+12+13+15+17+19+20+21) = -151`. Then `∑(e*x) = -(6+20+42+72+100+144+169+210+255+304+340+378) = -2040`, and `gradients = -2040 / 12 = -170.0` (matching Cell 9 output!).
- **Option B (Incorrect):** Flips the signs (`errors = y - p` instead of `p - y`).
- **Option C (Incorrect):** `-12.58` is `-151 / 12` (mean of errors, not weighted by `x`).
- **Option D (Incorrect):** Mis-sums `y_vals`.

</details>

---

### 37. Question

Continue tracing Cell 10 of `Linear_Regression.ipynb` (`learning_rate = 0.01`, after Step 0 updates `m` to `1.7`):

```python
# Start of Step 1 with m = 1.7
predictions = [m*x for x in x_vals]
errors = [p-y for p,y in zip(predictions,y_vals)]
gradients = sum(e*x for e,x in zip(errors,x_vals))/len(x_vals)
m = m - (learning_rate * gradients)
```

Which values match the exact Step 1 execution output in Cell 10? (Select all that apply)

- [ ] **A.** The last prediction `predictions[-1]` (`x = 18`) equals `30.6`.
- [ ] **B.** The last error `errors[-1]` (`y = 21`) equals `+9.6`.
- [ ] **C.** `gradients` equals approximately `+88.2583`.
- [ ] **D.** Updated `m` equals approximately `0.8174`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** `1.7 × 18 = 30.6` (printed as `30.599999999999998` in IEEE-754 float in Cell 10).
- **Option B (Correct):** `30.6 - 21 = 9.6` (printed as `9.599999999999998`).
- **Option C (Correct):** Cell 10 prints `88.25833333333333`.
- **Option D (Correct):** `m = 1.7 - 0.01 × 88.258333... = 0.8174166666666667 ≈ 0.8174`.

</details>

---

### 38. Question

Trace Cell 11 of `Linear_Regression.ipynb`, where `learning_rate` is omitted (`m = m - gradients`):

```python
m = 0
for step in range(2):
    predictions = [m*x for x in x_vals]
    errors = [p-y for p,y in zip(predictions,y_vals)]
    gradients = sum(e*x for e,x in zip(errors,x_vals))/len(x_vals)
    m = m - gradients
```

After Step 0 sets `m = 170.0`, what is the approximate updated value of `m` at the end of Step 1?

- [ ] **A.** `81.74`
- [ ] **B.** `-25485.83`
- [ ] **C.** `25655.83`
- [ ] **D.** `1.12`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `81.74` confuses scaled step 1 with unscaled step 1.
- **Option B (Correct):** With `m = 170.0`, Cell 11 prints `gradients = 25655.833333333332`, and `m = 170.0 - 25655.833333333332 = -25485.833333333332`.
- **Option C (Incorrect):** `25655.83` is `gradients`, before subtracting from `170.0`.
- **Option D (Incorrect):** Without `learning_rate`, the loop diverges rather than converging to `1.12`.

</details>

---

### 39. Question

Using the exact printed parameters from `Pre-Read.md` Section B:

```python
# model.coef_ = [0.0462, 4.1901]
# model.intercept_ = 0.3223
```

Compute the model's predicted price (in ₹ lakh) for `Area_sqft = 1000` and `Bedrooms = 2`. (Enter a number rounded to 2 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `54.9`

#### Explanations:
- `ŷ = 0.3223 + (0.0462 × 1000) + (4.1901 × 2)`
- `= 0.3223 + 46.20 + 8.3802 = 54.9025`.
- Rounded to 2 decimal places: `54.90` (or `54.9`), matching the actual price `55` lakh in row 2 of the Pre-Read dataset very closely!

</details>

---

### 40. Question

Consider `Linear_Regression.ipynb` Cell 32 and Cells 37–41:

```python
# predictions: [125.12761259, 51.12304165, 72.28518959, 42.81493881, 34.86696131, 69.15569665]
# y_test:      [128,          50,          72,          45,          38,          70]
```

Given `y_test` has 6 values summing to `403`, `mean(y_test) ≈ 67.1667`, `SST ≈ 5368.83`, and `MSE = 4.1494`.

Which statements about this test evaluation are correct? (Select all that apply)

- [ ] **A.** `SSR = MSE × 6 ≈ 24.90`.
- [ ] **B.** `Test R² = 1 - (24.90 / 5368.83) ≈ 0.9954`.
- [ ] **C.** `RMSE = √4.1494 ≈ 2.0370` lakh.
- [ ] **D.** Because `y_test` has `6` values, `X` originally had `20` rows.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `SSR = n × MSE = 6 × 4.149406 = 24.8964 ≈ 24.90`.
- **Option B (Correct):** `R² = 1 - 24.8964 / 5368.8333 = 0.99536 ≈ 0.9954`.
- **Option C (Correct):** Cell 41 outputs `np.float64(2.037009125221864)`.
- **Option D (Incorrect):** With `test_size=0.2` and `6` test rows, `X` originally had `6 / 0.2 = 30` rows, not `20`.

</details>

---

### 41. Question

Trace this scikit-learn `Pipeline` comparing scaled vs. unscaled OLS regression:

```python
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression
from sklearn.pipeline import make_pipeline

X = np.array([[100, 1], [200, 3], [300, 2], [400, 5]], dtype=float)
y = np.array([15, 28, 34, 52], dtype=float)

pipe = make_pipeline(StandardScaler(), LinearRegression()).fit(X, y)
raw  = LinearRegression().fit(X, y)
```

Which statements about `pipe` vs. `raw` are accurate? (Select all that apply)

- [ ] **A.** `pipe.predict(X)` and `raw.predict(X)` produce identical predictions (up to floating-point precision `~1e-14`).
- [ ] **B.** `pipe[-1].intercept_` equals `mean(y) = 32.25`, because standardized features have mean `0`.
- [ ] **C.** `pipe[-1].coef_` equals `raw.coef_` element-for-element.
- [ ] **D.** Both models yield the exact same `R²` score on `X`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Unregularized OLS predictions are strictly invariant to affine feature scaling (`max |diff| ≈ 1.42e-14`).
- **Option B (Correct):** When `X` is standardized to zero mean, `x_scaled = 0` corresponds to the centroid of original `X`, where OLS always predicts `ȳ = (15+28+34+52)/4 = 129/4 = 32.25`.
- **Option C (Incorrect):** `raw.coef_` is `[0.0848, 2.9259]` (per original units), whereas `pipe[-1].coef_` is `[9.4826, 4.3275]` (per standard deviation).
- **Option D (Correct):** Identical predictions yield identical `R²`.

</details>

---

### 42. Question

Trace this polynomial pipeline on exact quadratic points (`y = x² + x + 1`):

```python
from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression
from sklearn.pipeline import make_pipeline
import numpy as np

X = np.array([[1], [2], [3], [4]])
y = np.array([3, 7, 13, 21])
pipe = make_pipeline(PolynomialFeatures(degree=2), LinearRegression()).fit(X, y)
print(np.round(pipe.predict([[5]]), 1)[0])
```

What does `print(...)` output?

- [ ] **A.** `25.0`
- [ ] **B.** `29.0`
- [ ] **C.** `31.0`
- [ ] **D.** `26.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `5² = 25` ignores `+ x + 1`.
- **Option B (Incorrect):** `29.0` underestimates `x² + x + 1`.
- **Option C (Correct):** `PolynomialFeatures(degree=2)` creates `[1, x, x²]`, allowing `LinearRegression` to fit `y = x² + x + 1` with zero residual (`coef_ = [0, 1, 1]`, `intercept_ = 1.0`). At `x = 5`, `ŷ = 5² + 5 + 1 = 31.0`.
- **Option D (Incorrect):** `5² + 1 = 26` omits the linear `+ x` term.

</details>

---

### 43. Question

Trace the following Python gradient calculation step by step:

```python
x_vals = [10, 20, 30]
y_vals = [12, 18, 33]
m = 1.0
preds = [m * x for x in x_vals]
errs = [p - y for p, y in zip(preds, y_vals)]
grad = sum(e * x for e, x in zip(errs, x_vals)) / len(x_vals)
print(round(grad, 2))
```

What is printed?

- [ ] **A.** `-1.0`
- [ ] **B.** `-23.33`
- [ ] **C.** `23.33`
- [ ] **D.** `-70.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `(-2 + 2 - 3) / 3 = -1.0` is `mean(errs)` without multiplying by `x`.
- **Option B (Correct):** `preds = [10, 20, 30]`, `errs = [10 - 12, 20 - 18, 30 - 33] = [-2, 2, -3]`. Weighted sum `= (-2)(10) + (2)(20) + (-3)(30) = -20 + 40 - 90 = -70`. `grad = -70 / 3 = -23.3333...`, rounded to `-23.33`.
- **Option C (Incorrect):** `+23.33` reverses the error subtraction (`y - p`).
- **Option D (Incorrect):** `-70.0` forgets `/ len(x_vals)`.

</details>

---

### 44. Question

Trace the array creation and split from `Pre-Read.md` Section E:

```python
X_demo = np.linspace(0, 10, 30).reshape(-1, 1)
y_demo = 2 * X_demo.ravel() + 3 + np.random.normal(0, 2, size=30)
X_tr, X_te, y_tr, y_te = train_test_split(X_demo, y_demo, test_size=0.3, random_state=0)
```

What are the exact shapes of `X_demo`, `X_tr`, `X_te`, and `y_te`?

- [ ] **A.** `X_demo: (30, 1)`, `X_tr: (21, 1)`, `X_te: (9, 1)`, `y_te: (9,)`
- [ ] **B.** `X_demo: (30,)`, `X_tr: (20, 1)`, `X_te: (10, 1)`, `y_te: (10, 1)`
- [ ] **C.** `X_demo: (30, 1)`, `X_tr: (9, 1)`, `X_te: (21, 1)`, `y_te: (21,)`
- [ ] **D.** `X_demo: (1, 30)`, `X_tr: (21, 1)`, `X_te: (9, 1)`, `y_te: (9, 1)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `.reshape(-1, 1)` turns 30 points into `(30, 1)`. With `test_size=0.3`, `0.3 × 30 = 9` test rows (`X_te: (9, 1)`, `y_te: (9,)`) and `21` train rows (`X_tr: (21, 1)`).
- **Option B (Incorrect):** `0.3 × 30 = 9`, not `10`, and `X_demo` was reshaped to 2D `(30, 1)`.
- **Option C (Incorrect):** Swaps train (`21`) and test (`9`) counts.
- **Option D (Incorrect):** `.reshape(-1, 1)` puts `1` in columns (`(30, 1)`), not rows (`(1, 30)`).

</details>

---

### 45. Question

A dataset has `2` numeric columns (`sqft`, `age_years`) and `1` categorical column (`city` with 3 unique values: `"Pune"`, `"Delhi"`, `"Mumbai"`). You preprocess `X` using a `ColumnTransformer` with `OneHotEncoder(drop="first")` on `city` and passthrough on the numeric columns, then pass the transformed matrix into `LinearRegression()`.

How many coefficients will `model.coef_` contain after `fit()`?

- [ ] **A.** `3`
- [ ] **B.** `4`
- [ ] **C.** `5`
- [ ] **D.** `6`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `3` ignores the extra dummy column created by encoding 3 categories.
- **Option B (Correct):** `2` numeric features pass through unchanged, and `OneHotEncoder(drop="first")` converts `3` unique categories into `3 - 1 = 2` binary columns (avoiding dummy-variable multicollinearity). Total features fed to `LinearRegression` = `2 + 2 = 4`, so `len(model.coef_) = 4`.
- **Option C (Incorrect):** `5` corresponds to `drop=None` (`2 + 3 = 5` columns).
- **Option D (Incorrect):** `6` counts the target or intercept inside `coef_`.

</details>

---

### 46. Question

Trace what happens when executing these four lines:

```python
import numpy as np
from sklearn.linear_model import LinearRegression

X = np.array([1, 2, 3, 4])
y = np.array([2, 4, 6, 8])
model = LinearRegression().fit(X, y)
```

What happens on the final line?

- [ ] **A.** `model.coef_` equals `[2.0]` and `model.intercept_` equals `0.0`.
- [ ] **B.** Scikit-learn raises a `ValueError` because `X` has shape `(4,)` (1D) instead of `(4, 1)` (2D).
- [ ] **C.** `model.coef_` equals `[2.0, 2.0, 2.0, 2.0]`.
- [ ] **D.** Scikit-learn automatically transposes `X` to `(1, 4)` and fits 4 features.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** That only happens if `X` is reshaped first (`X.reshape(-1, 1)`).
- **Option B (Correct):** Passing a 1D array `np.array([1, 2, 3, 4])` triggers `ValueError: Expected 2D array, got 1D array instead`.
- **Option C (Incorrect):** `fit()` rejects 1D `X` before parameter estimation.
- **Option D (Incorrect):** Scikit-learn never guesses whether a 1D vector represents `(4, 1)` or `(1, 4)`; it explicitly requires 2D input.

</details>

---

### 47. Question

Inspect the exact training residuals printed in `Pre-Read.md` Section D:

```python
residuals_train = np.array([-1.01, 0.47, 0.1, 0.12, 0.2, -0.15, -0.3, 0.57])
```

Which computed metrics on `residuals_train` are accurate? (Select all that apply)

- [ ] **A.** `sum(residuals_train) == 0.0`
- [ ] **B.** `MAE = 2.92 / 8 = 0.365` (rounds to `0.37`, matching Pre-Read Section C)
- [ ] **C.** `MSE ≈ 0.2178`
- [ ] **D.** `RMSE ≈ 0.4667` (rounds to `0.47`, matching Pre-Read Section C)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** `-1.01 + 0.47 + 0.10 + 0.12 + 0.20 - 0.15 - 0.30 + 0.57 = 0.00`.
- **Option B (Correct):** Sum of absolute values `= 1.01 + 0.47 + 0.10 + 0.12 + 0.20 + 0.15 + 0.30 + 0.57 = 2.92`; `MAE = 2.92 / 8 = 0.365 ≈ 0.37`.
- **Option C (Correct):** Sum of squares `= 1.0201 + 0.2209 + 0.01 + 0.0144 + 0.04 + 0.0225 + 0.09 + 0.3249 = 1.7428`; `MSE = 1.7428 / 8 = 0.21785 ≈ 0.2178`.
- **Option D (Correct):** `RMSE = √0.21785 ≈ 0.4667 ≈ 0.47`.

</details>

---

### 48. Question

In a test evaluation of a high-degree polynomial, `SST_test = 50.0` and `SSR_test = 131492.19`.

What exact `R²` score does `r2_score(y_te, y_pred)` return?

- [ ] **A.** `-2628.8438`
- [ ] **B.** `-2629.8438`
- [ ] **C.** `0.9996`
- [ ] **D.** `-131442.19`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `R² = 1 - (131492.19 / 50.0) = 1 - 2629.8438 = -2628.8438` (the exact Degree-15 test R² reported in `Pre-Read.md` Section E!).
- **Option B (Incorrect):** `-2629.8438` forgets the leading `1 - ...`.
- **Option C (Incorrect):** `0.9996` computes `1 - 50 / 131492.19`.
- **Option D (Incorrect):** `-131442.19` computes `SST - SSR` without dividing by `SST`.

</details>

---

### 49. Question

Trace this Pandas prediction script:

```python
import pandas as pd
from sklearn.linear_model import LinearRegression

train_df = pd.DataFrame({
    "sqft": [1000, 1500, 2000, 2500],
    "age":  [10,   5,    5,    0],
    "price": [45,  70,   90,   115]
})
X_tr = train_df[["sqft", "age"]]
y_tr = train_df["price"]
model = LinearRegression().fit(X_tr, y_tr)
pred = model.predict(pd.DataFrame({"sqft": [1200], "age": [8]}))
```

Notice `price = 0.04 * sqft - 1.0 * age + 15` fits all four training rows (`1000*0.04 - 10 + 15 = 45`, `1500*0.04 - 5 + 15 = 70`, `2000*0.04 - 5 + 15 = 90`, `2500*0.04 - 0 + 15 = 115`) with zero error!

What exact value does `pred[0]` equal?

- [ ] **A.** `55.0`
- [ ] **B.** `63.0`
- [ ] **C.** `71.0`
- [ ] **D.** `48.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Because `sqft` and `age` are linearly independent across the 4 rows and `y_tr` follows `0.04 * sqft - 1.0 * age + 15` exactly, OLS recovers `coef_ = [0.04, -1.0]` and `intercept_ = 15.0`. At `(1200, 8)`: `0.04(1200) - 1.0(8) + 15 = 48 - 8 + 15 = 55.0`.
- **Option B (Incorrect):** `63.0` omits `-1.0 * 8`.
- **Option C (Incorrect):** `71.0` adds `+8` instead of subtracting `8`.
- **Option D (Incorrect):** `48.0` only computes `0.04 × 1200`.

</details>

---

### 50. Question

Trace this end-to-end pipeline execution:

```python
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression

X_train = np.array([[10], [20], [30], [40]], dtype=float)
y_train = np.array([25, 45, 65, 85], dtype=float)
X_test  = np.array([[50]], dtype=float)

scaler = StandardScaler()
X_tr_s = scaler.fit_transform(X_train)
X_te_s = scaler.transform(X_test)

model = LinearRegression().fit(X_tr_s, y_train)
y_pred = model.predict(X_te_s)
```

What are the exact values of `model.intercept_` and `y_pred[0]`?

- [ ] **A.** `model.intercept_ = 5.0`, `y_pred[0] = 105.0`
- [ ] **B.** `model.intercept_ = 55.0`, `y_pred[0] = 105.0`
- [ ] **C.** `model.intercept_ = 55.0`, `y_pred[0] = 55.0`
- [ ] **D.** `model.intercept_ = 25.0`, `y_pred[0] = 125.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `5.0` is the intercept on *unscaled* `X` (`y = 2x + 5`), whereas `model` was fit on *scaled* `X_tr_s` (mean `0`), making `intercept_ = mean(y_train) = 55.0`.
- **Option B (Correct):** `y_train` follows `y = 2x + 5` exactly (`mean = (25+45+65+85)/4 = 55.0`). Because `StandardScaler` centers `X_tr_s` to mean `0`, `model.intercept_ = 55.0`. When `X_test = [[50]]` is transformed with the *training* mean (`25`) and std (`√125`), `model.predict(X_te_s)` outputs exact `2(50) + 5 = 105.0`.
- **Option C (Incorrect):** `55.0` is the prediction for `X = 25`, not `X = 50`.
- **Option D (Incorrect):** `25.0` is `mean(X_train)`, not `model.intercept_`.

</details>

---
