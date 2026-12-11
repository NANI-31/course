# Linear Regression — Comprehensive Mock Test (125 Questions)

> **Topic:** Module 2 — Classical ML | Session 9.1: Linear Regression  
> **Coverage:** Conceptual Foundations, Gradient Descent, Scikit-Learn Implementation, Evaluation Metrics (MAE, MSE, RMSE, R²), Residual Analysis, Overfitting vs. Underfitting, and Quantitative Calculations

---

### 1. Question

In the course curriculum, how does Linear Regression represent a conceptual shift from the previous Data Preparation session?

- [ ] **A.** It replaces Pandas DataFrames with raw Python lists so scikit-learn can run faster.
- [ ] **B.** It shifts from preparing clean, numeric feature matrices to training a model that learns patterns from data and generates predictions.
- [ ] **C.** It eliminates the need for train-test splitting because linear equations cannot overfit.
- [ ] **D.** It automatically imputes missing values and one-hot encodes text categories inside `LinearRegression.fit()`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Scikit-learn accepts both Pandas DataFrames and NumPy arrays; it does not require converting data back to raw Python lists.
- **Option B (Correct):** As shown in the Pre-Read mental map, Session 9.1 marks the shift from preparing clean numerical data (Session 8.2: `SimpleImputer`, `OneHotEncoder`, `ColumnTransformer`) to training and evaluating a model via `fit()` and `predict()`.
- **Option C (Incorrect):** Train-test splitting remains essential to detect overfitting (for example, when using high-degree polynomial features with `LinearRegression`) and evaluate generalization.
- **Option D (Incorrect):** `LinearRegression.fit()` expects clean, fully numeric inputs with no missing values or raw text categories; preprocessing must happen beforehand.

</details>

---

### 2. Question

Which real-world analogy is used in the Pre-Read to explain the difference between `fit()` and `predict()`?

- [ ] **A.** A tailor charging a base stitching fee plus a per-inch fabric rate
- [ ] **B.** An umpire reviewing calls across a cricket season
- [ ] **C.** A chaiwala learning a cup-size pricing rule from past pairs and applying it to a new cup size
- [ ] **D.** A student memorizing exact homework wording instead of underlying concepts

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** The tailor analogy illustrates coefficients (rate per inch) and the intercept (base stitching charge), not the `fit()` vs. `predict()` workflow.
- **Option B (Incorrect):** The umpire review analogy illustrates residual analysis (random scatter vs. systematic bias).
- **Option C (Correct):** The chaiwala learning a pricing rule ("roughly ₹5 more per 50ml") from observed `(size, price)` pairs corresponds to `fit()`, and pricing an unseen cup size corresponds to `predict()`.
- **Option D (Incorrect):** The student memorizing homework wording illustrates overfitting vs. underfitting.

</details>

---

### 3. Question

In the simple linear regression equation `y = mx + c`, which statements accurately describe the four symbols? (Select all that apply)

- [ ] **A.** `x` represents the independent input feature provided to the model.
- [ ] **B.** `y` represents the continuous target/output variable being predicted.
- [ ] **C.** `m` represents the intercept, shifting the entire line up or down along the y-axis.
- [ ] **D.** `c` represents the baseline value of `y` when `x = 0`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** `x` is the independent variable (feature/input), such as house area in square feet.
- **Option B (Correct):** `y` (or `ŷ` for predicted output) is the dependent continuous target variable, such as house price.
- **Option C (Incorrect):** `m` is the slope (coefficient) controlling the steepness and rate of change of `y` per unit change in `x`, whereas `c` shifts the line up or down.
- **Option D (Correct):** `c` is the intercept (constant term), equal to `y` when `x = 0`.

</details>

---

### 4. Question

Why is Linear Regression classified as a supervised learning algorithm?

- [ ] **A.** It requires labeled training examples containing both input features (`X`) and known target outputs (`y`) to learn parameters.
- [ ] **B.** It clusters unlabeled houses into groups based solely on square footage.
- [ ] **C.** It requires a human to manually hardcode the slope `m` and intercept `c` before running `fit()`.
- [ ] **D.** It predicts discrete class labels such as "expensive" or "cheap" using probability thresholds.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Supervised learning learns a mapping from input features `X` to known target labels `y` provided during training.
- **Option B (Incorrect):** Grouping unlabeled data without a target variable is unsupervised learning (clustering), not linear regression.
- **Option C (Incorrect):** The model learns optimal `m` and `c` values automatically from the training data during `fit()`.
- **Option D (Incorrect):** Predicting discrete categories is classification; linear regression predicts continuous numeric values.

</details>

---

### 5. Question

What geometric shape does a fitted linear regression model represent as the number of input features increases?

- [ ] **A.** Always a 2D straight line regardless of the number of features
- [ ] **B.** A straight line for 1 feature, a 2D plane for 2 features, and a hyperplane for higher dimensions
- [ ] **C.** A step function for 1 feature and a parabola for 3 or more features
- [ ] **D.** A decision tree boundary perpendicular to each feature axis

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** A straight line only describes simple linear regression with a single input feature (`y = mx + c`).
- **Option B (Correct):** With one feature, `y = mx + c` is a line; with multiple features (`y = m₁x₁ + m₂x₂ + ... + c`), it generalizes to a plane and, in higher dimensions, a hyperplane.
- **Option C (Incorrect):** Standard linear regression models linear additive combinations, not step functions or parabolas (unless polynomial features are explicitly engineered).
- **Option D (Incorrect):** Axis-aligned rectangular partitions characterize tree-based models, not linear regression.

</details>

---

### 6. Question

Which statements accurately distinguish correlation from regression in the context of the housing dataset? (Select all that apply)

- [ ] **A.** Correlation measures the strength and direction of the linear association between two variables.
- [ ] **B.** Correlation proves that changing one variable directly causes a change in the other.
- [ ] **C.** Regression fits a mathematical equation (`ŷ = m₁x₁ + ... + c`) to predict the target variable from features.
- [ ] **D.** Checking `df.corr()` before modeling helps identify which features are strongly associated with the target.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C, D**

#### Explanations:
- **Option A (Correct):** Correlation quantifies how strongly two numeric variables move together (positively or negatively).
- **Option B (Incorrect):** Correlation does not imply causation; two variables can move together due to a confounding factor or coincidence.
- **Option C (Correct):** Unlike correlation, regression establishes a directional predictive equation mapping features `X` to target `y`.
- **Option D (Correct):** Computing `df.corr()` is a standard EDA step shown in the notebook to inspect feature-target and feature-feature relationships before training.

</details>

---

### 7. Question

In a scatter plot of observed data and a fitted regression line, what does a "residual" (or error) represent geometrically?

- [ ] **A.** The horizontal distance along the x-axis from the origin to the data point
- [ ] **B.** The perpendicular distance from the y-intercept to the farthest point
- [ ] **C.** The vertical offset between the actual observed point `y` and the predicted point `ŷ` lying on the line
- [ ] **D.** The slope `m` multiplied by the total number of training samples

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Residuals measure error in the target (`y`) direction, not horizontal distance along `x`.
- **Option B (Incorrect):** The y-intercept is a single anchor point at `x = 0`; residuals are defined individually at every sample's `x` value.
- **Option C (Correct):** As described in `Notes.md`, the red observed point `y` and the black predicted point `ŷ` on the line share the same `x`, and the vertical offset between them is the residual/error.
- **Option D (Incorrect):** Slope times sample count has no geometric relation to residuals.

</details>

---

### 8. Question

Why does Ordinary Least Squares (OLS) / gradient descent linear regression minimize squared residuals rather than simply averaging signed residuals `(ŷ - y)`?

- [ ] **A.** Averaging signed residuals always equals infinity when `n > 10`.
- [ ] **B.** Positive and negative residuals cancel each other out when summed directly, hiding large opposing errors.
- [ ] **C.** Signed residuals can only be computed when the intercept `c` equals zero.
- [ ] **D.** Squaring residuals converts the problem from regression into binary classification.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Signed residuals are finite numbers; their average does not diverge to infinity.
- **Option B (Correct):** If one prediction is `+50` too high and another is `-50` too low, their signed sum is `0`, falsely suggesting zero error. Squaring makes every error term non-negative.
- **Option C (Incorrect):** Signed residuals can be computed for any model regardless of whether `c = 0`.
- **Option D (Incorrect):** Squaring residuals keeps the task as continuous regression optimization.

</details>

---

### 9. Question

Which reasons explain why squared error `(1/2)(ŷ - y)²` is preferred over absolute error `|ŷ - y|` for gradient-based optimization in linear regression? (Select all that apply)

- [ ] **A.** Squared error is smoothly differentiable everywhere, including at zero error.
- [ ] **B.** The `1/2` factor cancels out the exponent `2` during differentiation, yielding a clean gradient `(ŷ - y) · x`.
- [ ] **C.** Minimizing squared error aligns with maximum likelihood estimation under normally distributed errors.
- [ ] **D.** Absolute error is always negative when predictions are smaller than actual values.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `|ŷ - y|` has a sharp corner at `0` where the derivative is undefined, whereas `(1/2)(ŷ - y)²` is smooth and differentiable everywhere.
- **Option B (Correct):** Differentiating `(1/2)(mx - y)²` with respect to `m` brings down a `2` that cancels `1/2`, giving `(mx - y) · x`.
- **Option C (Correct):** As noted in `Notes.md` and `video_summary.md`, assuming Gaussian/normally distributed prediction errors makes minimizing squared error equivalent to maximizing likelihood.
- **Option D (Incorrect):** Absolute value `|ŷ - y|` is always non-negative (`≥ 0`), never negative.

</details>

---

### 10. Question

In gradient descent for `L = (1/2n) ∑ (ŷ - y)²`, why does the parameter update rule subtract `learning_rate × gradient` instead of adding it?

- [ ] **A.** Because the gradient is always a negative number in Python
- [ ] **B.** Because the gradient points in the direction of steepest increase in loss, so moving opposite to it minimizes loss
- [ ] **C.** Because subtracting forces the slope `m` to remain smaller than the intercept `c`
- [ ] **D.** Because adding the gradient would make `m` equal to the correlation coefficient

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** The gradient can be positive or negative depending on whether the current parameter overshoots or undershoots the optimal value (for example, in Step 2 of the notebook, the gradient is `+88.2583`).
- **Option B (Correct):** The derivative/gradient indicates the direction in which the loss increases; subtracting a scaled gradient moves `m` downhill toward the minimum loss.
- **Option C (Incorrect):** There is no constraint forcing `m < c`.
- **Option D (Incorrect):** Adding the gradient moves parameters uphill, increasing loss and causing divergence rather than matching a correlation coefficient.

</details>

---

### 11. Question

What is the role of the `learning_rate` hyperparameter in gradient descent?

- [ ] **A.** It specifies the exact number of training rows in `X_train`.
- [ ] **B.** It controls the step size taken in the opposite direction of the gradient during each parameter update.
- [ ] **C.** It acts as the fixed y-intercept `c` when fitting `y = mx + c`.
- [ ] **D.** It determines the fraction of data assigned to the test split.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Sample count is determined by the dataset and split size, not the learning rate.
- **Option B (Correct):** In `m = m - learning_rate * gradient`, the learning rate scales how large each parameter adjustment step is.
- **Option C (Incorrect):** The intercept `c` is a learned model parameter, whereas `learning_rate` is an optimization hyperparameter.
- **Option D (Incorrect):** `test_size` in `train_test_split` controls the test fraction.

</details>

---

### 12. Question

Which statements describe the behavior of extreme learning rate choices in gradient descent? (Select all that apply)

- [ ] **A.** A very small learning rate makes tiny updates, requiring many iterations to converge.
- [ ] **B.** A very small learning rate causes parameter values to diverge to infinity on the first step.
- [ ] **C.** A very large learning rate can overshoot the minimum, causing oscillations or divergence.
- [ ] **D.** The optimal learning rate is automatically solved by `df.corr()` before running the loop.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C**

#### Explanations:
- **Option A (Correct):** Small learning rates produce slow, cautious progress toward the minimum, needing many steps.
- **Option B (Incorrect):** Divergence is caused by an overly large learning rate, not a tiny one.
- **Option C (Correct):** When the step size is too large, `m` jumps past the valley floor, leading to oscillating or exploding values (as demonstrated in Cell 11 of the notebook when `learning_rate` is omitted, equivalent to `lr = 1`).
- **Option D (Incorrect):** `learning_rate` is a tunable hyperparameter chosen through experimentation, not computed by `df.corr()`.

</details>

---

### 13. Question

How does `scikit-learn`'s `LinearRegression` differ in practice from writing a manual gradient descent loop in pure Python?

- [ ] **A.** `LinearRegression` uses a different line equation that excludes the intercept term by default.
- [ ] **B.** `LinearRegression` abstracts away the optimization details inside `fit()`, solving for optimal parameters directly and much faster.
- [ ] **C.** Manual gradient descent always finds a higher R² on test data than `LinearRegression`.
- [ ] **D.** `LinearRegression` can only handle one feature (`x`), whereas manual gradient descent handles multiple features.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `LinearRegression(fit_intercept=True)` includes the intercept (`model.intercept_`) by default.
- **Option B (Correct):** As emphasized in `Notes.md` and `video_summary.md`, `LinearRegression` automates parameter estimation using optimized linear algebra/OLS solvers internally via `fit()`, saving manual iteration while allowing practitioners to focus on data prep and evaluation.
- **Option C (Incorrect):** Both aim to minimize squared error; OLS finds the exact closed-form global minimum on linear problems, which gradient descent only approximates after sufficient convergence.
- **Option D (Incorrect):** `LinearRegression` natively supports both simple (1 feature) and multiple (many features) regression.

</details>

---

### 14. Question

In a multiple linear regression model `price = m₁(sqft) + m₂(bedrooms) + m₃(age_years) + c`, how is a single coefficient such as `m₂` interpreted?

- [ ] **A.** The predicted price when `bedrooms = 0` and all other features are zero
- [ ] **B.** The change in predicted price for a one-unit increase in `bedrooms`, holding `sqft` and `age_years` constant
- [ ] **C.** The Pearson correlation between `bedrooms` and `price`
- [ ] **D.** The total error contributed by the `bedrooms` column across all test rows

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** That describes the intercept `c`, not the feature coefficient `m₂`.
- **Option B (Correct):** Each coefficient measures the expected change in the predicted target for a one-unit increase in that feature while holding all other features constant (ceteris paribus).
- **Option C (Incorrect):** Regression coefficients have units (`lakhs/bedroom`) and account for other predictors in the model, unlike a dimensionless pairwise correlation.
- **Option D (Incorrect):** Coefficients represent feature weights, not accumulated prediction error.

</details>

---

### 15. Question

What does a negative regression coefficient (such as `age_years: -0.3601` in the housing model) indicate?

- [ ] **A.** The model failed to converge and produced an invalid result.
- [ ] **B.** Holding other features constant, higher values of `age_years` are associated with lower predicted house prices.
- [ ] **C.** `age_years` contains negative numbers or missing values in the CSV file.
- [ ] **D.** The predicted house price itself will always be negative.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** A negative coefficient is completely valid and expected here because older houses generally sell for less than newer houses of the same size and bedroom count.
- **Option B (Correct):** The sign of a coefficient shows the direction of the partial relationship between that feature and the target.
- **Option C (Incorrect):** `age_years` ranges from 2 to 22 (all positive) with zero missing values.
- **Option D (Incorrect):** `m₃(age_years)` is only one term added to `m₁(sqft) + m₂(bedrooms) + c`, so the overall predicted price remains positive.

</details>

---

### 16. Question

Which statements are true regarding the intercept `c` (`model.intercept_`) in Linear Regression? (Select all that apply)

- [ ] **A.** Mathematically, it equals the predicted target value when every input feature equals 0.
- [ ] **B.** Even with 10 input features, a standard multiple linear regression model has only 1 intercept.
- [ ] **C.** Its value is always physically meaningful in the real world (for example, the real market price of a 0-sqft house).
- [ ] **D.** Increasing `c` shifts the fitted line or hyperplane upward along the target axis without changing its slope(s).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Setting `x₁ = x₂ = ... = 0` leaves `ŷ = c`.
- **Option B (Correct):** Multiple regression has one coefficient per feature (`m₁, m₂, ..., mₚ`), but only a single scalar intercept `c`.
- **Option C (Incorrect):** As noted in `Pre-Read.md` and `y=mx+c.md`, a 0-sqft house does not exist physically, so `c` often serves purely as a mathematical anchor rather than a literal physical price.
- **Option D (Correct):** Changing `c` translates the line/plane vertically without altering its tilt (`m`).

</details>

---

### 17. Question

Why is comparing raw regression coefficients directly (e.g., `Area: 0.0462` vs. `Bedrooms: 4.1901`) potentially misleading?

- [ ] **A.** Because `Area` is always less important than `Bedrooms` whenever its coefficient is smaller
- [ ] **B.** Because raw coefficients depend on each feature's unit and numerical scale (`sqft` spans thousands while `bedrooms` spans single digits)
- [ ] **C.** Because scikit-learn reverses the order of coefficients inside `model.coef_`
- [ ] **D.** Because `Area` has a smaller correlation with `Price` than `Bedrooms` does

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** A smaller coefficient on a large-scale feature (`0.0462 × 1000 = 46.2`) can contribute far more to the prediction than a larger coefficient on a small-scale feature (`4.1901 × 3 = 12.57`).
- **Option B (Correct):** Raw coefficients measure change per 1 unit of the feature; comparing importance requires accounting for feature scale/spread (or standardizing features).
- **Option C (Incorrect):** `model.coef_` preserves the exact column order of `X`.
- **Option D (Incorrect):** In the notebook, `sqft` actually has the highest correlation with `price_lakhs` (`0.9985` vs. `0.9390` for `bedrooms`).

</details>

---

### 18. Question

In the Pre-Read's evaluation analogy, what do MAE, RMSE, and R² correspond to?

