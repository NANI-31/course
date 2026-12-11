# 50 Interview Questions – K-Means Clustering, Model Selection & Interpretability

> **Curriculum Source**: Grounded strictly in [Session 24.2: Clustering (Part 2)](file:///d:/Data/Github/course/sessions/.md/2/24.2%20Clustering) and [Session 24.1](file:///d:/Data/Github/course/sessions/.md/2/24.1%20Clustering,%20Model%20Selection%20&%20Explainability)  
> **Modular Folder**: [01_core_interview_questions/](file:///d:/Data/Github/course/ML%20interview/10_kmeans_clustering_and_model_selection/01_core_interview_questions/README.md) (Individual level files for modular study and answer keys)  
> **Scope**: 100% Pure Conceptual, Technical, and Methodological Questions (Strictly No Scenario Wrappers).  
> **Format**: Master Question Catalog linking to modular level files in [01_core_interview_questions/](file:///d:/Data/Github/course/ML%20interview/10_kmeans_clustering_and_model_selection/01_core_interview_questions/README.md).  
> **Topic Index**: [Topic 10 Overview & Navigation](file:///d:/Data/Github/course/ML%20interview/10_kmeans_clustering_and_model_selection/README.md)

---

### Modular Directory Links
- **[Level 1: Basic Conceptual Questions (1–10)](file:///d:/Data/Github/course/ML%20interview/10_kmeans_clustering_and_model_selection/01_core_interview_questions/level_01_basic_conceptual_questions.md)**
- **[Level 2: Understanding & Conceptual Differences (11–20)](file:///d:/Data/Github/course/ML%20interview/10_kmeans_clustering_and_model_selection/01_core_interview_questions/level_02_understanding_and_conceptual_differences.md)**
- **[Level 3: Train-Test Split & Data Preparation (21–30)](file:///d:/Data/Github/course/ML%20interview/10_kmeans_clustering_and_model_selection/01_core_interview_questions/level_03_train_test_split_and_data_preparation.md)**
- **[Level 4: Cross-Validation, Baselines & Evaluation (31–40)](file:///d:/Data/Github/course/ML%20interview/10_kmeans_clustering_and_model_selection/01_core_interview_questions/level_04_cross_validation_baselines_and_evaluation.md)**
- **[Level 5: Advanced Conceptual & Methodological Depth (41–50)](file:///d:/Data/Github/course/ML%20interview/10_kmeans_clustering_and_model_selection/01_core_interview_questions/level_05_advanced_conceptual_and_methodological_depth.md)**

---

## Level 1: Basic Conceptual Questions (1–10)

1. What is unsupervised learning, and how does it fundamentally differ from supervised learning?
2. What is clustering (also called data segmentation), and what are the two core questions it aims to answer about an unlabelled dataset?
3. How is clustering conceptually and mathematically different from classification?
4. What is the K-Means algorithm, and what does the hyperparameter K represent?
5. What is a cluster centroid in an m-dimensional feature space, and how is its geometric position determined?
6. What distance metric does standard K-Means use to measure the similarity between observations and cluster centroids?
7. State the Euclidean distance formula for 2D coordinate space and explain how it extends across m feature dimensions.
8. What does the pedagogical saying "birds of a feather flock together" signify in the context of K-Means clustering?
9. Is K-Means a one-pass algorithm or an iterative process? Explain what iterative means in this algorithmic context.
10. Name three recognized clustering algorithms and explain why a Convolutional Neural Network (CNN) is not a clustering algorithm.

---

## Level 2: Understanding & Conceptual Differences (11–20)

11. What are the four exact sequential steps (Q → S → R → P) executed during one complete pass of the K-Means algorithm?
12. Why must K centroids be initialized before any point-to-centroid distance calculation can take place?
13. How are new centroid coordinates recalculated once data points have been assigned to their nearest clusters?
14. What are the stopping conditions for the K-Means iterative loop, and when does the algorithm officially terminate?
15. Why can running standard K-Means twice on the exact same dataset with different random centroid initializations yield different final cluster groupings?
16. What is the role of the `n_init` parameter in Scikit-Learn's `KMeans`, and how does it select the winning clustering outcome?
17. What is `k-means++` initialization, why is it the default in Scikit-Learn, and how does it improve upon pure random centroid placement?
18. What does setting a fixed `random_state` achieve in `KMeans`, and does choosing `random_state=42` guarantee a higher quality clustering?
19. How does a fitted K-Means model predict the cluster assignment for a new, unseen customer observation?
20. Does the initialization order of centroids (e.g., C1 vs C2 vs C3) have any influence on how a new observation is assigned during inference? Explain why.

---

## Level 3: Train-Test Split & Data Preparation (21–30)

21. Why is feature scaling mandatory before running K-Means clustering on multi-feature tabular data?
22. What happens to the cluster boundaries if raw features with large numerical ranges (e.g., annual spend: ₹10,000–₹60,000) are clustered alongside small-range features (e.g., loyalty years: 1–8)?
23. How does `StandardScaler` transform feature columns, and why does its output contain both positive and negative values?
24. What is the mathematical and geometric difference between `StandardScaler` (z-score standardization) and `MinMaxScaler` in the context of clustering?
25. Why should you never perform a train-test split (`train_test_split`) when fitting a pure unsupervised clustering model like K-Means?
26. What happens if you pass an unencoded categorical column (such as contract type or region) directly into `StandardScaler` or `KMeans`?
27. Why must categorical features be one-hot encoded before clustering, and why is label encoding (0, 1, 2) inappropriate for nominal categories?
28. In `customer_segments.csv`, why is the `customer_id` column dropped before scaling and clustering?
29. If a dataset contains both binary categorical variables and continuous numerical variables, what preprocessing pipeline is required before clustering?
30. Does multiplying all values of a single feature column by 10 change the final K-Means cluster assignments? Why or why not?

---

## Level 4: Cross-Validation, Baselines & Evaluation (31–40)

31. What is Within-Cluster Sum of Squares (WCSS), also exposed as `inertia_` in Scikit-Learn's `KMeans`?
32. Why does WCSS / inertia strictly decrease as the number of clusters K increases, reaching zero when K equals the total number of samples?
33. Explain the Elbow Method: what is plotted on each axis, and how do you visually and mathematically identify the optimal K?
34. Why shouldn't a machine learning engineer simply pick the K value that minimizes WCSS / inertia?
35. What is the Silhouette Score, what is its mathematical range, and what do scores of +1, 0, and -1 signify?
36. In the silhouette formula `s(X) = (b - a) / max(a, b)`, what do terms `a` and `b` represent for an individual data point X?
37. If a data point has an intra-cluster distance `a = 2` and its average distances to two neighboring clusters are `3.6` and `3.2`, what is its exact silhouette score `s(X)`?
38. Under what geometric configuration will an individual observation receive a negative silhouette score?
39. How is the dataset-wide silhouette score computed from individual point silhouette scores in Scikit-Learn?
40. Between WCSS / inertia and the Silhouette Score, which metric can be computed for K=1, and why can the other not be calculated?

---

## Level 5: Advanced Conceptual & Methodological Depth (41–50)

41. What should you do when the Elbow Method suggests K=3 but the Silhouette Score peaks at K=2? How is this conflict resolved?
42. What is Cluster Profiling, and how is `df.groupby("cluster").mean()` used to validate whether discovered clusters are actionable?
43. Why might a business prefer K=3 clusters over K=2 even if K=2 has a mathematically higher silhouette score?
44. When comparing Logistic Regression, Decision Trees, and Random Forests in a unified churn experiment, why can't a single preprocessor be used for all three models?
45. In `ColumnTransformer`, what does `drop="if_binary"` do in `OneHotEncoder`, and why is dropping one dummy column desirable for binary features?
46. Why does Logistic Regression require `StandardScaler` while Decision Trees and Random Forests do not?
47. How does model explainability differ between Logistic Regression coefficients, Decision Tree split paths, and Random Forest feature importances?
48. In a standardized Logistic Regression model, how do you determine which feature has the greatest influence on churn risk, and what does the sign of its coefficient mean?
49. If Logistic Regression and Random Forest tie on test set F1-score (e.g., both achieve 0.882), which model should be chosen for production deployment and why?
50. Why is regularisation (Lasso / Ridge) not the same thing as feature importance, and how does Lasso indirectly act like feature selection?
