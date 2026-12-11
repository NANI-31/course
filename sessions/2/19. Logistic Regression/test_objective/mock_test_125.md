# Logistic Regression — Comprehensive Mock Test (125 Questions)

### 1. Question

A retail analytics team is comparing two modeling tasks on customer data: predicting whether a shopper will buy a product (`converted`: `0` or `1`) versus predicting the total rupee amount the shopper will spend (`order_value`).

Which statement accurately distinguishes these two tasks and the role of Logistic Regression?

- [ ] **A.** Because Logistic Regression contains the word "regression", it is used for `order_value`, while Linear Regression is used for `converted`.
- [ ] **B.** Predicting `converted` is a classification problem with discrete classes, and Logistic Regression fits it by passing a linear score through the sigmoid function to output a probability.
- [ ] **C.** Both tasks are regression problems because `0` and `1` are integers on the real number line.
- [ ] **D.** Logistic Regression directly outputs discrete class labels (`0` or `1`) without computing any intermediate numeric score or probability.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Despite having "regression" in its name, Logistic Regression is a classification algorithm for discrete targets like `converted`, whereas Linear Regression predicts continuous numeric quantities like `order_value`.
- **Option B (Correct):** Classification targets discrete outcomes (`0` or `1`). Logistic Regression reuses the linear weighted sum `z = wx + b` and squashes it through the sigmoid function so the output behaves as a valid probability.
- **Option C (Incorrect):** Representing classes with `0` and `1` does not make a categorical outcome continuous; `converted` has only two discrete buckets rather than a continuous range.
- **Option D (Incorrect):** Logistic Regression fundamentally predicts a probability first; discrete class labels only appear after comparing that probability against a decision threshold.

</details>

---

### 2. Question

A junior data scientist fits an ordinary `LinearRegression()` model to a binary loan-approval dataset (`approved` encoded as `0` or `1`) and observes test predictions of `-1.145`, `1.003`, and `1.145`.

Which statements explain why plain Linear Regression breaks down here and how Logistic Regression resolves the issue?

- [ ] **A.** The linear equation `y = mx + c` is unbounded from `-∞` to `+∞`, producing meaningless values below `0` or above `1` when interpreted as probabilities.
- [ ] **B.** Passing the linear score `z` into the sigmoid function `σ(z) = 1 / (1 + e⁻ᶻ)` squashes every output strictly into the range `(0, 1)`.
- [ ] **C.** Logistic Regression eliminates the linear equation completely and replaces it with a step function that is non-differentiable everywhere.
- [ ] **D.** Plain Linear Regression cannot accept numeric features such as `income` or `credit_score` when the target column contains `0` and `1`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** A straight line `y = mx + c` extends indefinitely in both directions, so predictions like `-1.145` ("-114.5% approved") or `1.145` ("114.5% approved") are invalid as probabilities.
- **Option B (Correct):** The sigmoid function takes the unbounded linear combination `z` and maps it into `(0, 1)`, yielding a valid probability of belonging to class `1`.
- **Option C (Incorrect):** Logistic Regression keeps the weighted sum `z = w₁x₁ + ... + wₙxₙ + b` underneath and wraps it in a smooth, S-shaped sigmoid curve rather than an un-differentiable step function.
- **Option D (Incorrect):** Linear Regression happily accepts numeric features with a `0`/`1` target — that is precisely why it ran and produced `-1.145` and `1.145` — the flaw is in its unbounded output range.

</details>

---

### 3. Question

Consider the sigmoid function used in binary Logistic Regression:

```rust
σ(z) = 1 / (1 + e⁻ᶻ)
```

Which statement correctly describes the behavior of `σ(z)` across the domain of real numbers `z`?

- [ ] **A.** As `z → -∞`, `σ(z) → 1`; as `z → +∞`, `σ(z) → 0`.
- [ ] **B.** At `z = 0`, `σ(z) = 0`, representing complete rejection of class `1`.
- [ ] **C.** As `z → -∞`, `σ(z) → 0`; at `z = 0`, `σ(z) = 0.5`; and as `z → +∞`, `σ(z) → 1`.
- [ ] **D.** For any negative `z`, `σ(z)` is negative, and for any positive `z`, `σ(z)` exceeds `1`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** This reverses the limits. Since `e⁻ᶻ` grows huge when `z` is very negative and shrinks toward `0` when `z` is very positive, `σ(z)` increases monotonically from `0` to `1`.
- **Option B (Incorrect):** At `z = 0`, `e⁰ = 1`, so `σ(0) = 1 / (1 + 1) = 0.5`, representing complete uncertainty (equal probability for class `0` and class `1`).
- **Option C (Correct):** Large negative `z` makes `1 + e⁻ᶻ → +∞` so `σ(z) → 0`; `z = 0` yields `0.5`; and large positive `z` makes `e⁻ᶻ → 0` so `σ(z) → 1`.
- **Option D (Incorrect):** Because `e⁻ᶻ > 0` for all real `z`, the denominator `1 + e⁻ᶻ` is always strictly greater than `1`, guaranteeing `0 < σ(z) < 1` everywhere.

</details>

---

### 4. Question

A colleague says: *"Logistic Regression is basically a neural-free black box that skips straight to predicting whether a visitor is class 0 or class 1."*

Which statements accurately correct this mental model?

- [ ] **A.** Logistic Regression first computes a weighted sum `z = w₁x₁ + ... + wₙxₙ + b`, identical in structure to Linear Regression's linear combination.
- [ ] **B.** Its true core output is a continuous probability `P(y = 1 | x)` obtained via `predict_proba()`, not the final binary label.
- [ ] **C.** The discrete label `0` or `1` only appears when a decision threshold (by default `0.5`) is applied to the predicted probability.
- [ ] **D.** The `predict()` method computes a completely different mathematical formula from `predict_proba()` and ignores `w` and `b`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** The linear core `z = w·x + b` is the exact same weighted-sum idea used in Linear Regression, just wrapped in the sigmoid squashing step.
- **Option B (Correct):** Calling `predict_proba()` exposes the model's real output — class probabilities between `0` and `1` — which carry much richer confidence information than binary labels alone.
- **Option C (Correct):** Thresholding converts the continuous probability into a discrete `0`/`1` decision; changing the threshold shifts decisions without retraining weights.
- **Option D (Incorrect):** `predict()` simply applies the `0.5` cutoff to the same underlying `z = w·x + b` / `predict_proba()` values; it does not use separate weights.

</details>

---

### 5. Question

In a binary classification dataset with two features `x₁` and `x₂`, a fitted Logistic Regression model has weights `w₁`, `w₂` and intercept `b`.

What defines the decision boundary of this binary classifier at the default `0.5` probability threshold?

- [ ] **A.** The set of points where `σ(z) = 0`, which forms a parabola in `(x₁, x₂)` space.
- [ ] **B.** The set of points where `w₁x₁ + w₂x₂ + b = 0`, corresponding to `σ(z) = 0.5`, which is a straight line separating the two class regions.
- [ ] **C.** The set of points where `w₁x₁ + w₂x₂ + b = 0.5`, which shifts dynamically with every test sample.
- [ ] **D.** An S-shaped boundary curve in `(x₁, x₂)` feature space because sigmoid is non-linear.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `σ(z)` never equals `0` for finite `z`, and `0` is not the decision cutoff.
- **Option B (Correct):** At the default `0.5` threshold, `σ(z) = 0.5` occurs precisely when `z = 0`, i.e., `w₁x₁ + w₂x₂ + b = 0`, which is a linear hyperplane (straight line in 2D) separating regions predicted as class `0` (`z ≤ 0`) and class `1` (`z > 0`).
- **Option C (Incorrect):** Setting `z = 0.5` corresponds to `σ(0.5) ≈ 0.6225`, not the `0.5` probability threshold (`z = 0`).
- **Option D (Incorrect):** The *probability curve* as a function of `z` (or a single feature) is S-shaped, whereas the *decision boundary* separating classes in feature space `(x₁, x₂)` is linear (`w₁x₁ + w₂x₂ + b = 0`).

</details>

---

### 6. Question

An ML student inspects the optimization step inside `LogisticRegression().fit(X_train, y_train)` and wonders why scikit-learn does not simply minimize Ordinary Least Squares (sum of squared errors on `0`/`1` targets) using the sigmoid output.

Which statement best describes how Logistic Regression fits its parameters `w` and `b`?

- [ ] **A.** It minimizes R² using `LinearRegression` first and then applies sigmoid post-hoc without changing `w` or `b`.
- [ ] **B.** It estimates `w` and `b` via Maximum Likelihood Estimation (minimizing log-loss / binary cross-entropy) rather than minimizing squared error.
- [ ] **C.** It randomly samples coefficients until `model.score(X_train, y_train)` reaches `1.0`.
- [ ] **D.** It sets every coefficient equal to the Pearson correlation between each feature and `y`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Sigmoid is baked into the training objective itself; fitting OLS first and applying sigmoid afterward would not find optimal classification weights.
- **Option B (Correct):** As noted in the session notes, Linear Regression minimizes squared error, whereas Logistic Regression fits its coefficients using Maximum Likelihood Estimation (maximizing log-likelihood, equivalently minimizing binary cross-entropy / log-loss).
- **Option C (Incorrect):** `LogisticRegression.fit()` uses deterministic convex numerical optimization (such as L-BFGS), not random search, and real datasets rarely achieve `1.0` accuracy.
- **Option D (Incorrect):** Univariate Pearson correlation ignores feature interactions and scaling and does not maximize likelihood.

</details>

---

### 7. Question

A marketing team trains a binary `LogisticRegression` model to predict `converted` (`1` = bought, `0` = did not buy) and observes the following learned parameters:

```rust
time_on_site_min :  0.1217
pages_viewed     :  0.2820
discount_pct     :  0.0358
is_returning     :  0.7543
intercept        : -4.0094
```

Which conclusions are supported by inspecting these coefficients directly?

- [ ] **A.** Every listed feature has a positive coefficient, meaning larger values of each feature push the linear score `z` upward and increase `P(convert)`.
- [ ] **B.** A negative intercept (`-4.0094`) means that when all features equal `0`, the baseline linear score `z` is negative, giving a low baseline conversion probability.
- [ ] **C.** Because `discount_pct` has the smallest positive coefficient (`0.0358`), increasing `discount_pct` actually decreases `P(convert)`.
- [ ] **D.** For binary indicator `is_returning`, being a returning customer (`1` vs `0`) adds `+0.7543` to `z`, pushing conversion probability up.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** All four weights are positive (`> 0`), so increasing any feature increases `z = w·x + b`, and since sigmoid is strictly increasing, `P(convert)` increases as well.
- **Option B (Correct):** When all features are `0`, `z = -4.0094`, so `σ(-4.0094) ≈ 0.0178`, indicating a low baseline probability of conversion with zero time, zero pages, zero discount, and new-visitor status.
- **Option C (Incorrect):** A small positive coefficient still increases `z` (and probability) as `discount_pct` rises; only a negative coefficient decreases `z`.
- **Option D (Correct):** Changing `is_returning` from `0` to `1` adds `0.7543 × 1 = +0.7543` to the linear score `z` (log-odds), increasing the predicted conversion probability.

</details>

---

### 8. Question

In a loan-approval notebook, a fitted `LogisticRegression` model reports a coefficient of `-0.0892` for `credit_score`.

What does a negative coefficient on `credit_score` indicate inside this fitted model?

- [ ] **A.** Higher `credit_score` pulls the linear score `z` downward, decreasing the model's predicted probability of class `1` (holding other features fixed).
- [ ] **B.** Higher `credit_score` forces `predict_proba()` to return negative probabilities.
- [ ] **C.** `credit_score` has zero effect on the decision boundary because negative weights are clipped to `0` during inference.
- [ ] **D.** The model automatically flips the target encoding so `0` becomes approved and `1` becomes rejected.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Negative coefficients pull `z = w·x + b` down as the feature grows, which pushes `σ(z)` closer to `0` (lower probability of class `1`), holding all other features constant.
- **Option B (Incorrect):** Even if `z` becomes strongly negative, `σ(z) = 1 / (1 + e⁻ᶻ)` always remains strictly positive in `(0, 1)`.
- **Option C (Incorrect):** Negative coefficients are never clipped; they actively shift the hyperplane orientation and predicted log-odds downward.
- **Option D (Incorrect):** Coefficient signs reflect relationships learned from the data (or small synthetic-data artifacts) without altering class label definitions.

</details>

---

### 9. Question

You are splitting a classification dataset of `1,000` customer records (`920` non-buyers and `80` buyers) into 80% training and 20% testing sets using `train_test_split`.

Why is `stratify=y` recommended in this classification workflow?

- [ ] **A.** It forces `train_test_split` to convert all categorical text columns into one-hot encoded columns automatically.
- [ ] **B.** It preserves the `92% : 8%` class ratio in both the training set and the test set, preventing an unlucky split from distorting evaluation.
- [ ] **C.** It oversamples the minority class (`80` buyers) to `920` rows inside the test set so both classes have equal counts.
- [ ] **D.** It guarantees that `model.score(X_test, y_test)` will equal `1.0` on any imbalanced dataset.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `stratify=y` only controls row sampling proportions by class; it performs no feature encoding.
- **Option B (Correct):** Classification datasets are often imbalanced; `stratify=y` ensures train and test splits mirror the original class distribution (`~184` non-buyers and `16` buyers in the 200-row test set).
- **Option C (Incorrect):** Stratification keeps original class *proportions* intact; it never duplicates or synthesizes rows (unlike oversampling/SMOTE).
- **Option D (Incorrect):** Stratification ensures fair evaluation splits, not perfect accuracy.

</details>

---

### 10. Question

Compare `model.score(X_test, y_test)` when `model` is a fitted `LinearRegression()` versus when `model` is a fitted `LogisticRegression()`.

Which statement accurately contrasts what `.score()` computes in the two models?

- [ ] **A.** Both models return the R² coefficient of determination because both belong to `sklearn.linear_model`.
- [ ] **B.** `LinearRegression.score()` returns R², whereas `LogisticRegression.score()` returns classification accuracy (fraction of test rows predicted correctly, from `0` to `1`).
- [ ] **C.** `LogisticRegression.score()` returns the mean predicted probability of class `1`, whereas `LinearRegression.score()` returns RMSE.
- [ ] **D.** `LogisticRegression.score()` returns the binary cross-entropy loss (`log_loss`), where lower values mean better fit.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Although both live in `sklearn.linear_model`, regression estimators score with R² while classifier estimators score with accuracy.
- **Option B (Correct):** As highlighted in the session notes, `LogisticRegression.score(X_test, y_test)` computes accuracy (`(y_pred == y_test).mean()`), whereas `LinearRegression.score()` computes R².
- **Option C (Incorrect):** Neither model's `.score()` returns mean class-1 probability or RMSE.
- **Option D (Incorrect):** `log_loss` must be imported from `sklearn.metrics`; `.score()` on `LogisticRegression` returns accuracy (`0` to `1`, higher is better).

</details>

---

### 11. Question

A credit-risk dataset contains `employment_type` with values `["Salaried", "Self-employed", "Student", "Retired"]` and `risk_tier` with values `["Low", "Medium", "High"]`.

Which encoding choices are appropriate before fitting `LogisticRegression`?

- [ ] **A.** One-hot encode `employment_type` because its categories are nominal and have no natural numeric ranking.
- [ ] **B.** Ordinal encode `risk_tier` (e.g., `Low -> 0, Medium -> 1, High -> 2`) because it has an inherent rank order.
- [ ] **C.** Ordinal encode `employment_type` as `Salaried=1, Self-employed=2, Student=3, Retired=4` because Logistic Regression assumes categories are ordered distances.
- [ ] **D.** Pass raw string columns directly into `LogisticRegression().fit()` because scikit-learn automatically one-hot encodes strings inside `.fit()`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** Nominal categories without intrinsic order (`employment_type`) should be one-hot encoded into binary indicator columns so the linear model doesn't treat `"Retired"` as numerically larger than `"Salaried"`.
- **Option B (Correct):** `risk_tier` has a natural progression (`Low < Medium < High`), making ordinal encoding appropriate.
- **Option C (Incorrect):** Assigning `1, 2, 3, 4` to unordered employment categories imposes an artificial ranking and linear spacing that can distort weights.
- **Option D (Incorrect):** Passing un-encoded string columns directly to `LogisticRegression().fit()` raises a `ValueError` (unable to convert string to float).

</details>

---

### 12. Question

A model predicts `P(fraud = 1) = 0.62` for an incoming credit card transaction and `P(convert = 1) = 0.62` for a marketing email lead.

Which statements about choosing a decision threshold are correct?

- [ ] **A.** Lowering the threshold from `0.5` to `0.3` casts a wider net, catching more true positives at the expense of more false alarms (false positives).
- [ ] **B.** Raising the threshold from `0.5` to `0.7` is appropriate when false alarms are costly (e.g., expensive outbound outreach or spamming customers).
- [ ] **C.** Changing the decision threshold always increases overall accuracy monotonically in one direction.
- [ ] **D.** If missing a true positive is far costlier than a false alarm (e.g., fraud detection or disease screening), a threshold below `0.5` is typically preferred.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** A lower cutoff flags more observations as positive, reducing missed positives (false negatives) while increasing false positives.
- **Option B (Correct):** A higher cutoff (`0.7`) makes the classifier conservative, acting only on high-confidence predictions to avoid costly false alarms.
- **Option C (Incorrect):** As demonstrated in the Pre-Read threshold sweep (`0.3 -> 0.8125`, `0.5 -> 0.8333`, `0.7 -> 0.7083`), accuracy can peak near `0.5` and drop at both extremes rather than changing monotonically.
- **Option D (Correct):** Asymmetric error costs (missing fraud vs investigating a legitimate transaction) justify lowering the threshold below `0.5`.

</details>

---

### 13. Question

An e-commerce company trains a multiclass `LogisticRegression(max_iter=1000)` model to classify customers into three spending tiers: `['budget', 'mid', 'premium']`.

Which statements correctly describe multiclass Logistic Regression in scikit-learn?

- [ ] **A.** The same `LogisticRegression` API handles 3+ classes automatically without switching to a different estimator class.
- [ ] **B.** Multiclass Logistic Regression generalizes sigmoid to **softmax** (or multiple decision boundaries) so the predicted probabilities for all 3 classes sum to `1` per row.
- [ ] **C.** `model_multi.predict_proba(X_test)` returns a 2D array with shape `(n_samples, 3)`, where columns match the order in `model_multi.classes_`.
- [ ] **D.** `predict_proba()` returns only the probability of `'premium'`, because binary sigmoid can only output a single column.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Passing a target `y` with three or more categories to `LogisticRegression.fit()` automatically enables multiclass mode with the same `fit`/`predict`/`predict_proba` API.
- **Option B (Correct):** As covered in the Notes and Pre-Read, multiclass Logistic Regression extends to multiple decision boundaries using softmax so probabilities across all classes sum to `1.0` for each observation.
- **Option C (Correct):** Each row contains one probability per class, aligned column-for-column with `model_multi.classes_`.
- **Option D (Incorrect):** Even in binary classification `predict_proba()` returns 2 columns `(n_samples, 2)`, and in 3-class problems it returns 3 columns `(n_samples, 3)`.

</details>

---

### 14. Question

While training `LogisticRegression()` on unscaled features or a multiclass dataset, scikit-learn prints a `ConvergenceWarning: lbfgs failed to converge (status=1): STOP: TOTAL NO. of ITERATIONS REACHED LIMIT.`

Which statements accurately explain this warning and how to address it?

- [ ] **A.** The solver stopped after reaching the default `max_iter=100` iterations before confirming it had converged to the optimal weights.
- [ ] **B.** Increasing `max_iter` (e.g., `LogisticRegression(max_iter=1000)`) and/or scaling numeric features with `StandardScaler` helps the optimizer converge cleanly.
- [ ] **C.** `ConvergenceWarning` is a fatal exception that prevents `.predict()` and `.score()` from running afterward.
- [ ] **D.** The warning indicates that `y` contains continuous values instead of discrete classes.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** As noted in the Pre-Read trap, `max_iter=100` can be insufficient on unscaled or multiclass problems, causing the iterative optimizer to halt early.
- **Option B (Correct):** Raising `max_iter` gives the solver more iterations, and standardizing features (`StandardScaler`) makes the loss surface much better conditioned for gradient-based/L-BFGS optimization.
- **Option C (Incorrect):** It is a warning, not an exception — the model still produces weights and allows `.predict()`, which is why students often mistakenly ignore it.
- **Option D (Incorrect):** Continuous `y` values raise a `ValueError: Unknown label type: 'continuous'`, not a `ConvergenceWarning`.

</details>

---

### 15. Question

For a single binary observation, let the model's predicted probability of class `1` be `p = σ(z)`.

Which formula gives the log-odds (logit) of class `1` in terms of `p`, and what is it equal to?