- [ ] **A.** MAE = average marks off; RMSE = average marks off with heavy penalty for big blunders; R² = fraction of total variance mastered
- [ ] **B.** MAE = fraction of variance mastered; RMSE = slope of the line; R² = average marks off
- [ ] **C.** MAE = squared error in squared units; RMSE = unscaled correlation; R² = learning rate
- [ ] **D.** MAE = training time; RMSE = test split percentage; R² = intercept value

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Section C of `Pre-Read.md` compares the three metrics to exam grading lenses: MAE averages absolute errors linearly, RMSE penalizes major blunders quadratically before taking the root, and R² measures the fraction of total target variance explained (`0` = baseline mean, `1` = perfect).
- **Option B (Incorrect):** This swaps the definitions of MAE, RMSE, and R².
- **Option C (Incorrect):** MAE uses absolute differences in original units, not squared error.
- **Option D (Incorrect):** None of the three metrics represent runtime, split ratio, or intercept.

</details>

---

### 19. Question

Which statements correctly compare MAE, MSE, and RMSE? (Select all that apply)

- [ ] **A.** MAE and RMSE are both expressed in the original units of the target variable `y`.
- [ ] **B.** MSE is expressed in squared units of the target variable, making it harder to interpret directly in business terms.
- [ ] **C.** RMSE penalizes large outlier errors more heavily than MAE because errors are squared before averaging.
- [ ] **D.** MAE is always strictly greater than RMSE for any dataset containing varying error magnitudes.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Taking `|y - ŷ|` (MAE) and `√(MSE)` (RMSE) keeps both metrics in the original target units (e.g., ₹ lakhs).
- **Option B (Correct):** Because MSE averages `(y - ŷ)²`, its unit is `(₹ lakhs)²`.
- **Option C (Correct):** Squaring amplifies large residuals disproportionately compared to small ones, so RMSE is much more sensitive to outliers than MAE.
- **Option D (Incorrect):** By Cauchy-Schwarz / Jensen's inequality, `RMSE ≥ MAE` always holds (equal only when all absolute errors are identical, and `RMSE > MAE` when error magnitudes vary).

</details>

---

### 20. Question

What does an R² score of `0.0` signify for a regression model?

- [ ] **A.** Every prediction equals zero (`ŷ = 0`).
- [ ] **B.** The model explains 0% of the target's variance beyond a trivial baseline that always predicts the mean `ȳ`.
- [ ] **C.** The model achieved zero prediction error on every data point.
- [ ] **D.** The features and target have a perfect negative linear correlation (`r = -1`).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Predicting the constant mean `ȳ` gives `R² = 0`, even when `ȳ ≠ 0`.
- **Option B (Correct):** Since `R² = 1 - SSR / SST`, when the model's sum of squared residuals `SSR` equals the total variance `SST = ∑(y - ȳ)²`, `R² = 1 - 1 = 0`.
- **Option C (Incorrect):** Zero prediction error yields `SSR = 0` and `R² = 1.0`.
- **Option D (Incorrect):** Perfect negative correlation (`r = -1`) gives a perfect linear fit with `R² = 1.0`.

</details>

---

### 21. Question

Why does `Pre-Read.md` warn against relying solely on the mean of residuals to verify whether a linear regression model has systematic bias?

- [ ] **A.** Because `mean(residuals)` raises a `ZeroDivisionError` in NumPy
- [ ] **B.** Because OLS forces positive and negative residuals to sum to near zero, canceling out even when strong non-linear curvature exists
- [ ] **C.** Because residuals are always squared before being plotted
- [ ] **D.** Because residuals can only be computed on the training set, never the test set

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Computing the mean of a non-empty residual array works cleanly without error.
- **Option B (Correct):** Section D of `Pre-Read.md` explicitly warns that OLS forces the algebraic sum (and mean) of training residuals to near zero, so positive and negative errors cancel even when systematic curvature or heteroscedasticity is present.
- **Option C (Incorrect):** Raw residuals `e = y - ŷ` retain their signs so patterns above and below zero can be inspected visually.
- **Option D (Incorrect):** Residuals can and should be inspected on both train and test sets.

</details>

---

### 22. Question

Which characteristics describe a healthy residual plot for a well-specified linear regression model? (Select all that apply)

- [ ] **A.** Residuals are scattered randomly around zero with no clear trend.
- [ ] **B.** Residuals show roughly constant vertical spread across predicted values (homoscedasticity).
- [ ] **C.** Residuals form a sharp U-shaped parabola, peaking in the middle.
- [ ] **D.** Residuals fan out into a wide cone as predicted values increase.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** Random scatter around zero indicates the linear model captured the systematic signal and only white noise remains.
- **Option B (Correct):** Constant variance (homoscedasticity) means error magnitude does not systematically grow or shrink across the range of predictions.
- **Option C (Incorrect):** A U-shaped or curved pattern reveals uncaptured non-linear relationships.
- **Option D (Incorrect):** A fan/cone shape indicates heteroscedasticity (non-constant error variance).

</details>

---

### 23. Question

How do training and test errors typically behave under Underfitting, Just Right, and Overfitting regimes?

