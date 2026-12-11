# 50 Interview Questions – Data Preparation & Preprocessing

> **Curriculum Source**: Grounded strictly in [Session 16: Data Preparation for ML](file:///d:/Data/Github/course/sessions/.md/2/16.%20Data%20Preparation%20for%20ML)  
> **Modular Folder**: [01_core_interview_questions/](file:///d:/Data/Github/course/ML%20interview/02_data_preparation_and_preprocessing/01_core_interview_questions/README.md) (Individual level files with complete verified answers)  
> **Scope**: 100% Pure Conceptual, Technical, and Preprocessing Architecture Questions (No business scenarios).  
> **Format**: Master Question Catalog linking to full modular verified answer files in [01_core_interview_questions/](file:///d:/Data/Github/course/ML%20interview/02_data_preparation_and_preprocessing/01_core_interview_questions/README.md).  
> **Module Index**: [Topic 02 Overview & Navigation](file:///d:/Data/Github/course/ML%20interview/02_data_preparation_and_preprocessing/README.md)

---

### Modular Directory Links
- **[Level 1: Basic Conceptual Questions (1–10)](file:///d:/Data/Github/course/ML%20interview/02_data_preparation_and_preprocessing/01_core_interview_questions/level_01_basic_conceptual_questions.md)**
- **[Level 2: Understanding & Conceptual Differences (11–20)](file:///d:/Data/Github/course/ML%20interview/02_data_preparation_and_preprocessing/01_core_interview_questions/level_02_understanding_and_conceptual_differences.md)**
- **[Level 3: Pipeline & ColumnTransformer Mechanics (21–30)](file:///d:/Data/Github/course/ML%20interview/02_data_preparation_and_preprocessing/01_core_interview_questions/level_03_pipeline_and_columntransformer_mechanics.md)**
- **[Level 4: Data Leakage & Scaling Hygiene (31–40)](file:///d:/Data/Github/course/ML%20interview/02_data_preparation_and_preprocessing/01_core_interview_questions/level_04_data_leakage_and_scaling_hygiene.md)**
- **[Level 5: Advanced Methodological & SMOTE Depth (41–50)](file:///d:/Data/Github/course/ML%20interview/02_data_preparation_and_preprocessing/01_core_interview_questions/level_05_advanced_methodological_and_smote_depth.md)**

---

## Level 1: Basic Conceptual Questions (1–10)

1. What is data preparation in Machine Learning, and why is raw real-world data almost never model-ready?
2. What are the two primary data defects that preprocessing must resolve before feeding tabular data into scikit-learn models?
3. What are the five standard pandas operations used to audit a raw dataset before preprocessing, and what specific insight does each provide?
4. What is imputation, and how does it fundamentally differ from dropping missing rows?
5. What is the difference between mean and median imputation for numerical features?
6. Why is median imputation preferred over mean imputation when numerical data contains extreme outliers?
7. Why can neither the mean nor the median be used for imputing missing categorical values?
8. What is the most-frequent imputation strategy, and how does it determine the fill value for categorical columns?
9. What is categorical encoding, and why must text categories be converted into numerical representations?
10. What is One-Hot Encoding, and how does it represent a categorical feature with multiple distinct categories?

---

## Level 2: Understanding & Conceptual Differences (11–20)

11. How is the median mathematically calculated when an ordered series contains an even number of observations? Explain with the Session 16 Income sample.
12. What is the core difference between `LabelEncoder` and `OneHotEncoder`?
13. Why is it dangerous to apply `LabelEncoder` to a nominal feature column such as `City`? What false mathematical assumption does it introduce?
14. For which specific column in a machine learning workflow is `LabelEncoder` appropriately used?
15. What is the difference between `StandardScaler` (Z-score standardization) and `MinMaxScaler` (Min-Max normalization)?
16. How do the output numerical ranges and outlier sensitivities differ between `StandardScaler` and `MinMaxScaler`?
17. Why do algorithms like Linear Regression, Logistic Regression, and Gradient Descent require feature scaling, while tree-based models generally do not?
18. What is the difference between manual preprocessing (e.g. `.fillna()`, `pd.get_dummies()`) and building a Scikit-Learn `Pipeline`?
19. What is a Scikit-Learn `Pipeline`, and why can't a single pipeline handle both numerical and categorical features simultaneously?
20. What is the "Two-Lane Cleaning Station" mental model of data preparation?

---

## Level 3: Pipeline & ColumnTransformer Mechanics (21–30)

21. What is the role of `ColumnTransformer` in a Scikit-Learn preprocessing workflow?
22. Why must `SimpleImputer` precede `OneHotEncoder` in a categorical pipeline rather than following it?
23. What happens by default to columns in the raw dataset that are not explicitly listed inside `ColumnTransformer`? What is the `remainder` parameter?
24. How can omitting a numerical column (such as `Age`) in `ColumnTransformer` lead to silent data loss, as demonstrated in the Session 16 Colab notebook?
25. What is the formula to calculate the exact output column dimension (D) produced by `ColumnTransformer` after one-hot encoding?
26. Why does `OneHotEncoder` require a 2-dimensional array or DataFrame slice rather than a 1D pandas Series?
27. What is the purpose of `preprocessor.get_feature_names_out()`, and how does it help interpret the transformed numerical matrix?
28. Why does `ColumnTransformer.transform()` return a NumPy array rather than a pandas DataFrame?
29. What happens if a categorical column in the test set contains an unseen category that never appeared during training? How does `handle_unknown='ignore'` resolve this?
30. Why is chaining `SimpleImputer` and `StandardScaler` inside a numerical pipeline safer and cleaner than scaling first?

---

## Level 4: Data Leakage & Scaling Hygiene (31–40)

31. What is data leakage in the context of data preparation and preprocessing?
32. Why does data leakage fail to trigger an execution error or crash your Python code?
33. Explain with the Session 16 example why fitting `StandardScaler` on the entire dataset before `train_test_split` produces data leakage.
34. What is the strict golden rule of data preprocessing concerning `fit()`, `transform()`, and `fit_transform()` across train and test sets?
35. What is the difference between target leakage (e.g. keeping `churned` in features) and preprocessing/distributional leakage?
36. Why should binary indicator columns created by `OneHotEncoder` generally NOT be scaled with `StandardScaler`?
37. What happens if you perform cross-validation by splitting folds *after* fitting an imputer or scaler on the training set?
38. How does wrapping preprocessing inside a `Pipeline` automatically prevent data leakage during K-fold cross-validation?
39. When deploying a preprocessing pipeline to production using `joblib.dump()`, what exact parameters are preserved?
40. If a customer's `Income` is missing at inference time in production, what exact numerical value does the deployed pipeline insert?

---

## Level 5: Advanced Methodological & SMOTE Depth (41–50)

41. What is class imbalance, and why does an imbalanced dataset make raw classification accuracy deceptive?
42. What is the "majority-class guessing trap" in imbalanced classification? Give a concrete numerical example from Session 16.
43. What is SMOTE (Synthetic Minority Over-sampling Technique), and how does it generate synthetic observations?
44. How does SMOTE differ from simple random oversampling (duplicating minority rows)?
45. What is the strict hygiene rule for applying SMOTE relative to `train_test_split`?
46. What catastrophic data leakage occurs if SMOTE is applied to the full dataset before `train_test_split`?
47. What is Feature Engineering, and how does it differ from Feature Preprocessing?
48. Explain the Session 16 example of feature engineering: deriving `tenure_days` from `join_date` and `today`.
49. What is the "Dummy Variable Trap" (multicollinearity) in One-Hot Encoding, and when is `drop='first'` required?
50. Describe an end-to-end, leak-free preprocessing architecture for a production tabular dataset containing missing numerical values, outliers, high-cardinality nominal categories, datetime columns, and a 95:5 class imbalance.
