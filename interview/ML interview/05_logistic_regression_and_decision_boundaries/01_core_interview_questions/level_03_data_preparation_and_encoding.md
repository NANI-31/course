# Level 3: Data Preparation, Encoding & Stratification (21–30) – Verified Answers
## Topic 05: Logistic Regression & Decision Boundaries

> **Curriculum Source**: Grounded strictly in [Session 19: Logistic Regression](file:///d:/Data/Github/course/sessions/.md/2/19.%20Logistic%20Regression)  
> **Parent Directory**: [01_core_interview_questions/](file:///d:/Data/Github/course/ML%20interview/05_logistic_regression_and_decision_boundaries/01_core_interview_questions/README.md)  
> **Target Audience**: Junior (L3) & Mid-Level (L4) Applied Machine Learning Engineers  
> **Phase**: Complete Question Suite with Verified Answers & Technical Mechanics

---

### Question 21: Why must unique identifier columns like `applicant_id` or `application_id` be dropped before training a Logistic Regression model?

#### Direct Answer
Unique identifier columns like `applicant_id` are arbitrary database keys assigned for record indexing; they carry zero generalizable predictive signal regarding the real-world target outcome. Retaining an identifier in a feature matrix can cause the model to assign spurious weights to arbitrary ID magnitudes, inducing data leakage or overfitting, while adding useless dimensional noise.

#### Technical Intuition & Mechanics
Logistic regression fits a linear weight w_{id} for each input column:
z = w₁ x₁ + ... + w_{id} · applicant_id + b
Because `applicant_id` typically increments monotonically (e.g., 3001, 3002, 3003, ...):
1. **Spurious Correlation**: If by coincidence early applicants had higher approval rates than late applicants, the optimizer will assign a non-zero weight w_{id}, treating applicant arrival sequence as a risk factor.
2. **Domain Shift & Inference Failure**: In production, new applicants will arrive with IDs like 50000+. Multiplying that large ID by w_{id} will artificially blow up the linear score z, producing extreme 0 or 1 probability outputs detached from real applicant attributes.

#### Course & Real-World Example
In Session 19 Notes:
- The lecture explicitly specifies:
  ```python
  x = df[["age", "income", "credit_score", "loan_amount"]]
  y = df["approved"]
  ```
- `application_id` is dropped immediately before modeling because *"it carries no predictive information."*

#### Interviewer Red Flags & Common Traps
- **Red Flag**: Treating an ID column as a continuous numerical feature just because its datatype is `int64` or `float64`.
- **Red Flag**: Believing that L2 regularization will always completely nullify weights on uninformative columns; noise features still degrade generalization and increase model variance.

---

### Question 22: Why does passing an unencoded categorical text column (e.g., `employment_type`) into `LogisticRegression.fit()` raise a `ValueError`?

#### Direct Answer
Scikit-learn estimators operate purely on numeric matrices (Pandas DataFrames or numeric arrays with numeric data types). Logistic regression computes matrix dot-products between weights and features (wᵀ x); passing non-numeric text strings like `'Salaried'` or `'Student'` prevents arithmetic operations, causing scikit-learn's input validator `check_array()` to throw a `ValueError: could not convert string to float`.

#### Technical Intuition & Mechanics
Internally, `LogisticRegression.fit(X, y)` executes:
1. `X = check_array(X, dtype=[float])`
2. If any element in `X` is a string or non-numeric object, `scikit-learn's numeric converter` fails with:
   `ValueError: could not convert string to float: 'Salaried'`
3. Mathematical optimization requires computing gradients:
   ∇_w J = (1) / (N) Xᵀ (p̂ - y)
   Matrix multiplication Xᵀ (p̂ - y) is physically undefined for string data.

#### Course & Real-World Example
In Session 19 Notes:
- In the walkthrough, `employment_type` had values: `['Salaried', 'Self-Employed', 'Business', 'Student']`.
- The notes emphasize: *"passing the un-encoded employment_type column into a regression model raises an error, because regression models expect numeric input and cannot directly use text categories."*

#### Interviewer Red Flags & Common Traps
- **Red Flag**: Believing that modern machine learning packages like scikit-learn automatically convert strings to numbers under the hood without explicit preprocessing.
- **Red Flag**: Not knowing how to inspect dataframe column datatypes (`df.dtypes` or `df.info()`) prior to model training.

---

### Question 23: What is the difference between Ordinal Encoding and One-Hot Encoding, and what are the strict criteria for choosing between them?

#### Direct Answer
- **Ordinal Encoding**: Maps each unique category to an integer (0, 1, 2, ...), imposing an explicit mathematical order and magnitude on the feature. It should be used **only** when categories have a natural, meaningful hierarchy or ranking (e.g., `Low` → 0, `Medium` → 1, `High` → 2).
- **One-Hot Encoding**: Converts each unique category into an independent binary indicator column (0 or 1). It must be used for **nominal** categories that possess no intrinsic mathematical ranking (e.g., `['Red', 'Blue', 'Green']` or `['Salaried', 'Student']`) to avoid imposing false geometric relationships.

#### Technical Intuition & Mechanics
In linear models like Logistic Regression:
- If a nominal feature like `city` (`['Delhi', 'Mumbai', 'Chennai']`) is ordinally encoded as `0, 1, 2`, the model assumes:
  z = w · city + b ⇒ z_{Chennai} - z_{Mumbai} = z_{Mumbai} - z_{Delhi} = w
  It forces the mathematical constraint that the difference between Chennai and Mumbai is identical to Mumbai and Delhi, and that Chennai is "twice" Mumbai.
- One-Hot Encoding breaks this forced relationship:
  z = w_{Delhi} · x_{Delhi} + w_{Mumbai} · x_{Mumbai} + w_{Chennai} · x_{Chennai} + b
  Each category receives its own independent weight, allowing the optimizer to learn unique associations for each category without false linear assumptions.

#### Course & Real-World Example
From Session 19 Notes:
- `Low, Medium, High` ⇒ Ordinal encoding (increasing integers reflect order).
- `Salaried, Self-Employed, Business, Student` ⇒ One-Hot encoding (no category is "greater than" or "less than" another).

#### Interviewer Red Flags & Common Traps
- **Red Flag**: Using Ordinal Encoding on nominal variables simply to avoid increasing the feature dimension. In linear models, this corrupts the feature space.
- **Red Flag**: Forgetting to handle the "dummy variable trap" (multicollinearity) when fitting unregularized linear models with one-hot encoded features.

---

### Question 24: For the `employment_type` column (`salaried`, `self-employed`, `business`, `student`), which encoding strategy must be applied and why?

#### Direct Answer
`employment_type` must be encoded using **One-Hot Encoding**. Because employment categories are nominal and possess no natural order, rank, or scale, one-hot encoding creates separate binary columns for each employment category, allowing logistic regression to learn an independent coefficient for each employment type without imposing false mathematical hierarchies.

#### Technical Intuition & Mechanics
If an engineer applied ordinal encoding:
Student = 0,    Salaried = 1,    Self-Employed = 2,    Business = 3
The linear score would force:
z = w · employment_type + ...
This implies that:
1. Being in `Business` has three times the linear impact of being `Salaried`.
2. A `Student` (0) has zero contribution from the employment weight.
3. The jump from `Student` to `Salaried` is identical to the jump from `Self-Employed` to `Business`.

One-Hot Encoding represents the column as:
```rust
| applicant | emp_salaried | emp_self_employed | emp_business | emp_student |
| :---      | :---:        | :---:             | :---:        | :---:       |
| 1         | 1            | 0                 | 0            | 0           |
| 2         | 0            | 0                 | 1            | 0           |
```
The model learns separate coefficients (w_{salaried}, w_{business}, ...), accurately capturing that students have lower approval odds while business owners or salaried workers have distinct, non-linear risk profiles.

#### Course & Real-World Example
In Session 19 Notes:
- Section on *Encoding categorical variables*: *"The `employment_type` column (salaried, self-employed, business, student) has no natural order, so it is a nominal variable suited to one-hot encoding rather than ordinal encoding."*

#### Interviewer Red Flags & Common Traps
- **Red Flag**: Suggesting label encoding for `employment_type` when using a linear model like Logistic Regression.
- **Red Flag**: Not knowing how to use `pd.get_dummies()` or `sklearn.preprocessing.OneHotEncoder`.

---

### Question 25: Why is feature scaling (`StandardScaler`) critical for Logistic Regression, especially when using iterative solvers like L-BFGS or Gradient Descent?

#### Direct Answer
Feature scaling is critical for Logistic Regression because:
1. **Optimization Efficiency**: Features with vastly different scales (e.g., `income` in \$100,000s vs `age` in 10s) produce severe elliptical distortion in the log-loss contours, causing gradient descent and quasi-Newton solvers (L-BFGS) to oscillate slowly and struggle to converge.
2. **Regularization Fairness**: Scikit-learn applies L2 regularization by default. Unscaled features cause regularization penalties (λ ∑ w_j²) to disproportionately penalize features with large numerical ranges (which naturally have smaller weights), distorting the learned model.

#### Technical Intuition & Mechanics
1. **Conditioning of the Hessian Matrix**:
   The curvature of the loss surface is determined by the Hessian matrix H = Xᵀ D X, where D is a diagonal matrix of variances pᵢ(1-pᵢ). If feature x₁ has variance 10^8 and x₂ has variance 1, the condition number κ(H) = λ_max / λ_min is enormous. Iterative solvers take many zig-zagging steps, frequently hitting the default `max_iter=100` cutoff and throwing a `ConvergenceWarning`.
2. **Regularization Bias**:
   The objective function in scikit-learn is:
   min_w (1) / (2) \|w\|_2² + C ∑_{i=1}^N Loss(yᵢ, wᵀ xᵢ + b)
   A feature measured in dollars (x₁) will need a tiny weight (e.g., w₁ = 0.00002), while a feature measured in years (x₂) needs a larger weight (e.g., w₂ = 0.5). The L2 penalty squares the weights: 0.5² = 0.25, while (0.00002)² = 4 × 10^{-10}. The model severely penalizes w₂ while ignoring w₁, regardless of their true predictive power.

#### Course & Real-World Example
- In Session 19 Pre-Read: The multiclass problem required increasing `max_iter=1000` precisely because unscaled features caused slow solver convergence.
- In `loan_applications.csv`: `income` (≈ 30,000 - 120,000) vs `age` (≈ 25 - 60) vs `credit_score` (≈ 300 - 850). Standardizing features with `StandardScaler` centers features at mean 0 with unit variance, eliminating scale bias.

#### Interviewer Red Flags & Common Traps
- **Red Flag**: Believing tree-based models and linear models have the same sensitivity to feature scaling. Decision trees are scale-invariant; logistic regression is highly scale-dependent.
- **Red Flag**: Fitting `StandardScaler` on the entire dataset before `train_test_split`, introducing data leakage.

---

### Question 26: What is stratification (`stratify=y`) in `train_test_split`, and why is it vital for classification problems?

#### Direct Answer
Stratification (`stratify=y`) ensures that the train-test split preserves the exact proportional distribution of each target class in both the training set and the test set, matching the class ratio of the original dataset. It is vital in classification because random sampling without stratification can inadvertently create training and test sets with severe class imbalances or even zero minority-class samples in the test split, causing biased model training and unreliable evaluation.

#### Technical Intuition & Mechanics
Let a dataset of size N have positive class proportion p = (N₁) / (N):
- **Unstratified Random Split**: The number of positive instances in the test set follows a hypergeometric distribution. For small datasets or imbalanced datasets (e.g., 2% positives), random variance can easily result in 0% or 10% positives in the test split.
- **Stratified Split**: The algorithm partitions the dataset into sub-populations by class label (y=0 and y=1), and then performs independent random sampling within each stratum proportional to `test_size`:
  N_{1, train} / N_{train} ≈ N_{1, test} / N_{test} ≈ (N₁) / (N)

#### Course & Real-World Example
In Session 19 Notes:
```python
X_train, X_test, y_train, y_test = train_test_split(
    x, y, test_size=0.2, random_state=42, stratify=y
)
```
- The lecture explains: *"`stratify=y` keeps the ratio of class 0 to class 1 the same in both the training and test sets — this matters for classification because an uneven split can bias evaluation."*
- In an e-commerce dataset with 5% buyers: without stratification, a small test set of 40 rows might get 0 buyers, making it mathematically impossible to calculate recall or evaluate model performance.

#### Interviewer Red Flags & Common Traps
- **Red Flag**: Applying `stratify=y` to continuous regression targets. Stratification by default requires discrete categorical class labels (unless continuous bins are manually engineered).
- **Red Flag**: Forgetting to set `stratify=y` when evaluating models on imbalanced fraud, disease, or churn datasets.

---

### Question 27: In the lecture notebook, the loan dataset had 16 rejected (0) and 14 approved (1) applicants. What could happen if `train_test_split` was run without `stratify=y` on such a small dataset?

#### Direct Answer
With only 30 total rows (16 zeros and 14 ones), an unstratified random 80:20 split reserves only 6 rows for testing (20% × 30 = 6). Without `stratify=y`, random sampling could easily allocate 5 or 6 approved applicants to the test set and only 1 or 0 rejected applicants. This creates severe sampling bias, starving the test set of one class, rendering test accuracy unrepresentative, and altering the training prior probability learned by the model.

#### Technical Intuition & Mechanics
In `Logistic_Regression.ipynb` (Cells 11–14):
- Total records: 30. Class breakdown: `0: 16` (53.3%), `1: 14` (46.7%).
- Total test samples: $6.
- **With `stratify=y`**:
  - Training set ($24 samples): 13 zeros (54.2%) and 11 ones (45.8%).
  - Test set ($6 samples): exactly 3 zeros (50%) and 3 ones (50%).
- **Without `stratify=y`**:
  - The probability of a skewed test split (e.g., 5 ones and 1 zero) is substantial. If the test set receives 5 ones and 1 zero (83.3% positive), a naive model that predicts class 1 for every customer would achieve 83.3% test accuracy, falsely appearing highly competent.

#### Course & Real-World Example
In `Logistic_Regression.ipynb` (Cell 19 and 25):
- The test set target `y_test` produced by `stratify=y` has index values:
  `[23: 0, 9: 1, 11: 0, 3: 1, 16: 1, 6: 0]`
- Exactly three 0s and three 1s, ensuring that evaluation measures performance equally across both outcomes.

#### Interviewer Red Flags & Common Traps
- **Red Flag**: Believing that setting `random_state=42` guarantees a balanced split. `random_state` only ensures reproducibility; it does not ensure stratification.
- **Red Flag**: Thinking small sample sizes do not need stratification; small sample sizes have the *highest* statistical variance and need stratification the most.

---

### Question 28: How does severe class imbalance (e.g., 98% negative, 2% positive) impact logistic regression model training?

#### Direct Answer
In severe class imbalance, standard logistic regression models become heavily biased toward the majority class:
1. The intercept b trains to a large negative number, pulling all predicted probabilities close to 0.
2. The model can achieve 98% accuracy by naively predicting class 0 for every instance, while failing to detect a single positive case (0% recall).
3. The log-loss function is dominated by majority-class errors, leaving the optimizer with little incentive to adjust weights for the sparse positive class.

#### Technical Intuition & Mechanics
Log-loss sums error across all N samples:
J(w, b) = - (1) / (N) ≤ft[ ∑_{i ∈ Majority} ln(1 - p̂ᵢ) + ∑_{j ∈ Minority} ln(p̂ⱼ) ]
When 98% of samples are negative, the first sum contains 98 times more terms than the second sum. Even if the model predicts p̂ = 0.01 for every positive sample, the total loss penalty from the minority class is dwarfed by the majority terms. 

**Remediation Strategies**:
1. **Class Weighting (`class_weight='balanced'`)**:
   Weights the loss inversely proportional to class frequencies:
   wₖ = (N) / (K · Nₖ)
   Penalizes mistakes on the minority class significantly more heavily.
2. **Threshold Tuning**:
   Lowering the decision threshold (e.g., from 0.5 to 0.1 or 0.05).
3. **Resampling**:
   SMOTE oversampling or random undersampling.

#### Course & Real-World Example
In Session 19 Pre-Read (Section B):
- The lecture notes emphasize: *"This matters more here than in Linear Regression, because classification datasets are often imbalanced (far more non-buyers than buyers), and a lucky/unlucky split can distort your evaluation."*

#### Interviewer Red Flags & Common Traps
- **Red Flag**: Evaluating an imbalanced classifier using accuracy (`model.score()`).
- **Red Flag**: Not knowing how `class_weight='balanced'` modifies the underlying loss function in scikit-learn.

---

### Question 29: How can you prevent data leakage when preprocessing features (imputation, scaling, one-hot encoding) before training `LogisticRegression`?

#### Direct Answer
To prevent data leakage, all preprocessing transformers (such as `StandardScaler`, `SimpleImputer`, and `OneHotEncoder`) must be **fit strictly on the training set only** (`X_train`), and then applied to transform both the training set and the test set (`X_test`). Never call `.fit()` or `.fit_transform()` on the full dataset before splitting.

#### Technical Intuition & Mechanics
Data leakage occurs when information from outside the training dataset is used to create the model.
- If `StandardScaler.fit()` is called on the entire dataset:
  μ = (1) / (N_{total)} ∑_{i=1}^{N_{total}} xᵢ,    σ = \sqrt{(1) / (N_{total)} ∑_{i=1}^{N_{total}} (xᵢ - μ)²}
  The mean μ and standard deviation σ encode information about the test set's distribution into `X_train`.
- In production, unseen future test points will arrive independently. If the model relies on statistics calculated across future observations, its cross-validation and test scores will be overly optimistic, failing to generalize to production.
- **The Best Practice Architecture**:
  Encapsulate preprocessing and modeling inside a Scikit-Learn `Pipeline`:
  ```python
  from sklearn.pipeline import Pipeline
  pipeline = Pipeline([
      ('scaler', StandardScaler()),
      ('classifier', LogisticRegression())
  ])
  pipeline.fit(X_train, y_train)
  ```

#### Course & Real-World Example
- In Session 15 & 19: The workflow consistently executes `train_test_split` **first**, before fitting any models or processing test rows.

#### Interviewer Red Flags & Common Traps
- **Red Flag**: Writing `X_scaled = scaler.fit_transform(X)` followed by `train_test_split(X_scaled, y)`.
- **Red Flag**: Fitting a one-hot encoder on the test set separately, which causes mismatched column counts and column ordering between train and test matrices.

---

### Question 30: Does Logistic Regression assume that the input features are normally distributed?

#### Direct Answer
No. Logistic Regression makes **no assumption** about the probability distribution of the independent input features (X). Features can be continuous, discrete, binary, skewed, or multimodal. Logistic regression only assumes that the relationship between the features and the **log-odds (logit)** of the target variable is linear.

#### Technical Intuition & Mechanics
Unlike Linear Discriminant Analysis (LDA)—which explicitly assumes that features follow a multivariate normal distribution within each class (X | y=k \sim \mathcal{N}(μₖ, \Sigma))—Logistic Regression is a discriminative model:
- It directly models the conditional posterior distribution P(y = 1 | X).
- It does not model the marginal data distribution P(X).
- **Key Assumptions of Logistic Regression**:
  1. **Binary/Ordinal/Multinomial Target**: Dependent variable is categorical.
  2. **Linearity in the Logit**: The log-odds ln((p) / (1-p)) is a linear combination of features.
  3. **Independence of Observations**: Residuals and samples are independent (no time-series auto-correlation or grouped clustering without hierarchical modeling).
  4. **No Multicollinearity**: Features should not be perfectly correlated.

#### Course & Real-World Example
In Session 19:
- The feature matrix includes binary indicators (`is_returning` ∈ {0, 1}), integer counts (`pages_viewed`), percentages (`discount_pct`), and dollar amounts (`income`).
- None of these are Gaussian normal distributions, yet Logistic Regression models them accurately.

#### Interviewer Red Flags & Common Traps
- **Red Flag**: Stating that features must pass normality tests (like Shapiro-Wilk) before fitting a Logistic Regression model.
- **Red Flag**: Confusing the Gaussian noise assumption of OLS linear regression with the assumptions of logistic regression.