- [ ] **A.** Underfitting: very low train error, high test error; Overfitting: high train error, high test error
- [ ] **B.** Underfitting: high train error, high test error; Just Right: low train error, low similar test error; Overfitting: very low train error, high test error
- [ ] **C.** Underfitting: zero train error, zero test error; Overfitting: high train error, low test error
- [ ] **D.** Both underfitting and overfitting yield identical train and test R² values near `1.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** This swaps underfitting and overfitting.
- **Option B (Correct):** Underfitting means the model is too simple to fit even the training data (both errors high). Overfitting means the model memorizes training noise (very low train error, poor/high test error). A balanced model achieves low, comparable errors on both splits.
- **Option C (Incorrect):** Zero error on both splits is ideal (or impossible with noise), not underfitting.
- **Option D (Incorrect):** Underfitting yields low R² on both sets; overfitting yields high train R² and low (or even negative) test R².

</details>

---

### 24. Question

In `Pre-Read.md` Section E, why does fitting a Degree-15 polynomial (`PolynomialFeatures(degree=15)`) to 21 training points produce `Train R² = 0.9311` and `Test R² = -2628.8438`?

- [ ] **A.** The polynomial model has too few parameters and underfits the linear trend.
- [ ] **B.** The high-degree polynomial oscillates wildly between points to memorize training noise, causing extreme prediction errors on unseen test points.
- [ ] **C.** Scikit-learn automatically negates R² when `PolynomialFeatures` is inside `make_pipeline`.
- [ ] **D.** The test set contained `NaN` values that caused `r2_score` to return `-2628.8438`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** A degree-15 polynomial has excessive complexity (16 parameters for 21 training points), not too few parameters.
- **Option B (Correct):** Excess degrees of freedom allow the curve to wiggle through training noise, which explodes outside/between training points on the test set (`SSR >> SST`, driving `R² = 1 - SSR/SST` hugely negative).
- **Option C (Incorrect):** `make_pipeline` does not alter how `r2_score` is computed.
- **Option D (Incorrect):** `NaN` values raise a `ValueError` in `r2_score`; the synthetic `X_demo` array had no missing values.

</details>

---

### 25. Question

Which actions are appropriate remedies when diagnosing an Overfitting regression model? (Select all that apply)

- [ ] **A.** Simplify the model or prune high-degree polynomial features.
- [ ] **B.** Gather more representative training data.
- [ ] **C.** Apply regularization (L1/L2 penalties) to constrain large coefficients.
- [ ] **D.** Increase polynomial degree from 10 to 25 so training R² reaches 1.0000.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Reducing model complexity prevents the model from fitting sample-specific noise.
- **Option B (Correct):** More training data makes it harder for the model to memorize noise relative to the true signal.
- **Option C (Correct):** As noted in the Pre-Read Quick Reference Table, applying L1/L2 penalties curbs extreme weights that cause overfitting.
- **Option D (Incorrect):** Increasing polynomial degree worsens overfitting and further degrades test performance.

</details>

---
### 26. Question

Why is calling `model.fit()` on the combined dataset before `train_test_split()` considered a serious methodological error?

- [ ] **A.** It raises a `TypeError` in `scikit-learn` because `fit()` requires at least 1,000 rows.
- [ ] **B.** It causes data leakage, allowing the model to peek at evaluation data ahead of time and invalidating test metrics.
- [ ] **C.** It forces `model.intercept_` to become `0.0` automatically.
- [ ] **D.** It deletes the `y_test` column from the Pandas DataFrame.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `fit()` works on small datasets (e.g., 8 rows in `Pre-Read.md` and 24 rows in `Linear_Regression.ipynb`).
- **Option B (Correct):** As warned in `Pre-Read.md` Section A, fitting on test rows or the full dataset prior to splitting leaks test information into the learned parameters, making test scores artificially optimistic.
- **Option C (Incorrect):** `fit()` still estimates a non-zero intercept unless `fit_intercept=False`.
- **Option D (Incorrect):** `fit()` does not mutate or delete Pandas objects.

</details>

---

### 27. Question

Which statements explain why Linear Regression is unsuitable for directly predicting categorical labels such as `"Spam"` vs. `"Not Spam"` or house neighborhood names? (Select all that apply)

- [ ] **A.** Linear regression outputs unbounded continuous real numbers rather than discrete class labels or bounded probabilities.
- [ ] **B.** Encoding arbitrary categories like `{"Red": 1, "Blue": 2, "Green": 3}` as target `y` implies artificial numeric ordering and spacing.
- [ ] **C.** Linear regression minimizes continuous squared distance rather than classification decision boundaries.
- [ ] **D.** `LinearRegression` throws a `SyntaxError` whenever `y` contains integers.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `y = mx + c` spans `(-∞, +∞)` continuously, which fits continuous quantities (price, salary, rent) rather than discrete categories.
- **Option B (Correct):** Numeric encoding of nominal target labels introduces meaningless arithmetic relationships (e.g., `Green - Blue = Blue - Red`).
- **Option C (Correct):** Regression optimizes continuous squared error residuals, whereas classification separates discrete classes.
- **Option D (Incorrect):** `LinearRegression` handles integer targets cleanly (e.g., `price_lakhs` has `int64` dtype in `Linear_Regression.ipynb`).

</details>

---

### 28. Question

What happens when a dataset contains an extreme outlier far from the general linear trend?

- [ ] **A.** The OLS / MSE best-fit line ignores the outlier completely because `1/n` averages it out.
- [ ] **B.** Because squared loss penalizes deviations quadratically, the outlier pulls and distorts the fitted slope and intercept toward itself.
- [ ] **C.** The outlier only affects `MAE` and has zero effect on `MSE` or `RMSE`.
- [ ] **D.** Scikit-learn automatically drops rows whose residual exceeds 3 standard deviations during `fit()`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** An outlier with a large residual receives a disproportionately huge squared weight (`e²`), pulling the line strongly.
- **Option B (Correct):** Both `Notes.md` ("Watch out for: an outlier — a fitted line can be pulled or distorted by unusual points") and `video_summary.md` highlight that squared error makes linear regression sensitive to outliers.
- **Option C (Incorrect):** The exact opposite is true: `MSE` and `RMSE` are much more sensitive to outliers than `MAE`.
- **Option D (Incorrect):** `LinearRegression().fit()` uses every training row passed to it without automatic outlier removal.

</details>

---

### 29. Question

In `Notes.md`, what does the `random_state` parameter inside `train_test_split(X, y, test_size=0.2, random_state=45)` guarantee?

- [ ] **A.** It guarantees that the training set and test set have identical mean house prices.
- [ ] **B.** It guarantees reproducibility so the exact same rows land in `train` and `test` every time the code runs.
- [ ] **C.** It sorts the DataFrame in ascending order of `sqft` before splitting.
- [ ] **D.** It fixes the learning rate of gradient descent at `0.45`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `random_state` controls the pseudorandom number generator seed for shuffling, not exact mean equality.
- **Option B (Correct):** Setting a fixed integer seed like `random_state=45` ensures reproducible train/test partitions across runs; changing it changes which rows are assigned to each split.
- **Option C (Incorrect):** `train_test_split` shuffles indices randomly by default (`shuffle=True`), rather than sorting by a feature.
- **Option D (Incorrect):** `random_state` has nothing to do with gradient descent learning rates.

</details>

---

### 30. Question

Why does `Notes.md` mention checking `X` array shape and using NumPy `reshape` when training a single-feature scikit-learn `LinearRegression` model?

- [ ] **A.** Because `fit()` and `predict()` expect `X` to be a 2D array of shape `(n_samples, n_features)`, not a 1D vector `(n_samples,)`.
- [ ] **B.** Because `y` must be reshaped into a 3D tensor `(1, n_samples, 1)`.
- [ ] **C.** Because scikit-learn cannot accept Pandas DataFrames with more than 1 column.
- [ ] **D.** Because `reshape(-1, 1)` automatically removes `NaN` values from the feature column.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Passing a 1D array like `df['sqft']` or `np.linspace(0, 10, 30)` without `.reshape(-1, 1)` raises a `ValueError` because scikit-learn expects 2D feature matrices `(n_samples, 1)`.
- **Option B (Incorrect):** The target `y` is typically a 1D array/Series of shape `(n_samples,)`.
- **Option C (Incorrect):** DataFrames with multiple columns are already 2D and work directly in `fit()`.
- **Option D (Incorrect):** `reshape` changes array dimensions only; it never removes `NaN`s.

</details>

---

### 31. Question

Which preprocessing checks are explicitly recommended in `Notes.md` and `video_summary.md` before fitting a `LinearRegression` model? (Select all that apply)

- [ ] **A.** Inspecting missing values with `df.isnull().sum()`
- [ ] **B.** Checking data types and summary statistics with `df.info()` and `df.describe()`
- [ ] **C.** Converting categorical text columns into numeric form (e.g., via one-hot encoding)
- [ ] **D.** Verifying feature-target correlations with `df.corr()`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** `LinearRegression` fails on `NaN`s, so checking `df.isnull().sum()` is essential.
- **Option B (Correct):** `df.info()` and `df.describe()` verify numeric dtypes, row counts, ranges, and standard deviations.
- **Option C (Correct):** `Notes.md` explicitly notes one-hot encoding as the standard technique for categorical columns so linear regression receives numeric inputs.
- **Option D (Correct):** `df.corr()` reveals linear relationships between predictors and the target, as well as correlations among predictors.

</details>

---

### 32. Question

How are the core mechanics of Linear Regression (`y = mx + c`, loss function, gradient, iterative parameter update) connected to later topics in the curriculum such as Neural Networks and LLMs?

- [ ] **A.** They are completely unrelated; neural networks do not use gradients or weights.
- [ ] **B.** Linear combinations of inputs, differentiable loss functions, gradients, and iterative updates form the foundational building blocks of neural networks and deep learning.
- [ ] **C.** Neural networks strictly restrict all weights to integers, whereas linear regression uses floats.
- [ ] **D.** Linear regression is only used to tokenize text inside large language models.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Neural networks rely heavily on weighted linear combinations (`Wx + b`), loss functions, gradients (backpropagation), and gradient descent updates.
- **Option B (Correct):** Both `Notes.md` and `Pre-Read.md` highlight that the exact pattern — linear combination, loss function, gradient, iterative update, and train/test evaluation — underpins deep learning and LLMs.
- **Option C (Incorrect):** Both models use floating-point weights/parameters.
- **Option D (Incorrect):** Linear regression is not a text tokenizer.

</details>

---

### 33. Question

What happens to the fitted line `y = mx + c` when `m` changes from `0.04` to `0.0` while `c = 10` stays fixed?

- [ ] **A.** The line rotates to become vertical at `x = 10`.
- [ ] **B.** The line flattens into a horizontal line at `y = 10`, meaning predictions no longer depend on `x`.
- [ ] **C.** The y-intercept moves to `0.04`.
- [ ] **D.** The line shifts downward by `10` units while keeping the same steepness.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** A zero slope is horizontal, not vertical (vertical lines have undefined/infinite slope).
- **Option B (Correct):** As illustrated in `y=mx+c.md`, smaller slope → flatter line, and zero slope (`m = 0`) → horizontal line `y = 10` regardless of `x`.
- **Option C (Incorrect):** `c` remains `10`, so the y-intercept is still `10`.
- **Option D (Incorrect):** Changing `m` alters steepness (tilt), whereas changing `c` shifts the line vertically.

</details>

---

### 34. Question

Which statements correctly describe the relationship between `df['bedrooms'].value_counts()` and regression modeling in `Notes.md`? (Select all that apply)

- [ ] **A.** `value_counts()` reveals how many houses fall into each distinct bedroom count (`2`, `3`, `4`).
- [ ] **B.** Inspecting `value_counts()` helps confirm whether a discrete numeric column has rare or unexpected categories/outliers before modeling.
- [ ] **C.** Calling `value_counts()` automatically drops the least frequent bedroom category from `df`.
- [ ] **D.** `value_counts()` is a data exploration step run prior to splitting `X` and `y`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** In the notebook, `df['bedrooms'].value_counts()` shows `4: 12`, `3: 10`, `2: 8`.
- **Option B (Correct):** It summarizes the distribution of discrete values so unusual entries (e.g., `0` or `99` bedrooms) can be spotted early.
- **Option C (Incorrect):** `value_counts()` is a read-only inspection method; it never modifies `df`.
- **Option D (Correct):** In the notebook workflow, EDA (`describe`, `corr`, `info`, `isnull().sum()`, `value_counts()`) precedes `train_test_split`.

</details>

---

### 35. Question

When is `R²` strictly negative on a test dataset?

- [ ] **A.** Whenever the slope `m` of the best-fit line is negative
- [ ] **B.** Whenever the model's sum of squared residuals (`SSR`) on the test set exceeds the total sum of squares (`SST`) around the test mean `ȳ`
- [ ] **C.** Whenever `MAE` is smaller than `RMSE`
- [ ] **D.** Whenever `model.intercept_` is negative

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** A model with a negative slope (e.g., older age → lower price) can still achieve `R²` near `1.0`.
- **Option B (Correct):** Since `R² = 1 - (SSR / SST)`, whenever `SSR > SST`, `SSR / SST > 1`, so `R² < 0`. That means the model's predictions are worse than simply predicting the constant mean `ȳ`.
- **Option C (Incorrect):** `MAE < RMSE` is normal whenever errors vary and does not cause negative `R²`.
- **Option D (Incorrect):** A negative intercept does not make `R²` negative.

</details>

---

### 36. Question

A data scientist trains a linear regression model predicting delivery time (minutes) from distance (km). On the test set, `MAE = 4.0` minutes and `RMSE = 18.5` minutes. What does this large gap between MAE and RMSE indicate?

- [ ] **A.** All test predictions have roughly the exact same 4-minute error.
- [ ] **B.** Most predictions are reasonably accurate, but a few severe outlier errors exist that RMSE heavily magnifies.
- [ ] **C.** The model has `R² = 1.0` on the test set.
- [ ] **D.** `MAE` was accidentally computed on training data while `RMSE` was computed on test data.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** If all errors were equal (`±4` minutes), `RMSE` would equal `MAE = 4.0` minutes.
- **Option B (Correct):** As highlighted in `Pre-Read.md` Practice Exercise 2, a large `RMSE` relative to `MAE` reveals a skewed error distribution with one or more prominent large errors/outliers, because squaring errors before averaging magnifies large residuals.
- **Option C (Incorrect):** With non-zero errors (`MAE = 4.0`, `RMSE = 18.5`), `R²` cannot be `1.0`.
- **Option D (Incorrect):** Even on the exact same predictions, a single large outlier easily produces `MAE = 4` and `RMSE = 18.5`.

</details>

---

### 37. Question

An e-commerce team trains a Linear Regression model to predict order value (ranging from ₹200 to ₹500) and observes `Test RMSE = ₹180`. Meanwhile, a luxury real-estate team predicting house prices (ranging from ₹35 lakh to ₹160 lakh) observes `Test RMSE = ₹2.66 lakh`. Which conclusion is most accurate?

- [ ] **A.** The e-commerce model is vastly better because `180` is larger than `2.66` in raw currency units.
- [ ] **B.** Error metrics like MAE and RMSE are unstandardized; `₹180` on a `₹200–₹500` target is catastrophic (~36–90% error), whereas `₹2.66 lakh` on `₹35–₹160 lakh` is very small.
- [ ] **C.** Both models must have identical `R²` scores because both used `LinearRegression()`.
- [ ] **D.** The luxury real-estate model is overfitting because `2.66` is smaller than `180`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Comparing raw RMSE values across completely different target scales and units (`₹` vs. `₹ lakh`) is invalid.
- **Option B (Correct):** `Pre-Read.md` Section C warns that MAE and RMSE are unstandardized and must always be contextualized against the target variable's scale/range.
- **Option C (Incorrect):** `R²` depends on how well each dataset's variance is explained, not simply on the algorithm used.
- **Option D (Incorrect):** Overfitting is diagnosed by comparing train vs. test performance, not by comparing raw RMSE across unrelated problems.

</details>

---

### 38. Question

A student fits a house-price model and reports: `Train R² = 0.9998`, `Test R² = 0.9973`, `Train RMSE = 0.47 lakh`, `Test RMSE = 2.66 lakh` (prices range ₹35–160 lakh). How should this model be diagnosed?

- [ ] **A.** Severe underfitting, because Test RMSE is larger than zero
- [ ] **B.** Strong generalization ("Just Right"), because both train and test R² are very close to 1.0 and test error is small relative to the ₹35–160 lakh price range
- [ ] **C.** Catastrophic overfitting, because Test RMSE (`2.66`) is more than double Train RMSE (`0.47`) on a 2-row test split
- [ ] **D.** Data leakage, because `R²` exceeded `0.95`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Underfitting exhibits poor performance on *both* train and test splits (e.g., low R², high error).
- **Option B (Correct):** These are the exact metrics from `Pre-Read.md` Section C, where `Pre-Read.md` confirms that both R² values sit very close to `1.0` and align tightly, showing clean generalization (note also `X_test` has only 2 houses, so minor absolute difference causes slightly higher RMSE than on 8 train rows).
- **Option C (Incorrect):** With `Test R² = 0.9973`, the model explains 99.73% of unseen test variance — far from catastrophic overfitting.
- **Option D (Incorrect):** High R² on a clean synthetic/linear dataset split properly before `fit()` is not data leakage.

</details>

---

### 39. Question

In a notebook, an engineer writes the following code to standardize features before fitting Linear Regression:

```python
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)
X_train, X_test, y_train, y_test = train_test_split(X_scaled, y, test_size=0.2, random_state=42)
model = LinearRegression().fit(X_train, y_train)
```

What flaw exists in this pipeline?

- [ ] **A.** `StandardScaler` cannot be used with `LinearRegression`.
- [ ] **B.** Fitting `scaler.fit_transform(X)` on the full dataset before `train_test_split` causes data leakage from `X_test` into the scaling statistics (`mean` and `std`).
- [ ] **C.** `train_test_split` requires `X_scaled` to be unscaled integers.
- [ ] **D.** `LinearRegression().fit(X_train, y_train)` returns `None` instead of the fitted model.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Feature scaling works seamlessly with `LinearRegression` (and is standard when comparing coefficient magnitudes or using gradient descent).
- **Option B (Correct):** Any preprocessing step that learns statistics from data (`StandardScaler`, `SimpleImputer`, etc.) must be fit *only* on `X_train` (ideally inside a `Pipeline` after splitting) to prevent data leakage.
- **Option C (Incorrect):** `train_test_split` works on floating-point scaled arrays.
- **Option D (Incorrect):** Scikit-learn's `.fit()` returns `self` (the fitted estimator instance).

</details>

---

### 40. Question

In `Linear_Regression.ipynb`, `df.corr()` shows `sqft` vs. `bedrooms` correlation = `0.935` and `sqft` vs. `age_years` correlation = `-0.928`. Which consequences of strong correlation between independent variables (multicollinearity) should a practitioner keep in mind? (Select all that apply)

- [ ] **A.** Individual feature coefficients become harder to interpret cleanly because correlated predictors move together, making it difficult to isolate one feature's independent effect.
- [ ] **B.** Coefficient estimates can become unstable or change noticeably when small subsets of rows or correlated features are added or removed.
- [ ] **C.** `LinearRegression().fit()` immediately crashes with a `ZeroDivisionError` whenever two features have correlation above `0.9`.
- [ ] **D.** One feature may partially mask or absorb the effect that intuition assigns to another correlated feature (e.g., `bedrooms` coefficient shrinking when `sqft` is included).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Holding `sqft` fixed while increasing `bedrooms` is harder when both strongly co-vary (`r = 0.935`), blurring individual causal/partial interpretations.
- **Option B (Correct):** High multicollinearity inflates coefficient variance, making individual slopes sensitive to minor data perturbations.
- **Option C (Incorrect):** Scikit-learn's `LinearRegression` still runs cleanly when `r = 0.935` (as observed in Cell 30–33 of the notebook). Only exact linear dependence can cause singular-matrix issues, which scikit-learn handles via SVD/least-squares pseudoinverse.
- **Option D (Correct):** When `sqft` already captures house size, adding `bedrooms` leaves less unique variance for `bedrooms` to explain, shifting its coefficient compared to a single-feature regression on `bedrooms`.

</details>

---

### 41. Question

An analyst runs a regression predicting daily ice-cream sales from daily drowning incidents and obtains `R² = 0.89`. Excited, they propose banning ice-cream sales to reduce drownings. Which fundamental principle did they violate?

- [ ] **A.** Squared loss is not differentiable at zero.
- [ ] **B.** Correlation (and predictive regression fit) does not imply causation; an unobserved confounder such as warm summer weather drives both variables.
- [ ] **C.** `R²` cannot exceed `0.50` unless gradient descent runs for 10,000 steps.
- [ ] **D.** `LinearRegression` requires at least two independent variables to establish causality.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Squared loss is differentiable everywhere, and that is unrelated to causal inference.
- **Option B (Correct):** As emphasized in `interview_questions.md` Q28 and `Notes.md`, correlation and regression capture statistical association, not causal mechanisms; third/confounding variables (temperature/season) frequently drive spurious predictive links.
- **Option C (Incorrect):** `R²` depends on data relationships, not a `0.50` cap or GD step count.
- **Option D (Incorrect):** Adding more variables to observational data still does not automatically prove causation.

</details>

---

### 42. Question

A teammate inspects a residual plot (`y_true - y_pred` vs. `y_pred`) for a house-price model. For cheap houses (`₹20–40 lakh`), residuals stay within `±1 lakh`; for expensive houses (`₹120–180 lakh`), residuals fan out to `±25 lakh`. What phenomenon is visible, and what does it imply?

- [ ] **A.** Perfect homoscedasticity; the linear model is ideal as-is.
- [ ] **B.** Heteroscedasticity (non-constant error variance); error spread widens systematically with target magnitude, suggesting feature/target transformations (e.g., log transform) or additional features may be needed.
- [ ] **C.** Data leakage; `fit()` was called on `X_test`.
- [ ] **D.** Negative R²; the model predicts worse than the mean.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Homoscedasticity means constant residual variance across the prediction range, the opposite of a widening fan.
- **Option B (Correct):** Section D of `Pre-Read.md` explicitly defines widening residual spread for higher house values as heteroscedasticity, indicating non-constant variance or missing nonlinear transformations.
- **Option C (Incorrect):** Fan-shaped variance reflects error structure in the data/model, not train-test leakage.
- **Option D (Incorrect):** Heteroscedastic models can still have positive R² (e.g., `0.85`).

</details>

---

### 43. Question

During a manual gradient descent experiment on `y = m * x` with positive `x` and `y` values, you observe `m` printing as: `0 -> 50 -> -1200 -> 35000 -> -980000`. What is happening and how do you fix it?

- [ ] **A.** The learning rate is too small; increase `learning_rate` by `100×`.
- [ ] **B.** The learning rate is too large, causing overshooting and divergence; decrease `learning_rate` (e.g., from `1.0` down to `0.01` or `0.001`).
- [ ] **C.** `x_vals` and `y_vals` have different lengths; pad `y_vals` with zeros.
- [ ] **D.** Gradient descent needs `m` to be initialized at `1000` instead of `0`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Increasing an already excessive learning rate worsens the explosion.
- **Option B (Correct):** Alternating signs with exponentially growing magnitudes (`50 -> -1200 -> 35000`) is the classic signature of overshooting and divergence from an overly large learning rate (matching Cell 11 of the notebook). Reducing `learning_rate` stabilizes updates.
- **Option C (Incorrect):** Different lengths wouldn't cause numerical explosion; `zip()` would simply stop at the shorter list.
- **Option D (Incorrect):** Changing the starting value of `m` does not fix an unstable learning rate.

</details>

---

### 44. Question

In another gradient descent run with `learning_rate = 1e-7` and `steps = 1000`, `m` moves smoothly from `0.0` to `0.00017` while the true optimal slope is `1.12`. What should you diagnose?

- [ ] **A.** The model is diverging because `m` is positive.
- [ ] **B.** The learning rate is too small for 1,000 iterations, causing painfully slow convergence; either increase `learning_rate` cautiously or run many more steps.
- [ ] **C.** The dataset has no linear pattern at all.
- [ ] **D.** The loss function is absolute error instead of squared error.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Moving monotonically from `0` toward `1.12` is slow convergence, not divergence.
- **Option B (Correct):** As explained in `Notes.md` and `video_summary.md`, too small a learning rate shrinks each step so much that thousands of steps barely budge `m`.
- **Option C (Incorrect):** Even with a strong linear pattern (`m_opt = 1.12`), `lr = 1e-7` only moves `m` slightly in 1,000 steps.
- **Option D (Incorrect):** Squared error with `lr = 1e-7` produces this exact slow movement.

</details>

---

### 45. Question

A model predicting monthly apartment rent gives `Train MAE = ₹8,500` and `Test MAE = ₹8,700`, where typical rents range from ₹15,000 to ₹45,000. Only `floor_number` was used as a feature. Which diagnostics and next steps apply? (Select all that apply)

- [ ] **A.** The model is underfitting: both train and test errors are high and nearly equal.
- [ ] **B.** Adding domain-relevant features such as `area_sqft`, `bedrooms`, and `locality` should reduce both train and test error.
- [ ] **C.** Applying strong L2 regularization to `floor_number` will eliminate underfitting by making the model simpler.
- [ ] **D.** Switching to a degree-20 polynomial on `floor_number` alone is the safest first fix.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** High training error paired with equally high test error is the hallmark of underfitting — a single weak predictor (`floor_number`) lacks predictive capacity.
- **Option B (Correct):** Per the Pre-Read Quick Reference Table, underfitting is addressed by increasing model capacity / adding domain features.
- **Option C (Incorrect):** Increasing regularization restricts capacity further and *worsens* underfitting.
- **Option D (Incorrect):** Fitting a degree-20 polynomial to one weak feature invites severe overfitting rather than fixing missing domain information.

</details>

---

### 46. Question

Why might you choose to report `MAE` alongside `RMSE` to non-technical business stakeholders in a house-price prediction project?

- [ ] **A.** Because `MAE` is always equal to `1 - R²`.
- [ ] **B.** Because `MAE` directly communicates the typical average error magnitude in original currency units without exaggerating rare extreme errors, while `RMSE` flags whether severe outliers exist.
- [ ] **C.** Because `MAE` requires no target values `y_test` to compute.
- [ ] **D.** Because `RMSE` can only be computed when `bedrooms == 3`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `MAE` has no fixed identity `1 - R²`.
- **Option B (Correct):** `Pre-Read.md` notes that MAE gives stakeholders an intuitive average error in business units, whereas RMSE penalizes large blunders; reporting both reveals both average accuracy and tail-risk sensitivity.
- **Option C (Incorrect):** Both metrics compare predictions against `y_test`.
- **Option D (Incorrect):** RMSE applies across the entire evaluation dataset.

</details>

---

### 47. Question

You fit `LinearRegression()` on a training set where `sqft` is measured in square feet (`800` to `2500`). Next, a colleague converts `sqft` to square meters (`1 sqm ≈ 10.764 sqft`) and retrains `LinearRegression()` on the exact same split. What changes?

- [ ] **A.** `R²`, test predictions `ŷ`, `MAE`, and `RMSE` remain unchanged, while the area coefficient scales up by `~10.764×`.
- [ ] **B.** `R²` drops sharply because `LinearRegression` requires features in imperial units.
- [ ] **C.** `model.intercept_` becomes `10.764×` larger while the area coefficient stays identical.
- [ ] **D.** `MAE` and `RMSE` decrease by `10.764×` even though `price_lakhs` stayed in lakhs.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Rescaling an input feature `x_new = x / k` in OLS simply rescales its coefficient `m_new = m * k` so that `m_new * x_new = m * x`, leaving every prediction `ŷ`, intercept `c`, residual, `MAE`, `RMSE`, and `R²` unchanged!
- **Option B (Incorrect):** OLS predictions are invariant to linear unit rescaling of features.
- **Option C (Incorrect):** The intercept represents `ŷ` when features are `0`, which is unaffected by multiplicative scaling of `x`; the slope `m` absorbs the scale factor.
- **Option D (Incorrect):** `y` remained in lakhs, so error metrics in lakhs stay identical.

</details>

---

### 48. Question

In a residual plot of `e = y_true - y_pred` against `x`, all residuals for `x < 1000` are positive, residuals for `1000 ≤ x ≤ 2000` are negative, and residuals for `x > 2000` are positive again. What does this U-shaped residual pattern tell you?

- [ ] **A.** The relationship between `x` and `y` is non-linear (curved), so a straight line systematically misses the curvature.
- [ ] **B.** The model has zero bias because the mean of all residuals is close to zero.
- [ ] **C.** Gradient descent used too small a learning rate.
- [ ] **D.** The test split was larger than 50%.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Section D of `Pre-Read.md` explicitly points out that parabolic/curved residual patterns indicate uncaptured non-linear dynamics requiring non-linear feature transformations (e.g., quadratic terms).
- **Option B (Incorrect):** Even though positive and negative residuals may average near zero, a clear U-shape is proof of systematic structural bias, not zero bias.
- **Option C (Incorrect):** Closed-form OLS (`LinearRegression`) still produces a U-shaped residual pattern when fitting a straight line to curved data.
- **Option D (Incorrect):** Split ratio does not create parabolic curvature.

</details>

---

### 49. Question

Which statements accurately characterize the effect of feature scaling on OLS `LinearRegression()` vs. manual Gradient Descent? (Select all that apply)

- [ ] **A.** In manual Gradient Descent, features with vastly different magnitudes (e.g., `sqft ~ 2000` vs. `bedrooms ~ 3`) can make a single global learning rate too large for one feature and too small for another, slowing or destabilizing convergence.
- [ ] **B.** Feature scaling makes Gradient Descent converge much faster and more stably.
- [ ] **C.** Closed-form `sklearn.linear_model.LinearRegression` produces identical predictions with or without standardizing `X`.
- [ ] **D.** Standardizing `X` forces `R²` on the training set to become `1.0` automatically.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Because `gradient = (1/n) ∑ (error * x)`, large-magnitude `x` creates huge gradients while small-magnitude `x` creates tiny gradients, creating an ill-conditioned loss surface for a single `learning_rate`.
- **Option B (Correct):** Scaling puts all features on a comparable range, smoothing optimization steps in gradient descent (highlighted in `video_summary.md` & `interview_questions.md`).
- **Option C (Correct):** Unregularized OLS finds the exact same linear subspace and identical predictions under affine feature rescaling.
- **Option D (Incorrect):** Feature scaling does not change `R²` at all for OLS `LinearRegression`.

</details>

---

### 50. Question

A colleague trains `LinearRegression()` on 200 training rows and gets `Train R² = 0.88`, `Test R² = -0.35`. Which explanations could plausibly cause this drop? (Select all that apply)

- [ ] **A.** The test set contains extreme outliers or distribution shift far outside the training range where the extrapolated line misses badly.
- [ ] **B.** Too many noisy/irrelevant or high-degree polynomial features were included relative to the 200 training samples, causing severe overfitting.
- [ ] **C.** `y_test` has very little variance (`SST` is tiny), while a few large errors create `SSR > SST`.
- [ ] **D.** The model used `MAE` instead of `MSE` inside `LinearRegression.fit()`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Extrapolating a linear model onto shifted test inputs or outliers can yield `SSR > SST`, producing negative `Test R²`.
- **Option B (Correct):** Overfitting noisy or high-degree features pushes `Train R²` high while ruining test generalization (`R² < 0`).
- **Option C (Correct):** When `SST` in the test split is small (e.g., narrow target spread), even moderate squared errors make `SSR / SST > 1`, yielding negative `R²`.
- **Option D (Incorrect):** `sklearn.linear_model.LinearRegression` always minimizes squared error (OLS); it does not have an MAE loss option.

</details>

---
### 51. Question

In `Pre-Read.md` Practice Exercise 4, a polynomial regression pipeline is evaluated across degrees `1, 3, 8, 15` on `y = 2x + 3 + noise` (`n = 30`, 70/30 split). Which pattern do you expect as polynomial degree rises from `1` to `15`?

- [ ] **A.** Both Train R² and Test R² monotonically decrease toward `-∞`.
- [ ] **B.** Train R² steadily increases toward `1.0`, while Test R² peaks near degree `1` (the true linear relationship) and eventually collapses sharply negative at high degrees like `15`.
- [ ] **C.** Train R² stays fixed at `0.8390`, while Test R² climbs to `0.9999` at degree `15`.
- [ ] **D.** Degree `15` takes fewer parameters than Degree `1`, so it underfits.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Adding polynomial degrees gives the model more flexibility on training data, so Train R² increases rather than decreases.
- **Option B (Correct):** Because the true data-generating process is linear (`2x + 3 + noise`), degree `1` captures the signal (`Train R² = 0.8390`, `Test R² = 0.8728`), whereas higher degrees overfit training noise (`Train R² = 0.9311` at degree 15) and fail dramatically on test data (`Test R² = -2628.8438`).
- **Option C (Incorrect):** Degree `15` changes both Train and Test R² substantially.
- **Option D (Incorrect):** Degree `15` generates `15` polynomial feature columns (16 parameters with intercept), far more than Degree `1`.

</details>

---

### 52. Question

A housing model trained on homes sized `650–3,000 sqft` learns `Price_lakh = 0.0462 * Area_sqft + 4.1901 * Bedrooms + 0.3223`. When asked to price a 20,000 sqft commercial warehouse with 0 bedrooms, the prediction is far off. Why?

- [ ] **A.** `model.predict()` fails whenever `Bedrooms == 0`.
- [ ] **B.** Extrapolating far outside the training distribution (`650–3,000 sqft`) and domain (residential homes vs. commercial warehouse) breaks linear assumptions.
- [ ] **C.** `0.0462` must be converted to a negative slope for areas above `5,000 sqft`.
- [ ] **D.** The model used `mean_absolute_error` instead of `r2_score` during `fit()`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `0` is a valid numeric input mathematically, though outside the training range (`1–5` bedrooms).
- **Option B (Correct):** Linear models assume the learned linear relationship holds within the observed domain and feature range; extreme extrapolation (`20,000 sqft`) or out-of-domain inputs (commercial warehouse) routinely fail.
- **Option C (Incorrect):** Slope signs are learned for the training regime, not toggled manually at arbitrary thresholds.
- **Option D (Incorrect):** Evaluation metrics (`MAE`, `R²`) are not used inside `LinearRegression.fit()`.

</details>

---

### 53. Question

Which real-world scenarios are appropriate use cases for Linear Regression? (Select all that apply)

- [ ] **A.** Estimating monthly apartment rent from square footage, locality tier, and number of bathrooms
- [ ] **B.** Forecasting continuous product demand (units sold) from advertising spend and seasonal price discounts
- [ ] **C.** Predicting an employee's continuous annual salary from years of experience and education level
- [ ] **D.** Classifying incoming medical X-ray images into `"Pneumonia"` vs. `"Normal"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Rent estimation is explicitly cited in `Pre-Read.md` as a real-life linear regression application.
- **Option B (Correct):** Demand forecasting of continuous quantities is cited in `Pre-Read.md` as a real-life linear regression application.
- **Option C (Correct):** Salary prediction is a classic continuous regression task cited in `Pre-Read.md`.
- **Option D (Incorrect):** Binary image classification (`Pneumonia` vs. `Normal`) is a classification/computer-vision task, not tabular linear regression.

