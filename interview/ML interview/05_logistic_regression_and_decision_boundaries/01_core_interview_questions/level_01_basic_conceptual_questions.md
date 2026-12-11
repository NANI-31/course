# Level 1: Basic Conceptual Questions (01–10) – Verified Answers
## Topic 05: Logistic Regression & Decision Boundaries

> **Curriculum Source**: Grounded strictly in [Session 19: Logistic Regression](file:///d:/Data/Github/course/sessions/.md/2/19.%20Logistic%20Regression)  
> **Parent Directory**: [01_core_interview_questions/](file:///d:/Data/Github/course/ML%20interview/05_logistic_regression_and_decision_boundaries/01_core_interview_questions/README.md)  
> **Target Audience**: Junior (L3) & Mid-Level (L4) Applied Machine Learning Engineers  
> **Phase**: Complete Question Suite with Verified Answers & Technical Mechanics

---

### Question 01: What is a classification problem, and how does it fundamentally differ from a regression problem?

#### Direct Answer
A classification problem is a predictive modeling task where the target variable (`y`) consists of a discrete set of categorical outcomes (classes or buckets), such as `approved` versus `rejected` (binary), or `budget`, `mid`, and `premium` (multiclass). A regression problem is a task where the target variable is a continuous real-valued number that can vary smoothly across a numerical range, such as predicting a house's selling price or employee salary.

#### Technical Intuition & Mechanics
Mathematically, the output spaces are completely distinct:
- **Regression**: The target space is continuous: y ∈ \mathbb{R}. The model learns a mapping function f: X → \mathbb{R} evaluated using distance metrics like Mean Absolute Error (MAE) or Mean Squared Error (MSE).
- **Classification**: The target space is discrete: y ∈ {C₁, C₂, ..., C_K}. For binary classification, y ∈ {0, 1}. The model models the posterior probability P(y = 1 | X), mapping continuous feature vectors into a bounded probability simplex before applying a decision threshold to assign a discrete class.

#### Course & Real-World Example
- **Course Contrast**: In the lecture, predicting loan approval status (`approved` = 0 or 1) is a classification problem. Predicting the continuous monetary market value of a house in lakhs is a regression problem.
- **Real-World Problem**: An e-commerce system predicting whether a visitor will convert during a festival sale (`converted` ∈ {0, 1}) is classification; predicting the total dollar amount they will spend is regression.

#### Interviewer Red Flags & Common Traps
- **Red Flag**: Assuming that if the target is recorded as numeric integers (`0` and `1`), the problem is automatically a regression problem. Numeric encoding of binary states does not make the underlying outcome continuous.
- **Red Flag**: Believing that classification models directly predict the discrete label without estimating an underlying probability or confidence score first.

---

### Question 02: Despite having "regression" in its name, why is Logistic Regression classified as a classification algorithm?

#### Direct Answer
Logistic regression is a classification algorithm because its ultimate objective is to predict the discrete class label of an observation by estimating the probability that the observation belongs to a specific category. It is called "regression" because it internally computes a weighted linear combination of features (z = w_1x₁ + w_2x₂ + ... + b) identical to linear regression, but it then feeds that continuous linear score into a non-linear activation function (the sigmoid function) to squash it into a valid probability.

#### Technical Intuition & Mechanics
The architecture of Logistic Regression operates in two sequential stages:
1. **The Linear Regression Stage**: Computes an intermediate continuous linear score:
   z = wᵀ x + b
2. **The Non-Linear Probability Transformation**: Transforms z through the sigmoid link function:
   p̂ = σ(z) = 1 / (1 + e⁻ᶻ)
Because the final operational output is a predicted probability p̂ ∈ [0, 1] used to assign a discrete class label ŷ ∈ {0, 1} based on a threshold (default 0.5), it functions strictly as a classifier.

#### Course & Real-World Example
In the Session 19 loan approval walkthrough:
- Features like `income_k`, `credit_score`, and `loan_amount_k` are multiplied by learned coefficients to compute a raw credit score z.
- That raw score is converted into an approval probability P(approved=1 | X).
- If P ≥ 0.5, the customer receives the discrete label `1` (Approved); otherwise, `0` (Rejected).

#### Interviewer Red Flags & Common Traps
- **Red Flag**: Claiming that Logistic Regression can be used to predict continuous house prices or salaries directly.
- **Red Flag**: Failing to understand that Logistic Regression belongs to the family of Generalized Linear Models (GLMs) where the link function is the logit function.

---

### Question 03: Why does ordinary linear regression break down when applied to a binary classification problem?

#### Direct Answer
Ordinary Linear Regression fails for classification because its prediction equation (y = mx + c) is unbounded, producing predictions that extend from negative infinity to positive infinity (-∞, +∞). When applied to binary targets (0 and 1), linear regression generates meaningless probabilities below 0 (e.g., -0.10) and above 1 (e.g., $1.145). Additionally, linear regression is highly sensitive to outliers, which tilt the fitted line and severely shift the decision boundary.

#### Technical Intuition & Mechanics
1. **Unbounded Prediction Space**: A valid probability must satisfy Kolmogorov's axioms: 0 ≤ P(y=1 | X) ≤ 1. Ordinary Least Squares (OLS) minimizes ∑ (yᵢ - (wᵀ xᵢ + b))². Because wᵀ x + b is a linear hyperplane, any extreme feature value inevitably forces the output outside the [0, 1] interval.
2. **Distortion from Extreme Points (Outliers)**: In classification, if an applicant has an exceptionally high income and credit score, they are definitively class 1. However, OLS penalizes large positive predictions (y = 2.5) with high squared errors (2.5 - 1)² = 2.25, forcing the line to tilt toward that point, which inadvertently shifts the decision threshold and causes misclassification of points near the boundary.
3. **Heteroscedasticity & Non-Normal Errors**: For binary data, the variance of the residuals is p(1-p), which depends directly on X. This violates the OLS assumption of constant error variance (homoscedasticity).

#### Course & Real-World Example
In the lecture notebook `Logistic_Regression.ipynb` (Cell 17):
- Fitting `LinearRegression()` on the loan dataset produced test-set predictions of:
  ```rust
  [-0.03454129,  1.00285442, -0.10020387,  1.14504082,  1.07394762,  0.05926427]
  ```
- Predictions like -0.1002 (-10% approval probability) and $1.1450 (114.5% approval probability) demonstrate that OLS output cannot be interpreted as a probability.

#### Interviewer Red Flags & Common Traps
- **Red Flag**: Proposing to "fix" linear regression by simply clipping predictions to [0, 1] using manual min/max clipping. Clipping does not solve the fundamental distortion caused by squared error penalties on confident true positives.
- **Red Flag**: Confusing continuous regression residuals with classification log-loss.

---

### Question 04: What is the sigmoid (logistic) function, and what mathematical role does it play in logistic regression?

#### Direct Answer
The sigmoid function is an S-shaped mathematical activation curve that takes any real-valued number from negative infinity to positive infinity and squashes it into a strictly bounded open interval between 0 and 1. In logistic regression, it serves as the link function that transforms an unbounded linear regression score into a valid probability.

#### Technical Intuition & Mechanics
The mathematical formula for the sigmoid function g(z) is:
g(z) = 1 / (1 + e⁻ᶻ) = (eᶻ) / (1 + eᶻ)
Where:
- e is Euler's constant (≈ 2.71828).
- z is the linear score: z = wᵀ x + b = w₁ x₁ + w₂ x₂ + ... + wₙ xₙ + b.
- The output g(z) represents the conditional probability: P(y = 1 | x).

The sigmoid function maps the entire real line \mathbb{R} monotonically into (0, 1). Its derivative has the elegant closed-form property:
g'(z) = g(z) · (1 - g(z))
This property makes gradient calculations during optimization computationally efficient.

#### Course & Real-World Example
In Session 19:
- If an applicant's linear score is calculated as z = 0.8508, passing it to sigmoid yields:
  σ(0.8508) = (1) / (1 + e^{-0.8508)} = (1) / (1 + 0.4271) ≈ 0.7007
- This directly matches `model.predict_proba()` output: P(approved) = 70.07%.

#### Interviewer Red Flags & Common Traps
- **Red Flag**: Believing the sigmoid function can output negative numbers or numbers greater than 1.
- **Red Flag**: Writing the formula with a positive sign in the denominator exponent without flipping the numerator (i.e., writing 1 / (1 + eᶻ) instead of 1 / (1 + e⁻ᶻ)).

---

### Question 05: Explain the asymptotic behavior of the sigmoid function as its input z approaches positive infinity, negative infinity, and zero.

#### Direct Answer
- As z → +∞: e⁻ᶻ → 0, causing g(z) → (1) / (1 + 0) = 1.0 (maximum confidence for the positive class).
- As z → -∞: e⁻ᶻ → +∞, causing g(z) → (1) / (∞) = 0.0 (maximum confidence for the negative class).
- At z = 0: e^0 = 1, causing g(0) = (1) / (1 + 1) = 0.5 (complete uncertainty / exact decision boundary).

#### Technical Intuition & Mechanics
The asymptotic limits define the behavior of logistic regression under extreme feature values:

| Value of Linear Score z | Term e⁻ᶻ | Sigmoid Value g(z) | Probabilistic Interpretation |
| :--- | :--- | :--- | :--- |
| Large Positive (z ≥ +5) | Approaches 0 | ≈ 1.0 | Virtually certain positive (P(y=1) ≈ 100%) |
| Moderate Positive (z = +1) | e^{-1} ≈ 0.368 | (1) / (1.368) ≈ 0.731 | Likely positive (P(y=1) ≈ 73.1%) |
| Zero (z = 0) | e^0 = 1.0 | (1) / (2) = 0.500 | Equal odds / Decision Boundary |
| Moderate Negative (z = -1) | e^1 ≈ 2.718 | (1) / (3.718) ≈ 0.269 | Likely negative (P(y=1) ≈ 26.9%) |
| Large Negative (z ≤ -5) | Approaches +∞ | ≈ 0.0 | Virtually certain negative (P(y=1) ≈ 0%) |

Because the function approaches 0 and 1 asymptotically, it never reaches exactly 0 or 1 for finite values of z, preventing log(0) calculation failures during log-loss computation.

#### Course & Real-World Example
From `test.md` in Session 19:
- Applicant P with z = 4.8: g(4.8) ≈ 0.9918 ⇒ classified as Approved.
- Applicant Q with z = -3.1: g(-3.1) ≈ 0.0431 ⇒ classified as Rejected.
- Applicant R with z = 0.0: g(0.0) = 0.5000 ⇒ at the boundary.

#### Interviewer Red Flags & Common Traps
- **Red Flag**: Stating that a small negative score like z = -0.02 outputs a probability close to 0. Small scores near zero keep the probability close to 0.5 (σ(-0.02) ≈ 0.495).
- **Red Flag**: Believing the sigmoid curve is symmetric around 0.5 in z, but not recognizing that its inflection point is precisely at (0, 0.5).

---

### Question 06: What is a decision boundary in logistic regression, and what value of z corresponds to this boundary under default settings?

#### Direct Answer
A decision boundary is the geometric hypersurface in feature space that separates data points predicted as class 0 from points predicted as class 1. Under default scikit-learn settings, the classification threshold is τ = 0.5, which means the decision boundary occurs exactly where the linear score is zero (z = 0).

#### Technical Intuition & Mechanics
The default decision rule assigns class 1 if the predicted probability meets or exceeds the threshold:
P(y = 1 | x) ≥ 0.5
Plugging in the sigmoid equation:
1 / (1 + e⁻ᶻ) ≥ 0.5 ⇔ 1 + e⁻ᶻ ≤ 2 ⇔ e⁻ᶻ ≤ 1 ⇔ -z ≤ 0 ⇔ z ≥ 0
Because z = w₁ x₁ + w₂ x₂ + ... + wₙ xₙ + b, setting z = 0 yields:
w₁ x₁ + w₂ x₂ + ... + wₙ xₙ + b = 0
This is the equation of a straight line (in 2D), a flat plane (in 3D), or a linear hyperplane (in n dimensions). Therefore, despite the non-linear S-curve of the sigmoid function, **the decision boundary of standard logistic regression is strictly linear**.

#### Course & Real-World Example
In a 2D model with features x₁ = income and x₂ = credit\_score:
0.20 · income - 0.089 · credit_score - 4.0 = 0
Rearranging into slope-intercept form gives the boundary line:
credit_score = (0.20) / (0.089) income - (4.0) / (0.089) ≈ 2.247 · income - 44.94
Applicants above this line are approved; applicants below are rejected.

#### Interviewer Red Flags & Common Traps
- **Red Flag**: Claiming that because the sigmoid curve is S-shaped, the decision boundary drawn in the feature space is curved or non-linear.
- **Red Flag**: Not knowing that shifting the decision threshold away from 0.5 translates the linear decision boundary parallel to itself.

---

### Question 07: What is the difference between `model.predict()` and `model.predict_proba()` in scikit-learn?

#### Direct Answer
`model.predict()` returns discrete class labels (e.g., array of integers `0` or `1`) obtained by applying the default 0.5 threshold to the estimated probabilities. `model.predict_proba()` returns the raw, continuous conditional class probability estimates as a 2D numpy array of shape `(n_samples, n_classes)` where each row represents a sample and sums to 1.0.

#### Technical Intuition & Mechanics
- **`model.predict_proba(X)`**: Directly evaluates σ(wᵀ x + b). For binary classification with classes `[0, 1]`, it returns:
  [ P(y=0 | x₁) & P(y=1 | x₁)   P(y=0 | x₂) & P(y=1 | x₂)   \vdots & \vdots ]
  Row invariant: ∑_{k=1}^K P(y = Cₖ | xᵢ) = 1.0.
- **`model.predict(X)`**: A convenience wrapper executing the argmax or threshold logic:
  ŷᵢ = 1 if P(y=1 | xᵢ) > 0.5 else 0
  (selecting the class with maximum probability).

#### Course & Real-World Example
In the lecture notebook:
- For applicant row 0:
  - `model.predict_proba(X_test)[0]` returned: `[0.99819165, 0.00180835]`.
  - `model.predict(X_test)[0]` returned: `0`.
- In an e-commerce visitor scoring system:
  - Visitor A has P(convert) = 0.51 ⇒ predict() = 1.
  - Visitor B has P(convert) = 0.99 ⇒ predict() = 1.
  - Using `predict()` obscures the massive confidence gap between a marginal lead (51%) and a guaranteed buyer (99%).

#### Interviewer Red Flags & Common Traps
- **Red Flag**: Believing `model.predict()` outputs probabilities.
- **Red Flag**: Bypassing `predict_proba()` in production systems where cost-sensitive threshold tuning or risk-ranking is required.

---

### Question 08: What does `model.score(X, y)` return for a fitted `LogisticRegression` model, and how does this contrast with `LinearRegression.score()`?

#### Direct Answer
For `LogisticRegression`, `model.score(X, y)` returns **Mean Classification Accuracy**—the fraction of samples correctly classified ((Number of Correct Predictions) / (Total Predictions)), bounded between 0.0 (0%) and 1.0 (100%). In contrast, for `LinearRegression`, `model.score(X, y)` returns the **Coefficient of Determination (R²)**, which measures the proportion of variance in the continuous target explained by the features.

#### Technical Intuition & Mechanics
The `.score()` method in scikit-learn delegates to the default metric of the estimator type:
- **Classifier (`LogisticRegression`)**:
  score(X, y) = (1) / (N) ∑_{i=1}^N I(ŷᵢ = yᵢ)
  Where ŷᵢ is computed via `model.predict()` at the default 0.5 threshold.
- **Regressor (`LinearRegression`)**:
  R² = 1 - (∑ (yᵢ - ŷᵢ)²) / (∑ (yᵢ - \bar{y))²}
  R² can be negative if the model performs worse than predicting the horizontal mean \bar{y}. Classification accuracy cannot be negative.

#### Course & Real-World Example
In the Session 19 loan walkthrough:
- `model.score(X_test, y_test)` returned `1.0` (100% test accuracy on the clean toy dataset).
- A candidate who reported that the logistic model achieved an "R² of 1.0" demonstrated a fundamental lack of familiarity with scikit-learn's API.

#### Interviewer Red Flags & Common Traps
- **Red Flag**: Reporting that `LogisticRegression.score()` outputs R², Mean Squared Error, or Log-Loss.
- **Red Flag**: Relying on `.score()` (accuracy) on heavily imbalanced datasets without checking precision, recall, or confusion matrices.

---

### Question 09: What do the signs and magnitudes of the coefficients in `model.coef_` indicate about feature impact?

#### Direct Answer
The **sign** of a coefficient indicates the direction of the feature's influence on the linear score z and therefore on the predicted probability: a positive coefficient increases z, driving the probability toward 1.0, while a negative coefficient decreases z, pulling the probability toward 0.0. The **magnitude** indicates the strength of that effect per unit increase in the feature (provided features are on comparable scales).

#### Technical Intuition & Mechanics
In the linear log-odds formulation:
ln((p) / (1-p)) = w₁ x₁ + w₂ x₂ + ... + b
Holding all other features constant:
- For every 1-unit increase in feature xⱼ, the log-odds of the positive class changes by wⱼ.
- Taking the exponential: the **odds** change by a multiplicative factor of e^{wⱼ} (the Odds Ratio).
  - If wⱼ > 0 ⇒ e^{wⱼ} > 1: Odds increase (higher probability of class 1).
  - If wⱼ < 0 ⇒ e^{wⱼ} < 1: Odds decrease (higher probability of class 0).
  - If wⱼ = 0 ⇒ e^{wⱼ} = 1: Feature has zero influence on the outcome.

#### Course & Real-World Example
In the e-commerce pre-read dataset:
```rust
time_on_site_min : +0.1217
pages_viewed     : +0.2820
discount_pct     : +0.0358
is_returning     : +0.7543
intercept        : -4.0094
```
- `is_returning` (+0.7543) has the strongest positive influence: returning visitors have dramatically higher odds of converting (e^{0.7543} ≈ 2.126, meaning more than double the odds).
- In the loan lecture dataset, `credit_score` had a negative coefficient (-0.0892), which in that specific dummy dataset pulled the approval probability downward as score increased, illustrating how coefficient inspection immediately surfaces data anomalies.

#### Interviewer Red Flags & Common Traps
- **Red Flag**: Comparing coefficient magnitudes to rank feature importance when features are unscaled (e.g., comparing an unscaled `income` in tens of thousands against `age` in tens).
- **Red Flag**: Stating that a negative coefficient means the probability becomes negative. Probabilities are strictly bounded in [0, 1]; negative weights merely decrease probability toward 0.

---

### Question 10: What is the role of the intercept term (b or c) in logistic regression?

#### Direct Answer
The intercept (bias term b) represents the baseline log-odds of the positive class when all input features (X) are equal to zero. Geometrically, it shifts the sigmoid curve along the horizontal axis, controlling the baseline probability of class 1 prior to considering any feature contributions.

#### Technical Intuition & Mechanics
When x₁ = x₂ = ... = xₙ = 0:
z = 0 + b = b
The predicted baseline probability is:
P(y = 1 | X = 0) = (1) / (1 + e^{-b)}
- If b > 0 ⇒ P(y=1) > 0.5: The model has a baseline propensity toward class 1.
- If b = 0 ⇒ P(y=1) = 0.5: Complete baseline indifference.
- If b < 0 ⇒ P(y=1) < 0.5: The model has a baseline propensity toward class 0.

In datasets with class imbalance (e.g., rare disease or fraud where positives are 1%), the intercept will naturally train to a large negative number, capturing the low base rate.

#### Course & Real-World Example
In the e-commerce conversion model:
- `intercept = -4.0094`.
- For a visitor with 0 time on site, 0 pages viewed, 0 discount, and not returning (X = 0):
  P(convert) = (1) / (1 + e^{-(-4.0094))} = (1) / (1 + e^{4.0094)} = (1) / (1 + 55.11) ≈ 0.0178  (1.78%)
- The negative intercept reflects the reality that an arbitrary visitor with zero engagement has an extremely low probability of buying anything.

#### Interviewer Red Flags & Common Traps
- **Red Flag**: Claiming that the intercept is the probability when X=0. The intercept is the **log-odds** when X=0; it must be passed through the sigmoid function to obtain probability.
- **Red Flag**: Omitting the intercept (setting `fit_intercept=False`) without a strong mathematical justification, which forces the decision boundary to pass through the origin.