- [ ] **A.** `ln(p / (1 - p))`, which equals the linear score `z = w·x + b`.
- [ ] **B.** `p / (1 + p)`, which equals `e^z`.
- [ ] **C.** `ln(1 - p)`, which equals `-z`.
- [ ] **D.** `p · (1 - p)`, which equals the intercept `b`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Since `p = 1 / (1 + e⁻ᶻ)`, solving for `e^z` gives `p / (1 - p) = e^z`. Taking the natural logarithm yields `ln(p / (1 - p)) = z = w·x + b`, showing why Logistic Regression is linear in the log-odds!
- **Option B (Incorrect):** Odds are `p / (1 - p) = e^z`, not `p / (1 + p)`.
- **Option C (Incorrect):** `ln(1 - p)` is part of the binary cross-entropy loss for `y = 0`, not the log-odds ratio.
- **Option D (Incorrect):** `p · (1 - p)` is the derivative `σ'(z)` of the sigmoid function, not the log-odds.

</details>

---

### 16. Question

In scikit-learn's `LogisticRegression(C=1.0)`, the hyperparameter `C` controls L2 regularization strength (where `λ` is the penalty weight on squared coefficients).

Which statements correctly describe the relationship between `C`, `λ`, and model behavior?

- [ ] **A.** `C` is the inverse of regularization strength (`C = 1 / λ`).
- [ ] **B.** Decreasing `C` (e.g., from `10.0` to `0.01`) increases regularization strength, shrinking coefficients closer to `0` to prevent overfitting.
- [ ] **C.** Increasing `C` (e.g., from `1.0` to `1000.0`) enforces heavier penalties on large weights and forces more coefficients toward `0`.
- [ ] **D.** With `C = 1.0`, the linear score `z` is constrained to lie between `0` and `1` before entering the sigmoid function.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** Unlike `Ridge(alpha=...)` where larger `alpha` means stronger regularization, `LogisticRegression` uses `C = 1 / λ`, the inverse of regularization strength.
- **Option B (Correct):** Smaller `C` corresponds to larger `λ`, penalizing large weights more heavily and reducing variance/overfitting.
- **Option C (Incorrect):** Larger `C` weakens regularization (`λ → 0`), allowing coefficients to grow larger to fit training points closely (increasing overfitting risk).
- **Option D (Incorrect):** Regularization penalizes weight magnitudes; it does not bound `z` inside `[0, 1]`.

</details>

---

### 17. Question

A marketing team evaluates two potential sales leads using `model.predict_proba(X_test)[:, 1]`:
- Lead A has `P(convert) = 0.52`
- Lead B has `P(convert) = 0.96`
- Lead C has `P(convert) = 0.03`
- Lead D has `P(convert) = 0.48`

Why does `predict_proba()` provide substantially more business value here than `model.predict()` alone?

- [ ] **A.** At the default `0.5` threshold, `predict()` collapses Lead A (`0.52`) and Lead B (`0.96`) into the same label `1`, hiding the huge confidence gap between them.
- [ ] **B.** At the default `0.5` threshold, `predict()` labels Lead A (`0.52`) as `1` and Lead D (`0.48`) as `0`, even though both are nearly borderline `~50%` uncertainty.
- [ ] **C.** `predict_proba()` returns exact ground-truth labels `y_test` without requiring test features `X_test`.
- [ ] **D.** Using `predict_proba()` lets teams rank leads by confidence or apply custom thresholds without retraining the model.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Hard labels throw away probability magnitude; a `0.96` lead merits high-priority follow-up compared to a `0.52` coin-flip lead.
- **Option B (Correct):** Thresholding creates a sharp cliff at `0.5`, treating `0.52` and `0.48` as opposites despite almost identical uncertainty.
- **Option C (Incorrect):** `predict_proba(X_test)` takes features `X_test` and returns predicted probabilities, never ground-truth labels.
- **Option D (Correct):** Probabilities enable ranking/prioritization and flexible threshold tuning (`>= 0.3`, `>= 0.7`) directly at inference time.

</details>

---

### 18. Question

An analyst runs `model = LogisticRegression().fit(X_train, y_train)` on a 4-feature binary dataset and tries to inspect weights with `zip(X.columns, model.coef_)`, only to notice the loop prints only a single array instead of four `(feature, weight)` pairs.

What caused this bug?

- [ ] **A.** `LogisticRegression.coef_` has shape `(1, 4)` (a 2D array) for binary classification, so `zip` iterates over its single row instead of the 4 individual weights; `model.coef_[0]` is needed.
- [ ] **B.** `LogisticRegression` only learns a single weight across all 4 features unless `multi_class='ovr'` is specified.
- [ ] **C.** `X.columns` is a 2D array in pandas, so `zip` stops after the first row.
- [ ] **D.** `model.coef_` is empty until `model.predict(X_test)` has been called at least once.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** As warned in the Pre-Read trap, unlike `LinearRegression.coef_` (1D shape `(4,)`), `LogisticRegression.coef_` is 2D with shape `(1, n_features)` for binary problems (and `(n_classes, n_features)` for multiclass), so indexing `model.coef_[0]` is required to unpack the 4 weights.
- **Option B (Incorrect):** It learns one weight per feature (`4` weights here), stored in row `0` of the 2D `coef_` array.
- **Option C (Incorrect):** `X.columns` is a 1D pandas `Index` of length `4`.
- **Option D (Incorrect):** `coef_` is populated immediately upon `.fit()`, independent of `.predict()`.

</details>

---

### 19. Question

A student checks the first row of `model.predict_proba(X_test)` on a loan-approval dataset and sees:

```rust
[9.98191649e-01, 1.80835093e-03]
```

Which statements accurately interpret this output?

- [ ] **A.** `9.98191649e-01` is scientific notation for `0.998191649`, the predicted probability of class `0` (rejected).
- [ ] **B.** `1.80835093e-03` is scientific notation for `0.00180835093`, the predicted probability of class `1` (approved).
- [ ] **C.** Because `1.80835093e-03 > 1`, the model is predicting an out-of-bounds value above `100%`.
- [ ] **D.** The two entries sum to `1.0` (within floating-point rounding), and `model.predict()` assigns class `0`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** `e-01` means `× 10⁻¹`, so `9.98191649e-01 ≈ 0.9982`, which sits in column `0` (`P(class 0)`).
- **Option B (Correct):** `e-03` means `× 10⁻³`, so `1.80835093e-03 ≈ 0.0018`, which sits in column `1` (`P(class 1)`).
- **Option C (Incorrect):** `1.808 × 10⁻³ = 0.001808`, which is very close to `0`, not greater than `1`.
- **Option D (Correct):** `0.998191649 + 0.001808351 = 1.0`, and since `0.0018 < 0.5`, the predicted label is `0`.

</details>

---

### 20. Question

You have trained a `LogisticRegression` model on an unscaled loan dataset where `income_k` ranges from `24` to `140`, `credit_score` ranges from `575` to `820`, and `age` ranges from `22` to `60`.

Why must you be cautious when comparing raw coefficient magnitudes (`|w_income|` vs `|w_credit_score|`) to judge feature importance without prior feature scaling?

- [ ] **A.** A feature measured in larger numerical units has smaller coefficient magnitudes for the same unit effect on `z`, and vice versa; scaling features puts them on comparable standard-deviation units.
- [ ] **B.** Logistic Regression automatically normalizes all raw coefficients to sum to `1` regardless of feature units.
- [ ] **C.** Unscaled features cause `predict_proba()` to return values outside `(0, 1)`.
- [ ] **D.** Regularization (`L2` penalty in `LogisticRegression`) penalizes `w²` unequally across features that live on vastly different numerical scales unless features are standardized first.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, D**

#### Explanations:
- **Option A (Correct):** If `income` were measured in rupees (`30,000`) instead of thousands (`30`), its coefficient would shrink by `1000×` to keep `w·x` unchanged; raw weights depend on feature scale.
- **Option B (Incorrect):** Coefficients are unconstrained real numbers and do not sum to `1`.
- **Option C (Incorrect):** Sigmoid always guarantees probabilities inside `(0, 1)` regardless of feature scaling.
- **Option D (Correct):** Because L2 regularization shrinks `∑ wⱼ²`, features on tiny numeric scales (which need larger weights) get penalized differently from features on huge numeric scales unless standardized (e.g., via `StandardScaler`).

</details>

---

### 21. Question

A dataset has an ID column `applicant_id` (`3001, 3002, ..., 3030`) alongside `age`, `income_k`, `credit_score`, and `loan_amount_k`.

Why should `applicant_id` be excluded from the feature matrix `X` before fitting `LogisticRegression`?

- [ ] **A.** It is a unique identifier per application that carries no real predictive generalization signal; keeping it lets the model memorize spurious ID patterns instead of true applicant traits.
- [ ] **B.** `applicant_id` is an integer, and `LogisticRegression` only accepts floating-point numbers.
- [ ] **C.** `applicant_id` causes `train_test_split` to fail when `stratify=y` is passed.
- [ ] **D.** Leaving `applicant_id` in `X` forces `model.classes_` to contain `30` classes instead of `2`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** As emphasized in the Notes, `application_id` / `applicant_id` is a unique row identifier with no causal or generalizable predictive meaning and must be dropped prior to modeling.
- **Option B (Incorrect):** Integers (`age`, `credit_score`) are valid numeric inputs for `LogisticRegression`.
- **Option C (Incorrect):** `stratify=y` only inspects `y`, not columns inside `X`.
- **Option D (Incorrect):** `model.classes_` is determined solely by unique values in `y`, not columns in `X`.

</details>

---

### 22. Question

When evaluating a single binary training sample `(x, y)` where `y ∈ {0, 1}` and predicted probability is `p = σ(w·x + b)`, binary cross-entropy (log-loss) is defined as:

```rust
Loss(y, p) = -(y · ln(p) + (1 - y) · ln(1 - p))
```

Which statements about this loss function are true?

- [ ] **A.** When `y = 1`, the loss simplifies to `-ln(p)`, which approaches `0` as `p → 1` and grows toward `+∞` as `p → 0`.
- [ ] **B.** When `y = 0`, the loss simplifies to `-ln(1 - p)`, heavily penalizing confident wrong predictions (`p` close to `1`).
- [ ] **C.** Being confidently wrong (`y = 1, p = 0.001`) incurs a much smaller penalty than being mildly uncertain (`y = 1, p = 0.45`).
- [ ] **D.** The loss is always non-negative (`≥ 0`) for any `p ∈ (0, 1)` and `y ∈ {0, 1}`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Substituting `y = 1` kills `(1 - y) · ln(1 - p)`, leaving `-ln(p)`. Since `ln(1) = 0` and `ln(p) → -∞` as `p → 0⁺`, `-ln(p)` drops to `0` at `p = 1` and explodes when `p → 0`.
- **Option B (Correct):** Substituting `y = 0` leaves `-ln(1 - p)`, which approaches `+∞` when `p → 1`.
- **Option C (Incorrect):** `-ln(0.001) ≈ 6.91`, whereas `-ln(0.45) ≈ 0.80`; confident mistakes are penalized exponentially more severely in log-loss.
- **Option D (Correct):** Because `0 < p < 1`, both `ln(p) < 0` and `ln(1 - p) < 0`, so their negated values are strictly positive (`> 0`).

</details>

---

### 23. Question

Suppose a binary Logistic Regression model has `y = 1` for a sample, and we inspect how `Loss = -ln(p)` relates to Maximum Likelihood Estimation (MLE).

Which statement correctly links binary cross-entropy minimization to Maximum Likelihood Estimation?

- [ ] **A.** Minimizing average binary cross-entropy across the training set is mathematically equivalent to maximizing the log-likelihood of observing the true labels `y` under the Bernoulli probability model `p = σ(z)`.
- [ ] **B.** Minimizing binary cross-entropy maximizes the sum of squared residuals `(y - p)²`.
- [ ] **C.** Maximum Likelihood Estimation minimizes `R²` while binary cross-entropy maximizes `R²`.
- [ ] **D.** Binary cross-entropy only applies to Linear Regression, whereas MLE only applies to multiclass Logistic Regression.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Under a Bernoulli likelihood `P(y | x) = p^y (1 - p)^(1 - y)`, taking the negative log across all samples gives `-∑ [yᵢ ln(pᵢ) + (1 - yᵢ) ln(1 - pᵢ)]`, which is the exact sum of binary cross-entropy losses. Minimizing negative log-likelihood maximizes likelihood.
- **Option B (Incorrect):** Squared error `(y - p)²` is a different objective (Brier score / OLS); log-loss uses logarithmic penalties.
- **Option C (Incorrect):** `R²` is a regression evaluation metric, not the Logistic Regression likelihood objective.
- **Option D (Incorrect):** Binary cross-entropy is specifically the negative log-likelihood for binary Logistic Regression.

</details>

---

### 24. Question

A student draws a graph of `P(approved)` versus a single feature `x` from a fitted Logistic Regression model and compares it to a graph of `LinearRegression` predictions on the same feature.

Which visual description accurately contrasts the two curves?

- [ ] **A.** Linear Regression produces an unbounded straight line, while Logistic Regression produces a bounded S-shaped sigmoid curve flattening near `0` and `1`.
- [ ] **B.** Logistic Regression produces a V-shaped absolute-value curve centered at `x = 0`.
- [ ] **C.** Linear Regression produces a step function jumping instantaneously from `0` to `1` at the mean of `x`.
- [ ] **D.** Both models produce identical straight lines between `0` and `1` and only differ outside `[0, 1]`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** As illustrated in the session notes, Linear Regression fits a straight line across the scatter, whereas Logistic Regression fits an S-shaped sigmoid curve bounded smoothly between `0` and `1`.
- **Option B (Incorrect):** Sigmoid is monotonically S-shaped, never V-shaped.
- **Option C (Incorrect):** Neither Linear Regression nor Logistic Regression produces a discontinuous step function in probability space.
- **Option D (Incorrect):** Sigmoid curves smoothly throughout `(0, 1)` rather than matching a straight line inside `[0, 1]`.

</details>

---

### 25. Question

In a binary classification problem (`classes_ = [0, 1]`), a data scientist inspects `probs = model.predict_proba(X_test)` and verifies `probs[0][0] + probs[0][1]`.

Which statements are ALWAYS true for `probs = model.predict_proba(X_test)` in scikit-learn's `LogisticRegression`?

- [ ] **A.** `probs` is a 2D NumPy `ndarray` of shape `(len(X_test), len(model.classes_))`.
- [ ] **B.** Every entry in `probs` lies in `(0, 1)` (practically `[0.0, 1.0]` in floating-point arithmetic).
- [ ] **C.** For every row `i`, `probs[i].sum()` equals `1.0` (up to floating-point precision).
- [ ] **D.** Column `0` always corresponds to the minority class and column `1` to the majority class, regardless of label values.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** In the notebook (`type(probabilities)` -> `numpy.ndarray`), `predict_proba` returns a 2D array with one row per sample and one column per class.
- **Option B (Correct):** Output probabilities lie strictly in `(0, 1)` mathematically (though extreme `z` values can round to `0.0` or `1.0` in 64-bit floats).
- **Option C (Correct):** Since class `0` and class `1` are mutually exclusive and exhaustive, `P(0) + P(1) = 1` for every sample (`9.98191649e-01 + 1.80835093e-03 ≈ 1.0` in cell 31 of the notebook).
- **Option D (Incorrect):** Columns are ordered according to `model.classes_` (sorted ascending by class value/label, e.g., `[0, 1]` or `['budget', 'mid', 'premium']`), not by class frequency.

</details>

---

### 26. Question

A student asks: *"If I want to change the decision threshold from `0.5` to `0.3` on my `LogisticRegression` model, do I need to call `model.fit(X_train, y_train)` again?"*

Which answer accurately explains how threshold tuning interacts with model training?

- [ ] **A.** Yes, because changing the threshold alters the L2 regularization penalty `C` inside `.fit()`.
- [ ] **B.** No, because `.fit()` learns the weights `w` and intercept `b` to estimate `P(y = 1 | x)`, whereas the threshold is applied afterward to `predict_proba()` outputs.
- [ ] **C.** Yes, because `LogisticRegression` hard-codes `threshold=0.3` into its `fit()` gradient calculation.
- [ ] **D.** No, unless `y` has more than two classes, in which case `predict_proba()` stops working.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Regularization `C` is a training-time hyperparameter; the classification threshold is a post-training inference rule.
- **Option B (Correct):** As shown in Pre-Read Section D, you fit the model once, extract `probs = model.predict_proba(X_test)`, and sweep thresholds `[0.3, 0.5, 0.7]` directly on `probs[:, 1]` without refitting.
- **Option C (Incorrect):** `LogisticRegression.fit()` optimizes log-likelihood independently of any probability threshold.
- **Option D (Incorrect):** `predict_proba()` continues to work in multiclass classification as well.

</details>

---

### 27. Question

In binary classification, the **odds** of an event with probability `p` are defined as `p / (1 - p)`.

Which statements accurately connect probability `p`, odds, and linear score `z` in Logistic Regression?

- [ ] **A.** When `z = 0`, `p = 0.5`, and the odds equal `1` (even `1 : 1` odds).
- [ ] **B.** Increasing a feature `xⱼ` by `1` unit adds `wⱼ` to the log-odds `z` and multiplies the odds by `e^(wⱼ)`.
- [ ] **C.** Whenever `p > 0.5`, the odds `p / (1 - p)` are strictly greater than `1`, and the log-odds `z` are positive.
- [ ] **D.** Odds must always lie between `0` and `1`, just like probabilities.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** At `p = 0.5`, `odds = 0.5 / (1 - 0.5) = 1.0`, and `ln(1.0) = 0 = z`.
- **Option B (Correct):** Because `odds = e^z = e^(w·x + b)`, incrementing `xⱼ` by `1` changes `z` to `z + wⱼ`, multiplying `e^z` by `e^(wⱼ)`.
- **Option C (Correct):** For `p ∈ (0.5, 1)`, `p > 1 - p`, so `p / (1 - p) > 1` and `z = ln(odds) > 0`.
- **Option D (Incorrect):** Probabilities lie in `[0, 1]`, whereas odds span `(0, +∞)`.

</details>

---

### 28. Question

A data scientist trains `LogisticRegression()` on a customer-churn dataset where string labels `'No'` and `'Yes'` are passed directly as `y_train` without encoding `y` to `0` and `1`.

How does scikit-learn's `LogisticRegression` handle string class labels in `y`?

- [ ] **A.** It raises a `ValueError` because `y` must be integers `0` and `1`.
- [ ] **B.** It accepts string class labels in `y`, stores the sorted unique labels in `model.classes_` (`['No', 'Yes']`), and orders `predict_proba()` columns identically.
- [ ] **C.** It automatically drops all rows where `y` is `'No'` and trains a one-class model.
- [ ] **D.** It encodes `'No'` as `1` and `'Yes'` as `0` based on word length.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Unlike string *features* in `X` (which fail unless encoded), string *class labels* in `y` are natively supported by scikit-learn classifiers (just as `['budget', 'mid', 'premium']` worked in the Pre-Read).
- **Option B (Correct):** `LogisticRegression` sorts unique target labels lexicographically into `model.classes_` (`['No', 'Yes']`) and aligns column `0` with `'No'` and column `1` with `'Yes'`.
- **Option C (Incorrect):** All classes present in `y_train` are retained.
- **Option D (Incorrect):** Sorting is lexicographical (`'No' < 'Yes'`), never by string length.

</details>

---

### 29. Question

Compare two `LogisticRegression` models trained on identical data:
- Model 1: `LogisticRegression(C=0.01)`
- Model 2: `LogisticRegression(C=100.0)`

Which outcome is expected when moving from Model 1 (`C=0.01`) to Model 2 (`C=100.0`)?

- [ ] **A.** Model 2 imposes stronger regularization and shrinks weights closer to zero than Model 1.
- [ ] **B.** Model 2 imposes weaker regularization (`λ = 0.01` vs `100`), allowing larger coefficient magnitudes and sharper, higher-confidence probabilities near `0` and `1`.
- [ ] **C.** Model 2 converts L2 regularization into ordinary Linear Regression with unbounded outputs.
- [ ] **D.** Both models produce identical weights because `C` only affects multiclass targets.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Smaller `C` (`0.01`) means stronger regularization; larger `C` (`100.0`) weakens it.
- **Option B (Correct):** Because `λ = 1 / C`, `C = 100.0` shrinks the penalty term, letting weights grow larger to separate training data more aggressively (yielding steeper sigmoid slopes and more extreme probabilities).
- **Option C (Incorrect):** Outputs still pass through sigmoid, remaining in `(0, 1)`.
- **Option D (Incorrect):** `C` controls regularization strength in both binary and multiclass `LogisticRegression`.

</details>

---

### 30. Question

Consider a binary Logistic Regression pipeline where `StandardScaler()` is used before `LogisticRegression()`.

Which practice is essential to prevent data leakage during train-test evaluation?

- [ ] **A.** Call `scaler.fit_transform(X)` on the full dataset before calling `train_test_split`.
- [ ] **B.** Call `scaler.fit_transform(X_train)` only on the training set, then call `scaler.transform(X_test)` on the test set (or wrap both in a `Pipeline`).
- [ ] **C.** Call `scaler.fit_transform(X_test)` independently on `X_test` so the test set has zero mean of its own.
- [ ] **D.** Fit `StandardScaler` on `y_train` as well so `0` and `1` become `-1` and `+1`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Fitting the scaler on all of `X` leaks test-set mean and standard deviation into the training pipeline.
- **Option B (Correct):** Learning scaling statistics (`μ`, `σ`) strictly from `X_train` and applying `.transform()` to `X_test` prevents test distribution leakage.
- **Option C (Incorrect):** Fitting a separate scaler on `X_test` shifts test features onto a different coordinate system than the model was trained on.
- **Option D (Incorrect):** Classification targets `y` must remain discrete class labels, never standardized with `StandardScaler`.

