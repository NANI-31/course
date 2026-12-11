# Topic 05: Logistic Regression & Decision Boundaries
## Module 01: Core Interview Questions Architecture

> **Curriculum Alignment**: Grounded strictly in [Session 19: Logistic Regression](file:///d:/Data/Github/course/sessions/.md/2/19.%20Logistic%20Regression)  
> **Parent Directory**: [05_logistic_regression_and_decision_boundaries/](file:///d:/Data/Github/course/ML%20interview/05_logistic_regression_and_decision_boundaries/)  
> **Target Audience**: Junior (L3) & Mid-Level (L4) Applied Machine Learning Engineers  
> **Total Questions**: 50 Core Questions + 100 Deep Follow-ups (Comprehensive Verified Answers)

---

### Architectural Structure & Level Breakdown

The 50 core conceptual and technical interview questions for **Topic 05** are organized into five progressive, difficulty-tiered files. Each question includes a direct answer, technical intuition and mathematical mechanics, concrete real-world / course examples, and common interview red flags.

| Level File | Question Range | Focus Area & Curriculum Anchors |
| :--- | :---: | :--- |
| [level_01_basic_conceptual_questions.md](file:///d:/Data/Github/course/ML%20interview/05_logistic_regression_and_decision_boundaries/01_core_interview_questions/level_01_basic_conceptual_questions.md) | Q01 – Q10 | Classification vs Regression, OLS failure for probabilities, Sigmoid function intuition & asymptotic limits, decision boundary definition, `predict()` vs `predict_proba()`, and `model.score()` accuracy. |
| [level_02_understanding_and_conceptual_differences.md](file:///d:/Data/Github/course/ML%20interview/05_logistic_regression_and_decision_boundaries/01_core_interview_questions/level_02_understanding_and_conceptual_differences.md) | Q11 – Q20 | Probability vs Odds & Log-odds, non-convexity of MSE for classification, Maximum Likelihood Estimation & Log-Loss, linear boundaries from non-linear curves, outlier sensitivity, and multiclass Softmax intuition. |
| [level_03_data_preparation_and_encoding.md](file:///d:/Data/Github/course/ML%20interview/05_logistic_regression_and_decision_boundaries/01_core_interview_questions/level_03_data_preparation_and_encoding.md) | Q21 – Q30 | Dropping non-predictive IDs (`applicant_id`), Ordinal vs One-Hot encoding (`employment_type`), feature scaling necessities for gradient/lbfgs solvers, `stratify=y` mechanics, class imbalance impacts, and leakage prevention. |
| [level_04_scikit_learn_mechanics_and_thresholds.md](file:///d:/Data/Github/course/ML%20interview/05_logistic_regression_and_decision_boundaries/01_core_interview_questions/level_04_scikit_learn_mechanics_and_thresholds.md) | Q31 – Q40 | 2D `model.coef_` shape indexing traps, manual probability computation (`sum(w*x)` + sigmoid), scientific notation in `predict_proba`, custom threshold implementation, asymmetric cost trade-offs (0.3 vs 0.7), and accuracy limits. |
| [level_05_advanced_edge_cases_and_multiclass.md](file:///d:/Data/Github/course/ML%20interview/05_logistic_regression_and_decision_boundaries/01_core_interview_questions/level_05_advanced_edge_cases_and_multiclass.md) | Q41 – Q50 | Solver convergence warnings (`max_iter=1000`), complete separation & weight explosion, L2 regularization & the `C` parameter, One-vs-Rest vs Multinomial Softmax, `model.classes_` alignment, non-linear feature engineering, and multicollinearity. |

---

### Master Concept Map

```rust
SESSION 19 LOGISTIC REGRESSION CONCEPT MAP:
[Linear Regression Line: z = w·x + b] ──(Unbounded Range: -∞ to +∞)──> [Breaks for Probabilities]
                   │
                   ▼ Passed into Sigmoid Activation
[Sigmoid Function: σ(z) = 1 / (1 + e⁻ᶻ)] ──(Squashes to Range: 0 to 1)──> [P(y=1 | x)]
                   │
         ┌─────────┴─────────┐
         ▼                   ▼
[Decision Boundary: z=0]   [Decision Threshold: τ = 0.5]
  w·x + b = 0 (Linear)       P(y=1) ≥ τ ──> Predict 1
                             P(y=1) < τ ──> Predict 0
                                     │
                    ┌────────────────┴────────────────┐
                    ▼                                 ▼
         [Lower Threshold: τ = 0.3]        [Raise Threshold: τ = 0.7]
         - Wider net (High Recall)         - Conservative (High Precision)
         - Fraud, Disease Screening        - Expensive Marketing Actions
```
