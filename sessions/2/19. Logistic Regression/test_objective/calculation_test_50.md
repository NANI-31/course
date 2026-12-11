# Logistic Regression — Quantitative Calculation & Pipeline Tracing Test (50 Questions)

### 1. Question

A binary Logistic Regression model has weights `w = [0.4, -0.5, 0.5]` and intercept `b = -1.5`. An applicant has feature vector `x = [5, 2, 4]`.

What is the linear score `z = w·x + b` before passing through the sigmoid function? (Enter a number rounded to 1 decimal place)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `1.5`

#### Explanations:
1. Multiply each feature by its weight and add the intercept:
   `z = (0.4 × 5) + (-0.5 × 2) + (0.5 × 4) - 1.5`
2. Simplify term by term:
   `z = 2.0 - 1.0 + 2.0 - 1.5 = 1.5`.

</details>

---

### 2. Question

Given a linear score `z = 1.5`, apply the sigmoid function `σ(z) = 1 / (1 + e⁻ᶻ)`.

(Reference: `e⁻¹·⁵ ≈ 0.22313`)

What is the predicted class-1 probability `σ(1.5)` rounded to 4 decimal places?

- [ ] **A.** `0.8176`
- [ ] **B.** `0.1824`
- [ ] **C.** `0.6667`
- [ ] **D.** `0.9526`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `σ(1.5) = 1 / (1 + e⁻¹·⁵) = 1 / (1 + 0.22313) = 1 / 1.22313 ≈ 0.81757 ≈ 0.8176`.
- **Option B (Incorrect):** `0.1824` is `1 - σ(1.5) = σ(-1.5)`, which is `P(class 0)` rather than `P(class 1)`.
- **Option C (Incorrect):** `0.6667` incorrectly computes `1 / 1.5`.
- **Option D (Incorrect):** `0.9526` is `σ(3.0)`, not `σ(1.5)`.

</details>

---

### 3. Question

Compute the sigmoid output `σ(z) = 1 / (1 + e⁻ᶻ)` when the linear combination equals `z = -2.0`.

(Reference: `e² ≈ 7.38906`)

What is `σ(-2.0)` rounded to 4 decimal places?

- [ ] **A.** `0.1192`
- [ ] **B.** `0.8808`
- [ ] **C.** `0.2689`
- [ ] **D.** `-0.1192`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `σ(-2.0) = 1 / (1 + e⁻⁽⁻²⁾) = 1 / (1 + e²) = 1 / (1 + 7.38906) = 1 / 8.38906 ≈ 0.11920`.
- **Option B (Incorrect):** `0.8808` is `σ(+2.0)`, which equals `P(class 0)` when `z = -2.0`.
- **Option C (Incorrect):** `0.2689` is `σ(-1.0)`, not `σ(-2.0)`.
- **Option D (Incorrect):** Sigmoid outputs are strictly positive inside `(0, 1)`, never negative.

</details>

---

### 4. Question

In a binary `LogisticRegression` classifier, an observation sits directly on the default decision boundary (`z = 0.0`).

What is `P(class 0)` returned by `predict_proba` for this observation? (Enter a number rounded to 1 decimal place)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `0.5`

#### Explanations:
1. At `z = 0.0`, `P(class 1) = σ(0) = 1 / (1 + e⁰) = 1 / 2 = 0.5`.
2. By the complement rule `P(class 0) + P(class 1) = 1`, `P(class 0) = 1 - 0.5 = 0.5`.

</details>

---

### 5. Question

A fitted conversion classifier outputs `P(convert = 1) = 0.75` for a visitor.

What are the predicted odds `p / (1 - p)` of conversion for this visitor?

- [ ] **A.** `3.0` (i.e., `3 : 1` odds)
- [ ] **B.** `0.75`
- [ ] **C.** `0.25`
- [ ] **D.** `1.33`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `odds = p / (1 - p) = 0.75 / (1 - 0.75) = 0.75 / 0.25 = 3.0`.
- **Option B (Incorrect):** `0.75` is the probability `p`, not the odds `p / (1 - p)`.
- **Option C (Incorrect):** `0.25` is `1 - p`, the complement probability.
- **Option D (Incorrect):** `1.33 = 1 / 0.75` is not the odds ratio.

</details>

---

### 6. Question

An event in a binary Logistic Regression model has predicted odds `p / (1 - p) = 4.0`.

What is the corresponding predicted probability `p`?

- [ ] **A.** `0.80`
- [ ] **B.** `0.20`
- [ ] **C.** `0.25`
- [ ] **D.** `0.75`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Solving `p / (1 - p) = 4` gives `p = 4 / (1 + 4) = 4 / 5 = 0.80`.
- **Option B (Incorrect):** `0.20` is `1 - p` (the probability when odds are `1/4 = 0.25`).
- **Option C (Incorrect):** `0.25 = 1 / 4` is the inverse of the odds, not `p`.
- **Option D (Incorrect):** `0.75` corresponds to odds of `3.0`, not `4.0`.

</details>

---

### 7. Question

A binary Logistic Regression model produces `p = 1 / (1 + e⁻³) ≈ 0.9526` for an applicant.

What is the exact log-odds `z = ln(p / (1 - p))` for this applicant? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `3`

#### Explanations:
1. Since `p = σ(z) = 1 / (1 + e⁻ᶻ)` and we are given `p = 1 / (1 + e⁻³)`, comparing directly gives `z = 3`.
2. Equivalently, `p / (1 - p) = e³`, so `ln(p / (1 - p)) = ln(e³) = 3`.

</details>

---

### 8. Question

In `Logistic_Regression.ipynb`, `probabilities[0][1]` is `0.0018` (`1.80835e-03`) for class `1` (`approved`).

Using the complement rule `p₀ + p₁ = 1`, what is `probabilities[0][0]` (`P(rejected)`) rounded to 4 decimal places?

- [ ] **A.** `0.9982`
- [ ] **B.** `0.0018`
- [ ] **C.** `0.5000`
- [ ] **D.** `0.9820`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `p₀ = 1 - p₁ = 1 - 0.0018 = 0.9982` (matching `9.98191649e-01` in cell 30 of the notebook).
- **Option B (Incorrect):** `0.0018` is `p₁`, not `p₀`.
- **Option C (Incorrect):** `0.5000` only occurs when `p₀ = p₁ = 0.5`.
- **Option D (Incorrect):** `1 - 0.018 = 0.9820` misplaces the decimal point by one place.

</details>

---

### 9. Question

Compute the binary cross-entropy (log-loss) `-(y · ln(p) + (1 - y) · ln(1 - p))` for a single sample with `y = 1` and `p = 0.5`.

(Reference: `ln(0.5) = -ln(2) ≈ -0.69315`)

What is the exact log-loss rounded to 4 decimal places?

- [ ] **A.** `0.6931`
- [ ] **B.** `0.5000`
- [ ] **C.** `1.3863`
- [ ] **D.** `0.3069`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** With `y = 1`, `Loss = -ln(0.5) = ln(2) ≈ 0.69315` (`0.6931` to 4 decimal places; note `float` rounding of `0.693147...` gives `0.6931`).
- **Option B (Incorrect):** `0.5000` is the predicted probability, not `-ln(0.5)`.
- **Option C (Incorrect):** `1.3863 = 2 × 0.69315 = -ln(0.25)`, not `-ln(0.5)`.
- **Option D (Incorrect):** `1 - 0.6931 = 0.3069` is an erroneous subtraction.

</details>

---

### 10. Question

For a negative observation (`y = 0`), a badly miscalibrated classifier predicts `p = 0.90` (`90%` chance of class `1`).

(Reference: `ln(0.1) ≈ -2.30259`)

What is the binary cross-entropy loss `-(y · ln(p) + (1 - y) · ln(1 - p))` for this mistake rounded to 4 decimal places?

