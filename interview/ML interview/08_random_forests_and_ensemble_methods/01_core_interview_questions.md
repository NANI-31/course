# 50 Interview Questions – Random Forests & Ensemble Methods

> **Curriculum Source**: Grounded strictly in [Session 22: Random Forests & Ensemble Methods](file:///d:/Data/Github/course/sessions/.md/2/22.%20Random%20Forests%20&%20Ensemble%20Methods)  
> **Modular Folder**: [01_core_interview_questions/](file:///d:/Data/Github/course/ML%20interview/08_random_forests_and_ensemble_methods/01_core_interview_questions/README.md) (Individual level files with verified comprehensive answers)  
> **Scope**: 100% Pure Conceptual, Technical, and Methodological Questions (Strictly No Scenarios).  
> **Format**: Master Question Catalog linking to full modular verified answer files in [01_core_interview_questions/](file:///d:/Data/Github/course/ML%20interview/08_random_forests_and_ensemble_methods/01_core_interview_questions/README.md).  
> **Module Index**: [Topic 08 Overview & Navigation](file:///d:/Data/Github/course/ML%20interview/08_random_forests_and_ensemble_methods/README.md)

---

### Modular Directory Links
- **[Level 1: Basic Conceptual Questions (1–10)](file:///d:/Data/Github/course/ML%20interview/08_random_forests_and_ensemble_methods/01_core_interview_questions/level_01_basic_conceptual_questions.md)**
- **[Level 2: Understanding & Conceptual Differences (11–20)](file:///d:/Data/Github/course/ML%20interview/08_random_forests_and_ensemble_methods/01_core_interview_questions/level_02_understanding_and_conceptual_differences.md)**
- **[Level 3: Bagging & Feature Sampling Mechanics (21–30)](file:///d:/Data/Github/course/ML%20interview/08_random_forests_and_ensemble_methods/01_core_interview_questions/level_03_bagging_and_feature_sampling.md)**
- **[Level 4: Hyperparameters & Tuning Dynamics (31–40)](file:///d:/Data/Github/course/ML%20interview/08_random_forests_and_ensemble_methods/01_core_interview_questions/level_04_random_forest_hyperparameters_and_tuning.md)**
- **[Level 5: Advanced Methodological & Architectural Depth (41–50)](file:///d:/Data/Github/course/ML%20interview/08_random_forests_and_ensemble_methods/01_core_interview_questions/level_05_advanced_conceptual_and_methodological_depth.md)**

---

## Level 1: Basic Conceptual Questions (1–10)

1. What is an ensemble method, and why do ensemble methods generally outperform a single standalone model?
2. What makes a single Decision Tree a "greedy" algorithm, and how does that greediness lead to severe overfitting?
3. What is Gini impurity, and how does a Decision Tree use the decrease in Gini impurity to select an optimal split point?
4. Why can an isolated split with zero impurity (like the gender example in lecture) be deceptive and represent memorization rather than generalization?
5. What is the medical panel / classroom voting analogy, and how does it explain the "wisdom of the crowd" in machine learning?
6. What is the fundamental definition of a Random Forest in terms of its two foundational sampling techniques?
7. What is the difference between how a Random Forest aggregates predictions for classification versus regression?
8. What is a "base model" (or base learner) in ensemble learning, and what specific algorithm serves as the base model in a Random Forest?
9. What is the fundamental difference between parallel ensemble methods (like bagging/Random Forest) and sequential ensemble methods (like boosting)?
10. Why does training multiple greedy decision trees on the exact same dataset without any randomization provide zero ensemble benefit?

---

## Level 2: Understanding & Conceptual Differences (11–20)

11. What is the difference between pruning an already-overgrown decision tree versus controlling tree growth via hyperparameters (pre-pruning)?
12. Why is pre-pruning using `max_depth` generally more practical than post-pruning in real-world data science workflows?
13. How does a Random Forest compare to a Single Decision Tree on raw predictive accuracy versus human interpretability?
14. In what business and regulatory contexts is a Single Decision Tree strictly mandatory over a Random Forest despite lower accuracy?
15. What is the difference between parametric algorithms (like Linear/Logistic Regression) and non-parametric tree ensembles?
16. Why do Decision Trees and Random Forests not require feature scaling (normalization or standardization), whereas Linear Models and K-Means do?
17. What is the mathematical relationship between the correlation among base trees and the overall variance reduction achieved by the ensemble?
18. Can a Random Forest extrapolate and predict target values outside the minimum and maximum range observed in the training set during regression? Explain why or why not.
19. Why are Random Forests particularly effective on high-dimensional tabular datasets (e.g., datasets with thousands of features) compared to logistic regression?
20. What is the difference between hard voting (majority vote) and soft voting (probability averaging) in an ensemble classifier?

---

## Level 3: Bagging & Feature Sampling Mechanics (21–30)

21. What is bootstrap aggregating (bagging), and how does bootstrap sampling work mathematically?
22. What does sampling "with replacement" mean, and what proportion of unique original training rows does each bootstrap bag contain on average?
23. What are Out-Of-Bag (OOB) observations, and how can they be used for model validation without a separate holdout validation split?
24. Why is observation sampling (bagging) alone insufficient to build a diverse Random Forest of greedy decision trees?
25. What is variable sampling (feature subsetting), and at what exact stage of tree construction does it occur?
26. Why must variable sampling be performed freshly at *every single split* within a tree rather than once at the beginning of each tree?
27. What is the default value of `max_features` in Scikit-Learn for classification (`RandomForestClassifier`) versus regression (`RandomForestRegressor`)?
28. What happens to tree diversity and individual tree strength if you set `max_features = 1`?
29. What happens to a Random Forest if you set `max_features = n_features` (all features)? How does it behave relative to standard bagging?
30. What is the role of `random_state` in Random Forest, and why does fixing `random_state=42` affect both observation and feature sampling?

---

## Level 4: Hyperparameters & Tuning Dynamics (31–40)

31. What does `n_estimators` control in `RandomForestClassifier`, and what is its default value in modern Scikit-Learn?
32. Can increasing `n_estimators` to an extremely large value (e.g., 5,000 trees) cause a Random Forest to overfit the training data? Explain why or why not.
33. Why did the test accuracy sweep across `n_estimators = [1, 5, 10, 50, 100, 200]` in class demonstrate diminishing returns and non-monotonic fluctuations?
34. How does `max_depth` affect individual tree bias and variance within an ensemble?
35. What is the operational difference between `min_samples_split` and `min_samples_leaf` in Scikit-Learn tree configuration?
36. How do you identify the optimal hyperparameter values using train/test accuracy curves (the "sweet spot" analysis)?
37. What is the computational cost (training time and memory complexity) of doubling `n_estimators` versus doubling `max_depth`?
38. What does the `bootstrap` hyperparameter do, and what happens if you set `bootstrap=False` in `RandomForestClassifier`?
39. What is `class_weight="balanced"` in `RandomForestClassifier`, and how does it adjust tree split calculations for imbalanced datasets?
40. What is the difference between tuning a single decision tree's `max_depth` and tuning a random forest's `max_depth`?

---

## Level 5: Advanced Methodological & Architectural Depth (41–50)

41. How do you access individual fitted trees inside a trained `RandomForestClassifier`, and what data type is stored in `model.estimators_`?
42. Why can two individual trees inside `model.estimators_` make conflicting predictions on the exact same test row, and how does the ensemble resolve this conflict?
43. How is `feature_importances_` (Mean Decrease in Impurity / MDI) calculated mathematically across the forest in Scikit-Learn?
44. Why do the values in `model.feature_importances_` always sum to exactly 1.0, and what is the danger of interpreting them as linear effect sizes?
45. What is the known statistical bias of MDI feature importance when evaluating features with high cardinality (many unique categories or values)?
46. Why does `model.predict()` in Scikit-Learn strictly require a 2D array input of shape `(n_samples, n_features)` rather than a 1D list for a single row?
47. Why is `joblib` specifically recommended over standard Python `pickle` for serializing trained Scikit-Learn ensemble models?
48. How does data leakage happen if a Random Forest is fitted on `(X, y)` before performing `train_test_split()`, and why is a near-100% training score not a proof of generalization?
49. Why does a Random Forest handle multi-collinear features (highly correlated inputs) more gracefully than Linear Regression, and how does it affect feature importances?
50. How does a Random Forest compare to a Single Decision Tree when deployed as a low-latency microservice, and what are the operational trade-offs?
