# Core Interview Questions – Index & Navigation
## Topic 09: Model Validation, Cross-Validation & Leakage Hygiene

> **Curriculum Source**: Grounded strictly in [Session 23: Model Validation & Leakage](file:///d:/Data/Github/course/sessions/.md/2/23.%20Model%20Validation%20%26%20Leakage)  
> **Master File**: [01_core_interview_questions.md](file:///d:/Data/Github/course/ML%20interview/09_model_validation_and_leakage_hygiene/01_core_interview_questions.md)  
> **Architecture**: 50 Pure Conceptual & Methodological Questions divided into 5 modular levels (10 questions per file), with complete verified answers, technical intuition, real-world analogies, and red flags.  
> **Topic 09 Index**: [09_model_validation_and_leakage_hygiene/README.md](file:///d:/Data/Github/course/ML%20interview/09_model_validation_and_leakage_hygiene/README.md)

---

### Navigation Index by Level

| Level | File Name | Questions Covered | Core Focus |
|---|---|---|---|
| **Level 1** | [level_01_basic_conceptual_questions.md](file:///d:/Data/Github/course/ML%20interview/09_model_validation_and_leakage_hygiene/01_core_interview_questions/level_01_basic_conceptual_questions.md) | Questions 01–10 | Fundamentals of validation, the "one lucky slice" trap, definition and dangers of data leakage, 3-way split, black box vs. white box, random forest explainability |
| **Level 2** | [level_02_understanding_and_conceptual_differences.md](file:///d:/Data/Github/course/ML%20interview/09_model_validation_and_leakage_hygiene/01_core_interview_questions/level_02_understanding_and_conceptual_differences.md) | Questions 11–20 | `KFold` vs. `StratifiedKFold`, imbalanced class splitting, `shuffle=True` necessity, fold sample size variance, Min-Max vs. Standard scaling, feature selection via RF |
| **Level 3** | [level_03_train_test_split_and_data_preparation.md](file:///d:/Data/Github/course/ML%20interview/09_model_validation_and_leakage_hygiene/01_core_interview_questions/level_03_train_test_split_and_data_preparation.md) | Questions 21–30 | Preprocessing leakage mechanics, `Pipeline` encapsulation, fit vs. transform lifecycle, SMOTE resampling leakage, temporal leakage in time-series |
| **Level 4** | [level_04_cross_validation_baselines_and_evaluation.md](file:///d:/Data/Github/course/ML%20interview/09_model_validation_and_leakage_hygiene/01_core_interview_questions/level_04_cross_validation_baselines_and_evaluation.md) | Questions 31–40 | Interpreting cross-validation mean vs. spread, `cross_val_score()` mechanics, cricket selector analogy, `GridSearchCV` vs. `RandomizedSearchCV`, test-set peeking |
| **Level 5** | [level_05_advanced_conceptual_and_methodological_depth.md](file:///d:/Data/Github/course/ML%20interview/09_model_validation_and_leakage_hygiene/01_core_interview_questions/level_05_advanced_conceptual_and_methodological_depth.md) | Questions 41–50 | Model serialization with `joblib`, single-sample 2D reshape requirement, pipeline persistence, clinical trial analogy, 5-point production leakage audit |