</details>

---

### 31. Question

A student notes that in the Pre-Read's multiclass example (`classes_ = ['budget', 'mid', 'premium']`), `predict_proba()` returned `{'budget': 0.0032, 'mid': 0.9968, 'premium': 0.0}` for a single customer.

Which statements accurately interpret this multiclass output?

- [ ] **A.** The three class probabilities sum to `1.0000` (`0.0032 + 0.9968 + 0.0 = 1.0`).
- [ ] **B.** `model_multi.predict()` will output `'mid'` for this customer because `'mid'` has the highest predicted probability (`argmax`).
- [ ] **C.** `'premium'` is literally mathematically equal to `0` because softmax can output exact zeros for finite inputs.
- [ ] **D.** If this customer actually belonged to `'premium'`, the multiclass model would suffer a large cross-entropy penalty because its predicted probability for the true class is near `0`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Multiclass softmax probabilities across all mutually exclusive classes sum to `1.0`.
- **Option B (Correct):** Multiclass `.predict()` selects the class in `classes_` corresponding to the maximum probability (`0.9968` -> `'mid'`).
- **Option C (Incorrect):** `0.0` here is simply rounded to 4 decimal places (`.round(4)`); mathematically softmax outputs strictly positive numbers `(0, 1)`.
- **Option D (Correct):** Cross-entropy penalizes `-ln(P(true class))`; when `P(true class)` is tiny, `-ln(P)` becomes huge.

</details>

---

### 32. Question

A classifier produces `z = w₁x₁ + w₂x₂ + b` for a 2D problem. An engineer wants to raise the classification threshold from `0.5` to `0.8`.

How does changing the probability threshold from `0.5` to `0.8` affect the linear decision boundary in `(x₁, x₂)` space?

- [ ] **A.** The decision boundary shifts parallel to itself to the line `w₁x₁ + w₂x₂ + b = ln(4) ≈ 1.386`, making it harder to predict class `1`.
- [ ] **B.** The decision boundary rotates by `90°` so `w₁` and `w₂` swap roles.
- [ ] **C.** The decision boundary turns into a circle of radius `0.8` around the origin.
- [ ] **D.** The decision boundary does not move at all because `0.8` and `0.5` both correspond to `z = 0`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Setting `σ(z) = 0.8` requires `z = ln(0.8 / 0.2) = ln(4) ≈ 1.3863`. Since `w₁` and `w₂` are unchanged, `w₁x₁ + w₂x₂ + b = 1.3863` is a line parallel to `w₁x₁ + w₂x₂ + b = 0`, shifted toward the positive class region.
- **Option B (Incorrect):** Slope `-w₁ / w₂` depends only on the fitted weights, not the threshold.
- **Option C (Incorrect):** Level sets of a linear equation `w₁x₁ + w₂x₂ + b = c` are always straight lines in 2D, never circles.
- **Option D (Incorrect):** `z = 0` corresponds exclusively to `p = 0.5`; `p = 0.8` corresponds to `z = ln(4) > 0`.

</details>

---

### 33. Question

Suppose all training data points in a 2D binary dataset are **linearly separable** (a straight line can separate class `0` and class `1` with zero training errors), and you fit `LogisticRegression(C=1e9)` without strong regularization.

What happens to the weights `w` and predicted probabilities during optimization?

- [ ] **A.** The weights `w` tend to grow very large in magnitude to push `σ(z)` as close as possible to `0` and `1` on the training points, which is why default L2 regularization (`C=1.0`) helps keep weights finite and stable.
- [ ] **B.** The weights all collapse to `0` because the classes are already separated.
- [ ] **C.** The sigmoid curve flips upside down so class `1` gets probability `0`.
- [ ] **D.** `LogisticRegression` refuses to fit linearly separable datasets and raises a `ValueError`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** On linearly separable data, scaling up `w` monotonically reduces unregularized log-loss toward `0` by pushing `z → ±∞`; L2 regularization (`C=1.0`) prevents weights from diverging to infinity.
- **Option B (Incorrect):** Zero weights give `σ(b)` constant everywhere, which maximizes classification errors rather than fitting the separation.
- **Option C (Incorrect):** Optimization aligns weights with the labels so class `1` receives probability near `1`.
- **Option D (Incorrect):** Scikit-learn fits linearly separable data smoothly thanks to default L2 regularization.

</details>

---

### 34. Question

A student reads the Notes statement: *"Logistic regression is a linear-regression-based classifier wearing a probability filter"* and asks whether Logistic Regression can model a ring-shaped non-linear boundary (class `1` inside a circle, class `0` outside) using only raw `[x₁, x₂]`.

Which statement accurately answers this question?

- [ ] **A.** No — using raw `[x₁, x₂]`, Logistic Regression can only form a single linear boundary `w₁x₁ + w₂x₂ + b = c`; modeling a circular boundary requires engineered non-linear features (like `x₁²`, `x₂²`) or a non-linear classifier.
- [ ] **B.** Yes — because the sigmoid function is non-linear, Logistic Regression automatically draws circles in `(x₁, x₂)` space from raw features.
- [ ] **C.** Yes — simply lowering `max_iter` to `5` forces the decision boundary into a circle.
- [ ] **D.** No — Logistic Regression can only use one feature (`x₁`) at a time.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Because `σ(z)` is strictly monotonic, the threshold `σ(z) ≥ t` is equivalent to `w₁x₁ + w₂x₂ + b ≥ ln(t/(1-t))`, which is strictly linear in the input features unless polynomial/non-linear features are engineered.
- **Option B (Incorrect):** Sigmoid bends the *probability* output into an S-curve along `z`, not the spatial decision boundary in `(x₁, x₂)`.
- **Option C (Incorrect):** `max_iter` only limits solver iterations; it cannot make a linear boundary circular.
- **Option D (Incorrect):** Logistic Regression handles arbitrary numbers of features (`z = w₁x₁ + w₂x₂ + ... + wₙxₙ + b`).

</details>

---

### 35. Question

Review the course workflow across sessions:
1. Session 8.1: Train/test split & preprocessing pipelines
2. Session 9.1: Linear Regression (`fit`, `predict`, `MAE`/`RMSE`/`R²`, regularization)
3. Session 10.1 (Current): Logistic Regression (`sigmoid`, `predict_proba()`, binary & multiclass, threshold tuning)
4. Session 10.2 (Next): Classification Metrics

Why does the Pre-Read warn that `model.score(X_test, y_test)` (accuracy) alone is insufficient when tuning thresholds on imbalanced problems?

- [ ] **A.** Accuracy treats false positives and false negatives equally and hides *which* type of mistake the model is making, motivating confusion matrices, precision, recall, F1, and ROC-AUC in Session 10.2.
- [ ] **B.** `model.score()` always returns `0.5` whenever the dataset is imbalanced.
- [ ] **C.** `model.score()` evaluates on `X_train` even when `X_test` is passed.
- [ ] **D.** `model.score()` only works when the threshold is `0.3`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** As explained in Pre-Read Section D, accuracy hides the trade-off between false positives and false negatives, especially under asymmetric costs or class imbalance, which is why Session 10.2 introduces confusion matrices, precision, recall, F1, and ROC-AUC.
- **Option B (Incorrect):** `model.score()` computes actual fraction correct on `(X_test, y_test)`, which can even look artificially high (e.g., `0.95` on 95% negative data) while missing every positive.
- **Option C (Incorrect):** `model.score(X_test, y_test)` evaluates strictly on the passed `X_test` and `y_test`.
- **Option D (Incorrect):** `model.score()` uses the model's default `.predict()` behavior (`0.5` cutoff).

</details>

---

### 36. Question

A bank builds a loan-approval classifier using `age`, `income_k`, `credit_score`, `employment_type`, and `loan_amount_k`, with target `approved` (`0` = rejected, `1` = approved). An engineer forgets to encode `employment_type` (`"Salaried"`, `"Self-employed"`, `"Student"`, `"Retired"`) and passes the full DataFrame directly into `model.fit(X_train, y_train)`.

What happens when `.fit()` executes?

- [ ] **A.** Scikit-learn raises a `ValueError` because it cannot convert string category labels in `X_train` to floats.
- [ ] **B.** Scikit-learn silently drops `employment_type` and trains on the remaining 4 columns.
- [ ] **C.** Scikit-learn automatically applies one-hot encoding inside `LogisticRegression.fit()`.
- [ ] **D.** `LogisticRegression` converts `"Salaried"` to its ASCII sum and proceeds normally.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** As warned in the Notes ("Watch out for"), passing an un-encoded text column like `employment_type` into `LinearRegression` or `LogisticRegression` raises an error because linear models require numeric arrays (`ValueError: could not convert string to float`).
- **Option B (Incorrect):** `LogisticRegression` never silently drops string columns from `X`.
- **Option C (Incorrect):** One-hot encoding (`pd.get_dummies` or `OneHotEncoder`) must be applied explicitly in preprocessing before `LogisticRegression`.
- **Option D (Incorrect):** Scikit-learn does not hash or ASCII-encode strings automatically inside estimators.

</details>

---

### 37. Question

In the loan-approval notebook, a developer writes:

```python
from sklearn.linear_model import LinearRegression

lr = LinearRegression()
lr.fit(X_train, y_train)
preds = LR.predict(X_test)
```

What error occurs and why?

- [ ] **A.** `NameError: name 'LR' is not defined` because Python identifiers are case-sensitive (`lr` ≠ `LR`).
- [ ] **B.** `ValueError` because `LinearRegression` cannot predict on `X_test` after fitting on `0`/`1` targets.
- [ ] **C.** `AttributeError` because `LinearRegression` has `.predict_proba()` instead of `.predict()`.
- [ ] **D.** No error occurs; Python treats `lr` and `LR` as aliases for the same estimator.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Explicitly highlighted in the Notes ("Watch out for"): Python is case-sensitive, so referencing `LR` when the variable was named `lr` raises a `NameError` ("not defined").
- **Option B (Incorrect):** `LinearRegression` fits and predicts on `0`/`1` targets without error (though its predictions fall outside `[0, 1]`).
- **Option C (Incorrect):** `LinearRegression` has `.predict()`, not `.predict_proba()`.
- **Option D (Incorrect):** Python is strictly case-sensitive (`lr` and `LR` are distinct names).

</details>

---

### 38. Question

A fraud-detection team deploys a `LogisticRegression` model where `1` means fraudulent transaction and `0` means legitimate transaction. Missing an actual fraud case (false negative) costs the bank `₹50,000`, whereas flagging a legitimate transaction for an automated SMS check (false positive) costs `₹20`.

How should the team adjust the classification threshold relative to the default `0.5`?

- [ ] **A.** Lower the threshold below `0.5` (e.g., to `0.2` or `0.3`) so the model casts a wider net and catches more true fraud cases.
- [ ] **B.** Raise the threshold above `0.5` (e.g., to `0.9`) so only guaranteed fraud cases trigger SMS checks.
- [ ] **C.** Keep the threshold fixed at `0.5` because changing it violates the sigmoid range `(0, 1)`.
- [ ] **D.** Replace `LogisticRegression` with `LinearRegression` so negative predictions represent safe transactions.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** When false negatives are dramatically costlier than false positives (`₹50,000` vs `₹20`), lowering the threshold below `0.5` captures more true fraud cases at the acceptable cost of extra cheap SMS verifications.
- **Option B (Incorrect):** Raising the threshold to `0.9` misses almost all moderate-probability fraud cases (`0.3–0.89`), incurring huge fraud losses.
- **Option C (Incorrect):** Adjusting the threshold never alters the sigmoid output itself; it only changes the cutoff applied to `predict_proba()`.
- **Option D (Incorrect):** Linear Regression does not output calibrated probabilities and is inappropriate for classification.

</details>

---

### 39. Question

An outbound telemarketing team uses a `LogisticRegression` conversion model (`P(convert)`) to decide whom to call. Each human phone call costs `₹500`, and management wants to call **only** high-confidence prospects so agents do not waste budget on unlikely buyers.

Which threshold adjustment aligns with this business constraint?

- [ ] **A.** Raise the threshold above `0.5` (e.g., `0.7` or `0.8`) to reduce false alarms and conserve outreach budget.
- [ ] **B.** Lower the threshold to `0.1` to call almost every visitor in the database.
- [ ] **C.** Set `stratify=None` during `train_test_split` so the test set has fewer positive predictions.
- [ ] **D.** Set `max_iter=1` so the model becomes more conservative.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** As summarized in the Pre-Read Quick Reference table, when false alarms (wasted outreach budget) are costly, raising the threshold above `0.5` ensures the team acts only on the model's most confident predictions.
- **Option B (Incorrect):** Lowering the threshold to `0.1` floods agents with low-probability false positives.
- **Option C (Incorrect):** `stratify` affects evaluation splitting, not production thresholding decisions.
- **Option D (Incorrect):** `max_iter=1` merely stops training before convergence and ruins model calibration.

</details>

---

### 40. Question

On the 30-row toy loan-approval dataset in `Logistic_Regression.ipynb`, `model.score(X_test, y_test)` equals `1.0` (`100%` accuracy). A student concludes that `LogisticRegression` will also get `100%` accuracy on a 100,000-row production banking dataset.

Which statements identify the flaws in this conclusion?

- [ ] **A.** A 30-row synthetic/dummy dataset with clean separation (`6` test rows) easily yields `1.0` accuracy, whereas real-world financial data contains noise and overlapping classes.
- [ ] **B.** Even on `6` test rows, `100%` test accuracy does not prove the model will generalize perfectly across larger, unseen real-world populations.
- [ ] **C.** `LogisticRegression` actually achieves `100%` accuracy on any dataset as long as `random_state=42` is used.
- [ ] **D.** On the real production dataset, a linear decision boundary may not separate every noisy case perfectly.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Explicitly cautioned in the Notes: `100%` accuracy was specific to a small, clean dummy dataset; real-world data is noisier and rarely gives perfect accuracy.
- **Option B (Correct):** With `20%` of `30` rows (`6` test samples), each sample is worth `16.7%` accuracy, making perfect test accuracy easy on clean toy data.
- **Option C (Incorrect):** `random_state=42` only fixes pseudo-random splitting; it has zero power to make noisy data separable.
- **Option D (Correct):** Real-world data often has overlapping features or non-linear patterns where a linear hyperplane makes unavoidable errors.

</details>

---

### 41. Question

A medical diagnostics team uses `LogisticRegression` to screen patients for an early-stage condition (`1` = at risk, `0` = healthy). Out of `2,000` patients in the historical dataset, only `60` (`3%`) are positive (`1`).

Which workflow choices are critical before evaluating and deploying this classifier?

- [ ] **A.** Use `stratify=y` in `train_test_split` so both train and test sets retain the `3%` positive class ratio.
- [ ] **B.** Inspect `predict_proba(X_test)[:, 1]` and test thresholds lower than `0.5` because missing an at-risk patient (false negative) is far costlier than ordering a confirmatory test.
- [ ] **C.** Rely exclusively on `model.score(X_test, y_test)` accuracy because predicting `0` for everyone already yields `97%` accuracy, proving the model is excellent.
- [ ] **D.** Drop any unique `patient_id` column before building `X` so the model cannot memorize IDs.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** With only `3%` positives (`12` test positives in a 20% split), an unstratified split could leave far too few or zero positives in `y_test`.
- **Option B (Correct):** Screening tasks prioritize catching true positives; lowering the threshold below `0.5` trades extra confirmatory tests for fewer missed patients.
- **Option C (Incorrect):** A trivial all-zero dummy classifier gets `97%` accuracy on `3%` prevalence while catching `0%` of sick patients — demonstrating why accuracy alone is misleading on imbalanced data.
- **Option D (Correct):** Unique identifiers like `patient_id` carry no clinical signal and must be removed prior to modeling.

</details>

---

### 42. Question

A data engineer builds a pipeline with `employment_type` (`"Salaried"`, `"Self-employed"`, `"Student"`, `"Retired"`). After applying `pd.get_dummies(df, columns=['employment_type'])`, `df` originally had `7` columns (`applicant_id`, `age`, `income_k`, `credit_score`, `employment_type`, `loan_amount_k`, `approved`).

What happens to the feature columns if the engineer drops `applicant_id` and `approved` from `X`?

- [ ] **A.** The 4 numeric columns (`age`, `income_k`, `credit_score`, `loan_amount_k`) remain, and `employment_type` is replaced by `4` binary indicator columns (or `3` if `drop_first=True`), yielding `8` features (or `7` with `drop_first=True`).
- [ ] **B.** `pd.get_dummies` replaces `employment_type` with a single ordinal column `0, 1, 2, 3`.
- [ ] **C.** `pd.get_dummies` creates `30` columns, one for each row in the DataFrame.
- [ ] **D.** `LogisticRegression` fails to fit if any one-hot column contains only `0` and `1`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** One-hot encoding creates one binary column per unique category in `employment_type` (`4` columns by default, or `3` with `drop_first=True`), added to the `4` numeric features for `8` (or `7`) total columns in `X`.
- **Option B (Incorrect):** A single integer column `0, 1, 2, 3` is ordinal encoding, not one-hot encoding (`pd.get_dummies`).
- **Option C (Incorrect):** Columns correspond to unique *categories* (`4`), not row count (`30`).
- **Option D (Incorrect):** Binary `0`/`1` indicators (just like `is_returning` in the Pre-Read) are standard numeric inputs for `LogisticRegression`.

</details>

---

### 43. Question

In the Pre-Read e-commerce conversion study, sweeping thresholds on the `48`-row test set produced:

```rust
Threshold 0.3: positives=29/48, accuracy=0.8125
Threshold 0.5: positives=18/48, accuracy=0.8333
Threshold 0.7: positives=6/48,  accuracy=0.7083
```

Which statements accurately interpret this table?

- [ ] **A.** As the threshold rises from `0.3` to `0.7`, the number of predicted positives strictly decreases (`29 -> 18 -> 6`) because fewer test visitors meet the stricter cutoff.
- [ ] **B.** Accuracy peaks at `0.5` (`0.8333`) and drops at both `0.3` (`0.8125`) and `0.7` (`0.7083`), disproving the myth that higher thresholds always improve accuracy.
- [ ] **C.** All `6` visitors flagged at threshold `0.7` are also flagged at thresholds `0.5` and `0.3`.
- [ ] **D.** At threshold `0.7`, the model correctly classifies `42` out of `48` visitors.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Raising the cutoff from `0.3` to `0.5` to `0.7` imposes a nested stricter condition (`p ≥ 0.7` implies `p ≥ 0.5` implies `p ≥ 0.3`), so predicted positives decrease monotonically (`29 -> 18 -> 6`).
- **Option B (Correct):** As noted in Pre-Read Section D's trap, accuracy is highest at `0.5` here (`0.8333`) and worse at both `0.3` and `0.7`.
- **Option C (Correct):** Any probability `≥ 0.7` is automatically `≥ 0.5` and `≥ 0.3`, so the predicted positive sets are nested subsets.
- **Option D (Incorrect):** Accuracy `0.7083 × 48 = 34` correct visitors out of `48` (`6` is the number of predicted positives, not errors).

</details>

---

### 44. Question

A student trains a `LogisticRegression()` model on a dataset with `income` in rupees (`300,000` to `1,500,000`) and `is_returning` (`0` or `1`), without scaling features, and gets a `ConvergenceWarning`.

Why did unscaled features contribute to `ConvergenceWarning`, and what is the cleanest fix?

- [ ] **A.** Huge differences in feature magnitudes create an elongated, poorly conditioned optimization surface where L-BFGS needs more than `100` iterations; putting `StandardScaler()` before `LogisticRegression()` inside a `Pipeline` (or increasing `max_iter`) resolves it.
- [ ] **B.** `LogisticRegression` cannot process numbers larger than `1,000` unless `income` is converted to negative values.
- [ ] **C.** `StandardScaler()` converts `is_returning` into categorical text strings so the solver skips it.
- [ ] **D.** Removing `stratify=y` eliminates the `ConvergenceWarning` permanently.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Mixing features spanning `0–1` with features spanning `10⁵–10⁶` stretches the loss contours, slowing convergence; `StandardScaler` standardizes features to mean `0`, std `1` so the optimizer converges rapidly (and raising `max_iter` provides extra steps if needed).
- **Option B (Incorrect):** Large floats are valid inputs; they just slow iterative convergence and distort unscaled L2 penalties.
- **Option C (Incorrect):** `StandardScaler` outputs numeric standardized arrays, never text strings.
- **Option D (Incorrect):** `stratify=y` controls train/test class balance, not solver convergence conditioning.

</details>

---

### 45. Question

In a multiclass customer-tier problem (`['budget', 'mid', 'premium']`), a developer accidentally runs `LogisticRegression().fit(X_train, y_train)` when `y_train` has `3` classes, and then inspects `model_multi.coef_.shape` where `X_train` has `5` features.

What is the shape of `model_multi.coef_` and `model_multi.intercept_` in scikit-learn?

