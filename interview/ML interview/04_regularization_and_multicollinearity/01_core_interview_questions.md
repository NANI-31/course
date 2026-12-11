# Topic 04: Regularization & Multicollinearity
## File 01: Core Conceptual & Technical Interview Questions (Master Catalog)

> **Curriculum Source**: Grounded strictly in [Session 18: Regularization](file:///d:/Data/Github/course/sessions/.md/2/18.%20Regularization)  
> **Course Module**: Module 2 — Classical Machine Learning  
> **Target Audience**: Junior (L3) & Mid-Level (L4) Applied Machine Learning Engineers  
> **Architecture**: Modular 5-Level Structure (5 Level Files × 10 Questions = 50 Total Questions)  
> **Standard**: 100% pure conceptual, mathematical, and algorithmic mechanics. Strictly NO scenario wrappers.

---

## Modular Directory Organization

To facilitate targeted study and level-based revision, all 50 foundational questions are organized into dedicated modular files within the [01_core_interview_questions/](file:///d:/Data/Github/course/ML%20interview/04_regularization_and_multicollinearity/01_core_interview_questions/README.md) subfolder:

```rust
d:/Data/Github/course/ML interview/04_regularization_and_multicollinearity/01_core_interview_questions/
├── README.md                                                 // Difficulty progression rubric & level guide
├── level_01_basic_conceptual_questions.md                    // Questions 01–10: Definitions, Bias-Variance, Loss Formulations
├── level_02_understanding_and_conceptual_differences.md         // Questions 11–20: Ridge vs Lasso, L1 vs L2 Geometry, R² vs MAE/MSE
├── level_03_multicollinearity_and_coefficient_instability.md // Questions 21–30: Correlation Matrix, Volatility, Weight Apportionment
├── level_04_alpha_tuning_and_model_evaluation.md             // Questions 31–40: Hyperparameter Tuning, Negative R², Cross-Validation
└── level_05_elasticnet_and_advanced_methodological_depth.md // Questions 41–50: ElasticNet l1_ratio, Standardization, Coordinate Descent
```

---

## 50 Questions Level-by-Level Quick Index

### [Level 1: Basic Conceptual Questions (01–10)](file:///d:/Data/Github/course/ML%20interview/04_regularization_and_multicollinearity/01_core_interview_questions/level_01_basic_conceptual_questions.md)
*Focus: Foundational terminology, OLS loss limitations, bias-variance tradeoff, and mathematical penalty definitions.*
- **Question 01**: What is the fundamental goal of regularization in linear regression, and how does it alter the standard OLS optimization objective?
- **Question 02**: What is the bias-variance tradeoff in supervised regression, and where does plain Linear Regression sit when given many correlated features?
- **Question 03**: What are the two primary symptoms that indicate a linear regression model is severely overfitting the training data?
- **Question 04**: How is Mean Absolute Error (MAE) calculated, and why is it considered a scale-dependent metric?
- **Question 05**: How is Mean Squared Error (MSE) calculated, and how does squaring errors affect the penalty on large residuals compared to MAE?
- **Question 06**: How is R² (Coefficient of Determination) mathematically defined, and what does an R² score of 1.0 vs 0.0 indicate?
- **Question 07**: Can R² be negative on held-out test data? Explain the mathematical condition under which R² < 0 occurs.
- **Question 08**: In the Session 18 housing dataset (`housing_multicollinear.csv`), what target was being predicted, and what four predictor features were provided?
- **Question 09**: What mathematical penalty does Ridge regression add to the residual sum of squares, and what is its loss function formulation?
- **Question 10**: What mathematical penalty does Lasso regression add to the residual sum of squares, and what is its loss function formulation?

---

### [Level 2: Understanding & Conceptual Differences (11–20)](file:///d:/Data/Github/course/ML%20interview/04_regularization_and_multicollinearity/01_core_interview_questions/level_02_understanding_and_conceptual_differences.md)
*Focus: Comparing Ridge vs. Lasso, geometric constraint boundaries, and metric trade-offs.*
- **Question 11**: What is the fundamental difference in how Ridge and Lasso treat non-essential or redundant features?
- **Question 12**: Why can Lasso drive coefficients to exactly zero while Ridge only shrinks them asymptotically toward zero?
- **Question 13**: Explain the geometric intuition of L1 (diamond) versus L2 (spherical/circular) constraint regions during optimization.
- **Question 14**: What is the difference between scale-dependent metrics (MAE, MSE) and scale-independent metrics (R²)?
- **Question 15**: In what scenarios would an applied ML engineer select Ridge over Lasso, and vice versa?
- **Question 16**: Why does Ridge regression possess a closed-form analytical solution while Lasso requires iterative numerical optimization?
- **Question 17**: How does the magnitude of the L2 norm of the coefficient vector change as the regularization parameter `alpha` increases in Ridge?
- **Question 18**: What is the difference between L1 regularization in linear models and automated feature selection techniques like backward elimination?
- **Question 19**: When predicting a high-value real estate target in lakhs, why is an MSE of 1,099 impossible to interpret without contextual variance?
- **Question 20**: How does the Diwali budget analogy describe Ridge, and how does the wardrobe decluttering analogy describe Lasso?

---

### [Level 3: Multicollinearity & Coefficient Instability (21–30)](file:///d:/Data/Github/course/ML%20interview/04_regularization_and_multicollinearity/01_core_interview_questions/level_03_multicollinearity_and_coefficient_instability.md)
*Focus: Correlation matrices, the collinearity paradox, weight apportionment, and coefficient flipping.*
- **Question 21**: What is multicollinearity, and what working threshold for absolute Pearson correlation is typically treated as a strong relationship?
- **Question 22**: In Session 18's housing dataset, which features exhibited extreme pairwise correlation (> 0.90)?
- **Question 23**: Why can a linear regression model achieve an excellent held-out test R² (e.g., 0.998) while its individual coefficients remain completely unreliable?
- **Question 24**: Explain the mechanism of arbitrary weight allocation when two features (e.g., `square_feet` and `num_rooms`) have near-perfect correlation.
- **Question 25**: Describe the Session 18 10-seed resampling experiment: how did the coefficients of `num_rooms` and `distance_center_km` behave across random seeds?
- **Question 26**: Why does collinearity cause the sign of a regression coefficient to flip (e.g., bedrooms receiving a negative coefficient)?
- **Question 27**: How does Ridge regression stabilize coefficient variance across correlated predictors compared to plain OLS?
- **Question 28**: Does multicollinearity violate the mathematical assumptions required for OLS to make accurate overall predictions?
- **Question 29**: What happens to the matrix `(XᵀX)` in the normal equation `w = (XᵀX)⁻¹ Xᵀy` when severe multicollinearity is present?
- **Question 30**: How does Ridge regression's `(XᵀX + αI)⁻¹` solve the near-singular matrix inversion problem of collinear data?

---

### [Level 4: Hyperparameter Tuning & Model Evaluation (31–40)](file:///d:/Data/Github/course/ML%20interview/04_regularization_and_multicollinearity/01_core_interview_questions/level_04_alpha_tuning_and_model_evaluation.md)
*Focus: The α dial, validation splitting, negative R² proofs, and underfitting traps.*
- **Question 31**: Explain the "dial" mental model for the hyperparameter `alpha` (or `lambda`): what happens at `alpha = 0`, moderate `alpha`, and `alpha → ∞`?
- **Question 32**: Walk through the step-by-step arithmetic proof demonstrating that actuals `[1, 2, 3]` and predictions `[2, 3, 4]` yield an R² of -0.5.
- **Question 33**: What is the danger of setting `alpha` excessively high in Ridge or Lasso regression?
- **Question 34**: How should an engineer tune `alpha` in Scikit-Learn without causing data leakage into the test set?
- **Question 35**: In Session 18's `housing_extended.csv` experiment, how did test R² and the number of active features evolve as Lasso's `alpha` scaled from 0.01 to 10?
- **Question 36**: Why is tuning `alpha` on a single validation split riskier than using k-fold cross-validation?
- **Question 37**: What does a plateau in test R² across multiple orders of magnitude of `alpha` indicate about a dataset?
- **Question 38**: How do Scikit-Learn's `RidgeCV` and `LassoCV` estimators automate hyperparameter tuning efficiently?
- **Question 39**: If a plain LinearRegression achieves train R² = 0.979 and test R² = 0.917, what does this performance gap indicate, and how does regularization help?
- **Question 40**: What is the relationship between model complexity, effective degrees of freedom, and the regularization strength `alpha`?

---

### [Level 5: ElasticNet & Advanced Methodological Depth (41–50)](file:///d:/Data/Github/course/ML%20interview/04_regularization_and_multicollinearity/01_core_interview_questions/level_05_elasticnet_and_advanced_methodological_depth.md)
*Focus: ElasticNet mechanics, `l1_ratio` search, mandatory feature standardization, and coordinate descent.*
- **Question 41**: What is ElasticNet regression, and what mathematical problem in pure Lasso does it overcome when dealing with groups of correlated features?
- **Question 42**: How does the `l1_ratio` parameter in Scikit-Learn's `ElasticNet` control the balance between L1 and L2 penalties?
- **Question 43**: What common junior trap occurs when tuning ElasticNet by sweeping only `alpha` while leaving `l1_ratio` at its default value?
- **Question 44**: Why is feature standardization (`StandardScaler`) strictly mandatory before applying Ridge, Lasso, or ElasticNet penalties?
- **Question 45**: What happens mathematically if you regularize unstandardized features where one feature is measured in square feet (800–2500) and another in rooms (3–7)?
- **Question 46**: Why is the intercept term `w₀` (bias) typically excluded from the regularization penalty in Ridge and Lasso?
- **Question 47**: How does coordinate descent solve the non-differentiable L1 loss function at `w = 0` in Lasso regression?
- **Question 48**: In what situation would plain Linear Regression outperform both Ridge and Lasso on held-out test data?
- **Question 49**: How does L2 weight decay in deep learning neural networks directly relate to Ridge regression's L2 penalty in linear models?
- **Question 50**: What is the complete decision framework for choosing between OLS, Ridge, Lasso, and ElasticNet when deploying a tabular regression model?
