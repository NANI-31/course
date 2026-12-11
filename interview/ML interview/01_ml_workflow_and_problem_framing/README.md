# Topic 01: Machine Learning Workflow & Problem Framing
## Master Navigation Index & Module Overview

> **Curriculum Source**: Grounded strictly in [Session 15: ML Workflow & Problem Framing](file:///d:/Data/Github/course/sessions/.md/2/15.%20ML%20Workflow%20%26%20Problem%20Framing)  
> **Master Curriculum**: [ML interview/README.md](file:///d:/Data/Github/course/ML%20interview/README.md)  
> **Target Audience**: Junior (L3) and Mid-Level (L4) Applied Machine Learning Engineers  
> **Status**: **100% Completed** — Unified Question Prompts & Verified Solutions Across All Files.

---

### Module Overview

This module establishes the foundational methodologies of applied classical machine learning, derived from Session 15. It covers the complete translation of ambiguous business objectives into actionable ML formulations, data partitioning integrity, non-predictive identifier handling, cross-validation mechanics, sanity baseline benchmarking, and asymmetric error cost trade-offs.

```rust
TOPIC 01 PRODUCTION WORKFLOW ARCHITECTURE:
┌─────────────────────────────────┐
│     Raw Business Context        │  (e.g., Asian Paints festival demand spikes)
└────────────────┬────────────────┘
                 │ 
                 ▼
┌─────────────────────────────────┐
│  Four Core Building Blocks      │  1. Target (y)      3. Success Metric (MAE)
│                                 │  2. Features (X)    4. Business Decision (Stock)
└────────────────┬────────────────┘
                 │
                 ▼
┌─────────────────────────────────┐
│  Feature Curation & Sanitizing  │  • Drop non-predictive keys ('customer_id')
│                                 │  • Separate features X (2D) and target y (1D)
└────────────────┬────────────────┘
                 │
                 ▼
┌─────────────────────────────────┐
│  Holdout Partition Integrity   │  • test_size=0.2, random_state=1, stratify=y
│                                 │  • 5-Fold Cross-Validation for model validation
└────────────────┬────────────────┘
                 │
                 ▼
┌─────────────────────────────────┐
│  Sanity Baseline Benchmarking   │  • DummyClassifier(strategy='most_frequent')
│                                 │  • DummyRegressor(strategy='mean')
└─────────────────────────────────┘
```

---

### Master File Directory & Navigation

All files contain the full original question statements, function signatures, constraints, and test scenarios, followed immediately by their verified solutions, mechanics explanations, and automated test assertions.

| File / Folder | Type | Item Count | Total Lines | Core Focus & Coverage |
| :--- | :--- | :--- | :--- | :--- |
| **[01_core_interview_questions.md](file:///d:/Data/Github/course/ML%20interview/01_ml_workflow_and_problem_framing/01_core_interview_questions.md)** | Master Index | 50 Questions | 90 lines | Central index for all 50 primary conceptual questions with direct links to modular level files. |
| **[01_core_interview_questions/](file:///d:/Data/Github/course/ML%20interview/01_ml_workflow_and_problem_framing/01_core_interview_questions/README.md)** | Modular Folder | 50 Questions | 5 Files | Detailed, structured answers across 5 levels (Elevator Pitch, Mechanics, Scikit-Learn code, Traps). |
| ↳ [level_01_basic_conceptual_questions.md](file:///d:/Data/Github/course/ML%20interview/01_ml_workflow_and_problem_framing/01_core_interview_questions/level_01_basic_conceptual_questions.md) | Level 1 | Q01–Q10 | 450 lines | Definition of ML, learning patterns from data, the 4 building blocks, target vs. features, supervised vs. unsupervised, regression vs. classification vs. clustering. |
| ↳ [level_02_understanding_and_conceptual_differences.md](file:///d:/Data/Github/course/ML%20interview/01_ml_workflow_and_problem_framing/01_core_interview_questions/level_02_understanding_and_conceptual_differences.md) | Level 2 | Q11–Q20 | 430 lines | Supervised boundaries, continuous vs. categorical numbers, why clustering can't name classes, business vs. ML problem translation. |
| ↳ [level_03_train_test_split_and_data_preparation.md](file:///d:/Data/Github/course/ML%20interview/01_ml_workflow_and_problem_framing/01_core_interview_questions/level_03_train_test_split_and_data_preparation.md) | Level 3 | Q21–Q30 | 410 lines | Holdout splitting rationale, study exam analogy, 80:20 convention, `test_size`, `random_state` seed freezing, `stratify=y` mechanics. |
| ↳ [level_04_cross_validation_baselines_and_evaluation.md](file:///d:/Data/Github/course/ML%20interview/01_ml_workflow_and_problem_framing/01_core_interview_questions/level_04_cross_validation_baselines_and_evaluation.md) | Level 4 | Q31–Q40 | 430 lines | 5-fold cross-validation mechanics, `cross_val_score()`, baseline benchmarks (`DummyClassifier`/`DummyRegressor`), evaluation metric selection. |
| ↳ [level_05_advanced_conceptual_and_methodological_depth.md](file:///d:/Data/Github/course/ML%20interview/01_ml_workflow_and_problem_framing/01_core_interview_questions/level_05_advanced_conceptual_and_methodological_depth.md) | Level 5 | Q41–Q50 | 450 lines | 4-question framing checklist, dropping `customer_id`, error cost asymmetry (FP vs. FN), memorization vs. generalization theory, fold sample counts. |
| **[02_code_based_questions.md](file:///d:/Data/Github/course/ML%20interview/01_ml_workflow_and_problem_framing/02_code_based_questions.md)** | Hands-on Coding | 12 Challenges | 1,508 lines | Applied Scikit-Learn tasks: stratified splitting, identifier dropping, baseline comparison, 5-fold CV evaluation, and asymmetric error threshold tuning. |
| **[03_output_prediction_questions.md](file:///d:/Data/Github/course/ML%20interview/01_ml_workflow_and_problem_framing/03_output_prediction_questions.md)** | Output Prediction | 12 Challenges | 538 lines | Mental code tracing on `customers.csv`: exact partition shapes, return data types (`pd.DataFrame` vs `pd.Series`), integer vs. float `test_size`, and fold sizes. |
| **[04_debug_based_questions.md](file:///d:/Data/Github/course/ML%20interview/01_ml_workflow_and_problem_framing/04_debug_based_questions.md)** | Diagnostic Debugging | 12 Challenges | 521 lines | Isolating and fixing silent data preparation bugs: training data evaluation, keeping `customer_id`, omitting `stratify=y`, and 2D target warnings. |
| **[05_interview_mistakes_questions.md](file:///d:/Data/Github/course/ML%20interview/01_ml_workflow_and_problem_framing/05_interview_mistakes_questions.md)** | Anti-Pattern Analysis | 12 Challenges | 214 lines | Analyzing flawed junior interview statements (e.g., "clustering replaces classification", "random_state=42 improves accuracy") with model bar-raiser answers. |
| **[06_interview_trap_questions.md](file:///d:/Data/Github/course/ML%20interview/01_ml_workflow_and_problem_framing/06_interview_trap_questions.md)** | Trick & Edge Cases | 12 Challenges | 250 lines | Resolving counter-intuitive interview traps: 99.5% accuracy dummy model failure, numeric IDs as regression targets, and training on 100% of data. |
| **[07_scenario_based_questions.md](file:///d:/Data/Github/course/ML%20interview/01_ml_workflow_and_problem_framing/07_scenario_based_questions.md)** | Applied Production Scenarios | 10 Deep Scenarios | 661 lines | Applied business cases: Asian Paints festival demand forecasting, telecom churn identifier leakage, email spam error asymmetry, clinical readmissions, and executive stakeholder defense. |
| **[01_advanced_industry_questions.md](file:///d:/Data/Github/course/ML%20interview/01_ml_workflow_and_problem_framing/01_advanced_industry_questions.md)** | Reference Archive | 50 Questions | 1,180 lines | Preserved archive of advanced enterprise real-world scenarios across high-scale distributed architectures. |

---

### Core Conceptual Milestones Enforced

1. **The 4 Essential Building Blocks**: Target variable (`y`), Historical data (`X`), Success metric, and Business decision.
2. **The 4-Question Problem Framing Checklist**:
   - What is the business problem?
   - What is the target variable?
   - What is the problem type (regression, classification, clustering)?
   - What is the business decision triggered by the prediction?
3. **Identifier Sanitization**: Dropping synthetic keys (`customer_id`) prior to feature extraction to prevent memorization and ensure production generalization.
4. **Partition Integrity**: Using `test_size=0.2`, `random_state=1`, and `stratify=y` on imbalanced datasets to preserve class distributions.
5. **Sanity Baselines**: Always evaluating `DummyClassifier(strategy='most_frequent')` or `DummyRegressor(strategy='mean')` before deploying complex models.
6. **Error Cost Asymmetry**: Accounting for unequal real-world penalties between False Positives (e.g., spam filtering) and False Negatives (e.g., clinical diagnoses).
