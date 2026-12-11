# Clustering Objective Test — Set 09

**Focus:** Model Explainability, Scaled Logistic Coefficients vs. Random Forest Feature Importances, Lasso vs. Ridge & Tied-F1 Tie-Breakers (Questions 81–90)

---

### 81. Question

A churn analytics team fits a logistic regression model on **standardized** inputs (`StandardScaler`) and obtains the following equation:

```rust
z = -0.4 + 1.8 * late_payments - 1.3 * tenure_months + 0.5 * monthly_fee - 0.1 * age
churn_prob = 1 / (1 + e^(-z))
```

Which two interpretations are valid for this scaled logistic regression model?

- [ ] **A.** Increasing `tenure_months` raises churn probability because its coefficient magnitude (`1.3`) is larger than `monthly_fee` (`0.5`).
- [ ] **B.** `late_payments` is the strongest driver of churn among these four inputs because its standardized coefficient has the largest magnitude (`|1.8|`).
- [ ] **C.** `age` is the strongest driver of churn because `−0.1` is closest to zero.
- [ ] **D.** Longer customer tenure lowers churn risk, because `tenure_months` has a negative coefficient (`−1.3`), subtracting from `z` and reducing `churn_prob`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B, D**

#### Explanations:
- **Option A (Incorrect):** Magnitude (`1.3`) indicates strength, while the **minus sign** (`−1.3`) indicates direction—more tenure *reduces* `z` and therefore *lowers* churn probability.
- **Option B (Correct):** Because all numeric features were standardized to a common scale (`std = 1`), comparing coefficient magnitudes (`1.8 > 1.3 > 0.5 > 0.1`) validly identifies `late_payments` as the strongest driver.
- **Option C (Incorrect):** A coefficient closest to `0` (`|−0.1|`) represents the *weakest* effect, not the strongest.
- **Option D (Correct):** Each `+1` standard-deviation increase in `tenure_months` subtracts `1.3` from the log-odds `z`, driving `1 / (1 + e^(−z))` downward.

</details>

---

### 82. Question

A business director wants to know not only *which* variables matter for churn, but also *whether each variable pushes churn up or down* and *by how much*. The team compares a scaled Logistic Regression model against a Random Forest model.

Why does Logistic Regression provide stronger direct explainability than Random Forest feature importances?

- [ ] **A.** Logistic Regression coefficients directly quantify both the **direction** (positive/negative sign) and **magnitude** of each variable's effect on log-odds, whereas Random Forest `feature_importances_` only rank non-negative importance scores without quantifying directional effect.
- [ ] **B.** Random Forest cannot output feature importances at all.
- [ ] **C.** Random Forest feature importances are negative for important variables and positive for weak variables.
- [ ] **D.** Logistic Regression builds 500 individual trees that executives can read one by one.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Random Forest impurity-based `feature_importances_` are always non-negative (`≥ 0`) and sum to `1.0`; they tell you *which* features were split on most usefully (ranking), not *whether* increasing a feature raises or lowers churn or by how much. Logistic regression coefficients supply exact directional and quantitative effects.
- **Option B (Incorrect):** Scikit-learn's `RandomForestClassifier` exposes `.feature_importances_` directly after `.fit()`.
- **Option C (Incorrect):** Impurity-based feature importances are strictly non-negative (`0` to `1`).
- **Option D (Incorrect):** Building hundreds of trees describes Random Forest, not Logistic Regression—and reading hundreds of trees individually is precisely what hurts Random Forest explainability.

</details>

---

### 83. Question

An analyst trains Logistic Regression on **raw unscaled** features (`annual_salary` in dollars from `30,000` to `150,000` and `late_payments` from `0` to `5`) and gets coefficients:
- `coef(annual_salary) = −0.00004`
- `coef(late_payments) = +0.85`

The analyst concludes: *"Because `0.00004` is tiny compared to `0.85`, `annual_salary` has practically zero effect on churn."*

Why is this conclusion dangerous?