- [ ] **A.** `coef_.shape == (3, 5)` and `intercept_.shape == (3,)`, giving one weight vector and intercept per class.
- [ ] **B.** `coef_.shape == (1, 5)` and `intercept_.shape == (1,)`, identical to binary classification.
- [ ] **C.** `coef_.shape == (5, 3)` and `intercept_.shape == (5,)`.
- [ ] **D.** `coef_.shape == (3,)` and `intercept_.shape == (1,)`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** For `K ≥ 3` classes and `p` features, scikit-learn's multinomial `LogisticRegression` stores `K` rows of weights (`(3, 5)`) and `K` intercepts (`(3,)`), one per class in `classes_`. (Only binary `K = 2` collapses to `(1, p)` and `(1,)`.)
- **Option B (Incorrect):** `(1, 5)` occurs only in binary classification (`2` classes).
- **Option C (Incorrect):** The first axis of `coef_` indexes classes (`3`), and the second axis indexes features (`5`).
- **Option D (Incorrect):** A 1D array of length `3` would omit the `5` features.

</details>

---

### 46. Question

A data analyst wants to inspect the fitted `LogisticRegression` model from `Logistic_Regression.ipynb` (`age`, `income_k`, `credit_score`, `loan_amount_k`) and sees:

```rust
age:, 0.010270834665100724
income_k:, 0.20284812388022877
credit_score:, -0.08922198570051834
loan_amount_k:, 0.2091623137131487
Intercept: -0.0024215166603822513
```

Why might `credit_score` have a negative coefficient (`-0.0892`) in this 24-row training sample even though domain intuition says higher credit scores help loan approval?

- [ ] **A.** On a tiny 24-row unscaled dataset where `income_k`, `credit_score`, and `loan_amount_k` are strongly correlated (collinear), `LogisticRegression` can compensate for large positive weights on `income_k` and `loan_amount_k` with a negative weight on `credit_score`.
- [ ] **B.** Scikit-learn automatically negates the third feature's coefficient as a sign-check convention.
- [ ] **C.** `credit_score` was accidentally stored as strings in `X_train`.
- [ ] **D.** `LogisticRegression` sorts coefficients from positive to negative before returning `coef_[0]`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In the notebook's 30-row dataset, `income_k`, `credit_score`, and `loan_amount_k` all rise together (`approved=1` rows have high values on all three); multicollinearity on small unscaled data can assign opposite signs across correlated predictors while still separating the classes (`100%` test accuracy).
- **Option B (Incorrect):** Scikit-learn never arbitrarily negates any feature's weight.
- **Option C (Incorrect):** `credit_score` is numeric (`575` to `820`); strings would have thrown a `ValueError`.
- **Option D (Incorrect):** `coef_[0]` preserves the exact column order of `X_train` (`age`, `income_k`, `credit_score`, `loan_amount_k`).

</details>

---

### 47. Question

A student checks `probs = model.predict_proba(X_test)` in `Logistic_Regression.ipynb` and asks why `probabilities[3]` displays as:

```rust
array([6.30362429e-12, 1.00000000e+00])
```

Which statements accurately explain this output?

- [ ] **A.** The applicant has an extremely large positive linear score `z`, pushing `P(approved = 1)` very close to `1` (`1.00000000`) and `P(rejected = 0)` down to `6.30 × 10⁻¹²`.
- [ ] **B.** `6.30362429e-12` is standard scientific notation for a tiny positive number (`0.0000000000063036...`), not a negative probability.
- [ ] **C.** `1.00000000e+00` proves `LogisticRegression` has reverted to `LinearRegression` and predicted `1.0` directly without sigmoid.
- [ ] **D.** The sum of the two probabilities is still `1` (within NumPy display precision).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** For row `3` (`age=50, income_k=120, credit_score=810, loan_amount_k=350`), `z` is strongly positive (`≈ 25.79`), so `σ(z) ≈ 1 - 6.30 × 10⁻¹²`, displaying as `1.00000000e+00`.
- **Option B (Correct):** As clarified in the Notes, scientific notation like `e-12` simply formats numbers very close to `0`, still strictly positive.
- **Option C (Incorrect):** Sigmoid outputs near `1` for large `z`; `LinearRegression` produced `1.14504082` on that exact same row (`index 3`)!
- **Option D (Correct):** `6.30e-12 + (1 - 6.30e-12) = 1.0` mathematically, rounded to 8 digits in NumPy display.

</details>

---

### 48. Question

Suppose a marketing model predicts `P(convert)` for 5 visitors: `[0.70, 0.62, 0.20, 0.64, 0.16]`. The true labels are `[1, 1, 0, 1, 0]`.

Which statement compares threshold `0.5` versus threshold `0.65` on these 5 visitors?

- [ ] **A.** At threshold `0.5`, all 5 visitors are classified accurately (`1, 1, 0, 1, 0`, accuracy `1.0`); at threshold `0.65`, two true converters (`0.62` and `0.64`) flip to `0`, dropping accuracy to `0.6`.
- [ ] **B.** Raising the threshold to `0.65` increases accuracy from `0.8` to `1.0`.
- [ ] **C.** At threshold `0.5`, the visitor with `0.20` is classified as `1`.
- [ ] **D.** Threshold `0.65` predicts `3` positives out of `5`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** At `t = 0.5`, predictions are `[1, 1, 0, 1, 0]` (`5/5 = 1.0` accuracy). At `t = 0.65`, only `0.70 ≥ 0.65`, so predictions become `[1, 0, 0, 0, 0]`, giving `2` false negatives (`0.62`, `0.64`) and `3/5 = 0.6` accuracy.
- **Option B (Incorrect):** Accuracy drops from `1.0` to `0.6`, not increases.
- **Option C (Incorrect):** `0.20 < 0.5`, so it is classified as `0`.
- **Option D (Incorrect):** Only `1` visitor (`0.70`) exceeds `0.65`.

</details>

---

### 49. Question

A team uses `LogisticRegression` on a customer-churn problem (`1` = will churn, `0` = will stay) where retaining a churning customer with a `₹200` discount voucher saves `₹10,000` in annual revenue.

Which deployment strategy makes the best use of `predict_proba()`?

- [ ] **A.** Lower the decision threshold below `0.5` (for example to `0.25` or `0.3`) and optionally target customers in tiers based on their `P(churn)` probability rather than relying solely on hard `0.5` labels.
- [ ] **B.** Raise the threshold to `0.95` so vouchers are never sent to anyone unless churn is nearly certain.
- [ ] **C.** Ignore `predict_proba()` and train `LinearRegression` to output exact rupee loss directly from `0`/`1` churn labels.
- [ ] **D.** Include `customer_id` as a numeric feature so the model remembers which customers churned last year.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Because missing a churner (`₹10,000` loss) is `50×` costlier than sending a voucher (`₹200`), a lower threshold catches more at-risk customers, and probabilities allow tiered retention actions.
- **Option B (Incorrect):** Waiting until `0.95` misses the vast majority of preventable churners.
- **Option C (Incorrect):** `LinearRegression` on `0`/`1` labels predicts unbounded pseudo-probabilities, not rupee losses.
- **Option D (Incorrect):** Including unique IDs causes spurious memorization and fails on new customers.

</details>

---

### 50. Question

You are evaluating a `LogisticRegression` model on an educational dataset with `100` rows (`80` train, `20` test) where `employment_type` was one-hot encoded and `application_id` was kept by mistake during an initial run. On the initial run, training accuracy was `0.95` and test accuracy was `0.60`.

What likely happened when `application_id` was dropped and proper preprocessing was kept?

- [ ] **A.** Dropping `application_id` removes a non-predictive identifier that allowed the model to overfit to row-ID patterns in training, typically narrowing the train-test generalization gap.
- [ ] **B.** Dropping `application_id` causes `LogisticRegression` to become `LinearRegression`.
- [ ] **C.** Dropping `application_id` forces `test_size=0.2` to put `application_id` into `y_test`.
- [ ] **D.** Training accuracy must always stay `0.95` because removing a column cannot reduce training score.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Removing uninformative identifier columns eliminates a source of noise/memorization (especially if IDs happened to correlate accidentally with ordering in the training split), improving generalization.
- **Option B (Incorrect):** Column selection never changes the estimator algorithm.
- **Option C (Incorrect):** Dropping a column from `X` never alters `y`.
- **Option D (Incorrect):** Removing any feature from `X` can slightly lower training accuracy while improving (or stabilizing) test generalization.

</details>

---

### 51. Question

A bank trains a loan-approval classifier where `employment_type` has 4 categories in training (`"Salaried"`, `"Self-employed"`, `"Student"`, `"Retired"`). In production, an applicant submits `"Freelancer"`, an unseen category.

Which preprocessing configuration handles unseen categorical values cleanly without crashing `LogisticRegression` at inference time?

- [ ] **A.** Use `OneHotEncoder(handle_unknown="ignore")` inside a scikit-learn `Pipeline` so unseen categories encode as all-zeros across the learned indicator columns.
- [ ] **B.** Pass the raw string `"Freelancer"` directly into `model.predict()` because `LogisticRegression` ignores unknown strings automatically.
- [ ] **C.** Map `"Freelancer"` to `999` using ad-hoc manual numbering while keeping `Salaried=1, Self-employed=2, Student=3, Retired=4`.
- [ ] **D.** Call `pd.get_dummies()` separately on the single-row production DataFrame without aligning columns to training `X_train`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `OneHotEncoder(handle_unknown="ignore")` prevents inference-time crashes by generating a zero vector for any unseen category while preserving exact column alignment with training.
- **Option B (Incorrect):** Passing raw strings directly into `model.predict()` raises a `ValueError`.
- **Option C (Incorrect):** Assigning an arbitrary huge integer like `999` creates a massive artificial linear shift `w × 999` inside `z`.
- **Option D (Incorrect):** Running `pd.get_dummies()` on a single row creates only one column (`employment_type_Freelancer`), mismatching the training feature shape and column names.

</details>

---

### 52. Question

A student tries to train `LogisticRegression()` on an e-commerce dataset containing `NaN` missing values in `time_on_site_min`.

What happens in scikit-learn's `LogisticRegression` if `NaN` values are left in `X_train`, and what is the proper fix?

- [ ] **A.** `LogisticRegression.fit()` raises a `ValueError` because it does not accept `NaN` natively; you must impute (e.g., `SimpleImputer` in a `Pipeline` fit on `X_train`) or clean missing rows first.
- [ ] **B.** `LogisticRegression` automatically replaces every `NaN` with `0.5` inside the sigmoid function.
- [ ] **C.** `LogisticRegression` treats `NaN` as a separate categorical class in `model.classes_`.
- [ ] **D.** `stratify=y` automatically imputes missing numeric values in `X_train`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Scikit-learn's `LogisticRegression` requires finite numeric values and throws `ValueError: Input X contains NaN` unless missing values are imputed (preferring `SimpleImputer` inside a `Pipeline` to avoid leakage) or handled beforehand.
- **Option B (Incorrect):** `LogisticRegression` performs no built-in imputation.
- **Option C (Incorrect):** `classes_` comes from `y`, not missing entries in `X`.
- **Option D (Incorrect):** `stratify=y` only splits rows proportionally by class label.

</details>

---

### 53. Question

In a binary spam filter (`1` = spam, `0` = legitimate email), the training set is `85%` legitimate and `15%` spam. A developer runs `train_test_split(X, y, test_size=0.2, random_state=7)` **without** `stratify=y`.

Which risk arises specifically from omitting `stratify=y`?

- [ ] **A.** By random chance, the `20%` test split could end up with far fewer (or far more) than `15%` spam emails, distorting test accuracy and threshold evaluation.
- [ ] **B.** Omitting `stratify=y` causes `train_test_split` to drop `y` and return only `X_train, X_test`.
- [ ] **C.** Omitting `stratify=y` forces `LogisticRegression` into multiclass mode.
- [ ] **D.** Without `stratify=y`, `predict_proba()` stops summing to `1` on test rows.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** As explained in both the Notes and Pre-Read, omitting `stratify=y` on imbalanced classification data can yield skewed class proportions in `y_test`, making evaluation metrics noisy or misleading.
- **Option B (Incorrect):** `train_test_split(X, y, ...)` still returns all four splits `(X_train, X_test, y_train, y_test)`.
- **Option C (Incorrect):** Binary vs multiclass mode depends on unique labels in `y_train`, not `stratify`.
- **Option D (Incorrect):** `predict_proba()` rows always sum to `1` regardless of how data was split.

</details>

---

### 54. Question

A data scientist trains a `LogisticRegression` model on a binary target encoded as `['approved', 'rejected']` (strings instead of `1` and `0`).

Which subtle indexing bug could happen if the analyst assumes `model.predict_proba(X_test)[:, 1]` represents `P(approved)`?

- [ ] **A.** Because `classes_` is sorted alphabetically (`['approved', 'rejected']`), column `0` is `P(approved)` and column `1` is `P(rejected)`, so `[:, 1]` actually extracts `P(rejected)`.
- [ ] **B.** `LogisticRegression` always sorts `'approved'` last because positive words go to column `1`.
- [ ] **C.** `predict_proba()` throws a `TypeError` when `classes_` contains strings.
- [ ] **D.** Column `0` and column `1` become identical when `y` contains strings.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Scikit-learn sorts `model.classes_` alphabetically for strings (`'approved' < 'rejected'`), so index `0` is `'approved'` and index `1` is `'rejected'`. Always check `model.classes_` before slicing `[:, 1]`!
- **Option B (Incorrect):** Scikit-learn has no semantic awareness of positive vs negative English words; it sorts lexicographically.
- **Option C (Incorrect):** String labels in `y` are fully supported by `predict_proba()`.
- **Option D (Incorrect):** Column `0` and column `1` remain complements (`p` and `1 - p`).

</details>

---

### 55. Question

In a multiclass customer-segmentation task (`classes_ = ['budget', 'mid', 'premium']`), a junior engineer wants to filter for `'premium'` customers whose probability is at least `0.60`.

Which statements accurately apply to thresholding in this multiclass setting?

- [ ] **A.** Inspecting `model_multi.classes_` confirms `'premium'` is at column index `2`, so `probs_multi[:, 2] >= 0.60` identifies high-confidence `'premium'` leads.
- [ ] **B.** In standard multiclass `.predict()`, scikit-learn picks whichever class has the highest probability (`argmax`), even if that winning probability is below `0.5` (e.g., `0.40` vs `0.35` vs `0.25`).
- [ ] **C.** In a 3-class problem, `probs_multi[:, 2]` must always be `1 - probs_multi[:, 0]`.
- [ ] **D.** Raising the `'premium'` threshold to `0.60` ensures that any flagged customer is unambiguously confident (`> 50%`, hence also the `argmax` class).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** `classes_` is `['budget', 'mid', 'premium']`, so `'premium'` is index `2`, and `probs_multi[:, 2] >= 0.60` filters directly on that class's probability.
- **Option B (Correct):** With 3 classes summing to `1`, the maximum probability can be as low as `0.34` (e.g., `[0.33, 0.33, 0.34]`), and `.predict()` still picks the `argmax` class (`'premium'`).
- **Option C (Incorrect):** In 3-class classification, `P(budget) + P(mid) + P(premium) = 1`, so `P(premium) = 1 - P(budget) - P(mid)`.
- **Option D (Correct):** Since all 3 probabilities sum to `1.0`, if `'premium'` has `P ≥ 0.60`, no other class can exceed `0.40`, making `'premium'` strictly the highest-probability class.

</details>

---

### 56. Question

An analyst trains `LinearRegression` and `LogisticRegression` on the exact same loan-approval training set `(X_train, y_train)` (`age`, `income_k`, `credit_score`, `loan_amount_k`, `approved`). On a new applicant `x_new` with extraordinarily high income and credit score (`income_k = 300`, `loan_amount_k = 600`), `LinearRegression` predicts `2.35`.

What will `LogisticRegression.predict_proba` output for `x_new`?

- [ ] **A.** A pair `[P(0), P(1)]` strictly inside `(0, 1)` where `P(1)` is very close to `1.0` and `P(0)` is tiny (near `0`), summing to `1.0`.
- [ ] **B.** `[0.0, 2.35]`, because `LogisticRegression` caps `P(0)` at `0` while keeping `LinearRegression`'s value `2.35`.
- [ ] **C.** An error because `income_k = 300` is outside the training range `[24, 140]`.
- [ ] **D.** `[0.5, 0.5]`, because any unseen outlier defaults to `z = 0`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Even for extreme feature inputs where `LinearRegression` extrapolates to `2.35`, `LogisticRegression` pushes `z` through sigmoid `1 / (1 + e⁻ᶻ)`, guaranteeing `[P(0), P(1)]` in `(0, 1)` summing to `1` (`P(1)` near `1.0`).
- **Option B (Incorrect):** Probabilities never exceed `1.0`.
- **Option C (Incorrect):** Linear/logistic models extrapolate mathematically to any finite numeric input without raising out-of-range errors.
- **Option D (Incorrect):** `[0.5, 0.5]` happens only when `z = 0`, not for extreme outliers.

</details>

---

### 57. Question

A business stakeholder asks why `LogisticRegression` fitted on `loan_applications.csv` has a small negative intercept (`-0.0024`), whereas the `LogisticRegression` fitted on visitor conversion in the Pre-Read has a large negative intercept (`-4.0094`).

Which explanation accurately interprets the intercept `b` in Logistic Regression?

- [ ] **A.** The intercept `b` is the predicted log-odds `z` when all features equal `0`; together with `w·x`, it anchors the decision boundary's offset so predicted probabilities match the training data's overall class balance and feature range.
- [ ] **B.** A larger negative intercept always means the model has worse test accuracy.
- [ ] **C.** The intercept must always equal `-0.5` for a `0.5` decision threshold to work.
- [ ] **D.** The intercept represents the maximum probability `predict_proba()` can output.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Setting `x₁ = x₂ = ... = xₙ = 0` leaves `z = b`, so `b` sets the baseline log-odds offset needed for `w·x + b = 0` to sit at the right location in feature space.
- **Option B (Incorrect):** Intercept magnitude reflects feature baselines and class priors, not accuracy (the Pre-Read model with `b = -4.0094` achieved `83.33%` accuracy).
- **Option C (Incorrect):** The `0.5` probability threshold corresponds to `z = 0` (`w·x + b = 0`), regardless of what `b` equals.
- **Option D (Incorrect):** `b` is an unbounded real number in log-odds space, not a probability bound.

</details>

---

### 58. Question

An engineer builds a `Pipeline` for loan approval:
1. One-hot encode `employment_type` (`"Salaried"`, `"Self-employed"`, `"Student"`, `"Retired"`)
2. Scale numeric columns (`age`, `income_k`, `credit_score`, `loan_amount_k`) with `StandardScaler()`
3. Fit `LogisticRegression(C=1.0, max_iter=500)`

Which advantages does this `Pipeline` provide over fitting `LogisticRegression()` directly on raw unscaled features?

- [ ] **A.** It prevents data leakage by fitting `StandardScaler` and encoder parameters strictly on `X_train` during `.fit()` and applying identical transforms to `X_test`.
- [ ] **B.** It eliminates raw text errors by encoding `employment_type` cleanly into numeric indicators.
- [ ] **C.** Putting numeric features on comparable standard-deviation scales speeds up L-BFGS convergence and makes L2 regularization (`C=1.0`) penalize feature weights fairly.
- [ ] **D.** It automatically converts the binary classifier into a regression model predicting `loan_amount_k`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Wrapping preprocessing + model in a `Pipeline` guarantees zero train-test leakage.
- **Option B (Correct):** One-hot encoding converts nominal text into numeric `0`/`1` features that `LogisticRegression` requires.
- **Option C (Correct):** Standardization improves numerical conditioning for optimization and ensures L2 penalty treats all features fairly regardless of raw unit scale.
- **Option D (Incorrect):** `LogisticRegression` remains a classifier predicting `approved`.

</details>

---

### 59. Question

Suppose a `LogisticRegression` model is evaluated at threshold `0.5`, and an observation has `z = 0.0` exactly, so `predict_proba(x)` returns `[[0.5, 0.5]]`.

How do scikit-learn's `model.predict(x)` and a custom NumPy threshold `(probs[:, 1] >= 0.5).astype(int)` behave on this exact tie?

- [ ] **A.** Scikit-learn's `model.predict(x)` returns `0` (selecting the first class on a `0.5`/`0.5` tie), whereas `(probs[:, 1] >= 0.5).astype(int)` returns `1` because of `>=`.
- [ ] **B.** Both return `1` strictly, because `0.5` is always rounded up to `1` in Python.
- [ ] **C.** Both raise a `TieBreakerError` when `P(0) == P(1)`.
- [ ] **D.** Both return `0.5` as a floating-point class label.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In scikit-learn's `LogisticRegression`, `predict()` checks `decision_function(x) > 0` (equivalently `argmax([0.5, 0.5])`), which returns index `0` (`classes_[0]`) when `z == 0`. By contrast, the Pre-Read's explicit `(probs[:, 1] >= 0.5).astype(int)` uses `>=`, which evaluates to `1` at `0.5`.
- **Option B (Incorrect):** Scikit-learn returns `0` on an exact `0.5` tie.
- **Option C (Incorrect):** No error is ever raised on ties.
- **Option D (Incorrect):** `.predict()` always returns a discrete class label from `classes_`, never `0.5`.

