# Topic 05: Logistic Regression & Decision Boundaries
## Comprehensive Machine Learning Interview Guide & Question Suite

> **Curriculum Alignment**: Grounded strictly in [Session 19: Logistic Regression](file:///d:/Data/Github/course/sessions/.md/2/19.%20Logistic%20Regression)  
> **Master Track**: [ML Interview Preparation Track](file:///d:/Data/Github/course/ML%20interview/README.md)  
> **Target Audience**: Junior (L3) & Mid-Level (L4) Applied Machine Learning Engineers  
> **Status**: **100% COMPLETE** (All 110 Unified Questions, Code Implementations & Answers Populated)

---

## 1. Topic Architecture & Deliverables

Topic 05 covers the fundamental transition from predicting continuous numerical values to modeling discrete class probabilities and establishing linear decision boundaries.

```rust
05_logistic_regression_and_decision_boundaries/
├── README.md                                  # Topic 05 index & study guide (This file)
├── 01_core_interview_questions.md             # Master unified 50 Q&A + follow-ups (105.8 KB)
│
├── 01_core_interview_questions/               # Modularized Difficulty-Tiered Subfolder
│   ├── README.md                              # Subfolder table of contents & concept map
│   ├── level_01_basic_conceptual_questions.md             # Q01–Q10: OLS failure, Sigmoid, Classification vs Regression
│   ├── level_02_understanding_and_conceptual_differences.md # Q11–Q20: Odds, Log-loss, MLE, Decision boundaries, Softmax
│   ├── level_03_data_preparation_and_encoding.md          # Q21–Q30: Categorical encoding, Scaling, Stratification
│   ├── level_04_scikit_learn_mechanics_and_thresholds.md  # Q31–Q40: predict_proba(), 0.5 threshold, Asymmetric costs
│   └── level_05_advanced_edge_cases_and_multiclass.md     # Q41–Q50: Multiclass, Convergence, Separation, C parameter
│
├── 02_code_based_questions.md                 # 10 Scikit-Learn coding challenges + full solutions (21.4 KB)
├── 03_output_prediction_questions.md          # 10 Code tracing & dimension calculations + answers (12.8 KB)
├── 04_debug_based_questions.md                # 10 Broken scripts with silent data bugs + corrected code (12.6 KB)
├── 05_interview_mistakes_questions.md         # 10 Common candidate blunders + counter-responses (12.2 KB)
├── 06_interview_trap_questions.md             # 10 Trick interview questions + precision responses (14.2 KB)
└── 07_scenario_based_questions.md             # 10 Production architectural scenarios + systems (16.8 KB)
```

---

## 2. Core Curriculum Concepts Ingested from Session 19

| Core Concept Area | Mathematical Formulation | Scikit-Learn / Implementation Detail |
| :--- | :--- | :--- |
| **Sigmoid Squashing** | σ(z) = 1 / (1 + e⁻ᶻ) | Maps unbounded scores z = wᵀ x + b ∈ (-∞, +∞) into valid probabilities p̂ ∈ (0, 1). |
| **Decision Boundary** | w₁ x₁ + ... + wₙ xₙ + b = 0 | Occurs strictly where z = 0 under default threshold τ = 0.5. Hyperplane is linear in feature space. |
| **Log-Loss / Cross-Entropy** | J(w) = - (1) / (N) ∑ [y ln(p̂) + (1-y)ln(1-p̂)] | Convex loss function derived via Maximum Likelihood Estimation; avoids non-convex MSE plateaus. |
| **Threshold Adjustment** | ŷ = \mathbb{I}(P(y=1 | X) ≥ τ) | Custom thresholding via `(model.predict_proba(X)[:, 1] >= tau).astype(int)` to optimize asymmetric costs. |
| **Multiclass Softmax** | P(y=k | x) = eᶻᵏ / (∑_{j=1}^K eᶻʲ) | Generalization of Sigmoid for K ≥ 3 classes; requires `max_iter=1000` to prevent solver convergence warnings. |
| **2D Coefficient Trap** | `shape == (1, n_features)` | Indexing `model.coef_[0]` is required when pairing feature names via `zip(X.columns, model.coef_[0])`. |

---

## 3. Study & Preparation Recommendations

1. **Master the Two-Stage Flow**: Always explain Logistic Regression in two sequential steps: linear combination z = wᵀ x + b followed by non-linear squashing σ(z).
2. **Inspect Coefficients**: Don't rely on 100% accuracy alone; examine `model.coef_` signs to detect data anomalies (such as negative credit score weights in the lecture loan dataset).
3. **Understand Thresholding**: Never equate `.predict()` with the model itself; `.predict()` is merely an arbitrary 0.5 threshold applied to continuous probabilities from `.predict_proba()`.