- [ ] **A.** Because negative coefficients always outweigh positive coefficients regardless of scale.
- [ ] **B.** Because `annual_salary` should have been one-hot encoded first.
- [ ] **C.** Because the features are on vastly different raw scales: a realistic `$50,000` salary difference changes `z` by `50,000 × (−0.00004) = −2.0`—a massive effect! Direct magnitude comparison of coefficients is valid only on standardized inputs.
- [ ] **D.** Because logistic regression coefficients must always sum to `1.0`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Sign determines direction, not dominance; scale is the issue here.
- **Option B (Incorrect):** `annual_salary` is a continuous numeric variable and should be scaled (`StandardScaler`), never one-hot encoded.
- **Option C (Correct):** `−0.00004` is the change in `z` per **`$1`** of salary! Across a `$50,000` swing, the actual contribution to `z` is `−2.0`, larger than a 2-unit swing in `late_payments` (`+1.70`). Always standardize inputs before ranking features by coefficient magnitude.
- **Option D (Incorrect):** Logistic regression coefficients are unbounded real numbers and do not sum to `1.0` (that property belongs to Random Forest feature importances).

</details>

---

### 84. Question

A model has a weak predictor `age` whose unregularized coefficient is small (`−0.12`). The team compares L1 (Lasso) regularization against L2 (Ridge) regularization.

How do Lasso (L1) and Ridge (L2) differ in how they treat weak variables like `age`?

- [ ] **A.** Ridge (L2) removes `age` completely by forcing its coefficient to exact `0.0`, while Lasso (L1) keeps `age` with a small non-zero weight.
- [ ] **B.** Lasso (L1) can eliminate weak variables by driving their coefficients to exact `0.0` (sparse feature selection), whereas Ridge (L2) shrinks weak coefficients toward zero while keeping them in the model with small non-zero magnitudes.
- [ ] **C.** Both Lasso and Ridge increase the coefficient of `age` to make it equal to the strongest variable.
- [ ] **D.** Neither Lasso nor Ridge affects weak variables; they only shrink the intercept `b0`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** This reverses Lasso and Ridge.
- **Option B (Correct):** Because of the sharp corners of the L1 (`∑|βⱼ|`) constraint geometry, Lasso drives weak/redundant coefficients exactly to zero (eliminating them). Ridge's smooth L2 (`∑βⱼ²`) penalty shrinks coefficients smoothly toward zero without zeroing them out completely.
- **Option C (Incorrect):** Regularization *shrinks* coefficient magnitudes to curb variance/overfitting; it never inflates weak variables.
- **Option D (Incorrect):** Standard regularization penalizes feature slopes (`βⱼ`) and deliberately leaves the intercept (`b0`) unpenalized.

</details>

---

### 85. Question

A telecom retention team evaluates two tuned churn pipelines on a held-out test set:

| Model | Test Precision | Test Recall | Test F1 |
| :--- | :---: | :---: | :---: |
| Logistic Regression (`pre_scaled`) | 0.871 | 0.881 | 0.876 |
| Random Forest (`pre_plain`) | 0.879 | 0.873 | 0.876 |

Both models tie at **F1 = 0.876**, and the retention leadership needs to justify policy actions to executives.

According to the standard explainability tie-breaker rule, which model should be preferred and why?

- [ ] **A.** Random Forest, because combining hundreds of trees automatically guarantees higher explainability than a single equation.
- [ ] **B.** Random Forest, because any model with `pre_plain` is always preferred over `pre_scaled`.
- [ ] **C.** Neither—flip a coin because tied F1 scores mean both models have identical explainability.
- [ ] **D.** Logistic Regression, because on a tied F1 score its linear equation and scaled coefficients directly quantify how each variable drives churn risk, whereas a Random Forest's many trees cannot each be read individually.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **D**

#### Explanations:
- **Option A (Incorrect):** Combining hundreds of trees *reduces* explainability compared to a single transparent equation (a Random Forest is much closer to a black box).
- **Option B (Incorrect):** Avoiding scaling is a minor preprocessing convenience, not a tie-breaker over business explainability.
- **Option C (Incorrect):** Tied predictive performance (`F1 = 0.876`) is precisely when explainability, simplicity, and operational transparency act as the decisive tie-breaker.
- **Option D (Correct):** When predictive accuracy/F1 is tied, choosing the simpler, more interpretable model (`LogisticRegression`) gives stakeholders exact directional and quantitative insight into churn drivers without sacrificing predictive quality.

