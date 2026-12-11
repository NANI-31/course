# Topic 08: 01 Core Interview Questions — Modular Directory

> **Topic Anchor**: [08_random_forests_and_ensemble_methods/README.md](file:///d:/Data/Github/course/ML%20interview/08_random_forests_and_ensemble_methods/README.md)  
> **Course Grounding**: [Session 22: Random Forests & Ensemble Methods](file:///d:/Data/Github/course/sessions/.md/2/22.%20Random%20Forests%20&%20Ensemble%20Methods)  
> **Master Consolidated Catalog**: [01_core_interview_questions.md](file:///d:/Data/Github/course/ML%20interview/08_random_forests_and_ensemble_methods/01_core_interview_questions.md)  
> **Target Engineering Level**: Junior (L3) & Mid-Level (L4) Applied Machine Learning Engineers  
> **Policy**: Pure Conceptual & Algorithmic Mechanics (No Scenarios). Zero NumPy. Pure Unicode math.

---

## Modular Level Navigation

This directory divides the 50 Core Conceptual Questions into 5 difficulty levels, each containing 10 questions followed directly by comprehensive, mathematically sound, production-ready answer keys:

| Level File | Level Name | Question Range | Core Themes Covered |
|---|---|---|---|
| [level_01_basic_conceptual_questions.md](file:///d:/Data/Github/course/ML%20interview/08_random_forests_and_ensemble_methods/01_core_interview_questions/level_01_basic_conceptual_questions.md) | Level 1: Basic Conceptual Foundations | Q01 – Q10 | Decision tree greediness, Gini drops, overfitting, ensemble definition, wisdom of the crowd, democracy in aggregation, voting vs averaging, base learners, parallel vs sequential ensembles. |
| [level_02_understanding_and_conceptual_differences.md](file:///d:/Data/Github/course/ML%20interview/08_random_forests_and_ensemble_methods/01_core_interview_questions/level_02_understanding_and_conceptual_differences.md) | Level 2: Understanding & Conceptual Differences | Q11 – Q20 | Pruning vs pre-pruning, Single tree vs forest, performance vs interpretability, parametric vs non-parametric, feature scaling invariance, correlation among trees, extrapolation limits. |
| [level_03_bagging_and_feature_sampling.md](file:///d:/Data/Github/course/ML%20interview/08_random_forests_and_ensemble_methods/01_core_interview_questions/level_03_bagging_and_feature_sampling.md) | Level 3: Bagging & Feature Sampling Mechanics | Q21 – Q30 | Bootstrap sampling with replacement (~63.2% unique rows), Out-Of-Bag (OOB) validation, variable sampling at each split, `max_features` defaults (`√p`), tree decorrelation, `random_state` seeds. |
| [level_04_random_forest_hyperparameters_and_tuning.md](file:///d:/Data/Github/course/ML%20interview/08_random_forests_and_ensemble_methods/01_core_interview_questions/level_04_random_forest_hyperparameters_and_tuning.md) | Level 4: Hyperparameters & Tuning Dynamics | Q31 – Q40 | `n_estimators` diminishing returns and plateaus, why more trees do not overfit, `max_depth` constraints, `min_samples_split`, `min_samples_leaf`, sweet spot train/test curves, computational scaling. |
| [level_05_advanced_conceptual_and_methodological_depth.md](file:///d:/Data/Github/course/ML%20interview/08_random_forests_and_ensemble_methods/01_core_interview_questions/level_05_advanced_conceptual_and_methodological_depth.md) | Level 5: Advanced Methodological Depth | Q41 – Q50 | Model introspection via `rf.estimators_`, tree disagreements, MDI feature importances, cardinality bias, 2D input requirements, `joblib` serialization, leakage hygiene, multi-collinearity robustness. |

---

## Answer Key Structure Standard

Every question across all 5 level files adheres strictly to the following 4-part bar-raiser response template:
1. **Direct Answer (Elevator Pitch)**: 2 crisp, executive sentences answering the core question.
2. **Technical Intuition & Mechanics**: How it functions under the hood using readable Unicode math.
3. **Course & Real-World Example**: Concrete illustrations from Breast Cancer, Iris, and Loan Approval datasets.
4. **Interviewer Traps & Red Flags**: Common false assumptions and anti-patterns that disqualify junior candidates.
