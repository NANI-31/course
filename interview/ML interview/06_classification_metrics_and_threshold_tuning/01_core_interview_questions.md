# 06 Classification Metrics & Threshold Tuning — Core Interview Questions Master Index

> **Curriculum Source**: Grounded strictly in [Session 20: Classification Metrics](file:///d:/Data/Github/course/sessions/.md/2/20.%20Classification%20Metrics)  
> **Topic Root**: [06_classification_metrics_and_threshold_tuning/](file:///d:/Data/Github/course/ML%20interview/06_classification_metrics_and_threshold_tuning/)  
> **Target Audience**: Junior (L3) & Mid-Level (L4) Applied Machine Learning Engineers  
> **Structure**: 50 Core Conceptual Questions + 100 Follow-Up Probes (150 Total Questions) divided into 5 modular levels. Strictly 100% pure conceptual and methodological questions covering the lecture notes, pre-reads, and quizzes.

---

## Modular Level Navigation

| Level | Target Document | Question Range | Topics & Focus Area |
| :---: | :--- | :---: | :--- |
| **1** | [level_01_basic_conceptual_questions.md](file:///d:/Data/Github/course/ML%20interview/06_classification_metrics_and_threshold_tuning/01_core_interview_questions/level_01_basic_conceptual_questions.md) | Questions 01–10 | **Foundations**: Accuracy paradox, dummy classifier baselines, positive/negative convention, confusion matrix quadrants, True Negative zero-utility. |
| **2** | [level_02_understanding_and_conceptual_differences.md](file:///d:/Data/Github/course/ML%20interview/06_classification_metrics_and_threshold_tuning/01_core_interview_questions/level_02_understanding_and_conceptual_differences.md) | Questions 11–20 | **Metrics Engine**: Precision vs Recall, purity vs coverage, F1 score harmonic mean vs arithmetic mean, error cost asymmetry (Type I vs Type II). |
| **3** | [level_03_train_test_split_and_data_preparation.md](file:///d:/Data/Github/course/ML%20interview/06_classification_metrics_and_threshold_tuning/01_core_interview_questions/level_03_train_test_split_and_data_preparation.md) | Questions 21–30 | **Data Splitting & Hygiene**: Stratified sampling (`stratify=y`), `random_state` reproducibility, zero-division hazards, class imbalance data splits. |
| **4** | [level_04_cross_validation_baselines_and_evaluation.md](file:///d:/Data/Github/course/ML%20interview/06_classification_metrics_and_threshold_tuning/01_core_interview_questions/level_04_cross_validation_baselines_and_evaluation.md) | Questions 31–40 | **Threshold Tuning Mechanics**: `predict()` vs `predict_proba()`, 0.5 threshold arbitrariness, threshold sweeping, precision-recall curve intersection and peak F1. |
| **5** | [level_05_advanced_conceptual_and_methodological_depth.md](file:///d:/Data/Github/course/ML%20interview/06_classification_metrics_and_threshold_tuning/01_core_interview_questions/level_05_advanced_conceptual_and_methodological_depth.md) | Questions 41–50 | **Advanced Curves & Edge Cases**: ROC Curve (TPR vs FPR), ROC-AUC ranking quality, ROC vs PR-AUC on skew, non-monotonic precision paradox, cost matrix framing. |

---

## 7-Deliverable Topic Architecture

```rust
06_classification_metrics_and_threshold_tuning/
├── README.md                                          # Topic navigation & study guide
├── 01_core_interview_questions.md                    # Master index (this file)
├── 01_core_interview_questions/                      # 50 Core Questions + 100 Follow-ups
│   ├── README.md                                      # Subfolder index
│   ├── level_01_basic_conceptual_questions.md        # Questions 01–10
│   ├── level_02_understanding_and_conceptual_differences.md # Questions 11–20
│   ├── level_03_train_test_split_and_data_preparation.md    # Questions 21–30
│   ├── level_04_cross_validation_baselines_and_evaluation.md # Questions 31–40
│   └── level_05_advanced_conceptual_and_methodological_depth.md # Questions 41–50
├── 02_code_based_questions.md                         # Hands-on implementation challenges
├── 03_output_prediction_questions.md                  # Mental code-tracing & dimension challenges
├── 04_debug_based_questions.md                        # Diagnostic silent-bug fixing challenges
├── 05_interview_mistakes_questions.md                 # Candidate misconception critique challenges
├── 06_interview_trap_questions.md                     # Counter-intuitive edge case challenges
└── 07_scenario_based_questions.md                     # Applied business problem framing scenarios
```