</details>

---

### 86. Question

A Random Forest churn model reports the following `.feature_importances_` table:

| Feature | Importance |
| :--- | :---: |
| `late_payments` | 0.34 |
| `tenure_months` | 0.25 |
| `contract_type_monthly` | 0.18 |
| `monthly_fee` | 0.13 |
| `used_mobile_app_yes` | 0.06 |
| `age` | 0.04 |

A stakeholder reads row 2 and says: *"Great—each extra month of tenure increases a customer's probability of churning by 25%!"*

Why is the stakeholder's interpretation completely wrong?

- [ ] **A.** Because `0.25` means tenure *decreases* churn probability by exactly 25% per month.
- [ ] **B.** Because `0.25` is the correlation coefficient between `tenure_months` and `age`.
- [ ] **C.** Because `0.25` represents `tenure_months`'s relative share (`25%`) of total impurity reduction across the forest's splits—it indicates neither the direction (up vs. down) nor the per-unit probability change.
- [ ] **D.** Because Random Forest importances are measured in months rather than percentages.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Feature importance gives *no* directional sign (neither +25% nor −25% probability shift per month).
- **Option B (Incorrect):** Tree feature importances measure normalized split impurity decrease, not pairwise feature correlation.
- **Option C (Correct):** `feature_importances_` sums to `1.00` (`0.34 + 0.25 + 0.18 + 0.13 + 0.06 + 0.04 = 1.00`) and reflects each feature's relative contribution to reducing node impurity across all trees. To determine whether higher tenure *lowers* or *raises* churn, you need directional tools (such as Logistic Regression coefficients, partial dependence plots, or SHAP values).
- **Option D (Incorrect):** Feature importances are dimensionless fractions summing to `1.0`.

</details>

---

### 87. Question

Using the scaled churn equation:

```rust
z = 0.0 + 1.8 * late_payments - 1.3 * tenure_months
churn_prob = 1 / (1 + e^(-z))
```

Customer A has average standardized features (`late_payments = 0`, `tenure_months = 0`), giving `z = 0.0` and `churn_prob = 0.50`. Customer B has the same tenure (`0`) but `+1` standard deviation higher `late_payments` (`late_payments = +1`).

Given `e^(−1.8) ≈ 0.165`, what happens to `churn_prob` for Customer B?

- [ ] **A.** `z` rises to `+1.8`, and `churn_prob` increases from `0.50` to approximately `0.858`.
- [ ] **B.** `z` rises to `+1.8`, so `churn_prob` becomes `1.80` (180%).
- [ ] **C.** `z` drops to `−1.8`, and `churn_prob` falls from `0.50` to approximately `0.142`.
- [ ] **D.** `churn_prob` stays at `0.50` because `tenure_months` did not change.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** For Customer B, `z = 0.0 + 1.8(1) − 1.3(0) = +1.8`. Plugging into the sigmoid gives `churn_prob = 1 / (1 + e^(−1.8)) ≈ 1 / (1 + 0.165) = 1 / 1.165 ≈ 0.858` (85.8%).
- **Option B (Incorrect):** Probabilities from the sigmoid function are strictly bounded in `(0, 1)`; `1.8` is the log-odds score `z`, not the probability.
- **Option C (Incorrect):** `late_payments` has a *positive* coefficient (`+1.8`), so increasing it makes `z` positive (`+1.8`), not negative.
- **Option D (Incorrect):** Changing `late_payments` directly shifts `z` and `churn_prob` even when `tenure_months` is held constant.

</details>

---

### 88. Question

An ML architect summarizes explainability and preprocessing trade-offs across Logistic Regression, Decision Tree, and Random Forest.

Which three statements are correct?

