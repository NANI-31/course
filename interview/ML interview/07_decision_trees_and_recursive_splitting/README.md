# Topic 07: Decision Trees & Greedy Recursive Splitting
## Master Navigation Index & Module Overview

> **Curriculum Source**: Grounded strictly in [Session 21: Decision Trees](file:///d:/Data/Github/course/sessions/.md/2/21.%20Decision%20Trees)  
> **Master Curriculum**: [ML interview/README.md](file:///d:/Data/Github/course/ML%20interview/README.md)  
> **Target Audience**: Junior (L3) and Mid-Level (L4) Applied Machine Learning Engineers  
> **Status**: **In Progress** — Modular Scaffolding Established; Level 01–03 Core Q&A Complete.

---

### Module Overview

This module covers the theory, mathematics, Scikit-Learn implementation, diagnostic debugging, and production interpretability of **Decision Trees and Greedy Recursive Splitting**, derived from Session 21. It examines why non-linear decision boundaries require recursive rule partitioning, the exact arithmetic of Gini impurity and Information Gain, hyperparameter regularization (`max_depth`, `min_samples_split`, `min_samples_leaf`), feature scaling invariance, and single-prediction explanation paths using `decision_path`.

```rust
TOPIC 07 RECURSIVE PARTITIONING ARCHITECTURE:
┌────────────────────────────────────────────────────────┐
│               Root Node: 100% Training Data            │  (Breast Cancer: 455 samples, Gini = 0.470)
│                                                        │  (Loan Approval: 240 samples, Gini = 0.471)
└───────────────────────────┬────────────────────────────┘
                            │
              Exhaustive Split Search:
              Minimizes Weighted Child Gini
              Maximizes Information Gain
                            │
             ┌──────────────┴──────────────┐
             ▼                             ▼
┌───────────────────────────┐ ┌───────────────────────────┐
│ Decision Node (Left)      │ │ Decision Node (Right)     │  worst concave points <= 0.1465
│ N = 303, Gini = 0.162     │ │ N = 152, Gini = 0.088     │  (or credit_score <= 665.5)
└────────────┬──────────────┘ └─────────────┬─────────────┘
             │                              │
     Subsequent Splits:             Subsequent Splits:
     worst perimeter <= 114.45      worst perimeter <= 106.05
             │                              │
             ▼                              ▼
┌───────────────────────────┐ ┌───────────────────────────┐
│ Leaf Node: Benign Class   │ │ Leaf Node: Malignant Class│  Majority class probability
│ Decision Path Explainable │ │ Decision Path Explainable │  Zero feature scaling required
└───────────────────────────┘ └───────────────────────────┘
```

---

### Master File Directory & Navigation

| File / Folder | Type | Item Count | Status | Core Focus & Coverage |
| :--- | :--- | :--- | :--- | :--- |
| **[01_core_interview_questions.md](file:///d:/Data/Github/course/ML%20interview/07_decision_trees_and_recursive_splitting/01_core_interview_questions.md)** | Master Index | 50 Questions | **Complete** | Central index for all 50 primary conceptual questions linking to modular level files. |
| **[01_core_interview_questions/](file:///d:/Data/Github/course/ML%20interview/07_decision_trees_and_recursive_splitting/01_core_interview_questions/README.md)** | Modular Folder | 50 Questions | **Complete** | Modular subfolder containing 5 level files (10 questions each) with verified answers. |
| ↳ [level_01_basic_conceptual_questions.md](file:///d:/Data/Github/course/ML%20interview/07_decision_trees_and_recursive_splitting/01_core_interview_questions/level_01_basic_conceptual_questions.md) | Level 1 | Q01–Q10 | **Complete** | Tree anatomy, root/decision/leaf nodes, greedy splitting intuition, rule chains, and `plot_tree`. |
| ↳ [level_02_understanding_and_conceptual_differences.md](file:///d:/Data/Github/course/ML%20interview/07_decision_trees_and_recursive_splitting/01_core_interview_questions/level_02_understanding_and_conceptual_differences.md) | Level 2 | Q11–Q20 | **Complete** | Non-linear boundaries, scaling invariance, implicit feature selection, step functions, and variance. |
| ↳ [level_03_gini_impurity_and_splitting_math.md](file:///d:/Data/Github/course/ML%20interview/07_decision_trees_and_recursive_splitting/01_core_interview_questions/level_03_gini_impurity_and_splitting_math.md) | Level 3 | Q21–Q30 | **Complete** | Step-by-step Gini calculations, boundary limits [0, 0.5], weighted child Gini, and Information Gain. |
| ↳ [level_04_hyperparameters_and_pruning_mechanics.md](file:///d:/Data/Github/course/ML%20interview/07_decision_trees_and_recursive_splitting/01_core_interview_questions/level_04_hyperparameters_and_pruning_mechanics.md) | Level 4 | Q31–Q40 | **Complete** | `max_depth`, `min_samples_split`, `min_samples_leaf`, train vs. test overfitting gap, and early stopping. |
| ↳ [level_05_feature_importance_and_interpretability.md](file:///d:/Data/Github/course/ML%20interview/07_decision_trees_and_recursive_splitting/01_core_interview_questions/level_05_feature_importance_and_interpretability.md) | Level 5 | Q41–Q50 | **Complete** | Mean Decrease in Impurity (`feature_importances_`), `decision_path` tracing, and stakeholder narration. |
| **[02_code_based_questions.md](file:///d:/Data/Github/course/ML%20interview/07_decision_trees_and_recursive_splitting/02_code_based_questions.md)** | Hands-on Coding | 10 Challenges | **Complete (Phase 1)** | Pure Python/Pandas coding: custom Gini splitters, decision path extraction, and pruning sweeps. |
| **[03_output_prediction_questions.md](file:///d:/Data/Github/course/ML%20interview/07_decision_trees_and_recursive_splitting/03_output_prediction_questions.md)** | Output Prediction | 10 Challenges | **Complete (Q&A)** | Code tracing challenges: `tree_.impurity`, node sample counts, leaf index arrays, and score outputs. |
| **[04_debug_based_questions.md](file:///d:/Data/Github/course/ML%20interview/07_decision_trees_and_recursive_splitting/04_debug_based_questions.md)** | Diagnostic Debugging | 10 Challenges | **Complete (Q&A)** | Diagnosing broken trees: unpruned memorization, continuous target in classifier, and split leakage. |
| **[05_interview_mistakes_questions.md](file:///d:/Data/Github/course/ML%20interview/07_decision_trees_and_recursive_splitting/05_interview_mistakes_questions.md)** | Anti-Pattern Analysis | 10 Challenges | **Complete (Q&A)** | Flawed candidate assumptions: "scaling required", "low root Gini = good model", and train score obsession. |
| **[06_interview_trap_questions.md](file:///d:/Data/Github/course/ML%20interview/07_decision_trees_and_recursive_splitting/06_interview_trap_questions.md)** | Trick & Edge Cases | 10 Challenges | **Complete (Q&A)** | High-cardinality feature bias, identical Gini ties, collinear features, and diagonal boundary staircases. |
| **[07_scenario_based_questions.md](file:///d:/Data/Github/course/ML%20interview/07_decision_trees_and_recursive_splitting/07_scenario_based_questions.md)** | Applied Production Scenarios | 10 Deep Scenarios | **Complete (Q&A)** | Applied business cases: medical tumor diagnostics, regulatory bank loan compliance, and churn triage. |

---

### Core Conceptual Milestones Enforced

1. **Orthogonal Decision Boundaries**: Chaining simple single-feature inequalities (`feature_i <= threshold`) to approximate curved, non-linear class separations.
2. **Feature Scale Invariance**: Proving why monotonic scaling transformations have zero impact on split selection or accuracy.
3. **Gini Impurity & Information Gain**: Evaluating split quality via `Gini = 1 - ∑(pᵢ²)` and selecting the threshold that maximizes `Gini_parent - Weighted_Gini_children`.
4. **Overfitting by Depth**: Tracking the divergence between 100% training accuracy and degraded test accuracy in unpruned trees (`max_depth=None`).
5. **Stakeholder Interpretability**: Converting `tree.decision_path(sample)` outputs into natural-language business explanations.
