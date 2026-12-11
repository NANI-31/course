### 1. Question

A data science learner reviews the course mental map and compares ordinary linear regression from Session 9.1 with regularization in Session 9.3.

What fundamental shift in modeling philosophy does regularization introduce compared to plain linear regression?

- [ ] **A.** It replaces continuous target prediction with probability prediction for binary outcomes.
- [ ] **B.** It moves from finding a single unconstrained best-fit line to controlling how much a model is allowed to trust its own coefficients.
- [ ] **C.** It discards gradient descent and replaces residual errors with categorical cross-entropy.
- [ ] **D.** It automatically removes all training rows whose residuals exceed one standard deviation.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Predicting probabilities for categorical outcomes is the focus of Logistic Regression in the next session, not regularization.
- **Option B (Correct):** Regularization shifts the modeling approach from an unconstrained best-fit line to constraining coefficient magnitudes so the model does not over-trust noisy or redundant features.
- **Option C (Incorrect):** Regularization still evaluates residual errors (SSE/MSE) and adds a coefficient penalty; it does not use categorical cross-entropy or drop gradient-based optimization.
- **Option D (Incorrect):** Regularization penalizes feature coefficients in the loss function rather than deleting training rows based on residual size.

</details>

---

### 2. Question

During a review session, two students are compared using the board-exam analogy from the pre-read: Student X memorizes every word of last year's question paper, while Student Y focuses on underlying concepts.

Which statements accurately map this analogy to machine learning generalization?

- [ ] **A.** Student X represents overfitting, achieving near-perfect training performance while struggling on unseen test questions.
- [ ] **B.** Student Y represents underfitting because scoring slightly lower on the past paper guarantees high bias.
- [ ] **C.** Student X exhibits high variance because the model clings tightly to peculiarities of a specific training sample.
- [ ] **D.** Student Y illustrates better generalization by learning patterns that transfer to unseen data.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C, D**

#### Explanations:
- **Option A (Correct):** Memorizing last year's paper mirrors overfitting—near-perfect scores on training data followed by poor performance when phrasing or inputs change.
- **Option B (Incorrect):** Student Y handles new questions confidently, which represents good generalization rather than underfitting (which fails on both past and new papers).
- **Option C (Correct):** High variance occurs when a flexible model fits noise and quirks specific to the training dataset.
- **Option D (Correct):** Learning underlying concepts rather than memorizing noise produces strong generalization to unseen test samples.

</details>

---

### 3. Question

An analyst evaluates a regression model and finds both training R² = 0.42 and test R² = 0.39, with high MAE on both splits.

Which diagnosis best explains this model's behavior?

- [ ] **A.** The model suffers from high bias and is underfitting the underlying pattern.
- [ ] **B.** The model suffers from high variance and has memorized training noise.
- [ ] **C.** The model requires a much larger Ridge penalty `alpha` to increase flexibility.
- [ ] **D.** The model exhibits severe multicollinearity solely because train and test R² are close.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Poor performance on both training and test sets is the classic symptom of high bias (underfitting), meaning the model is too simple or overly constrained to capture the real relationship.
- **Option B (Incorrect):** High variance (overfitting) produces strong training performance paired with noticeably worse test performance.
- **Option C (Incorrect):** Increasing `alpha` further constrains coefficients and increases bias, which worsens underfitting rather than adding flexibility.
- **Option D (Incorrect):** Close train and test scores indicate low variance rather than multicollinearity, and multicollinearity can still yield high R².

</details>

---

### 4. Question

Consider the bias-variance tradeoff in supervised regression modeling.

Which statements about bias and variance are accurate?

- [ ] **A.** A very simple model typically exhibits high bias and low variance.
- [ ] **B.** A very flexible model with many unconstrained predictors tends to have low bias and high variance.
- [ ] **C.** Reducing bias often tends to increase variance, and vice versa.
- [ ] **D.** Increasing regularization strength `alpha` decreases bias while increasing variance.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Overly simple models miss true patterns (high bias) while changing very little across training samples (low variance).
- **Option B (Correct):** Highly flexible models can closely fit training points (low bias) but also absorb random noise (high variance).
- **Option C (Correct):** The bias-variance tradeoff describes the tension where lowering one source of error generally raises the other.
- **Option D (Incorrect):** Increasing `alpha` restricts model flexibility, which reduces variance at the cost of higher bias.

</details>

---

### 5. Question

In Session 9.1, a plain `LinearRegression()` trained on just three clean housing predictors (`sqft`, `bedrooms`, `age_years`) showed almost no overfitting, whereas adding squared terms, interaction terms, and random noise columns in Session 9.3 caused severe overfitting.

Why does plain `LinearRegression()` become vulnerable to overfitting when extra redundant and noisy features are introduced?

- [ ] **A.** Plain `LinearRegression()` automatically drops rows whenever feature count exceeds 10.
- [ ] **B.** Plain `LinearRegression()` has no constraint on coefficient size, so it uses the extra degrees of freedom to fit noise and offset correlated columns with extreme weights.
- [ ] **C.** Adding noise columns forces `LinearRegression()` to switch from minimizing MSE to minimizing MAE.
- [ ] **D.** Plain `LinearRegression()` applies an implicit L1 penalty that zeros out the three original predictors.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `LinearRegression()` uses all training rows passed to `.fit()` regardless of feature count.
- **Option B (Correct):** Without any regularization penalty on coefficient magnitude, OLS freely assigns large or offsetting weights to redundant and noisy predictors to minimize training error.
- **Option C (Incorrect):** `LinearRegression()` always minimizes squared error regardless of the number of features.
- **Option D (Incorrect):** Ordinary linear regression has zero regularization penalty; only Lasso uses an L1 penalty.

</details>

---

### 6. Question

An engineer inspects a correlation matrix created with `df.corr(numeric_only=True)` on a housing dataset and observes `sqft` vs `num_rooms` = `+0.979` and `age_years` vs `distance_center_km` = `+0.973`.

Which conclusions are directly supported by these correlation values?

- [ ] **A.** Strong positive correlations (`|r| > 0.7`) indicate that pairs of independent predictors move closely together, signaling multicollinearity.
- [ ] **B.** Positive correlation between `sqft` and `num_rooms` guarantees that plain linear regression will assign both features equal positive weights.
- [ ] **C.** Multicollinearity makes it difficult for plain linear regression to isolate which correlated predictor truly drives `price_lakhs`.
- [ ] **D.** Any dataset with `|r| > 0.7` between two predictors must have a test R² below `0.5`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C**

#### Explanations:
- **Option A (Correct):** Absolute correlations above roughly `0.7` represent strong relationships, and strong predictor-to-predictor correlations signal multicollinearity.
- **Option B (Incorrect):** Under multicollinearity, plain OLS often splits weight arbitrarily—giving one feature a huge weight and another a tiny or even sign-flipped weight.
- **Option C (Correct):** When predictors move together, the model cannot easily separate their individual causal contributions to the target.
- **Option D (Incorrect):** Multicollinear datasets frequently achieve very high test R² (for example, `0.997` in the notebook baseline) even while individual coefficients are unstable.

</details>

---

### 7. Question

A plain `LinearRegression()` model trained on the multicollinear housing dataset achieves a test R² of `0.9979`, yet assigns `distance_center_km` a positive coefficient of `+0.529` despite its `-0.968` correlation with `price_lakhs`.

What key lesson from the course notes does this scenario demonstrate?

- [ ] **A.** High predictive R² proves every individual coefficient reflects true domain causality.
- [ ] **B.** High test R² can coexist with unstable, counterintuitive coefficients when predictors are multicollinear.
- [ ] **C.** A positive coefficient automatically means the correlation matrix was computed on strings instead of numbers.
- [ ] **D.** Test R² above `0.99` guarantees the model is underfitting.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Good predictions do not validate individual coefficient explanations under multicollinearity.
- **Option B (Correct):** As warned in the notes, predictive accuracy can look excellent while individual feature weights become arbitrary, sign-flipped, or unstable across samples.
- **Option C (Incorrect):** `corr(numeric_only=True)` computes valid numeric correlations; the sign flip arises from collinearity among predictors during OLS fitting.
- **Option D (Incorrect):** A test R² near `1.0` indicates strong predictive fit, not underfitting.

</details>

---

### 8. Question

In the pre-read, Ridge regression is compared to setting a fixed Diwali shopping budget across gifts for the whole family.

What core property of Ridge (L2) regularization does this analogy highlight?

- [ ] **A.** Ridge completely excludes some family members (features) by setting their budgets (coefficients) to exactly zero.
- [ ] **B.** Ridge keeps every feature in the model while capping overall coefficient magnitudes so no single feature is over-weighted.
- [ ] **C.** Ridge doubles the budget for correlated features to amplify their coefficients.
- [ ] **D.** Ridge removes the intercept term so all predictions pass through the origin.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Dropping items entirely corresponds to the wardrobe-decluttering analogy for Lasso (L1), not Ridge.
- **Option B (Correct):** Just as a budget cap keeps every gift purchase modest without skipping anyone, Ridge shrinks all coefficients toward zero while retaining every feature.
- **Option C (Incorrect):** Ridge shrinks coefficients proportionally rather than doubling them.
- **Option D (Incorrect):** Ridge penalizes feature weights `wᵢ`, not the intercept term, and does not force predictions through the origin.

</details>

---

### 9. Question

Compare the mathematical penalty terms added to the regression loss function in Ridge (L2) and Lasso (L1) regularization.

Which statements correctly describe the two loss formulations?

- [ ] **A.** Ridge adds `α · ∑ wᵢ²` (penalty proportional to the sum of squared coefficients).
- [ ] **B.** Lasso adds `α · ∑ |wᵢ|` (penalty proportional to the sum of absolute coefficients).
- [ ] **C.** When `α = 0`, both Ridge and Lasso losses reduce mathematically to ordinary unregularized linear regression.
- [ ] **D.** Ridge penalizes only positive coefficients, whereas Lasso penalizes only negative coefficients.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** L2 regularization penalizes the sum of squared weights scaled by `α` (`λ`).
- **Option B (Correct):** L1 regularization penalizes the sum of absolute weights scaled by `α` (`λ`).
- **Option C (Correct):** Setting `α = 0` eliminates the penalty term, leaving only the unregularized error loss.
- **Option D (Incorrect):** Both `wᵢ²` and `|wᵢ|` are non-negative functions that penalize positive and negative coefficients symmetrically based on magnitude.

</details>

---

### 10. Question

An ML practitioner compares how Ridge and Lasso treat a pair of strongly correlated predictors such as `Bedrooms` and `Bedrooms_sq` in the extended housing dataset.

Which behavioral difference between Ridge and Lasso is described in the course materials?