- [ ] **A.** A single shallow Decision Tree can be read directly as human-friendly `if / else` threshold rules, giving high local transparency.
- [ ] **B.** Logistic Regression trained on scaled inputs allows direct comparison of both sign and relative importance across numeric predictors via its coefficients.
- [ ] **C.** Random Forest is strictly more explainable than Logistic Regression because averaging 200 trees simplifies the decision rules into one linear formula.
- [ ] **D.** Standardizing features before regularized Logistic Regression ensures that the L1/L2 penalty treats all numeric features on an equal footing.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** A single shallow tree exposes explicit `if feature ≤ threshold` paths that stakeholders can follow step by step.
- **Option B (Correct):** Standardized inputs align feature units so coefficient signs show direction and coefficient magnitudes rank relative strength.
- **Option C (Incorrect):** Averaging 200 trees creates a complex non-linear ensemble that cannot be collapsed into a single readable linear formula, reducing explainability.
- **Option D (Correct):** Regularization penalizes coefficient size (`|βⱼ|` or `βⱼ²`); without scaling, features on small numeric scales carry larger raw coefficients and get penalized unfairly heavily.

</details>

---

### 89. Question

Why must numeric inputs be standardized with `StandardScaler` **before** fitting Ridge (L2) or Lasso (L1) regularized linear/logistic models?

- [ ] **A.** Because Ridge and Lasso throw a `ValueError` if any column has a mean different from zero.
- [ ] **B.** Because the penalty term (`α × ∑βⱼ²` or `α × ∑|βⱼ|`) shrinks raw coefficient sizes directly; without scaling, features with small numerical scales (which naturally require larger raw coefficients) are penalized much more harshly than features with huge numerical scales.
- [ ] **C.** Because `StandardScaler` converts Ridge into Lasso automatically.
- [ ] **D.** Because unscaled inputs make the regularization parameter `α` become negative.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Regularized models will execute without raising an error on unscaled inputs—making the unfair penalization a silent modeling bug!
- **Option B (Correct):** Regularization penalizes the numerical magnitude of each `βⱼ`. A feature measured in years (`1–8`) naturally needs a coefficient 1,000× larger than a feature measured in dollars (`10,000–60,000`) to have the same effect on `z`, so an unscaled penalty crushes the small-scale variable unfairly. Standardizing puts every `βⱼ` on a fair, unitless footing.
- **Option C (Incorrect):** Scaling does not change an L2 penalty into an L1 penalty.
- **Option D (Incorrect):** `α` is a user-chosen non-negative hyperparameter unaffected by feature scale.

</details>

---

### 90. Question

In Question 85, Logistic Regression and Random Forest tied at `F1 = 0.876`, so Logistic Regression won on explainability. Now suppose a different fraud-detection dataset exhibits strong non-linear feature interactions, and test performance shows:
- **Logistic Regression (`pre_scaled`):** Test `F1 = 0.710`
- **Random Forest (`pre_plain`):** Test `F1 = 0.915`

When is choosing Random Forest over Logistic Regression the stronger engineering decision?

- [ ] **A.** Never—Logistic Regression must always be deployed regardless of how large the F1 gap is.
- [ ] **B.** Only if Random Forest is trained without one-hot encoding.
- [ ] **C.** When Random Forest captures non-linear interactions to deliver a substantially higher held-out F1 (`0.915` vs `0.710`), making its predictive gain far outweigh the loss of simple linear coefficients (and explainability can be supplemented with feature importances or SHAP).
- [ ] **D.** Because `0.915` proves that Random Forest has linear coefficients that are easier to read than Logistic Regression.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Giving up over 20 percentage points of F1 (`0.915` → `0.710`) on fraud detection just for linear coefficients would cause massive financial losses.
- **Option B (Incorrect):** Categorical columns still need encoding for Random Forest.
- **Option C (Correct):** The explainability tie-breaker applies when models perform comparably (like a tie at `0.882`). When a non-linear ensemble dramatically outperforms a linear model (`0.915` vs `0.710`), the predictive lift justifies deploying Random Forest while using post-hoc tools (importances, partial dependence, SHAP) to explain key drivers.
- **Option D (Incorrect):** Random Forest does not have linear coefficients regardless of how high its F1 score is.

</details>

---