</details>

---

### 60. Question

In an e-commerce conversion study, a marketing manager notices that `is_returning` has coefficient `+0.7543` and `pages_viewed` has coefficient `+0.2820`. The manager asks: *"Does `is_returning` having a larger coefficient than `pages_viewed` mean a returning visitor who views 1 page is guaranteed to convert?"*

Which response is most accurate?

- [ ] **A.** No — `is_returning` only adds `+0.7543` to `z`, which still gets combined with the other weighted features and the large negative intercept (`-4.0094`) before passing through sigmoid.
- [ ] **B.** Yes — any feature with a coefficient above `0.5` guarantees `P(convert) > 0.5` regardless of other features.
- [ ] **C.** No — `is_returning` must be multiplied by `100` before entering `z`.
- [ ] **D.** Yes — because `is_returning` is binary, `LogisticRegression` treats it as an override rule that outputs `1` immediately.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** With `pages_viewed=1`, `time_on_site_min=1`, `discount_pct=0`, `is_returning=1`, `z = 0.1217 + 0.2820 + 0 + 0.7543 - 4.0094 = -2.8514`, giving `σ(-2.8514) ≈ 0.0546` (`5.5%`), far below `0.5`. Every prediction depends on the *total* linear score `z`.
- **Option B (Incorrect):** No single feature guarantees `P > 0.5` independently of `b` and the remaining features.
- **Option C (Incorrect):** Features are multiplied by their learned coefficients directly (`0.7543 × 1`), never by `100`.
- **Option D (Incorrect):** Logistic Regression is additive in `z`, never an `if/else` rule override.

</details>

---

### 61. Question

A student converts `approved` (`0`/`1`) into `["Rejected", "Approved"]` and fits `LogisticRegression`. Later, they run `model.score(X_test, y_test)` and pass integer `[0, 1]` labels for `y_test` instead of string labels `["Rejected", "Approved"]`.

What happens when `model.score(X_test, y_test_ints)` runs?

- [ ] **A.** Because `model.predict(X_test)` outputs strings (`"Rejected"`, `"Approved"`) while `y_test_ints` contains integers (`0`, `1`), comparisons fail to match (giving `0.0` accuracy or a type mismatch).
- [ ] **B.** Scikit-learn automatically maps `"Rejected"` to `0` and `"Approved"` to `1` inside `.score()`.
- [ ] **C.** `model.score()` returns `1.0` because `0` and `1` have the same order as `"Approved"` and `"Rejected"`.
- [ ] **D.** `model.score()` ignores `y_test` and computes training accuracy instead.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `model.predict(X_test)` returns values from `model.classes_` (strings `'Approved'`/`'Rejected'`). Comparing strings to integers `0`/`1` never matches (`'Approved' == 1` is `False`), yielding `0.0` accuracy (or comparison warnings/errors depending on array dtypes).
- **Option B (Incorrect):** Scikit-learn requires `y_train` and `y_test` to share the exact same label encoding/type.
- **Option C (Incorrect):** Even if sorted, `'Approved'` would be index `0` and `'Rejected'` index `1`, which is opposite to `0=Rejected, 1=Approved` anyway — and strings never equal ints.
- **Option D (Incorrect):** `.score(X_test, y_test)` always compares `model.predict(X_test)` directly against `y_test`.

</details>

---

### 62. Question

A data team trains two Logistic Regression models on the same scaled dataset:
- Model A (`C = 1.0`): Train accuracy = `0.86`, Test accuracy = `0.85`
- Model B (`C = 10000.0`): Train accuracy = `0.98`, Test accuracy = `0.74`

Which diagnosis best explains the difference between Model A and Model B?

- [ ] **A.** Model B has minimal regularization (`λ = 1/10000 = 0.0001`), allowing weights to grow huge and overfit noise in the training data, hurting test generalization.
- [ ] **B.** Model B has too much regularization (`C = 10000`), causing severe underfitting on the training set.
- [ ] **C.** Model A forgot to use the sigmoid function, while Model B used softmax.
- [ ] **D.** Model B's `max_iter` was automatically set to `0`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Very large `C` means very weak L2 penalty (`λ = 1/C` tiny), enabling large weights that memorize training quirks (`0.98` train) at the cost of poor test performance (`0.74` test).
- **Option B (Incorrect):** `C = 10000` is *weak* regularization (not strong), and `0.98` train accuracy shows overfitting, not underfitting.
- **Option C (Incorrect):** Both models are binary `LogisticRegression` using sigmoid.
- **Option D (Incorrect):** Changing `C` does not set `max_iter` to `0`.

</details>

---

### 63. Question