- [ ] **A.** `2.3026`
- [ ] **B.** `0.1054`
- [ ] **C.** `0.9000`
- [ ] **D.** `0.1000`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Since `y = 0`, `Loss = -ln(1 - p) = -ln(1 - 0.90) = -ln(0.10) ≈ 2.30259 ≈ 2.3026`.
- **Option B (Incorrect):** `0.1054 = -ln(0.90)` would be the loss if `y` had been `1`, not `0`.
- **Option C (Incorrect):** `0.9000` is the absolute error `|y - p|`, not binary cross-entropy.
- **Option D (Incorrect):** `0.1000` is `1 - p`, not `-ln(1 - p)`.

</details>

---

### 11. Question

In scikit-learn's `LogisticRegression(C=...)`, `C` is defined as `C = 1 / λ`. An engineer wants regularization strength `λ = 0.05`.

What value of `C` corresponds to `λ = 0.05`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `20`

#### Explanations:
1. Use `C = 1 / λ`.
2. Substitute `λ = 0.05 = 1/20`:
   `C = 1 / 0.05 = 20`.

</details>

---

### 12. Question

Suppose a tuned model uses `LogisticRegression(C=0.2)`.

What is the corresponding regularization strength `λ = 1 / C`?

- [ ] **A.** `5.0`
- [ ] **B.** `0.2`
- [ ] **C.** `2.0`
- [ ] **D.** `0.05`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `λ = 1 / C = 1 / 0.2 = 5.0`.
- **Option B (Incorrect):** `0.2` is `C` itself, not `1 / C`.
- **Option C (Incorrect):** `2.0` corresponds to `C = 0.5`.
- **Option D (Incorrect):** `0.05` corresponds to `C = 20`.

</details>

---

### 13. Question

A 2D binary classifier has decision boundary `3x₁ - 2x₂ + 6 = 0` at threshold `0.5`.

For `x₁ = 4`, what value of `x₂` places the point exactly on the `0.5` decision boundary?

- [ ] **A.** `9`
- [ ] **B.** `6`
- [ ] **C.** `3`
- [ ] **D.** `-9`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Substitute `x₁ = 4`: `3(4) - 2x₂ + 6 = 0 ⇒ 18 - 2x₂ = 0 ⇒ x₂ = 9`.
- **Option B (Incorrect):** `3(4) - 2(6) + 6 = 6 ≠ 0`.
- **Option C (Incorrect):** `3(4) - 2(3) + 6 = 12 ≠ 0`.
- **Option D (Incorrect):** `3(4) - 2(-9) + 6 = 36 ≠ 0`.

</details>

---

### 14. Question

A binary Logistic Regression model learns coefficient `w_pages = 1.0986` (`≈ ln(3)`) for `pages_viewed`.

Holding all other features constant, by what factor do the odds `p / (1 - p)` multiply when `pages_viewed` increases by `1` page?

- [ ] **A.** `3.0` (triples the odds)
- [ ] **B.** `1.0986`
- [ ] **C.** `0.3333`
- [ ] **D.** `9.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Adding `1` to `pages_viewed` adds `w_pages = ln(3)` to `z`, which multiplies `odds = e^z` by `e^(ln(3)) = 3.0`.
- **Option B (Incorrect):** `1.0986` is added to the *log-odds* `z`, whereas the *odds* multiply by `e^(1.0986) = 3.0`.
- **Option C (Incorrect):** `0.3333` would occur if `w_pages` were `-1.0986`.
- **Option D (Incorrect):** `9.0 = 3²` corresponds to a `+2` page increase, not `+1`.

</details>

---

### 15. Question

A dataset of `400` rows contains `320` class-`0` rows and `80` class-`1` rows. You run:

```python
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y
)
```

Which statements accurately state the resulting sample counts?

- [ ] **A.** `y_test` contains `100` total rows: `80` class `0` and `20` class `1`.
- [ ] **B.** `y_train` contains `300` total rows: `240` class `0` and `60` class `1`.
- [ ] **C.** Both `y_train` and `y_test` retain `20%` class `1` and `80%` class `0`.
- [ ] **D.** `y_test` contains `50` class `0` and `50` class `1`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `0.25 × 320 = 80` zeros and `0.25 × 80 = 20` ones (`100` total).
- **Option B (Correct):** `0.75 × 320 = 240` zeros and `0.75 × 80 = 60` ones (`300` total).
- **Option C (Correct):** `80/400 = 60/300 = 20/100 = 20%`.
- **Option D (Incorrect):** `stratify=y` preserves original proportions (`80/20`), not `50/50`.

</details>

---

### 16. Question

A binary `LogisticRegression(fit_intercept=True)` model is trained on a dataset with `12` numeric features.

How many total scalar parameters (`coef_` + `intercept_`) are learned?

- [ ] **A.** `13` (`12` weights in `coef_` plus `1` scalar in `intercept_`)
- [ ] **B.** `12`
- [ ] **C.** `24` (`2 × 12` weights)
- [ ] **D.** `26`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Binary `LogisticRegression` stores `coef_` of shape `(1, 12)` (`12` weights) and `intercept_` of shape `(1,)` (`1` intercept), totaling `13` parameters.
- **Option B (Incorrect):** `12` omits the learned intercept `b`.
- **Option C (Incorrect):** Binary `LogisticRegression` uses a single parameter vector `(1, 12)`, not `(2, 12)`.
- **Option D (Incorrect):** `26` would only occur if two separate vectors `(2, 12) + (2,)` were stored.

</details>

---

### 17. Question

A multiclass `LogisticRegression(fit_intercept=True)` model is trained on `7` features with `4` distinct classes.

How many total scalar parameters (`coef_` + `intercept_`) are stored in the fitted model?

- [ ] **A.** `32` (`4 × 7 = 28` weights plus `4` intercepts)
- [ ] **B.** `28`
- [ ] **C.** `11`
- [ ] **D.** `8`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** For `K = 4` classes and `p = 7` features, `coef_` has shape `(4, 7)` (`28` weights) and `intercept_` has shape `(4,)` (`4` intercepts), totaling `28 + 4 = 32` scalars.
- **Option B (Incorrect):** `28` forgets the `4` intercepts.
- **Option C (Incorrect):** `4 + 7 = 11` adds dimensions instead of multiplying `K × p`.
- **Option D (Incorrect):** `7 + 1 = 8` applies only to binary (`K = 2`) classification.

</details>

---

### 18. Question

Recall that the derivative of the sigmoid function `σ(z)` with respect to `z` is `σ'(z) = σ(z) · (1 - σ(z))`.

Which statements about `σ'(z)` are mathematically correct?

- [ ] **A.** At `z = 0`, `σ(0) = 0.5`, so `σ'(0) = 0.5 × 0.5 = 0.25`.
- [ ] **B.** When `σ(z) = 0.8`, `σ'(z) = 0.8 × 0.2 = 0.16`.
- [ ] **C.** `σ'(z)` achieves its maximum value (`0.25`) at `z = 0` and shrinks toward `0` as `|z| → ∞`.
- [ ] **D.** At `z = 0`, `σ'(0) = 0.5`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `0.5 × (1 - 0.5) = 0.25`.
- **Option B (Correct):** `0.8 × (1 - 0.8) = 0.8 × 0.2 = 0.16`.
- **Option C (Correct):** Because `p(1 - p)` is a downward parabola peaking at `p = 0.5` (`z = 0`), the steepest sigmoid slope is `0.25` at `z = 0`, flattening toward `0` at the tails.
- **Option D (Incorrect):** `0.5` is `σ(0)`, whereas `σ'(0) = 0.25`.

</details>

---

### 19. Question

Given regularization hyperparameter `C = 0.25` (so `λ = 1 / C`) and learned weight vector `w = [1.0, -2.0, 2.0]`, compute the L2 penalty term `(λ / 2) ∑ wⱼ²`.