- [ ] **A.** Ridge tends to distribute shrinkage across correlated features, keeping both with smaller non-zero weights.
- [ ] **B.** Lasso tends to keep one correlated feature and drive the redundant partner's coefficient to `0.0`.
- [ ] **C.** Ridge always sets the smaller correlated feature's coefficient to exactly `0.0` before shrinking the other.
- [ ] **D.** Lasso guarantees that correlated features receive identical non-zero weights.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** Because L2 penalizes squared weights, splitting weight across two correlated features produces a smaller `w₁² + w₂²` than concentrating it on one, stabilizing both.
- **Option B (Correct):** In the pre-read, `Lasso(alpha=1.0)` drove `Bedrooms` to `0.0` while retaining signal in the correlated `Bedrooms_sq` term.
- **Option C (Incorrect):** Ridge shrinks coefficients toward zero asymptotically without forcing them to exact zero.
- **Option D (Incorrect):** Splitting weight evenly is characteristic of Ridge (and ElasticNet's L2 component), whereas pure Lasso arbitrarily picks one and zeros the other.

</details>

---

### 11. Question

Review the course comparison of evaluation metrics for regression: MAE, MSE, and R².

Why do the course notes and video summary highlight R² as easier to interpret than MAE or MSE when evaluating `price_lakhs`?

- [ ] **A.** R² is always positive, whereas MAE and MSE can become negative.
- [ ] **B.** MAE and MSE depend on the target variable's scale/units, whereas R² is scale-independent and measures variance explained relative to the mean baseline.
- [ ] **C.** R² automatically penalizes coefficient size just like Ridge regression.
- [ ] **D.** MSE cannot be computed on held-out test sets.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** MAE and MSE are always non-negative (`≥ 0`), whereas R² can be negative when predictions perform worse than predicting the target mean.
- **Option B (Correct):** An MSE of `1,099` is hard to judge without knowing whether prices are in thousands or tens of millions; R² (`1 - SSE/SST`) provides a scale-independent benchmark.
- **Option C (Incorrect):** R² measures goodness of fit and contains no coefficient penalty term.
- **Option D (Incorrect):** MSE, MAE, and R² can all be computed on both training and test splits.

</details>

---

### 12. Question

Examine the R² interpretation table from the notes (`R² = 1 - SSE / SST`).

Which statements about R² values are mathematically valid according to the notes?

- [ ] **A.** An R² close to `1` indicates a very strong fit where residual errors are tiny compared to total target variance.
- [ ] **B.** An R² of `0` indicates performance comparable to always predicting the target mean.
- [ ] **C.** An R² below `0` is possible and occurs when `SSE > SST`, meaning the model predicts worse than the target mean.
- [ ] **D.** An R² value can exceed `+1.0` when regularization reduces variance.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** When `SSE` approaches `0`, `1 - SSE/SST` approaches `1`, indicating near-perfect predictions.
- **Option B (Correct):** Predicting the sample mean yields `SSE = SST`, so `R² = 1 - 1 = 0`.
- **Option C (Correct):** The notes explicitly show `actual=[1,2,3]`, `pred=[2,3,4]` yields `SSE=3`, `SST=2`, and `R² = -0.5`.
- **Option D (Incorrect):** Because `SSE ≥ 0` and `SST > 0`, `1 - SSE/SST` can never exceed `1.0`.

</details>

---

### 13. Question

A team uses ElasticNet regression, whose loss function combines L1 and L2 penalties using two hyperparameters: `alpha` and `l1_ratio`.

What roles do `alpha` and `l1_ratio` play in `ElasticNet(alpha=..., l1_ratio=...)`?

- [ ] **A.** `alpha` controls the overall strength of regularization, while `l1_ratio` controls the blend between L1 (Lasso) and L2 (Ridge) penalties.
- [ ] **B.** Setting `l1_ratio = 1.0` makes ElasticNet behave like pure Ridge regression.
- [ ] **C.** Setting `l1_ratio = 0.0` makes ElasticNet behave like pure Ridge regression.
- [ ] **D.** Tuning `alpha` alone while ignoring `l1_ratio` silently fixes the L1/L2 mix at its default value.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C, D**

#### Explanations:
- **Option A (Correct):** `alpha` scales the combined penalty, and `l1_ratio` weights the L1 term (`l1_ratio`) vs the L2 term (`1 - l1_ratio`).
- **Option B (Incorrect):** `l1_ratio = 1.0` gives 100% weight to L1 (pure Lasso behavior) and 0% to L2.
- **Option C (Correct):** `l1_ratio = 0.0` puts 100% weight on `(1 - l1_ratio) = 1.0` for the L2 term, matching Ridge behavior.
- **Option D (Correct):** The pre-read warns that forgetting `l1_ratio` leaves the L1/L2 balance frozen at the default (`0.5`), so both hyperparameters should be tuned together (e.g., via `GridSearchCV`).

</details>

---

### 14. Question

Look at the course roadmap's "Course Value" connection for Regularization.

Where does the same "shrink-the-parameters" regularization principle reappear later in the curriculum?

- [ ] **A.** As weight decay in neural networks and large language model (LLM) training.
- [ ] **B.** As one-hot encoding for string columns in Pandas.
- [ ] **C.** As inner joins in relational SQL queries.
- [ ] **D.** As train-test splitting without a random seed.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** The Mental Map explicitly notes that shrinking parameters via L2 regularization reappears as weight decay in neural networks and LLM training.
- **Option B (Incorrect):** One-hot encoding transforms categorical variables into binary columns and does not shrink model weights.
- **Option C (Incorrect):** SQL joins combine relational tables rather than penalizing model parameters.
- **Option D (Incorrect):** `train_test_split` partitions data; omitting `random_state` affects reproducibility, not parameter shrinkage.

</details>

---

### 15. Question

An analyst trains a `Lasso` model with a very large `alpha` value and observes that test R² drops sharply after peaking at a moderate `alpha`.

What caused test R² to decline when `alpha` became too large?

- [ ] **A.** The model began overfitting random noise columns more aggressively.
- [ ] **B.** The excessive L1 penalty zeroed out genuinely predictive features, introducing high bias (underfitting).
- [ ] **C.** `Lasso` automatically converted the L1 penalty into plain OLS when `alpha > 5`.
- [ ] **D.** `train_test_split` leaked test rows into the training fold at high `alpha`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Higher `alpha` shrinks and eliminates features, reducing variance rather than overfitting noise.
- **Option B (Correct):** As seen in the pre-read (`alpha=5` -> `0.958` R², `alpha=10` -> `0.949` R²), overly large `alpha` discards genuinely useful predictors and causes underfitting.
- **Option C (Incorrect):** Larger `alpha` increases regularization strength; only `alpha = 0` corresponds to unregularized OLS.
- **Option D (Incorrect):** `alpha` is an estimator hyperparameter and has no effect on how data was previously split.

</details>

---

### 16. Question

A colleague says: "If I want to detect whether my regression model is overfitting, I should just check if training R² is above 0.95."

Why is this reasoning flawed, and what is the proper diagnostic check?

- [ ] **A.** High training R² alone cannot distinguish good generalization from memorization; you must compare training and held-out test metrics side by side to check for a large train-test gap.
- [ ] **B.** Training R² above 0.95 always proves the model is underfitting.
- [ ] **C.** Overfitting is diagnosed by checking whether the training MAE is larger than the test MAE.
- [ ] **D.** Regularization should only be applied when training R² is below 0.50.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** As warned in the pre-read, a near-perfect training score can hide severe overfitting; comparing train vs test MAE/R² reveals whether generalization failed.
- **Option B (Incorrect):** Underfitting exhibits poor scores on both train and test sets, not >0.95 on train.
- **Option C (Incorrect):** Overfitting shows *lower* training error (and higher train R²) compared to noticeably worse test error.
- **Option D (Incorrect):** When training R² is below 0.50 on both train and test, the model is underfitting, where adding regularization makes it worse.

</details>

---

### 17. Question

Suppose you want to select among plain `LinearRegression`, `Ridge`, `Lasso`, and `ElasticNet` based on the decision flowchart in the pre-read.

Which decision rules align with the course flowchart?

- [ ] **A.** If there is no large train-test gap and coefficients are sensible, the plain `LinearRegression` baseline may be sufficient.
- [ ] **B.** If there is a large train-test gap and you suspect many irrelevant or redundant features, try `Lasso` or `ElasticNet`.
- [ ] **C.** If you do not want to drop features and primarily want coefficient stability under multicollinearity, try `Ridge`.
- [ ] **D.** Always deploy `Lasso` without running a plain `LinearRegression` baseline or checking held-out test scores.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** The flowchart routes directly to keeping the baseline when no large train-test gap exists.
- **Option B (Correct):** When irrelevant/redundant features are suspected, Lasso (or ElasticNet) helps by zeroing out noisy predictors.
- **Option C (Correct):** Ridge retains all predictors while stabilizing correlated weights.
- **Option D (Incorrect):** The pre-read stresses that regularization must always be compared against an unregularized baseline on held-out data rather than assumed to win.

</details>

---

### 18. Question

In `regularisation.ipynb`, the instructor repeatedly samples 80% of `X_train` using 10 different random seeds (`seed = 1..10`) and refits `LinearRegression()` vs `Ridge(alpha=100)`.

What does this resampling experiment demonstrate?

- [ ] **A.** Plain `LinearRegression()` coefficients swing wildly (even flipping sign) across slightly different training subsets due to multicollinearity.
- [ ] **B.** `Ridge(alpha=100)` keeps coefficients tightly clustered across all 10 seeds, improving model stability and reliability.
- [ ] **C.** Subsampling 80% of `X_train` converts `LinearRegression` into an L1 feature-selection algorithm.
- [ ] **D.** `Ridge(alpha=100)` forces all four coefficients to change sign identically on every odd seed.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** In the notebook, `num_rooms` ranged from `0.865` to `3.254` and `age_years` flipped from `-0.597` to `+0.093` across seeds under OLS.
- **Option B (Correct):** Under `Ridge(alpha=100)`, `sqft` stayed in `0.052–0.055` and `num_rooms` stayed in `0.011–0.040`, proving much greater parameter stability.
- **Option C (Incorrect):** Resampling rows does not change the OLS objective function into an L1 penalty.
- **Option D (Incorrect):** Ridge stabilizes magnitudes and reduces erratic sign flips rather than forcing periodic sign changes.

</details>

---

### 19. Question

An analyst inspects the `housing_extended.csv` experiment in the pre-read and sees that `Lasso(alpha=1.0)` sets `Bedrooms` to `0.0` while keeping `Bedrooms_sq` nonzero.

How should the analyst interpret `Bedrooms` receiving a coefficient of `0.0`?

- [ ] **A.** `Bedrooms` has zero true relationship with house price in the real world.
- [ ] **B.** Lasso eliminated `Bedrooms` because its predictive information was redundant with correlated features such as `Bedrooms_sq`, so keeping one sufficed.
- [ ] **C.** `Lasso` crashed during optimization and defaulted `Bedrooms` to zero.
- [ ] **D.** The column `Bedrooms` contained only missing values (`NaN`).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** A zero coefficient in Lasso does not prove zero real-world causal relevance when correlated features exist; it indicates redundancy given the remaining active features.
- **Option B (Correct):** The pre-read explicitly explains that `Bedrooms`'s signal was captured through `Bedrooms_sq`, so Lasso kept one and zeroed the other.
- **Option C (Incorrect):** Zeroing coefficients is the intended mathematical behavior of the L1 penalty, not a crash.
- **Option D (Incorrect):** Scikit-Learn's `Lasso.fit` raises a ValueError on `NaN` inputs rather than silently assigning `0.0`.

</details>

---

### 20. Question

Which statement accurately contrasts "coefficient shrinkage" (Ridge) with "automatic feature selection" (Lasso)?

- [ ] **A.** Ridge shrinks coefficients proportionally toward zero while retaining every feature; Lasso can shrink weak or redundant coefficients all the way to exact zero, effectively removing them.
- [ ] **B.** Both Ridge and Lasso always remove at least 50% of input features whenever `alpha > 0`.
- [ ] **C.** Ridge performs feature selection by deleting columns from the pandas DataFrame in place.
- [ ] **D.** Lasso increases the magnitude of noisy coefficients so they stand out during inspection.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Ridge only shrinks weights continuously toward zero, whereas Lasso's L1 geometry produces exact zeros for automatic feature selection.
- **Option B (Incorrect):** Ridge does not zero out features at all, and Lasso with small `alpha` (e.g., `0.01` in the pre-read) can retain `17 / 17` nonzero coefficients.
- **Option C (Incorrect):** Neither Ridge nor Lasso mutates the input pandas DataFrame; they learn a `.coef_` array.
- **Option D (Incorrect):** Regularization penalizes and shrinks coefficient magnitudes; it never amplifies noisy weights.

</details>

---

### 21. Question

When tuning the `alpha` hyperparameter for Ridge or Lasso, which practices are recommended in the course notes and video summary?

- [ ] **A.** Test multiple candidate `alpha` values spanning orders of magnitude (e.g., `0.001, 0.01, 0.1, 1, 10, 100`).
- [ ] **B.** Select the `alpha` that maximizes training R², because test R² is irrelevant once regularization is enabled.
- [ ] **C.** Evaluate candidate models on held-out validation/test data or via cross-validation rather than tuning on training error alone.
- [ ] **D.** Always set `alpha` to the largest floating-point number supported so variance becomes zero.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C**

#### Explanations:
- **Option A (Correct):** Both the notes and pre-read sweep `alpha` across multiple scales to locate the sweet spot between under- and over-regularization.
- **Option B (Incorrect):** Training R² is always highest at `alpha = 0` (plain OLS); selecting `alpha` on training R² would never choose regularization.
- **Option C (Correct):** Held-out data or cross-validation measures true generalization performance across `alpha` candidates.
- **Option D (Incorrect):** Excessively huge `alpha` drives all weights near or to zero, causing severe underfitting.

</details>

---

### 22. Question

A data scientist writes `Ridge(alpha=1.0)` and `Lasso(alpha=1.0)` on a dataset with 100 features, where 60 features are pure noise and 20 pairs are strongly correlated.

Which modeling strategies are most aligned with the course guidance?

- [ ] **A.** Use `Lasso` if the top priority is sparse feature selection to discard the 60 pure-noise columns.
- [ ] **B.** Use `ElasticNet` to combine L1 sparsity (dropping noise) with L2 grouping/stability across the correlated pairs, tuning both `alpha` and `l1_ratio`.
- [ ] **C.** Use plain `LinearRegression` without regularization because 100 features guarantee zero overfitting.
- [ ] **D.** Compare regularized models against an unregularized baseline on held-out data before finalizing the choice.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Lasso excels at zeroing out irrelevant/noisy predictors in high-dimensional noisy datasets.
- **Option B (Correct):** ElasticNet blends L1 elimination with L2 stabilization, making it ideal when both noisy features and correlated groups are present.
- **Option C (Incorrect):** Having many noisy and correlated features dramatically increases overfitting risk under plain OLS.
- **Option D (Correct):** Benchmarking against the unregularized baseline on held-out data verifies that regularization actually improves generalization.

</details>

---

### 23. Question

In `18. Regularization_Notes.md`, the author notes that for `housing_multicollinear.csv`, plain `LinearRegression()` achieved train R² ≈ `0.999` and test R² ≈ `0.997`.

Why was regularization still valuable on that dataset even though there was no train-test R² overfitting gap?

- [ ] **A.** Because regularization fixed severe coefficient instability caused by multicollinearity across predictors.
- [ ] **B.** Because `Ridge` increased the training R² from `0.999` to `1.050`.
- [ ] **C.** Because `Lasso` proved that `sqft` had a correlation of `0.0` with `price_lakhs`.
- [ ] **D.** Because regularization eliminates the need for splitting data into `X_train` and `X_test`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** The notes explicitly emphasize that even without a train-test R² gap, multicollinearity produces unstable explanations that Ridge stabilizes.
- **Option B (Incorrect):** R² cannot exceed `1.0`, and adding regularization lowers (not raises) training R².
- **Option C (Incorrect):** `sqft` had a correlation of `0.9985` with `price_lakhs` and remained the single active feature in `Lasso(alpha=6)`.
- **Option D (Incorrect):** Train/test splitting or cross-validation remains essential for evaluating regularized models and tuning `alpha`.

</details>

---

### 24. Question

Look closely at the video summary's rules of thumb for interpreting R² scores on regression tasks.

Which statements match the video summary's R² guidelines?

- [ ] **A.** `R² = 1` represents perfect predictions.
- [ ] **B.** `R² = 0` represents average/mean-baseline performance.
- [ ] **C.** `R² < 0` indicates predictions worse than the mean baseline.
- [ ] **D.** `R²` values below `0.5` are considered strong model performance for linear regression.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `SSE = 0` gives `R² = 1`, meaning exact predictions for every point.
- **Option B (Correct):** Predicting the target mean yields `R² = 0`.
- **Option C (Correct):** Negative R² occurs when model errors exceed the variance around the mean (`SSE > SST`).
- **Option D (Incorrect):** The video summary explicitly states that values less than `0.5` are considered poor model performance.

</details>

---

### 25. Question

In `ElasticNet`, how does changing `l1_ratio` from `0.3` to `0.7` (at fixed `alpha = 1.0`) typically affect the learned coefficients?

- [ ] **A.** Moving `l1_ratio` toward `0.7` puts more weight on the L1 penalty, typically zeroing out more coefficients than `l1_ratio = 0.3`.
- [ ] **B.** Moving `l1_ratio` toward `0.7` makes the model behave closer to pure Ridge, keeping more nonzero coefficients.
- [ ] **C.** `l1_ratio` only affects `max_iter` and has zero effect on `.coef_`.
- [ ] **D.** Setting `l1_ratio = 0.7` automatically sets `alpha = 0.7` internally.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Increasing `l1_ratio` shifts the ElasticNet penalty blend toward L1 (Lasso), producing sparser models with more exact zeros (tested directly in Exercise 5 of the pre-read).
- **Option B (Incorrect):** Moving `l1_ratio` toward `0.0` (not `1.0`) approaches Ridge behavior.
- **Option C (Incorrect):** `l1_ratio` directly weights the L1 vs L2 terms in the objective function, changing `.coef_`.
- **Option D (Incorrect):** `alpha` and `l1_ratio` are independent hyperparameters.

</details>

---

### 26. Question

An ML student writes down the standard linear regression objective before adding regularization: `L(w) = (1/n) · ∑ (y - ŷ)²`, where `ŷ = W·X` (plus intercept).

Why can minimizing `L(w)` alone lead to unstable models when features are strongly correlated?

- [ ] **A.** Because `L(w)` only measures prediction errors and places no penalty on coefficient magnitudes, allowing correlated predictors to take arbitrarily large offsetting weights.
- [ ] **B.** Because `L(w)` multiplies `y` by `0` whenever two predictors share correlation above `0.7`.
- [ ] **C.** Because `L(w)` forces all feature weights to be strictly positive integers.
- [ ] **D.** Because `L(w)` automatically adds an L1 penalty of `alpha = 1.0`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** As explained in the video summary and notes, standard MSE loss ignores coefficient sizes, so correlated predictors can cancel each other out with huge opposite weights without worsening training MSE.
- **Option B (Incorrect):** MSE loss does not inspect feature correlations or zero out targets.
- **Option C (Incorrect):** OLS weights are continuous real numbers and can be positive or negative.
- **Option D (Incorrect):** Standard OLS loss has no L1 or L2 penalty term.

</details>

---

### 27. Question

Review the comparison table in Section E of `18. Regularization_Pre-Read.md` (`housing_extended.csv` with 17 predictors at `alpha = 1.0`):

```rust
Model                                | Test MAE | Test R² | Nonzero
Plain LinearRegression               | 6.32     | 0.917   | 17 / 17
Ridge (alpha=1.0)                    | 5.75     | 0.930   | 17 / 17
Lasso (alpha=1.0)                    | 4.56     | 0.957   | 9 / 17
ElasticNet (alpha=1.0, l1_ratio=0.5) | 4.66     | 0.953   | 12 / 17
```

Which conclusions are accurately supported by this table?

- [ ] **A.** Every regularized model beat the plain `LinearRegression` baseline on both Test MAE and Test R².
- [ ] **B.** `ElasticNet(alpha=1.0, l1_ratio=0.5)` retained more features (`12`) than `Lasso` (`9`) and fewer than `Ridge` (`17`).
- [ ] **C.** This ranking proves `Lasso` will always outperform `Ridge` and `LinearRegression` on every dataset.
- [ ] **D.** `Ridge` kept all `17` features active while still lowering Test MAE from `6.32` to `5.75`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** All three regularized estimators achieved lower Test MAE (`5.75`, `4.56`, `4.66` < `6.32`) and higher Test R² (`0.930`, `0.957`, `0.953` > `0.917`) than plain OLS.
- **Option B (Correct):** ElasticNet's 50/50 L1/L2 blend produced intermediate sparsity (`12 / 17`) between Lasso (`9 / 17`) and Ridge (`17 / 17`).
- **Option C (Incorrect):** The pre-read explicitly warns that this ranking is dataset-dependent—with fewer noisy features or more rows, plain linear regression or Ridge can easily win.
- **Option D (Correct):** Ridge retained `17 / 17` nonzero coefficients while improving Test MAE to `5.75`.

</details>

---

### 28. Question

Look at the Ridge `alpha` sweep results from `18. Regularization_Pre-Read.md`:

```rust
alpha | Test R² | L2 norm of coefficients
0.01  | 0.917   | 10.47
0.1   | 0.921   | 8.95
1     | 0.930   | 4.52
10    | 0.942   | 2.76
100   | 0.956   | 1.38
```

What pattern does this table illustrate, and what caveat does the pre-read attach to pushing `alpha` even higher (`1000+`)?

- [ ] **A.** As `alpha` rises from `0.01` to `100`, the L2 norm shrinks monotonically (`10.47` -> `1.38`) while Test R² rises (`0.917` -> `0.956`); however, at `alpha = 1000` and beyond, Test R² begins falling as real signal is blurred out.
- [ ] **B.** Larger `alpha` increases the L2 norm of coefficients (`1.38` -> `10.47`), causing overfitting.
- [ ] **C.** Higher `alpha` is always better in Ridge because Ridge never introduces bias.
- [ ] **D.** At `alpha = 100`, the L2 norm drops to `0.00` because Ridge eliminates all 17 features.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Increasing `alpha` continuously shrinks the L2 coefficient norm; here Test R² improves up to `100`, but pushing to `1000+` eventually degrades Test R² by introducing underfitting bias.
- **Option B (Incorrect):** The L2 norm *decreases* from `10.47` down to `1.38` as `alpha` increases.
- **Option C (Incorrect):** Excessive Ridge regularization introduces bias and degrades generalization.
- **Option D (Incorrect):** At `alpha = 100`, the L2 norm is `1.38` (nonzero), and Ridge never zeroes out features cleanly like Lasso.

</details>

---

### 29. Question

In `18. Regularization_Notes.md`, the notations `n` and `m` are defined for the regression table.

What do `n` and `m` represent in the notes' formulation?

- [ ] **A.** `n` is the number of observations (rows), and `m` is the number of independent features excluding the target.
- [ ] **B.** `n` is the number of target columns, and `m` is the value of `alpha`.
- [ ] **C.** `n` is the number of zeroed coefficients, and `m` is the number of folds in cross-validation.
- [ ] **D.** `n` is the intercept `w₀`, and `m` is the training R².

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** The notes explicitly define `n` as the number of observations and `m` as the number of independent variables excluding the target (`y`).
- **Option B (Incorrect):** Regression has 1 target variable `y`, and `m` counts predictors, not `alpha`.
- **Option C (Incorrect):** Neither `n` nor `m` refers to zeroed coefficients or CV folds in the notes.
- **Option D (Incorrect):** `n` and `m` specify dataset dimensions (rows and predictor count), not model parameters or scores.

</details>

---

### 30. Question

Consider the difference between **correlation** and **multicollinearity** as discussed in the course materials.

Which statements accurately distinguish correlation from multicollinearity?

- [ ] **A.** Correlation usually refers to the pairwise linear relationship between two variables (including predictor-to-target or predictor-to-predictor).
- [ ] **B.** Multicollinearity specifically refers to high correlation/redundancy among two or more independent predictor features (`X`), making individual coefficient attribution ambiguous.
- [ ] **C.** High correlation between a predictor and the target `y` (e.g., `sqft` vs `price_lakhs` = `0.998`) is undesirable multicollinearity that must be eliminated.
- [ ] **D.** Multicollinearity is harmless for individual coefficient interpretability as long as `df.corr()` shows positive numbers.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** Pairwise correlation measures how any two numeric columns move together.
- **Option B (Correct):** Multicollinearity is overlap among independent predictors (`X`), which destabilizes learned weights.
- **Option C (Incorrect):** Strong correlation between a predictor and the target `y` is desirable predictive signal, not multicollinearity.
- **Option D (Incorrect):** Predictor-to-predictor correlation directly harms individual coefficient stability and interpretability regardless of sign.

</details>

---

### 31. Question

A data analyst runs `Lasso(alpha=1.0)` on a dataset without increasing `max_iter` from its default (`1000`), and later compares it with `Lasso(alpha=1.0, max_iter=10000)` as shown in the pre-read.

Why does the pre-read pass `max_iter=10000` to `Lasso` and `ElasticNet`?

- [ ] **A.** To ensure iterative coordinate-descent optimization has enough iterations to converge cleanly on correlated or unscaled features.
- [ ] **B.** Because `max_iter=10000` forces `Lasso` to sample 10,000 rows from the CSV file.
- [ ] **C.** Because without `max_iter=10000`, `Lasso` silently switches to L2 Ridge regularization.
- [ ] **D.** To lock the random train/test split to seed `10000`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Lasso and ElasticNet solve convex problems iteratively (coordinate descent), and correlated or unscaled predictors often require more iterations (`max_iter=10000`) to avoid `ConvergenceWarning`.
- **Option B (Incorrect):** `max_iter` limits optimization steps, not dataset row sampling.
- **Option C (Incorrect):** `max_iter` never alters the L1/L2 penalty formulation.
- **Option D (Incorrect):** `random_state` in `train_test_split` controls split reproducibility, not `max_iter`.

</details>

---

### 32. Question

Examine the "Real-Life Value" box in the Session 9.3 Mental Map.

Which real-world business risk does regularization directly mitigate according to the pre-read?

- [ ] **A.** Preventing a sales-forecast or pricing model from over-trusting noisy, one-off historical data points.
- [ ] **B.** Guaranteeing 100% revenue growth regardless of market conditions.
- [ ] **C.** Automatically encrypting customer credit card numbers in SQL databases.
- [ ] **D.** Eliminating the need to collect historical pricing records.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** The Mental Map explicitly highlights keeping a sales-forecast or pricing model from over-trusting noisy, one-off data points.
- **Option B (Incorrect):** Regularization improves model generalization, not business guarantees.
- **Option C (Incorrect):** Data security/encryption is unrelated to coefficient penalties.
- **Option D (Incorrect):** Supervised models still require training data to learn patterns.

</details>

---

### 33. Question

Why can the L1 penalty (`∑ |wᵢ|`) drive coefficients to exact zero, whereas the L2 penalty (`∑ wᵢ²`) typically shrinks coefficients near zero without reaching exact zero?

Which explanation accurately describes their behavior as covered in the session?

- [ ] **A.** Near zero, squared values `wᵢ²` shrink much faster than `|wᵢ|` (e.g., `(0.01)² = 0.0001` vs `|0.01| = 0.01`), so L2 loses incentive to push tiny weights all the way to `0`, whereas L1 still penalizes tiny weights linearly and can push them to exact `0.0`.
- [ ] **B.** L2 adds a constant penalty `+1` to every weight so no weight can fall below `1`.
- [ ] **C.** Scikit-Learn hard-codes `Ridge` to forbid `0.0` in `.coef_` by adding `1e-5` after fitting.
- [ ] **D.** L1 ignores the MSE term completely whenever `alpha > 0`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Because `w²` becomes negligible near zero while `|w|` retains constant slope (`±1`), L1 exerts constant shrinkage pressure right down to exact `0.0`, whereas L2 tapers off smoothly near zero.
- **Option B (Incorrect):** L2 adds `α · ∑ wᵢ²`, not `+1`.
- **Option C (Incorrect):** Scikit-Learn does not add `1e-5` to Ridge coefficients; asymptotic non-zero shrinkage is a mathematical property of the L2 objective.
- **Option D (Incorrect):** Lasso balances `(sum of squared errors) + α · ∑ |wᵢ|`; it does not drop the error term.

</details>

---

### 34. Question

Look at the `Lasso` `alpha` sweep table in `18. Regularization_Pre-Read.md`:

```rust
alpha | Test R² | Nonzero coefficients
0.01  | 0.920   | 17 / 17
0.1   | 0.935   | 15 / 17
1     | 0.957   | 9 / 17
5     | 0.958   | 5 / 17
10    | 0.949   | 4 / 17
```

Which insights can be drawn from this progression?

- [ ] **A.** Increasing `alpha` monotonically reduces (or keeps non-increasing) the number of nonzero features (`17 -> 15 -> 9 -> 5 -> 4`).
- [ ] **B.** Peak test generalization among these candidates occurs at `alpha = 5` (`R² = 0.958`) with only `5` active features.
- [ ] **C.** Increasing `alpha` from `5` to `10` causes underfitting because dropping from `5` to `4` features removes useful predictive signal.
- [ ] **D.** At `alpha = 0.01`, Lasso already zeroed out half of the 17 features.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Higher L1 penalties prune progressively more coefficients from `17` down to `4`.
- **Option B (Correct):** `alpha = 5` achieves the highest Test R² (`0.958`) in this sweep while retaining just `5 / 17` features.
- **Option C (Correct):** At `alpha = 10`, Test R² drops from `0.958` to `0.949` as useful signal is eliminated (bias increases).
- **Option D (Incorrect):** At `alpha = 0.01`, all `17 / 17` coefficients remained nonzero.

</details>

---

### 35. Question

A student checks whether a `Ridge` model has eliminated features by inspecting `np.sum(np.abs(ridge.coef_) > 1e-6)` and compares it to `Lasso`.

What will the student typically observe when comparing `Ridge(alpha=1000)` and `Lasso(alpha=6)` on the `housing_multicollinear.csv` dataset from `regularisation.ipynb`?

- [ ] **A.** `Ridge(alpha=1000)` retains all 4 nonzero coefficients (`sqft`, `num_rooms`, `age_years`, `distance_center_km`), whereas `Lasso(alpha=6)` keeps only `sqft` nonzero and zeroes the other 3.
- [ ] **B.** Both `Ridge(alpha=1000)` and `Lasso(alpha=6)` zero out `num_rooms`, `age_years`, and `distance_center_km`.
- [ ] **C.** `Lasso(alpha=6)` keeps all 4 coefficients positive and greater than `1.0`.
- [ ] **D.** `Ridge(alpha=1000)` sets `sqft` to `0.000000` and increases `num_rooms` to `2.325408`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In `regularisation.ipynb` Cell 22, `Ridge(alpha=1000)` gives `sqft: 0.053529`, `num_rooms: 0.004022`, `age_years: -0.008054`, `distance_center_km: 0.000960` (all nonzero); in Cell 28, `Lasso(alpha=6)` gives `sqft: 0.053594` and exact `0.000000` for the other 3.
- **Option B (Incorrect):** Ridge does not zero out the other 3 features (`0.004022`, `-0.008054`, `0.000960` are all > `1e-6`).
- **Option C (Incorrect):** `Lasso(alpha=6)` zeroes 3 features and keeps `sqft` at `0.053594`.
- **Option D (Incorrect):** `2.325408` is the unregularized baseline `num_rooms` weight, not `Ridge(alpha=1000)`.

</details>

---

### 36. Question

An e-commerce pricing team trains a linear regression model with 25 engineered features (product views, polynomial views, click ratios, and seasonal flags). On held-out evaluation, Train R² = `0.985` and Test R² = `0.740`.

Which immediate diagnosis and next steps are appropriate?

- [ ] **A.** The large train-test R² gap (`0.985` vs `0.740`) indicates high-variance overfitting.
- [ ] **B.** Try `Lasso` or `ElasticNet` if several engineered features are redundant/noisy, or `Ridge` to shrink weights across correlated predictors.
- [ ] **C.** Tune `alpha` (and `l1_ratio` if using `ElasticNet`) via cross-validation or held-out validation splits, comparing against the plain baseline.
- [ ] **D.** Add 20 more random noise columns to force Train R² down toward `0.740`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** High training fit paired with much worse test performance is the textbook signature of overfitting (high variance).
- **Option B (Correct):** Regularization shrinks unconstrained weights (Ridge) and can drop redundant/noisy features (Lasso/ElasticNet).
- **Option C (Correct):** Systematic tuning of `alpha` (and `l1_ratio`) against the baseline on held-out/CV data ensures better generalization.
- **Option D (Incorrect):** Adding random noise columns gives plain OLS even more ways to overfit training noise and worsens test performance.

</details>

---

### 37. Question

A real estate analytics team notices their `LinearRegression()` housing model produces an MSE of `1,099` on test predictions, and a stakeholder asks whether the model is "good or bad."

How should the team respond based on the course notes and video summary?

- [ ] **A.** Explain that raw MSE (`1,099`) depends on the target's squared units and scale, so without knowing the target range it is hard to judge; report R² as a scale-independent complement.
- [ ] **B.** Tell the stakeholder that any MSE above `100` automatically means R² is negative.
- [ ] **C.** Multiply MSE by `-1` to convert it directly into R².
- [ ] **D.** Claim that MSE is always scale-independent while R² depends on currency units.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Both the notes and video summary highlight that `MSE = 1,099` is hard to judge without target scale context (thousands vs tens of millions), whereas R² is scale-independent.
- **Option B (Incorrect):** If target variance (`SST/n`) is `100,000`, an MSE of `1,099` gives `R² ≈ 0.989`, which is excellent, not negative.
- **Option C (Incorrect):** `R² = 1 - SSE / SST`, not `-MSE`.
- **Option D (Incorrect):** The opposite is true: MAE and MSE are scale-dependent, whereas R² is scale-independent.

</details>

---

### 38. Question

A data scientist builds a housing price predictor and finds `age_years` and `distance_center_km` have correlation `+0.973`, while `sqft` and `distance_center_km` have correlation `-0.968`. Surprisingly, `LinearRegression()` gives `distance_center_km` a positive weight (`+0.529`). When a business manager sees `+0.529`, they conclude: "Moving houses farther from the city center increases property value!"

What error is the manager making, and how should the data scientist address it?

- [ ] **A.** The manager is interpreting a multicollinear OLS coefficient as an independent causal effect; the sign flip occurs because predictors strongly overlap.
- [ ] **B.** The data scientist should inspect correlation matrices, test coefficient stability across resamples, and consider Ridge regularization to stabilize weights.
- [ ] **C.** The data scientist should delete `price_lakhs` from the training table so `distance_center_km` turns negative.
- [ ] **D.** The manager is right because OLS coefficients always match the sign of `df.corr()[target]`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** Under multicollinearity, weights compensate for one another, causing counterintuitive signs (`+0.529` even though correlation with `price_lakhs` is `-0.968`).
- **Option B (Correct):** Checking `df.corr()`, running stability checks across random subsamples, and applying Ridge directly addresses multicollinear weight instability.
- **Option C (Incorrect):** `price_lakhs` is the target `y`; deleting it prevents supervised regression.
- **Option D (Incorrect):** Multicollinear multiple regression weights frequently differ in sign from marginal pairwise correlations.

</details>

---

### 39. Question

During model selection for a credit-risk scoring dataset with 40 correlated financial ratios, the team wants to keep *all* 40 ratios in the final formula for regulatory explainability while preventing extreme weight swings.

Which regularization method fits this requirement best, and why?

- [ ] **A.** `Ridge` (L2), because it stabilizes correlated coefficients proportionally without zeroing out features.
- [ ] **B.** `Lasso` (L1) with large `alpha`, because it deletes most ratios so only 2 remain.
- [ ] **C.** Plain `LinearRegression`, because correlated financial ratios never produce unstable OLS weights.
- [ ] **D.** `ElasticNet` with `l1_ratio = 1.0`, because it guarantees all 40 weights remain strictly identical.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Ridge distributes shrinkage across correlated predictors while retaining every feature (`40 / 40`), matching both the stability and full-retention goals.
- **Option B (Incorrect):** Lasso eliminates features to exact zero, violating the requirement to retain all 40 ratios.
- **Option C (Incorrect):** Correlated financial ratios create severe multicollinearity and wild coefficient swings in OLS.
- **Option D (Incorrect):** `ElasticNet(l1_ratio=1.0)` is equivalent to Lasso, which drops features rather than keeping all 40.

</details>

---

### 40. Question

Conversely, suppose a sensor-monitoring startup collects 80 telemetry readings per machine, knowing that ~65 of those sensors are broken or pure background noise, and wants a lightweight, interpretable model that discards useless sensors automatically.

Which regularization approach is best suited for this task?

- [ ] **A.** `Lasso` (L1) regression with tuned `alpha`, because it can drive irrelevant sensor coefficients to exact `0.0` for automatic feature selection.
- [ ] **B.** `Ridge` (L2) regression with `alpha = 0.0`, because it sets 65 coefficients to `0.0`.
- [ ] **C.** Plain `LinearRegression`, because it automatically removes noisy columns during `.fit()`.
- [ ] **D.** `Ridge` (L2) regression with `alpha = 10000`, because L2 zeroes out noisy features faster than L1.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Lasso's L1 penalty drives irrelevant/redundant coefficients to exact zero, automatically performing feature selection.
- **Option B (Incorrect):** `Ridge(alpha=0.0)` is plain linear regression and removes zero features.
- **Option C (Incorrect):** Plain `LinearRegression` retains all 80 features and will overfit the 65 noise columns.
- **Option D (Incorrect):** Ridge never cleanly sets coefficients to exact zero; it only shrinks them toward zero.

</details>

---

### 41. Question

A junior engineer tunes `Lasso` across `alphas = [0.001, 0.01, 0.1, 0.5, 2, 3]` on a single `80/20` train-test split of a small 40-row dataset and notices two alphas tie closely on test R².

What improvement do the course notes recommend for making a more reliable `alpha` selection?

- [ ] **A.** Repeat the comparison across multiple validation splits or use cross-validation (e.g., k-fold CV / `GridSearchCV`) instead of relying on a single split.
- [ ] **B.** Pick whichever `alpha` gives the highest training R² on the 32 training rows.
- [ ] **C.** Merge `X_train` and `X_test` together and evaluate R² on the combined training+test set.
- [ ] **D.** Multiply `alpha` by `100` to ensure fewer features survive regardless of R².

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Section "Tuning alpha" in the notes explicitly recommends repeating validation across multiple splits or using cross-validation for a more reliable generalization estimate.
- **Option B (Incorrect):** Training R² favors `alpha -> 0` and ignores generalization.
- **Option C (Incorrect):** Evaluating on data used for fitting leaks test information and hides overfitting.
- **Option D (Incorrect):** Arbitrarily inflating `alpha` risks severe underfitting.

</details>

---

### 42. Question

A marketing analyst trains an unregularized linear model and gets Train MAE = `2.1`, Test MAE = `2.3`, Train R² = `0.94`, and Test R² = `0.93`. A teammate insists they must immediately switch to `Lasso(alpha=5.0)` because "regularization is mandatory in every ML pipeline."

How should the analyst evaluate this claim?

- [ ] **A.** Check whether multicollinearity or overfitting exists first; with almost no train-test gap (`0.94` vs `0.93`), the unregularized baseline may already generalize well, and any regularized model must beat it on held-out data to justify switching.
- [ ] **B.** Agree blindly, because `Lasso(alpha=5.0)` always guarantees higher Test R² than `0.93`.
- [ ] **C.** Switch to `Lasso(alpha=5.0)` without testing it, since regularization reduces training error.
- [ ] **D.** Conclude that Train R² = `0.94` vs Test R² = `0.93` proves severe underfitting.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** As emphasized in the pre-read flowchart and Section E, regularization isn't guaranteed to help—if there is no train-test gap (and no coefficient instability), the baseline may be fine, and candidates must be compared on held-out data.
- **Option B (Incorrect):** A large penalty like `alpha=5.0` could easily underfit a clean low-variance model and drop Test R² below `0.93`.
- **Option C (Incorrect):** Regularization increases (never reduces) training error compared to OLS.
- **Option D (Incorrect):** `0.94` and `0.93` show strong fit and tight generalization, not underfitting.

</details>

---

### 43. Question

In a housing dataset where `sqft` ranges from `800` to `2500` while `num_rooms` ranges from `3` to `7`, a modeler fits unscaled `Ridge(alpha=1000)` and observes `sqft` barely changes (`0.0487` -> `0.0535`) while `num_rooms` shrinks drastically (`2.325` -> `0.004`).

Why does unscaled regularization penalize `num_rooms` far more visibly than `sqft`?

- [ ] **A.** Because `sqft` has a large numeric scale (`~1000x` larger than `num_rooms`), it only needs a tiny coefficient (`~0.05`) to contribute `50+` lakhs, whereas `num_rooms` needs a large coefficient (`~2.3`)—so squaring or taking absolute values of raw coefficients penalizes `num_rooms` much more heavily.
- [ ] **B.** Because `Ridge` ignores columns whose names have fewer than 6 characters.
- [ ] **C.** Because `Ridge` refuses to alter the first column in `X_train`.
- [ ] **D.** Because `sqft` has zero correlation with `price_lakhs`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Penalizing raw coefficients depends on feature units: changing `num_rooms` by `1` changes price by several lakhs (`w ≈ 2.3`), whereas changing `sqft` by `1` changes price by `~0.05` lakh; thus L1/L2 penalties punish larger-magnitude weights (`num_rooms`) disproportionately unless features are standardized.
- **Option B (Incorrect):** Column name length has zero effect on Scikit-Learn estimators.
- **Option C (Incorrect):** Ridge penalizes all feature columns equally based on `wᵢ²`, regardless of column order.
- **Option D (Incorrect):** `sqft` has correlation `0.9985` with `price_lakhs`.

</details>

---

### 44. Question

A team compares two ElasticNet configurations on `housing_extended.csv`:
- Model 1: `ElasticNet(alpha=1.0, l1_ratio=0.2, max_iter=10000)`
- Model 2: `ElasticNet(alpha=1.0, l1_ratio=0.8, max_iter=10000)`

Which outcome is most consistent with the ElasticNet formulation?

- [ ] **A.** Model 2 places `80%` weight on the L1 penalty and `20%` on L2, so it will typically zero out more coefficients than Model 1.
- [ ] **B.** Model 1 places `80%` weight on the L2 penalty, behaving closer to Ridge shrinkage and keeping more features nonzero than Model 2.
- [ ] **C.** Both models must produce identical `.coef_` arrays because both share `alpha=1.0`.
- [ ] **D.** Model 2 will never set any coefficient to `0.0` because `l1_ratio < 1.0`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** Higher `l1_ratio` (`0.8` vs `0.2`) strengthens the L1 sparsity component, driving more redundant features to `0.0`.
- **Option B (Correct):** Model 1's `(1 - l1_ratio) = 0.8` weights L2 heavily, making it behave closer to Ridge.
- **Option C (Incorrect):** Changing `l1_ratio` changes the objective function and learned weights even when `alpha` is constant.
- **Option D (Incorrect):** Any `l1_ratio > 0` introduces an L1 term capable of setting coefficients to exact zero (as seen when `l1_ratio=0.5` zeroed 5 of 17 features in the pre-read).

</details>

---

### 45. Question

An analyst evaluates a regression model on a test set and gets `R² = -0.35`. The analyst worries a bug occurred because "a squared metric cannot be negative."

Which explanation clarifies why `R² = -0.35` is mathematically valid?

- [ ] **A.** While `SSE` and `SST` are both non-negative sums of squares, `R² = 1 - (SSE / SST)` becomes negative whenever the model's `SSE` is larger than `SST` (worse than simply predicting the target mean).
- [ ] **B.** `R²` is the square of the Pearson correlation `r`, so `-0.35` is impossible unless `r` was complex.
- [ ] **C.** Scikit-Learn returns `-R²` whenever `test_size < 0.3`.
- [ ] **D.** Negative `R²` occurs only when all target values `y` are negative numbers.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In multiple regression (or on test sets), `R² = 1 - SSE/SST` can easily drop below `0` when `SSE > SST`—the notes demonstrate this directly with `actual=[1,2,3], pred=[2,3,4]` yielding `R² = -0.5`.
- **Option B (Incorrect):** Out-of-sample/regression `R²` (coefficient of determination `1 - SSE/SST`) is not simply `r²` and is not bounded below by `0`.
- **Option C (Incorrect):** `test_size` does not negate `R²`.
- **Option D (Incorrect):** Target sign does not make `R²` negative (`[1,2,3]` are all positive yet produced `R² = -0.5`).

</details>

---

### 46. Question

A candidate in a mock interview claims: "Ridge regression only helps when the number of features exceeds the number of rows (`m > n`). When `n > m`, plain `LinearRegression` never needs regularization."

Using evidence from our session files, why is this claim inaccurate?

- [ ] **A.** Even when `n > m` (for instance, `48` training rows and `17` features in `housing_extended.csv`, or `4` features in `housing_multicollinear.csv`), plain OLS can still overfit noisy features or suffer severe coefficient instability from multicollinearity.
- [ ] **B.** Ridge regression is mathematically undefined whenever `n > m`.
- [ ] **C.** In `housing_multicollinear.csv`, `m` was `400` and `n` was `4`, which is why Ridge was needed.
- [ ] **D.** Lasso cannot run when `n > m`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Both session datasets had `n > m` (`60` rows / `17` features in `housing_extended.csv`, and `4` features in `housing_multicollinear.csv`), yet plain OLS overfit noisy engineered terms in the first and suffered wild coefficient swings in the second.
- **Option B (Incorrect):** Ridge (`L2`) has a well-defined closed-form and convex solution for any `n` and `m`.
- **Option C (Incorrect):** `housing_multicollinear.csv` has 4 features (`sqft`, `num_rooms`, `age_years`, `distance_center_km`), not 400.
- **Option D (Incorrect):** Lasso runs smoothly whether `n > m` or `m > n`.

</details>

---

### 47. Question

Suppose you train `Ridge(alpha=1.0)` on `housing_extended.csv` and observe that `Bedrooms` changes from `-9.82` (plain OLS) to `-2.905` (Ridge). Your colleague asks why it didn't flip to `+5.0` or `0.0`.

Which statements accurately explain the `-2.905` result?

- [ ] **A.** Ridge shrinks large extreme/offsetting weights toward zero (`-9.82` -> `-2.905`), reducing variance without abruptly setting the weight to `0.0`.
- [ ] **B.** At `alpha=1.0`, the penalty is moderate—increasing `alpha` further (e.g., to `10` or `100`) shrinks the overall L2 norm even further (`4.52` -> `2.76` -> `1.38`).
- [ ] **C.** Ridge always forces every negative coefficient to turn positive once `alpha >= 1.0`.
- [ ] **D.** `-2.905` means Ridge removed `Bedrooms` from the model.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** Ridge pulled the extreme `-9.82` coefficient much closer to zero (`-2.905`), mitigating the extreme offsetting behavior with `Bedrooms_sq`.
- **Option B (Correct):** Higher `alpha` increases shrinkage pressure progressively, as shown in the pre-read's L2 norm table.
- **Option C (Incorrect):** Ridge shrinks magnitude toward zero; it does not force all weights to be positive.
- **Option D (Incorrect):** Only exact `0.0` removes a feature; `-2.905` remains active.

</details>

---

### 48. Question

When inspecting `df.corr(numeric_only=True)` on a dataset containing a string column `city_name` alongside numeric columns `sqft`, `num_rooms`, and `price_lakhs`, why is `numeric_only=True` included in modern pandas?

- [ ] **A.** To avoid a `ValueError` when pandas tries to compute Pearson correlation on non-numeric string columns like `city_name`.
- [ ] **B.** To tell pandas to normalize all columns using StandardScaler before computing correlations.
- [ ] **C.** To make `df.corr()` return only correlations greater than `+0.7`.
- [ ] **D.** To convert `price_lakhs` into binary `0/1` values.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In pandas 2.x, `df.corr()` raises an error on object/string columns unless `numeric_only=True` filters to numeric columns (`18. Regularization_Notes.md` explicitly passes `numeric_only=True`).
- **Option B (Incorrect):** Pearson correlation is naturally scale-invariant and does not mutate or scale `df`.
- **Option C (Incorrect):** `df.corr(numeric_only=True)` returns the full pairwise correlation matrix for all numeric columns regardless of magnitude.
- **Option D (Incorrect):** Correlation does not binarize the target column.

</details>

---

### 49. Question

An ML engineer runs `GridSearchCV` over `ElasticNet` with `alphas = [0.01, 0.1, 1.0, 10.0]` and `l1_ratios = [0.2, 0.5, 0.8]` using 5-fold cross-validation.

Why is searching both `alpha` and `l1_ratio` together preferred over tuning `alpha` alone?

- [ ] **A.** Because `alpha` controls total penalty strength while `l1_ratio` controls the L1/L2 balance; tuning only `alpha` leaves `l1_ratio` frozen at a possibly suboptimal default (`0.5`).
- [ ] **B.** Because `ElasticNet` throws a `SyntaxError` unless both parameters are passed as lists to `.fit()`.
- [ ] **C.** Because tuning `l1_ratio` alone automatically tunes `alpha` behind the scenes.
- [ ] **D.** Because `GridSearchCV` only works if at least two hyperparameters are provided.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** As warned in Section D of the pre-read, forgetting that `l1_ratio` is a separate knob silently fixes the L1/L2 mix, so joint tuning (e.g., via `GridSearchCV`) is needed for an optimal ElasticNet model.
- **Option B (Incorrect):** `ElasticNet(alpha=1.0)` runs without syntax error using default `l1_ratio=0.5`.
- **Option C (Incorrect):** Neither parameter automatically tunes the other.
- **Option D (Incorrect):** `GridSearchCV` works cleanly with one or more hyperparameters.

</details>

---

### 50. Question

A student reads that `Ridge`, `Lasso`, and `ElasticNet` all belong to `sklearn.linear_model` and share the `.fit(X_train, y_train)`, `.predict(X_test)`, and `.score(X_test, y_test)` API.

What does `.score(X_test, y_test)` return by default for all three estimators in Scikit-Learn?

- [ ] **A.** The coefficient of determination R² on `(X_test, y_test)`.
- [ ] **B.** The Mean Absolute Error (MAE) on `(X_test, y_test)`.
- [ ] **C.** The sum of squared coefficients `∑ wᵢ²`.
- [ ] **D.** The training-set Mean Squared Error (MSE).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** As used in `18. Regularization_Notes.md` and `regularisation.ipynb` (`ridge.score(X_test, y_test)` -> `0.995`), Scikit-Learn regression estimators return R² from `.score()`.
- **Option B (Incorrect):** MAE requires `mean_absolute_error(y_test, model.predict(X_test))`.
- **Option C (Incorrect):** `.score()` evaluates prediction quality against `y_test`, not parameter norms.
- **Option D (Incorrect):** Passing `(X_test, y_test)` computes test R², not training MSE.

</details>

---

### 51. Question

An analyst trains a `Lasso` model on a sales-forecasting dataset with 12 predictors and sees `ConvergenceWarning: Objective did not converge` at default `max_iter=1000`.

Which practical adjustments can help resolve this convergence issue cleanly?

- [ ] **A.** Increase `max_iter` (for example, `max_iter=10000` as shown in the pre-read).
- [ ] **B.** Standardize numeric predictors with `StandardScaler` inside a pipeline before fitting `Lasso` so coordinate descent steps are well-conditioned.
- [ ] **C.** Switch `alpha` to `-10.0` to reverse the penalty gradient.
- [ ] **D.** Delete all target values `y_train` above the median.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** Raising `max_iter` (e.g., to `10000`) gives coordinate descent sufficient iterations to converge.
- **Option B (Correct):** Unscaled features on vastly different ranges slow convergence and skew L1/L2 penalties; scaling inside a pipeline improves numerical conditioning.
- **Option C (Incorrect):** Regularization strength `alpha` must be non-negative (`α ≥ 0`); negative `alpha` is invalid/unstable.
- **Option D (Incorrect):** Dropping valid target rows distorts the problem rather than solving solver convergence.

</details>

---

### 52. Question

Look at the `alphas` list in `18. Regularization_Notes.md`:
`alphas = [0.0, 0.1, 0.5, 2.0, 3.0, 0.001]` passed into `Lasso(alpha=alpha)`.

What practical behavior or edge case occurs at `alpha = 0.0` in Scikit-Learn's `Lasso`?

- [ ] **A.** Conceptually `alpha = 0.0` matches plain `LinearRegression`, and Scikit-Learn emits a `UserWarning` advising users to use `LinearRegression()` directly instead of `Lasso(alpha=0)`.
- [ ] **B.** `Lasso(alpha=0.0)` automatically sets every coefficient to `0.0` regardless of the data.
- [ ] **C.** `Lasso(alpha=0.0)` silently switches to `Ridge(alpha=1000)`.
- [ ] **D.** `Lasso(alpha=0.0)` raises a `ZeroDivisionError` in every version of Python.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Mathematically `alpha = 0` eliminates the penalty, reducing to OLS; Scikit-Learn warns that coordinate descent with `alpha=0` is numerically discouraged and suggests `LinearRegression()`.
- **Option B (Incorrect):** Zero penalty means zero shrinkage, not zero coefficients; massive `alpha` is what drives weights to zero.
- **Option C (Incorrect):** `Lasso` never silently converts into `Ridge`.
- **Option D (Incorrect):** Scikit-Learn issues a warning (not a ZeroDivisionError) and falls back to OLS fitting.

</details>

---

### 53. Question

In `regularisation.ipynb`, `housing_multicollinear.csv` shows the following correlations with `price_lakhs`:
- `sqft`: `+0.9985`
- `num_rooms`: `+0.9838`
- `age_years`: `-0.9322`
- `distance_center_km`: `-0.9678`

Meanwhile, `sqft` and `num_rooms` correlate at `+0.9791`, and `age_years` and `distance_center_km` correlate at `+0.9732`.

Which statements accurately interpret this correlation matrix?

- [ ] **A.** Older houses (`age_years`) in this dataset also tend to be farther from the city center (`distance_center_km`, `r = +0.9732`).
- [ ] **B.** Larger houses (`sqft`) tend to be newer (`r = -0.9284`) and closer to the city center (`r = -0.9679`).
- [ ] **C.** Every feature has `|r| > 0.9` with `price_lakhs`, yet predictor-to-predictor correlations also exceed `0.9`, creating severe multicollinearity.
- [ ] **D.** Because `age_years` correlates negatively (`-0.9322`) with `price_lakhs`, it must be uncorrelated with `sqft`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `r(age_years, distance_center_km) = +0.973202` shows both move strongly in the same direction.
- **Option B (Correct):** Negative correlations `-0.928444` (with `age_years`) and `-0.967920` (with `distance_center_km`) mean larger `sqft` pairs with lower age and shorter distance.
- **Option C (Correct):** All four features correlate strongly with both the target and one another, causing multicollinearity.
- **Option D (Incorrect):** `sqft` and `age_years` have strong correlation `-0.928444`, not zero correlation.

</details>

---

### 54. Question

A data engineer builds a pipeline with `PolynomialFeatures(degree=2)` on 4 numeric predictors (`sqft`, `num_rooms`, `age_years`, `distance_center_km`), creating squares and pairwise interactions.

Why does adding polynomial and interaction terms almost always increase the need for regularization?

- [ ] **A.** Polynomial expansion creates many collinear terms (such as `sqft` and `sqft²`, or `num_rooms` and `num_rooms²`) and increases feature count relative to sample size, raising variance and weight instability.
- [ ] **B.** `PolynomialFeatures` deletes the target column `y_train` unless `Ridge` is used.
- [ ] **C.** Polynomial features are always pure categorical strings.
- [ ] **D.** `PolynomialFeatures` automatically lowers training R² to `0.0`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Just as in `housing_extended.csv` (which added `Bedrooms_sq` and interaction terms), polynomial features introduce strong collinearity and extra degrees of freedom that plain OLS exploits to overfit.
- **Option B (Incorrect):** `PolynomialFeatures` transforms `X` only and does not touch `y`.
- **Option C (Incorrect):** `PolynomialFeatures` produces numeric powers and products.
- **Option D (Incorrect):** Adding polynomial terms increases model flexibility and typically *raises* training R².

</details>

---

### 55. Question

A team compares two workflows on a noisy dataset:
- Workflow 1: Fit `StandardScaler` on the *entire* dataset `X`, then call `train_test_split`, then fit `Ridge(alpha=1.0)`.
- Workflow 2: Call `train_test_split` first, put `StandardScaler()` and `Ridge(alpha=1.0)` inside a `Pipeline`, and call `.fit(X_train, y_train)`.

Why is Workflow 2 essential for valid regularization evaluation?

- [ ] **A.** Fitting `StandardScaler` before `train_test_split` leaks test-set mean and standard deviation into training and hyperparameter selection; using a `Pipeline` fits the scaler strictly on `X_train`.
- [ ] **B.** `Ridge` throws an `AttributeError` if `StandardScaler` is not wrapped inside a `Pipeline`.
- [ ] **C.** Workflow 1 automatically forces `alpha` to become `0.0`.
- [ ] **D.** Workflow 2 prevents `Ridge` from using `X_test` during `.score(X_test, y_test)`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Scaling before splitting leaks test statistics into the training process, causing overly optimistic validation metrics; a scikit-learn `Pipeline` enforces proper fit/transform separation.
- **Option B (Incorrect):** `Ridge` runs without raising `AttributeError` even on unscaled arrays, though scaling improves fairness across units.
- **Option C (Incorrect):** Scaling order does not modify `alpha`.
- **Option D (Incorrect):** `.score(X_test, y_test)` still evaluates predictions on `X_test` using the scaler statistics learned from `X_train`.

</details>

---

### 56. Question

An analyst fits `Lasso(alpha=10.0)` on a standardized housing dataset and sees *all* feature coefficients equal `0.0`, while `lasso.intercept_` equals the mean of `y_train`.

What does this outcome tell the analyst about `alpha = 10.0`?

- [ ] **A.** `alpha = 10.0` is too large for this scaled feature set, over-regularizing every predictor to zero so the model degenerates to predicting a constant mean (severe underfitting, Test R² ≈ `0`).
- [ ] **B.** `alpha = 10.0` achieved optimal sparsity and perfect Test R² = `1.0`.
- [ ] **C.** All predictors are causally irrelevant and should be deleted from the database permanently.
- [ ] **D.** The intercept should also be penalized so it becomes `0.0`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** When `alpha` exceeds the threshold required to shrink every feature weight to `0.0`, Lasso outputs only the intercept (`mean(y_train)`), yielding Test R² near `0` (extreme bias/underfitting).
- **Option B (Incorrect):** A constant-mean predictor performs poorly (`R² ≈ 0`), not `1.0`.
- **Option C (Incorrect):** Excessively high `alpha` zeroes even genuinely useful predictors, as seen in the pre-read (`alpha=10` dropped useful features).
- **Option D (Incorrect):** Regularization intentionally leaves the intercept unpenalized so predictions remain centered around the target mean.

</details>

---

### 57. Question

Suppose a practitioner wants to understand why Scikit-Learn's `Ridge`, `Lasso`, and `ElasticNet` do **not** penalize the intercept `w₀` (`model.intercept_`).

What would happen if the intercept `w₀` were heavily penalized toward zero?

- [ ] **A.** Predictions would be artificially pulled toward `0` regardless of the target's true baseline level (such as average house price in lakhs), introducing systematic bias depending on where the target is centered.
- [ ] **B.** All feature slopes `w₁, w₂, ...` would automatically become `0.0`.
- [ ] **C.** `R²` would become strictly greater than `1.0`.
- [ ] **D.** Multicollinearity among features would increase exponentially.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** The intercept shifts predictions to match the average target level; penalizing it makes the model depend arbitrarily on adding a constant offset to `y` (e.g., shifting prices by `+50` lakhs).
- **Option B (Incorrect):** Penalizing `w₀` shrinks the baseline offset, not automatically all feature slopes to zero.
- **Option C (Incorrect):** Penalizing `w₀` cannot push `R² > 1`.
- **Option D (Incorrect):** Feature correlations in `X` do not depend on the intercept penalty.

</details>

---

### 58. Question

In a sales forecasting project, an analyst evaluates `LinearRegression`, `Ridge(alpha=1.0)`, and `Lasso(alpha=1.0)` on 500 clean rows with only 3 uncorrelated, strongly predictive features.

What outcome should the analyst NOT be surprised to see?

- [ ] **A.** Plain `LinearRegression` performs just as well as (or slightly better than) `Ridge` and `Lasso` on test data, because there is minimal variance, no multicollinearity, and no noisy features to prune.
- [ ] **B.** `Lasso(alpha=1.0)` always beats `LinearRegression` by at least `+0.20` R² even on 3 clean features.
- [ ] **C.** `Ridge(alpha=1.0)` zeroes out 2 of the 3 clean features automatically.
- [ ] **D.** `LinearRegression` throws a multicollinearity error whenever features are uncorrelated.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** As emphasized in the pre-read (Section A and Section E), with few well-chosen predictors and sufficient rows, plain OLS has little room to overfit and can easily match or beat regularized models.
- **Option B (Incorrect):** Regularization adds bias; when variance is already tiny, `Lasso(alpha=1.0)` may actually slightly underperform OLS.
- **Option C (Incorrect):** Ridge does not zero out features.
- **Option D (Incorrect):** Uncorrelated predictors are the ideal condition for OLS and never trigger multicollinearity errors.

</details>

---

### 59. Question

A student checks two models trained on `housing_extended.csv`:
- `LinearRegression()`: Train R² = `0.979`, Test R² = `0.917`, Train MAE = `3.41`, Test MAE = `6.32`
- `Lasso(alpha=1.0, max_iter=10000)`: Test R² = `0.957`, Test MAE = `4.56`, Nonzero features = `9 / 17`

Which takeaways are valid from comparing these two runs?

- [ ] **A.** Plain `LinearRegression` had nearly double the test MAE (`6.32`) compared to its train MAE (`3.41`), indicating overfitting across the 17 features.
- [ ] **B.** `Lasso(alpha=1.0)` cut Test MAE from `6.32` down to `4.56` and raised Test R² from `0.917` to `0.957` by removing `8` redundant/noisy features.
- [ ] **C.** `Lasso(alpha=1.0)` improved Test R² by increasing model variance on the training set.
- [ ] **D.** Retaining all `17` features was essential to achieve `Test R² > 0.95`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** `6.32` is nearly double `3.41`, illustrating the pre-read's overfitting diagnostic.
- **Option B (Correct):** Dropping 8 noisy/redundant columns improved test generalization substantially (`0.917` -> `0.957`).
- **Option C (Incorrect):** Regularization *decreases* variance (while slightly increasing bias) to improve test generalization.
- **Option D (Incorrect):** Lasso achieved `0.957` with `9 / 17` features, and `alpha=5` reached `0.958` with only `5 / 17` features.

</details>

---

### 60. Question

Consider a situation where an automated pipeline tests `Ridge(alpha=a)` for `a in [0.01, 0.1, 1, 10, 100, 1000, 10000]` using 5-fold cross-validation (`RidgeCV` or `GridSearchCV`).

What typical U-shaped or inverted-U curve do you expect for validation error / validation R² across `alpha`?

- [ ] **A.** Validation R² starts lower at tiny `alpha` (if overfitting exists), rises to a peak at an intermediate optimal `alpha`, and then falls again at very large `alpha` (as underfitting bias dominates).
- [ ] **B.** Validation R² decreases strictly monotonically from `alpha=0.01` to `10000` in every dataset.
- [ ] **C.** Training R² rises monotonically from `alpha=0.01` to `10000`.
- [ ] **D.** Validation error is guaranteed to equal `0.0` at `alpha=10000`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Across the bias-variance tradeoff, low `alpha` leaves high variance, optimal `alpha` balances bias and variance (peak validation R²), and excessive `alpha` introduces high bias (falling validation R²).
- **Option B (Incorrect):** When overfitting is present, moderate `alpha` improves validation R² before excessive `alpha` hurts it.
- **Option C (Incorrect):** Training R² decreases (or stays flat) monotonically as `alpha` increases, because stronger penalties restrict training fit.
- **Option D (Incorrect):** Very large `alpha` causes underfitting and higher validation error, not zero error.

</details>

---

### 61. Question

A teammate asks: "If we have two identical columns `sqft` and `sqft_copy = sqft` in our training DataFrame, how will `LinearRegression`, `Ridge`, and `Lasso` behave?"

Which statements accurately describe their behavior on duplicate predictors?

- [ ] **A.** Plain `LinearRegression` can assign arbitrarily huge positive and negative weights (`+10000` on `sqft`, `-9999.95` on `sqft_copy`) that cancel out, making weights wildly unstable.
- [ ] **B.** `Ridge` stabilizes the weights by splitting the true weight evenly (`w/2` on `sqft`, `w/2` on `sqft_copy`), because `(w/2)² + (w/2)² = w²/2 < w²`.
- [ ] **C.** `Lasso` receives the same L1 penalty `|w₁| + |w₂|` whether it puts all weight on `sqft`, all on `sqft_copy`, or splits it with the same sign, so it tends to drop one arbitrarily.
- [ ] **D.** All three estimators refuse to run and raise a `DuplicateColumnError`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Exact collinearity leaves OLS weights non-unique, allowing arbitrarily large offsetting coefficients.
- **Option B (Correct):** Ridge's strict convexity (`w₁² + w₂²`) uniquely minimizes penalty when weight is split equally (`w/2` each).
- **Option C (Correct):** Under L1 (`|w₁| + |w₂|`), placing `w` on one feature or splitting `w` across duplicates yields the same penalty, so coordinate descent typically zeros one out.
- **Option D (Incorrect):** Scikit-Learn accepts collinear numeric columns in NumPy arrays/DataFrames without raising `DuplicateColumnError`.

</details>

---

### 62. Question

An analyst inspects `Ridge` and `Lasso` coefficients on a dataset before and after applying `StandardScaler()` to `X_train` and `X_test`.

Why is feature scaling (`StandardScaler`) strongly recommended in practice before comparing regularized coefficients or interpreting feature importance?

- [ ] **A.** Because L1 and L2 penalties depend directly on coefficient magnitudes `|wᵢ|` and `wᵢ²`; without scaling, features measured in tiny units (e.g., `sqft` in thousands) have tiny coefficients and escape shrinkage, while features in large units (e.g., `num_rooms`) get penalized far harder.
- [ ] **B.** Because `StandardScaler()` converts all categorical strings into polynomial features automatically.
- [ ] **C.** Because `Ridge` and `Lasso` raise a `TypeError` if feature means are non-zero.
- [ ] **D.** Because scaling guarantees `R²` becomes exactly `1.0` on any dataset.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Regularization penalties are not scale-invariant; standardizing predictors to zero mean and unit variance ensures every feature is penalized fairly regardless of measurement unit.
- **Option B (Incorrect):** `StandardScaler()` only operates on numeric columns and does not generate polynomial features.
- **Option C (Incorrect):** Scikit-Learn's `Ridge` and `Lasso` center data internally by default (`fit_intercept=True`) and do not require zero-mean inputs to avoid `TypeError`.
- **Option D (Incorrect):** Scaling affects penalty fairness and conditioning, not the maximum achievable `R² = 1.0`.

</details>

---

### 63. Question

In `18. Regularization_Notes.md`, the author shows how to expose coefficient instability:
"Repeatedly sample 80% of the training rows with different seeds, refit each time, and print the coefficients."

Which outcomes indicate that your model suffers from multicollinearity-induced instability?

- [ ] **A.** Coefficients for correlated predictors jump dramatically across seeds (e.g., `num_rooms` swinging from `0.865` to `3.254` and `distance_center_km` swinging from `-0.057` to `+1.039`) while overall R² barely changes.
- [ ] **B.** Every seed produces identical predictions on `X_test` AND identical coefficients to 6 decimal places.
- [ ] **C.** Feature coefficients flip signs between positive and negative across small row resamples (e.g., `age_years` flipping from `-0.597` to `+0.093`).
- [ ] **D.** The number of columns in `X_train` doubles on every iteration.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C**

#### Explanations:
- **Option A (Correct):** Large swings in `.coef_` across 80% subsamples paired with steady R² are the exact diagnostic shown in `regularisation.ipynb` Cell 16.
- **Option B (Incorrect):** Identical coefficients across different 80% samples would demonstrate stability, not instability.
- **Option C (Correct):** Sign flips across slight subsamples (`-0.597` vs `+0.093` in Cell 16) confirm unstable parameter attribution.
- **Option D (Incorrect):** `.sample(frac=0.8)` subsamples rows, keeping column count fixed.

</details>

---

### 64. Question

A colleague wants to use `Lasso` to identify the "most important" features in a dataset where `Feature_A` and `Feature_B` have correlation `+0.98`.

What caveat should you warn your colleague about?

- [ ] **A.** When two features are correlated at `+0.98`, Lasso often keeps one and zeros out the other somewhat arbitrarily depending on tiny noise differences in the training split; a zeroed-out feature isn't necessarily useless in isolation.
- [ ] **B.** Lasso always assigns `+0.98` to `Feature_A` and `-0.98` to `Feature_B`.
- [ ] **C.** Lasso cannot run if any correlation exceeds `+0.90`.
- [ ] **D.** Lasso always keeps both `Feature_A` and `Feature_B` with identical weights regardless of `alpha`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** As noted in the interview prep and pre-read (`Bedrooms` vs `Bedrooms_sq`), Lasso can arbitrarily pick one correlated predictor and drop the other, making pure Lasso feature selection unstable across resamples when predictors are collinear; `ElasticNet` helps mitigate this.
- **Option B (Incorrect):** Lasso shrinks weights toward zero and does not set coefficients equal to correlation values.
- **Option C (Incorrect):** Lasso runs without error on highly correlated columns (`regularisation.ipynb` runs `Lasso` with `r = 0.979`).
- **Option D (Incorrect):** Retaining both correlated features with balanced weights is Ridge/ElasticNet behavior, not pure Lasso.

</details>

---

### 65. Question

A practitioner checks `ElasticNet(alpha=0.0, l1_ratio=0.5)` vs `ElasticNet(alpha=1.0, l1_ratio=0.0)` vs `ElasticNet(alpha=1.0, l1_ratio=1.0)`.

Which equivalences hold conceptually according to the ElasticNet loss formula?

- [ ] **A.** `alpha = 0.0` removes the entire penalty term, reducing to plain Linear Regression regardless of `l1_ratio`.
- [ ] **B.** `l1_ratio = 0.0` removes the L1 term, leaving a pure L2 (Ridge) penalty.
- [ ] **C.** `l1_ratio = 1.0` removes the L2 term, leaving a pure L1 (Lasso) penalty.
- [ ] **D.** `l1_ratio = 0.5` removes both penalties so `ElasticNet` runs faster than `LinearRegression`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Multiplying the bracketed L1+L2 sum by `alpha = 0.0` yields zero penalty.
- **Option B (Correct):** At `l1_ratio = 0.0`, `l1_ratio * L1 = 0` and `(1 - l1_ratio) * L2 = L2`.
- **Option C (Correct):** At `l1_ratio = 1.0`, `(1 - l1_ratio) * L2 = 0` and `l1_ratio * L1 = L1`.
- **Option D (Incorrect):** `l1_ratio = 0.5` gives a 50/50 blend of both L1 and L2 penalties, not zero penalty.

</details>

---

### 66. Question

An analyst trains a polynomial regression model (`degree=5`) on 50 data points and obtains Train MSE = `0.002` and Test MSE = `48.7`.

Which statements accurately characterize this scenario and the effect of adding Ridge regularization?

- [ ] **A.** The model is severely overfitting the 50 training points (low bias, very high variance).
- [ ] **B.** Adding an appropriately tuned Ridge penalty `alpha` will likely increase Train MSE slightly while dramatically lowering Test MSE.
- [ ] **C.** Adding Ridge regularization will decrease Train MSE from `0.002` down to `0.000`.
- [ ] **D.** Degree 5 on 50 points guarantees underfitting because higher-degree polynomials have higher bias.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** Near-zero training error (`0.002`) combined with massive test error (`48.7`) is severe overfitting.
- **Option B (Correct):** Shrinking high-degree weights trades a small increase in training error for much better out-of-sample generalization.
- **Option C (Incorrect):** Any positive penalty `α > 0` restricts fit on training data, so Train MSE increases (`≥ 0.002`), never drops to `0.000`.
- **Option D (Incorrect):** Higher-degree polynomials are *more* flexible (lower bias, higher variance), not higher bias.

</details>

---

### 67. Question

Look at the workflow summary in `18. Regularization_Notes.md` and `18. Regularization_Pre-Read.md`.

Which sequence represents a sound, leak-free modeling workflow for comparing baseline Linear Regression against Ridge, Lasso, and ElasticNet?

- [ ] **A.** Split data into train/test -> inspect correlations on training data -> fit baseline `LinearRegression()` on train & check train vs test metrics -> fit `Ridge`, `Lasso`, and `ElasticNet` (tuning `alpha` / `l1_ratio` via CV on train) -> compare final models on held-out test data.
- [ ] **B.** Fit `Lasso` on the entire dataset -> inspect `y_test` -> choose `alpha` that minimizes `X_test` variance -> fit `LinearRegression` on `y_test`.
- [ ] **C.** Tune `alpha` on `X_train` R² -> pick `alpha = 0` -> deploy without checking `X_test`.
- [ ] **D.** Drop all columns with `|r| > 0.7` with `price_lakhs` before training any model.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Splitting first prevents data leakage, establishing an unregularized baseline reveals overfitting/instability, and tuning hyperparameters via CV on train before final test comparison follows rigorous ML practice.
- **Option B (Incorrect):** Fitting on the entire dataset leaks test targets and invalidates evaluation.
- **Option C (Incorrect):** Selecting `alpha` on training R² always picks `alpha = 0` and ignores generalization.
- **Option D (Incorrect):** Features strongly correlated with the *target* (`price_lakhs`) are your strongest predictors—you should never discard them just because `|r| > 0.7`!

</details>

---

### 68. Question

A healthcare analytics team models hospital length of stay using 60 clinical measurements. They observe that `Ridge(alpha=10)` outperforms `Lasso(alpha=10)` on 5-fold CV R², even though `Lasso(alpha=1.0)` beats `Ridge(alpha=1.0)`.

What does this illustrate about comparing regularized models?

- [ ] **A.** Penalty scales (`alpha`) are not directly interchangeable between L1 (`∑ |wᵢ|`) and L2 (`∑ wᵢ²`), so each estimator must have its own `alpha` tuned before comparing models fairly.
- [ ] **B.** It is impossible for `Ridge` to beat `Lasso` at any `alpha` value.
- [ ] **C.** `alpha = 10` in Ridge applies the exact same numerical penalty magnitude as `alpha = 10` in Lasso.
- [ ] **D.** Both models must have identical optimal `alpha` values on every dataset.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Because L2 sums squared weights `wᵢ²` while L1 sums absolute weights `|wᵢ|`, the same numeric `alpha` exerts very different effective shrinkage in Ridge vs Lasso; each model's `alpha` must be tuned independently.
- **Option B (Incorrect):** Depending on data structure (dense correlated signal vs sparse signal), either Ridge or Lasso can outperform the other.
- **Option C (Incorrect):** For `w = 0.1`, `w² = 0.01` vs `|w| = 0.1` (10x difference); for `w = 10`, `w² = 100` vs `|w| = 10` (10x in the opposite direction).
- **Option D (Incorrect):** Optimal `alpha` depends on the estimator's penalty geometry and must be tuned separately per estimator.

</details>

---

### 69. Question

Suppose a dataset has 100 rows and 120 uncorrelated noise features (`m > n`) in addition to 3 true signal features.

Why does plain `LinearRegression()` fail catastrophically here, and how do Ridge and Lasso behave?

- [ ] **A.** With more predictors than rows (`123 > 100`), plain `LinearRegression()` can fit the training data near-perfectly (`Train R² ≈ 1.0`) by chasing noise, yielding disastrous Test R²; regularization constrains coefficient growth so the model can still generalize.
- [ ] **B.** `Lasso` can isolate the 3 true signal features by zeroing out most of the 120 noise features.
- [ ] **C.** Plain `LinearRegression()` automatically drops 24 columns alphabetically when `m > n`.
- [ ] **D.** `Ridge` is completely unaffected by `alpha` when `m > n`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** When `m > n`, an unregularized linear system is underdetermined and interpolates training noise (`Train R² = 1.0`), failing miserably on test data; regularization restores generalization.
- **Option B (Correct):** L1 sparsity is especially effective when only a few true signals sit inside many noise columns.
- **Option C (Incorrect):** OLS never drops columns alphabetically.
- **Option D (Incorrect):** Ridge relies directly on `alpha > 0` to make `(XᵀX + αI)` invertible and shrink all 123 weights.

</details>

---

### 70. Question

In `video_summary.md`, the instructor highlights:
"Without regularization, coefficients fluctuate significantly when training data changes slightly (different random samples). Regularization techniques stabilize these coefficients by penalizing large weights."

In a real production pipeline that retrains weekly on rolling historical sales data, why does this stability matter?

- [ ] **A.** Without regularization, adding or dropping a week of data could abruptly flip feature weights and swing business forecasts or stakeholder explanations from week to week; regularization makes predictions and feature attributions reliable across retrains.
- [ ] **B.** Regularization stops weekly data files from changing on disk.
- [ ] **C.** Regularization forces every weekly model to output the exact same constant number for all customers.
- [ ] **D.** Unregularized models cannot be saved with `joblib` or `pickle`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Model reliability across slightly updated training snapshots is a core operational benefit of regularization highlighted in both the video summary and notebook resampling test.
- **Option B (Incorrect):** Regularization stabilizes learned parameters during training, not files on disk.
- **Option C (Incorrect):** Only extreme over-regularization produces constant predictions; properly tuned regularization preserves signal while stabilizing weights.
- **Option D (Incorrect):** Both regularized and unregularized scikit-learn models serialize cleanly.

</details>

---

### 71. Question

Inspect the following code snippet from `regularisation.ipynb` (Cells 7–15):

```python
X = df[['sqft', "num_rooms", "age_years", 'distance_center_km']]
y = df['price_lakhs']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
baseline = LinearRegression()
baseline.fit(X_train, y_train)
print(round(baseline.score(X_train, y_train), 4))
print(round(baseline.score(X_test, y_test), 4))
```

What exact outputs did `regularisation.ipynb` produce for train R² and test R² (rounded to 4 decimal places)?

- [ ] **A.** `0.9978` (train) and `0.9979` (test)
- [ ] **B.** `0.9790` (train) and `0.9170` (test)
- [ ] **C.** `0.5000` (train) and `-0.5000` (test)
- [ ] **D.** `1.0000` (train) and `0.8500` (test)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Cell 13 printed `0.9978343820698663` (`0.9978`) and Cell 14 printed `0.997904759019552` (`0.9979`).
- **Option B (Incorrect):** `0.979` and `0.917` are from `housing_extended.csv` in the Pre-Read, not `regularisation.ipynb`.
- **Option C (Incorrect):** `-0.5` is from the manual worked check in the Notes, not the notebook output.
- **Option D (Incorrect):** Neither train nor test R² was `1.0000` or `0.8500`.

</details>

---

### 72. Question

Examine Cell 15 of `regularisation.ipynb` and its output:

```python
for feature, coef in zip(X.columns, baseline.coef_):
    print(f'{feature}: {coef:4f}')
```

```rust
sqft: 0.048707
num_rooms: 2.325408
age_years: -0.309634
distance_center_km: 0.529446
```

Which statements accurately describe what this code executes and displays?

- [ ] **A.** `zip(X.columns, baseline.coef_)` pairs each of the 4 feature names in order with its corresponding learned slope in `baseline.coef_`.
- [ ] **B.** `{coef:4f}` formats each float with default 6 digits after the decimal point (since minimum width `4` is smaller than `0.048707`).
- [ ] **C.** `baseline.coef_` includes the intercept term as its 5th element.
- [ ] **D.** The coefficient for `distance_center_km` (`+0.529446`) has the opposite sign of its correlation with `price_lakhs` (`-0.967821`).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** `baseline.coef_` is a 1D NumPy array of length `4`, aligned element-by-element with `X.columns`.
- **Option B (Correct):** In Python f-strings, `:4f` specifies minimum field width `4` and default precision `6`, printing 6 decimal places (`0.048707`).
- **Option C (Incorrect):** The intercept is stored separately in `baseline.intercept_`, not inside `baseline.coef_`.
- **Option D (Correct):** Pairwise correlation is `-0.967821`, yet multicollinearity pushes the OLS slope to `+0.529446`.

</details>

---

### 73. Question

Look at Cell 16 of `regularisation.ipynb`:

```python
import numpy as np
for seed in [1,2,3,4,5,6,7,8,9,10]:
    sample = X_train.sample(frac=0.8, random_state=seed)
    y_sample = y_train.loc[sample.index]
    m = LinearRegression().fit(sample, y_sample)
    print(f"seed={seed}:", dict(zip(X.columns, np.round(m.coef_, 3))))
```

Why is `y_sample = y_train.loc[sample.index]` critical on line 4?

- [ ] **A.** It aligns target values `y_sample` to the exact same shuffled/sampled row indices chosen by `X_train.sample(...)`; without `.loc[sample.index]`, `y_train` would misalign with `sample` or have mismatched row count.
- [ ] **B.** It converts `y_train` from lakhs into crores automatically.
- [ ] **C.** It sorts `X_train` alphabetically by column name.
- [ ] **D.** It sets `alpha = 0.8` inside `LinearRegression()`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `sample` contains 80% of `X_train` rows in sampled order, so `y_train.loc[sample.index]` extracts the exact matching target rows in the exact matching order.
- **Option B (Incorrect):** `.loc` performs index lookup without changing units.
- **Option C (Incorrect):** `.loc[sample.index]` slices `y_train` rows, not `X_train` columns.
- **Option D (Incorrect):** `LinearRegression()` has no `alpha` parameter.

</details>

---

### 74. Question

Inspect the output of Cell 16 vs Cell 24 in `regularisation.ipynb` for `num_rooms` across the 10 seeds (`1..10`):
- Cell 16 (`LinearRegression`): `[2.892, 3.093, 2.691, 0.865, 0.946, 1.941, 2.404, 2.662, 3.254, 2.519]`
- Cell 24 (`Ridge(alpha=100)`): `[0.031, 0.037, 0.034, 0.011, 0.013, 0.028, 0.031, 0.036, 0.04, 0.037]`

What does comparing these two lists reveal quantitatively?

- [ ] **A.** Under plain `LinearRegression`, `num_rooms` varies across a wide range of `2.389` (`0.865` to `3.254`), whereas under `Ridge(alpha=100)`, `num_rooms` stays within a tight range of `0.029` (`0.011` to `0.040`).
- [ ] **B.** `Ridge(alpha=100)` turned `num_rooms` into exact `0.000` for every seed.
- [ ] **C.** Plain `LinearRegression` produced more stable coefficients than `Ridge(alpha=100)`.
- [ ] **D.** Under `Ridge(alpha=100)`, `num_rooms` flipped negative on seeds 4 and 5.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `3.254 - 0.865 = 2.389` for OLS vs `0.040 - 0.011 = 0.029` for Ridge—over an 80x reduction in spread!
- **Option B (Incorrect):** Every seed under `Ridge(alpha=100)` kept `num_rooms` positive and nonzero (`0.011` to `0.040`).
- **Option C (Incorrect):** OLS had massive instability compared to Ridge.
- **Option D (Incorrect):** In Cell 24, `num_rooms` stayed positive on seeds 4 (`0.011`) and 5 (`0.013`).

</details>

---

### 75. Question

Look at Cells 26–29 of `regularisation.ipynb`:

```python
from sklearn.linear_model import Lasso
lasso = Lasso(alpha=6)
lasso.fit(X_train, y_train)
for feature, coef in zip(X.columns, lasso.coef_):
    print(f'{feature}: {coef:4f}')
```

```rust
sqft: 0.053594
num_rooms: 0.000000
age_years: -0.000000
distance_center_km: 0.000000
```

Why did Python print `-0.000000` for `age_years`, and what does it mean for feature selection?

- [ ] **A.** IEEE-754 floating-point arithmetic preserves a negative sign bit on zero (`-0.0`) when a negative coefficient shrinks to exact zero; numerically `-0.0 == 0.0`, meaning `age_years` was zeroed out just like `num_rooms` and `distance_center_km`.
- [ ] **B.** `-0.000000` means `age_years` actually has coefficient `-1.0` hidden beyond 6 decimal places.
- [ ] **C.** `Lasso(alpha=6)` failed to converge and kept `age_years` active.
- [ ] **D.** `-0.000000` means `age_years` is the strongest predictor in the model.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In IEEE-754 floats, a coefficient approaching `0` from the negative side becomes `-0.0`, which equals `0.0` (`np.abs(-0.0) > 1e-6` is `False`); thus Lasso retained only `sqft` (`0.053594`) and zeroed out the other 3 features.
- **Option B (Incorrect):** Formatting `-0.000000` prints `0` up to 6 decimal places, and in `Lasso(alpha=6)` it is exact float `-0.0`.
- **Option C (Incorrect):** Zeroing `age_years` is expected L1 feature elimination.
- **Option D (Incorrect):** `sqft` (`0.053594`) is the sole active predictor retained.

</details>

---

### 76. Question

Examine Cell 29 of `regularisation.ipynb` and its exact printed output:

```python
for a in [0.001, 0.01, 0.1, 0.5, 2, 3]:
    l = Lasso(alpha=a).fit(X_train, y_train)
    print(l.score(X_test, y_test))
```

```rust
0.9978981429266268
0.9978335342532304
0.9966865755293042
0.9949554694161997
0.9949431707353723
0.9949349566857507
```

Which statements accurately trace this loop's execution and outputs?

- [ ] **A.** As `a` increases from `0.001` to `3`, the test R² score decreases monotonically from `0.9979` down to `0.9949`.
- [ ] **B.** At `a = 0.001`, Lasso's test R² (`0.997898`) is nearly identical to the baseline `LinearRegression` test R² (`0.997905`).
- [ ] **C.** `Lasso(alpha=a).fit(X_train, y_train)` returns the fitted `Lasso` estimator instance, allowing `.score(X_test, y_test)` on the next line.
- [ ] **D.** The loop prints training R² scores because `X_test` was passed to `.score()`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Comparing the six outputs (`0.997898 > 0.997834 > 0.996687 > 0.994955 > 0.994943 > 0.994935`), test R² declines steadily on this clean dataset as `a` grows.
- **Option B (Correct):** Very small `alpha` (`0.001`) closely approximates unregularized OLS (`0.997898` vs `0.997905`).
- **Option C (Correct):** Scikit-Learn's `.fit()` returns `self` (the fitted estimator), so method chaining `Lasso(...).fit(...).score(...)` works cleanly.
- **Option D (Incorrect):** Passing `(X_test, y_test)` evaluates test R², not training R².

</details>

---

### 77. Question

Inspect Cell 23 of `regularisation.ipynb`:

```python
sqft: 0.048707
num_rooms: 2.325408
age_years: -0.309634
distance_center_km: 0.529446
```

What happens if a student accidentally executes Cell 23 directly as Python code in Jupyter?

- [ ] **A.** Python treats `sqft:`, `num_rooms:`, `age_years:`, and `distance_center_km:` as variable type annotations without assignments (or evaluates literal floats after them) without modifying `ridge.coef_`, because it was pasted plain output text rather than a `print` loop.
- [ ] **B.** Python automatically creates a `LinearRegression` object named `sqft`.
- [ ] **C.** Python raises a `ConvergenceWarning` from `sklearn.linear_model`.
- [ ] **D.** Jupyter converts the cell into a Ridge plot automatically.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In Python 3.6+, `name: value` is valid PEP 526 variable annotation syntax (it stores annotations in `__annotations__` without assigning values or raising SyntaxError), explaining why Cell 23 sits in the notebook without a traceback.
- **Option B (Incorrect):** Annotation syntax never instantiates `LinearRegression`.
- **Option C (Incorrect):** No scikit-learn estimator is called in Cell 23.
- **Option D (Incorrect):** No plotting library (`matplotlib`/`seaborn`) is invoked.

</details>

---

### 78. Question

Look at the pre-read's Lasso coefficient counting snippet:

```python
from sklearn.linear_model import Lasso
import numpy as np

lasso = Lasso(alpha=1.0, max_iter=10000)
lasso.fit(X_train, y_train)
nonzero = np.sum(np.abs(lasso.coef_) > 1e-6)
```

Why did the author write `np.sum(np.abs(lasso.coef_) > 1e-6)` instead of `np.sum(lasso.coef_ > 0)`?

- [ ] **A.** Because valid nonzero coefficients can be negative (for instance, `age_years` having a negative weight), and `lasso.coef_ > 0` would wrongly exclude negative active features, while `> 1e-6` also guards against tiny floating-point noise near zero.
- [ ] **B.** Because `lasso.coef_` stores strings rather than floats.
- [ ] **C.** Because `np.abs()` squares every coefficient just like Ridge L2.
- [ ] **D.** Because `lasso.coef_` returns R² values instead of feature weights.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Features negatively correlated with price (like `age_years`) have negative nonzero coefficients; taking `np.abs(...) > 1e-6` counts both positive and negative active weights while ignoring floating-point rounding dust.
- **Option B (Incorrect):** `lasso.coef_` is a numeric float64 NumPy array.
- **Option C (Incorrect):** `np.abs()` takes absolute values (`|wᵢ|`), not squares.
- **Option D (Incorrect):** `lasso.coef_` stores learned feature coefficients, not R².

</details>

---

### 79. Question

An engineer writes the following code to inspect Ridge coefficients and hits an unexpected bug:

```python
from sklearn.linear_model import Ridge

ridge = Ridge(alpha=10.0)
print(dict(zip(X.columns, ridge.coef_)))
```

What error will Python raise when executing line 4, and why?

- [ ] **A.** `AttributeError: 'Ridge' object has no attribute 'coef_'`, because `.fit(X_train, y_train)` was never called before accessing `.coef_`.
- [ ] **B.** `ValueError: alpha cannot be 10.0`, because Ridge only accepts `alpha <= 1.0`.
- [ ] **C.** `TypeError: zip() takes 1 argument`, because `zip` cannot combine Index and ndarray.
- [ ] **D.** `KeyError: 'coef_'`, because `dict()` rejects float values.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In Scikit-Learn, trailing-underscore learned attributes like `coef_` and `intercept_` are created only during `.fit(...)`; accessing them beforehand raises `AttributeError`.
- **Option B (Incorrect):** Ridge accepts any `alpha >= 0` (including `10.0`, `100`, `1000`).
- **Option C (Incorrect):** `zip()` accepts two or more iterables cleanly.
- **Option D (Incorrect):** `dict(zip(...))` accepts string keys and float values without issue once `ridge.coef_` exists.

</details>

---

### 80. Question

Trace this code snippet modeled on `18. Regularization_Pre-Read.md`:

```python
import pandas as pd
from sklearn.model_selection import train_test_split

df = pd.read_csv("housing_extended.csv")  # shape (60, 18), target is "PriceLakhs"
X = df.drop(columns=["PriceLakhs"])
y = df["PriceLakhs"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=45)
```

**What are the exact shapes of `X_train` and `X_test`?** (Enter `X_train` rows, `X_test` rows, and predictor count `m` in the options below.)

- [ ] **A.** `X_train`: `(48, 17)` and `X_test`: `(12, 17)`
- [ ] **B.** `X_train`: `(48, 18)` and `X_test`: `(12, 18)`
- [ ] **C.** `X_train`: `(45, 17)` and `X_test`: `(15, 17)`
- [ ] **D.** `X_train`: `(12, 17)` and `X_test`: `(48, 17)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Dropping `"PriceLakhs"` leaves `18 - 1 = 17` predictor columns; `test_size=0.2` on `60` rows puts `0.2 × 60 = 12` rows in `X_test` and `48` rows in `X_train`.
- **Option B (Incorrect):** `18` includes the target column `"PriceLakhs"`, which was dropped from `X`.
- **Option C (Incorrect):** `random_state=45` is the RNG seed, not the number of training rows (`48`).
- **Option D (Incorrect):** `test_size=0.2` assigns 20% (`12`) to `X_test` and 80% (`48`) to `X_train`, not the reverse.

</details>

---

### 81. Question

Review this snippet from `18. Regularization_Notes.md`:

```python
for name, coef in zip(feature_cols, baseline.coef_):
    print(name, coef)
```

Suppose `feature_cols` has 4 column names, and `baseline` was actually fit on `X_train` after accidentally dropping one column (so `X_train` has 3 columns).

What happens in Python when `zip(feature_cols, baseline.coef_)` runs with lengths 4 and 3?

- [ ] **A.** By default (`strict=False`), `zip()` silently stops at length 3 and prints only the first 3 feature names paired with the 3 coefficients, hiding the column mismatch bug.
- [ ] **B.** `zip()` pads `baseline.coef_` with `0.0` for the 4th feature automatically.
- [ ] **C.** `zip()` raises `IndexError` automatically in Python without `strict=True`.
- [ ] **D.** `baseline.coef_` automatically expands to length 4.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Python's `zip()` stops at the shortest iterable by default unless `strict=True` is passed, which can silently mask column misalignment if `feature_cols` isn't taken directly from `X_train.columns`.
- **Option B (Incorrect):** `zip()` never pads shorter iterables with `0.0`.
- **Option C (Incorrect):** `zip()` only raises `ValueError` on mismatched lengths when `strict=True` is explicitly specified.
- **Option D (Incorrect):** `baseline.coef_` always has length equal to `n_features_in_` (`3`).

</details>

---

### 82. Question

Examine the difference between the two code snippets below:

```python
# Snippet 1
ridge = Ridge(alpha=100)
ridge.fit(X_train, y_train)
print(ridge.score(X_test, y_test))

# Snippet 2
elastic = ElasticNet(alpha=100, l1_ratio=0.0)
elastic.fit(X_train, y_train)
print(elastic.score(X_test, y_test))
```

What key Scikit-Learn implementation detail should a developer know when comparing `ElasticNet(alpha=100, l1_ratio=0.0)` and `Ridge(alpha=100)`?

- [ ] **A.** Conceptually `l1_ratio=0.0` gives a pure L2 penalty, but in Scikit-Learn's `ElasticNet` implementation: (1) `ElasticNet` divides MSE by `2n` (`(1 / (2 * n_samples)) * ||y - Xw||^2 + ...`) whereas `Ridge` minimizes `||y - Xw||^2 + alpha * ||w||^2`, and (2) `ElasticNet(l1_ratio=0)` issues a `UserWarning` about coordinate descent failing to converge cleanly without L1 and recommends `Ridge` directly.
- [ ] **B.** Both estimators run identical closed-form matrix inversion `(XᵀX + αI)⁻¹Xᵀy`.
- [ ] **C.** `ElasticNet(l1_ratio=0.0)` actually applies L1 Lasso and ignores L2 completely.
- [ ] **D.** `Ridge` cannot accept `alpha=100` unless `l1_ratio` is also passed.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** While mathematically `l1_ratio=0` represents pure L2 in the conceptual formula, Scikit-Learn scales the objective by `1/(2n)` in `ElasticNet`/`Lasso` vs unnormalized SSE in `Ridge`, and explicitly warns users passing `l1_ratio=0` to use `Ridge` instead.
- **Option B (Incorrect):** `ElasticNet` uses coordinate descent rather than Ridge's closed-form/Cholesky linear solver.
- **Option C (Incorrect):** `l1_ratio=0.0` zeros out the L1 term and leaves L2.
- **Option D (Incorrect):** `Ridge` has no `l1_ratio` parameter (`TypeError` if passed).

</details>

---

### 83. Question

Inspect Cell 24 of `regularisation.ipynb`:

```python
import numpy as np
for seed in [1,2,3,4,5,6,7,8,9,10]:
    sample = X_train.sample(frac=0.8, random_state=seed)
    y_sample = y_train.loc[sample.index]
    m = Ridge(alpha=100).fit(sample, y_sample)
    print(f"seed={seed}:", dict(zip(X.columns, np.round(m.coef_, 3))))
```

And its outputs for `seed=4` and `seed=5`:

```rust
seed=4: {'sqft': np.float64(0.052), 'num_rooms': np.float64(0.011), 'age_years': np.float64(-0.066), 'distance_center_km': np.float64(-0.001)}
seed=5: {'sqft': np.float64(0.053), 'num_rooms': np.float64(0.013), 'age_years': np.float64(-0.084), 'distance_center_km': np.float64(0.026)}
```

Which statements accurately reflect this code and output?

- [ ] **A.** Each iteration fits a brand-new `Ridge(alpha=100)` on an independent 80% subsample of `X_train`.
- [ ] **B.** Comparing `Ridge(alpha=100)` (`seed=5` `distance_center_km`: `0.026`) against `LinearRegression` in Cell 16 (`seed=5` `distance_center_km`: `1.039`), Ridge reduced the weight magnitude by roughly `40x`.
- [ ] **C.** `np.round(m.coef_, 3)` mutates `m.coef_` inside the fitted model permanently.
- [ ] **D.** The notebook uses `Ridge(alpha=100)` in Cell 24, whereas Cell 19 used `Ridge(alpha=1000)`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Inside the loop, `Ridge(alpha=100).fit(...)` creates and fits a fresh model on each `sample`.
- **Option B (Correct):** Under OLS (`seed=5`), `distance_center_km` jumped to `1.039`; under `Ridge(alpha=100)`, it shrank to `0.026` (`1.039 / 0.026 ≈ 40`).
- **Option C (Incorrect):** `np.round(m.coef_, 3)` returns a new rounded copy for printing without mutating `m.coef_`.
- **Option D (Correct):** Cell 19 fitted `Ridge(alpha=1000)` on full `X_train`, while Cell 24 tested `Ridge(alpha=100)` across 10 seeds.

</details>

---

### 84. Question

Look at the `housing_multicollinear.csv` first 5 rows from Cell 5 of `regularisation.ipynb`:

```rust
   sqft  num_rooms  age_years  distance_center_km  price_lakhs
0   800          3         15                  12           40
1  1200          4         10                   9           65
2  1500          5          8                   7           78
3  2000          6          5                   4          105
4  2500          7          3                   2          130
```

Suppose we use the `Lasso(alpha=6)` fitted coefficients from Cell 28 (`sqft: 0.053594`, all other coefficients `0.0`) and assume `intercept_ = -1.5`. What does `Lasso(alpha=6)` predict for row 3 (`sqft=2000, num_rooms=6, age_years=5, distance_center_km=4`)?

- [ ] **A.** `105.688` lakhs
- [ ] **B.** `108.688` lakhs
- [ ] **C.** `98.500` lakhs
- [ ] **D.** `130.000` lakhs

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Since `num_rooms`, `age_years`, and `distance_center_km` all have `0.0` coefficients, `ŷ = -1.5 + 0.053594 × 2000 = -1.5 + 107.188 = 105.688`.
- **Option B (Incorrect):** `108.688` mistakenly adds `+1.5` instead of `-1.5` (`107.188 + 1.5`).
- **Option C (Incorrect):** `98.500` does not match `0.053594 × 2000 - 1.5`.
- **Option D (Incorrect):** `130` is row 4's actual price, not row 3's prediction.

</details>

---

### 85. Question

A student writes a `GridSearchCV` pipeline to tune `ElasticNet` on `X_train, y_train`:

```python
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import ElasticNet
from sklearn.model_selection import GridSearchCV

pipe = Pipeline([
    ("scaler", StandardScaler()),
    ("model", ElasticNet(max_iter=10000))
])

param_grid = {
    "alpha": [0.1, 1.0, 10.0],
    "l1_ratio": [0.2, 0.5, 0.8]
}

gs = GridSearchCV(pipe, param_grid, cv=5, scoring="r2")
gs.fit(X_train, y_train)
```

What bug exists in `param_grid`, and how must it be fixed?

- [ ] **A.** When tuning an estimator inside a `Pipeline`, `GridSearchCV` requires the step name prefix `"model__"`, so the keys must be `"model__alpha"` and `"model__l1_ratio"`; otherwise `gs.fit` raises a `ValueError`.
- [ ] **B.** `StandardScaler()` cannot be used inside a `Pipeline` with `ElasticNet`.
- [ ] **C.** `scoring="r2"` is invalid in `GridSearchCV`; only `"mse"` works.
- [ ] **D.** `cv=5` must be changed to `cv=0.2`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Scikit-Learn's `Pipeline` namespaces parameters as `<step_name>__<param_name>`; without `"model__"`, `pipe.set_params(alpha=...)` fails with `ValueError: Invalid parameter 'alpha' for estimator Pipeline`.
- **Option B (Incorrect):** `StandardScaler()` + `ElasticNet()` is the canonical pipeline pattern.
- **Option C (Incorrect):** `"r2"` is a standard valid scoring string in Scikit-Learn.
- **Option D (Incorrect):** `cv` takes an integer fold count (`5`) or CV splitter, not a float `0.2`.

</details>

---

### 86. Question

Examine this snippet trying to evaluate `Ridge` and `Lasso` side by side:

```python
from sklearn.linear_model import Ridge, Lasso
from sklearn.metrics import mean_absolute_error, r2_score

for name, mdl in [("Ridge", Ridge(alpha=1.0)), ("Lasso", Lasso(alpha=1.0, max_iter=10000))]:
    mdl.fit(X_train, y_train)
    preds = mdl.predict(X_test)
    print(name, round(mean_absolute_error(y_test, preds), 2), round(r2_score(y_test, preds), 3))
```

If run on the exact `housing_extended.csv` split from `18. Regularization_Pre-Read.md`, what two lines does this code print?

- [ ] **A.** `Ridge 5.75 0.93` and `Lasso 4.56 0.957`
- [ ] **B.** `Ridge 6.32 0.917` and `Lasso 4.66 0.953`
- [ ] **C.** `Ridge 3.48 0.979` and `Lasso 3.41 0.997`
- [ ] **D.** `Ridge 0.93 5.75` and `Lasso 0.957 4.56`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In Section E of the pre-read: `Ridge(alpha=1.0)` gives Test MAE `5.75` and Test R² `0.93` (`0.930` printed as `0.93` by `round(..., 3)`), and `Lasso(alpha=1.0)` gives Test MAE `4.56` and Test R² `0.957`.
- **Option B (Incorrect):** `6.32 / 0.917` belongs to plain `LinearRegression`, and `4.66 / 0.953` belongs to `ElasticNet`.
- **Option C (Incorrect):** `3.48` and `3.41` are *training* MAEs, whereas the code passes `y_test` and `preds` (from `X_test`).
- **Option D (Incorrect):** The code prints `MAE` first and `R²` second, not `R²` first.

</details>

---

### 87. Question

Look closely at the two code calls below on `housing_extended.csv`:

```python
from sklearn.linear_model import Ridge
r = Ridge(alpha=1.0).fit(X_train, y_train)
coef_map = dict(zip(X.columns, r.coef_))
```

What does `round(coef_map["Bedrooms"], 3)` evaluate to in the pre-read, and how does it compare to plain `LinearRegression`?

- [ ] **A.** `-2.905`, shrunk from plain `LinearRegression`'s extreme `-9.82`.
- [ ] **B.** `0.0`, identical to `Lasso(alpha=1.0)`.
- [ ] **C.** `+2.325`, identical to `num_rooms` in `regularisation.ipynb`.
- [ ] **D.** `-9.82`, unchanged from plain `LinearRegression`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In Section B of the pre-read, `Ridge(alpha=1.0)` output `Bedrooms coefficient: -2.905`, pulled back from plain OLS's `-9.82`.
- **Option B (Incorrect):** `0.0` was the output of `Lasso(alpha=1.0)` in Section C, not Ridge.
- **Option C (Incorrect):** `2.325` was `num_rooms` in `regularisation.ipynb`, a different dataset.
- **Option D (Incorrect):** Ridge shrunk `-9.82` substantially toward zero (`-2.905`).

</details>

---

### 88. Question

An analyst checks the L2 norm of Ridge coefficients using NumPy:

```python
import numpy as np
from sklearn.linear_model import Ridge

r = Ridge(alpha=10.0).fit(X_train, y_train)
l2_norm = np.linalg.norm(r.coef_)
```

Suppose `r.coef_` is `[3.0, -4.0, 0.0]`.

**What exact value does `l2_norm` evaluate to?** (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `5`

#### Explanations:
Step-by-step calculation:
1. `np.linalg.norm(v)` computes the Euclidean (L2) norm: `√(∑ wᵢ²)`.
2. `∑ wᵢ² = 3.0² + (-4.0)² + 0.0² = 9 + 16 + 0 = 25`.
3. `√25 = 5`.

</details>

---

### 89. Question

Inspect this code attempting to tune `Ridge` across several `alpha` values:

```python
alphas = [0.01, 0.1, 1, 10, 100]
best_score = -999
best_alpha = None

for a in alphas:
    model = Ridge(alpha=a).fit(X_train, y_train)
    score = model.score(X_train, y_train)  # <-- Line A
    if score > best_score:
        best_score = score
        best_alpha = a

print(best_alpha)
```

What value will `best_alpha` always end up as, and why is Line A a methodological bug?

- [ ] **A.** `best_alpha` will be `0.01` because Line A scores on `(X_train, y_train)` instead of held-out validation/test data, and training R² is highest at the smallest `alpha`.
- [ ] **B.** `best_alpha` will be `100` because higher `alpha` always maximizes training R².
- [ ] **C.** `best_alpha` will be `None` because `Ridge.score()` returns negative MSE.
- [ ] **D.** `best_alpha` will be `1` because `Ridge` ignores `alpha` values outside `[0.5, 5]`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Any positive penalty shrinks coefficients away from the OLS training-error minimum, so training R² strictly decreases as `alpha` rises; evaluating on `X_train` therefore always picks the smallest `alpha` (`0.01`).
- **Option B (Incorrect):** Larger `alpha` *lowers* training R², never raises it.
- **Option C (Incorrect):** `Ridge.score()` returns R² (`> -999`).
- **Option D (Incorrect):** Ridge honors every non-negative `alpha`.

</details>

---

### 90. Question

Consider `RidgeCV` and `LassoCV` in `sklearn.linear_model`:

```python
from sklearn.linear_model import RidgeCV, LassoCV

ridge_cv = RidgeCV(alphas=[0.1, 1.0, 10.0, 100.0], cv=5)
ridge_cv.fit(X_train, y_train)
print(ridge_cv.alpha_)
```

Which statements accurately describe `RidgeCV` and `LassoCV` behavior?

- [ ] **A.** `ridge_cv.alpha_` stores the winning `alpha` selected from `[0.1, 1.0, 10.0, 100.0]` via 5-fold cross-validation on `(X_train, y_train)`.
- [ ] **B.** After finding the best `alpha_`, `RidgeCV` automatically refits the model on the full `(X_train, y_train)` using that `alpha_`, so `ridge_cv.predict(X_test)` is immediately ready.
- [ ] **C.** `RidgeCV` tunes `alpha` by peeking at `X_test` and `y_test` internally.
- [ ] **D.** `LassoCV` can automatically generate a candidate grid of alphas if `alphas` is not manually specified, and exposes `lasso_cv.alpha_` after `.fit()`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** `RidgeCV` evaluates all candidate alphas via CV and records the best value in `.alpha_`.
- **Option B (Correct):** Like `GridSearchCV(refit=True)`, `RidgeCV` and `LassoCV` refit on all of `(X_train, y_train)` with the chosen `alpha_`.
- **Option C (Incorrect):** `RidgeCV.fit(X_train, y_train)` never sees `X_test` or `y_test`.
- **Option D (Correct):** `LassoCV` automatically constructs a logarithmic path of alphas along the regularization path when `alphas=None` and exposes `.alpha_`.

</details>

---

### 91. Question

A developer runs `Lasso(alpha=0.5)` from `18. Regularization_Notes.md` on `housing_multicollinear.csv` and compares it with `Ridge(alpha=1.0)`:

```python
ridge = Ridge(alpha=1.0).fit(X_train, y_train)
lasso = Lasso(alpha=0.5).fit(X_train, y_train)
```

According to `18. Regularization_Notes.md`, what happens in each case?

Which statements match the exact observations recorded in `18. Regularization_Notes.md`?

- [ ] **A.** `Ridge(alpha=1.0)` scores about `0.995` on the test set and keeps all features with shrunken non-zero coefficients.
- [ ] **B.** `Lasso(alpha=0.5)` keeps only `square_feet` (`sqft`) non-zero and sets the other three coefficients to zero.
- [ ] **C.** `Ridge(alpha=1.0)` sets `square_feet` to `0.0` and keeps only `num_rooms`.
- [ ] **D.** `Lasso(alpha=0.5)` keeps all four coefficients larger than the unregularized baseline.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** Lines 169–170 of the notes report `Ridge(alpha=1.0)` scoring `~0.995` on test and shrinking weights without setting them to zero.
- **Option B (Correct):** Line 180 of the notes explicitly states that at `Lasso(alpha=0.5)`, only `square_feet` remains non-zero while the others become zero.
- **Option C (Incorrect):** Ridge keeps all features nonzero.
- **Option D (Incorrect):** Regularization shrinks coefficients rather than enlarging them above OLS.

</details>

---

### 92. Question

Examine this code calculating R² manually, matching the worked check in `18. Regularization_Notes.md`:

```python
import numpy as np

y_true = np.array([1, 2, 3])
y_pred = np.array([2, 3, 4])

sse = np.sum((y_true - y_pred) ** 2)
sst = np.sum((y_true - np.mean(y_true)) ** 2)
r2 = 1 - sse / sst
print(sse, sst, r2)
```

What exact values are printed for `sse`, `sst`, and `r2`?

- [ ] **A.** `3 2.0 -0.5`
- [ ] **B.** `2 3.0 0.3333333333333333`
- [ ] **C.** `3 2.0 0.5`
- [ ] **D.** `0 2.0 1.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Residuals `y_true - y_pred` are `[-1, -1, -1]`, so `sse = 1 + 1 + 1 = 3`. Mean of `[1, 2, 3]` is `2.0`, so deviations are `[-1, 0, 1]` and `sst = 1 + 0 + 1 = 2.0`. Thus `r2 = 1 - 3/2.0 = -0.5`.
- **Option B (Incorrect):** `sse` is `3` and `sst` is `2.0`, not the reverse.
- **Option C (Incorrect):** `1 - 1.5 = -0.5`, not `+0.5`.
- **Option D (Incorrect):** Every prediction is off by `1`, so `sse = 3`, not `0`.

</details>

---

### 93. Question

Suppose a student executes:

```python
from sklearn.preprocessing import PolynomialFeatures
import numpy as np

X_small = np.array([[1, 2, 3, 4]])  # 1 row, 4 features
poly = PolynomialFeatures(degree=2, include_bias=False)
X_poly = poly.fit_transform(X_small)
print(X_poly.shape[1])
```

**What integer does `X_poly.shape[1]` print?** (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `14`

#### Explanations:
Step-by-step calculation:
1. With `d = 4` original features and `degree=2`, `include_bias=False`:
   - `4` linear terms (`x₁, x₂, x₃, x₄`)
   - `4` squared terms (`x₁², x₂², x₃², x₄²`)
   - `C(4, 2) = (4 × 3) / 2 = 6` pairwise interaction terms (`x₁x₂, x₁x₃, x₁x₄, x₂x₃, x₂x₄, x₃x₄`)
2. Total features = `4 + 4 + 6 = 14` (also given by `C(4 + 2, 2) - 1 = 15 - 1 = 14`).

</details>

---

### 94. Question

Look at the following ElasticNet tuning snippet:

```python
from sklearn.linear_model import ElasticNet

for ratio in [0.0, 0.5, 1.0]:
    model = ElasticNet(alpha=1.0, l1_ratio=ratio, max_iter=10000)
    model.fit(X_train, y_train)
    nz = np.sum(np.abs(model.coef_) > 1e-6)
    print(f"ratio={ratio}: nonzero={nz}")
```

Which pattern of `nonzero` counts is expected across `[0.0, 0.5, 1.0]` on `housing_extended.csv` (17 features)?

- [ ] **A.** `ratio=0.0` keeps all `17` features nonzero (L2 behavior), `ratio=0.5` keeps an intermediate count (`12`), and `ratio=1.0` produces the sparsest model (pure L1 behavior, keeping fewest nonzero features).
- [ ] **B.** `ratio=0.0` sets all `17` features to `0`, while `ratio=1.0` keeps all `17` nonzero.
- [ ] **C.** All three ratios produce `nonzero=17`.
- [ ] **D.** `ratio=0.5` produces fewer nonzero features than `ratio=1.0` and more than `ratio=0.0`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Moving `l1_ratio` from `0.0` -> `0.5` -> `1.0` shifts from pure L2 (keeps all 17) to 50/50 blend (12 nonzero in pre-read) to pure L1 (maximum sparsity).
- **Option B (Incorrect):** This reverses the behavior of `l1_ratio = 0.0` (Ridge) and `l1_ratio = 1.0` (Lasso).
- **Option C (Incorrect):** `l1_ratio = 0.5` and `1.0` perform L1 feature elimination.
- **Option D (Incorrect):** `ratio=1.0` has 100% L1 weight, making it at least as sparse as (typically sparser than) `ratio=0.5`.

</details>

---

### 95. Question

An engineer inspects a correlation matrix in `regularisation.ipynb` Cell 6:

```python
df.corr()
```

```rust
                        sqft  num_rooms  age_years  distance_center_km  price_lakhs
sqft                1.000000   0.979095  -0.928444           -0.967920     0.998466
num_rooms           0.979095   1.000000  -0.915957           -0.947678     0.983811
age_years          -0.928444  -0.915957   1.000000            0.973202    -0.932230
distance_center_km -0.967920  -0.947678   0.973202            1.000000    -0.967821
price_lakhs         0.998466   0.983811  -0.932230           -0.967821     1.000000
```

Which statements accurately reflect properties of this correlation matrix?

- [ ] **A.** The matrix is symmetric across the main diagonal of `1.000000` values (e.g., `corr(sqft, num_rooms) == corr(num_rooms, sqft) == 0.979095`).
- [ ] **B.** Among all 4 predictors, `sqft` has the strongest absolute correlation with `price_lakhs` (`0.998466`), which aligns with `Lasso(alpha=6)` keeping only `sqft`.
- [ ] **C.** Every predictor-to-predictor pair has `|r| > 0.91`, exceeding the `0.7` multicollinearity rule of thumb.
- [ ] **D.** `df.corr()` only works if `price_lakhs` is dropped before calling it.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Pearson correlation is symmetric (`r(A, B) = r(B, A)`), and self-correlation is always `1.0`.
- **Option B (Correct):** `0.998466 > 0.983811 > 0.967821 > 0.932230`; `sqft` is the tightest predictor of `price_lakhs` and survives `Lasso(alpha=6)` alone.
- **Option C (Correct):** The weakest predictor pair (`num_rooms` vs `age_years`) still has `|-0.915957| > 0.91 > 0.7`.
- **Option D (Incorrect):** Including `price_lakhs` in `df.corr()` is helpful because it lets you inspect both feature-target correlations and feature-feature correlations.

</details>

---

### 96. Question

A student checks `ElasticNet(alpha=1.0, l1_ratio=0.5)` and accidentally passes `l1_ratio=1.5`:

```python
from sklearn.linear_model import ElasticNet
model = ElasticNet(alpha=1.0, l1_ratio=1.5)
model.fit(X_train, y_train)
```

What happens when `l1_ratio=1.5` is fitted in Scikit-Learn?

- [ ] **A.** Scikit-Learn raises an `InvalidParameterError` / `ValueError` because `l1_ratio` must lie in the closed interval `[0.0, 1.0]`.
- [ ] **B.** Scikit-Learn silently clips `l1_ratio` to `1.0`.
- [ ] **C.** `ElasticNet` multiplies the L2 term by `-0.5` and runs normally.
- [ ] **D.** `ElasticNet` automatically multiplies `alpha` by `1.5`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Because `l1_ratio` represents a convex mixing proportion (`0 ≤ l1_ratio ≤ 1`), Scikit-Learn validates parameter bounds at `.fit()` time and raises `InvalidParameterError` (a `ValueError` subclass).
- **Option B (Incorrect):** Scikit-Learn rejects out-of-range parameters rather than silently clipping them.
- **Option C (Incorrect):** A negative L2 weight `(1 - 1.5) = -0.5` would make the objective non-convex and unbounded below, so it is disallowed.
- **Option D (Incorrect):** `l1_ratio` does not rescale `alpha`.

</details>

---

### 97. Question

Trace the following pipeline code carefully:

```python
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler, PolynomialFeatures
from sklearn.linear_model import Ridge

pipe = make_pipeline(
    PolynomialFeatures(degree=2, include_bias=False),
    StandardScaler(),
    Ridge(alpha=10.0)
)
pipe.fit(X_train, y_train)
```

Suppose `X_train` has shape `(80, 3)`. What is the exact length of `pipe.named_steps["ridge"].coef_`?

- [ ] **A.** `9`
- [ ] **B.** `3`
- [ ] **C.** `6`
- [ ] **D.** `10`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `PolynomialFeatures(degree=2, include_bias=False)` on `3` features creates `3` linear + `3` squared + `C(3, 2) = 3` interaction features = `9` features. `StandardScaler` preserves the 9 columns, so `Ridge` fits `9` coefficients.
- **Option B (Incorrect):** `3` would be the count before polynomial expansion.
- **Option C (Incorrect):** `6` omits either the 3 linear terms or the 3 squared terms.
- **Option D (Incorrect):** `10` includes the constant bias column (`include_bias=True`), which is disabled here (`include_bias=False`).

</details>

---

### 98. Question

Look at how `make_pipeline` names steps in Scikit-Learn:

```python
pipe = make_pipeline(StandardScaler(), Ridge(alpha=5.0))
```

How do you access the fitted Ridge model's `.coef_` attribute from `pipe`?

- [ ] **A.** `pipe.named_steps["ridge"].coef_` (or `pipe[-1].coef_`)
- [ ] **B.** `pipe.coef_`
- [ ] **C.** `pipe.named_steps["Ridge"].coef_` (capital `R`)
- [ ] **D.** `pipe.scaler.coef_`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `make_pipeline` auto-lowercases class names (`"standardscaler"`, `"ridge"`), and `pipe[-1]` indexes the final step directly.
- **Option B (Incorrect):** `Pipeline` objects do not expose `.coef_` directly; you must index the estimator step.
- **Option C (Incorrect):** Step names created by `make_pipeline` are lowercase (`"ridge"`), so `"Ridge"` raises `KeyError`.
- **Option D (Incorrect):** `StandardScaler` has `.mean_` and `.scale_`, not `.coef_`.

</details>

---

### 99. Question

Examine this debugging scenario using `Ridge` and `train_test_split`:

```python
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.fit_transform(X_test)  # <-- Bug!
model = Ridge(alpha=1.0).fit(X_train_scaled, y_train)
```

Why does line 4 contain a critical bug, and how does it corrupt evaluation?

- [ ] **A.** Calling `fit_transform` on `X_test` recomputes a brand-new mean and standard deviation from the test set instead of applying `X_train`'s scaling parameters (`scaler.transform(X_test)`), causing inconsistent coordinate scales and test-set leakage.
- [ ] **B.** `scaler.fit_transform(X_test)` raises an error because `StandardScaler` can only be called once in a script.
- [ ] **C.** `Ridge(alpha=1.0)` automatically undoes `StandardScaler` during `.fit()`.
- [ ] **D.** `X_test_scaled` loses half of its rows when `fit_transform` is called.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `X_test` must ALWAYS be scaled using `scaler.transform(X_test)` (using the mean/std fitted on `X_train`), never `fit_transform(X_test)`. Using `fit_transform` shifts test inputs into a different coordinate system!
- **Option B (Incorrect):** `fit_transform` executes without raising an exception, making it a silent, dangerous bug.
- **Option C (Incorrect):** `Ridge` fits directly on whatever array is passed.
- **Option D (Incorrect):** `fit_transform` preserves row count.

</details>

---

### 100. Question

Look at the Pre-Read snippet for comparing `Ridge` across `alpha` values:

```python
from sklearn.linear_model import Ridge
from sklearn.metrics import r2_score

for a in [0.01, 0.1, 1, 10, 100]:
    r = Ridge(alpha=a).fit(X_train, y_train)
    print(f"alpha={a}: test_R2={round(r2_score(y_test, r.predict(X_test)), 3)}, norm={round(np.linalg.norm(r.coef_), 2)}")
```

Which statements correctly describe what this loop checks?

- [ ] **A.** It prints both held-out generalization (`test_R2`) and overall coefficient magnitude (`L2 norm`) side by side for each candidate `alpha`.
- [ ] **B.** On `housing_extended.csv`, `norm` decreases monotonically (`10.47 -> 8.95 -> 4.52 -> 2.76 -> 1.38`) while `test_R2` rises (`0.917 -> 0.956`).
- [ ] **C.** Replacing `r2_score(y_test, r.predict(X_test))` with `r.score(X_test, y_test)` computes the exact same R² metric.
- [ ] **D.** Passing `y_test` before `X_test` in `r.score(y_test, X_test)` produces the same result.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** The f-string prints `test_R2` and `np.linalg.norm(r.coef_)` for every `a`.
- **Option B (Correct):** This matches the exact 5-row table in Section B of `18. Regularization_Pre-Read.md`.
- **Option C (Correct):** `Ridge.score(X_test, y_test)` computes `r2_score(y_test, r.predict(X_test))`.
- **Option D (Incorrect):** `r.score(X, y)` expects features `X` first and target `y` second; reversing them fails with a shape mismatch `ValueError`.

</details>

---

### 101. Question

A Ridge regression model uses the penalized loss formula `L_ridge(w) = MSE + α · ∑ wᵢ²`. On a validation batch, the model achieves `MSE = 12.5` with regularization strength `α = 0.5` and learned weights `w = [4, -2, 1]`.

What is the exact total Ridge loss `L_ridge(w)`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `23`

#### Explanations:
Step-by-step calculation:
1. Compute the sum of squared weights: `∑ wᵢ² = 4² + (-2)² + 1² = 16 + 4 + 1 = 21`.
2. Multiply by `α = 0.5`: `0.5 × 21 = 10.5`.
3. Add `MSE = 12.5`: `L_ridge(w) = 12.5 + 10.5 = 23.0` (`23`).

</details>

---

### 102. Question

A Lasso regression model minimizes `L_lasso(w) = MSE + α · ∑ |wᵢ|`. Suppose on a given dataset, `MSE = 8.4`, `α = 1.5`, and the coefficient vector is `w = [3, -2, 0, -1]`.

What is the exact total Lasso loss `L_lasso(w)`? (Enter a number rounded to 1 decimal place)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `17.4`

#### Explanations:
Step-by-step calculation:
1. Compute the sum of absolute weights: `∑ |wᵢ| = |3| + |-2| + |0| + |-1| = 3 + 2 + 0 + 1 = 6`.
2. Multiply by `α = 1.5`: `1.5 × 6 = 9.0`.
3. Add `MSE = 8.4`: `L_lasso(w) = 8.4 + 9.0 = 17.4`.

</details>

---

### 103. Question

An ElasticNet model applies the penalty term `P(w) = α · [ l1_ratio · ∑ |wᵢ| + (1 - l1_ratio) · ∑ wᵢ² ]`. Given `α = 2.0`, `l1_ratio = 0.5`, and `w = [2, -3, 0]`,

What is the exact value of the ElasticNet penalty term `P(w)`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `18`

#### Explanations:
Step-by-step calculation:
1. L1 sum: `∑ |wᵢ| = |2| + |-3| + |0| = 5`.
2. L2 sum: `∑ wᵢ² = 2² + (-3)² + 0² = 4 + 9 + 0 = 13`.
3. Blended penalty inside brackets: `0.5 × 5 + (1 - 0.5) × 13 = 2.5 + 6.5 = 9.0`.
4. Scale by `α = 2.0`: `P(w) = 2.0 × 9.0 = 18`.

</details>

---

### 104. Question

Two candidate weight vectors achieve identical `SSE = 10` on two correlated features (`x₁, x₂`):
- Candidate A: `w = [4, 4]`
- Candidate B: `w = [8, 0]`

Using the Ridge objective `Loss = SSE + α · ∑ wᵢ²` with `α = 1.0`,

Which candidate yields the lower Ridge loss, and by how much?

- [ ] **A.** Candidate A wins with loss `42` vs Candidate B's loss `74` (lower by `32`).
- [ ] **B.** Candidate B wins with loss `42` vs Candidate A's loss `74` (lower by `32`).
- [ ] **C.** Both tie with loss `18` because `4 + 4 == 8 + 0`.
- [ ] **D.** Candidate B wins with loss `18` vs Candidate A's loss `26`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Candidate A gives `10 + 1.0 × (4² + 4²) = 10 + 32 = 42`. Candidate B gives `10 + 1.0 × (8² + 0²) = 10 + 64 = 74`. Ridge prefers A (`74 - 42 = 32` lower), explaining why L2 shares weight across correlated predictors.
- **Option B (Incorrect):** Candidate B has the much larger squared sum (`64` vs `32`), not A.
- **Option C (Incorrect):** `4 + 4 == 8 + 0` applies to L1 `∑ |wᵢ|` (both equal `8`), not L2 `∑ wᵢ²`.
- **Option D (Incorrect):** `18` mistakenly uses `|wᵢ|` instead of `wᵢ²`.

</details>

---

### 105. Question

Now compare two candidate models under the Lasso objective `Loss = SSE + α · ∑ |wᵢ|` with `α = 1.0`:
- Candidate A (dense): `w = [3, 3]`, `SSE = 10.0`
- Candidate B (sparse): `w = [6, 0]`, `SSE = 9.5`

Which candidate has the lower Lasso loss, and what does this illustrate?

- [ ] **A.** Candidate B wins (`15.5` vs `16.0`), showing that when `∑ |wᵢ|` is equal (`6`), Lasso favors the sparser vector if it fits slightly better—unlike Ridge, which would penalize `6² = 36` far more heavily than `3² + 3² = 18`.
- [ ] **B.** Candidate A wins (`16.0` vs `15.5`) because Lasso penalizes `0` coefficients twice.
- [ ] **C.** Both tie at `16.0`.
- [ ] **D.** Candidate A wins (`28.0` vs `45.5`).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Candidate A has `10.0 + 1.0 × (3 + 3) = 16.0`, while Candidate B has `9.5 + 1.0 × (6 + 0) = 15.5`. Because L1 treats `[3, 3]` and `[6, 0]` equally in penalty (`6`), it prefers sparse `[6, 0]` with lower SSE.
- **Option B (Incorrect):** Zero weights incur `0` penalty (`|0| = 0`), and `15.5 < 16.0`.
- **Option C (Incorrect):** Candidate B has lower `SSE` (`9.5 < 10.0`), breaking the tie.
- **Option D (Incorrect):** `28.0` and `45.5` are Ridge L2 losses (`10 + 18` and `9.5 + 36`), not Lasso L1 losses.

</details>

---

### 106. Question

A test evaluation produces actual target values `y_true = [10, 20, 30, 40]` and Ridge model predictions `y_pred = [12, 18, 32, 38]`.

Using `R² = 1 - SSE / SST`, what is the exact test R² score? (Enter a number rounded to 3 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `0.968`

#### Explanations:
Step-by-step calculation:
1. Residuals `y_true - y_pred = [-2, 2, -2, 2]`.
2. `SSE = (-2)² + 2² + (-2)² + 2² = 4 + 4 + 4 + 4 = 16`.
3. Mean of `y_true` = `(10 + 20 + 30 + 40) / 4 = 25`.
4. Deviations from mean = `[-15, -5, 5, 15]`.
5. `SST = (-15)² + (-5)² + 5² + 15² = 225 + 25 + 25 + 225 = 500`.
6. `R² = 1 - 16 / 500 = 1 - 0.032 = 0.968`.

</details>

---

### 107. Question

Suppose an over-regularized model predicts `y_pred = [5, 4, 3]` on actual values `y_true = [2, 4, 6]`.

What is the exact R² score (`1 - SSE / SST`) for these predictions? (Enter a number rounded to 2 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `-1.25`

#### Explanations:
Step-by-step calculation:
1. Residuals `y_true - y_pred = [-3, 0, 3]`, so `SSE = (-3)² + 0² + 3² = 9 + 0 + 9 = 18`.
2. Mean of `y_true` = `(2 + 4 + 6) / 3 = 4`.
3. Deviations from mean = `[-2, 0, 2]`, so `SST = (-2)² + 0² + 2² = 4 + 0 + 4 = 8`.
4. `R² = 1 - 18 / 8 = 1 - 2.25 = -1.25`.

</details>

---

### 108. Question

Compare four models evaluated on the same train/test split of a dataset with 30 predictors:

```rust
Model               | Train R² | Test R² | Train RMSE | Test RMSE
M1 (OLS)            | 0.992    | 0.785   | 1.10       | 5.80
M2 (Ridge a=1.0)    | 0.965    | 0.902   | 2.30       | 3.92
M3 (Lasso a=1.0)    | 0.948    | 0.931   | 2.81       | 3.29
M4 (Lasso a=50.0)   | 0.610    | 0.595   | 7.72       | 7.88
```

Which statements accurately interpret this table?

- [ ] **A.** `M1` has the largest overfitting gap (`Train R² - Test R² = 0.207`, `Test RMSE - Train RMSE = 4.70`).
- [ ] **B.** `M3` achieves the strongest test generalization (`Test R² = 0.931`, `Test RMSE = 3.29`) with a tiny train-test R² gap (`0.017`).
- [ ] **C.** `M4` has the smallest R² gap (`0.015`), yet performs poorly on both train and test (`R² ≈ 0.60`), proving severe underfitting (high bias) rather than good modeling.
- [ ] **D.** `M1` should be deployed because it has the lowest Train RMSE (`1.10`).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `0.992 - 0.785 = 0.207` and `5.80 - 1.10 = 4.70` are by far the largest gaps across all four models.
- **Option B (Correct):** `M3` attains the highest Test R² (`0.931`) and lowest Test RMSE (`3.29`) with minimal gap (`0.948 - 0.931 = 0.017`).
- **Option C (Correct):** `M4` has a tiny gap (`0.610 - 0.595 = 0.015`) simply because it underfits both splits badly.
- **Option D (Incorrect):** Deploying based on lowest Train RMSE ignores catastrophic test degradation (`5.80` vs `3.29`).

</details>

---

### 109. Question

An ML engineer runs `GridSearchCV` on an `ElasticNet` pipeline with:
- `alphas = [0.001, 0.01, 0.1, 1.0, 10.0]` (`5` values)
- `l1_ratios = [0.2, 0.5, 0.8]` (`3` values)
- `cv = 5` folds
- `refit = True` (default)

How many total `ElasticNet` model fits are executed altogether (including both cross-validation fold fits and the final refit on the full training set)?

- [ ] **A.** `76`
- [ ] **B.** `75`
- [ ] **C.** `15`
- [ ] **D.** `25`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** There are `5 × 3 = 15` hyperparameter combinations. Across `5` CV folds, `15 × 5 = 75` fold models are fitted. With `refit=True`, `GridSearchCV` performs `+1` final fit of the winning configuration on the full `X_train`, giving `75 + 1 = 76` total fits.
- **Option B (Incorrect):** `75` counts only the CV fold fits and omits the final `refit=True` fit.
- **Option C (Incorrect):** `15` is the number of hyperparameter combinations, not fits across 5 folds.
- **Option D (Incorrect):** `25` omits the `l1_ratio` grid dimension and refit.

</details>

---

### 110. Question

Compare `RidgeCV` and `LassoCV` when tuning across `8` candidate `alpha` values using `5`-fold cross-validation (`cv=5`):
- `RidgeCV(alphas=[0.01, 0.1, 0.5, 1, 5, 10, 50, 100], cv=5)`
- `LassoCV(alphas=[0.01, 0.1, 0.5, 1, 5, 10, 50, 100], cv=5)`

How many candidate `(alpha, fold)` cross-validation evaluations are performed by each estimator (excluding the final refit)?

- [ ] **A.** `40` evaluations (`8 alphas × 5 folds`)
- [ ] **B.** `13` evaluations (`8 + 5`)
- [ ] **C.** `64` evaluations (`8 × 8`)
- [ ] **D.** `8` evaluations (`8 alphas`, 1 fold each)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Evaluating `8` candidate alphas across `5` folds requires `8 × 5 = 40` fold fits before the final refit on the full training set.
- **Option B (Incorrect):** Grid size times fold count multiplies (`8 × 5`), rather than adding (`8 + 5`).
- **Option C (Incorrect):** `64` squares the alpha count instead of multiplying by `5` folds.
- **Option D (Incorrect):** `8` would only test 1 split per alpha, not 5-fold CV.

</details>

---

### 111. Question

Starting with the `m = 4` predictors in `housing_multicollinear.csv` (`sqft`, `num_rooms`, `age_years`, `distance_center_km`), an engineer applies `PolynomialFeatures(degree=3, include_bias=False)` before fitting `RidgeCV`.

How many total engineered features are output by `PolynomialFeatures(degree=3, include_bias=False)`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `34`

#### Explanations:
Step-by-step calculation:
1. Degree 1 (original features): `4`
2. Degree 2 (`xᵢ²` and `xᵢxⱼ`): `4` squares + `C(4, 2) = 6` pairs = `10`
3. Degree 3 (`xᵢ³`, `xᵢ²xⱼ`, `xᵢxⱼxₖ`):
   - `4` cubes (`xᵢ³`)
   - `4 × 3 = 12` mixed squares (`xᵢ²xⱼ`)
   - `C(4, 3) = 4` three-way products (`xᵢxⱼxₖ`)
   - Subtotal degree 3 = `4 + 12 + 4 = 20`
4. Total features = `4 + 10 + 20 = 34` (also computed directly as `C(4 + 3, 3) - 1 = 35 - 1 = 34`).

</details>

---

### 112. Question

Examine the exact MAE values reported in `18. Regularization_Pre-Read.md` on `housing_extended.csv`:
- Plain `LinearRegression`: Train MAE = `3.41`, Test MAE = `6.32`
- `Ridge(alpha=1.0)`: Train MAE = `3.48`, Test MAE = `5.75`
- `Lasso(alpha=1.0)`: Test MAE = `4.56`
- `ElasticNet(alpha=1.0, l1_ratio=0.5)`: Test MAE = `4.66`

Which quantitative comparisons are accurate?

- [ ] **A.** Plain `LinearRegression` has a train-test MAE gap of `2.91` (`6.32 - 3.41`), while `Ridge(alpha=1.0)` shrinks that gap to `2.27` (`5.75 - 3.48`).
- [ ] **B.** `Ridge(alpha=1.0)` sacrifices only `0.07` in Train MAE (`3.41 -> 3.48`) while improving Test MAE by `0.57` (`6.32 -> 5.75`).
- [ ] **C.** `Lasso(alpha=1.0)` improves Test MAE by `1.76` (`6.32 - 4.56`, ~`27.8%` reduction) relative to plain `LinearRegression`.
- [ ] **D.** `ElasticNet(alpha=1.0, l1_ratio=0.5)` has higher Test MAE than `Ridge(alpha=1.0)`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `6.32 - 3.41 = 2.91`, and `5.75 - 3.48 = 2.27`.
- **Option B (Correct):** `3.48 - 3.41 = +0.07` slight training tradeoff for `6.32 - 5.75 = -0.57` test error reduction.
- **Option C (Correct):** `6.32 - 4.56 = 1.76`, and `1.76 / 6.32 ≈ 27.85%` error reduction.
- **Option D (Incorrect):** `ElasticNet` Test MAE (`4.66`) is *lower* (better) than `Ridge` (`5.75`).

</details>

---

### 113. Question

In `18. Regularization_Pre-Read.md`, increasing Ridge `alpha` from `0.01` to `100` reduced the L2 norm of coefficients from `10.47` down to `1.38`.

By approximately what percentage did the L2 norm shrink from `alpha = 0.01` to `alpha = 100`?

- [ ] **A.** `86.8%`
- [ ] **B.** `13.2%`
- [ ] **C.** `75.0%`
- [ ] **D.** `90.9%`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Percentage reduction = `(10.47 - 1.38) / 10.47 × 100% = 9.09 / 10.47 × 100% ≈ 86.82%`.
- **Option B (Incorrect):** `13.2%` (`1.38 / 10.47`) is the *remaining* percentage of the norm, not the reduction.
- **Option C (Incorrect):** `75.0%` underestimates the shrinkage.
- **Option D (Incorrect):** `9.09` is the absolute difference, not `90.9%`.

</details>

---

### 114. Question

In `18. Regularization_Pre-Read.md`, `housing_extended.csv` starts with `17` predictor features. At `Lasso(alpha=5)`, only `5 / 17` coefficients remain nonzero.

What percentage of the `17` features were eliminated (zeroed out) by `Lasso(alpha=5)`?

- [ ] **A.** `70.6%`
- [ ] **B.** `29.4%`
- [ ] **C.** `50.0%`
- [ ] **D.** `82.4%`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Eliminated features = `17 - 5 = 12`. Percentage eliminated = `(12 / 17) × 100% = 70.59% ≈ 70.6%`.
- **Option B (Incorrect):** `29.4%` (`5 / 17`) is the percentage of retained active features.
- **Option C (Incorrect):** `50.0%` would correspond to `8.5 / 17` eliminated.
- **Option D (Incorrect):** `82.4%` (`14 / 17`) corresponds to leaving `3` active features (near `alpha=10`'s `4 / 17` = `76.5%` eliminated).

</details>

---

### 115. Question

Suppose a regression model is trained on unstandardized features `sqft` (standard deviation `σ = 500`) and `num_rooms` (standard deviation `σ = 2`), yielding raw weights `w_sqft = 0.05` and `w_rooms = 2.0`.

If both features are standardized (`z = (x - μ) / σ`) so we compare their standardized coefficient magnitudes `|w_std| = |w_raw × σ|`, which feature actually has the larger effect per 1-standard-deviation change, and by what factor?

- [ ] **A.** `sqft` has a standardized magnitude of `25.0` vs `4.0` for `num_rooms` — `6.25x` larger.
- [ ] **B.** `num_rooms` has a standardized magnitude of `2.0` vs `0.05` for `sqft` — `40x` larger.
- [ ] **C.** Both have identical standardized magnitude (`1.0`).
- [ ] **D.** `num_rooms` has a standardized magnitude of `1000` vs `4.0` for `sqft`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** A `1-σ` increase in `sqft` (`+500`) changes price by `0.05 × 500 = 25.0`, whereas a `1-σ` increase in `num_rooms` (`+2`) changes price by `2.0 × 2 = 4.0`; `25.0 / 4.0 = 6.25`. This shows why comparing raw unstandardized weights misleads!
- **Option B (Incorrect):** `2.0` vs `0.05` compares raw unstandardized coefficients in incompatible units.
- **Option C (Incorrect):** `25.0 ≠ 4.0`.
- **Option D (Incorrect):** `1000` mistakenly multiplies `w_rooms` by `sqft`'s standard deviation.

</details>

---

### 116. Question

In `regularisation.ipynb`, look at the `distance_center_km` coefficient ranges across all 10 random seeds (`1..10`):
- Cell 16 (`LinearRegression`): minimum `-0.057` (`seed=1`), maximum `+1.039` (`seed=5`)
- Cell 24 (`Ridge(alpha=100)`): minimum `-0.009` (`seed=8`), maximum `+0.029` (`seed=3`)

By approximately what factor did `Ridge(alpha=100)` compress the range (`max - min`) of `distance_center_km` across those 10 subsamples?

- [ ] **A.** About `28.8x` (`1.096` compressed down to `0.038`)
- [ ] **B.** About `2.0x` (`1.096` compressed down to `0.548`)
- [ ] **C.** About `100x` (`1.096` compressed down to `0.01096`)
- [ ] **D.** About `0.5x` (Ridge doubled the range)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** OLS range = `1.039 - (-0.057) = 1.096`. Ridge range = `0.029 - (-0.009) = 0.038`. Compression factor = `1.096 / 0.038 ≈ 28.84x`.
- **Option B (Incorrect):** `0.548` is not the Ridge spread (`0.038`).
- **Option C (Incorrect):** Although `alpha = 100`, the actual shrinkage factor on this feature's subsample spread is `28.8x`, not literally `100x`.
- **Option D (Incorrect):** Ridge compressed the spread dramatically rather than doubling it.

</details>

---

### 117. Question

An analyst loads `housing_extended.csv` (`60` rows, `17` predictors + `1` target `PriceLakhs`), splits with `test_size=0.25`, and fits a `Pipeline([StandardScaler(), Ridge(alpha=1.0)])`.

How many total learned regression parameters (feature coefficients plus the intercept) does the fitted `Ridge` model contain? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `18`

#### Explanations:
Step-by-step calculation:
1. `X` has `17` predictor features (`StandardScaler` preserves all `17` columns).
2. `Ridge` learns `1` coefficient (`wᵢ`) per predictor = `17` coefficients in `.coef_`.
3. `Ridge` (with default `fit_intercept=True`) also learns `1` intercept term (`.intercept_`).
4. Total learned regression parameters = `17 + 1 = 18`. (The `test_size=0.25` split affects row counts—45 train, 15 test—not the number of model weights.)

</details>

---

### 118. Question

Given 4 held-out test observations with `y_true = [40, 65, 78, 105]` and model predictions `y_pred = [42, 61, 80, 101]`,

What are the exact `MAE`, `MSE`, and `RMSE` (rounded to 3 decimal places)?

- [ ] **A.** `MAE = 3.0`, `MSE = 10.0`, `RMSE = 3.162`
- [ ] **B.** `MAE = 10.0`, `MSE = 3.0`, `RMSE = 1.732`
- [ ] **C.** `MAE = 3.0`, `MSE = 40.0`, `RMSE = 6.325`
- [ ] **D.** `MAE = 1.0`, `MSE = 10.0`, `RMSE = 3.162`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Errors `y_true - y_pred = [-2, 4, -2, 4]`. `MAE = (2 + 4 + 2 + 4) / 4 = 12 / 4 = 3.0`. `MSE = (4 + 16 + 4 + 16) / 4 = 40 / 4 = 10.0`. `RMSE = √10.0 ≈ 3.162`.
- **Option B (Incorrect):** Swaps `MAE` and `MSE`.
- **Option C (Incorrect):** `40.0` is `SSE` (sum), not `MSE` (mean `40 / 4 = 10.0`).
- **Option D (Incorrect):** `1.0` is the signed mean error `(-2 + 4 - 2 + 4) / 4`, not `MAE` (which takes absolute values).

</details>

---

### 119. Question

For a centered single-feature dataset `x = [-2, 0, 2]` and `y = [-6, 0, 6]` (zero intercept), the closed-form Ridge slope that minimizes `∑ (yᵢ - w·xᵢ)² + α · w²` is `w = (∑ xᵢyᵢ) / (∑ xᵢ² + α)`.

What exact Ridge slope `w` is obtained when `α = 4`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `2`

#### Explanations:
Step-by-step calculation:
1. Compute `∑ xᵢyᵢ = (-2)(-6) + (0)(0) + (2)(6) = 12 + 0 + 12 = 24`.
2. Compute `∑ xᵢ² = (-2)² + 0² + 2² = 4 + 0 + 4 = 8`.
3. Plug into the Ridge formula with `α = 4`: `w = 24 / (8 + 4) = 24 / 12 = 2.0` (`2`).
   (Notice at `α = 0`, OLS gives `24 / 8 = 3.0`, so `α = 4` shrunk `w` from `3` to `2`.)

</details>

---

### 120. Question

Using the same centered 1D Ridge formula `w(α) = 24 / (8 + α)` from the previous question across `α ∈ {0, 4, 8, 16}`,

Which statements accurately characterize `w(α)` as `α` increases?

- [ ] **A.** `w(0) = 3.0`, `w(4) = 2.0`, `w(8) = 1.5`, and `w(16) = 1.0`.
- [ ] **B.** Every increase in `α` shrinks `w(α)` strictly closer to `0`, yet `w(α) > 0` for every finite positive `α` (never hitting exact `0`).
- [ ] **C.** Doubling `α` from `8` to `16` cuts `w` in half (`1.5` -> `0.75`).
- [ ] **D.** At `α = 24`, `w` hits exact `0.0`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** `24/8 = 3.0`, `24/12 = 2.0`, `24/16 = 1.5`, and `24/24 = 1.0`.
- **Option B (Correct):** Since `24 > 0` and `8 + α > 0`, `w(α)` decays monotonically toward `0` asymptotically without ever reaching `0` for finite `α`.
- **Option C (Incorrect):** `24 / (8 + 16) = 1.0`, not `0.75`, because `8` sits in the denominator alongside `α`.
- **Option D (Incorrect):** At `α = 24`, `w = 24 / (8 + 24) = 0.75 ≠ 0`.

</details>

---

### 121. Question

For a single standardized predictor (`x`, `y`), consider the Lasso objective `L(w) = 0.5 · (w - 3)² + α · |w|` at `α = 2.0`. Evaluate `L(w)` at three candidate weights: `w = 0`, `w = 1`, and `w = 2`.

Which candidate gives the lowest Lasso loss `L(w)`?

- [ ] **A.** `w = 1` (`L(1) = 4.0`)
- [ ] **B.** `w = 0` (`L(0) = 4.5`)
- [ ] **C.** `w = 2` (`L(2) = 4.5`)
- [ ] **D.** `w = 3` (`L(3) = 4.0`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Evaluating `0.5·(w - 3)² + 2·|w|`:
  - `w = 0`: `0.5·9 + 0 = 4.5`
  - `w = 1`: `0.5·4 + 2 = 2.0 + 2.0 = 4.0` (minimum!)
  - `w = 2`: `0.5·1 + 4 = 0.5 + 4.0 = 4.5`
  - `w = 3`: `0.5·0 + 6 = 6.0`
  Notice the exact soft-thresholding solution is `3 - α = 3 - 2 = 1`.
- **Option B (Incorrect):** `L(0) = 4.5 > 4.0`.
- **Option C (Incorrect):** `L(2) = 4.5 > 4.0`.
- **Option D (Incorrect):** `L(3) = 0 + 2×3 = 6.0`, not `4.0`.

</details>

---

### 122. Question

Synthesize everything from the four course materials (`Pre-Read`, `Notes`, `video_summary.md`, `regularisation.ipynb`).

Which statements represent true end-to-end lessons across the entire Regularization module?

- [ ] **A.** A high R² score alone does not prove individual coefficients are reliable—multicollinear models can achieve `R² > 0.99` while swinging coefficients wildly across subsamples.
- [ ] **B.** Regularization trades a slight increase in bias (shrinking or removing coefficients) for lower variance and improved stability/generalization.
- [ ] **C.** `Ridge` (L2) retains all features and stabilizes correlated predictors, `Lasso` (L1) performs automatic feature selection by setting weights to exact `0.0`, and `ElasticNet` blends both via `alpha` and `l1_ratio`.
- [ ] **D.** Once `alpha` is set to `1.0`, cross-validation and baseline comparisons are unnecessary because `alpha = 1.0` is universally optimal.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Directly demonstrated in `housing_multicollinear.csv` (`Test R² = 0.9979`, `distance_center_km` positive `+0.529` and swinging `-0.057` to `+1.039`).
- **Option B (Correct):** Core bias-variance mechanism of L1/L2/ElasticNet penalties.
- **Option C (Correct):** Accurately summarizes the roles of Ridge, Lasso, and ElasticNet.
- **Option D (Incorrect):** Optimal `alpha` depends strongly on dataset noise, feature scaling, and sample size, so tuning via CV and comparing against an unregularized baseline are always required.

</details>

---

### 123. Question

Inspect this complete 5-model benchmark table from a standardized housing experiment (`20` predictors, `5-fold CV`):

```rust
Model                         | Train R² | CV R² | Test R² | L2 Norm | Nonzero
Plain LinearRegression        | 0.991    | 0.812 | 0.805   | 14.20   | 20 / 20
Ridge(alpha=0.1)              | 0.988    | 0.845 | 0.840   | 10.15   | 20 / 20
Ridge(alpha=100.0)            | 0.935    | 0.922 | 0.920   | 2.85    | 20 / 20
Lasso(alpha=1.0)              | 0.946    | 0.938 | 0.936   | 3.10    | 7 / 20
ElasticNet(alpha=1.0, l1=0.5) | 0.949    | 0.935 | 0.933   | 2.98    | 11 / 20
```

Based on this benchmark table, which conclusion is best supported?

- [ ] **A.** `Lasso(alpha=1.0)` achieves the highest CV R² (`0.938`) and Test R² (`0.936`) while pruning `13` of the `20` features, suggesting several predictors were noisy or redundant; `ElasticNet` is a close second keeping `11 / 20`.
- [ ] **B.** `Plain LinearRegression` is the best model because its Train R² (`0.991`) and L2 norm (`14.20`) are highest.
- [ ] **C.** `Ridge(alpha=100.0)` eliminated `13` features just like `Lasso(alpha=1.0)`.
- [ ] **D.** `Ridge(alpha=0.1)` over-regularized the model more heavily than `Ridge(alpha=100.0)`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Model selection relies on CV/Test R² rather than Train R²; `Lasso(alpha=1.0)` wins CV (`0.938`) and Test (`0.936`) with only `7` active predictors.
- **Option B (Incorrect):** High Train R² (`0.991`) paired with poor Test R² (`0.805`) is overfitting, and a huge L2 norm (`14.20`) reflects inflated weights.
- **Option C (Incorrect):** `Ridge(alpha=100.0)` kept `20 / 20` nonzero features.
- **Option D (Incorrect):** `alpha = 0.1` applies far weaker regularization (`L2 norm = 10.15`) than `alpha = 100.0` (`L2 norm = 2.85`).

</details>

---

### 124. Question

An engineer builds a model on `housing_multicollinear.csv` (`48` training rows, `4` original features) using `PolynomialFeatures(degree=2, include_bias=False)` followed by plain `LinearRegression()`, and observes Test R² collapses from `0.998` down to `0.420`.

Which explanations and remedies are sound?

- [ ] **A.** Degree-2 expansion turns `4` already-collinear predictors into `14` severely collinear predictors across only `48` training rows, letting plain OLS exploit noise and explode weights.
- [ ] **B.** Wrapping `PolynomialFeatures(degree=2, include_bias=False)`, `StandardScaler()`, and `RidgeCV(alphas=[0.1, 1, 10, 100, 1000], cv=5)` in a `Pipeline` controls coefficient explosion without test-set leakage.
- [ ] **C.** Trying `LassoCV` inside the scaled pipeline can automatically zero out redundant squared/interaction terms while keeping the most useful terms.
- [ ] **D.** Increasing `degree` from `2` to `6` in plain `LinearRegression()` will reduce variance and fix the test collapse.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Expanding `4` collinear features to `14` on `48` rows amplifies both multicollinearity and variance.
- **Option B (Correct):** Scaling + `RidgeCV` inside a `Pipeline` constrains the `14` polynomial weights safely inside CV folds without leakage.
- **Option C (Correct):** `LassoCV` can discard unneeded polynomial interaction terms automatically.
- **Option D (Incorrect):** Degree `6` on `4` features creates `C(4+6, 6) - 1 = 209` features (`m > n` for `48` rows!), making OLS overfitting catastrophic.

</details>

---

### 125. Question

An ElasticNet model minimizes `L = MSE + α · [ l1_ratio · ∑ |wᵢ| + (1 - l1_ratio) · ∑ wᵢ² ]`. On a test evaluation with `MSE = 15.0`, `α = 4.0`, `l1_ratio = 0.25`, and weight vector `w = [2, -1, 1]`,

What is the exact total ElasticNet loss `L`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `37`

#### Explanations:
Step-by-step calculation:
1. Compute `∑ |wᵢ| = |2| + |-1| + |1| = 2 + 1 + 1 = 4`.
2. Compute `∑ wᵢ² = 2² + (-1)² + 1² = 4 + 1 + 1 = 6`.
3. Compute the bracketed blend: `0.25 × 4 + (1 - 0.25) × 6 = 1.0 + 0.75 × 6 = 1.0 + 4.5 = 5.5`.
4. Multiply by `α = 4.0`: `4.0 × 5.5 = 22.0`.
5. Add `MSE = 15.0`: `L = 15.0 + 22.0 = 37.0` (`37`).

</details>
