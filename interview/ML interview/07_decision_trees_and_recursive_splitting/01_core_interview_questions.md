# 07 Decision Trees And Recursive Splitting — 01 Core Interview Questions
## Master Index & Question Catalogue (Questions 01–50)

> **Curriculum Source**: Grounded strictly in [Session 21: Decision Trees](file:///d:/Data/Github/course/sessions/.md/2/21.%20Decision%20Trees)  
> **Topic Directory**: [07_decision_trees_and_recursive_splitting/](file:///d:/Data/Github/course/ML%20interview/07_decision_trees_and_recursive_splitting/README.md)  
> **Modular Subfolder**: [01_core_interview_questions/](file:///d:/Data/Github/course/ML%20interview/07_decision_trees_and_recursive_splitting/01_core_interview_questions/README.md)  
> **Target Audience**: Junior (L3) & Mid-Level (L4) Applied Machine Learning Engineers  
> **Status**: **100% Completed** — All 50 Questions with Verified Comprehensive Answer Keys across 5 Modular Levels.

---

### Core Questions Catalogue by Modular Level

#### [Level 1: Basic Conceptual Questions (01–10)](file:///d:/Data/Github/course/ML%20interview/07_decision_trees_and_recursive_splitting/01_core_interview_questions/level_01_basic_conceptual_questions.md)
- **Question 01**: What is a Decision Tree, and how does it arrive at a prediction?
- **Question 02**: What are the three structural parts of a trained Decision Tree?
- **Question 03**: What is the root node, and what does it represent before any split?
- **Question 04**: What is the operational difference between a decision node and a leaf node?
- **Question 05**: What are the two core questions a Decision Tree algorithm must answer at every node?
- **Question 06**: How does a Decision Tree Classifier assign a class prediction at a leaf node?
- **Question 07**: What is greedy recursive splitting, and why is the algorithm called "greedy"?
- **Question 08**: Why can a Decision Tree be interpreted as a chain of simple if-else rules?
- **Question 09**: What is the fundamental difference between a DecisionTreeRegressor and a DecisionTreeClassifier?
- **Question 10**: How does Scikit-Learn's `plot_tree` help visualize and inspect a fitted tree model?

#### [Level 2: Understanding & Conceptual Differences (11–20)](file:///d:/Data/Github/course/ML%20interview/07_decision_trees_and_recursive_splitting/01_core_interview_questions/level_02_understanding_and_conceptual_differences.md)
- **Question 11**: Why can Decision Trees capture complex non-linear class boundaries while Logistic Regression cannot?
- **Question 12**: Why are Decision Trees completely invariant to monotonic feature scaling (e.g., StandardScaler or MinMaxScaler)?
- **Question 13**: How do Decision Trees handle irrelevant or noisy features compared to Linear Regression?
- **Question 14**: What is the difference between parametric models (like Logistic Regression) and non-parametric models (like Decision Trees)?
- **Question 15**: How do Decision Trees capture feature interactions naturally without manual interaction terms?
- **Question 16**: What does an axis-parallel (orthogonal) decision boundary look like in 2D space, and what is its main limitation?
- **Question 17**: Why does a low Gini impurity at the root node NOT necessarily indicate that the model will generalize well?
- **Question 18**: How does a Decision Tree's interpretability compare to a linear model's regression coefficients?
- **Question 19**: What is the difference between pre-pruning (early stopping) and post-pruning in Decision Trees?
- **Question 20**: Why are individual Decision Trees notoriously prone to high variance (structural instability)?

#### [Level 3: Gini Impurity & Splitting Math (21–30)](file:///d:/Data/Github/course/ML%20interview/07_decision_trees_and_recursive_splitting/01_core_interview_questions/level_03_gini_impurity_and_splitting_math.md)
- **Question 21**: What is Gini Impurity, and what is its general mathematical formula?
- **Question 22**: What are the theoretical upper and lower bounds of Gini Impurity for a binary classification problem?
- **Question 23**: Hand-calculate the Gini Impurity of a transaction node containing 32 legitimate and 8 fraudulent records.
- **Question 24**: Hand-calculate the Gini Impurity of the Breast Cancer dataset root node (455 samples: 283 benign, 172 malignant).
- **Question 25**: What is Weighted Child Gini, and why can child node Gini values not simply be averaged?
- **Question 26**: Hand-calculate the Weighted Gini for the Breast Cancer root split (`worst concave points <= 0.1465`).
- **Question 27**: What is Information Gain, and what was the Information Gain achieved by the Breast Cancer root split?
- **Question 28**: Hand-calculate a split comparison: A root node with Gini = 0.42 has Candidate Split A (Weighted Gini = 0.39) and Candidate Split B (Weighted Gini = 0.44). Which split wins and why?
- **Question 29**: How does a Decision Tree determine candidate split thresholds for a continuous numerical feature?
- **Question 30**: Why does Mean Squared Error (MSE) break down as a splitting criterion for classification, necessitating Gini Impurity?

#### [Level 4: Hyperparameters & Pruning Mechanics (31–40)](file:///d:/Data/Github/course/ML%20interview/07_decision_trees_and_recursive_splitting/01_core_interview_questions/level_04_hyperparameters_and_pruning_mechanics.md)
- **Question 31**: What causes a Decision Tree to overfit, and how is this failure mode diagnosed using training versus test accuracy?
- **Question 32**: What does the `max_depth` hyperparameter control, and how does varying it govern the bias-variance trade-off?
- **Question 33**: What is the role of `min_samples_split`, and how does it prevent an algorithm from making unreliable splits?
- **Question 34**: What is the difference between `min_samples_split` and `min_samples_leaf`?
- **Question 35**: Why is a training accuracy of 100% a dangerous warning sign rather than a success metric in Decision Trees?
- **Question 36**: How does reducing the number of input features mitigate overfitting in deep Decision Trees?
- **Question 37**: What is a "decision stump", and what role does it play in machine learning?
- **Question 38**: How does `min_impurity_decrease` function as an early-stopping regularization criterion?
- **Question 39**: Why does tuning `max_depth` by picking the value with the highest training accuracy fail catastrophically?
- **Question 40**: What is the operational difference between hyperparameter pre-pruning and cost-complexity post-pruning (`ccp_alpha`)?

#### [Level 5: Feature Importance & Interpretability (41–50)](file:///d:/Data/Github/course/ML%20interview/07_decision_trees_and_recursive_splitting/01_core_interview_questions/level_05_feature_importance_and_interpretability.md)
- **Question 41**: What is Feature Importance in a Decision Tree, and how is it mathematically calculated using Mean Decrease in Impurity (MDI)?
- **Question 42**: Why do Scikit-Learn's `feature_importances_` always sum strictly to 1.0, and how should their relative values be interpreted?
- **Question 43**: What was the exact feature importance profile of the Loan Approval tree in Session 21, and what does it reveal about the model's decision logic?
- **Question 44**: What is the known structural bias of Mean Decrease in Impurity (MDI) toward continuous or high-cardinality features?
- **Question 45**: How does Scikit-Learn's `tree.decision_path(X)` work, and what specific data structure does it return?
- **Question 46**: What is the operational difference between `tree.apply(X)` and `tree.predict(X)` in Scikit-Learn?
- **Question 47**: How do you extract the exact feature names, comparison operators, and split thresholds along a decision path using `tree.tree_` attributes?
- **Question 48**: Translate a real prediction path from the Session 21 Loan Approval dataset into a plain-language explanation suitable for a bank loan officer and regulatory auditor.
- **Question 49**: Why does a single Decision Tree's feature importance ranking tend to be unstable between different training resamples?
- **Question 50**: In what production situations would you choose a single Decision Tree over a superior-performing Random Forest or Gradient Boosted Tree?
