# Core Interview Questions – Index & Navigation
## Topic 02: Data Preparation & Preprocessing

> **Curriculum Source**: Grounded strictly in [Session 16: Data Preparation for ML](file:///d:/Data/Github/course/sessions/.md/2/16.%20Data%20Preparation%20for%20ML)  
> **Master File**: [01_core_interview_questions.md](file:///d:/Data/Github/course/ML%20interview/02_data_preparation_and_preprocessing/01_core_interview_questions.md)  
> **Architecture**: 50 Pure Conceptual & Methodological Questions divided into 5 modular levels (10 questions per file), with complete verified answers, mathematical formulations, and red flags.  
> **Topic 02 Index**: [02_data_preparation_and_preprocessing/README.md](file:///d:/Data/Github/course/ML%20interview/02_data_preparation_and_preprocessing/README.md)

---

### Navigation Index by Level

| Level | File Name | Questions Covered | Core Focus |
|---|---|---|---|
| **Level 1** | [level_01_basic_conceptual_questions.md](file:///d:/Data/Github/course/ML%20interview/02_data_preparation_and_preprocessing/01_core_interview_questions/level_01_basic_conceptual_questions.md) | Questions 01–10 | What is preprocessing, raw data defects, 5 pandas EDA tools, imputation definition, mean vs. median outlier resistance, most-frequent mode, One-Hot encoding |
| **Level 2** | [level_02_understanding_and_conceptual_differences.md](file:///d:/Data/Github/course/ML%20interview/02_data_preparation_and_preprocessing/01_core_interview_questions/level_02_understanding_and_conceptual_differences.md) | Questions 11–20 | Median even-count math, `LabelEncoder` vs. `OneHotEncoder`, false ordinality trap, `StandardScaler` vs. `MinMaxScaler`, scaling rationale in linear/gradient models, Pipeline vs. manual code, Two-Lane mental model |
| **Level 3** | [level_03_pipeline_and_columntransformer_mechanics.md](file:///d:/Data/Github/course/ML%20interview/02_data_preparation_and_preprocessing/01_core_interview_questions/level_03_pipeline_and_columntransformer_mechanics.md) | Questions 21–30 | `ColumnTransformer` horizontal routing, step ordering (impute before encode), silent column loss via `remainder='drop'`, output dimension math, `get_feature_names_out()`, handling unseen test categories |
| **Level 4** | [level_04_data_leakage_and_scaling_hygiene.md](file:///d:/Data/Github/course/ML%20interview/02_data_preparation_and_preprocessing/01_core_interview_questions/level_04_data_leakage_and_scaling_hygiene.md) | Questions 31–40 | Data leakage definitions, silent evaluation bias, fitting scalers before splitting (mean 45.0 vs. 46.67), fit vs. transform quarantine rule, cross-validation leakage, production parameter persistence via `joblib` |
| **Level 5** | [level_05_advanced_methodological_and_smote_depth.md](file:///d:/Data/Github/course/ML%20interview/02_data_preparation_and_preprocessing/01_core_interview_questions/level_05_advanced_methodological_and_smote_depth.md) | Questions 41–50 | Class imbalance, 99% majority-guessing trap, SMOTE k-NN synthesis mechanics, post-split training-only SMOTE hygiene, feature engineering vs. preprocessing, dummy variable trap (`drop='first'`), end-to-end architecture design |