</details>

---

### 54. Question

In `Notes.md`, a single dataset (`housing_data.csv`) has no missing values (`isnull().sum() == 0`), all numeric columns, and no duplicate issues. Suppose a new version of the dataset adds a `"Neighborhood"` column with strings like `"North"`, `"South"`, `"Central"`, and occasional `NaN` values in `AgeYears`. What must you do before passing `X` to `LinearRegression().fit()`?

- [ ] **A.** Pass `df` directly to `LinearRegression().fit()`; scikit-learn automatically encodes strings and skips `NaN`s.
- [ ] **B.** Apply `SimpleImputer` for missing numeric values and `OneHotEncoder` for `"Neighborhood"` inside a `ColumnTransformer` / `Pipeline` fit *only* on `X_train`.
- [ ] **C.** Replace `"North"`, `"South"`, `"Central"` with `NaN` so `LinearRegression` ignores them.
- [ ] **D.** Run `df.corr()` to automatically impute missing values in `AgeYears`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `LinearRegression().fit()` raises a `ValueError` on both `NaN`s and raw string categories.
- **Option B (Correct):** As bridged in `Pre-Read.md` (linking Session 8.2 to 9.1) and `Notes.md`, missing numeric values require imputation (`SimpleImputer`) and categorical text requires `OneHotEncoder`, bundled in a `ColumnTransformer`/`Pipeline` fit strictly on `X_train` to avoid leakage.
- **Option C (Incorrect):** Replacing strings with `NaN` still fails because `LinearRegression` rejects `NaN`s.
- **Option D (Incorrect):** `df.corr()` only computes correlation statistics; it does not modify or impute the DataFrame.

</details>

---

### 55. Question

Why does adding an irrelevant random-noise column `random_id` to `X_train` typically increase `Train R²` slightly while leaving `Test R²` unchanged or worse?

- [ ] **A.** Because OLS always assigns `coef_ = 0` to noisy columns on training data
- [ ] **B.** Because OLS can exploit accidental sample correlations in `X_train` to reduce training `SSR`, even though that spurious weight hurts generalization on `X_test`
- [ ] **C.** Because `train_test_split` duplicates `random_id` into `y_test`
- [ ] **D.** Because adding any column doubles the learning rate in `LinearRegression`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Unregularized OLS rarely sets a finite-sample coefficient to exact `0`; it fits whatever tiny spurious correlation happens to exist in `X_train`.
- **Option B (Correct):** Extra uninformative features add degrees of freedom that reduce training error slightly (never increasing training `SSR`), but fitting noise degrades out-of-sample test predictions.
- **Option C (Incorrect):** `train_test_split` never modifies `y_test`.
- **Option D (Incorrect):** OLS `LinearRegression` has no learning rate hyperparameter.

</details>

---

### 56. Question

In `Pre-Read.md`, the residual formula is written `e_i = y_true,i - y_pred,i`, whereas in `Linear_Regression.ipynb` (Cell 9), `errors = [p - y for p, y in zip(predictions, y_vals)]` uses `y_pred - y_true`. Which statements about these two sign conventions are correct? (Select all that apply)

- [ ] **A.** Both `MAE` and `MSE` (and `RMSE` and `R²`) give the exact same numerical value under either sign convention.
- [ ] **B.** In `e = y_true - y_pred`, a positive residual means the model under-predicted (`y_true > y_pred`).
- [ ] **C.** In `error = y_pred - y_true`, the gradient of `L = (1/2n) ∑ (y_pred - y_true)²` with respect to `m` is `(1/n) ∑ error * x`.
- [ ] **D.** Using `y_pred - y_true` flips the sign of `R²` from positive to negative.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `|a - b| = |b - a|` and `(a - b)² = (b - a)²`, so `MAE`, `MSE`, `RMSE`, and `R²` are completely unaffected by sign reversal.
- **Option B (Correct):** If actual price is `100` and predicted is `90`, `y_true - y_pred = +10` (model predicted too low).
- **Option C (Correct):** Differentiating `(1/2)(mx - y)²` gives `(mx - y) · x`, matching `errors = [p - y ...]` and `m = m - lr * gradient`.
- **Option D (Incorrect):** `R²` depends on squared residuals `(y - ŷ)²`, so sign convention cannot flip `R²`.

</details>

---

### 57. Question

Suppose a dataset has 1,000 houses, and 999 houses follow `price = 0.05 * sqft + 2` almost exactly, while 1 typo house has `sqft = 1000, price = 5000` (50× higher than normal). If you cannot drop the typo yet, which evaluation metric better reflects how accurate the model is on the 999 normal houses, and why?

