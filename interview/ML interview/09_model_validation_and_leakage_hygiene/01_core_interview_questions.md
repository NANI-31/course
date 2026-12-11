# Topic 09: Model Validation, Cross-Validation & Leakage Hygiene
## File 01: Core Interview Questions Catalog (50 Questions)

> **Curriculum Source**: Grounded strictly in [Session 23: Model Validation & Leakage](file:///d:/Data/Github/course/sessions/.md/2/23.%20Model%20Validation%20%26%20Leakage)  
> **Modular Subfolder**: [01_core_interview_questions/](file:///d:/Data/Github/course/ML%20interview/09_model_validation_and_leakage_hygiene/01_core_interview_questions/README.md)  
> **Target Audience**: Junior (L3) & Mid-Level (L4) Applied Machine Learning Engineers  
> **Phase**: Master Consolidated Question Index and Level Directory

---

### Modular Directory Structure

```rust
01_core_interview_questions/
├── README.md                                             (Navigation Index & Overview)
├── level_01_basic_conceptual_questions.md               (Questions 01–10: Fundamentals of validation & leakage)
├── level_02_understanding_and_conceptual_differences.md (Questions 11–20: KFold vs StratifiedKFold vs Scaling)
├── level_03_train_test_split_and_data_preparation.md     (Questions 21–30: Preprocessing leakage & pipelines)
├── level_04_cross_validation_baselines_and_evaluation.md (Questions 31–40: CV mechanics & GridSearchCV hygiene)
└── level_05_advanced_conceptual_and_methodological_depth.md (Questions 41–50: Pickling, single inference & checklists)
```

---

### Complete 50 Core Questions Master Catalog

#### Level 1: Basic Conceptual Questions (Questions 01–10)
- **Question 01**: What is the fundamental problem with evaluating a machine learning model on a single train-test split?
- **Question 02**: What is the "one lucky slice" phenomenon in model evaluation?
- **Question 03**: What is data leakage in machine learning, and why is it considered one of the most dangerous evaluation failures?
- **Question 04**: What is the difference between a validation set and a test set in a three-way split?
- **Question 05**: Why should a held-out test set never be touched until all hyperparameter tuning decisions are completely finalized?
- **Question 06**: What is K-fold cross-validation, and how does rotating the validation fold improve evaluation reliability?
- **Question 07**: In 5-fold cross-validation on 1,000 samples, how many samples are in each fold, and how many times does each sample serve as training vs. validation data?
- **Question 08**: What is the difference between a black box model and a white box model in classical machine learning?
- **Question 09**: Why is a single decision tree fully explainable, while a 100-tree random forest is considered a black box?
- **Question 10**: What is feature importance in a random forest, and how does it compensate for the loss of explainability in ensemble models?

#### Level 2: Understanding & Conceptual Differences (Questions 11–20)
- **Question 11**: What is the critical difference between plain `KFold` and `StratifiedKFold`?
- **Question 12**: Why is plain `KFold` potentially disastrous on highly imbalanced classification datasets (e.g., 8% default rate or 1% fraud)?
- **Question 13**: In Scikit-Learn, why is `shuffle=True` an essential parameter when instantiating `StratifiedKFold` or `KFold`?
- **Question 14**: What happens if a dataset is sorted or grouped by target class and K-fold cross-validation is performed with `shuffle=False`?
- **Question 15**: How does sample size per fold affect the variance of validation scores (e.g., 8 samples per fold vs. 200 samples per fold)?
- **Question 16**: What is the difference between Min-Max scaling and Standard scaling (Z-score), both mathematically and in terms of output range?
- **Question 17**: Why do scale-sensitive models like Logistic Regression and Linear Regression require feature scaling, while Decision Trees and Random Forests do not?
- **Question 18**: What is the explainability-versus-accuracy trade-off, and why can't a random forest be explained as a single sequence of if-else rules?
- **Question 19**: How can a Random Forest be used as a greedy feature selector to build a more explainable Logistic Regression model?
- **Question 20**: Why does mean decrease in Gini place higher weight on splits near the root node of an individual decision tree?

#### Level 3: Train-Test Split & Data Preparation (Questions 21–30)
- **Question 21**: What constitutes preprocessing data leakage, and why does fitting a scaler before splitting invalidate test metrics?
- **Question 22**: What occurs when a developer writes `X_scaled = StandardScaler().fit_transform(X)` and subsequently calls `train_test_split(X_scaled, y)`?
- **Question 23**: Why does preprocessing leakage rarely raise an error or warning, and why does it often produce deceptively high validation scores?
- **Question 24**: How does Scikit-Learn's `Pipeline` object guarantee strict separation between training and test fold statistics?
- **Question 25**: Explain the execution sequence when `pipe.fit(X_train, y_train)` is called on a pipeline containing a `StandardScaler` and a `LogisticRegression`.
- **Question 26**: When `pipe.predict(X_test)` is executed, does the pipeline refit the scaler on `X_test`? What scaler parameters are applied?
- **Question 27**: When applying synthetic resampling techniques like `SMOTE` on imbalanced data, why must resampling be applied strictly inside the training fold?
- **Question 28**: What happens to evaluation integrity if `SMOTE` is applied to the entire dataset before cross-validation splitting?
- **Question 29**: What is temporal data leakage, and why are future observations (e.g., post-discharge medical tests or future transaction counts) invalid features?
- **Question 30**: In time-dependent or time-series problems, why is standard random shuffling in `train_test_split` or `KFold` a fatal leakage bug?

#### Level 4: Cross-Validation, Baselines & Evaluation (Questions 31–40)
- **Question 31**: What two distinct criteria must be examined when analyzing cross-validation fold scores (e.g., fold scores of `[0.61, 0.83, 0.59, 0.88, 0.64]`)?
- **Question 32**: What does a high mean accuracy paired with a large standard deviation across folds indicate about model generalization?
- **Question 33**: How does cross-validation serve the purpose of the cricket selector evaluating a batsman across multiple pitches?
- **Question 34**: What does Scikit-Learn's `cross_val_score()` automate, and what data structure does it return?
- **Question 35**: When `cross_val_score(pipe, X, y, cv=skf)` is executed, how many times is the pipeline fit and evaluated under the hood?
- **Question 36**: Does `cross_val_score()` return a single trained model ready for deployment? Explain where the fitted models live during execution.
- **Question 37**: What is `GridSearchCV`, and how does it prevent data leakage during hyperparameter optimization?
- **Question 38**: What is the fundamental difference between `GridSearchCV` and `RandomizedSearchCV`, and when is randomized search preferred?
- **Question 39**: Why is passing the final held-out test set into `GridSearchCV.fit()` a severe form of evaluation leakage?
- **Question 40**: How should nested cross-validation or a train-validation-test split be structured when tuning hyperparameters with `GridSearchCV`?

#### Level 5: Advanced Conceptual & Methodological Depth (Questions 41–50)
- **Question 41**: What is model serialization via pickling, and why is `joblib` preferred over Python's built-in `pickle` for Scikit-Learn estimators?
- **Question 42**: When serializing a model with `joblib.dump(model, 'model.pkl')`, does the serialized artifact contain the training dataset?
- **Question 43**: When serving predictions for a single inference record (e.g., `X_test[0]`), why does calling `loaded_model.predict(sample)` fail without `.reshape(1, -1)`?
- **Question 44**: If a machine learning pipeline includes feature scaling, must the scaler be pickled separately from the classifier? Explain pipeline serialization.
- **Question 45**: Why is data leakage often referred to as "the leaked question paper" analogy, and what are its consequences when deployed in production?
- **Question 46**: In a clinical trial or medical diagnosis setting, why must model validation adhere to strict separation between cohort selection and efficacy testing?
- **Question 47**: How does target leakage occur when features proxy the label or record information that is only available after the prediction event?
- **Question 48**: What is the risk of selecting a model based purely on the highest single fold accuracy rather than the mean and standard deviation across all folds?
- **Question 49**: Contrast the parameter scale of classical ML models (e.g., 3 coefficients in linear regression) with modern LLMs (e.g., 70B parameters) and explain how validation demands differ.
- **Question 50**: What is a 5-point production checklist to verify that an applied ML evaluation pipeline is 100% free of data leakage before deployment?
