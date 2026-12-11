# Applied Machine Learning Interview Preparation Master Suite

> **Target Engineering Level**: Junior (L3) and Mid-Level (L4) Applied Machine Learning Engineers  
> **Course Grounding**: Derived strictly and exclusively from course session notes, pre-reads, Jupyter notebooks, and test assignments.  
> **Tooling & Standards**: Python 3.10+, Scikit-Learn 1.2+, Pandas. **Strict Zero-NumPy Policy**. Pure Unicode mathematical notation (`R²`, `σ(z)`, `∑`, `MAE = (1/n) · ∑ |yᵢ - ŷᵢ|`). Zero raw LaTeX markup.

---

## 1. Classical Machine Learning Curriculum Roadmap

This repository contains an end-to-end technical interview preparation system covering 10 foundational classical machine learning topics. Each topic contains **7 distinct question-and-answer files** with complete question statements, constraints, code snippets, verified reference implementations, line-by-line mechanics, diagnostic debugging, and applied business scenarios.

| Topic # | Topic Name | Session Anchor | Target Directory | Status | Deliverables |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **01** | **ML Workflow & Problem Framing** | Session 15 | [01_ml_workflow_and_problem_framing/](file:///d:/Data/Github/course/ML%20interview/01_ml_workflow_and_problem_framing/README.md) | **100% Completed** | 7 Unified Files (114 Total Q&A Items) |
| **02** | **Data Preparation & Preprocessing Pipelines** | Session 16 | [02_data_preparation_and_preprocessing/](file:///d:/Data/Github/course/ML%20interview/02_data_preparation_and_preprocessing/README.md) | **100% Completed** | 7 Unified Files (110 Total Q&A Items) |
| **03** | **Linear Regression & Gradient Descent Mechanics** | Session 17 | [03_linear_regression_and_gradient_descent/](file:///d:/Data/Github/course/ML%20interview/03_linear_regression_and_gradient_descent/README.md) | **100% Completed** | 7 Unified Files (118 Total Q&A Items) |
| **04** | **Regularization & Multicollinearity (Ridge, Lasso, ElasticNet)** | Session 18 | [04_regularization_and_multicollinearity/](file:///d:/Data/Github/course/ML%20interview/04_regularization_and_multicollinearity/) | Planned | 7 Files |
| **05** | **Logistic Regression & Decision Boundaries** | Session 19 | [05_logistic_regression_and_decision_boundaries/](file:///d:/Data/Github/course/ML%20interview/05_logistic_regression_and_decision_boundaries/README.md) | **100% Completed** | 7 Unified Files (110 Total Q&A Items across 5 Levels + 6 Companion Files) |
| **06** | **Classification Metrics & Threshold Tuning** | Session 20 | [06_classification_metrics_and_threshold_tuning/](file:///d:/Data/Github/course/ML%20interview/06_classification_metrics_and_threshold_tuning/README.md) | **Phase 1 Complete** | 7 Files Scaffolded (50 Core in 5 Levels + 100 Follow-ups, 10 Code, 10 Output, 10 Debug, 10 Mistakes, 10 Traps, 10 Scenarios) |
| **07** | **Decision Trees & Greedy Recursive Splitting** | Session 21 | [07_decision_trees_and_recursive_splitting/](file:///d:/Data/Github/course/ML%20interview/07_decision_trees_and_recursive_splitting/README.md) | **100% Completed** | 7 Unified Files (110 Total Q&A Items across 5 Modular Levels + 6 Companion Files) |
| **08** | **Random Forests & Ensemble Methods** | Session 22 | [08_random_forests_and_ensemble_methods/](file:///d:/Data/Github/course/ML%20interview/08_random_forests_and_ensemble_methods/README.md) | **100% Completed** | 7 Unified Files (110 Total Q&A Items: 50 Core Q&A in 5 Levels, 10 Code, 10 Output, 10 Debug, 10 Mistakes, 10 Traps, 10 Scenarios) |
| **09** | **Model Validation, Cross-Validation & Leakage Hygiene** | Session 23 | [09_model_validation_and_leakage_hygiene/](file:///d:/Data/Github/course/ML%20interview/09_model_validation_and_leakage_hygiene/README.md) | **Core, Code & Debug Complete** | 50 Core Q&A (5 Levels), 10 Code Challenges, 10 Debug Challenges |
| **10** | **K-Means Clustering, Model Selection & Interpretability** | Sessions 24.1 & 24.2 | [10_kmeans_clustering_and_model_selection/](file:///d:/Data/Github/course/ML%20interview/10_kmeans_clustering_and_model_selection/) | Planned | 7 Files |

---

## 2. Topic 01: Machine Learning Workflow & Problem Framing

> **Curriculum Source**: [Session 15: ML Workflow & Problem Framing](file:///d:/Data/Github/course/sessions/.md/2/15.%20ML%20Workflow%20%26%20Problem%20Framing)  
> **Master Index**: [01_ml_workflow_and_problem_framing/README.md](file:///d:/Data/Github/course/ML%20interview/01_ml_workflow_and_problem_framing/README.md)  
> **Current Status**: **Fully Completed** (Questions and Verified Answers Unified)

### Deliverables Breakdown

```rust
01_ml_workflow_and_problem_framing/
├── README.md                                  # Topic 01 Master Navigation Index
├── 01_core_interview_questions.md             # Master catalog for 50 Core Questions
├── 01_core_interview_questions/               # Modular Q&A folder (5 levels)
│   ├── level_01_basic_conceptual_questions.md # Q01-Q10 (What is ML, 4 blocks, target vs features)
│   ├── level_02_understanding_and_conceptual_differences.md # Q11-Q20 (Continuous vs discrete, business framing)
│   ├── level_03_train_test_split_and_data_preparation.md   # Q21-Q30 (Holdout splitting, seeds, stratification)
│   ├── level_04_cross_validation_baselines_and_evaluation.md # Q31-Q40 (5-fold CV, dummy baselines, metric choice)
│   ├── level_05_advanced_conceptual_and_methodological_depth.md # Q41-Q50 (Framing checklist, error asymmetry)
│   └── README.md                              # Navigation guide for the 5 levels
├── 02_code_based_questions.md                 # 12 Scikit-Learn Coding Tasks + Verified Solutions
├── 03_output_prediction_questions.md          # 12 Code Tracing Challenges + Step-by-Step Math Traces
├── 04_debug_based_questions.md                # 12 Diagnostic Debugging Bugs + Corrected Code
├── 05_interview_mistakes_questions.md         # 12 Candidate Anti-Patterns + Bar-Raiser Answers
├── 06_interview_trap_questions.md             # 12 Interview Trick Questions + Analytical Breakdowns
└── 07_scenario_based_questions.md             # 10 Applied Business Scenarios + Architectural Pipelines
```

---

## 3. Seven Deliverable Architecture Per Topic

Every topic in this curriculum strictly maintains the following seven-file structure:

| File Name | Primary Objective | Format Standard |
| :--- | :--- | :--- |
| **01 Core Questions** | Foundational conceptual and methodological depth. | 50 Questions organized into 5 modular levels (10 Qs each) + Master Index. Elevator Pitch, Mechanics, Scikit-Learn implementation, and Traps. |
| **02 Code Challenges** | Hands-on data preparation and modeling fluency. | Problem Statement, Function Signature, Constraints (Zero NumPy), Starter Template, **Verified Implementation**, **Mechanics**, and **Automated Tests**. |
| **03 Output Prediction** | Mental model tracing and array shape arithmetic. | Self-contained snippet, Prediction Questions, **Verified Output (`rust`)**, and **Step-by-Step Mechanics**. |
| **04 Debug Challenges** | Diagnosing silent data bugs and leakage flaws. | Reported Symptom, Buggy Code, Diagnostic Tasks, **Diagnostic Breakdown & Root Cause**, and **Corrected Code**. |
| **05 Common Mistakes** | Overcoming junior interview anti-patterns. | Flawed Candidate Quote, Interviewer Critique Prompts, **Core Flaw Analysis**, and **Model Corrective Response**. |
| **06 Interview Traps** | Resolving counter-intuitive technical paradoxes. | Surface Premise, The Trap, Probing Questions, **Analytical Breakdown**, and **Bar-Raiser Interview Takeaway**. |
| **07 Scenario Cases** | Applied business problem framing and architecture. | Business Context, Framing Prompt, **Four Building Blocks Analysis**, **Scikit-Learn Pipeline**, and **Executive Defense**. |

---

## 4. Non-Negotiable Standards & Best Practices

1. **Strict Junior (L3) & Mid-Level (L4) Calibration**: Content targets practical, production-level classical ML intuition expected in FAANG/tier-1 tech interviews. No out-of-scope Staff distributed systems or pen-and-paper backpropagation proofs.
2. **Zero NumPy Rule**: To enforce modern idiomatic Scikit-Learn and Pandas pipelines, `numpy` is strictly forbidden. Calculations utilize standard library (`math`, `random`, `statistics`), `pandas`, and `scikit-learn`.
3. **Unified Q&A Integrity**: Question specification lines from Phase 1 are permanently retained in each file; verified solutions, implementations, and tests are appended directly below.
4. **Readable Unicode Math**: Clean symbols (`R²`, `σ(z)`, `∑`, `MAE = (1/n) · ∑ |yᵢ - ŷᵢ|`) are used throughout; raw LaTeX markup is prohibited.
5. **Code Highlighting**: Terminal traces, array shapes, directory layouts, and plain text logs are tagged as `rust`.
