# Topic 02: Data Preparation & Preprocessing
## Master Navigation Index & Module Overview

> **Curriculum Source**: Grounded strictly in [Session 16: Data Preparation for ML](file:///d:/Data/Github/course/sessions/.md/2/16.%20Data%20Preparation%20for%20ML)  
> **Master Curriculum**: [ML interview/README.md](file:///d:/Data/Github/course/ML%20interview/README.md)  
> **Target Audience**: Junior (L3) and Mid-Level (L4) Applied Machine Learning Engineers  
> **Status**: **100% Completed** — Unified Question Prompts & Verified Solutions Across All 7 Files (110 Total Q&A Items).

---

### Module Overview

This module establishes the core data preparation and preprocessing architecture for classical machine learning, derived strictly from Session 16. It covers exploratory data auditing with pandas, statistical imputation strategies for missing numerical and categorical data, categorical translation via One-Hot Encoding, Scikit-Learn `Pipeline` and `ColumnTransformer` orchestration, data leakage prevention across train/test splits and cross-validation, feature engineering, and class imbalance mitigation using SMOTE.

```rust
TOPIC 02 PREPROCESSING PIPELINE ARCHITECTURE:
┌─────────────────────────────────┐
│     Raw Tabular Dataset         │  (Missing values, mixed text/numeric types)
└────────────────┬────────────────┘
                 │ 
                 ▼
┌─────────────────────────────────┐
│  Leak-Free Train-Test Partition │  • train_test_split(test_size=0.2, stratify=y)
│                                 │  • Quarantine X_test from all fit() operations
└────────────────┬────────────────┘
                 │
                 ▼
┌─────────────────────────────────┐
│    Two-Lane Column Routing      │  ColumnTransformer(remainder='drop' | 'passthrough')
│  ┌───────────────────────────┐  │
│  │ Numerical Lane:           │  │  SimpleImputer(median) -> StandardScaler()
│  └───────────────────────────┘  │
│  ┌───────────────────────────┐  │
│  │ Categorical Lane:         │  │  SimpleImputer(most_frequent) -> OneHotEncoder()
│  └───────────────────────────┘  │
└────────────────┬────────────────┘
                 │
                 ▼
┌─────────────────────────────────┐
│    Model-Ready Feature Matrix   │  • Complete 2D array, 0 NaNs, orthogonal coordinates
│                                 │  • Optional post-split SMOTE on (X_train, y_train)
└─────────────────────────────────┘
```

---

### Master File Directory & Navigation

| File | Type | Status | Questions / Challenges | Core Curriculum Focus |
|---|---|---|---|---|
| **[01_core_interview_questions.md](file:///d:/Data/Github/course/ML%20interview/02_data_preparation_and_preprocessing/01_core_interview_questions.md)** | Master Catalog | **100% Populated** | 50 Questions (All Levels) | Central catalog linking to the 5 modular level files in `01_core_interview_questions/` |
| **[01_core_interview_questions/](file:///d:/Data/Github/course/ML%20interview/02_data_preparation_and_preprocessing/01_core_interview_questions/README.md)** | Modular Folder | **100% Populated** | 50 Questions + Verified Answers | Level 01 (Basic), Level 02 (Differences), Level 03 (Pipelines), Level 04 (Leakage), Level 05 (Advanced/SMOTE) |
| **[02_code_based_questions.md](file:///d:/Data/Github/course/ML%20interview/02_data_preparation_and_preprocessing/02_code_based_questions.md)** | Code Challenges | **100% Populated** | 10 Challenges + Solutions | Hands-on Scikit-Learn coding challenges (`ColumnTransformer`, `SimpleImputer`, `OneHotEncoder`, `StandardScaler`, `SMOTE`) |
| **[03_output_prediction_questions.md](file:///d:/Data/Github/course/ML%20interview/02_data_preparation_and_preprocessing/03_output_prediction_questions.md)** | Tracing Challenges | **100% Populated** | 10 Tracing Challenges | Shape prediction (N, D), tracking `get_feature_names_out()`, and manual median calculations |
| **[04_debug_based_questions.md](file:///d:/Data/Github/course/ML%20interview/02_data_preparation_and_preprocessing/04_debug_based_questions.md)** | Diagnostic Debugging | **100% Populated** | 10 Buggy Snippets + Fixes | Fixing global scaler leakage, silent `remainder='drop'` column loss, reversed pipeline steps, and SMOTE leakage |
| **[05_interview_mistakes_questions.md](file:///d:/Data/Github/course/ML%20interview/02_data_preparation_and_preprocessing/05_interview_mistakes_questions.md)** | Pitfalls & Biases | **100% Populated** | 10 Common Mistakes | Using `LabelEncoder` on features, mean on skewed data, manual `.fillna()` in production |
| **[06_interview_trap_questions.md](file:///d:/Data/Github/course/ML%20interview/02_data_preparation_and_preprocessing/06_interview_trap_questions.md)** | Interview Traps | **100% Populated** | 10 Trap Questions | Unseen categories during inference, dummy variable trap, sparse vs dense matrices |
| **[07_scenario_based_questions.md](file:///d:/Data/Github/course/ML%20interview/02_data_preparation_and_preprocessing/07_scenario_based_questions.md)** | Applied Architecture | **100% Populated** | 10 Industry Scenarios | Churn prediction pipelines, fraud detection with extreme imbalance, serialized model serving with `joblib` |

---

### Level Breakdown in `01_core_interview_questions/`

- **[Level 1: Basic Conceptual Questions (1–10)](file:///d:/Data/Github/course/ML%20interview/02_data_preparation_and_preprocessing/01_core_interview_questions/level_01_basic_conceptual_questions.md)**: What is preprocessing, raw data defects, 5 pandas EDA tools, imputation definition, mean vs. median outlier resistance, most-frequent mode, One-Hot encoding.
- **[Level 2: Understanding & Conceptual Differences (11–20)](file:///d:/Data/Github/course/ML%20interview/02_data_preparation_and_preprocessing/01_core_interview_questions/level_02_understanding_and_conceptual_differences.md)**: Median even-count math, `LabelEncoder` vs. `OneHotEncoder`, false ordinality trap, `StandardScaler` vs. `MinMaxScaler`, scaling rationale in linear/gradient models, Pipeline vs. manual code, Two-Lane mental model.
- **[Level 3: Pipeline & ColumnTransformer Mechanics (21–30)](file:///d:/Data/Github/course/ML%20interview/02_data_preparation_and_preprocessing/01_core_interview_questions/level_03_pipeline_and_columntransformer_mechanics.md)**: `ColumnTransformer` horizontal routing, step ordering (impute before encode), silent column loss via `remainder='drop'`, output dimension math, `get_feature_names_out()`, handling unseen test categories.
- **[Level 4: Data Leakage & Scaling Hygiene (31–40)](file:///d:/Data/Github/course/ML%20interview/02_data_preparation_and_preprocessing/01_core_interview_questions/level_04_data_leakage_and_scaling_hygiene.md)**: Data leakage definitions, silent evaluation bias, fitting scalers before splitting (mean 45.0 vs. 46.67), fit vs. transform quarantine rule, cross-validation leakage, production parameter persistence via `joblib`.
- **[Level 5: Advanced Methodological & SMOTE Depth (41–50)](file:///d:/Data/Github/course/ML%20interview/02_data_preparation_and_preprocessing/01_core_interview_questions/level_05_advanced_methodological_and_smote_depth.md)**: Class imbalance, 99% majority-guessing trap, SMOTE k-NN synthesis mechanics, post-split training-only SMOTE hygiene, feature engineering vs. preprocessing, dummy variable trap (`drop='first'`), end-to-end architecture design.