Now consider Model C (`C = 0.0001`) on that same scaled dataset, where Train accuracy = `0.61` and Test accuracy = `0.60` (compared to Model A's `0.86 / 0.85`).

What is happening in Model C?

- [ ] **A.** Excessively strong regularization (`λ = 1/0.0001 = 10,000`) shrinks coefficients nearly to `0`, causing **underfitting** (high bias).
- [ ] **B.** Model C is overfitting because `0.61 > 0.60`.
- [ ] **C.** `C = 0.0001` sets the classification threshold to `0.0001`.
- [ ] **D.** `C = 0.0001` disables the intercept `b`, forcing `b = 1`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Tiny `C` means huge regularization penalty `λ`, crushing weights toward `0` so the model cannot capture true patterns in either train (`0.61`) or test (`0.60`) — classic underfitting.
- **Option B (Incorrect):** A `0.01` gap with poor performance on both splits indicates underfitting, not overfitting.
- **Option C (Incorrect):** `C` is the inverse regularization strength, completely unrelated to the probability threshold.
- **Option D (Incorrect):** By default (`fit_intercept=True`), scikit-learn does not penalize the intercept with L2 regularization.

</details>

---

### 64. Question

A fraud model assigns probabilities `P(fraud)` to 100 transactions. An auditor asks: *"If we change `LogisticRegression`'s `random_state` vs changing `train_test_split`'s `random_state`, which one actually changes our train/test rows?"*

Which statement is correct?

- [ ] **A.** Changing `random_state` inside `train_test_split` changes which rows go into train vs test; with the default deterministic `'lbfgs'` solver, `LogisticRegression` solves a convex objective that yields the same solution regardless of `LogisticRegression(random_state=...)`.
- [ ] **B.** Changing `LogisticRegression(random_state=...)` reshuffles `X_train` and `X_test` rows automatically.
- [ ] **C.** Neither `random_state` has any effect unless `stratify=None`.
- [ ] **D.** `LogisticRegression` has no `random_state` parameter in scikit-learn.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `train_test_split(..., random_state=42)` controls row partitioning reproducibility. Meanwhile, `LogisticRegression`'s default solver (`lbfgs`) is deterministic and optimizes a strictly convex objective (with L2 regularization), so `random_state` only matters for stochastic solvers like `'sag'`/`'saga'` or `'liblinear'` coordinate order.
- **Option B (Incorrect):** Estimator `random_state` never alters train/test splits.
- **Option C (Incorrect):** `train_test_split`'s `random_state` controls row sampling both with and without `stratify=y`.
- **Option D (Incorrect):** `LogisticRegression` does accept a `random_state` parameter (used by `'sag'`, `'saga'`, `'liblinear'`).

</details>

---

### 65. Question

During a review session, a student summarizes four differences between Linear Regression and Logistic Regression.

Which of the student's statements are accurate?

- [ ] **A.** Linear Regression predicts continuous quantities; Logistic Regression predicts class probabilities and discrete labels.
- [ ] **B.** Linear Regression minimizes squared error (`OLS`); Logistic Regression maximizes log-likelihood (minimizes binary cross-entropy / log-loss).
- [ ] **C.** `LinearRegression.score()` computes R²; `LogisticRegression.score()` computes classification accuracy.
- [ ] **D.** Linear Regression requires numeric inputs, whereas Logistic Regression natively accepts un-encoded text columns in `X` without preprocessing.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Continuous targets vs discrete classes via probabilities is the core distinction.
- **Option B (Correct):** OLS squared error vs MLE / log-loss is the core training-objective difference noted in the Notes.
- **Option C (Correct):** `.score()` returns R² for regression and accuracy for classification.
- **Option D (Incorrect):** Both Linear and Logistic Regression require numeric inputs in `X`; text categories must be encoded first.

</details>

---

### 66. Question

An insurance company wants to predict `claim_tier` with four ordered categories: `["None", "Low", "Medium", "High"]` as the **target** `y` using multiclass `LogisticRegression`.

Which statements hold true for this multiclass classification setup?

- [ ] **A.** `model.predict_proba(X_test)` outputs a 2D array with `4` columns (one per class), where each row sums to `1.0`.
- [ ] **B.** `model.classes_` lists the `4` unique classes in sorted order (`['High', 'Low', 'Medium', 'None']` if strings are passed directly).
- [ ] **C.** Standard multinomial `LogisticRegression` treats the 4 target categories symmetrically (nominal multiclass) via softmax rather than enforcing `None < Low < Medium < High` order.
- [ ] **D.** `LogisticRegression` refuses to run whenever `y` has more than `3` classes.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** With 4 target classes, `predict_proba()` returns shape `(n_samples, 4)` with row sums equal to `1.0`.
- **Option B (Correct):** Scikit-learn sorts string target labels alphabetically (`'High'`, `'Low'`, `'Medium'`, `'None'`) in `classes_`.
- **Option C (Correct):** Softmax / multinomial Logistic Regression treats all `K` classes as distinct categories with separate linear boundaries, without imposing ordinal spacing.
- **Option D (Incorrect):** `LogisticRegression` supports any finite number of classes `K ≥ 2`.

</details>

---

### 67. Question

A student creates a synthetic dataset where `y` contains only `0`s (`y_train` has `0` positive examples).

What happens when calling `LogisticRegression().fit(X_train, y_train)` on a target with only one unique class?

- [ ] **A.** Scikit-learn raises a `ValueError` stating the solver needs samples of at least `2` classes in the data (`y_train`), whereas only `1` class is present.
- [ ] **B.** `LogisticRegression` automatically invents synthetic `1`s to balance the dataset.
- [ ] **C.** `predict_proba()` returns a `(n_samples, 2)` array filled with `[0.5, 0.5]`.
- [ ] **D.** The model switches silently to `LinearRegression` and fits `0` everywhere.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Logistic Regression requires at least two distinct classes in `y_train` to define a classification boundary; a single-class `y_train` raises `ValueError: This solver needs samples of at least 2 classes in the data, but the data contains only one class`.
- **Option B (Incorrect):** Scikit-learn never fabricates synthetic target labels.
- **Option C (Incorrect):** `.fit()` fails before `.predict_proba()` can ever be called.
- **Option D (Incorrect):** Scikit-learn never switches estimator classes automatically.

</details>

---

### 68. Question

In the Pre-Read e-commerce dataset, visitor `X_test_reset.iloc[2]` has `P(convert) = 0.1969`, while visitor `X_test_reset.iloc[1]` has `P(convert) = 0.6207`.

Under which threshold(s) from `[0.15, 0.30, 0.50, 0.70]` do BOTH visitors receive the same predicted class label?

- [ ] **A.** At `0.15` (both predicted `1`) and at `0.70` (both predicted `0`).
- [ ] **B.** At `0.30` and `0.50` (both predicted `1`).
- [ ] **C.** Only at `0.50`.
- [ ] **D.** Never — because `0.1969 ≠ 0.6207`, their predicted labels can never match.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** At `t = 0.15`, both `0.1969 ≥ 0.15` and `0.6207 ≥ 0.15`, so both predict `1`. At `t = 0.70`, both `0.1969 < 0.70` and `0.6207 < 0.70`, so both predict `0`. (At `0.30` and `0.50`, they diverge: `0` vs `1`.)
- **Option B (Incorrect):** At `0.30` and `0.50`, `0.1969` is below the threshold (`0`) while `0.6207` is above (`1`).
- **Option C (Incorrect):** At `0.50`, their predictions differ (`0` vs `1`).
- **Option D (Incorrect):** Thresholding maps continuous intervals to the same discrete class whenever both values fall on the same side of the cutoff.

</details>

---

### 69. Question

An analyst is exploring `video_summary.md` recommendations for improving a baseline loan-approval model (`age`, `income_k`, `credit_score`, `loan_amount_k`, `employment_type`).

Which follow-up experiments are directly aligned with the lecture and notes?

- [ ] **A.** Encode `employment_type` using one-hot encoding, retrain `LogisticRegression`, and compare its coefficients and `predict_proba()` outputs against the numeric-only baseline.
- [ ] **B.** Experiment with custom thresholds on `predict_proba()` outputs to optimize business trade-offs between false positives and false negatives.
- [ ] **C.** Practice on Kaggle classification datasets using the same `train_test_split(..., stratify=y)` and `LogisticRegression` workflow.
- [ ] **D.** Add `application_id` back into `X` to boost test accuracy on unseen future applicants.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Explicitly suggested in the Notes: bring `employment_type` in with one-hot encoding, retrain, and compare coefficients/probabilities against the baseline.
- **Option B (Correct):** Highlighted in `video_summary.md`: use probability predictions for threshold optimization.
- **Option C (Correct):** Recommended in both the Notes and `video_summary.md`: apply the workflow to public Kaggle classification datasets.
- **Option D (Incorrect):** Both Notes and Pre-Read emphasize dropping unique IDs like `application_id` because they carry no predictive signal.

</details>

---

### 70. Question

A team compares two probability outputs on the same binary test set (`y_test`):
- Sample 1 (`y = 1`): Model predicts `P(1) = 0.99`
- Sample 2 (`y = 1`): Model predicts `P(1) = 0.51`

Which statements correctly compare accuracy vs log-loss (binary cross-entropy) on these two samples at threshold `0.5`?

- [ ] **A.** Both samples are classified correctly as `1` at threshold `0.5` (contributing equally to `100%` accuracy).
- [ ] **B.** Sample 1 has near-zero log-loss (`-ln(0.99) ≈ 0.0101`), whereas Sample 2 has much larger log-loss (`-ln(0.51) ≈ 0.6733`) because it was barely confident.
- [ ] **C.** Sample 2 has lower log-loss than Sample 1 because `0.51` is closer to the `0.5` decision boundary.
- [ ] **D.** Log-loss rewards confident correct probability estimates, whereas accuracy only checks which side of `0.5` the probability landed on.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Since both `0.99 ≥ 0.5` and `0.51 ≥ 0.5`, both yield label `1`, matching `y = 1`.
- **Option B (Correct):** `-ln(0.99) ≈ 0.0101` vs `-ln(0.51) ≈ 0.6733`; log-loss heavily rewards high probability on the true class.
- **Option C (Incorrect):** Being near `0.5` on a true `1` is uncertain, producing much *higher* log-loss (`0.6733 > 0.0101`).
- **Option D (Correct):** This is a fundamental distinction between thresholded accuracy and probabilistic log-loss (which Logistic Regression minimizes during `.fit()`).

</details>

---

### 71. Question

Inspect the following code and exact output from `Logistic_Regression.ipynb`:

```python
df = pd.read_csv('/content/loan_applications.csv')
X = df[['age', 'income_k', 'credit_score', 'loan_amount_k']]
y = df['approved']
y.value_counts()
```

```rust
approved
0    16
1    14
Name: count, dtype: int64
```

What does `len(df)` equal, and why was `16/14` (`1.142857...`) computed in the next notebook cell?

- [ ] **A.** `len(df)` is `30`, and `16/14` checks the class ratio (`~1.14 : 1`), confirming the dataset is nearly balanced rather than severely imbalanced.
- [ ] **B.** `len(df)` is `16`, and `16/14` computes the test accuracy of `LogisticRegression`.
- [ ] **C.** `len(df)` is `30`, and `16/14` computes the sigmoid of `z = 16`.
- [ ] **D.** `len(df)` is `14`, and `16/14` converts `approved` into `1` and `0`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `16 + 14 = 30` total loan applications (`indices 0..29` in cell 9–10). Dividing `16 / 14 = 1.142857` inspects the ratio of rejected (`0`) to approved (`1`) applications to check class balance.
- **Option B (Incorrect):** `16` is the count of class `0` only, and `16/14` is computed before any model is even imported.
- **Option C (Incorrect):** `16/14 > 1`, whereas sigmoid outputs never exceed `1`.
- **Option D (Incorrect):** `14` is the count of class `1` only.

</details>

---

### 72. Question

Examine cells 13–19 of `Logistic_Regression.ipynb`:

```python
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)
lr = LinearRegression()
lr.fit(X_train, y_train)
print(lr.predict(X_test))
```

```rust
[-0.03454129  1.00285442 -0.10020387  1.14504082  1.07394762  0.05926427]
```

Which statements accurately trace this execution?

- [ ] **A.** `X_train` has `24` rows (`80%` of `30`) and `X_test` has `6` rows (`20%` of `30`), so `lr.predict(X_test)` outputs `6` predictions.
- [ ] **B.** `5` out of the `6` `LinearRegression` predictions fall strictly outside `[0, 1]` (`-0.0345`, `1.0029`, `-0.1002`, `1.1450`, `1.0739`), illustrating why Linear Regression fails as a probability estimator.
- [ ] **C.** Because `stratify=y` was used on `16` zeros and `14` ones, `y_test` contains exactly `3` zeros and `3` ones (`[0, 1, 0, 1, 1, 0]`).
- [ ] **D.** The output `-0.10020387` proves `LinearRegression` threw a `ConvergenceWarning`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `0.8 × 30 = 24` training rows and `0.2 × 30 = 6` test rows, producing a 6-element prediction array.
- **Option B (Correct):** Only `0.05926427` lies in `[0, 1]`; the other `5` values (`-0.0345`, `1.0029`, `-0.1002`, `1.1450`, `1.0739`) are `< 0` or `> 1`, directly motivating Logistic Regression.
- **Option C (Correct):** `y_test` in cell 19 is `[0, 1, 0, 1, 1, 0]` (`3` zeros and `3` ones, matching `~53%/47%` split).
- **Option D (Incorrect):** `LinearRegression` uses closed-form/SVD OLS and never issues `ConvergenceWarning`; `-0.1002` is simply an unbounded linear prediction.

</details>

---

### 73. Question

Look at cell 27 of `Logistic_Regression.ipynb`:

```python
for feature, coef in zip(X.columns, model.coef_[0]):
    print(f"{feature}:,{coef}")
print(f"Intercept:{model.intercept_[0]}")
```

```rust
age:,0.010270834665100724
income_k:,0.20284812388022877
credit_score:,-0.08922198570051834
loan_amount_k:,0.2091623137131487
Intercept:-0.0024215166603822513
```

What happens if a student modifies line 1 to `zip(X.columns, model.coef_)` (removing `[0]`) and `model.intercept_` (removing `[0]`)?

- [ ] **A.** The `for` loop executes only **once**, binding `feature` to `'age'` and `coef` to the entire 1D array of `4` coefficients, and `Intercept:` prints `[ -0.00242152 ]` in square brackets.
- [ ] **B.** Python raises a `ValueError` inside `zip()` because `model.coef_` has 4 rows.
- [ ] **C.** Nothing changes; `model.coef_` and `model.coef_[0]` have the identical shape `(4,)`.
- [ ] **D.** The loop prints all `4` features in reverse order starting from `loan_amount_k`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `model.coef_` has shape `(1, 4)` (1 row of 4 weights), so `zip(X.columns, model.coef_)` stops at the shorter iterable (`1` row), pairing `'age'` with all 4 coefficients and skipping `'income_k'`, `'credit_score'`, and `'loan_amount_k'`. Meanwhile `model.intercept_` is a 1D array of shape `(1,)`, printing with brackets.
- **Option B (Incorrect):** `zip()` silently stops at the length of the shortest iterable (`1`); it does not raise an error.
- **Option C (Incorrect):** `model.coef_` is 2D `(1, 4)`, while `model.coef_[0]` is 1D `(4,)`.
- **Option D (Incorrect):** Neither `model.coef_` nor `zip` reverses feature order.

</details>

---

### 74. Question

Inspect cells 28–31 of `Logistic_Regression.ipynb`:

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

Which statements accurately trace `probabilities` and `model.predict(X_test)` on these 6 test applicants?

- [ ] **A.** `probabilities.shape` is `(6, 2)`, and `type(probabilities)` is `numpy.ndarray`.
- [ ] **B.** `model.predict(X_test)` outputs `array([0, 1, 0, 1, 1, 0])`, matching `y_test` (`[0, 1, 0, 1, 1, 0]`) for `model.score(X_test, y_test) == 1.0`.
- [ ] **C.** In row `0`, `P(approved = 1)` is `9.98191649e-01` (`≈ 99.8%`), so applicant `0` is predicted as `1`.
- [ ] **D.** Summing row `0` (`9.98191649e-01 + 1.80835093e-03`) equals `~1.0`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Cell 29 prints `numpy.ndarray`, and 6 test rows × 2 classes gives shape `(6, 2)`.
- **Option B (Correct):** Rows with `P(1) > 0.5` are indices `1, 3, 4`, giving `[0, 1, 0, 1, 1, 0]`, matching `y_test` identically (`1.0` accuracy in cell 26).
- **Option C (Incorrect):** Column `0` is `P(class 0)` (`rejected`), and column `1` is `P(class 1)` (`approved`). Thus row `0` has `P(approved = 1) = 1.808e-03 ≈ 0.0018`, predicting `0`.
- **Option D (Correct):** Cell 31 explicitly verifies `9.98191649e-01 + 1.80835093e-03 = 0.99999999993 ≈ 1.0`.

</details>

---

### 75. Question

Examine the Pre-Read code snippet from Section C:

```python
X_test_reset = X_test.reset_index(drop=True)
for i in range(5):
    print(X_test_reset.iloc[i].to_dict(), "-> P(convert)=", round(probs[i][1], 4))
```

Why is `.reset_index(drop=True)` called on `X_test` before looping `for i in range(5)`?

- [ ] **A.** After `train_test_split`, `X_test` retains its original scattered row indices from `df`; calling `.reset_index(drop=True)` renumbers them `0, 1, 2, ...` cleanly (and ensures `iloc[i]` and any positional index align with `probs[i]`), without inserting the old index as a new column.
- [ ] **B.** Without `.reset_index(drop=True)`, `probs[i][1]` raises a `KeyError`.
- [ ] **C.** `.reset_index(drop=True)` sorts `X_test` rows by descending `P(convert)`.
- [ ] **D.** Without `drop=True`, `X_test` drops all feature columns instead of the index.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `train_test_split` preserves original DataFrame index labels (e.g., `[23, 9, 11, ...]`). `reset_index(drop=True)` resets index labels to `0, 1, 2, ...` cleanly without adding an `'index'` column, keeping positional alignment with NumPy array `probs[i]` crystal clear.
- **Option B (Incorrect):** `probs` is a NumPy `ndarray` indexed positionally (`0..4`), so `probs[i][1]` wouldn't raise `KeyError`, though label-based `loc[i]` on `X_test` would fail without resetting.
- **Option C (Incorrect):** `reset_index` preserves existing row order; it does not sort.
- **Option D (Incorrect):** Omitting `drop=True` inserts the old index as an extra column named `'index'`; it does not drop features.

</details>

---

### 76. Question

Examine this verification snippet from Section C of the Pre-Read:

```python
import numpy as np

first_row = X_test.iloc[0].values
z_manual = np.dot(model.coef_[0], first_row) + model.intercept_[0]
sigmoid_manual = 1 / (1 + np.exp(-z_manual))

print(round(z_manual, 6), round(sigmoid_manual, 6), round(probs[0][1], 6))
```

```rust
0.850793 0.700734 0.700734
```

Why do `sigmoid_manual` and `probs[0][1]` match exactly?

- [ ] **A.** Because `LogisticRegression` computes `z = w·x + b` using `coef_[0]` and `intercept_[0]` and applies `1 / (1 + e⁻ᶻ)` internally to produce column `1` of `predict_proba()`.
- [ ] **B.** Because `np.dot()` automatically applies the sigmoid function before adding `intercept_[0]`.
- [ ] **C.** Because `probs[0][1]` stores `z_manual` whenever `z_manual < 1`.
- [ ] **D.** Because `X_test.iloc[0]` is identical to `model.coef_[0]`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `probs[0][1]` is literally `σ(w·x₀ + b)` where `w = model.coef_[0]` and `b = model.intercept_[0]`.
- **Option B (Incorrect):** `np.dot()` computes only the inner product `∑ wᵢxᵢ`; sigmoid is computed explicitly by `1 / (1 + np.exp(-z_manual))`.
- **Option C (Incorrect):** Notice `z_manual` is `0.850793` while `probs[0][1]` is `0.700734` — they are distinct values.
- **Option D (Incorrect):** `X_test.iloc[0]` is a feature row (`[12.7, 4.0, 40.0, 1.0]`), not the learned weights.

</details>

---

### 77. Question

Inspect these two lines from Pre-Read Section D:

```python
preds_default = model.predict(X_test)
preds_manual = (model.predict_proba(X_test)[:, 1] >= 0.5).astype(int)
```

What does `[:, 1]` select in `model.predict_proba(X_test)[:, 1]`, and what does `.astype(int)` convert?

- [ ] **A.** `[:, 1]` selects all rows from column index `1` (the probability of class `1`), and `.astype(int)` converts the Boolean array (`True`/`False`) into integers `1` and `0`.
- [ ] **B.** `[:, 1]` selects only row `1` across all columns, and `.astype(int)` rounds probabilities to `0` or `1` without thresholding.
- [ ] **C.** `[:, 1]` selects column `0` (`P(class 0)`), and `.astype(int)` converts labels to strings.
- [ ] **D.** `[:, 1]` computes `1 - P(class 1)` for every row.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In NumPy 2D slicing, `:` means all rows and `1` selects column `1` (`P(class 1)`). Comparing `>= 0.5` yields Booleans (`True`/`False`), which `.astype(int)` turns into `1`/`0`.
- **Option B (Incorrect):** Row `1` across all columns would be `[1, :]`, not `[:, 1]`.
- **Option C (Incorrect):** Column `0` is index `0`, not `1`, and `.astype(int)` produces integers, not strings.
- **Option D (Incorrect):** `1 - P(class 1)` is column `0` (`[:, 0]`), not column `1`.

</details>

---

### 78. Question

Look closely at line 4 of the threshold-sweep snippet from Pre-Read Section D:

```python
for thresh in [0.3, 0.5, 0.7]:
    preds_thresh = (probs[:, 1] >= thresh).astype(int)
    n_pos = preds_thresh.sum()
    acc_t = (preds_thresh == y_test.values).mean()
    print(f"Threshold {thresh}: positives={n_pos}/{len(preds_thresh)}, accuracy={acc_t:.4f}")
```

What do `preds_thresh.sum()` and `(preds_thresh == y_test.values).mean()` compute respectively?

- [ ] **A.** `preds_thresh.sum()` counts how many test rows were predicted as `1` (positive), and `(preds_thresh == y_test.values).mean()` computes the fraction of correct predictions (accuracy).
- [ ] **B.** `preds_thresh.sum()` sums the raw probabilities `probs[:, 1]`, and `.mean()` computes log-loss.
- [ ] **C.** `preds_thresh.sum()` counts true positives only, and `.mean()` computes R².
- [ ] **D.** `preds_thresh.sum()` counts false alarms, and `.mean()` computes the average threshold.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Since `preds_thresh` consists of `0`s and `1`s, `.sum()` equals the total count of `1` predictions (`29`, `18`, `6` in the Pre-Read output). Comparing `preds_thresh == y_test.values` gives `True`/`False` (`1`/`0`), whose `.mean()` equals exact classification accuracy.
- **Option B (Incorrect):** `preds_thresh` is already thresholded to integers `0`/`1`, not raw probabilities.
- **Option C (Incorrect):** `.sum()` counts *all* predicted positives (TP + FP), regardless of `y_test`, and `.mean()` of equality checks is accuracy, not R².
- **Option D (Incorrect):** `.sum()` includes both true positives and false positives.

</details>

---

### 79. Question

Inspect the multiclass output code from Pre-Read Section E:

```python
probs_multi = model_multi.predict_proba(Xm_test)
print(model_multi.classes_)
print(dict(zip(model_multi.classes_, probs_multi[1].round(4))))
```

```rust
['budget' 'mid' 'premium']
{'budget': 0.0032, 'mid': 0.9968, 'premium': 0.0}
```

Which statements accurately trace this code?

- [ ] **A.** `probs_multi[1]` inspects the **second** test row (index `1`), not the first test row (index `0`).
- [ ] **B.** `model_multi.predict(Xm_test)[1]` returns `'mid'`.
- [ ] **C.** Calling `probs_multi.shape` returns `(len(Xm_test), 3)`.
- [ ] **D.** The dictionary keys are ordered by decreasing probability because `zip()` sorts by value.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Zero-based indexing means `probs_multi[1]` is the second test observation.
- **Option B (Correct):** `'mid'` has probability `0.9968`, the maximum across the three classes, so `.predict()` returns `'mid'`.
- **Option C (Correct):** `Xm_test` rows × `3` classes gives shape `(len(Xm_test), 3)`.
- **Option D (Incorrect):** `zip()` pairs keys in the exact sorted order of `model_multi.classes_` (`'budget'`, `'mid'`, `'premium'`), not sorted by probability.

</details>

---

### 80. Question

In `Logistic_Regression.ipynb`, cells 6–8 extract `X` and `y` from `df`:

```python
X = df[['age', 'income_k', 'credit_score', 'loan_amount_k']]
y = df['approved']
```

Suppose a beginner forgets the double brackets when building a single-feature model and writes `X = df['credit_score']` instead of `X = df[['credit_score']]`, then calls `model.fit(X, y)`.

What error does scikit-learn raise and why?

- [ ] **A.** `ValueError: Expected 2D array, got 1D array instead` because `df['credit_score']` is a 1D pandas `Series`, whereas `.fit()` requires a 2D feature matrix `(n_samples, n_features)`.
- [ ] **B.** `KeyError: 'credit_score'` because single brackets only index rows in pandas.
- [ ] **C.** `TypeError` because `y = df['approved']` must also be 2D (`df[['approved']]`).
- [ ] **D.** No error occurs; `LogisticRegression` automatically reshapes 1D `X` into `(n_samples, 1)`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Double brackets `df[['credit_score']]` return a 2D `DataFrame` `(30, 1)`, whereas single brackets `df['credit_score']` return a 1D `Series` `(30,)`, triggering scikit-learn's `Expected 2D array, got 1D array instead` error.
- **Option B (Incorrect):** `df['credit_score']` is valid pandas column selection; it simply returns a 1D `Series` rather than a 2D `DataFrame`.
- **Option C (Incorrect):** `y` is *supposed* to be 1D (`df['approved']`).
- **Option D (Incorrect):** Scikit-learn strictly refuses to guess whether a 1D `X` represents 1 sample with `n` features or `n` samples with 1 feature.

</details>

---

### 81. Question

Look at the exact notebook output for `y_test` in cell 19 of `Logistic_Regression.ipynb`:

```rust
23    0
9     1
11    0
3     1
16    1
6     0
Name: approved, dtype: int64
```

Which original rows from `df` are placed into `X_test` in positions `0` through `5`, and what is `X_test.iloc[1]['credit_score']`?

- [ ] **A.** Original `df` row indices `[23, 9, 11, 3, 16, 6]`; at position `1` (row `9`), `credit_score` is `800`.
- [ ] **B.** Original `df` row indices `[0, 1, 2, 3, 4, 5]`; at position `1`, `credit_score` is `780`.
- [ ] **C.** Original `df` row indices `[23, 9, 11, 3, 16, 6]`; at position `1`, `credit_score` is `625`.
- [ ] **D.** `X_test` cannot be indexed with `.iloc[1]` because its index starts at `23`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `y_test` shows the original index labels `[23, 9, 11, 3, 16, 6]`. Position `1` in `X_test` corresponds to `df` row `9` (`age=54, income_k=110, credit_score=800, loan_amount_k=330, approved=1`).
- **Option B (Incorrect):** `train_test_split` shuffles rows before splitting; indices are `[23, 9, 11, 3, 16, 6]`, not `0..5`.
- **Option C (Incorrect):** `625` is the `credit_score` of row `23` (position `0`), not row `9` (position `1`).
- **Option D (Incorrect):** `.iloc[1]` uses 0-based *positional* indexing (`1`), which works regardless of index labels (`9`).

</details>

---

### 82. Question

A student tries to replicate Pre-Read Section C's manual sigmoid check in Python and writes:

```python
z_manual = 0.850793
sigmoid_buggy = 1 / 1 + np.exp(-z_manual)
print(round(sigmoid_buggy, 6))
```

What does this buggy code print, and why?

- [ ] **A.** It prints `1.427076` (greater than `1`!) because division `/` has higher precedence than `+`, evaluating `(1 / 1) + np.exp(-z_manual)` instead of `1 / (1 + np.exp(-z_manual))`.
- [ ] **B.** It prints `0.700734` because NumPy groups `1 + np.exp(...)` before dividing automatically.
- [ ] **C.** It prints `0.572924` because `1 / 1` cancels out `np.exp(-z_manual)`.
- [ ] **D.** It raises a `ZeroDivisionError`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Without parentheses around `(1 + np.exp(-z_manual))`, Python computes `(1 / 1) + e^(-0.850793) = 1 + 0.427076 = 1.427076`, breaking the `[0, 1]` probability bound!
- **Option B (Incorrect):** Python operator precedence always evaluates `/` before `+`.
- **Option C (Incorrect):** `1 + 0.427076 = 1.427076`, not `0.572924`.
- **Option D (Incorrect):** Dividing `1 / 1` is `1.0`, never division by zero.

</details>

---

### 83. Question

A student wants to check test accuracy after training `model = LogisticRegression().fit(X_train, y_train)` and writes:

```python
preds = model.predict(X_test)
acc = model.score(y_test, preds)
```

What goes wrong when calling `model.score(y_test, preds)`?

- [ ] **A.** `model.score(X, y)` expects feature matrix `X_test` (2D) as its first argument and true labels `y_test` as its second argument; passing 1D `y_test` as `X` triggers a `ValueError` (Expected 2D array, got 1D array instead).
- [ ] **B.** `model.score(y_test, preds)` works identically to `accuracy_score(y_test, preds)`.
- [ ] **C.** `model.score(y_test, preds)` returns the R² score instead of accuracy.
- [ ] **D.** `model.score(y_test, preds)` returns `0.5` automatically.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Classifier `.score(X_test, y_test)` internally calls `self.predict(X)` on its first argument and compares it against `y`. Passing `y_test` (a 1D Series) as the first argument fails the 2D feature shape check (`sklearn.metrics.accuracy_score(y_test, preds)` is the function that compares `y_true` and `y_pred`).
- **Option B (Incorrect):** `accuracy_score` takes `(y_true, y_pred)`, whereas `model.score` takes `(X, y)`.
- **Option C (Incorrect):** `LogisticRegression.score` never computes R².
- **Option D (Incorrect):** It raises a `ValueError`, never returning `0.5`.

</details>

---

### 84. Question

Compare the outputs of `model.predict(X_test)` and `model.predict_proba(X_test)` on the `6`-row test set in `Logistic_Regression.ipynb`.

Which statements about their shapes, types, and values are correct?

- [ ] **A.** `model.predict(X_test)` returns a 1D `numpy.ndarray` of shape `(6,)` with integer class labels (`array([0, 1, 0, 1, 1, 0])`).
- [ ] **B.** `model.predict_proba(X_test)` returns a 2D `numpy.ndarray` of shape `(6, 2)` with floating-point probabilities.
- [ ] **C.** `model.predict(X_test)` equals `np.argmax(model.predict_proba(X_test), axis=1)` when `model.classes_` is `[0, 1]`.
- [ ] **D.** `model.predict_proba(X_test)` returns a Python dictionary mapping each row index to `[P(0), P(1)]`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Cell 24 outputs `array([0, 1, 0, 1, 1, 0])`, a 1D NumPy array of shape `(6,)`.
- **Option B (Correct):** Cells 29–30 show `type(probabilities)` is `numpy.ndarray` and its shape is `(6, 2)` floats.
- **Option C (Correct):** Because `classes_` is `[0, 1]`, taking `argmax` across axis `1` gives `0` or `1`, matching `.predict()`.
- **Option D (Incorrect):** `predict_proba` always returns a 2D `numpy.ndarray`, not a dictionary.

</details>

---

### 85. Question

A developer mistakenly passes `stratify=X` instead of `stratify=y` into `train_test_split`:

```python
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=X
)
```

Why does this raise a `ValueError` on `loan_applications.csv`?

- [ ] **A.** `stratify` expects the target class vector `y` (`0` and `1`), not the continuous feature matrix `X`; treating each unique row of `X` as a class leaves groups with only `1` member, which cannot be split across train and test.
- [ ] **B.** `train_test_split` only supports `stratify` when `test_size=0.5`.
- [ ] **C.** `stratify=X` tries to scale `X` using `StandardScaler` without fitting first.
- [ ] **D.** `X` has `4` columns, and `stratify` requires at least `5` columns.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Passing `X` to `stratify` treats every distinct feature combination as a separate stratum; since nearly every applicant is unique (`count = 1 < 2`), scikit-learn raises `ValueError: The least populated classes in y have only 1 member, which is too few`.
- **Option B (Incorrect):** `stratify=y` works with `test_size=0.2` (as used in both the notebook and Pre-Read).
- **Option C (Incorrect):** `stratify` performs stratified sampling, never feature scaling.
- **Option D (Incorrect):** `stratify` normally receives a 1D label array `y`, not a multi-column matrix.

</details>

---

### 86. Question

In `Logistic_Regression.ipynb`, cell 32 shows `df` has `7` columns:
`['applicant_id', 'age', 'income_k', 'credit_score', 'employment_type', 'loan_amount_k', 'approved']`
where `employment_type` has `4` unique categories (`'Salaried'`, `'Self-employed'`, `'Student'`, `'Retired'`).

Suppose you run:

```python
X_enc = pd.get_dummies(df.drop(columns=['applicant_id', 'approved']), drop_first=True)
model = LogisticRegression(max_iter=1000).fit(X_enc, df['approved'])
print(model.coef_.shape)
```

What is printed by `print(model.coef_.shape)`?

- [ ] **A.** `(1, 7)`
- [ ] **B.** `(1, 8)`
- [ ] **C.** `(2, 7)`
- [ ] **D.** `(7, 1)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Dropping `applicant_id` and `approved` leaves `4` numeric columns (`age`, `income_k`, `credit_score`, `loan_amount_k`) plus `employment_type`. With `4` categories and `drop_first=True`, `pd.get_dummies` produces `4 - 1 = 3` dummy columns, for `4 + 3 = 7` total features. Binary `LogisticRegression.coef_` has shape `(1, n_features) = (1, 7)`.
- **Option B (Incorrect):** `(1, 8)` would occur with `drop_first=False` (`4 + 4 = 8` features).
- **Option C (Incorrect):** Binary `LogisticRegression` stores `1` row in `coef_`, not `2`.
- **Option D (Incorrect):** `(7, 1)` swaps rows (`1`) and columns (`7`).

</details>

---

### 87. Question

A student writes custom threshold code for binary classification (`0` = rejected, `1` = approved):

```python
probs = model.predict_proba(X_test)
preds_bug = (probs[:, 0] >= 0.7).astype(int)
```

What logical bug did the student introduce?

- [ ] **A.** `probs[:, 0]` is `P(class 0 = rejected)`, not `P(class 1 = approved)`, so labeling `1` whenever `P(rejected) >= 0.7` flags strongly *rejected* applicants as approved!
- [ ] **B.** `probs[:, 0]` raises an `IndexError` because NumPy arrays are 1-indexed.
- [ ] **C.** `>= 0.7` is invalid syntax in NumPy arrays.
- [ ] **D.** `.astype(int)` converts `True` to `-1` and `False` to `0`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Column `0` is `P(class 0)` (`rejected`). Checking `probs[:, 0] >= 0.7` assigns `1` (`approved`) precisely when the model is `≥ 70%` sure the applicant should be *rejected* — inverting the model's decisions! It should be `probs[:, 1] >= 0.7`.
- **Option B (Incorrect):** NumPy arrays are 0-indexed, so column `0` is valid.
- **Option C (Incorrect):** Elementwise array comparison `>= 0.7` is standard vectorized NumPy.
- **Option D (Incorrect):** `True.astype(int)` is `1` and `False.astype(int)` is `0`.

</details>

---

### 88. Question

After fitting `model = LogisticRegression().fit(X_train, y_train)` on a binary dataset, you run:

```python
z_vals = model.decision_function(X_test)
probs_1 = model.predict_proba(X_test)[:, 1]
```

Which mathematical identity connects `z_vals` and `probs_1` for every row `i`?

- [ ] **A.** `probs_1[i] == 1 / (1 + np.exp(-z_vals[i]))`, because `decision_function()` returns the raw linear score `z = w·x + b`.
- [ ] **B.** `z_vals[i] == 1 / (1 + np.exp(-probs_1[i]))`.
- [ ] **C.** `probs_1[i] == z_vals[i] ** 2`.
- [ ] **D.** `z_vals[i] + probs_1[i] == 1.0`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `model.decision_function(X_test)` computes `X_test @ model.coef_[0] + model.intercept_[0]`, i.e., `z`, and `predict_proba(X_test)[:, 1]` is `σ(z) = 1 / (1 + e⁻ᶻ)`.
- **Option B (Incorrect):** This reverses `z` and `p`; `z = ln(p / (1 - p))`, not `σ(p)`.
- **Option C (Incorrect):** Probabilities are obtained via sigmoid, not squaring `z`.
- **Option D (Incorrect):** `P(0) + P(1) = 1`, whereas `z` can be any real number (e.g., `+25` or `-25`).

</details>

---

### 89. Question

An engineer builds a scikit-learn `Pipeline`:

```python
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

pipe = Pipeline([
    ("scaler", StandardScaler()),
    ("clf", LogisticRegression())
])
pipe.fit(X_train, y_train)
```

Later, they try to inspect learned weights using `print(pipe.coef_[0])`.

What happens and how should the coefficients be accessed?

- [ ] **A.** `pipe.coef_` raises `AttributeError: 'Pipeline' object has no attribute 'coef_'`; coefficients must be accessed via `pipe.named_steps["clf"].coef_[0]` (or `pipe[-1].coef_[0]`).
- [ ] **B.** `pipe.coef_[0]` prints the `StandardScaler` means instead of the `LogisticRegression` weights.
- [ ] **C.** `Pipeline` blocks coefficient inspection completely for security reasons.
- [ ] **D.** `pipe.coef_[0]` works directly without error because `Pipeline` exposes all attributes of its last step.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `Pipeline` delegates estimator methods (`fit`, `predict`, `predict_proba`, `score`) to the final step, but does *not* expose fitted attributes like `.coef_` directly on `pipe`; you index `pipe.named_steps["clf"].coef_[0]` (or `pipe[-1].coef_[0]`).
- **Option B (Incorrect):** `StandardScaler` stores `.mean_` and `.scale_`, not `.coef_`, and `pipe.coef_` raises `AttributeError`.
- **Option C (Incorrect):** Step attributes are fully accessible via `named_steps` or indexing `pipe[-1]`.
- **Option D (Incorrect):** `Pipeline` does not mirror `.coef_` onto the outer `Pipeline` object.

</details>

---

### 90. Question

Consider a multiclass problem with `3` classes and unscaled features spanning `0.01` to `50,000`. You run:

```python
m1 = LogisticRegression(max_iter=10)
m1.fit(X_train, y_train)
```

What is the expected outcome?

- [ ] **A.** Optimization almost certainly hits the `10`-iteration cap early, raising a `ConvergenceWarning`, while `m1` remains usable for `.predict()` (though likely suboptimal).
- [ ] **B.** `m1.fit()` refuses to run unless `max_iter >= 100`.
- [ ] **C.** `m1.fit()` automatically increases `max_iter` to `1000` behind the scenes so no warning is printed.
- [ ] **D.** `m1.score(X_test, y_test)` automatically equals `1.0`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** On unscaled multiclass data, `10` L-BFGS steps are far too few to reach the convergence tolerance, triggering `ConvergenceWarning` while still storing the partially converged weights.
- **Option B (Incorrect):** Any positive integer `max_iter` (even `10`) is accepted.
- **Option C (Incorrect):** Scikit-learn strictly respects the user's `max_iter` limit and warns rather than silently raising it.
- **Option D (Incorrect):** Stopping optimization early usually hurts model quality rather than yielding `1.0` accuracy.

</details>

---

### 91. Question

Given `probs = model.predict_proba(X_test)` from `Logistic_Regression.ipynb` (`shape == (6, 2)`):

```rust
array([[9.98191649e-01, 1.80835093e-03],
       [1.23589294e-09, 9.99999999e-01],
       [9.99895542e-01, 1.04458157e-04],
       [6.30362429e-12, 1.00000000e+00],
       [8.82645068e-11, 1.00000000e+00],
       [9.99092881e-01, 9.07118638e-04]])
```

Which expression extracts `[1.80835093e-03, 9.99999999e-01, 1.04458157e-04, 1.00000000e+00, 1.00000000e+00, 9.07118638e-04]` (all `6` `P(approved)` values)?

- [ ] **A.** `probs[:, 1]`
- [ ] **B.** `probs[1, :]`
- [ ] **C.** `probs[0][1]`
- [ ] **D.** `probs[:, 0]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `probs[:, 1]` selects all `6` rows in column `1` (`P(class 1)`).
- **Option B (Incorrect):** `probs[1, :]` returns only row `1` (`[1.23589294e-09, 9.99999999e-01]`).
- **Option C (Incorrect):** `probs[0][1]` returns a single scalar (`1.80835093e-03`), not all `6` values.
- **Option D (Incorrect):** `probs[:, 0]` returns column `0` (`P(class 0)`).

</details>

---

### 92. Question

In `Logistic_Regression.ipynb`, the full dataset has `30` rows (`16` class `0`, `14` class `1`), split with:

```python
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)
```

We know `y_test` has `3` zeros and `3` ones (`6` rows total).

What are the exact class counts in `y_train.value_counts()`?

- [ ] **A.** `0: 13`, `1: 11` (total `24` rows)
- [ ] **B.** `0: 12`, `1: 12` (total `24` rows)
- [ ] **C.** `0: 14`, `1: 10` (total `24` rows)
- [ ] **D.** `0: 16`, `1: 14` (total `30` rows)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Total class `0` is `16`, minus `3` in `y_test` leaves `13` in `y_train`. Total class `1` is `14`, minus `3` in `y_test` leaves `11` in `y_train` (`13 + 11 = 24`).
- **Option B (Incorrect):** `12 + 3 = 15 ≠ 16` and `12 + 3 = 15 ≠ 14`.
- **Option C (Incorrect):** `14 + 3 = 17 ≠ 16`.
- **Option D (Incorrect):** `30` rows is the full unsplit dataset before `train_test_split`.

</details>

---

### 93. Question

A developer scales `X_train` before training, but forgets to scale `X_test` before predicting:

```python
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
model = LogisticRegression().fit(X_train_scaled, y_train)

preds = model.predict(X_test)  # Bug: X_test is NOT scaled!
```

What happens when `model.predict(X_test)` runs on the loan-approval dataset (`credit_score ~ 600–820`, `income_k ~ 24–140`)?

- [ ] **A.** `model.predict(X_test)` runs without crashing (if `X_test` has `4` columns) and produces badly distorted predictions because weights learned on standardized features (`~[-2, +2]`) are multiplied directly against raw unscaled numbers (`~600–820`).
- [ ] **B.** `LogisticRegression` remembers the `StandardScaler` automatically and scales `X_test` behind the scenes.
- [ ] **C.** Scikit-learn raises a `ScalingMismatchError`.
- [ ] **D.** `predict()` returns `0.5` for every row of `X_test`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `model` itself has no reference to `scaler` (unless wrapped in a `Pipeline`), so it silently multiplies standardized-scale coefficients by raw `credit_score` (`~700`) and `loan_amount_k` (`~250`), corrupting `z` and predictions!
- **Option B (Incorrect):** Standalone `LogisticRegression` knows nothing about `scaler`; only a `Pipeline` chains transforms automatically.
- **Option C (Incorrect):** No `ScalingMismatchError` exists in scikit-learn (though a `UserWarning` about feature names may appear if `X_train_scaled` was a NumPy array and `X_test` is a DataFrame).
- **Option D (Incorrect):** Extreme distorted `z` values push `σ(z)` toward `0` or `1`, not `0.5`.

</details>

---

### 94. Question

A data scientist compares two configurations on the exact same dataset:
- `m_with = LogisticRegression(fit_intercept=True).fit(X_train, y_train)`
- `m_no = LogisticRegression(fit_intercept=False).fit(X_train, y_train)`

What does `m_no.intercept_` equal, and what geometric restriction does `fit_intercept=False` impose?

- [ ] **A.** `m_no.intercept_` is `array([0.])`, forcing the `0.5` decision boundary `w₁x₁ + ... + wₙxₙ = 0` to pass strictly through the origin `(0, 0, ..., 0)`.
- [ ] **B.** `m_no.intercept_` is `None`, and the model ignores `w` as well.
- [ ] **C.** `m_no.intercept_` is `array([0.5])` so `σ(0.5)` becomes the origin.
- [ ] **D.** `fit_intercept=False` removes `coef_` and predicts only the mean of `y_train`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Setting `fit_intercept=False` fixes `b = 0.0` (`array([0.])`), forcing `z = w·x = 0` at `x = 0` so the hyperplane passes through the origin.
- **Option B (Incorrect):** `intercept_` is `array([0.])`, not `None`, and `coef_` is still fitted normally.
- **Option C (Incorrect):** `b` is fixed to `0.0`, never `0.5`.
- **Option D (Incorrect):** `coef_` is still learned via MLE.

</details>

---

### 95. Question

A student imports `LinearRegression` instead of `LogisticRegression` by mistake and tries to inspect probabilities:

```python
from sklearn.linear_model import LinearRegression

model = LinearRegression().fit(X_train, y_train)
probs = model.predict_proba(X_test)
```

What happens when line 4 executes?

- [ ] **A.** Python raises `AttributeError: 'LinearRegression' object has no attribute 'predict_proba'`.
- [ ] **B.** `LinearRegression.predict_proba()` clips `lr.predict(X_test)` between `0` and `1`.
- [ ] **C.** `LinearRegression.predict_proba()` automatically passes `lr.predict(X_test)` through sigmoid.
- [ ] **D.** It returns a `(6, 2)` array identical to `LogisticRegression`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `LinearRegression` is a regression estimator and does not implement `.predict_proba()`, raising `AttributeError`.
- **Option B (Incorrect):** `LinearRegression` has no probability clipping or `.predict_proba()` method.
- **Option C (Incorrect):** Sigmoid is not part of `LinearRegression`.
- **Option D (Incorrect):** Only classifiers like `LogisticRegression` implement `.predict_proba()`.

</details>

---

### 96. Question

In a multiclass `LogisticRegression` problem with `model_multi.classes_ = array(['budget', 'mid', 'premium'], dtype=object)`, `probs_multi` has shape `(10, 3)`, and row `0` is `[0.72, 0.25, 0.03]`.

Which Python expression converts `probs_multi` into the exact same predicted class-name array as `model_multi.predict(Xm_test)`?

- [ ] **A.** `model_multi.classes_[np.argmax(probs_multi, axis=1)]`
- [ ] **B.** `np.argmax(probs_multi, axis=1)`
- [ ] **C.** `(probs_multi[:, 1] >= 0.5).astype(int)`
- [ ] **D.** `model_multi.classes_[np.argmin(probs_multi, axis=0)]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `np.argmax(probs_multi, axis=1)` finds the winning column index (`0`, `1`, or `2`) per row (e.g., `0` for `[0.72, 0.25, 0.03]`), and indexing `model_multi.classes_[...]` maps `0 -> 'budget'`, matching `.predict()`.
- **Option B (Incorrect):** `np.argmax(...)` returns integer indices (`0, 1, 2`), not string labels (`'budget', 'mid', 'premium'`).
- **Option C (Incorrect):** Binary thresholding on column `1` ignores 3-class `argmax` and outputs `0`/`1` integers.
- **Option D (Incorrect):** `argmin` along `axis=0` finds the minimum across rows per column, completely wrong!

</details>

---

### 97. Question

In `Logistic_Regression.ipynb`, `y` was `0`/`1` (`approved`). Suppose you remap `y_str = df['approved'].map({0: 'No', 1: 'Yes'})`, refit `model = LogisticRegression().fit(X_train, y_str_train)`, and print `model.classes_`.

What does `model.classes_` contain, and which column of `model.predict_proba(X_test)` gives `P(Yes)`?

- [ ] **A.** `array(['No', 'Yes'], dtype=object)`, and column index `1` gives `P(Yes)`.
- [ ] **B.** `array(['Yes', 'No'], dtype=object)`, and column index `0` gives `P(Yes)`.
- [ ] **C.** `array([0, 1])`, because `LogisticRegression` ignores string mapping.
- [ ] **D.** `array(['No', 'Yes'], dtype=object)`, and column index `0` gives `P(Yes)`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Alphabetical sorting places `'No'` before `'Yes'` (`'N' < 'Y'`), so `classes_` is `['No', 'Yes']` and `P(Yes)` sits at column index `1`.
- **Option B (Incorrect):** `'Yes'` does not precede `'No'` alphabetically.
- **Option C (Incorrect):** Scikit-learn preserves the string labels `'No'` and `'Yes'` in `classes_`.
- **Option D (Incorrect):** Column `0` corresponds to `'No'` (`classes_[0]`), not `'Yes'`.

</details>

---

### 98. Question

A student checks `X_test` in the Pre-Read e-commerce dataset (`probs.shape == (48, 2)`), where `test_size=0.2` was used in `train_test_split`.

Assuming exact 80/20 splitting, how many total rows were in `df` and how many rows were in `X_train`?

- [ ] **A.** Total `df` rows = `240`; `X_train` rows = `192`.
- [ ] **B.** Total `df` rows = `96`; `X_train` rows = `48`.
- [ ] **C.** Total `df` rows = `200`; `X_train` rows = `152`.
- [ ] **D.** Total `df` rows = `240`; `X_train` rows = `240`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** If `20%` (`0.2`) of `df` is `48` rows, total rows = `48 / 0.2 = 240`, and `X_train` (`80%`) = `240 - 48 = 192` rows.
- **Option B (Incorrect):** `48` out of `96` would be `test_size=0.5`, not `0.2`.
- **Option C (Incorrect):** `20%` of `200` is `40`, not `48`.
- **Option D (Incorrect):** `X_train` holds `80%` (`192`), not all `240` rows.

</details>

---

### 99. Question

Examine this snippet:

```python
feature_cols = ['age', 'income_k', 'credit_score']  # 3 names only!
# Suppose X_train actually had 4 columns: ['age', 'income_k', 'credit_score', 'loan_amount_k']
model = LogisticRegression().fit(X_train, y_train)

for name, coef in zip(feature_cols, model.coef_[0]):
    print(name, round(coef, 4))
```

What happens when this loop executes?

- [ ] **A.** It silently prints only the first `3` features (`age`, `income_k`, `credit_score`) and drops `loan_amount_k` because `zip()` stops at the shorter list (`feature_cols`) without raising an error.
- [ ] **B.** Python raises `ValueError: zip() argument lengths do not match`.
- [ ] **C.** `loan_amount_k`'s weight is printed with `None` as its name.
- [ ] **D.** `model.fit()` fails because `feature_cols` has `3` items.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Default Python `zip(a, b)` stops cleanly when the shortest iterable ends (`3` items here), silently omitting the 4th coefficient unless `strict=True` (Python 3.10+) or `X.columns` is used directly.
- **Option B (Incorrect):** `zip()` only raises `ValueError` if `strict=True` is explicitly passed.
- **Option C (Incorrect):** `zip()` never pads unmatched elements with `None` (that would be `itertools.zip_longest`).
- **Option D (Incorrect):** `feature_cols` was not passed to `.fit()`; `X_train` (with 4 columns) was.

</details>

---

### 100. Question

In `Logistic_Regression.ipynb`, cell 17 prints `LinearRegression().predict(X_test)` and cell 30 prints `LogisticRegression().predict_proba(X_test)`:

```rust
LinearRegression preds: [-0.03454129,  1.00285442, -0.10020387,  1.14504082,  1.07394762,  0.05926427]
LogReg P(class 1):      [ 0.00180835,  0.999999999, 0.00010446,  1.00000000,  1.00000000,  0.00090712]
y_test:                 [ 0,           1,           0,           1,           1,           0         ]
```

Which statements accurately compare both models across these 6 test rows?

- [ ] **A.** On row `3` (`1.14504082` in Linear Regression), `LinearRegression` overshoots `1.0` by `+0.145`, whereas `LogisticRegression` bounds `P(class 1)` smoothly at `~1.0000` inside `(0, 1)`.
- [ ] **B.** On rows `0` and `2` (`-0.0345` and `-0.1002` in Linear Regression), `LinearRegression` predicts negative numbers, whereas `LogisticRegression` outputs small positive probabilities (`0.0018` and `0.0001`).
- [ ] **C.** Both models rank the relative order identically between clear rejections (`rows 0, 2, 5`) and clear approvals (`rows 1, 3, 4`).
- [ ] **D.** `LinearRegression` predicts `-0.1002` on row `2` because `y_test[2]` was `-1`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Row `3` (index `3` in `df`) demonstrates Linear Regression exceeding `1.0` (`1.145`) while Logistic Regression remains bounded in `(0, 1)`.
- **Option B (Correct):** Rows `0` and `2` show Linear Regression dipping negative while Logistic Regression gives valid small positive probabilities.
- **Option C (Correct):** All three true `0`s have low scores (`< 0.06` linear, `< 0.002` logistic) and all three true `1`s have high scores (`> 1.0` linear, `~1.0` logistic).
- **Option D (Incorrect):** `y_test` contains only `0` and `1` (`[0, 1, 0, 1, 1, 0]`), never `-1`.

</details>

---

### 101. Question

A binary Logistic Regression model has weights `w = [0.5, -0.2]` and intercept `b = 1.0`. For a new observation `x = [4, 5]`, compute `z = w·x + b` and pass it through the sigmoid function `σ(z) = 1 / (1 + e⁻ᶻ)`.

What is the predicted class-1 probability `σ(z)` for this observation? (Enter a number rounded to 4 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `0.8808`

#### Explanations:
1. Compute the linear score:
   `z = (0.5 × 4) + (-0.2 × 5) + 1.0 = 2.0 - 1.0 + 1.0 = 2.0`
2. Apply the sigmoid function:
   `σ(2.0) = 1 / (1 + e⁻²) = 1 / (1 + 0.13533528) = 1 / 1.13533528 ≈ 0.880797`
3. Rounded to 4 decimal places: `0.8808`.

</details>

---

### 102. Question

A binary classifier outputs a predicted probability `p = 0.80` for class `1`.

What is the corresponding linear score (log-odds) `z = ln(p / (1 - p))`? (Enter a number rounded to 4 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `1.3863`

#### Explanations:
1. Compute the odds:
   `odds = p / (1 - p) = 0.80 / (1 - 0.80) = 0.80 / 0.20 = 4.0`
2. Take the natural logarithm to recover `z`:
   `z = ln(4.0) ≈ 1.386294`
3. Rounded to 4 decimal places: `1.3863`.

</details>

---

### 103. Question

For a binary `LogisticRegression` observation, the linear combination evaluates to `z = -1.0`.

What is `P(class 0)` — column index `0` of `predict_proba` — for this observation? (Enter a number rounded to 4 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `0.7311`

#### Explanations:
1. Compute `P(class 1) = σ(-1.0)`:
   `σ(-1.0) = 1 / (1 + e¹) = 1 / (1 + 2.7182818) ≈ 0.268941`
2. Use the complement rule `P(class 0) = 1 - P(class 1)` (equivalently `σ(+1.0)`):
   `P(class 0) = 1 - 0.268941 = 0.731059`
3. Rounded to 4 decimal places: `0.7311`.

</details>

---

### 104. Question

Using the Pre-Read e-commerce conversion model parameters:

```rust
time_on_site_min :  0.1217
pages_viewed     :  0.2820
discount_pct     :  0.0358
is_returning     :  0.7543
intercept        : -4.0094
```

Evaluate a visitor with `time_on_site_min = 5.3`, `pages_viewed = 3.0`, `discount_pct = 10.0`, and `is_returning = 1.0`.

What is the manual sigmoid probability `P(convert)` for this visitor? (Enter a number rounded to 4 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `0.1969`

#### Explanations:
1. Compute `z = w·x + b`:
   `z = (0.1217 × 5.3) + (0.2820 × 3.0) + (0.0358 × 10.0) + (0.7543 × 1.0) - 4.0094`
   `z = 0.64501 + 0.84600 + 0.35800 + 0.75430 - 4.00940 = -1.40609`
2. Apply sigmoid:
   `σ(-1.40609) = 1 / (1 + e^(1.40609)) = 1 / (1 + 4.0800) ≈ 0.19685`
3. Rounded to 4 decimal places: `0.1969` (matching row 2 in Pre-Read Section C).

</details>

---

### 105. Question

For a single binary observation with true label `y = 1`, the model predicts `p = 0.25`.

What is the binary cross-entropy (log-loss) `-(y · ln(p) + (1 - y) · ln(1 - p))` for this observation? (Enter a number rounded to 4 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `1.3863`

#### Explanations:
1. Because `y = 1`, the `(1 - y) · ln(1 - p)` term vanishes:
   `Loss = -ln(0.25) = -ln(1/4) = ln(4)`
2. Evaluate `ln(4)`:
   `ln(4) ≈ 1.386294`
3. Rounded to 4 decimal places: `1.3863`.

</details>

---

### 106. Question

A 2D binary Logistic Regression classifier has the decision boundary `2x₁ + 4x₂ - 10 = 0` at threshold `0.5`.

If `x₁ = 1`, what exact value of `x₂` lies on the decision boundary? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `2`

#### Explanations:
1. Substitute `x₁ = 1` into the boundary equation `2x₁ + 4x₂ - 10 = 0`:
   `2(1) + 4x₂ - 10 = 0`
2. Solve for `x₂`:
   `4x₂ = 8  ⇒  x₂ = 2`.

</details>

---

### 107. Question

A multiclass `LogisticRegression` model is fitted on a dataset with `6` numeric features and `3` target classes (`['budget', 'mid', 'premium']`), with default `fit_intercept=True`.

How many total learned scalar parameters (`coef_` entries plus `intercept_` entries) does the fitted model store? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `21`

#### Explanations:
1. For `K = 3` classes and `p = 6` features, `model.coef_` has shape `(3, 6)`, giving `3 × 6 = 18` weights.
2. `model.intercept_` has shape `(3,)`, giving `3` intercepts (one per class).
3. Total learned scalar parameters = `18 + 3 = 21`.

</details>

---

### 108. Question

In a single-feature binary Logistic Regression model, the coefficient is `w = ln(2) ≈ 0.6931`. At `x = 0`, the predicted odds `p / (1 - p)` equal `0.5`.

What are the predicted odds `p / (1 - p)` when `x = 2`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `2`

#### Explanations:
1. Every `+1` increase in `x` multiplies the odds by `e^w = e^(ln(2)) = 2`.
2. Increasing `x` from `0` to `2` (`+2` units) multiplies the odds by `2² = 4`:
   `odds(x = 2) = 0.5 × 4 = 2`.

</details>

---

### 109. Question

In scikit-learn's `LogisticRegression`, `C` is the inverse of regularization strength (`C = 1 / λ`).

If an analyst wants regularization strength `λ = 0.25`, what value of `C` should they pass to `LogisticRegression(C=...)`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `4`

#### Explanations:
1. Use the inverse relationship `C = 1 / λ`.
2. Substitute `λ = 0.25`:
   `C = 1 / 0.25 = 4`.

</details>

---

### 110. Question

In the Pre-Read e-commerce threshold sweep on `48` test visitors:

```rust
Threshold 0.7: positives=6/48, accuracy=0.7083
```

How many of the `48` test visitors were misclassified at threshold `0.7`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `14`

#### Explanations:
1. Compute the number of correctly classified visitors:
   `0.708333... × 48 = (34 / 48) × 48 = 34`
2. Subtract from total test rows:
   `48 - 34 = 14` misclassified visitors.

</details>

---

### 111. Question

Compute the mean binary cross-entropy loss across two test samples:
- Sample 1: `y = 1`, predicted `P(1) = 0.8`
- Sample 2: `y = 0`, predicted `P(1) = 0.2`

(Reference: `ln(0.8) ≈ -0.22314`)

What is the average log-loss across these two samples? (rounded to 4 decimal places)

- [ ] **A.** `0.2231`
- [ ] **B.** `0.4463`
- [ ] **C.** `0.1116`
- [ ] **D.** `0.8000`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Sample 1 loss = `-ln(0.8) ≈ 0.22314`. Sample 2 loss = `-ln(1 - 0.2) = -ln(0.8) ≈ 0.22314`. Average = `(0.22314 + 0.22314) / 2 = 0.22314 ≈ 0.2231`.
- **Option B (Incorrect):** `0.4463` is the *sum* of both losses without dividing by `2`.
- **Option C (Incorrect):** `0.1116` divides a single sample's loss by `2`.
- **Option D (Incorrect):** `0.8000` is the predicted probability for Sample 1, not the log-loss.

</details>

---

### 112. Question

A pipeline chains `StandardScaler()` followed by `LogisticRegression()` on a single feature `income_k`. On `X_train`, `StandardScaler` learns `mean = 40` and `std = 5`. The classifier learns `coef_[0][0] = 1.5` and `intercept_[0] = -1.0`.

For a test applicant with raw `income_k = 50`, what is the predicted `P(class 1)`?

- [ ] **A.** `0.8808`
- [ ] **B.** `0.7311`
- [ ] **C.** `0.5000`
- [ ] **D.** `0.9999`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** First standardize: `x_scaled = (50 - 40) / 5 = 2.0`. Next compute `z = (1.5 × 2.0) - 1.0 = 2.0`. Finally `σ(2.0) = 1 / (1 + e⁻²) ≈ 0.8808`.
- **Option B (Incorrect):** `0.7311` is `σ(1.0)`, which occurs if `x_scaled = 1.33` or if intercept `-1.0` were applied twice.
- **Option C (Incorrect):** `0.5000` requires `z = 0`, i.e., `x_scaled = 2/3`.
- **Option D (Incorrect):** Plugging unscaled `50` directly into `1.5(50) - 1 = 74` gives `~1.0`, which ignores the `StandardScaler` step!

</details>

---

### 113. Question

Four test samples have true labels `y_test = [0, 1, 0, 1]` and predicted probabilities `probs[:, 1] = [0.15, 0.45, 0.55, 0.75]`. You evaluate threshold rule `(probs[:, 1] >= t).astype(int)` at `t ∈ {0.4, 0.5, 0.7}`.

Which statements about the threshold results are correct?

- [ ] **A.** At `t = 0.4`, predictions are `[0, 1, 1, 1]`, giving `3` predicted positives and accuracy `0.75`.
- [ ] **B.** At `t = 0.5`, predictions are `[0, 0, 1, 1]`, giving `2` predicted positives and accuracy `0.50`.
- [ ] **C.** At `t = 0.7`, predictions are `[0, 0, 0, 1]`, giving `1` predicted positive and accuracy `0.75`.
- [ ] **D.** Accuracy strictly improves as `t` increases from `0.4` to `0.5` to `0.7`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Comparing `[0.15, 0.45, 0.55, 0.75] >= 0.4` yields `[0, 1, 1, 1]` (`3` positives), matching `[0, 1, 0, 1]` in `3/4 = 0.75` cases.
- **Option B (Correct):** At `t = 0.5`, predictions are `[0, 0, 1, 1]` (`2` positives), matching `[0, 1, 0, 1]` only at indices `0` and `3` (`2/4 = 0.50`).
- **Option C (Correct):** At `t = 0.7`, predictions are `[0, 0, 0, 1]` (`1` positive), matching `[0, 1, 0, 1]` at indices `0, 2, 3` (`3/4 = 0.75`).
- **Option D (Incorrect):** Accuracy follows `0.75 -> 0.50 -> 0.75`, dipping at `0.5` rather than increasing monotonically.

</details>

---

### 114. Question

A 3-class Logistic Regression model (`classes_ = ['budget', 'mid', 'premium']`) produces raw linear logits `[2.0, 1.0, 0.0]` for one customer, converted via softmax:

```rust
P(class k) = e^(z_k) / (e^(z_0) + e^(z_1) + e^(z_2))
```

(Reference: `e² ≈ 7.3891`, `e¹ ≈ 2.7183`, `e⁰ = 1.0000`)

What are the three softmax probabilities `[P('budget'), P('mid'), P('premium')]`?

- [ ] **A.** `[0.6652, 0.2447, 0.0900]`
- [ ] **B.** `[0.5000, 0.3333, 0.1667]`
- [ ] **C.** `[0.8808, 0.7311, 0.5000]`
- [ ] **D.** `[0.7389, 0.2718, 0.1000]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Sum of exponentials = `7.3891 + 2.7183 + 1.0000 = 11.1074`. Dividing each exponential by `11.1074` yields: `7.3891 / 11.1074 = 0.6652`, `2.7183 / 11.1074 = 0.2447`, and `1.0000 / 11.1074 = 0.0900` (summing to `0.9999 ≈ 1.0`).
- **Option B (Incorrect):** `[0.5000, 0.3333, 0.1667]` comes from dividing `[3, 2, 1]` linearly without exponentiation.
- **Option C (Incorrect):** `[0.8808, 0.7311, 0.5000]` applies independent binary sigmoids, which sum to `2.1119 ≠ 1`.
- **Option D (Incorrect):** Dividing by `10` instead of `11.1074` leaves the sum at `1.1107 ≠ 1`.

</details>

---

### 115. Question

A classification dataset of `250` rows contains `200` class-`0` samples and `50` class-`1` samples. You split it using `train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)`.

Which statements accurately describe the resulting split counts?

- [ ] **A.** `y_train` has `200` total rows (`160` class `0` and `40` class `1`).
- [ ] **B.** `y_test` has `50` total rows (`40` class `0` and `10` class `1`).
- [ ] **C.** The positive class proportion is `20%` in `df`, `20%` in `y_train`, and `20%` in `y_test`.
- [ ] **D.** `y_test` receives `25` class `0` and `25` class `1` because `stratify=y` balances both classes to `50% / 50%`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `80%` of `200` zeros = `160`; `80%` of `50` ones = `40`; total = `200`.
- **Option B (Correct):** `20%` of `200` zeros = `40`; `20%` of `50` ones = `10`; total = `50`.
- **Option C (Correct):** `50/250 = 40/200 = 10/50 = 20%`, proving stratification preserved class balance.
- **Option D (Incorrect):** Stratification preserves the *original* `80/20` class ratio; it does not rebalance classes to `50/50`.

</details>

---

### 116. Question

A binary Logistic Regression model has decision rule `w₁x₁ + w₂x₂ + b = 0` at threshold `0.5`. An analyst raises the probability threshold to `0.75`.

(Reference: `ln(3) ≈ 1.0986`)

What new equation defines the `0.75` decision boundary?

- [ ] **A.** `w₁x₁ + w₂x₂ + b = 1.0986`
- [ ] **B.** `w₁x₁ + w₂x₂ + b = 0.75`
- [ ] **C.** `w₁x₁ + w₂x₂ + b = -1.0986`
- [ ] **D.** `w₁x₁ + w₂x₂ + b = 0.25`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `σ(z) = 0.75` requires `z = ln(0.75 / (1 - 0.75)) = ln(0.75 / 0.25) = ln(3) ≈ 1.0986`, so `w₁x₁ + w₂x₂ + b = 1.0986`.
- **Option B (Incorrect):** `0.75` is the probability, not the log-odds `z`.
- **Option C (Incorrect):** `-1.0986` corresponds to threshold `0.25`, not `0.75`.
- **Option D (Incorrect):** `0.25` is `1 - 0.75`, not `ln(3)`.

</details>

---

### 117. Question

In `Logistic_Regression.ipynb`, `X_test.iloc[0]` (original index `23`) has values `[age=34, income_k=41, credit_score=625, loan_amount_k=195]`, and the learned parameters are:

```rust
coef_     : [0.01027083, 0.20284812, -0.08922199, 0.20916231]
intercept_: [-0.00242152]
```

Which statements accurately characterize the calculation for `X_test.iloc[0]`?

- [ ] **A.** The negative contribution from `credit_score` (`-0.08922199 × 625 ≈ -55.7637`) outweighs the positive contributions from `age`, `income_k`, and `loan_amount_k`, making `z` negative (`≈ -6.3135`).
- [ ] **B.** Passing `z ≈ -6.3135` through sigmoid gives `P(approved = 1) ≈ 0.001808` (`1.80835093e-03`), matching `probabilities[0][1]` in cell 30.
- [ ] **C.** By complement, `P(rejected = 0) ≈ 0.998192` (`9.98191649e-01`), so `model.predict()` outputs `0`.
- [ ] **D.** The positive coefficient on `loan_amount_k` (`0.20916`) alone forces `z > 0` and `P(approved = 1) > 0.5`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `34(0.01027083) + 41(0.20284812) - 625(0.08922199) + 195(0.20916231) - 0.00242152 = 0.3492 + 8.3168 - 55.7637 + 40.7867 - 0.0024 = -6.3135`.
- **Option B (Correct):** `σ(-6.3135) = 1 / (1 + e^(6.3135)) ≈ 0.001808`, matching cell 30 (`1.80835093e-03`) identically!
- **Option C (Correct):** `1 - 0.001808 = 0.998192` (`9.98191649e-01`), giving predicted label `0`.
- **Option D (Incorrect):** `loan_amount_k`'s contribution (`+40.79`) is outweighed by `credit_score`'s contribution (`-55.76`).

</details>

---

### 118. Question

Evaluate the odds `p / (1 - p)` and log-odds `ln(p / (1 - p))` across three probability levels `p ∈ {0.2, 0.5, 0.8}` (with `ln(4) ≈ 1.3863`).

Which statements are mathematically true?

- [ ] **A.** At `p = 0.2`, `odds = 0.25` and `log-odds = -1.3863`.
- [ ] **B.** At `p = 0.5`, `odds = 1.0` and `log-odds = 0.0`.
- [ ] **C.** At `p = 0.8`, `odds = 4.0` and `log-odds = +1.3863`.
- [ ] **D.** Moving from `p = 0.2` to `p = 0.8` leaves the magnitude of log-odds identical (`1.3863`) while flipping its sign from negative to positive.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** `0.2 / 0.8 = 0.25 = 1/4`, and `ln(1/4) = -ln(4) ≈ -1.3863`.
- **Option B (Correct):** `0.5 / 0.5 = 1.0`, and `ln(1.0) = 0.0`.
- **Option C (Correct):** `0.8 / 0.2 = 4.0`, and `ln(4) ≈ +1.3863`.
- **Option D (Correct):** Because sigmoid is antisymmetric around `(0, 0.5)` (`σ(-z) = 1 - σ(z)`), complementary probabilities `0.2` and `0.8` have opposite log-odds (`-1.3863` and `+1.3863`).

</details>

---

### 119. Question

A dataset of `120` customer rows has `3` numeric columns and `2` nominal categorical columns (`city` with `4` unique values and `plan` with `3` unique values). You apply `pd.get_dummies(..., drop_first=True)` to `X` and then run an `80/20` `train_test_split`.

What are the exact shapes of `X_train` and `X_test`?

- [ ] **A.** `X_train: (96, 8)` and `X_test: (24, 8)`
- [ ] **B.** `X_train: (96, 10)` and `X_test: (24, 10)`
- [ ] **C.** `X_train: (96, 5)` and `X_test: (24, 5)`
- [ ] **D.** `X_train: (100, 8)` and `X_test: (20, 8)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Total encoded features = `3` numeric + `(4 - 1)` from `city` + `(3 - 1)` from `plan` = `3 + 3 + 2 = 8`. An `80/20` split of `120` rows gives `96` train rows and `24` test rows, so `(96, 8)` and `(24, 8)`.
- **Option B (Incorrect):** `10` columns (`3 + 4 + 3`) happens only with `drop_first=False`.
- **Option C (Incorrect):** `5` was the original unencoded column count (`3 + 2`).
- **Option D (Incorrect):** `20%` of `120` is `24`, not `20`.

</details>

---

### 120. Question

Consider the L2 regularization penalty `(λ / 2) ∑ wⱼ²` where `λ = 1 / C`. Suppose a model has `C = 0.5` and learned weights `w = [3.0, -4.0]`.

Which statements about this regularization calculation are correct?

- [ ] **A.** The regularization weight is `λ = 1 / 0.5 = 2.0`.
- [ ] **B.** The squared L2 norm of the weights is `3.0² + (-4.0)² = 25.0`.
- [ ] **C.** The penalty term `(λ / 2) ∑ wⱼ²` equals `25.0`.
- [ ] **D.** Changing `C` from `0.5` to `2.0` quadruples `λ` from `2.0` to `8.0`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `λ = 1 / C = 1 / 0.5 = 2.0`.
- **Option B (Correct):** `9.0 + 16.0 = 25.0`.
- **Option C (Correct):** `(2.0 / 2) × 25.0 = 1.0 × 25.0 = 25.0`.
- **Option D (Incorrect):** Increasing `C` from `0.5` to `2.0` *reduces* `λ` from `2.0` down to `1 / 2.0 = 0.5` (a `4×` decrease, not increase).

</details>

---

### 121. Question

Using the Pre-Read e-commerce model (`w = [0.1217, 0.2820, 0.0358, 0.7543]`, `b = -4.0094`), evaluate the 5th test visitor (`row 4`: `time_on_site_min = 9.7`, `pages_viewed = 3.0`, `discount_pct = 10.0`, `is_returning = 0.0`).

Which statements accurately trace this visitor's prediction?

- [ ] **A.** The linear score `z` is `-1.6249`.
- [ ] **B.** The predicted conversion probability `σ(z)` is `0.1645`, matching Pre-Read Section C (`0.1645`).
- [ ] **C.** Under thresholds `0.3`, `0.5`, and `0.7`, this visitor is consistently predicted as `0` (does not convert).
- [ ] **D.** The probability `P(class 0)` for this visitor is `0.8355`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** `z = (0.1217 × 9.7) + (0.2820 × 3.0) + (0.0358 × 10.0) + (0.7543 × 0.0) - 4.0094 = 1.18049 + 0.84600 + 0.35800 + 0 - 4.00940 = -1.62491 ≈ -1.6249`.
- **Option B (Correct):** `σ(-1.62491) = 1 / (1 + e^(1.62491)) ≈ 0.1645`, matching the Pre-Read output!
- **Option C (Correct):** Because `0.1645 < 0.3 < 0.5 < 0.7`, the visitor receives label `0` under all three thresholds.
- **Option D (Correct):** By the complement rule, `P(class 0) = 1 - 0.1645 = 0.8355`.

</details>

---

### 122. Question

A 2D binary Logistic Regression classifier has `z = 0.6x₁ - 0.3x₂ + 1.2`. At the default `0.5` threshold (`z = 0`), we solve `0.6x₁ - 0.3x₂ + 1.2 = 0` for `x₂` as a function of `x₁`.

What is the slope and `x₂`-intercept of this decision boundary line?

- [ ] **A.** Slope = `2.0`, `x₂`-intercept = `4.0` (so `x₂ = 2x₁ + 4`).
- [ ] **B.** Slope = `-2.0`, `x₂`-intercept = `-4.0`.
- [ ] **C.** Slope = `0.5`, `x₂`-intercept = `2.0`.
- [ ] **D.** Slope = `0.6`, `x₂`-intercept = `1.2`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Rearranging `0.6x₁ - 0.3x₂ + 1.2 = 0` gives `0.3x₂ = 0.6x₁ + 1.2`. Dividing by `0.3` yields `x₂ = 2x₁ + 4`, with slope `2.0` and `x₂`-intercept `4.0`.
- **Option B (Incorrect):** Moving `-0.3x₂` to the right-hand side makes `+0.3x₂`, preserving positive signs on both `2x₁` and `+4`.
- **Option C (Incorrect):** `0.3 / 0.6 = 0.5` inverts the ratio `w₁ / w₂`.
- **Option D (Incorrect):** `0.6` and `1.2` are the un-divided `w₁` and `b`, before dividing by `-w₂ = 0.3`.

</details>

---

### 123. Question

Compute the mean binary cross-entropy across 4 validation observations:
- `y = [1, 0, 1, 0]`
- `p = [0.9, 0.1, 0.5, 0.5]`

(Reference: `-ln(0.9) ≈ 0.10536`, `-ln(0.5) ≈ 0.69315`)

What is the mean binary cross-entropy across these 4 observations?

- [ ] **A.** `0.3993`
- [ ] **B.** `1.5970`
- [ ] **C.** `0.7985`
- [ ] **D.** `0.2500`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Individual losses are: `-ln(0.9) = 0.10536`, `-ln(1 - 0.1) = -ln(0.9) = 0.10536`, `-ln(0.5) = 0.69315`, `-ln(1 - 0.5) = -ln(0.5) = 0.69315`. Sum = `1.59702`. Dividing by `4` gives `1.59702 / 4 = 0.399255 ≈ 0.3993`.
- **Option B (Incorrect):** `1.5970` is the total sum of the 4 losses before dividing by `4`.
- **Option C (Incorrect):** `0.7985` divides by `2` instead of `4`.
- **Option D (Incorrect):** `0.2500` is unrelated to logarithmic loss.

</details>

---

### 124. Question

A 3-class `LogisticRegression` model (`classes_ = ['budget', 'mid', 'premium']`) returns `predict_proba()` for two test customers with one masked entry each:
- Customer 1: `[0.12, 0.58, ?]`
- Customer 2: `[0.40, 0.35, ?]`

Which statements are correct?

- [ ] **A.** Customer 1's `P('premium')` is `0.30`, and `.predict()` assigns `'mid'`.
- [ ] **B.** Customer 2's `P('premium')` is `0.25`, and `.predict()` assigns `'budget'`.
- [ ] **C.** Customer 2 is predicted as `'budget'` even though `P('budget') = 0.40 < 0.50`, because multiclass `.predict()` uses `argmax`, not a `0.5` cutoff.
- [ ] **D.** Customer 1's `P('premium')` is `0.42` because `1 - 0.58 = 0.42`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `1 - (0.12 + 0.58) = 0.30`, and `0.58` is highest (`'mid'`).
- **Option B (Correct):** `1 - (0.40 + 0.35) = 0.25`, and `0.40` is highest (`'budget'`).
- **Option C (Correct):** In multiclass Logistic Regression, `.predict()` picks the `argmax` class (`0.40 > 0.35 > 0.25`), even when the winning probability is below `0.50`.
- **Option D (Incorrect):** All 3 probabilities must sum to `1.0`, so `P('premium') = 1 - 0.12 - 0.58 = 0.30`, not `0.42`.

</details>

---

### 125. Question

A clinical alert system raises an urgent flag only when `P(disease = 1) >= 0.90` (`90%` confidence).

(Reference: `ln(9) ≈ 2.1972`)

What minimum linear score `z = w·x + b` is required for an observation to trigger this `0.90` alert?

- [ ] **A.** `z ≥ 2.1972`
- [ ] **B.** `z ≥ 0.9000`
- [ ] **C.** `z ≥ 1.0986`
- [ ] **D.** `z ≥ 9.0000`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Setting `σ(z) ≥ 0.90` gives `1 / (1 + e⁻ᶻ) ≥ 0.90 ⇒ e^z ≥ 0.90 / 0.10 = 9 ⇒ z ≥ ln(9) ≈ 2.1972`.
- **Option B (Incorrect):** `σ(0.9) ≈ 0.7109`, well below `0.90`.
- **Option C (Incorrect):** `1.0986 = ln(3)` corresponds to `p = 0.75`, not `0.90`.
- **Option D (Incorrect):** `9.0` is the odds `p / (1 - p)`, before taking the natural logarithm.

</details>