- [ ] **A.** `MSE`, because squaring `4948` shows the typical error across normal houses
- [ ] **B.** `MAE`, because `|e|` grows linearly rather than quadratically, preventing a single extreme outlier from dominating the average error as severely as `MSE`/`RMSE`
- [ ] **C.** `Test R²`, because `R²` ignores outliers automatically
- [ ] **D.** `model.intercept_`, because the intercept equals the median error

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Squaring `4948` produces `~2.45 × 10⁷`, which completely overwhelms the normal-house MSE when divided by `1000`.
- **Option B (Correct):** As noted in `video_summary.md` and `Pre-Read.md`, `MAE` is far less sensitive to outliers than `MSE`/`RMSE`, giving a much clearer picture of typical error on the 999 normal houses (while comparing `MAE` vs `RMSE` flags the outlier's presence).
- **Option C (Incorrect):** `R²` uses `SSR` (squared residuals), so it is heavily distorted by extreme outliers too.
- **Option D (Incorrect):** `model.intercept_` is a model parameter, not an evaluation metric.

</details>

---

### 58. Question

A student splits a 30-row housing dataset into 24 training rows and 6 test rows (`test_size=0.2`). If they instead set `test_size=0.8` (only 6 training rows, 24 test rows) with 3 features (`sqft`, `bedrooms`, `age_years`), what risk increases?

- [ ] **A.** With only 6 training rows for 4 parameters (3 slopes + 1 intercept), the model has very few degrees of freedom and risks fitting noise / unstable coefficients that generalize poorly to the 24 test rows.
- [ ] **B.** The model will refuse to run because `X_train` must have more rows than `X_test`.
- [ ] **C.** `R²` on the training set is guaranteed to equal `0.0`.
- [ ] **D.** `model.coef_` will return 24 values instead of 3.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Training 4 parameters on just 6 rows leaves only `6 - 4 = 2` residual degrees of freedom, making coefficient estimates noisy and prone to overfitting the tiny training sample (which is why `video_summary.md` recommends 70–80% train / 20–30% test).
- **Option B (Incorrect):** Scikit-learn allows `test_size=0.8` without raising an error, even though it is poor practice.
- **Option C (Incorrect):** With very few rows and 4 parameters, training R² actually tends to be *artificially high* (close to `1.0`).
- **Option D (Incorrect):** `len(model.coef_)` always equals the number of features (`3`), never the number of rows.

</details>

---

### 59. Question

Which statements about `y = mx` (no intercept, as in Notebook Cell 9–12) vs. `y = mx + c` (with intercept) are true? (Select all that apply)

- [ ] **A.** Setting `y = mx` forces the regression line to pass strictly through the origin `(0, 0)`.
- [ ] **B.** In `Linear_Regression.ipynb`, `x_vals` and `y_vals` were used with `y = mx` solely to simplify the manual gradient descent demonstration to 1 parameter (`m`).
- [ ] **C.** For real housing data where a line does not pass through `(0, 0)`, omitting the intercept `c` can bias the slope `m` and worsen residuals.
- [ ] **D.** `sklearn.linear_model.LinearRegression()` sets `c = 0` by default.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** When `x = 0`, `y = m(0) = 0`, anchoring the line at `(0, 0)`.
- **Option B (Correct):** `Notes.md` explicitly notes that Cell 9–12 use the simplified no-intercept form `y = mx` to illustrate gradient descent step-by-step.
- **Option C (Correct):** Forcing the line through `(0, 0)` when the true best-fit line has a non-zero intercept distorts the slope to compensate.
- **Option D (Incorrect):** `LinearRegression()` defaults to `fit_intercept=True`, learning `model.intercept_`.

</details>

---

### 60. Question

In `Linear_Regression.ipynb`, `df.corr()` reports `age_years` vs. `price_lakhs` = `-0.932230`. Yet in a naive bivariate plot, an analyst worries that negative correlation means `age_years` is useless. Is that true?

- [ ] **A.** Yes; only positive correlations (`> 0`) are useful for linear regression.
- [ ] **B.** No; `-0.932230` indicates a very strong linear relationship in the negative direction (older houses cost less), making `age_years` highly informative.
- [ ] **C.** Yes; `LinearRegression` raises a warning for negative correlations.
- [ ] **D.** No, because `df.corr()` squares correlations before printing them.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Correlation strength depends on `|r|` (magnitude close to `1`), not whether `r` is positive or negative.
- **Option B (Correct):** `r = -0.932` is nearly as strong as `+0.939` (`bedrooms`), simply indicating an inverse linear trend.
- **Option C (Incorrect):** Negative correlations and negative slopes are completely normal in regression.
- **Option D (Incorrect):** `df.corr()` outputs signed Pearson correlation coefficients in `[-1, 1]`.

</details>

---

### 61. Question

What happens if you train `LinearRegression()` on a training set where `y_train` happens to be constant (`[50, 50, 50, 50]`) for every training row?

- [ ] **A.** All learned feature coefficients in `model.coef_` become `0.0`, and `model.intercept_` equals `50.0`.
- [ ] **B.** `fit()` raises a `ZeroDivisionError`.
- [ ] **C.** `model.coef_` becomes `[1.0, 1.0, ...]` and `model.intercept_` becomes `0.0`.
- [ ] **D.** `predictions` on `X_test` will equal `X_test` unchanged.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** When target `y` never varies with `X`, the zero-residual solution sets every slope to `0.0` and `intercept_ = 50.0`, predicting `50.0` everywhere.
- **Option B (Incorrect):** OLS handles zero-variance targets cleanly without division-by-zero errors.
- **Option C (Incorrect):** Non-zero slopes would increase squared residuals whenever features vary.
- **Option D (Incorrect):** Predictions will be `50.0` for all test rows.

</details>

---

### 62. Question

Why does `Pre-Read.md` note that a linear model with `Test R² = 0.8728` and `Train R² = 0.8390` (where Test R² is slightly higher than Train R²) is still considered well-generalized rather than broken?

- [ ] **A.** Because Test R² is always mathematically guaranteed to exceed Train R²
- [ ] **B.** Because on small datasets (30 rows total, 9 test rows), random sampling variability can make the 9 test points happen to have slightly less noise than the 21 training points, while both scores show strong, balanced fit
- [ ] **C.** Because `r2_score` computes `1 - R²` on `X_test`
- [ ] **D.** Because `train_test_split` accidentally placed duplicates in `X_test`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Usually Train R² is slightly higher than Test R², though on small splits Test R² can occasionally be higher by chance.
- **Option B (Correct):** With only 9 test samples in Section E (`test_size=0.3` on 30 points), random Gaussian noise happens to align slightly closer to the line on the test split, and both R² values (~0.84 vs ~0.87) confirm balanced generalization.
- **Option C (Incorrect):** `r2_score(y_true, y_pred)` uses the exact same formula on train and test.
- **Option D (Incorrect):** `X_demo = np.linspace(0, 10, 30)` has 30 distinct points, so there are no duplicates.

</details>

---

### 63. Question

Which statements correctly describe how outliers affect `MAE`, `RMSE`, and the fitted OLS line? (Select all that apply)

- [ ] **A.** Adding one huge outlier to the training set pulls the OLS best-fit line toward the outlier because OLS minimizes squared residuals.
- [ ] **B.** Adding one huge outlier to the test set increases `RMSE` proportionally much more than `MAE`.
- [ ] **C.** Removing a data-entry typo outlier from `housing_sample.csv` can change `model.coef_` and `model.intercept_`.
- [ ] **D.** Outliers only affect `model.intercept_` and can never change `model.coef_`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Squared loss gives extreme weight to large deviations, pulling the fitted line.
- **Option B (Correct):** Squaring amplifies large test errors before averaging and taking the square root.
- **Option C (Correct):** OLS fits all training rows; removing an extreme point alters the optimal slopes and intercept.
- **Option D (Incorrect):** An outlier at high or low `x` exerts strong leverage on the slope `model.coef_` as well as the intercept.

</details>

---

### 64. Question

In `Pre-Read.md` Section A, `X_train` has 8 rows and `X_test` has 2 rows (`test_size=0.2` on 10 rows). Why is evaluating a model on only 2 test rows risky in real-world production projects?

- [ ] **A.** Two test rows provide too small a sample to reliably estimate generalization error or detect rare failure modes; variance across different `random_state` splits will be huge.
- [ ] **B.** `r2_score` returns `NaN` whenever `len(y_test) == 2`.
- [ ] **C.** `LinearRegression` cannot predict on fewer than 5 rows.
- [ ] **D.** `mean_absolute_error` divides by `n - 2`, causing division by zero.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** A 2-row test set is great for a compact teaching walkthrough, but in production, test metrics on just 2 samples fluctuate wildly depending on which 2 rows were sampled.
- **Option B (Incorrect):** `r2_score` requires `>= 2` samples (`2` is the minimum valid length, returning `0.9973` in Pre-Read Section C).
- **Option C (Incorrect):** `predict()` works on even a single sample `(1, n_features)`.
- **Option D (Incorrect):** MAE divides by `n` (`2`), not `n - 2`.

</details>

---

### 65. Question

Suppose you train a multiple linear regression model `price = 0.048 * sqft + 1.78 * bedrooms - 0.36 * age_years + 3.10`. A customer asks: "If we remodel and add 1 bedroom without changing total `sqft` or `age_years`, how much does the model predict price increases?" What is the exact answer?

- [ ] **A.** ₹0.048 lakh
- [ ] **B.** ₹1.78 lakh
- [ ] **C.** ₹3.10 lakh
- [ ] **D.** ₹4.88 lakh

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `0.048` is the coefficient for `sqft`, which is held constant.
- **Option B (Correct):** Holding `sqft` and `age_years` fixed and increasing `bedrooms` by `1` changes `price` by the `bedrooms` coefficient: `+1.78` lakh.
- **Option C (Incorrect):** `3.10` is the constant intercept `c`, which cancels out when taking the difference between 4 bedrooms and 3 bedrooms.
- **Option D (Incorrect):** Adding `3.10 + 1.78` double-counts the intercept.

</details>

---

### 66. Question

In a gradient descent implementation for `y = m * x` where all `x` and `y` values are positive, you initialize `m = 10.0` (much larger than the true optimal `m ≈ 1.12`). On the very first iteration, what will the sign of `gradient` and the direction of `m` update be?

- [ ] **A.** `gradient` will be negative, so `m` will increase above `10.0`.
- [ ] **B.** `gradient` will be positive, so `m = m - lr * gradient` will decrease `m` toward `1.12`.
- [ ] **C.** `gradient` will be `0.0`, so `m` stays stuck at `10.0`.
- [ ] **D.** `errors` will all be negative (`p - y < 0`).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Negative gradients occur when `m` is *below* the optimal value (like `m = 0`), not above it (`m = 10`).
- **Option B (Correct):** Because `m = 10.0` over-predicts `y`, `errors = p - y > 0`, and with `x > 0`, `gradient = (1/N) ∑(error * x) > 0`. Subtracting `lr * gradient` decreases `m` downward toward `1.12`.
- **Option C (Incorrect):** Gradient is `0` only at the minimum `m ≈ 1.12`.
- **Option D (Incorrect):** Over-prediction makes `p > y`, so `p - y > 0` (positive).

</details>

---

### 67. Question

Which situations would cause `sklearn.linear_model.LinearRegression().fit(X_train, y_train)` to raise an error? (Select all that apply)

- [ ] **A.** `X_train` is a 1D NumPy array of shape `(24,)` instead of 2D `(24, 1)`.
- [ ] **B.** `X_train` contains one `np.nan` missing value.
- [ ] **C.** `X_train` contains raw unencoded string values like `"2BHK"` in a column.
- [ ] **D.** `y_train` contains negative floating-point numbers.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Scikit-learn requires 2D `X` `(n_samples, n_features)` and raises a `ValueError` for 1D arrays.
- **Option B (Correct):** `LinearRegression` does not natively accept `NaN`s and raises a `ValueError`.
- **Option C (Correct):** Raw strings cannot be converted to float64 matrix entries and raise a `ValueError`.
- **Option D (Incorrect):** Negative floating-point targets are valid continuous outputs for linear regression.

</details>

---

### 68. Question

A data scientist notices that `df.corr()` in `housing_sample.csv` shows `sqft` vs. `price_lakhs = 0.998466`. If they build a simple linear regression using ONLY `sqft` instead of `[sqft, bedrooms, age_years]`, what is the most likely outcome?

- [ ] **A.** `R²` will drop to `0.0` because `LinearRegression` needs at least 3 features.
- [ ] **B.** The single-feature model will already explain over 99% of the variance in `price_lakhs`, though adding `bedrooms` and `age_years` may refine predictions slightly.
- [ ] **C.** `sqft` coefficient will become negative.
- [ ] **D.** `MSE` will become negative.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Simple linear regression works with 1 feature, and `r = 0.998466` implies `R² ≈ r² ≈ 0.9969`.
- **Option B (Correct):** With Pearson correlation `0.9985` against `price_lakhs`, `sqft` alone captures ~99.7% of price variance!
- **Option C (Incorrect):** Positive correlation `0.9985` guarantees a positive slope in simple linear regression.
- **Option D (Incorrect):** `MSE` is an average of squared numbers and is always `≥ 0`.

</details>

---

### 69. Question

Suppose you plot `y_true` vs. `y_pred` on a test set and see every point lying almost exactly on the `45°` diagonal line `y_pred = y_true`, except for one point at `(y_true=120, y_pred=60)`. Which metric will immediately jump disproportionately due to that single point?

- [ ] **A.** `df.isnull().sum()`
- [ ] **B.** `MSE` (and `RMSE`), far more than `MAE`
- [ ] **C.** `model.intercept_`
- [ ] **D.** `len(y_test)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Missing value count is unrelated to prediction residuals.
- **Option B (Correct):** The residual `60` adds `60` to the absolute-error sum (`MAE`), whereas it adds `60² = 3,600` to the squared-error sum (`MSE`), causing `MSE` and `RMSE` to spike sharply relative to `MAE`.
- **Option C (Incorrect):** Evaluating predictions on `y_test` does not alter the already-fitted `model.intercept_`.
- **Option D (Incorrect):** Sample count `len(y_test)` is unchanged by error magnitudes.

</details>

---

### 70. Question

Which statements about `R²` (Coefficient of Determination) are true? (Select all that apply)

- [ ] **A.** `R²` has an upper bound of `1.0` (achieved only when every prediction exactly equals actual `y`).
- [ ] **B.** `R²` has no lower bound; on poor or severely overfit test models, it can be arbitrarily negative (e.g., `-2628.84`).
- [ ] **C.** Adding `100` to every `y` value and every `ŷ` value leaves `R²` unchanged, because both `SSR` and `SST` depend on differences.
- [ ] **D.** `R² = 0.95` means `95%` of test rows have zero error (`y_pred == y_true`).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Since `SSR ≥ 0` and `SST > 0`, `R² = 1 - SSR/SST ≤ 1.0`, reaching `1.0` when `SSR = 0`.
- **Option B (Correct):** `Pre-Read.md` explicitly warns that `R²` is not bounded below by `0`, illustrating `Test R² = -2628.8438`.
- **Option C (Correct):** Shifting both `y` and `ŷ` by `+100` shifts `ȳ` by `+100`, leaving `(y - ŷ)` and `(y - ȳ)` identical.
- **Option D (Incorrect):** `R² = 0.95` means 95% of the target's *variance* is explained by the model, not that 95% of rows have zero error.

</details>

---

### 71. Question

Consider Cells 7 and 8 from `Linear_Regression.ipynb`:

```python
x = [1, 2, 3]
y = [10, 20, 30]

print(zip(x, y))
list(zip(x, y))
```

What are the exact outputs of `print(zip(x, y))` and `list(zip(x, y))`?

- [ ] **A.** Both output `[(1, 10), (2, 20), (3, 30)]`.
- [ ] **B.** `print(zip(x, y))` prints a `<zip object at 0x...>` memory representation, while `list(zip(x, y))` evaluates to `[(1, 10), (2, 20), (3, 30)]`.
- [ ] **C.** `print(zip(x, y))` prints `[11, 22, 33]`, while `list(zip(x, y))` prints `[[1, 2, 3], [10, 20, 30]]`.
- [ ] **D.** `zip(x, y)` raises a `TypeError` because lists cannot be zipped directly.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** In Python 3, `zip()` returns a lazy iterator object, not a materialized list.
- **Option B (Correct):** Matches Cells 7 and 8 of `Linear_Regression.ipynb`: Cell 7 prints `<zip object at 0x7dadbd84acc0>`, and Cell 8 converts it with `list(...)` to `[(1, 10), (2, 20), (3, 30)]`.
- **Option C (Incorrect):** `zip()` pairs elements into tuples; it never sums them or nests the original lists.
- **Option D (Incorrect):** Lists are iterables and work directly with `zip()`.

</details>

---

### 72. Question

Inspect Cell 9 of `Linear_Regression.ipynb`:

```python
x_vals = [2,4,6,8,10,12,13,14,15,16,17,18]
y_vals = [3,5,7,9,10,12,13,15,17,19,20,21]
m = 0
learning_rate = 0.01
for step in range(1):
  predictions = [m*x for x in x_vals]
  errors = [p-y for p,y in zip(predictions,y_vals)]
  gradients = sum(e*x for e,x in zip(errors,x_vals))/len(x_vals)
  m = m - (learning_rate * gradients)
  print(m)
```

What does `print(m)` output at the end of this single iteration?

- [ ] **A.** `-170.0`
- [ ] **B.** `1.7`
- [ ] **C.** `0.8174`
- [ ] **D.** `-1.7`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `-170.0` is the value of `gradients`, before multiplying by `-learning_rate`.
- **Option B (Correct):** When `m = 0`, `predictions` are all `0`, `errors` equal `-y_vals`, `gradients = -2040 / 12 = -170.0`, and `m = 0 - (0.01 * -170.0) = 1.7`.
- **Option C (Incorrect):** `0.81741666...` is the value of `m` after Step 2 (Cell 10), not Step 1.
- **Option D (Incorrect):** Subtracting a negative gradient produces `+1.7`, not `-1.7`.

</details>

---

### 73. Question

Inspect Cell 11 of `Linear_Regression.ipynb`:

```python
m = 0
learning_rate = 0.01
for step in range(2):
  predictions = [m*x for x in x_vals]
  errors = [p-y for p,y in zip(predictions,y_vals)]
  gradients = sum(e*x for e,x in zip(errors,x_vals))/len(x_vals)
  m = m - (gradients)
  print(m)
```

Notice that `learning_rate` was accidentally omitted from `m = m - (gradients)`. What happens across the two printed steps?

- [ ] **A.** `m` converges immediately to `1.1190` in 2 steps.
- [ ] **B.** `m` jumps to `170.0` on step 1 and explodes to `-25485.8333...` on step 2 (severe divergence).
- [ ] **C.** `m` stays at `0` because `learning_rate` was unused.
- [ ] **D.** Python raises a `NameError` because `learning_rate` is unused.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Without scaling down by `learning_rate`, the update overshoots massively instead of converging.
- **Option B (Correct):** Omitting `learning_rate` is equivalent to `lr = 1.0`. Step 1 gives `m = 0 - (-170.0) = 170.0`, and Step 2 gives `gradient = 25655.8333...`, resulting in `m = 170.0 - 25655.8333... = -25485.8333...`.
- **Option C (Incorrect):** Unused variables do not stop `m = m - gradients` from updating `m`.
- **Option D (Incorrect):** Defining a variable without referencing it later is valid Python and never raises a `NameError`.

</details>

---

### 74. Question

Inspect Cells 18–20 of `Linear_Regression.ipynb`:

```python
df.info()
df.isnull().sum()
df['bedrooms'].value_counts()
```

Based on the notebook's `housing_sample.csv` outputs, which statements are accurate? (Select all that apply)

- [ ] **A.** `df` has `30` rows (`RangeIndex: 30 entries, 0 to 29`) and `4` `int64` columns.
- [ ] **B.** `df.isnull().sum()` returns `0` missing values for all four columns.
- [ ] **C.** `df['bedrooms'].value_counts()` shows `4` bedrooms appears `12` times, `3` appears `10` times, and `2` appears `8` times.
- [ ] **D.** `df.info()` modifies `df` in place by dropping rows with missing values.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Cell 18 output explicitly shows 30 entries (`0 to 29`) and 4 columns all typed `int64`.
- **Option B (Correct):** Cell 19 output shows `0` for `sqft`, `bedrooms`, `age_years`, and `price_lakhs`.
- **Option C (Correct):** Cell 20 output shows `4: 12`, `3: 10`, `2: 8` (summing to 30 rows).
- **Option D (Incorrect):** `df.info()` only prints metadata; it never drops rows or modifies `df`.

</details>

---

### 75. Question

Consider Cells 27–33 of `Linear_Regression.ipynb`:

```python
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=45)
model = LinearRegression()
model.fit(X_train, y_train)
predictions = model.predict(X_test)
```

If `X` has shape `(30, 3)`, what are the shapes of `X_train`, `X_test`, `model.coef_`, and `predictions`?

- [ ] **A.** `X_train: (24, 3)`, `X_test: (6, 3)`, `model.coef_: (3,)`, `predictions: (6,)`
- [ ] **B.** `X_train: (6, 3)`, `X_test: (24, 3)`, `model.coef_: (24,)`, `predictions: (24,)`
- [ ] **C.** `X_train: (24, 4)`, `X_test: (6, 4)`, `model.coef_: (4,)`, `predictions: (6, 1)`
- [ ] **D.** `X_train: (24, 3)`, `X_test: (6, 3)`, `model.coef_: (1, 3)`, `predictions: (6, 3)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `0.2 × 30 = 6` rows go to `X_test`/`y_test`, leaving `24` rows in `X_train`/`y_train`. With 3 features and 1D target `y`, `model.coef_` is a 1D array of shape `(3,)` and `predictions` has shape `(6,)`.
- **Option B (Incorrect):** `test_size=0.2` assigns 20% (6 rows) to test, not 24.
- **Option C (Incorrect):** `X` has 3 feature columns (`sqft`, `bedrooms`, `age_years`), not 4.
- **Option D (Incorrect):** For single-target regression (`y` 1D), `model.coef_` has shape `(3,)` and `predictions` has shape `(6,)`, not `(6, 3)`.

</details>

---
### 76. Question

Inspect Cell 33 of `Linear_Regression.ipynb`:

```python
for feature, coef in zip(X.columns, model.coef_):
    print(f"{feature}:{coef}")
print(f"Intercept:{model.intercept_}")
```

What does this snippet output on the notebook's housing dataset (`test_size=0.2, random_state=45`)?

- [ ] **A.** `sqft` has a positive coefficient (`~0.0482`), `bedrooms` is positive (`~1.7766`), `age_years` is negative (`~-0.3601`), and `Intercept` is `~3.0979`.
- [ ] **B.** `sqft`, `bedrooms`, and `age_years` all have negative coefficients because house prices decrease with size.
- [ ] **C.** `model.coef_` is a dictionary mapping column names to weights.
- [ ] **D.** `Intercept` prints a list of 3 numbers, one per feature.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Cell 33 prints `sqft:0.04818484575585809`, `bedrooms:1.7765746675848892`, `age_years:-0.36012532257698404`, and `Intercept:3.097934750527898`.
- **Option B (Incorrect):** Larger `sqft` and more `bedrooms` increase predicted price (positive coefficients), while older `age_years` decreases predicted price (negative coefficient).
- **Option C (Incorrect):** `model.coef_` is a 1D NumPy array, which is why `zip(X.columns, model.coef_)` pairs feature names with values.
- **Option D (Incorrect):** `model.intercept_` is a single scalar float (`3.0979...`).

</details>

---

### 77. Question

Look at Cell 34 (a code cell) in `Linear_Regression.ipynb`:

```python
y=0.04818484575585809(sqft)+1.7765746675848892(bedrooms)-0.36012532257698404(age_years) +3.097934750527898
```

If a student attempts to execute Cell 34 directly in Python as written, what happens?

- [ ] **A.** It stores the predicted house price in `y`.
- [ ] **B.** Python raises a `TypeError` (`'float' object is not callable`) because implicit multiplication like `0.048...(sqft)` is treated as a function call without `*`.
- [ ] **C.** Python automatically evaluates it as a symbolic equation using NumPy.
- [ ] **D.** It updates `model.coef_` inside the fitted `LinearRegression` object.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Without explicit `*` operators, Python does not multiply `0.04818484575585809` by `sqft`.
- **Option B (Correct):** Writing `float_literal(variable)` in Python attempts to call the float as a function, raising `TypeError: 'float' object is not callable`. The cell was left unexecuted as a mathematical display note.
- **Option C (Incorrect):** Python has no implicit multiplication syntax for numbers followed by parentheses.
- **Option D (Incorrect):** Assigning to `y` never mutates `model.coef_`.

</details>

---

### 78. Question

Consider Cells 37–41 of `Linear_Regression.ipynb`:

```python
mae = mean_absolute_error(y_test, predictions)       # 1.7405036447310092
mse = mean_squared_error(y_test, predictions)        # 4.149406176237142
rmse = np.sqrt(mean_squared_error(y_test, predictions)) # 2.037009125221864
```

Which statements accurately explain these three lines of code? (Select all that apply)

- [ ] **A.** `mean_squared_error(y_test, predictions)` returns `MSE` in `(lakhs)²` units.
- [ ] **B.** `np.sqrt(...)` converts `MSE` (`4.1494`) back into original `price_lakhs` units (`~2.0370` lakhs).
- [ ] **C.** Passing `(predictions, y_test)` instead of `(y_test, predictions)` to `mean_absolute_error` or `mean_squared_error` produces the exact same numerical value.
- [ ] **D.** `rmse` is smaller than `mae` here because squaring errors shrinks them.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `MSE` averages squared residuals `(y - ŷ)²`, so its units are squared target units.
- **Option B (Correct):** Taking the square root of `4.1494` yields `2.0370` lakhs, restoring the original target unit.
- **Option C (Correct):** Because `|a - b| = |b - a|` and `(a - b)² = (b - a)²`, both `MAE` and `MSE` are symmetric in their two arguments (unlike `r2_score`, which is NOT symmetric!).
- **Option D (Incorrect):** Here `rmse = 2.0370 > mae = 1.7405`; `RMSE ≥ MAE` always holds mathematically.

</details>

---

### 79. Question

Inspect the following `r2_score` bug:

```python
from sklearn.metrics import r2_score
score_correct = r2_score(y_test, y_pred_test)
score_swapped = r2_score(y_pred_test, y_test)
```

Why does `score_swapped` NOT necessarily equal `score_correct`?