What is the value of the L2 penalty term?

- [ ] **A.** `18.0`
- [ ] **B.** `9.0`
- [ ] **C.** `1.125`
- [ ] **D.** `36.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `λ = 1 / 0.25 = 4.0`. Squared weight sum = `1² + (-2)² + 2² = 1 + 4 + 4 = 9.0`. Penalty = `(4.0 / 2) × 9.0 = 2.0 × 9.0 = 18.0`.
- **Option B (Incorrect):** `9.0` is `∑ wⱼ²` before multiplying by `λ / 2 = 2.0`.
- **Option C (Incorrect):** `1.125` uses `C / 2 = 0.125` instead of `λ / 2 = 2.0`.
- **Option D (Incorrect):** `36.0` forgets the `/ 2` factor in `(λ / 2) ∑ wⱼ²`.

</details>

---

### 20. Question

An analyst wants to lower a binary classifier's decision threshold to `p = 0.20`.

(Reference: `ln(4) ≈ 1.3863`)

What linear score `z` corresponds exactly to `σ(z) = 0.20`?

- [ ] **A.** `-1.3863`
- [ ] **B.** `1.3863`
- [ ] **C.** `-0.6931`
- [ ] **D.** `0.2000`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `z = ln(p / (1 - p)) = ln(0.20 / 0.80) = ln(1 / 4) = -ln(4) ≈ -1.3863`.
- **Option B (Incorrect):** `+1.3863` corresponds to `p = 0.80`, not `0.20`.
- **Option C (Incorrect):** `-0.6931 = -ln(2)` corresponds to `p = 1/3 ≈ 0.3333`.
- **Option D (Incorrect):** `0.2000` is the probability `p`, not `z`.

</details>

---

### 21. Question

A binary Logistic Regression model has weights `w = [0.3, -0.5]` and intercept `b = -1.0`. Evaluate an observation with `x = [10, 2]` and true label `y = 1`.

(Reference: `σ(1.0) ≈ 0.7311`, `-ln(0.7311) ≈ 0.3133`)

Which statements accurately trace all steps for this observation?

- [ ] **A.** The linear score is `z = 1.0`.
- [ ] **B.** The predicted probability of class `1` is `σ(1.0) ≈ 0.7311`.
- [ ] **C.** At threshold `0.5`, the predicted class is `1` (correct classification).
- [ ] **D.** The binary cross-entropy loss for this sample is `0.3133`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** `z = (0.3 × 10) + (-0.5 × 2) - 1.0 = 3.0 - 1.0 - 1.0 = 1.0`.
- **Option B (Correct):** `σ(1.0) = 1 / (1 + e⁻¹) ≈ 0.7311`.
- **Option C (Correct):** `0.7311 ≥ 0.5`, so predicted label is `1`, matching `y = 1`.
- **Option D (Correct):** With `y = 1`, `Loss = -ln(0.7311) ≈ 0.3133`.

</details>

---

### 22. Question

A scikit-learn `Pipeline` chains `StandardScaler()` and `LogisticRegression()`. On `X_train` (2 features), `StandardScaler` learns `mean_ = [50, 150]` and `scale_ = [10, 25]`. `LogisticRegression` learns `coef_[0] = [0.8, -0.3]` and `intercept_[0] = -0.5`.

Test applicant `x = [70, 200]` enters `pipe.predict_proba([x])`.

What is the predicted `P(class 1)` for this test applicant? (Enter a number rounded to 4 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `0.6225`

#### Explanations:
1. Standardize both features using training `mean_` and `scale_`:
   `x₁_scaled = (70 - 50) / 10 = 2.0`
   `x₂_scaled = (200 - 150) / 25 = 2.0`
2. Compute the linear score `z`:
   `z = (0.8 × 2.0) + (-0.3 × 2.0) - 0.5 = 1.6 - 0.6 - 0.5 = 0.5`
3. Apply sigmoid:
   `σ(0.5) = 1 / (1 + e⁻⁰·⁵) = 1 / (1 + 0.6065307) ≈ 0.622459`
4. Rounded to 4 decimal places: `0.6225`.

</details>

---

### 23. Question

Six test records have `y_test = [0, 1, 0, 1, 0, 1]` and `probs[:, 1] = [0.22, 0.35, 0.48, 0.52, 0.68, 0.81]`. Evaluate rule `(probs[:, 1] >= t).astype(int)` at `t ∈ {0.3, 0.5, 0.7}`.

Which statements are true across these three thresholds?

- [ ] **A.** At `t = 0.3`, predicted positives = `5`, accuracy = `0.6667` (`4/6`).
- [ ] **B.** At `t = 0.5`, predicted positives = `3`, accuracy = `0.6667` (`4/6`).
- [ ] **C.** At `t = 0.7`, predicted positives = `1`, accuracy = `0.6667` (`4/6`).
- [ ] **D.** Because accuracy is `0.6667` at all three thresholds, the exact same `4` observations are classified correctly at `0.3`, `0.5`, and `0.7`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** At `t = 0.3`, predictions are `[0, 1, 1, 1, 1, 1]` (`5` positives); errors are indices `2` and `4` (`4/6 = 0.6667`).
- **Option B (Correct):** At `t = 0.5`, predictions are `[0, 0, 0, 1, 1, 1]` (`3` positives); errors are indices `1` and `4` (`4/6 = 0.6667`).
- **Option C (Correct):** At `t = 0.7`, predictions are `[0, 0, 0, 0, 0, 1]` (`1` positive); errors are indices `1` and `3` (`4/6 = 0.6667`).
- **Option D (Incorrect):** Different samples fail at each threshold (`[2, 4]` at `0.3`, `[1, 4]` at `0.5`, `[1, 3]` at `0.7`) — demonstrating why accuracy hides false-positive vs false-negative trade-offs!

</details>

---

### 24. Question

A 2D Logistic Regression model has `z = 0.4x₁ + 0.8x₂ - 2.0`. An analyst compares the decision boundary at threshold `0.5` (`z = 0`) against the boundary at threshold `σ(1.0) ≈ 0.7311` (`z = 1.0`), both evaluated at `x₁ = 2`.

By how much does `x₂` on the decision boundary increase when raising the threshold from `0.5` to `0.7311`?

- [ ] **A.** From `1.50` to `2.75` (an increase of `+1.25`)
- [ ] **B.** From `2.50` to `3.75` (an increase of `+1.25`)
- [ ] **C.** From `1.50` to `2.00` (an increase of `+0.50`)
- [ ] **D.** From `1.50` to `1.50` (no change)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** At `z = 0` and `x₁ = 2`: `0.4(2) + 0.8x₂ - 2.0 = 0 ⇒ 0.8x₂ = 1.2 ⇒ x₂ = 1.50`. At `z = 1.0` and `x₁ = 2`: `0.4(2) + 0.8x₂ - 2.0 = 1.0 ⇒ 0.8x₂ = 2.2 ⇒ x₂ = 2.75`. Increase = `2.75 - 1.50 = +1.25`.
- **Option B (Incorrect):** `2.50` ignores the `0.4(2) = 0.8` contribution from `x₁`.
- **Option C (Incorrect):** `+0.50` divides `1.0` by `2` instead of dividing by `0.8`.
- **Option D (Incorrect):** Changing the threshold shifts the parallel boundary line outward along `+w`.

</details>

---

### 25. Question

Compare Model A and Model B on 3 test observations with true labels `y = [1, 0, 1]`:
- Model A predicts `P(1) = [0.8, 0.2, 0.6]`
- Model B predicts `P(1) = [0.9, 0.4, 0.9]`

(Reference: `-ln(0.9) ≈ 0.1054`, `-ln(0.8) ≈ 0.2231`, `-ln(0.6) ≈ 0.5108`)

Which statement accurately compares their mean binary cross-entropy losses?

- [ ] **A.** Model A has mean log-loss `0.3190`, whereas Model B has a lower (better) mean log-loss `0.2405`, even though both models achieve `100%` accuracy at threshold `0.5`.
- [ ] **B.** Model A has lower mean log-loss (`0.2405`) than Model B (`0.3190`).
- [ ] **C.** Both models have identical mean log-loss (`0.3190`) because both achieve `100%` accuracy.
- [ ] **D.** Model B has mean log-loss `0.7216`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):**
  - Model A losses: `[-ln(0.8), -ln(1-0.2), -ln(0.6)] = [0.2231, 0.2231, 0.5108]`; mean = `0.9570 / 3 = 0.3190`.
  - Model B losses: `[-ln(0.9), -ln(1-0.4), -ln(0.9)] = [0.1054, 0.5108, 0.1054]`; mean = `0.7216 / 3 = 0.2405`.
  At threshold `0.5`, both predict `[1, 0, 1]` (`100%` accuracy), yet Model B achieves lower log-loss.
- **Option B (Incorrect):** This swaps Model A and Model B's losses.
- **Option C (Incorrect):** Log-loss depends on continuous predicted probabilities, not just thresholded accuracy.
- **Option D (Incorrect):** `0.7216` is the *sum* of Model B's 3 losses before dividing by `3`.

</details>

---

### 26. Question

In a binary Logistic Regression model, an initial feature configuration gives predicted probability `p = 0.25`. One numeric feature `x` has learned coefficient `w = ln(2) ≈ 0.6931`.

If `x` increases by `3` units (all else unchanged), first compute the new odds `p' / (1 - p')`, then convert back to probability `p'`.

