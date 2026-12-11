### 1. Question

A product analyst is preparing a review of a linear-regression housing model.

Which statements are correct?

### Options

- [x] **Multicollinearity can coexist with high held-out performance.** _(Correct Answer)_
- [ ] MAE and MSE are always easier to interpret than `R²`.
- [x] **Correlated features can get arbitrary-looking coefficients.** _(Correct Answer)_
- [ ] High `R²` guarantees true causal coefficient effects.

### Answer Explanation

- **A (Correct):** Correct — multicollinearity affects parameter stability and individual feature interpretation, not necessarily the overall predictive accuracy on a held-out test set. A model can achieve a strong R² while having collinear features.
- **B:** Wrong — raw MAE and MSE are scale-dependent and depend on the target variable's units, whereas R² provides a standardized, scale-independent measure of variance explained.
- **C (Correct):** Correct — when features are highly correlated, linear regression can arbitrarily split weight among them, making the coefficients unstable and arbitrary.
- **D:** Wrong — high correlation or predictive accuracy (R²) does not establish causality; observational regression coefficients cannot be interpreted as true causal effects without rigorous causal inference conditions.

---

### 2. Question

A senior data analyst is debugging why one penalty can remove a feature while the other usually retains correlated features.

Which observations are correct?

### Options

- [ ] L1 adds the sum of squared weight values to the loss.
- [x] **L1 can drive some coefficients exactly to zero.** _(Correct Answer)_
- [ ] L2 usually drives all coefficients exactly to zero.
- [x] **L2 shrinks coefficient magnitudes toward zero.** _(Correct Answer)_

### Answer Explanation

- **A:** Wrong — L1 regularization (Lasso) adds the sum of absolute weights (∑ |wᵢ|) to the loss function, not squared weights (which is used by L2).
- **B (Correct):** Correct — Lasso's L1 penalty can shrink coefficients to exactly zero when the penalty parameter α is sufficiently large, effectively performing automated feature selection.
- **C:** Wrong — Ridge regression (L2 penalty) pushes coefficients asymptotically toward zero to prevent overfitting, but it rarely drives them exactly to zero.
- **D (Correct):** Correct — Ridge's L2 penalty shrinks the magnitude of all coefficients toward zero while retaining correlated features.

---

### 3. Question

An ML lead is building a regularization experiment for a housing model. The dataset has several highly correlated features, and both predictive performance and coefficient stability matter.

Which choices are justified?

### Options

- [x] **Compute a numeric-only correlation matrix.** _(Correct Answer)_
- [ ] Conclude negative `R²` is mathematically impossible.
- [x] **Compare held-out `R²` across alpha candidates.** _(Correct Answer)_
- [x] **Refit on different samples to inspect coefficient swings.** _(Correct Answer)_
- [ ] Choose Lasso solely because it always beats Ridge.

### Answer Explanation

- **A (Correct):** Correct — correlation analysis helps identify pairs of variables that move together, highlighting potential multicollinearity among continuous numeric features.
- **B:** Wrong — R² can be negative on held-out or test data when the residual sum of squares exceeds the total sum of squares (SSE / SST > 1), indicating performance worse than predicting the baseline mean.
- **C (Correct):** Correct — hyperparameter tuning involves comparing validation or held-out R² across candidate values of α to select the best trade-off between bias and variance.
- **D (Correct):** Correct — refitting on different subsamples directly reveals coefficient variance and instability caused by multicollinear predictors.
- **E:** Wrong — neither model is universally superior; Ridge often performs better when there are many correlated features with small effects, while Lasso excels when only a sparse subset of features is truly predictive.

---

### 4. Question

A data scientist is reviewing a housing dataset where `square_feet` and `num_rooms` rise together almost perfectly. A teammate says the individual coefficients can still be trusted because the model’s predictions are accurate.

What is the stronger concern?

### Options

- [ ] Overfitting is definitely present and severe throughout the data.
- [x] **Multicollinearity can make coefficient explanations unstable.** _(Correct Answer)_
- [ ] The target variable must be removed before fitting.
- [ ] Predictive accuracy proves all coefficients are reliable.

### Answer Explanation

- **A:** Wrong — high correlation between predictors indicates collinearity, but correlation alone does not prove that the model is severely overfitting the dataset.
- **B (Correct):** Correct — when predictor variables rise together almost perfectly, the model cannot reliably separate their individual contributions, resulting in high variance and unstable coefficient estimates.
- **C:** Wrong — the target variable is the outcome being modeled and is necessary for fitting the regression model.
- **D:** Wrong — high predictive accuracy on the overall outcome does not guarantee that individual feature coefficients are stable, reliable, or causally meaningful.

---

### 5. Question

For three observations, the actual values are 1, 2, and 3, while predictions are 2, 3, and 4. The target mean is 2.

Using the error form of R², what is the score?

### Options

- [ ] `1.0`
- [ ] `0.5`
- [x] **`-0.5`** _(Correct Answer)_
- [ ] `-2.5`

### Answer Explanation

- **A:** Wrong — a score of 1.0 represents a perfect fit (SSE = 0), but each prediction is off by 1.
- **B:** Wrong — it has the right magnitude but the wrong sign. The prediction errors are larger than the total variance around the mean, driving R² into negative values.
- **C (Correct):** Correct — SSE = (1 - 2)² + (2 - 3)² + (3 - 4)² = 1 + 1 + 1 = 3. SST = (1 - 2)² + (2 - 2)² + (3 - 2)² = 1 + 0 + 1 = 2. R² = 1 - (SSE / SST) = 1 - (3 / 2) = -0.5.
- **D:** Wrong — it overstates the residual shortfall compared to the actual computed sums.

---

### 6. Question