- [ ] **A.** Because `r2_score` divides `SSR` by `SST = ∑(y_true - mean(y_true))²`, so swapping `y_true` and `y_pred` changes the denominator (`∑(y_pred - mean(y_pred))²`).
- [ ] **B.** Because `r2_score` computes `MAE` when arguments are swapped.
- [ ] **C.** Because `r2_score` raises a `ValueError` whenever `y_pred_test` is passed first.
- [ ] **D.** Actually, `r2_score` is symmetric, so `score_swapped == score_correct` always.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `r2_score(y_true, y_pred)` normalizes `SSR` by the variance of its first argument (`y_true`). Passing `y_pred` first changes the baseline denominator `SST` and gives the wrong R² value.
- **Option B (Incorrect):** `r2_score` still computes `1 - SSR/SST`, never `MAE`.
- **Option C (Incorrect):** Python/scikit-learn has no way to tell which 1D numeric array was `y_true` vs `y_pred`, so it runs silently and returns an incorrect number.
- **Option D (Incorrect):** Unlike `MAE` and `MSE`, `R²` is asymmetric in `(y_true, y_pred)` unless `var(y_true) == var(y_pred)`.

</details>

---

### 80. Question

Consider the following code from `Pre-Read.md` Section E:

```python
from sklearn.preprocessing import PolynomialFeatures
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import LinearRegression

np.random.seed(0)
X_demo = np.linspace(0, 10, 30).reshape(-1, 1)
y_demo = 2 * X_demo.ravel() + 3 + np.random.normal(0, 2, size=30)
X_tr, X_te, y_tr, y_te = train_test_split(X_demo, y_demo, test_size=0.3, random_state=0)

poly_model = make_pipeline(PolynomialFeatures(degree=15), LinearRegression())
poly_model.fit(X_tr, y_tr)
```

What is the shape of the transformed feature matrix produced by `PolynomialFeatures(degree=15)` when given `X_tr` of shape `(21, 1)`?

- [ ] **A.** `(21, 15)`
- [ ] **B.** `(21, 16)`
- [ ] **C.** `(9, 15)`
- [ ] **D.** `(30, 16)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** By default, `PolynomialFeatures` has `include_bias=True`, which adds an `x⁰ = 1` column alongside `x¹, x², ..., x¹⁵`.
- **Option B (Correct):** With `degree=15` and `include_bias=True` (the default), 1 input feature expands to `1 + 15 = 16` columns, giving shape `(21, 16)`.
- **Option C (Incorrect):** `9` is the row count of `X_te`, not `X_tr` (`21`).
- **Option D (Incorrect):** `30` is the total dataset size before `train_test_split`.

</details>

---

### 81. Question

A developer runs the following code before calling `.fit()`:

```python
from sklearn.linear_model import LinearRegression
model = LinearRegression()
print(model.coef_)
```

What happens when `print(model.coef_)` executes?

- [ ] **A.** It prints `[0.0]`.
- [ ] **B.** It prints `None`.
- [ ] **C.** It raises an `AttributeError` (`'LinearRegression' object has no attribute 'coef_'`), because trailing-underscore fitted attributes are only created during `.fit()`.
- [ ] **D.** It automatically calls `.fit()` on an empty array.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Unfitted scikit-learn estimators do not pre-initialize `coef_` to zeros.
- **Option B (Incorrect):** `coef_` does not exist at all until `fit()` finishes.
- **Option C (Correct):** In scikit-learn, attributes ending with a trailing underscore (`coef_`, `intercept_`) are learned parameters created only after `.fit()` runs; accessing them beforehand raises `AttributeError`.
- **Option D (Incorrect):** Accessing an attribute never triggers `.fit()`.

</details>

---

### 82. Question

Look at the following attempt to train simple linear regression on `housing_sample.csv` (`30` rows):

```python
X_single = df['sqft']
y = df['price_lakhs']
model = LinearRegression()
model.fit(X_single, y)
```

Why does `model.fit(X_single, y)` fail, and which fixes resolve it? (Select all that apply)

- [ ] **A.** `df['sqft']` is a 1D Pandas `Series` of shape `(30,)`, whereas `fit()` requires a 2D array/DataFrame `(n_samples, n_features)`.
- [ ] **B.** Changing `df['sqft']` to `df[['sqft']]` (double brackets) creates a 2D DataFrame of shape `(30, 1)`, fixing the error.
- [ ] **C.** Calling `df['sqft'].values.reshape(-1, 1)` creates a 2D NumPy array of shape `(30, 1)`, fixing the error.
- [ ] **D.** Changing `y = df['price_lakhs']` to `y = df[['price_lakhs']]` alone fixes the `X_single` error.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Passing a 1D `Series` raises `ValueError: Expected 2D array, got 1D array instead`.
- **Option B (Correct):** Double brackets `df[['sqft']]` select a single-column DataFrame of shape `(30, 1)`, which `fit()` accepts.
- **Option C (Correct):** `.values.reshape(-1, 1)` reshapes the 1D array into `(30, 1)`, which is the NumPy fix highlighted in `Notes.md`.
- **Option D (Incorrect):** Reshaping `y` does not fix the 1D `X_single`.

</details>

---

### 83. Question

Inspect Cell 10 of `Linear_Regression.ipynb`:

```python
x_vals = [2,4,6,8,10,12,13,14,15,16,17,18]
y_vals = [3,5,7,9,10,12,13,15,17,19,20,21]
m = 0
learning_rate = 0.01
for step in range(2):
  predictions = [m*x for x in x_vals]
  errors = [p-y for p,y in zip(predictions,y_vals)]
  gradients = sum(e*x for e,x in zip(errors,x_vals))/len(x_vals)
  m = m - (learning_rate*gradients)
```

After `step = 0` sets `m = 1.7`, what is the first element of `predictions` and `errors` during `step = 1` (the second iteration)?

- [ ] **A.** `predictions[0] = 3.4`, `errors[0] = 0.4`
- [ ] **B.** `predictions[0] = 0.0`, `errors[0] = -3.0`
- [ ] **C.** `predictions[0] = 2.24`, `errors[0] = -0.76`
- [ ] **D.** `predictions[0] = 1.7`, `errors[0] = -1.3`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** At the start of `step = 1`, `m = 1.7` and `x_vals[0] = 2`, `y_vals[0] = 3`. Thus `predictions[0] = 1.7 × 2 = 3.4` and `errors[0] = 3.4 - 3 = 0.4` (matching Cell 10's printed output).
- **Option B (Incorrect):** `0.0` and `-3` are from `step = 0` when `m = 0`.
- **Option C (Incorrect):** `2.24` is `2 × 1.12` from Cell 6, using the converged slope.
- **Option D (Incorrect):** `1.7` is `m`, not `m × x_vals[0]`.

</details>

---

### 84. Question

Consider Cell 12 of `Linear_Regression.ipynb`:

```python
m = 0
learning_rate = 0.01
for step in range(1000):
  predictions = [m*x for x in x_vals]
  errors = [p-y for p,y in zip(predictions,y_vals)]
  gradients = sum(e*x for e,x in zip(errors,x_vals))/len(x_vals)
  m = m - (learning_rate*gradients)
  print(m)
```

Which statements accurately describe the trajectory of `m` across the 1,000 iterations? (Select all that apply)

- [ ] **A.** `m` oscillates smoothly around the optimum with shrinking swings: `0 -> 1.7 -> 0.8174 -> 1.2756 -> 1.0377 -> ...`
- [ ] **B.** `m` stabilizes around `1.1190345584201862` well before step 1,000.
- [ ] **C.** The exact closed-form no-intercept optimum `∑(x·y) / ∑(x²)` equals `~1.1190345584201864`.
- [ ] **D.** `m` diverges to `+∞` after iteration 500 because `learning_rate = 0.01` is too large.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Cell 12's printed output shows damped oscillation (`1.7`, `0.8174`, `1.2756`, `1.0377`, `1.1612`, ...) steadily narrowing in on `1.11903...`.
- **Option B (Correct):** By around iteration 50, `m` has already converged to 15+ decimal places (`1.1190345584201862`).
- **Option C (Correct):** Setting `gradient = (1/N) ∑(m*x - y)*x = 0` yields `m* = ∑(x·y) / ∑(x²) ≈ 1.1190345584201864`.
- **Option D (Incorrect):** `learning_rate = 0.01` is below the stability threshold here and converges cleanly.

</details>

---

### 85. Question

In `Linear_Regression.ipynb` Cell 16 (`df.describe()`), the summary table shows `count = 30.0` for all 4 columns (`sqft`, `bedrooms`, `age_years`, `price_lakhs`) and `mean` of `price_lakhs = 81.0`, `min = 38.0`, `max = 130.0`. What does `count = 30.0` for every column tell you right away?

- [ ] **A.** All 30 rows have non-null numeric entries in every column.
- [ ] **B.** Every column has 30 distinct unique values.
- [ ] **C.** The model was trained with `30` iterations of gradient descent.
- [ ] **D.** `test_size` was set to `0.30`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `df.describe()` counts non-null values per numeric column; `30.0` matching the 30-row `RangeIndex` confirms zero missing values.
- **Option B (Incorrect):** `bedrooms` only has 3 distinct values (`2, 3, 4`), yet its non-null `count` is `30.0`.
- **Option C (Incorrect):** `count` reflects DataFrame rows, not GD steps.
- **Option D (Incorrect):** `df.describe()` runs on the full DataFrame before splitting.

</details>

---

### 86. Question

In `Linear_Regression.ipynb` Cell 20, `df['bedrooms'].value_counts()` outputs `4: 12`, `3: 10`, `2: 8`. How many rows in `housing_sample.csv` have 3 or fewer bedrooms? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `18`

#### Explanations:
- From Cell 20: houses with `3` bedrooms = `10`, and houses with `2` bedrooms = `8`.
- There are no houses with `0` or `1` bedroom (`min = 2` in `df.describe()`).
- Total rows with `≤ 3` bedrooms = `10 + 8 = 18` (and remaining `12` have `4` bedrooms, `18 + 12 = 30`).

</details>

---

### 87. Question

Inspect this prediction snippet from `Pre-Read.md` Section A:

```python
X = data[["Area_sqft", "Bedrooms"]]
y = data["Price_lakh"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = LinearRegression()
model.fit(X_train, y_train)
```

Suppose you now want to predict the price of a single new house with `Area_sqft = 1600` and `Bedrooms = 3`. Which calls execute cleanly without shape or feature-name warnings/errors? (Select all that apply)

- [ ] **A.** `model.predict(pd.DataFrame({"Area_sqft": [1600], "Bedrooms": [3]}))`
- [ ] **B.** `model.predict([[1600, 3]])`
- [ ] **C.** `model.predict([1600, 3])`
- [ ] **D.** `model.predict(pd.DataFrame({"Bedrooms": [3], "Area_sqft": [1600]}))`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** Passing a 2D DataFrame with the exact same column names in the exact same order (`["Area_sqft", "Bedrooms"]`) works cleanly with zero warnings or errors.
- **Option B (Correct):** `[[1600, 3]]` is a 2D list of shape `(1, 2)` in matching feature order, which executes cleanly (at most raising a minor `UserWarning` about missing feature names when fit on a DataFrame, never an error).
- **Option C (Incorrect):** `[1600, 3]` is 1D and raises `ValueError: Expected 2D array, got 1D array instead`.
- **Option D (Incorrect):** Swapping the column order (`Bedrooms` before `Area_sqft`) raises a `ValueError` in modern scikit-learn because feature names do not match the order seen during `fit()`.

</details>

---

### 88. Question

Look at the following bug in a student's regression script:

```python
from sklearn.metrics import mean_squared_error
import numpy as np

mse = mean_squared_error(y_test, predictions)
rmse_wrong = mean_squared_error(y_test, predictions) ** 2
```

What mistake did the student make in computing `rmse_wrong`?

- [ ] **A.** They squared `MSE` (`MSE²`) instead of taking the square root (`np.sqrt(MSE)` or `MSE ** 0.5`).
- [ ] **B.** They forgot that `mean_squared_error` already returns `RMSE`.
- [ ] **C.** They passed `y_test` before `predictions`.
- [ ] **D.** Python does not support `**` on floats.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `RMSE = √MSE = MSE ** 0.5`. Raising `MSE` to the power `2` squares the squared error into `(units)⁴` instead of returning original units!
- **Option B (Incorrect):** `mean_squared_error` returns `MSE` by default, not `RMSE`.
- **Option C (Incorrect):** `y_test` before `predictions` is the standard argument order.
- **Option D (Incorrect):** `**` works on floats; the exponent `2` vs `0.5` is the bug.

</details>

---

### 89. Question

Consider `Linear_Regression.ipynb` Cell 32:

```python
print(predictions)
print(y_test.values)
```

Output:
```rust
[125.12761259  51.12304165  72.28518959  42.81493881  34.86696131  69.15569665]
[128  50  72  45  38  70]
```

Based on these two arrays, which test sample index (0 to 5 in the printed order) has the largest absolute error?

- [ ] **A.** Index `0` (`|128 - 125.13| ≈ 2.87`)
- [ ] **B.** Index `2` (`|72 - 72.29| ≈ 0.29`)
- [ ] **C.** Index `4` (`|38 - 34.87| ≈ 3.13`)
- [ ] **D.** Index `5` (`|70 - 69.16| ≈ 0.84`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `|128 - 125.1276| = 2.8724`.
- **Option B (Incorrect):** `|72 - 72.2852| = 0.2852` (the smallest error).
- **Option C (Correct):** `|38 - 34.8670| = 3.1330`, which is the largest absolute error among all 6 test points (`2.87, 1.12, 0.29, 2.19, 3.13, 0.84`).
- **Option D (Incorrect):** `|70 - 69.1557| = 0.8443`.

</details>

---

### 90. Question

What is the purpose of `y_test.values` in `print(y_test.values)` (Cell 32 of `Linear_Regression.ipynb`)?

- [ ] **A.** It converts the Pandas `Series` `y_test` into a raw NumPy array without the row index labels, making side-by-side comparison with the NumPy array `predictions` clean.
- [ ] **B.** It sorts `y_test` from smallest to largest.
- [ ] **C.** It rounds every number in `y_test` to 2 decimal places.
- [ ] **D.** It computes the sum of `y_test`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Printing `y_test` directly prints original DataFrame index labels alongside each value vertically; `.values` extracts the underlying 1D NumPy array so it prints cleanly inline below `predictions`.
- **Option B (Incorrect):** `.values` preserves the exact existing order of `y_test`.
- **Option C (Incorrect):** `.values` performs no rounding.
- **Option D (Incorrect):** `.values` returns the array elements, not their sum.

</details>

---

### 91. Question

Inspect this code attempting to inspect `df.corr()`:

```python
df = pd.DataFrame({
    "sqft": [800, 1200, 1500],
    "city": ["Pune", "Delhi", "Pune"],
    "price": [40, 65, 78]
})
df.corr()
```

What happens in modern Pandas (`>= 2.0`) when running `df.corr()` on a DataFrame containing the string column `"city"`?

- [ ] **A.** It raises a `ValueError` (`could not convert string to float: 'Pune'`) unless `numeric_only=True` is passed or `"city"` is excluded/encoded first.
- [ ] **B.** It automatically one-hot encodes `"city"` and returns a `4 × 4` correlation matrix.
- [ ] **C.** It replaces `"Pune"` and `"Delhi"` with their lengths (`4` and `5`).
- [ ] **D.** It sets the correlation of `"city"` with `"price"` to `1.0`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In Pandas 2.x, `df.corr()` defaults to `numeric_only=False` and fails on non-numeric string columns (`ValueError`), which is why `Notes.md` stresses encoding categorical columns or inspecting numeric columns (`df.corr(numeric_only=True)`).
- **Option B (Incorrect):** `df.corr()` never performs one-hot encoding.
- **Option C (Incorrect):** String lengths are not used for correlation.
- **Option D (Incorrect):** No correlation is computed for string columns.

</details>

---

### 92. Question

Look at the following gradient descent loop where `m` is updated using `zip(errors, x_vals)`:

```python
x_vals = [1, 2, 3, 4]
y_vals = [2, 4, 6, 8]
m = 0
lr = 0.1
for _ in range(1):
    preds = [m * x for x in x_vals]
    errs = [p - y for p, y in zip(preds, y_vals)]
    grad = sum(e * x for e, x in zip(errs, x_vals)) / len(x_vals)
    m = m - lr * grad
print(round(m, 4))
```

What exact value does `print(round(m, 4))` display? (Enter a number rounded to 2 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `1.5`

#### Explanations:
- At `m = 0`, `preds = [0, 0, 0, 0]`, so `errs = [-2, -4, -6, -8]`.
- `e * x` values: `(-2)(1) = -2`, `(-4)(2) = -8`, `(-6)(3) = -18`, `(-8)(4) = -32`.
- Sum of `e * x` = `-2 - 8 - 18 - 32 = -60`.
- `grad = -60 / 4 = -15.0`.
- `m = 0 - 0.1 × (-15.0) = 1.5`.

</details>

---

### 93. Question

Consider `Pre-Read.md` Section D:

```python
residuals_train = np.round(y_train.values - y_pred_train, 2)
print("Train Residuals:", residuals_train)
# Output: [-1.01  0.47  0.1   0.12  0.2  -0.15 -0.3   0.57]
```

Which statements about `residuals_train` are true? (Select all that apply)

- [ ] **A.** The sum of the rounded residuals shown (`-1.01 + 0.47 + 0.1 + 0.12 + 0.2 - 0.15 - 0.3 + 0.57`) equals `0.00`.
- [ ] **B.** Positive residuals (`0.47`, `0.57`, etc.) correspond to training houses where the actual price exceeded the predicted price.
- [ ] **C.** Negative residuals (`-1.01`, `-0.15`, `-0.30`) correspond to training houses where the model predicted higher than actual price.
- [ ] **D.** Having a sum of `0.00` proves the model has `Test R² = 1.0000`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `-1.01 + 0.47 + 0.10 + 0.12 + 0.20 - 0.15 - 0.30 + 0.57 = 0.00` (OLS with an intercept forces unrounded training residuals to sum to exact `0`).
- **Option B (Correct):** With `e = y_train - y_pred_train`, `e > 0` means `y_train > y_pred_train`.
- **Option C (Correct):** `e < 0` means `y_train < y_pred_train` (model over-predicted).
- **Option D (Incorrect):** The training residual sum is `0` for *every* OLS model with an intercept, regardless of `Test R²`.

</details>

---

### 94. Question

Inspect the following `Pipeline` snippet:

```python
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression

pipe = make_pipeline(PolynomialFeatures(degree=3), LinearRegression())
pipe.fit(X_tr, y_tr)
```

How do you inspect the learned coefficients of the `LinearRegression` step inside `pipe`?

- [ ] **A.** `pipe.coef_`
- [ ] **B.** `pipe.named_steps['linearregression'].coef_` (or `pipe[-1].coef_`)
- [ ] **C.** `pipe.steps[0].coef_`
- [ ] **D.** `PolynomialFeatures.coef_`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** A `Pipeline` does not expose `.coef_` directly at the top level; calling `pipe.coef_` raises `AttributeError`.
- **Option B (Correct):** `make_pipeline` automatically names steps using lowercase class names (`'polynomialfeatures'`, `'linearregression'`), so `pipe.named_steps['linearregression'].coef_` or `pipe[-1].coef_` accesses the fitted regressor's coefficients.
- **Option C (Incorrect):** `pipe.steps[0]` is a tuple `('polynomialfeatures', PolynomialFeatures(...))`, not the regression model.
- **Option D (Incorrect):** `PolynomialFeatures` is a transformer class with no `coef_` attribute.

</details>

---

### 95. Question

Look at the following snippet using `train_test_split`:

```python
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=10)
```

Which statements are guaranteed to hold? (Select all that apply)

- [ ] **A.** `len(X_train) == len(y_train)` and `len(X_test) == len(y_test)`.
- [ ] **B.** Every row index in `X_train` matches the exact same row index in `y_train`.
- [ ] **C.** Running the same code again with `random_state=10` produces the exact same `X_train`, `X_test`, `y_train`, `y_test`.
- [ ] **D.** `X_train` and `X_test` share overlapping rows so both sets can verify consistency.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `train_test_split` partitions `X` and `y` in lockstep, preserving matching lengths.
- **Option B (Correct):** Feature rows and target entries stay paired by index.
- **Option C (Correct):** Fixed `random_state` guarantees deterministic, reproducible splits.
- **Option D (Incorrect):** Train and test sets are strictly disjoint (mutually exclusive) to prevent data leakage.

</details>

---

### 96. Question

A student tries to train `LinearRegression` with `fit_intercept=False`:

```python
model_no_int = LinearRegression(fit_intercept=False)
model_no_int.fit(X_train, y_train)
print(model_no_int.intercept_)
```

What does `print(model_no_int.intercept_)` output?

- [ ] **A.** `None`
- [ ] **B.** `0.0`
- [ ] **C.** Raises `AttributeError`
- [ ] **D.** `3.0979`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Scikit-learn sets `intercept_` to the scalar float `0.0`, not `None`.
- **Option B (Correct):** When `fit_intercept=False`, the model fits `ŷ = w₁x₁ + ... + wₚxₚ` through the origin and sets `model_no_int.intercept_ = 0.0`.
- **Option C (Incorrect):** `intercept_` still exists after `fit()`.
- **Option D (Incorrect):** `3.0979` is only learned when `fit_intercept=True`.

</details>

---

### 97. Question

Inspect this gradient descent code snippet where `x_vals` and `y_vals` are lists of length `5`:

```python
x_vals = [1, 2, 3, 4, 5]
y_vals = [2, 4, 6, 8, 10]
m = 2.0
predictions = [m * x for x in x_vals]
errors = [p - y for p, y in zip(predictions, y_vals)]
gradient = sum(e * x for e, x in zip(errors, x_vals)) / len(x_vals)
m_new = m - 0.01 * gradient
```

What are `gradient` and `m_new` after executing this snippet?

- [ ] **A.** `gradient = 0.0`, `m_new = 2.0`
- [ ] **B.** `gradient = 2.0`, `m_new = 1.98`
- [ ] **C.** `gradient = -2.0`, `m_new = 2.02`
- [ ] **D.** `gradient = 11.0`, `m_new = 1.89`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** At `m = 2.0`, `predictions = [2, 4, 6, 8, 10] = y_vals`, so `errors = [0, 0, 0, 0, 0]`, `gradient = 0.0`, and `m_new = 2.0 - 0.01 × 0.0 = 2.0` (the gradient is zero at the exact global minimum!).
- **Option B (Incorrect):** Errors are zero, not positive.
- **Option C (Incorrect):** Errors are zero, not negative.
- **Option D (Incorrect):** `11.0` is `(1² + 2² + 3² + 4² + 5²) / 5`, which is not multiplied by zero errors.

</details>

---

### 98. Question

Look at the following Pandas EDA sequence from `Linear_Regression.ipynb`:

```python
df = pd.read_csv('/content/housing_sample.csv')
print(df.corr()['price_lakhs'].sort_values(ascending=False))
```

Based on Cell 17 of `Linear_Regression.ipynb`, in what order from top to bottom will the four columns appear?

- [ ] **A.** `price_lakhs` (`1.0000`), `sqft` (`0.9985`), `bedrooms` (`0.9390`), `age_years` (`-0.9322`)
- [ ] **B.** `price_lakhs` (`1.0000`), `age_years` (`-0.9322`), `bedrooms` (`0.9390`), `sqft` (`0.9985`)
- [ ] **C.** `sqft` (`0.9985`), `bedrooms` (`0.9390`), `age_years` (`-0.9322`), `price_lakhs` (`1.0000`)
- [ ] **D.** `bedrooms` (`0.9390`), `sqft` (`0.9985`), `price_lakhs` (`1.0000`), `age_years` (`-0.9322`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `sort_values(ascending=False)` sorts numerically from highest to lowest: `1.000000` (`price_lakhs` with itself), `0.998466` (`sqft`), `0.939046` (`bedrooms`), `-0.932230` (`age_years`).
- **Option B (Incorrect):** `-0.9322` is the lowest value, not the second highest.
- **Option C (Incorrect):** `price_lakhs` correlates with itself at `1.000000`, which is `> 0.9985`.
- **Option D (Incorrect):** `0.9390 < 0.9985 < 1.0000`.

</details>

---

### 99. Question

Suppose a student forgets to split `X` and `y` consistently:

```python
X_train, X_test, _, _ = train_test_split(X, y, test_size=0.2, random_state=42)
_, _, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=99)
```

What goes wrong when `model.fit(X_train, y_train)` runs on these splits?

- [ ] **A.** `fit()` raises a `ShapeMismatchError` because `len(X_train) != len(y_train)`.
- [ ] **B.** `X_train` and `y_train` have the same length (`24`), so `fit()` runs silently without error, but rows are mismatched because different `random_state` seeds (`42` vs `99`) shuffled them differently — corrupting the model!
- [ ] **C.** Scikit-learn automatically re-aligns `y_train` to `X_train` using DataFrame indices inside `fit()`.
- [ ] **D.** `Test R²` automatically becomes `1.0` because two seeds were combined.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Both calls use `test_size=0.2`, so `len(X_train) == len(y_train) == 24`.
- **Option B (Correct):** Different `random_state` values (`42` vs `99`) produce different row permutations, pairing each house's features with a random other house's price while `fit()` silently learns garbage!
- **Option C (Incorrect):** `fit()` converts inputs to positional NumPy arrays internally and never aligns `X_train` and `y_train` by Pandas index.
- **Option D (Incorrect):** Scrambled `(X, y)` pairs destroy signal and drive `Test R²` near or below `0`.

</details>

---

### 100. Question

Consider the following metric evaluation helper:

```python
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import numpy as np