What is the new predicted probability `p'` rounded to 4 decimal places?

- [ ] **A.** `0.7273` (`8 / 11`)
- [ ] **B.** `0.6667` (`2 / 3`)
- [ ] **C.** `0.5000` (`1 / 2`)
- [ ] **D.** `0.8889` (`8 / 9`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Initial odds = `0.25 / (1 - 0.25) = 1/3`. Increasing `x` by `3` multiplies odds by `(e^w)³ = 2³ = 8`, giving new odds = `(1/3) × 8 = 8/3 ≈ 2.6667`. Convert back to probability: `p' = (8/3) / (1 + 8/3) = 8 / 11 ≈ 0.7273`.
- **Option B (Incorrect):** `2/3` results from multiplying odds by `2` instead of `2³ = 8`.
- **Option C (Incorrect):** `0.5000` corresponds to odds `1.0`.
- **Option D (Incorrect):** `8/9` assumes initial odds were `1/1` (`p = 0.5`) rather than `1/3` (`p = 0.25`).

</details>

---

### 27. Question

A fraud classifier evaluates `40` test transactions:
- At threshold `0.5`: `15` transactions are predicted positive (`1`), of which `12` are true positives.
- At threshold `0.3`: `24` transactions are predicted positive (`1`), of which `14` are true positives.

When lowering the threshold from `0.5` to `0.3`, how many negative predictions flipped to positive, and how did false positives change?

- [ ] **A.** `9` transactions flipped from `0` to `1`, and false positives rose from `3` to `10` (`+7` extra false alarms to catch `+2` extra true fraud cases).
- [ ] **B.** `9` transactions flipped from `1` to `0`, and false positives dropped from `10` to `3`.
- [ ] **C.** `2` transactions flipped from `0` to `1`, and false positives rose from `12` to `14`.
- [ ] **D.** `15` transactions flipped from `0` to `1`, and false positives stayed constant at `3`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Total predicted positives grew from `15` to `24` (`24 - 15 = 9` flipped `0 → 1`). At `0.5`, false positives = `15 - 12 = 3`. At `0.3`, false positives = `24 - 14 = 10`. Out of the `9` newly flagged transactions, `2` were true positives (`14 - 12`) and `7` were false positives (`10 - 3`).
- **Option B (Incorrect):** Lowering the threshold flips `0 → 1`, never `1 → 0`.
- **Option C (Incorrect):** `2` is only the increase in true positives (`14 - 12`), ignoring the `7` new false positives.
- **Option D (Incorrect):** Only `9` rows flipped (`24 - 15`), not `15`.

</details>

---

### 28. Question

Consider a regularized binary cross-entropy objective over 2 observations:
- `J = (1/2) · [Loss₁ + Loss₂] + (λ / 2) · ∑ wⱼ²`, where `λ = 1 / C`.
- Observation 1 (`y = 1`): `p = 0.5`
- Observation 2 (`y = 0`): `p = 0.5`
- Hyperparameter `C = 0.5` and learned weights `w = [1.0, -1.0]`.

(Reference: `ln(2) ≈ 0.69315`)

What is the total regularized objective `J`? (Enter a number rounded to 4 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `2.6931`

#### Explanations:
1. Compute mean binary cross-entropy:
   `Loss₁ = -ln(0.5) = ln(2) ≈ 0.69315`
   `Loss₂ = -ln(1 - 0.5) = ln(2) ≈ 0.69315`
   `Mean loss = (0.69315 + 0.69315) / 2 = 0.69315`
2. Compute L2 penalty:
   `λ = 1 / C = 1 / 0.5 = 2.0`
   `∑ wⱼ² = 1.0² + (-1.0)² = 2.0`
   `Penalty = (2.0 / 2) × 2.0 = 2.0`
3. Total objective `J = 0.69315 + 2.0 = 2.69315` (`2.6931` rounded to 4 decimal places using Python `round(2.693147..., 4)`).

</details>

---

### 29. Question

In a 2D feature space (`x₁, x₂ ≥ 0`), a binary Logistic Regression model has decision boundary `0.5x₁ + 1.0x₂ - 3.0 = 0` at threshold `0.5`.

What are the `x₁`-intercept (at `x₂ = 0`) and `x₂`-intercept (at `x₁ = 0`) of this boundary, and what is the area of the triangle formed between the boundary and the positive axes?

- [ ] **A.** `x₁`-intercept = `6.0`, `x₂`-intercept = `3.0`, and triangle area = `9.0`.
- [ ] **B.** `x₁`-intercept = `3.0`, `x₂`-intercept = `6.0`, and triangle area = `9.0`.
- [ ] **C.** `x₁`-intercept = `6.0`, `x₂`-intercept = `3.0`, and triangle area = `18.0`.
- [ ] **D.** `x₁`-intercept = `1.5`, `x₂`-intercept = `3.0`, and triangle area = `2.25`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Setting `x₂ = 0` gives `0.5x₁ = 3.0 ⇒ x₁ = 6.0`. Setting `x₁ = 0` gives `1.0x₂ = 3.0 ⇒ x₂ = 3.0`. Triangle area = `(1/2) × base × height = 0.5 × 6.0 × 3.0 = 9.0`.
- **Option B (Incorrect):** This swaps the `x₁` and `x₂` intercepts.
- **Option C (Incorrect):** `18.0` omits the `1/2` factor in triangle area.
- **Option D (Incorrect):** `1.5` multiplies `3.0 × 0.5` instead of dividing `3.0 / 0.5`.

</details>

---

### 30. Question

For a positive observation (`y = 1`), compare the binary cross-entropy loss when a model predicts `p = 0.05` versus when it predicts `p = 0.50`.

(Reference: `ln(20) ≈ 2.99573`, `ln(2) ≈ 0.69315`)

Approximately how many times larger is the log-loss at `p = 0.05` compared to `p = 0.50`?

- [ ] **A.** `4.32` times larger (`2.9957 / 0.6931 ≈ 4.3219`)
- [ ] **B.** `10.00` times larger
- [ ] **C.** `2.30` times larger
- [ ] **D.** `0.45` times larger

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Loss at `p = 0.05` is `-ln(0.05) = ln(20) ≈ 2.99573`. Loss at `p = 0.50` is `-ln(0.50) = ln(2) ≈ 0.69315`. Ratio = `2.99573 / 0.69315 ≈ 4.3219`.
- **Option B (Incorrect):** `10` is `0.50 / 0.05`, the ratio of probabilities rather than log-losses.
- **Option C (Incorrect):** `2.3026` is `-ln(0.10)`, not the ratio.
- **Option D (Incorrect):** `0.45` is `0.50 - 0.05`.

</details>

---

### 31. Question

A 3-class Logistic Regression model produces raw logits `z_A = [1.0, 2.0, 3.0]` under strong regularization, and `z_B = [2.0, 4.0, 6.0]` when `C` is increased (doubling all logits).

(Reference: `e¹≈2.7183, e²≈7.3891, e³≈20.0855, e⁴≈54.5982, e⁶≈403.4288`)

Which statements accurately compare the resulting softmax probability vectors?

- [ ] **A.** For `z_A`, softmax probabilities are `[0.0900, 0.2447, 0.6652]`.
- [ ] **B.** For `z_B`, softmax probabilities are `[0.0159, 0.1173, 0.8668]`.
- [ ] **C.** Doubling the logits sharpens the distribution, raising the winning class probability from `0.6652` to `0.8668`.
- [ ] **D.** Doubling all logits leaves the softmax probabilities unchanged at `[0.0900, 0.2447, 0.6652]`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Sum for `z_A`: `2.7183 + 7.3891 + 20.0855 = 30.1929`. Dividing gives `[0.0900, 0.2447, 0.6652]`.
- **Option B (Correct):** Sum for `z_B`: `7.3891 + 54.5982 + 403.4288 = 465.4161`. Dividing gives `[0.0159, 0.1173, 0.8668]`.
- **Option C (Correct):** Larger weight magnitudes (from weaker regularization / higher `C`) amplify logit gaps and push softmax confidence toward `1.0` for the top class.
- **Option D (Incorrect):** *Adding* a constant shifts softmax invariance, whereas *multiplying* logits by `2` sharpens the distribution.

</details>

---

### 32. Question

From Pre-Read Section D, a `48`-row test set yields:

```rust
Threshold 0.3: positives=29/48, accuracy=0.8125
Threshold 0.5: positives=18/48, accuracy=0.8333
Threshold 0.7: positives=6/48,  accuracy=0.7083
```

How many test observations were classified accurately at thresholds `0.3`, `0.5`, and `0.7`, respectively?

- [ ] **A.** `39`, `40`, and `34`
- [ ] **B.** `29`, `18`, and `6`
- [ ] **C.** `9`, `8`, and `14`
- [ ] **D.** `38`, `42`, and `32`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `0.8125 × 48 = 39`, `0.833333... × 48 = 40`, and `0.708333... × 48 = 34`.
- **Option B (Incorrect):** `29, 18, 6` are the counts of *predicted positives*, not total correct predictions.
- **Option C (Incorrect):** `9, 8, 14` (`48 - 39`, `48 - 40`, `48 - 34`) are the counts of *errors*, not correct predictions.
- **Option D (Incorrect):** Those integers do not match `accuracy × 48`.

</details>

---

### 33. Question

Inside a `Pipeline([('scaler', StandardScaler()), ('clf', LogisticRegression())])` trained on loan data, `scaler` learned `mean = 650` and `std = 80` for `credit_score`.

If an applicant's standardized `credit_score` equals `-1.5`, what was their raw unscaled `credit_score`?

- [ ] **A.** `530`
- [ ] **B.** `770`
- [ ] **C.** `570`
- [ ] **D.** `648.5`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `x_scaled = (x - mean) / std ⇒ x = mean + x_scaled × std = 650 + (-1.5 × 80) = 650 - 120 = 530`.
- **Option B (Incorrect):** `770 = 650 + 1.5 × 80` uses `+1.5` instead of `-1.5`.
- **Option C (Incorrect):** `570 = 650 - 80` corresponds to `x_scaled = -1.0`.
- **Option D (Incorrect):** `648.5` subtracts `1.5` directly without multiplying by `std = 80`.

</details>

---

### 34. Question

On an imbalanced fraud test set of `1,000` transactions (`950` legitimate `0`, `50` fraud `1`), a Logistic Regression classifier predicts `0` for `945` legitimate cases and `30` fraud cases, and predicts `1` for `5` legitimate cases and `20` fraud cases.

How does this model's accuracy compare to a trivial baseline that predicts `0` for every single transaction?

- [ ] **A.** Logistic Regression achieves `0.965` (`96.5%`) accuracy versus `0.950` (`95.0%`) for the all-zero baseline — only a `+1.5%` accuracy gain despite catching `20` fraud cases (`40%` of frauds vs `0%`).
- [ ] **B.** Logistic Regression achieves `0.400` (`40.0%`) accuracy versus `0.950` for the all-zero baseline.
- [ ] **C.** Logistic Regression achieves `0.950` accuracy, identical to the all-zero baseline.
- [ ] **D.** The all-zero baseline achieves `0.500` accuracy.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Logistic Regression correct predictions = `945` (true negatives) + `20` (true positives) = `965 / 1000 = 0.965`. All-zero baseline gets `950 / 1000 = 0.950`. This quantifies why accuracy alone obscures minority-class performance.
- **Option B (Incorrect):** `0.400` (`20 / 50`) is recall on the fraud class, not overall accuracy.
- **Option C (Incorrect):** `965 / 1000 = 0.965 ≠ 0.950`.
- **Option D (Incorrect):** Predicting all `0`s gets `950 / 1000 = 0.950`.

</details>

---

### 35. Question

A visitor conversion model has weights `w_time = 0.2`, `w_pages = 0.5`, and intercept `b = -3.0`. Compare Visitor A (`time = 10`, `pages = 5`) and Visitor B (`time = 14`, `pages = 3`).

(Reference: `σ(1.5) ≈ 0.8176`, `σ(1.3) ≈ 0.7858`)

Which visitor has the higher conversion probability, and by how much in probability?

- [ ] **A.** Visitor A (`0.8176`) exceeds Visitor B (`0.7858`) by `+0.0318` (`3.18` percentage points).
- [ ] **B.** Visitor B (`0.8176`) exceeds Visitor A (`0.7858`) by `+0.0318`.
- [ ] **C.** Both visitors have identical probability `0.8176` because `10 + 5 = 14 + 3` approximately.
- [ ] **D.** Visitor A (`0.8176`) exceeds Visitor B (`0.5000`) by `+0.3176`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Visitor A: `z_A = 0.2(10) + 0.5(5) - 3.0 = 2.0 + 2.5 - 3.0 = 1.5 ⇒ σ(1.5) ≈ 0.8176`. Visitor B: `z_B = 0.2(14) + 0.5(3) - 3.0 = 2.8 + 1.5 - 3.0 = 1.3 ⇒ σ(1.3) ≈ 0.7858`. Difference = `0.8176 - 0.7858 = +0.0318`.
- **Option B (Incorrect):** `z_A = 1.5 > z_B = 1.3`, so Visitor A is higher, not Visitor B.
- **Option C (Incorrect):** `pages` carries `2.5×` the weight of `time`, so losing `2` pages (`-1.0`) outweighs gaining `4` minutes (`+0.8`).
- **Option D (Incorrect):** Visitor B's `z = 1.3 ≠ 0`, so `p_B = 0.7858 ≠ 0.5000`.

</details>

---

### 36. Question

Trace Pre-Read Section C's visitor conversion model (`coef_ = [0.1217, 0.2820, 0.0358, 0.7543]`, `intercept_ = -4.0094`) on test row `1`:

```python
row_1 = {'time_on_site_min': 9.0, 'pages_viewed': 7.0, 'discount_pct': 40.0, 'is_returning': 0.0}
```

What is the exact manual linear score `z` and resulting `σ(z)` (rounded to 4 decimal places)?

- [ ] **A.** `z = 0.4919` and `σ(z) = 0.6206`
- [ ] **B.** `z = 0.8508` and `σ(z) = 0.7007`
- [ ] **C.** `z = 1.2462` and `σ(z) = 0.7766`
- [ ] **D.** `z = -0.4919` and `σ(z) = 0.3794`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `z = (0.1217 × 9.0) + (0.2820 × 7.0) + (0.0358 × 40.0) + (0.7543 × 0.0) - 4.0094 = 1.0953 + 1.9740 + 1.4320 + 0 - 4.0094 = 0.4919`. Then `σ(0.4919) = 1 / (1 + e⁻⁰·⁴⁹¹⁹) ≈ 0.6206` (matching `0.6207` using full unrounded `coef_` in Pre-Read).
- **Option B (Incorrect):** `0.8508 / 0.7007` are the values for row `0`, not row `1`.
- **Option C (Incorrect):** `1.2462` erroneously includes `+0.7543 × 1.0` even though `is_returning` is `0.0`.
- **Option D (Incorrect):** The sign of `z` is `+0.4919`, not negative.

</details>

---

### 37. Question

Trace Pre-Read Section C's visitor conversion model (`coef_ = [0.1217, 0.2820, 0.0358, 0.7543]`, `intercept_ = -4.0094`) on test row `3`:

```python
row_3 = {'time_on_site_min': 8.6, 'pages_viewed': 6.0, 'discount_pct': 30.0, 'is_returning': 1.0}
```

What is `z` and `σ(z)` for this visitor, and how does `predict()` classify them at thresholds `0.5` and `0.7`?

- [ ] **A.** `z = 0.5575`, `σ(z) = 0.6359`; predicted `1` at threshold `0.5`, flipping to `0` at threshold `0.7`.
- [ ] **B.** `z = -0.1968`, `σ(z) = 0.4510`; predicted `0` at both `0.5` and `0.7`.
- [ ] **C.** `z = 0.5575`, `σ(z) = 0.6359`; predicted `1` at both `0.5` and `0.7`.
- [ ] **D.** `z = 1.5575`, `σ(z) = 0.8260`; predicted `1` at both `0.5` and `0.7`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `z = (0.1217 × 8.6) + (0.2820 × 6.0) + (0.0358 × 30.0) + (0.7543 × 1.0) - 4.0094 = 1.04662 + 1.69200 + 1.07400 + 0.75430 - 4.00940 = 0.55752`. `σ(0.55752) ≈ 0.6359` (matching `0.636` in Pre-Read). Because `0.5 ≤ 0.6359 < 0.7`, the prediction is `1` at `0.5` and flips to `0` at `0.7`.
- **Option B (Incorrect):** `-0.1968` drops the `is_returning = 1.0` term (`+0.7543`).
- **Option C (Incorrect):** `0.6359 < 0.7`, so at threshold `0.7` the label becomes `0`, not `1`.
- **Option D (Incorrect):** `z` is `0.5575`, not `1.5575`.

</details>

---

### 38. Question

Trace `Logistic_Regression.ipynb` cell 27–30 on test row `5` (original index `6`: `age=33, income_k=45, credit_score=630, loan_amount_k=190`):

```python
# Notebook learned parameters:
# coef_     = [0.01027083, 0.20284812, -0.08922199, 0.20916231]
# intercept = -0.00242152
```

Which statements accurately trace row `5` in `Logistic_Regression.ipynb`?

- [ ] **A.** `z = 33(0.01027083) + 45(0.20284812) - 630(0.08922199) + 190(0.20916231) - 0.00242152 ≈ -7.0043`.
- [ ] **B.** `P(approved = 1) = σ(-7.0043) ≈ 9.0712e-04` (`0.000907`), matching `probabilities[5][1]` in cell 30.
- [ ] **C.** `P(rejected = 0) ≈ 0.999093` (`9.99092881e-01`), and `model.predict(X_test)[5]` is `0`.
- [ ] **D.** The `LinearRegression` model in cell 17 predicted `0.05926427` on this exact same row, whereas `LogisticRegression` outputs `0.000907`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** `0.3389 + 9.1282 - 56.2099 + 39.7408 - 0.0024 = -7.0043`.
- **Option B (Correct):** `σ(-7.0043) = 1 / (1 + e^(7.0043)) ≈ 0.00090712 = 9.0712e-04`, matching cell 30 exactly.
- **Option C (Correct):** `1 - 0.00090712 = 0.99909288`, and since `< 0.5`, predicted class is `0`.
- **Option D (Correct):** Cell 17's 6th element (`index 5`) is `0.05926427` while cell 30's `P(1)` is `9.07118638e-04`.

</details>

---

### 39. Question

Inspect cell 30 of `Logistic_Regression.ipynb`:

```python
probabilities = model.predict_proba(X_test)
```

```rust
array([[9.98191649e-01, 1.80835093e-03],
       [1.23589294e-09, 9.99999999e-01],
       [9.99895542e-01, 1.04458157e-04],
       [6.30362429e-12, 1.00000000e+00],
       [8.82645068e-11, 1.00000000e+00],
       [9.99092881e-01, 9.07118638e-04]])
```

Using the relationship `z = ln(P(1) / P(0))`, what is the approximate linear score `z` for row `1` (`probabilities[1]`)?

- [ ] **A.** `+20.51`
- [ ] **B.** `-20.51`
- [ ] **C.** `+1.24`
- [ ] **D.** `+9.99`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** For row `1`, `P(0) = 1.23589294e-09` and `P(1) ≈ 1.0`. Thus `z = ln(P(1)/P(0)) ≈ ln(1 / 1.23589e-09) = -ln(1.23589e-09) ≈ +20.5115`.
- **Option B (Incorrect):** Because `P(1) ≈ 1` (close to `1`), `z` must be large and *positive*, not negative.
- **Option C (Incorrect):** `σ(1.24) ≈ 0.7756`, nowhere near `0.999999999`.
- **Option D (Incorrect):** `σ(9.99) ≈ 0.999954`, meaning `P(0)` would be `~4.6e-05` rather than `1.2e-09`.

</details>

---

### 40. Question

In `Logistic_Regression.ipynb`, `X` has `4` columns (`age`, `income_k`, `credit_score`, `loan_amount_k`) and `30` rows (`24` train, `6` test). When you wrap `StandardScaler()` and `LogisticRegression()` in a `Pipeline` and fit on `(X_train, y_train)`, the fitted pipeline produces:

```rust
scaler.mean_  = [37.08, 65.71, 687.83, 225.62]
scaler.scale_ = [11.12, 37.54,  89.86,  92.30]
clf.coef_[0]  = [0.7140, 0.9954, 1.0984, 0.8027]
clf.intercept_= [-0.2321]
```

Why did `credit_score`'s coefficient change from `-0.0892` (unscaled) to `+1.0984` (scaled) while test accuracy remained `1.0`?

- [ ] **A.** Standardizing puts all `4` features onto comparable standard-deviation units so L2 regularization (`C=1.0`) no longer distorts the weights across vastly different raw scales (`credit_score ~ 688` vs `age ~ 37`), revealing `credit_score`'s true strong positive relationship with approval.
- [ ] **B.** `StandardScaler` multiplies `credit_score` by `-1` before fitting `LogisticRegression`.
- [ ] **C.** `Pipeline` automatically switches `y_train` from `[0, 1]` to `[-1, +1]`.
- [ ] **D.** `StandardScaler` deletes `age` and replaces it with `credit_score`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** On unscaled data (`credit_score` ranging `575–820`), strong collinearity + scale disparity + L2 penalty caused an unintuitive negative weight (`-0.0892`). Scaling all predictors to `μ=0, σ=1` resolves scale distortion and lets L2 regularization assign intuitive positive weights (`+1.0984`, largest standardized weight!) while preserving `1.0` test accuracy.
- **Option B (Incorrect):** `StandardScaler` computes `(x - μ) / σ` with positive `σ`, never negating features.
- **Option C (Incorrect):** `Pipeline` leaves `y_train` untouched.
- **Option D (Incorrect):** All 4 features remain (`age` has weight `+0.7140`).

</details>

---

### 41. Question

Using the `Pipeline` parameters from Question 40 (`mean_ = [37.08, 65.71, 687.83, 225.62]`, `scale_ = [11.12, 37.54, 89.86, 92.30]`, `coef_ = [0.7140, 0.9954, 1.0984, 0.8027]`, `intercept_ = -0.2321`), trace a hypothetical applicant whose feature values match the exact training means:

```python
x_mean = [[37.08, 65.71, 687.83, 225.62]]
```

What does `pipe.predict_proba(x_mean)` output (rounded to 4 decimal places)?

- [ ] **A.** `[[0.5578, 0.4422]]`
- [ ] **B.** `[[0.5000, 0.5000]]`
- [ ] **C.** `[[0.4422, 0.5578]]`
- [ ] **D.** `[[0.9982, 0.0018]]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Because `x_mean` equals `scaler.mean_`, all standardized features become `[0, 0, 0, 0]`. Thus `z = clf.coef_ @ [0,0,0,0] + intercept_ = -0.2321`. Then `P(1) = σ(-0.2321) = 1 / (1 + e^(0.2321)) ≈ 0.4422`, and `P(0) = 1 - 0.4422 = 0.5578`!
- **Option B (Incorrect):** `[[0.5, 0.5]]` occurs only when `intercept_ == 0.0`, whereas here `intercept_ = -0.2321` (reflecting `13` class-`0` vs `11` class-`1` in `y_train`).
- **Option C (Incorrect):** This swaps `P(0)` and `P(1)`.
- **Option D (Incorrect):** `0.0018` is the unscaled model's `P(1)` on `X_test.iloc[0]`, not on `x_mean`.

</details>

---

### 42. Question

Trace this preprocessing + modeling code on a 500-row dataset (`3` numeric columns, `1` nominal column `employment_type` with `4` categories, `1` target `approved` with `2` classes):

```python
X_raw = df.drop(columns=['applicant_id', 'approved'])
X_enc = pd.get_dummies(X_raw, columns=['employment_type'], drop_first=False)
X_train, X_test, y_train, y_test = train_test_split(
    X_enc, df['approved'], test_size=0.2, random_state=42, stratify=df['approved']
)
model = LogisticRegression(max_iter=1000).fit(X_train, y_train)
probs = model.predict_proba(X_test)
```

Which statements about array shapes after running this code are correct?

- [ ] **A.** `X_enc.shape` is `(500, 7)`.
- [ ] **B.** `X_train.shape` is `(400, 7)` and `X_test.shape` is `(100, 7)`.
- [ ] **C.** `model.coef_.shape` is `(1, 7)` and `model.intercept_.shape` is `(1,)`.
- [ ] **D.** `probs.shape` is `(100, 2)`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** `3` numeric columns + `4` one-hot columns (`drop_first=False`) = `7` columns across `500` rows -> `(500, 7)`.
- **Option B (Correct):** `80/20` split of `500` rows gives `400` train rows and `100` test rows, both with `7` features.
- **Option C (Correct):** Binary `LogisticRegression` stores `coef_` as `(1, n_features) = (1, 7)` and `intercept_` as `(1,)`.
- **Option D (Correct):** `predict_proba(X_test)` outputs `(n_test_rows, n_classes) = (100, 2)`.

</details>

---

### 43. Question

Now modify the target in Question 42 to a `3`-class column `loan_tier` (`['basic', 'gold', 'platinum']`), keeping `X_enc` (`7` features) and `test_size=0.2` on `500` rows.

What are the new shapes of `model.coef_`, `model.intercept_`, and `probs = model.predict_proba(X_test)`?

- [ ] **A.** `coef_: (3, 7)`, `intercept_: (3,)`, `probs: (100, 3)`
- [ ] **B.** `coef_: (1, 7)`, `intercept_: (1,)`, `probs: (100, 3)`
- [ ] **C.** `coef_: (3, 7)`, `intercept_: (1,)`, `probs: (100, 2)`
- [ ] **D.** `coef_: (7, 3)`, `intercept_: (3,)`, `probs: (100, 3)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** For `K = 3` classes, `coef_` becomes `(3, 7)`, `intercept_` becomes `(3,)`, and `predict_proba` returns `(100, 3)`.
- **Option B (Incorrect):** `(1, 7)` and `(1,)` occur only for binary (`K = 2`) targets.
- **Option C (Incorrect):** Each class has its own intercept (`(3,)`), and `probs` has `3` columns.
- **Option D (Incorrect):** `coef_` shape is `(n_classes, n_features) = (3, 7)`, not `(7, 3)`.

</details>

---

### 44. Question

Trace the following NumPy and pandas execution snippet:

```python
import numpy as np

probs = np.array([
    [0.82, 0.18],
    [0.45, 0.55],
    [0.30, 0.70],
    [0.65, 0.35],
    [0.10, 0.90]
])
y_true = np.array([0, 0, 1, 1, 1])

p_default = (probs[:, 1] >= 0.5).astype(int)
p_low     = (probs[:, 1] >= 0.3).astype(int)
print(p_default.sum(), (p_default == y_true).mean(), p_low.sum(), (p_low == y_true).mean())
```

What does `print(...)` output?

- [ ] **A.** `3 0.6 4 0.8`
- [ ] **B.** `3 0.8 4 1.0`
- [ ] **C.** `2 0.6 1 0.8`
- [ ] **D.** `3 1.0 4 0.8`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `probs[:, 1] = [0.18, 0.55, 0.70, 0.35, 0.90]`. At threshold `0.5`, `p_default = [0, 1, 1, 0, 1]`, `.sum() = 3`, matching `y_true = [0, 0, 1, 1, 1]` on `3` of `5` rows (`0.6`). At threshold `0.3`, `p_low = [0, 1, 1, 1, 1]`, `.sum() = 4`, matching `y_true` on `4` of `5` rows (`0.8`).
- **Option B (Incorrect):** `0.8` and `1.0` overestimate accuracy by 1 row each (index `1` is a false positive `[0.55 >= 0.5]` vs `y_true[1] = 0`).
- **Option C (Incorrect):** `2` and `1` count class-`0` predictions rather than `.sum()` of `1`s (`3` and `4`).
- **Option D (Incorrect):** Accuracy at `0.5` is `0.6`, not `1.0`.

</details>

---

### 45. Question

Trace a `Pipeline([('scaler', StandardScaler()), ('clf', LogisticRegression())])` on a single test sample `x = [40, 80]`:

```python
# Fitted attributes inside the pipeline:
# pipe.named_steps['scaler'].mean_  = np.array([30.0, 50.0])
# pipe.named_steps['scaler'].scale_ = np.array([5.0, 15.0])
# pipe.named_steps['clf'].coef_     = np.array([[1.2, 0.6]])
# pipe.named_steps['clf'].intercept_= np.array([-1.8])
```

(Reference: `σ(1.8) ≈ 0.8581`)

What are the standardized feature vector `x_scaled`, linear score `z`, and `pipe.predict_proba([[40, 80]])[0][1]`?

- [ ] **A.** `x_scaled = [2.0, 2.0]`, `z = 1.8`, and `P(1) = 0.8581`
- [ ] **B.** `x_scaled = [2.0, 2.0]`, `z = 3.6`, and `P(1) = 0.9734`
- [ ] **C.** `x_scaled = [10.0, 30.0]`, `z = 28.2`, and `P(1) ≈ 1.0000`
- [ ] **D.** `x_scaled = [2.0, 2.0]`, `z = -1.8`, and `P(1) = 0.1419`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `x_scaled = [(40 - 30) / 5, (80 - 50) / 15] = [2.0, 2.0]`. Then `z = (1.2 × 2.0) + (0.6 × 2.0) - 1.8 = 2.4 + 1.2 - 1.8 = 1.8`. Finally `σ(1.8) = 1 / (1 + e⁻¹·⁸) ≈ 0.8581`.
- **Option B (Incorrect):** `3.6` forgets to add `intercept_ = -1.8`.
- **Option C (Incorrect):** `[10.0, 30.0]` subtracts `mean_` without dividing by `scale_`.
- **Option D (Incorrect):** `-1.8` ignores `clf.coef_ @ x_scaled = +3.6`.

</details>

---

### 46. Question

In a 3-class Logistic Regression model (`classes_ = ['budget', 'mid', 'premium']`), `probs_multi[2]` is partially masked:

```rust
[0.18, ?, 0.57]
```

What is the exact missing probability `P('mid')` for this observation? (Enter a number rounded to 2 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `0.25`

#### Explanations:
1. Across all 3 mutually exclusive classes, `P('budget') + P('mid') + P('premium') = 1.0`.
2. Solve for `P('mid')`:
   `P('mid') = 1.0 - (0.18 + 0.57) = 1.0 - 0.75 = 0.25`.

</details>

---

### 47. Question

A dataset contains:
- `3` numeric columns (`age`, `income_k`, `loan_amount_k`)
- `1` nominal categorical column (`employment_type` with `5` unique values), one-hot encoded with `pd.get_dummies(..., drop_first=True)`
- `1` ordinal column (`credit_tier` mapped to `0, 1, 2`)
- `1` target column (`risk_grade` with `4` unique classes)

You fit `model = LogisticRegression(max_iter=1000).fit(X_train, y_train)`.

How many total scalar parameters (`coef_` entries + `intercept_` entries) does `model` learn?

- [ ] **A.** `36` (`coef_` shape `(4, 8)` = `32` weights + `intercept_` shape `(4,)` = `4` intercepts)
- [ ] **B.** `40` (`coef_` shape `(4, 9)` = `36` weights + `4` intercepts)
- [ ] **C.** `9` (`8` weights + `1` intercept)
- [ ] **D.** `32`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Feature count = `3` numeric + `(5 - 1)` one-hot (`drop_first=True`) + `1` ordinal = `8` features. With `K = 4` target classes, `coef_` has shape `(4, 8)` (`32` weights) and `intercept_` has shape `(4,)` (`4` intercepts), totaling `36` parameters.
- **Option B (Incorrect):** `40` assumes `9` features (`drop_first=False` for `employment_type`).
- **Option C (Incorrect):** `9` is for binary classification (`2` classes -> `(1, 8)` + `(1,)`), not `4` classes.
- **Option D (Incorrect):** `32` omits the `4` class intercepts.

</details>

---

### 48. Question

In `Logistic_Regression.ipynb` cells 17–19, `LinearRegression` produces test predictions and `y_test` is `[0, 1, 0, 1, 1, 0]`:

```rust
lr_preds = [-0.03454129,  1.00285442, -0.10020387,  1.14504082,  1.07394762,  0.05926427]
y_test   = [ 0,           1,           0,           1,           1,           0         ]
```

What is the Mean Absolute Error (MAE) `(1/6) ∑ |lr_preds[i] - y_test[i]|` of `LinearRegression` on these 6 test rows (rounded to 4 decimal places)?

- [ ] **A.** `0.0693`
- [ ] **B.** `0.4159`
- [ ] **C.** `0.0442`
- [ ] **D.** `0.1450`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Absolute errors `|lr_preds - y_test|` are: `0.03454129 + 0.00285442 + 0.10020387 + 0.14504082 + 0.07394762 + 0.05926427 = 0.41585229`. Dividing by `6` gives `0.41585229 / 6 ≈ 0.069309 ≈ 0.0693`.
- **Option B (Incorrect):** `0.4159` is the *sum* of absolute errors before dividing by `6`.
- **Option C (Incorrect):** `0.0442` divides signed residuals without taking absolute values (`(0.26536)/6`).
- **Option D (Incorrect):** `0.1450` is the single largest absolute error (max error on row `3`), not the mean.

</details>

---

### 49. Question

In `Logistic_Regression.ipynb` cell 30, `model.predict_proba(X_test)[:, 1]` outputs:

```rust
p = [1.80835093e-03, 9.99999999e-01, 1.04458157e-04, 1.00000000e+00, 1.00000000e+00, 9.07118638e-04]
y = [0,              1,              0,              1,              1,              0             ]
```

(Reference: for tiny `x`, `-ln(1 - x) ≈ x`, and `-ln(0.999999999) ≈ 1e-09`)

What is the approximate mean binary cross-entropy (`log_loss`) across these 6 test rows?

- [ ] **A.** `0.000470` (near `0`, reflecting highly confident correct probabilities)
- [ ] **B.** `0.002820`
- [ ] **C.** `0.693147`
- [ ] **D.** `1.000000`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Individual losses are: `0.001810` (row 0), `~1e-09` (row 1), `0.000104` (row 2), `~0` (row 3), `~0` (row 4), `0.000908` (row 5). Sum ≈ `0.002822`. Dividing by `6` gives `0.002822 / 6 ≈ 0.000470`.
- **Option B (Incorrect):** `0.002820` is the *sum* of all `6` losses before dividing by `6`.
- **Option C (Incorrect):** `0.693147 = ln(2)` is the log-loss of an uninformative `p = 0.5` guess, not this well-separated model.
- **Option D (Incorrect):** `1.0000` is the test *accuracy* (`model.score`), not the log-loss.

</details>

---

### 50. Question

Trace the threshold-sweep loop from Pre-Read Section D on an 8-row test set:

```python
probs_1 = np.array([0.12, 0.28, 0.31, 0.49, 0.50, 0.63, 0.72, 0.88])
y_test  = np.array([0,    0,    1,    0,    1,    1,    0,    1   ])

for thresh in [0.3, 0.5, 0.7]:
    preds = (probs_1 >= thresh).astype(int)
    print(thresh, preds.sum(), (preds == y_test).mean())
```

Which statements accurately match the printed lines?

- [ ] **A.** At `thresh = 0.3`, predicted positives = `6` and accuracy = `0.75`.
- [ ] **B.** At `thresh = 0.5`, predicted positives = `4` (note `0.50 >= 0.5` is `True`) and accuracy = `0.75`.
- [ ] **C.** At `thresh = 0.7`, predicted positives = `2` and accuracy = `0.50`.
- [ ] **D.** Accuracy stays constant at `0.75` across all three thresholds `[0.3, 0.5, 0.7]`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `>= 0.3` flags `[0.31, 0.49, 0.50, 0.63, 0.72, 0.88]` -> `6` positives (`[0,0,1,1,1,1,1,1]`); `2` FP (`0.49`, `0.72`), `0` FN -> `6/8 = 0.75`.
- **Option B (Correct):** `>= 0.5` flags `[0.50, 0.63, 0.72, 0.88]` -> `4` positives (`[0,0,0,0,1,1,1,1]`); `1` FN (`0.31`), `1` FP (`0.72`) -> `6/8 = 0.75`.
- **Option C (Correct):** `>= 0.7` flags `[0.72, 0.88]` -> `2` positives (`[0,0,0,0,0,0,1,1]`); `3` FN (`0.31`, `0.50`, `0.63`), `1` FP (`0.72`) -> `4/8 = 0.50`.
- **Option D (Incorrect):** Accuracy drops to `0.50` at `thresh = 0.7`.

</details>
