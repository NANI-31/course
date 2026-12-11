# Topic 03: Linear Regression & Gradient Descent Mechanics
## Master Navigation Index & Module Overview

> **Curriculum Source**: Grounded strictly in [Session 17: Linear Regression](file:///d:/Data/Github/course/sessions/.md/2/17.%20Linear%20Regression)  
> **Master Curriculum**: [ML interview/README.md](file:///d:/Data/Github/course/ML%20interview/README.md)  
> **Target Audience**: Junior (L3) and Mid-Level (L4) Applied Machine Learning Engineers  
> **Status**: **100% Completed** — Unified Question Prompts & Verified Solutions Across All Files.

---

### Module Overview

This module covers the core mathematical, algorithmic, and applied principles of Linear Regression and Gradient Descent optimization, derived directly from Session 17. It bridges the intuitive concept of machine learning as pattern recognition with mathematical optimization: from the simple line equation `y = mx + c` to multi-dimensional hyperplanes, calculus-driven loss derivation, iterative gradient updates, Scikit-Learn model parameter recovery, and evaluation metric sensitivities (MAE, MSE, RMSE).

```rust
TOPIC 03 PRODUCTION LINEAR REGRESSION PIPELINE:
┌─────────────────────────────────┐
│     Raw Continuous Data         │  (e.g., housing_data.csv: sqft, bedrooms, age)
└────────────────┬────────────────┘
                 │ 
                 ▼
┌─────────────────────────────────┐
│  Exploratory Correlation & EDA  │  • df.describe(), df.isnull().sum()
│                                 │  • df.corr() to inspect predictor relationships
└────────────────┬────────────────┘
                 │
                 ▼
┌─────────────────────────────────┐
│  Data Partitioning (80:20)      │  • X = df[['sqft', 'bedrooms', 'age_years']]
│                                 │  • y = df['price_lakhs'], random_state=45
└────────────────┬────────────────┘
                 │
                 ▼
┌─────────────────────────────────┐
│  Optimization & Model Fitting   │  • From-scratch update: m = m - α · ((1/N) ∑(ŷ - y)·x)
│                                 │  • Scikit-Learn: LinearRegression().fit(X_train, y_train)
└────────────────┬────────────────┘
                 │
                 ▼
┌─────────────────────────────────┐
│  Parameter Recovery & Metrics   │  • model.coef_ (feature slopes) & model.intercept_ (c)
│                                 │  • Evaluate on X_test: MAE, MSE, and RMSE
└─────────────────────────────────┘
```

---

### Master File Directory & Navigation

All files contain full original problem statements, function signatures, constraints, and test scenarios.

| File / Folder | Type | Item Count | Core Focus & Coverage |
| :--- | :--- | :--- | :--- |
| **[01_core_interview_questions.md](file:///d:/Data/Github/course/ML%20interview/03_linear_regression_and_gradient_descent/01_core_interview_questions.md)** | Master Index | 50 Questions | Central index for all 50 primary conceptual questions linking to modular level files. |
| **[01_core_interview_questions/](file:///d:/Data/Github/course/ML%20interview/03_linear_regression_and_gradient_descent/01_core_interview_questions/README.md)** | Modular Folder | 50 Questions | Progressive level files across 5 distinct conceptual tiers. |
| ↳ [level_01_basic_conceptual_questions.md](file:///d:/Data/Github/course/ML%20interview/03_linear_regression_and_gradient_descent/01_core_interview_questions/level_01_basic_conceptual_questions.md) | Level 1 | Q01–Q10 | Pattern recognition, `y = mx + c`, slopes, intercepts, residuals, best-fit line definition, correlation checks. |
| ↳ [level_02_understanding_and_conceptual_differences.md](file:///d:/Data/Github/course/ML%20interview/03_linear_regression_and_gradient_descent/01_core_interview_questions/level_02_understanding_and_conceptual_differences.md) | Level 2 | Q11–Q20 | Error cancellation, Squared vs Absolute Loss, smooth differentiability, MLE connection, `1/2` factor calculus. |
| ↳ [level_03_gradient_descent_mechanics_and_updates.md](file:///d:/Data/Github/course/ML%20interview/03_linear_regression_and_gradient_descent/01_core_interview_questions/level_03_gradient_descent_mechanics_and_updates.md) | Level 3 | Q21–Q30 | Iterative loops, `m = 0` starting condition, gradient derivation, learning rate tradeoffs, `zip()` pairing. |
| ↳ [level_04_scikit_learn_fitting_and_coefficients.md](file:///d:/Data/Github/course/ML%20interview/03_linear_regression_and_gradient_descent/01_core_interview_questions/level_04_scikit_learn_fitting_and_coefficients.md) | Level 4 | Q31–Q40 | Scikit-Learn `LinearRegression`, 2D feature matrix requirement, recovering `coef_` and `intercept_`, feature signs. |
| ↳ [level_05_evaluation_metrics_and_residuals.md](file:///d:/Data/Github/course/ML%20interview/03_linear_regression_and_gradient_descent/01_core_interview_questions/level_05_evaluation_metrics_and_residuals.md) | Level 5 | Q41–Q50 | MAE vs MSE vs RMSE, metric units, outlier sensitivity, mathematical condition where RMSE > MSE, residual checks. |
| **[02_code_based_questions.md](file:///d:/Data/Github/course/ML%20interview/03_linear_regression_and_gradient_descent/02_code_based_questions.md)** | Hands-on Coding | 12 Challenges | Applied coding challenges: from-scratch gradient descent, gradient step functions, pure Python metric suites, Scikit-Learn pipelines. |
| **[03_output_prediction_questions.md](file:///d:/Data/Github/course/ML%20interview/03_linear_regression_and_gradient_descent/03_output_prediction_questions.md)** | Output Prediction | 12 Challenges | Mental code-tracing snippets: step 1 gradient values, 4-house metric derivations, 2D reshape requirements, coefficient outputs. |
| **[04_debug_based_questions.md](file:///d:/Data/Github/course/ML%20interview/03_linear_regression_and_gradient_descent/04_debug_based_questions.md)** | Diagnostic Debugging | 12 Challenges | Broken code snippets with silent bugs: missing learning rate, reversed error formula (`y - p`), 1D feature array shape errors. |
| **[05_interview_mistakes_questions.md](file:///d:/Data/Github/course/ML%20interview/03_linear_regression_and_gradient_descent/05_interview_mistakes_questions.md)** | Anti-Pattern Analysis | 12 Challenges | Flawed candidate interview explanations: "RMSE is always smaller than MSE", "dropping moderate correlation features", "multiple intercepts". |
| **[06_interview_trap_questions.md](file:///d:/Data/Github/course/ML%20interview/03_linear_regression_and_gradient_descent/06_interview_trap_questions.md)** | Trick & Edge Cases | 12 Challenges | Deep conceptual traps: fraction MSE paradox (`MSE < 1.0`), non-differentiable absolute loss kink, negative gradient ascent trap. |
| **[07_scenario_based_questions.md](file:///d:/Data/Github/course/ML%20interview/03_linear_regression_and_gradient_descent/07_scenario_based_questions.md)** | Applied Production Scenarios | 10 Deep Scenarios | Real-world case studies: property valuation engines, cloud compute spend forecasting, delivery transit time estimation, healthcare length-of-stay. |

---

### Core Conceptual Milestones Enforced

1. **The Straight Line & Plane Formulations**:
   - Simple: `y = mx + c` (slope `m`, single intercept `c`).
   - Multiple: `y = m₁x₁ + m₂x₂ + m₃x₃ + c` (one slope per feature, exactly **one** intercept).
2. **Loss Function Calculus & Differentiability**:
   - `L = ½ · (ŷ - y)²` where `ŷ = mx`.
   - `∂L/∂m = (ŷ - y) · x = error · x`.
   - The factor `½` eliminates the constant `2` resulting from power-rule differentiation.
3. **Iterative Parameter Optimization**:
   - Average gradient across `N` points: `gradient = (1/N) · ∑(errorᵢ · xᵢ)`.
   - Parameter update: `m = m - α · gradient`.
   - Moving in the opposite direction of the gradient guarantees descending the error surface.
4. **Scikit-Learn Implementation Standards**:
   - Pure Python standard library, Pandas, and Scikit-Learn exclusively.
   - **Zero NumPy rule enforced** across all coding exercises and verification scripts.
   - Feature matrix `X` must be two-dimensional (`DataFrame` or 2D list/array).
5. **Evaluation Metric Sensitivity**:
   - `MAE = (1/n) · ∑ |yᵢ - ŷᵢ|` (linear penalty, robust to outliers).
   - `MSE = (1/n) · ∑ (yᵢ - ŷᵢ)²` (quadratic penalty, sensitive to outliers).
   - `RMSE = √MSE` (restores original target units).