A DevOps scientist is preparing recommendations after an experiment where plain linear regression had training R² near 0.999 and test R² near 0.997, but coefficients changed materially across repeated samples.

Which recommendations are correct?

### Options

- [ ] The close train-test scores alone prove that coefficients are stable.
- [x] **Regularization can trade a small increase in training error for better generalization.** _(Correct Answer)_
- [x] **Ridge is a reasonable option when the goal is stability without discarding features.** _(Correct Answer)_
- [x] **A reliable `alpha` comparison can be strengthened by using multiple validation splits.** _(Correct Answer)_
- [ ] The changing coefficients necessarily prove that a feature has no relationship with the target.

### Answer Explanation

- **A:** Wrong — high and consistent train-test predictive scores do not guarantee coefficient stability; multicollinearity can cause coefficients to fluctuate wildly across different samples even with excellent predictive accuracy.
- **B (Correct):** Correct — regularization adds a penalty on coefficient size to the loss function, accepting a slight increase in training bias/error in exchange for reduced variance and more stable generalization.
- **C (Correct):** Correct — Ridge regression (L2 regularization) shrinks coefficient values toward zero to improve stability and curb variance, but unlike Lasso, it retains all features without driving weights to absolute zero.
- **D (Correct):** Correct — assessing regularization strength (α) across multiple validation splits or through k-fold cross-validation provides a significantly more reliable estimate of generalization than a single split.
- **E:** Wrong — fluctuating or unstable coefficients often stem from correlation between predictors (collinearity) rather than a lack of true relationship with the outcome variable.

---

### 7. Question

A junior analyst uses a working threshold of about 0.7 absolute correlation and finds that two housing features have an absolute correlation around 0.96.

Under the stated working threshold, what should this pattern signal?

### Options

- [ ] The two feature columns are entirely unrelated.
- [ ] The signed correlation between them is negative.
- [ ] The highly correlated feature pair should become the target.
- [x] **The strongly related pair deserves more attention.** _(Correct Answer)_

### Answer Explanation

- **A:** Wrong — an absolute correlation value of 0.96 indicates an extremely strong linear relationship, not an absence of correlation.
- **B:** Wrong — absolute correlation (|r|) measures magnitude only; it does not indicate whether the underlying signed correlation is positive or negative.
- **C:** Wrong — high correlation between predictor variables indicates collinearity among inputs; it does not turn those features into the target variable.
- **D (Correct):** Correct — when the absolute correlation exceeds the established ~0.7 threshold, it signals strong collinearity between features that warrants closer inspection, potential feature selection, or regularization.

---

### 8. Question

A business analyst sees a housing model’s MSE of 1,099 but does not know the target’s scale.

Why is R² often easier to use for comparing these housing models?

### Options

- [x] **It is a scale-independent variance proportion.** _(Correct Answer)_
- [ ] It converts each error into money.
- [ ] It removes held-out evaluation needs.
- [ ] It always lies between `0` and `1`.

### Answer Explanation

- **A (Correct):** Correct — R² measures the proportion of target variance explained by the model. Because it is normalized and unitless (scale-independent), it allows direct comparison without needing to know the target variable's scale or units.
- **B:** Wrong — R² is a unitless ratio, not a conversion of error into monetary values.
- **C:** Wrong — evaluating models on held-out or validation data remains essential to assess generalization and check for overfitting.
- **D:** Wrong — R² is not bounded strictly between 0 and 1; on held-out or test data, it can be negative if the model performs worse than predicting the simple mean.

---

### 9. Question

An ML engineer must stabilize coefficients in a housing model with severe multicollinearity, while keeping every feature available for interpretation rather than removing features outright.

Which estimator and behavior best match the goal?

### Options

- [ ] Lasso, because it adds an L1 penalty and selects features.
- [x] **Ridge, because it applies an L2 penalty and usually keeps features.** _(Correct Answer)_
- [ ] Plain linear regression, because it has no extra penalty term.
- [ ] A much larger `alpha`, because it guarantees exact zero coefficients.

### Answer Explanation

- **A:** Wrong — while Lasso (L1 penalty) is effective for feature selection, it drives some coefficients to exactly zero, which directly conflicts with the goal of keeping every feature available for interpretation.
- **B (Correct):** Correct — Ridge regression applies an L2 penalty that shrinks coefficient magnitudes toward zero to curb instability caused by multicollinearity while typically retaining all features in the model.
- **C:** Wrong — plain linear regression (OLS) contains no regularization penalty and remains the unstable baseline susceptible to high variance when predictors are collinear.
- **D:** Wrong — stronger shrinkage (a larger α) in Ridge regression asymptotically pushes coefficients closer to zero, but it does not drive them to exact zero.

---

### 10. Question

A backend engineer tunes Lasso and observes that `alpha` is extremely large, all coefficients have become tiny, and held-out R² has fallen.

What is the most likely outcome?

### Options

- [ ] The model has learned a better feature ranking.
- [ ] The model has eliminated all multicollinearity.
- [x] **The model is underfitting because shrinkage is too strong.** _(Correct Answer)_
- [ ] The model is overfitting despite very small coefficients.

### Answer Explanation

- **A:** Wrong — over-shrinkage does not imply that the model has learned a better feature ranking.
- **B:** Wrong — regularization penalizes coefficient sizes, but it does not alter or eliminate the underlying correlation between features in the dataset.
- **C (Correct):** Correct — a very large α imposes excessive penalty on the weights, shrinking them so close to zero that the model loses the capacity to capture true patterns, resulting in severe underfitting and a drop in R².
- **D:** Wrong — overfitting typically involves overly complex models with inflated variance; shrinking coefficients heavily reduces model complexity and leads to underfitting (high bias), not overfitting.