def evaluate_regression(y_true, y_pred):
    mae = mean_absolute_error(y_true, y_pred)
    mse = mean_squared_error(y_true, y_pred)
    rmse = np.sqrt(mse)
    r2 = r2_score(y_true, y_pred)
    return mae, mse, rmse, r2
```

If `y_true = np.array([10, 20, 30, 40])` and `y_pred = np.array([12, 18, 33, 37])`, which statements about the returned tuple `(mae, mse, rmse, r2)` are correct? (Select all that apply)

- [ ] **A.** `mae` equals `2.5`.
- [ ] **B.** `mse` equals `6.5`.
- [ ] **C.** `rmse` is approximately `2.55`.
- [ ] **D.** `r2` equals `0.948`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** Errors `y_true - y_pred = [-2, +2, -3, +3]`. Absolute errors = `[2, 2, 3, 3]`, `MAE = (2 + 2 + 3 + 3) / 4 = 10 / 4 = 2.5`.
- **Option B (Correct):** Squared errors = `[4, 4, 9, 9]`, `MSE = (4 + 4 + 9 + 9) / 4 = 26 / 4 = 6.5`.
- **Option C (Correct):** `RMSE = √6.5 ≈ 2.5495 ≈ 2.55`.
- **Option D (Correct):** `ȳ = 25`, `SST = (-15)² + (-5)² + 5² + 15² = 225 + 25 + 25 + 225 = 500`, `SSR = 26`, so `R² = 1 - 26 / 500 = 1 - 0.052 = 0.948`.

</details>

---
### 101. Question

Using the learned parameters from `Pre-Read.md` Section B (`Area_sqft` coefficient = `0.0462`, `Bedrooms` coefficient = `4.1901`, `Intercept` = `0.3223`):

```rust
ŷ = 0.3223 + (0.0462 × Area_sqft) + (4.1901 × Bedrooms)
```

Calculate the predicted price (in ₹ lakh) for a 1,600 sqft, 3-bedroom house. (Enter a number rounded to 2 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `86.81`

#### Explanations:
- Substitute `Area_sqft = 1600` and `Bedrooms = 3`:
  - Area contribution: `0.0462 × 1600 = 73.92`
  - Bedrooms contribution: `4.1901 × 3 = 12.5703`
  - Intercept: `0.3223`
- Sum: `0.3223 + 73.92 + 12.5703 = 86.8126`.
- Rounded to 2 decimal places: `86.81` lakh.

</details>

---

### 102. Question

From `y=mx+c.md` Section 8, a multiple linear regression model predicts house price (in ₹ lakh) as:

```rust
ŷ = 0.03 × x₁ + 5 × x₂ - 0.5 × x₃ + 10
```

where `x₁` is `Area (sqft)`, `x₂` is `Bedrooms`, and `x₃` is `Age (years)`.

What is the predicted price (in ₹ lakh) for a 2,500 sqft, 4-bedroom house that is 4 years old? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `103`

#### Explanations:
- Area contribution: `0.03 × 2500 = 75`
- Bedrooms contribution: `5 × 4 = 20`
- Age contribution: `-0.5 × 4 = -2`
- Intercept: `+10`
- Total predicted price: `75 + 20 - 2 + 10 = 103` lakh.

</details>

---

### 103. Question

Consider the four houses from `y=mx+c.md` Section 9:

| Actual Price (`y`, ₹ lakh) | Predicted Price (`ŷ`, ₹ lakh) |
| :--- | :--- |
| 40 | 35 |
| 60 | 55 |
| 75 | 80 |
| 100 | 90 |

Using the residual definition `e = y - ŷ`, which statements are correct? (Select all that apply)

- [ ] **A.** The four residuals are `[5, 5, -5, 10]`.
- [ ] **B.** `MAE` equals `6.25` lakh.
- [ ] **C.** `MSE` equals `43.75` (lakh)².
- [ ] **D.** `RMSE` equals `6.25` lakh.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `40 - 35 = 5`, `60 - 55 = 5`, `75 - 80 = -5`, `100 - 90 = 10`.
- **Option B (Correct):** `MAE = (|5| + |5| + |-5| + |10|) / 4 = 25 / 4 = 6.25`.
- **Option C (Correct):** `MSE = (5² + 5² + (-5)² + 10²) / 4 = (25 + 25 + 25 + 100) / 4 = 175 / 4 = 43.75`.
- **Option D (Incorrect):** `RMSE = √43.75 ≈ 6.614` lakh, which is strictly greater than `MAE = 6.25`.

</details>

---

### 104. Question

Given 5 data points:

```rust
x = [1, 2, 3, 4, 5]
y = [2, 4, 5, 4, 5]
```

Recall the simple OLS formulas: `m = ∑(xᵢ - x̄)(yᵢ - ȳ) / ∑(xᵢ - x̄)²` and `c = ȳ - m·x̄`.

Which statements about the fitted OLS line `ŷ = mx + c` are true? (Select all that apply)

- [ ] **A.** `x̄ = 3.0` and `ȳ = 4.0`.
- [ ] **B.** The optimal slope `m` equals `0.6`.
- [ ] **C.** The optimal intercept `c` equals `2.2`.
- [ ] **D.** At `x = 3`, the predicted value `ŷ` equals `5.0`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `x̄ = (1+2+3+4+5)/5 = 3.0`, `ȳ = (2+4+5+4+5)/5 = 20/5 = 4.0`.
- **Option B (Correct):** `(xᵢ - x̄) = [-2, -1, 0, 1, 2]`, `(yᵢ - ȳ) = [-2, 0, 1, 0, 1]`. Numerator `= (-2)(-2) + (-1)(0) + 0(1) + 1(0) + 2(1) = 4 + 2 = 6`. Denominator `= 4 + 1 + 0 + 1 + 4 = 10`. Thus `m = 6 / 10 = 0.6`.
- **Option C (Correct):** `c = ȳ - m·x̄ = 4.0 - 0.6 × 3.0 = 4.0 - 1.8 = 2.2`.
- **Option D (Incorrect):** At `x = 3`, `ŷ = 0.6(3) + 2.2 = 4.0` (the regression line always passes through `(x̄, ȳ) = (3, 4)`).

</details>

---

### 105. Question

A badly miscalibrated model predicts `ŷ = [20, 20, 20, 20]` for actual test values `y = [10, 12, 14, 16]`.

Compute `R² = 1 - (SSR / SST)` for these test predictions. (Enter a number rounded to 1 decimal place)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `-9.8`

#### Explanations:
- Mean of actuals `ȳ = (10 + 12 + 14 + 16) / 4 = 13`.
- Total Sum of Squares: `SST = (10-13)² + (12-13)² + (14-13)² + (16-13)² = 9 + 1 + 1 + 9 = 20`.
- Sum of Squared Residuals: `SSR = (10-20)² + (12-20)² + (14-20)² + (16-20)² = 100 + 64 + 36 + 16 = 216`.
- `R² = 1 - (216 / 20) = 1 - 10.8 = -9.8`.

</details>

---

### 106. Question

Consider a single step of gradient descent on `ŷ = m·x` with loss `L = (1/2n) ∑ (ŷ - y)²`:

```rust
x_vals = [2, 4, 6]
y_vals = [5, 9, 13]
m = 1.0
learning_rate = 0.05
```

What is the updated value of `m` (rounded to 2 decimal places) after 1 iteration?

- [ ] **A.** `1.13`
- [ ] **B.** `2.13`
- [ ] **C.** `-0.13`
- [ ] **D.** `2.27`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `1.13` underestimates the gradient update.
- **Option B (Correct):** At `m = 1.0`, `predictions = [2, 4, 6]` and `errors = predictions - y_vals = [-3, -5, -7]`. `gradient = ((-3)(2) + (-5)(4) + (-7)(6)) / 3 = (-6 - 20 - 42) / 3 = -68 / 3 ≈ -22.6667`. Updating `m = 1.0 - 0.05 × (-22.6667) = 1.0 + 1.1333 = 2.1333 ≈ 2.13`.
- **Option C (Incorrect):** Subtracting instead of adding `-lr * gradient` produces `-0.13`.
- **Option D (Incorrect):** `2.27` uses `lr = 0.05` incorrectly on `m = 0` or mis-sums `e * x`.

</details>

---

### 107. Question

Run two steps of gradient descent on `ŷ = m·x` starting from `m = 0.0` with `learning_rate = 0.1`:

```rust
x_vals = [1, 3]
y_vals = [2, 6]
```

What is the exact value of `m` after 2 gradient descent iterations? (Enter a number rounded to 1 decimal place)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `1.5`

#### Explanations:
- **Step 1 (`m = 0.0`):**
  - `predictions = [0, 0]`, `errors = [-2, -6]`.
  - `gradient = ((-2)(1) + (-6)(3)) / 2 = (-2 - 18) / 2 = -10.0`.
  - `m = 0.0 - 0.1 × (-10.0) = 1.0`.
- **Step 2 (`m = 1.0`):**
  - `predictions = [1, 3]`, `errors = [1 - 2, 3 - 6] = [-1, -3]`.
  - `gradient = ((-1)(1) + (-3)(3)) / 2 = (-1 - 9) / 2 = -5.0`.
  - `m = 1.0 - 0.1 × (-5.0) = 1.5`.

</details>

---

### 108. Question

A model evaluated on 4 test samples achieves `MAE = 3.0`. The absolute errors for the first three samples are `2`, `4`, and `1`.

What is the absolute error of the 4th test sample? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `5`

#### Explanations:
- `MAE = (|e₁| + |e₂| + |e₃| + |e₄|) / 4 = 3.0`.
- Total sum of absolute errors `= 3.0 × 4 = 12`.
- Known sum `= 2 + 4 + 1 = 7`.
- Missing absolute error `|e₄| = 12 - 7 = 5`.

</details>

---

### 109. Question

On a test set of `n = 10` samples, the total sum of squares around the test mean is `SST = 200`, and the model's test `MSE = 8.0`.

What is the exact `R²` score on this test set? (Enter a number rounded to 1 decimal place)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `0.6`

#### Explanations:
- `MSE = SSR / n`, so `SSR = MSE × n = 8.0 × 10 = 80`.
- `R² = 1 - (SSR / SST) = 1 - (80 / 200) = 1 - 0.4 = 0.6`.

</details>

---

### 110. Question

Consider a model with 4 test errors `[1, 1, 1, 1]` (`MAE = 1.0`, `RMSE = 1.0`). Suppose the 4th error worsens to `9` (so the 4 absolute errors become `[1, 1, 1, 9]`).

How do `MAE` and `RMSE` change?

- [ ] **A.** Both `MAE` and `RMSE` become `3.00`.
- [ ] **B.** `MAE` rises to `3.00`, while `RMSE` rises higher to `√21 ≈ 4.58`.
- [ ] **C.** `MAE` rises to `4.58`, while `RMSE` rises to `3.00`.
- [ ] **D.** `MAE` stays `1.00`, while `RMSE` rises to `9.00`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `RMSE` equals `MAE` only when all error magnitudes are equal; `[1, 1, 1, 9]` has non-uniform errors.
- **Option B (Correct):** `MAE = (1 + 1 + 1 + 9) / 4 = 12 / 4 = 3.00`. `MSE = (1² + 1² + 1² + 9²) / 4 = (3 + 81) / 4 = 84 / 4 = 21`, so `RMSE = √21 ≈ 4.5826`.
- **Option C (Incorrect):** Swaps `MAE` and `RMSE`.
- **Option D (Incorrect):** Both metrics increase when an error increases from `1` to `9`.

</details>

---

### 111. Question

A housing model learns:

```rust
price_lakhs = 0.048 × sqft + 1.80 × bedrooms - 0.36 × age_years + 3.10
```

You re-express `sqft` in **thousands of sqft** (`sqft_k = sqft / 1000`) and `age_years` in **months** (`age_months = age_years × 12`), keeping `bedrooms` and `price_lakhs` unchanged, and refit `LinearRegression()`.

Which statements about the newly fitted equation are correct? (Select all that apply)

- [ ] **A.** The new coefficient for `sqft_k` becomes `48.0`.
- [ ] **B.** The new coefficient for `age_months` becomes `-0.03`.
- [ ] **C.** The intercept stays `3.10` and `R²` stays identical.
- [ ] **D.** The coefficient for `bedrooms` must multiply by `1000` to `1800`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `0.048 × sqft = 0.048 × (1000 × sqft_k) = 48.0 × sqft_k`.
- **Option B (Correct):** `-0.36 × age_years = -0.36 × (age_months / 12) = -0.03 × age_months`.
- **Option C (Correct):** Multiplicative scaling of features leaves `intercept_`, predictions, residuals, and `R²` invariant.
- **Option D (Incorrect):** `bedrooms` was not rescaled, so its coefficient remains `1.80`.

</details>

---

### 112. Question

When `PolynomialFeatures(degree=2, include_bias=True)` transforms an input matrix `X` with `3` features (`sqft`, `bedrooms`, `age_years`), it produces constant `1`, linear terms (`x₁, x₂, x₃`), squared terms (`x₁², x₂², x₃²`), and pairwise interaction terms (`x₁x₂, x₁x₃, x₂x₃`).

How many total columns does `PolynomialFeatures(degree=2, include_bias=True)` output for 3 input features? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `10`

#### Explanations:
- Count term by term:
  - Degree 0 (bias): `1` column (`1`)
  - Degree 1 (linear): `3` columns (`x₁, x₂, x₃`)
  - Degree 2 (squared): `3` columns (`x₁², x₂², x₃²`)
  - Degree 2 (interactions): `3` columns (`x₁x₂, x₁x₃, x₂x₃`)
- Total = `1 + 3 + 3 + 3 = 10` columns (matching `C(3 + 2, 2) = 10`).

</details>

---

### 113. Question

For a simple linear regression dataset, you are given `Cov(x, y) = 120`, `Var(x) = 40`, `x̄ = 10`, and `ȳ = 35`.

What are the exact OLS slope `m` and intercept `c`?

- [ ] **A.** `m = 3.0`, `c = 5.0`
- [ ] **B.** `m = 0.33`, `c = 31.67`
- [ ] **C.** `m = 3.0`, `c = 35.0`
- [ ] **D.** `m = 40.0`, `c = 120.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `m = Cov(x, y) / Var(x) = 120 / 40 = 3.0`. Then `c = ȳ - m·x̄ = 35 - (3.0 × 10) = 5.0`.
- **Option B (Incorrect):** Inverts the ratio (`Var(x) / Cov(x, y)`).
- **Option C (Incorrect):** Sets `c = ȳ` instead of `ȳ - m·x̄`.
- **Option D (Incorrect):** Uses `Var(x)` and `Cov(x, y)` directly as parameters.

