# 50 Interview Questions – ML Workflow & Problem Framing

> **Curriculum Source**: Grounded strictly in [Session 15: ML Workflow & Problem Framing](file:///d:/Data/Github/course/sessions/.md/2/15.%20ML%20Workflow%20%26%20Problem%20Framing)  
> **Modular Folder**: [01_core_interview_questions/](file:///d:/Data/Github/course/ML%20interview/01_ml_workflow_and_problem_framing/01_core_interview_questions/README.md) (Individual level files for answers)  
> **Scope**: 100% Pure Conceptual, Technical, and Methodological Questions (No Scenarios).  
> **Format**: Master Question Catalog linking to full modular verified answer files in [01_core_interview_questions/](file:///d:/Data/Github/course/ML%20interview/01_ml_workflow_and_problem_framing/01_core_interview_questions/README.md).  
> **Module Index**: [Topic 01 Overview & Navigation](file:///d:/Data/Github/course/ML%20interview/01_ml_workflow_and_problem_framing/README.md)

---

### Modular Directory Links
- **[Level 1: Basic Conceptual Questions (1–10)](file:///d:/Data/Github/course/ML%20interview/01_ml_workflow_and_problem_framing/01_core_interview_questions/level_01_basic_conceptual_questions.md)**
- **[Level 2: Understanding & Conceptual Differences (11–20)](file:///d:/Data/Github/course/ML%20interview/01_ml_workflow_and_problem_framing/01_core_interview_questions/level_02_understanding_and_conceptual_differences.md)**
- **[Level 3: Train-Test Split & Data Preparation (21–30)](file:///d:/Data/Github/course/ML%20interview/01_ml_workflow_and_problem_framing/01_core_interview_questions/level_03_train_test_split_and_data_preparation.md)**
- **[Level 4: Cross-Validation, Baselines & Evaluation (31–40)](file:///d:/Data/Github/course/ML%20interview/01_ml_workflow_and_problem_framing/01_core_interview_questions/level_04_cross_validation_baselines_and_evaluation.md)**
- **[Level 5: Advanced Conceptual & Methodological Depth (41–50)](file:///d:/Data/Github/course/ML%20interview/01_ml_workflow_and_problem_framing/01_core_interview_questions/level_05_advanced_conceptual_and_methodological_depth.md)**

---

## Level 1: Basic Conceptual Questions (1–10)

1. What is Machine Learning, and how is it different from traditional programming?
2. What does it mean when we say that a Machine Learning model learns patterns from historical data?
3. What are the four essential building blocks of every Machine Learning problem?
4. What is a target variable in Machine Learning?
5. What is the difference between features (X) and target (y)?
6. Why is identifying the target variable important before building an ML model?
7. What is the difference between supervised and unsupervised learning?
8. What is a label in Machine Learning, and why is it important in supervised learning?
9. What is the difference between regression and classification?
10. What is clustering, and how does it work in unsupervised learning?

---

## Level 2: Understanding & Conceptual Differences (11–20)

11. Why can't every Machine Learning problem be solved using supervised learning?
12. Can a dataset contain categorical columns and still be used for regression? Explain why.
13. Why is a numeric target variable not always a regression problem?
14. What is the difference between a continuous numerical value and a categorical value?
15. Why can't clustering always identify meaningful business categories?
16. What is the difference between classification and clustering?
17. Why is historical data important for Machine Learning?
18. What happens if the dataset does not contain enough useful information to learn patterns?
19. What is the difference between a business problem and an ML problem?
20. Why should we understand the business decision before selecting an ML algorithm?

---

## Level 3: Train-Test Split & Data Preparation (21–30)

21. What is train-test splitting, and why is it necessary in Machine Learning?
22. What is the difference between training data and testing data?
23. Why should we never evaluate a model using only the data on which it was trained?
24. What does the `test_size` parameter do in `train_test_split()`?
25. Why is an 80:20 train-test split commonly used?
26. What is the purpose of the `random_state` parameter in Scikit-learn?
27. Does choosing `random_state=42` make a model more accurate?
28. What is stratification in Machine Learning?
29. Why is `stratify=y` especially important when working with imbalanced classification datasets?
30. What could happen if we perform a random train-test split without stratification on a highly imbalanced dataset?

---

## Level 4: Cross-Validation, Baselines & Evaluation (31–40)

31. What is cross-validation, and why is it used in Machine Learning?
32. What is a fold in cross-validation?
33. Explain how 5-fold cross-validation works.
34. Why is cross-validation generally more reliable than evaluating a model using only one train-test split?
35. What is the purpose of `cross_val_score()` in Scikit-learn?
36. What is a baseline model, and why should we build one before training an actual ML model?
37. What is the difference between `DummyClassifier` and `DummyRegressor`?
38. Why is accuracy not always a reliable evaluation metric for classification problems?
39. What is the difference between MAE, R², Accuracy, and F1-score?
40. How do you select an appropriate evaluation metric based on the business problem?

---

## Level 5: Advanced Conceptual & Methodological Depth (41–50)

41. What is the 4-question problem framing checklist, and what is the specific role of each question?
42. Why must unique identifier columns (such as `customer_id` or `passenger_id`) be dropped from the feature set before training?
43. What is error cost asymmetry, and why are the business costs of False Positives and False Negatives rarely equal in real-world problems?
44. What is the fundamental difference between memorization and generalization in machine learning?
45. Why is splitting data into training and testing sets strictly considered a data preparation step rather than a modeling step?
46. In a k-fold cross-validation setup, how many times is each individual row used for training and how many times for validation?
47. What does the output array of Scikit-learn's `cross_val_score()` represent, and why is its mean more reliable than any single fold score?
48. What are the statistical and practical trade-offs of choosing a very small test size (e.g., 5%) versus a very large test size (e.g., 50%)?
49. Why can a machine learning model never learn a pattern that does not exist or is not represented in the historical data?
50. How does a simple heuristic baseline help determine whether an ML model's complexity and maintenance cost are justified?