</details>

---

### 114. Question

In `Pre-Read.md` Section A & C, the two test houses yield:

```rust
Predictions: [145.94, 45.64]
Actuals:     [145,    42]
```

Using these exact printed numbers, which metric evaluations are correct? (Select all that apply)

- [ ] **A.** The two residuals (`y_true - y_pred`) are `-0.94` and `-3.64`.
- [ ] **B.** `Test MAE` is `(0.94 + 3.64) / 2 = 2.29` lakh.
- [ ] **C.** `Test MSE` is `(0.94² + 3.64²) / 2 ≈ 7.07` (lakh)².
- [ ] **D.** `Test RMSE` is approximately `2.66` lakh.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** `145 - 145.94 = -0.94`, `42 - 45.64 = -3.64`.
- **Option B (Correct):** `MAE = (0.94 + 3.64) / 2 = 4.58 / 2 = 2.29` lakh (matching Pre-Read Section C!).
- **Option C (Correct):** `MSE = (0.8836 + 13.2496) / 2 = 14.1332 / 2 = 7.0666 ≈ 7.07`.
- **Option D (Correct):** `RMSE = √7.0666 ≈ 2.6583 ≈ 2.66` lakh (matching Pre-Read Section C!).

</details>

---

### 115. Question

A dataset has `150` rows and `4` columns (`3` input features and `1` target). You split it using `train_test_split(X, y, test_size=0.2, random_state=42)` and fit `LinearRegression(fit_intercept=True)`.

How many rows are in `X_train`, how many rows are in `X_test`, and how many total learned parameters (`coef_` + `intercept_`) does the model store?

- [ ] **A.** `X_train`: 120 rows, `X_test`: 30 rows, `4` learned parameters (`3` slopes + `1` intercept)
- [ ] **B.** `X_train`: 30 rows, `X_test`: 120 rows, `3` learned parameters
- [ ] **C.** `X_train`: 120 rows, `X_test`: 30 rows, `120` learned parameters
- [ ] **D.** `X_train`: 105 rows, `X_test`: 45 rows, `5` learned parameters

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `0.2 × 150 = 30` test rows and `120` training rows. With `3` features and `fit_intercept=True`, `LinearRegression` learns `3` coefficients in `model.coef_` plus `1` scalar `model.intercept_`, totaling `4` parameters.
- **Option B (Incorrect):** Swaps train/test row counts and omits the intercept.
- **Option C (Incorrect):** Linear regression is parametric; parameter count depends on feature count, not training row count.
- **Option D (Incorrect):** `105/45` corresponds to `test_size=0.3`, not `0.2`.

</details>

---

### 116. Question

A simple line passes exactly through two housing points: `(Area = 1000 sqft, Price = ₹40 lakh)` and `(Area = 2500 sqft, Price = ₹100 lakh)`.

What are the exact slope `m` and intercept `c` of the line `Price = m × Area + c`?

- [ ] **A.** `m = 0.04`, `c = 0`
- [ ] **B.** `m = 0.04`, `c = 10`
- [ ] **C.** `m = 25.0`, `c = 0`
- [ ] **D.** `m = 0.06`, `c = -20`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `m = (100 - 40) / (2500 - 1000) = 60 / 1500 = 0.04` lakh/sqft. Plugging in `(1000, 40)`: `40 = 0.04(1000) + c => c = 40 - 40 = 0`.
- **Option B (Incorrect):** `0.04(1000) + 10 = 50 ≠ 40`.
- **Option C (Incorrect):** `25.0` is `ΔArea / ΔPrice` (inverted slope).
- **Option D (Incorrect):** `0.06(1000) - 20 = 40`, but `0.06(2500) - 20 = 130 ≠ 100`.

</details>

---

### 117. Question

Using the fitted notebook equation from `Linear_Regression.ipynb` Cell 33–34:

```rust
price_lakhs = 0.048185 × sqft + 1.776575 × bedrooms - 0.360125 × age_years + 3.097935
```

Which option is closest to the predicted price for row 3 of `housing_sample.csv` (`sqft = 2000`, `bedrooms = 4`, `age_years = 5`)?

- [ ] **A.** `₹98.24 lakh`
- [ ] **B.** `₹104.77 lakh`
- [ ] **C.** `₹112.10 lakh`
- [ ] **D.** `₹89.50 lakh`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Too low by ~6.5 lakh.
- **Option B (Correct):** `0.048185(2000) + 1.776575(4) - 0.360125(5) + 3.097935 = 96.370 + 7.1063 - 1.8006 + 3.0979 = 104.7736 ≈ ₹104.77 lakh` (very close to actual price `₹105 lakh`!).
- **Option C (Incorrect):** Too high by ~7.3 lakh.
- **Option D (Incorrect):** Too low by ~15.3 lakh.

</details>

---

### 118. Question

An OLS model with an intercept produces the following 4 training residuals (`e = y_true - y_pred`): `[2, -3, 5, -4]`.

Which statements about these residuals and error metrics are true? (Select all that apply)

- [ ] **A.** The sum of residuals is `0`, confirming the OLS zero-sum property on training data.
- [ ] **B.** `MAE` equals `3.5`.
- [ ] **C.** `MSE` equals `13.5`.
- [ ] **D.** `RMSE` is approximately `3.67`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** `2 + (-3) + 5 + (-4) = 0`.
- **Option B (Correct):** `MAE = (2 + 3 + 5 + 4) / 4 = 14 / 4 = 3.5`.
- **Option C (Correct):** `MSE = (4 + 9 + 25 + 16) / 4 = 54 / 4 = 13.5`.
- **Option D (Correct):** `RMSE = √13.5 ≈ 3.6742 ≈ 3.67`.

</details>

---

### 119. Question

Extending manual gradient descent to include an intercept `c` (`ŷ = m·x + c`), the loss is `L = (1/2n) ∑ (m·x + c - y)²`, giving partial derivatives:

```rust
dL/dm = (1/n) ∑ (ŷ - y) · x
dL/dc = (1/n) ∑ (ŷ - y)
```

Suppose `x = [1, 3]`, `y = [4, 8]`, initial `m = 1.0`, `c = 1.0`, and `learning_rate = 0.1`.

Which statements accurately describe the state after 1 gradient descent update step? (Select all that apply)

- [ ] **A.** Initial predictions are `[2.0, 4.0]` and errors `(ŷ - y)` are `[-2.0, -4.0]`.
- [ ] **B.** `dL/dm = -7.0` and `dL/dc = -3.0`.
- [ ] **C.** Updated parameters are `m_new = 1.7` and `c_new = 1.3`.
- [ ] **D.** Both `m` and `c` decrease below `1.0` after the update.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `ŷ₁ = 1(1) + 1 = 2`, `ŷ₂ = 1(3) + 1 = 4`; errors `= [2 - 4, 4 - 8] = [-2, -4]`.
- **Option B (Correct):** `dL/dm = ((-2)(1) + (-4)(3)) / 2 = -14 / 2 = -7.0`; `dL/dc = (-2 + -4) / 2 = -3.0`.
- **Option C (Correct):** `m_new = 1.0 - 0.1(-7.0) = 1.7`; `c_new = 1.0 - 0.1(-3.0) = 1.3`.
- **Option D (Incorrect):** Because both gradients are negative (model under-predicted), subtracting `lr × gradient` *increases* both `m` and `c`.

</details>

---

### 120. Question

A model has test `SSR = 15` and test `SST = 120`.

What percentage of test target variance is explained by the model (`R²`)?

- [ ] **A.** `12.5%`
- [ ] **B.** `87.5%`
- [ ] **C.** `15.0%`
- [ ] **D.** `85.0%`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `15 / 120 = 0.125 = 12.5%` is the *unexplained* variance fraction (`SSR / SST`), not `R²`.
- **Option B (Correct):** `R² = 1 - (15 / 120) = 1 - 0.125 = 0.875`, meaning `87.5%` of test variance is explained.
- **Option C (Incorrect):** `15` is raw `SSR`, not a percentage.
- **Option D (Incorrect):** `100% - 15%` forgets to divide `15` by `120`.

</details>

---

### 121. Question

A housing model learns `price = 0.05 × sqft + 2.0 × bedrooms - 0.4 × age_years + 5.0`. House A is `(1800 sqft, 3 bedrooms, 10 years)` and House B is `(1500 sqft, 3 bedrooms, 5 years)`.

How much higher (in ₹ lakh) is House A's predicted price compared to House B's? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `13`

#### Explanations:
- Using linear differences (intercept and identical bedrooms cancel out):
  - `Δsqft = 1800 - 1500 = +300` -> `0.05 × 300 = +15` lakh
  - `Δbedrooms = 3 - 3 = 0` -> `0` lakh
  - `Δage_years = 10 - 5 = +5` -> `-0.4 × 5 = -2` lakh
- Net difference `ŷ_A - ŷ_B = 15 - 2 = 13` lakh.
- Verification: `ŷ_A = 90 + 6 - 4 + 5 = 97`, `ŷ_B = 75 + 6 - 2 + 5 = 84`, and `97 - 84 = 13`.

</details>

---

### 122. Question

Consider a test target vector `y = [10, 20, 30, 40]` and a trivial constant baseline predictor that always outputs `ŷ = ȳ = 25`.

Which statements about this baseline model are true? (Select all that apply)

- [ ] **A.** `SST` equals `500`.
- [ ] **B.** The baseline model's `SSR` equals `500`.
- [ ] **C.** Its `MSE` equals `125` (the population variance of `y`).
- [ ] **D.** Its `R²` equals `0.0`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** `ȳ = 25`, `SST = (10-25)² + (20-25)² + (30-25)² + (40-25)² = 225 + 25 + 25 + 225 = 500`.
- **Option B (Correct):** Because `ŷ = ȳ` for every row, `SSR = ∑(y - ȳ)² = SST = 500`.
- **Option C (Correct):** `MSE = 500 / 4 = 125`, which equals `np.var([10, 20, 30, 40])`.
- **Option D (Correct):** `R² = 1 - SSR / SST = 1 - 500 / 500 = 0.0`.

</details>

---

### 123. Question

In `Pre-Read.md` Section E, the Degree-15 polynomial achieves `Test R² = -2628.8438`.

Using `R² = 1 - (SSR / SST)`, what does this tell you about the ratio `SSR / SST` on the test set?

- [ ] **A.** The model's sum of squared residuals `SSR` is `~2629.84` times larger than the total variance `SST` of the test target.
- [ ] **B.** `SSR` is negative (`-2628.84 × SST`).
- [ ] **C.** `SST` is `2628.84` times larger than `SSR`.
- [ ] **D.** The model explained `26.29%` of the variance.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Rearranging `R² = 1 - (SSR / SST)` gives `SSR / SST = 1 - R² = 1 - (-2628.8438) = 2629.8438`. The polynomial's wildly oscillating predictions produced squared errors nearly 2,630× worse than simply predicting the mean!
- **Option B (Incorrect):** `SSR` is a sum of squares and can never be negative.
- **Option C (Incorrect):** If `SST > SSR`, `R²` would be positive (`> 0`).
- **Option D (Incorrect):** Negative `R²` means performance worse than the constant mean baseline, not `26.29%` explained variance.

</details>

---

### 124. Question

Consider gradient descent on `ŷ = m·x` with `x = [2, 4, 6]` and `y = [4, 8, 12]` (`n = 3`), where `mean(x²) = (4 + 16 + 36) / 3 = 56 / 3 ≈ 18.67`. The update rule rearranges to `m_new - 2 = (1 - lr · mean(x²)) · (m - 2)`. For convergence (without explosion), we require `|1 - lr · mean(x²)| < 1`.

Which learning rate `lr` will cause gradient descent to DIVERGE instead of converge on this dataset?

- [ ] **A.** `lr = 0.01`
- [ ] **B.** `lr = 0.05`
- [ ] **C.** `lr = 0.10`
- [ ] **D.** `lr = 0.15`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **D**

#### Explanations:
- **Option A (Incorrect):** `|1 - 0.01 × 18.67| = 0.813 < 1` -> converges smoothly.
- **Option B (Incorrect):** `|1 - 0.05 × 18.67| = 0.067 < 1` -> converges very quickly.
- **Option C (Incorrect):** `|1 - 0.10 × 18.67| = 0.867 < 1` -> oscillates but still converges (`lr_max = 2 / (56/3) = 3/28 ≈ 0.1071`).
- **Option D (Correct):** At `lr = 0.15 > 0.1071`, `|1 - 0.15 × 18.67| = |1 - 2.8| = 1.8 > 1`, so each iteration amplifies the error by `1.8×` and diverges!

</details>

---

### 125. Question

A teammate builds `make_pipeline(PolynomialFeatures(degree=12), LinearRegression())` on `n_train = 20` noisy points from a true linear trend and observes:
- `Train R² = 0.99`, `Train RMSE = 0.5`
- `Test R² = 0.45`, `Test RMSE = 12.0`

Synthesizing fit diagnostics, parameter counts, and remediation strategies, which statements are correct? (Select all that apply)

- [ ] **A.** The model is severely overfitting: `13` parameters (`degree=12` + bias) on only `20` training samples memorize training noise (`Train RMSE = 0.5`) while failing on test data (`Test RMSE = 12.0`).
- [ ] **B.** Reducing polynomial degree from `12` down to `1` (or `2`) should reduce the gap between Train and Test RMSE.
- [ ] **C.** Adding more training data or applying L2 regularization helps curb wild polynomial oscillations.
- [ ] **D.** Increasing polynomial degree from `12` to `19` is recommended to drive `Test RMSE` down to `0.5`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** A huge train-to-test gap (`0.99` vs `0.45` R²; `0.5` vs `12.0` RMSE) with `13` parameters on `20` points is textbook overfitting.
- **Option B (Correct):** Simplifying the model (pruning unnecessary high-degree polynomial terms) aligns capacity with the underlying linear trend.
- **Option C (Correct):** Per `Pre-Read.md`, gathering more data or applying L1/L2 penalties reduces overfitting variance.
- **Option D (Incorrect):** Degree `19` creates `20` parameters for `20` training points, interpolating training noise exactly (`Train R² = 1.0`) and making `Test RMSE` explode even further.

</details>

---
