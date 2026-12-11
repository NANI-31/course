# Clustering (Part 2) — Comprehensive Mock Exam (125 Questions)

---

### 1. Question

A retail analytics team receives an `n × m` customer table containing `annual_spend`, `purchase_frequency_per_month`, `avg_basket_value`, and `loyalty_years`, with no target column indicating churn, tier, or conversion.

Which statement accurately describes the machine learning setup for this dataset?

- [ ] **A.** It is a supervised classification setup because the output clusters will eventually be labeled `0`, `1`, and `2`.
- [ ] **B.** It is a supervised regression setup because all four input columns contain continuous numeric measurements.
- [ ] **C.** It is an unsupervised learning setup where clustering discovers natural groupings solely from feature similarity without a target variable.
- [ ] **D.** It is a convolutional deep learning setup because segmenting customers visually on a scatter plot requires spatial filters.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Assigning integer cluster IDs (`0`, `1`, `2`) after fitting does not make a task supervised; supervised learning requires ground-truth target labels before training.
- **Option B (Incorrect):** Regression predicts a continuous target variable `y`, whereas this `n × m` table has no target column at all.
- **Option C (Correct):** Unsupervised learning operates on data with no target variable, and clustering finds natural groups by answering how many groups exist and which point belongs to which group.
- **Option D (Incorrect):** Convolutional Neural Networks (CNNs) belong to deep learning for grid/image data, not tabular clustering.

</details>

---

### 2. Question

A data science trainee is reviewing algorithms taught across the curriculum and needs to separate true clustering algorithms from algorithms belonging to other paradigms.

Select every algorithm below that is a clustering algorithm.

- [ ] **A.** K-Means
- [ ] **B.** DBSCAN
- [ ] **C.** Gaussian Mixture Models (GMM)
- [ ] **D.** Convolutional Neural Network (CNN)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** K-Means is the most popular clustering algorithm; it partitions data into `K` groups around centroids.
- **Option B (Correct):** DBSCAN is a density-based clustering algorithm listed alongside K-Means and GMM in the session materials.
- **Option C (Correct):** Gaussian Mixture Models (GMM) is a probabilistic clustering technique for discovering natural groups.
- **Option D (Incorrect):** CNN is a deep learning architecture, not a clustering algorithm.

</details>

---

### 3. Question

During a bank credit card campaign planning meeting, an analyst plots customers by `salary` and `loan_value` and observes distinct visual groupings (for example, high salary with high loans vs. high salary with few loans).

Why is clustering—also called segmentation—valuable before launching the campaign?

- [ ] **A.** It predicts the exact credit score of each applicant using ordinary least squares regression.
- [ ] **B.** It identifies distinct behavioral groups so the bank can tailor targeted offers to the group most suited to each product rather than sending one uniform campaign to everyone.
- [ ] **C.** It eliminates the need for feature scaling by automatically converting rupees and percentages to z-scores internally inside `KMeans`.
- [ ] **D.** It guarantees that every customer segment has identical row counts after convergence.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Clustering has no target variable and does not perform regression to predict continuous scores.
- **Option B (Correct):** Segmentation groups observations with similar behavior ("birds of a feather flock together") so businesses can aim separate, relevant campaigns at each distinct segment.
- **Option C (Incorrect):** `KMeans` does not scale features internally; analysts must explicitly scale numeric columns (e.g., via `StandardScaler`) beforehand.
- **Option D (Incorrect):** Cluster sizes depend on the underlying data distribution and need not be equal.

</details>

---

### 4. Question

Consider the iterative loop of the K-Means clustering algorithm once `K` initial centroids have been placed in the feature space.

Which sequence correctly orders the core steps inside each K-Means iteration?

- [ ] **A.** Recalculate centroids → Assign each point to nearest centroid → Compute Euclidean distances → Check stopping criteria
- [ ] **B.** Compute Euclidean distance from every point to every centroid → Assign each point to its closest centroid → Recalculate each centroid as the mean of its assigned points → Check stopping criteria
- [ ] **C.** Assign points randomly to `K` buckets → Drop high-variance features → Compute Silhouette score → Stop immediately
- [ ] **D.** Fit `StandardScaler` on test data → Compute Manhattan distances → Run `train_test_split` → Recalculate centroids

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Centroids cannot be recalculated before points are assigned to their closest centroids based on distances.
- **Option B (Correct):** K-Means initializes `K` centroids, then repeats: (1) calculate Euclidean distance from every point to every centroid, (2) assign each point to the closest centroid, (3) recalculate each centroid as the mean position of its assigned points, and (4) check whether assignments changed or `max_iter` was reached.
- **Option C (Incorrect):** K-Means does not drop features or use Silhouette score as its iteration update step.
- **Option D (Incorrect):** K-Means uses no train/test split and relies on Euclidean distance rather than Manhattan distance in the standard formulation.

</details>

---

### 5. Question

In `sklearn.cluster.KMeans`, what conditions cause the iterative clustering loop to terminate?

Choose all stopping criteria that apply.

- [ ] **A.** No data point changes its cluster assignment between consecutive iterations.
- [ ] **B.** The algorithm reaches the maximum iteration limit (`max_iter`, default `300`).
- [ ] **C.** Centroid movement falls within the convergence tolerance threshold.
- [ ] **D.** The Silhouette score exceeds `0.50` on a held-out validation split.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Convergence occurs when assignments stabilize and no point switches clusters between iterations.
- **Option B (Correct):** `max_iter` (default `300` in Scikit-Learn) acts as an upper bound so the loop stops even if boundary points keep oscillating.
- **Option C (Correct):** As noted in the session notes, a tolerance setting (`tol`) also stops the algorithm automatically when centroids barely move.
- **Option D (Incorrect):** K-Means does not monitor Silhouette score internally or use a held-out validation split as a stopping condition.

</details>

---

### 6. Question

A teammate claims that `K` in K-Means is a learned parameter estimated directly from the data during `.fit()`, just like linear regression coefficients `coef_`.

Why is this claim incorrect?

- [ ] **A.** `K` is a hyperparameter chosen by the practitioner before fitting, similar to `n_estimators` in a Random Forest.
- [ ] **B.** `K` is always fixed at `3` inside Scikit-Learn unless `StandardScaler` is omitted.
- [ ] **C.** `K` is automatically learned from the target column `y` via stratified cross-validation.
- [ ] **D.** `K` represents the number of features `m` in the input table rather than the number of clusters.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Like `n_estimators` in a Random Forest, `K` (`n_clusters`) is a hyperparameter set by the user prior to fitting, not a parameter learned by optimization.
- **Option B (Incorrect):** `n_clusters` can be set to any positive integer (default `8` in Scikit-Learn, though `3` was explored in the customer segmentation notebook).
- **Option C (Incorrect):** Clustering is unsupervised and has no target column `y`.
- **Option D (Incorrect):** `K` is the number of clusters to form; `m` denotes the number of feature columns.

</details>

---

### 7. Question

A data scientist runs `KMeans(n_clusters=3)` twice without fixing `random_state` and notices slightly different cluster boundaries or label orderings between runs.

Which Scikit-Learn `KMeans` settings directly address initialization quality and run-to-run stability?

- [ ] **A.** `stratify=y` and `test_size=0.25`
- [ ] **B.** `init="k-means++"` (smarter initial centroid placement) and `n_init` (running multiple random starts and keeping the best result), along with `random_state`
- [ ] **C.** `drop="if_binary"` and `remainder="passthrough"`
- [ ] **D.** `zero_division=0` and `max_depth=3`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `stratify` and `test_size` are `train_test_split` arguments for supervised workflows, not `KMeans` settings.
- **Option B (Correct):** `init="k-means++"` selects well-spaced initial centroids automatically, `n_init` tries multiple initializations and retains the lowest-inertia solution, and `random_state` seeds randomness for reproducibility.
- **Option C (Incorrect):** Those are parameters for `OneHotEncoder` and `ColumnTransformer`.
- **Option D (Incorrect):** Those are parameters for classification metric functions and `DecisionTreeClassifier`.

</details>

---

### 8. Question

An analyst begins a clustering project on an unlabeled `customer_segments.csv` file and writes `train_test_split(X, test_size=0.25, random_state=42)` before fitting `KMeans`.

Why is splitting into train and test sets considered a common trap in standard K-Means clustering?

- [ ] **A.** `KMeans` raises a `ValueError` whenever given fewer than 1,000 rows.
- [ ] **B.** Clustering has no ground-truth target labels `y` to evaluate predictions against on a test set, so the entire scaled dataset is typically passed into `fit` / `fit_predict`.
- [ ] **C.** `train_test_split` automatically drops non-numeric ID columns, distorting centroid indices.
- [ ] **D.** `StandardScaler` cannot transform arrays that have been split by row index.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `KMeans` works on small datasets too (for example, 36 rows in the session notebook).
- **Option B (Correct):** Without target labels `y`, there is no labeled test evaluation metric like test accuracy or test R², so the full preprocessed dataset is passed to discover clusters.
- **Option C (Incorrect):** `train_test_split` slices rows without modifying or dropping columns.
- **Option D (Incorrect):** `StandardScaler` works normally on row-sliced arrays in supervised pipelines.

</details>

---

### 9. Question

Why must numeric columns such as `annual_spend` (in thousands) and `loyalty_years` (single digits) be standardized with `StandardScaler` before running K-Means?

Select every correct statement.

- [ ] **A.** K-Means relies on Euclidean distance, so large-magnitude columns will dominate distance calculations unless all numeric columns are brought to a comparable scale.
- [ ] **B.** `StandardScaler` transforms each feature to have mean `0` and standard deviation `1` (unit variance), producing both negative and positive values.
- [ ] **C.** Unlike `MinMaxScaler`, which squeezes values into `[0, 1]`, `StandardScaler` centers features around `0` relative to the standard normal distribution.
- [ ] **D.** `StandardScaler` automatically performs one-hot encoding on string columns like `contract_type` so categorical features can enter K-Means directly.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Unscaled features on larger numeric ranges (like ₹10,000–₹60,000 vs. 1–6 years) overpower smaller-range features in Euclidean distance purely due to units.
- **Option B (Correct):** `StandardScaler` subtracts the column mean and divides by the column standard deviation, yielding mean `0` and variance `1`.
- **Option C (Correct):** `StandardScaler` yields positive and negative z-scores centered at `0`, contrasting with min-max scaling into `[0, 1]`.
- **Option D (Incorrect):** `StandardScaler` only accepts numeric inputs and raises an error on strings; categorical columns require one-hot encoding first.

</details>

---

### 10. Question

Suppose a dataset includes a `customer_tier` column encoded as integers `0`, `1`, and `2` representing `"Bronze"`, `"Silver"`, and `"Gold"`—or arbitrary category codes `"North"=0, "South"=1, "East"=2`.

What happens if you pass raw integer category codes directly into `StandardScaler` and `KMeans` instead of one-hot encoding them first?

- [ ] **A.** K-Means automatically treats integer columns with fewer than 5 unique values as nominal categories and ignores Euclidean distance on them.
- [ ] **B.** Scaling and computing Euclidean distance on arbitrary integer codes falsely imposes a numerical ordering and equal spacing between categories that may not exist.
- [ ] **C.** `StandardScaler` automatically converts integer columns into binary dummy variables when `n_clusters=3`.
- [ ] **D.** K-Means refuses to run unless all columns are strictly `float64` before `OneHotEncoder` is imported.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `KMeans` treats every column in its numeric matrix equally as a continuous coordinate when computing Euclidean distances.
- **Option B (Correct):** Encoding nominal categories as `0, 1, 2` and scaling them implies that category `2` is twice as far from `0` as `1` is, and sits "between" or "above" other categories geometrically. One-hot encoding prevents false ordinal distances.
- **Option C (Incorrect):** `StandardScaler` never performs one-hot encoding.
- **Option D (Incorrect):** `KMeans` accepts integer or float numeric arrays, though passing raw categorical integer codes is conceptually wrong.

</details>

---

### 11. Question

A data scientist is evaluating candidate values of `K` from `2` to `8` using the Elbow Method and Within-Cluster Sum of Squares (WCSS, also called `inertia_`).

Which statements accurately characterize WCSS and the Elbow Method?

- [ ] **A.** WCSS measures the sum of squared Euclidean distances between each data point and its assigned cluster centroid.
- [ ] **B.** As `K` increases, WCSS generally decreases because adding more centroids allows points to sit closer to a cluster center.
- [ ] **C.** The optimal `K` in an elbow plot is always the largest `K` tested because it has the minimum WCSS.
- [ ] **D.** The "elbow" is the point where WCSS stops dropping sharply and begins to flatten out with diminishing marginal gains.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** WCSS (`km.inertia_`) equals `∑ ||xᵢ - μ_c||²` across all points and their assigned centroids.
- **Option B (Correct):** More clusters partition the space into smaller pockets, monotonically reducing within-cluster squared distances (reaching `0` when `K = n`).
- **Option C (Incorrect):** Choosing the maximum `K` solely for minimal WCSS leads to trivial over-segmentation (every point as its own cluster at `K = n`).
- **Option D (Correct):** The elbow marks the inflection where the steep initial reduction transitions into a gentle, flat slope.

</details>

---

### 12. Question

A data point `X` belongs to Cluster 1. Its average Euclidean distance to all other points in Cluster 1 is `a`, and its average Euclidean distance to all points in the nearest neighboring cluster is `b`.

Which statements about the Silhouette score `s(X) = (b - a) / max(a, b)` are correct?

- [ ] **A.** The Silhouette score always lies in the range `[-1, +1]`, where values closer to `+1` indicate well-separated, cohesive clusters.
- [ ] **B.** Good clustering minimizes intra-cluster distance `a` while maximizing inter-cluster distance `b`.
- [ ] **C.** A negative Silhouette score (`s(X) < 0`) occurs when `a > b`, meaning the point is on average closer to a neighboring cluster than to its own cluster.
- [ ] **D.** The overall Silhouette score of a clustering solution equals the maximum `s(X)` observed across all points.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Because `(b - a)` is divided by `max(a, b)`, `s(X)` is bounded between `-1` and `+1`, with `+1` ideal, `0` overlapping, and `-1` misassigned.
- **Option B (Correct):** Compact clusters (small `a`) far from other clusters (large `b`) yield high `(b - a) / max(a, b)`.
- **Option C (Correct):** When `a > b`, `b - a < 0`, signaling that point `X` sits closer to another cluster than its assigned one.
- **Option D (Incorrect):** `silhouette_score` computes the *mean* (average) of individual `s(X)` values across all points, not the maximum.

</details>

---

### 13. Question

Suppose the Elbow Method clearly points to `K = 3` on a customer dataset, while the Silhouette score peaks at `K = 2`.

How should a practitioner resolve this conflict according to the course workflow?

- [ ] **A.** Always obey the Silhouette score because it is bounded between `-1` and `+1` whereas WCSS is unbounded.
- [ ] **B.** Always obey the Elbow Method because K-Means minimizes WCSS during training.
- [ ] **C.** Perform cluster profiling by computing per-cluster feature averages for both `K = 2` and `K = 3` and choose the `K` that produces distinct, business-actionable segments.
- [ ] **D.** Average `2` and `3` and fit `KMeans(n_clusters=2.5)`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Relying blindly on a single metric can merge genuinely actionable customer segments (such as mid-spend and high-spend groups).
- **Option B (Incorrect):** Metrics are decision inputs, not substitutes for business interpretability.
- **Option C (Correct):** Business convenience and cluster profiling serve as the tiebreaker when Elbow and Silhouette disagree; if `K = 3` keeps segments clearly separated and actionable, `K = 3` is preferred despite a slightly lower Silhouette score.
- **Option D (Incorrect):** `n_clusters` must be an integer; `2.5` is invalid.

</details>

---

### 14. Question

When comparing Logistic Regression, Decision Tree, and Random Forest classifiers on the same churn dataset using Scikit-Learn, why is a `ColumnTransformer` paired with a `Pipeline` recommended?

Select every correct reason.

- [ ] **A.** `ColumnTransformer` routes categorical columns (to `OneHotEncoder`) and numeric columns (to `StandardScaler` or `passthrough`) inside one unified object.
- [ ] **B.** Wrapping preprocessing and the estimator inside a `Pipeline` ensures `.fit()` only learns scaling parameters and encodings from `X_train` when trained, preventing data leakage from `X_test`.
- [ ] **C.** Storing `Pipeline` objects in a dictionary lets a single `for` loop fit and evaluate all candidate classifiers cleanly without copy-pasting preprocessing scripts.
- [ ] **D.** `Pipeline` automatically detects whether a model is tree-based and disables `StandardScaler` even when `StandardScaler` is explicitly listed inside `ColumnTransformer`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `ColumnTransformer` applies distinct transformers to specified column subsets in one clean step.
- **Option B (Correct):** Calling `pipe.fit(X_train, y_train)` fits transformers solely on `X_train`, and `pipe.predict(X_test)` applies those learned parameters to `X_test`.
- **Option C (Correct):** Dictionary iteration (`for name, pipe in models.items():`) standardizes training and metric collection across heterogeneous models.
- **Option D (Incorrect):** `Pipeline` never silently overrides your `ColumnTransformer`; that is why the notebook explicitly builds two separate preprocessors (`pre_scaled` and `pre_plain`).

</details>

---

### 15. Question

In the customer churn comparison workflow, why does Logistic Regression receive `pre_scaled` (which applies `StandardScaler` to numeric features), whereas Decision Tree and Random Forest receive `pre_plain` (`remainder="passthrough"`)?

- [ ] **A.** Decision Trees and Random Forests crash with a `ValueError` if given standardized negative values.
- [ ] **B.** Logistic Regression optimizes weights using derivatives and depends on feature scale for optimization and comparable coefficient magnitudes, whereas tree-based models split on threshold rules like `tenure_months <= 28.5` that are invariant to monotonic scaling.
- [ ] **C.** `OneHotEncoder` cannot be used inside `ColumnTransformer` unless `StandardScaler` is removed for tree models.
- [ ] **D.** Unscaled features guarantee `1.00` recall on any tree-based classifier.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Tree models do not crash on negative values; scaling is simply unnecessary for threshold splits and keeps raw thresholds readable (e.g., `tenure_months <= 28.50`).
- **Option B (Correct):** Gradient/derivative-based optimization and magnitude-based coefficient interpretation in Logistic Regression depend on feature scale, while single-feature threshold splits in trees do not.
- **Option C (Incorrect):** `OneHotEncoder` works identically inside both `pre_scaled` and `pre_plain`.
- **Option D (Incorrect):** Recall depends on data patterns and class separability, not on omitting scaling.

</details>

---

### 16. Question

What does passing `drop="if_binary"` to `OneHotEncoder(drop="if_binary")` accomplish on columns `used_mobile_app` (`"Yes"`, `"No"`) and `contract_type` (`"Monthly"`, `"Annual"`, `"Two-Year"`)?

- [ ] **A.** It drops `used_mobile_app` completely from the dataset and keeps only `contract_type`.
- [ ] **B.** It drops one dummy column for `used_mobile_app` (leaving 1 binary column because it has exactly 2 categories) while keeping all 3 dummy columns for `contract_type` (because it has more than 2 categories).
- [ ] **C.** It drops one dummy column from every categorical feature regardless of cardinality.
- [ ] **D.** It drops rows containing missing values before encoding.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** One column is still retained to represent the binary feature (e.g., `used_mobile_app_Yes`).
- **Option B (Correct):** `drop="if_binary"` avoids redundant collinear pairs for 2-category features (`gender_male` and `gender_female`, or `Yes`/`No`) while keeping all dummy columns for multi-category features (`contract_type`).
- **Option C (Incorrect):** Dropping one column from every categorical feature corresponds to `drop="first"`, not `drop="if_binary"`.
- **Option D (Incorrect):** `drop` controls dummy column removal, not missing-row filtering.

</details>

---

### 17. Question

In a supervised churn classification dataset where only 16% of customers actually churn, a naive baseline model predicts `"no churn"` (`0`) for every single customer.

Why is relying on `accuracy_score` alone a dangerous trap here?

- [ ] **A.** Accuracy would be roughly 84% even though the model catches zero actual churners (`recall = 0.0`), making Precision, Recall, and F1-score essential to evaluate usefulness.
- [ ] **B.** `accuracy_score` throws a `ZeroDivisionError` whenever the positive class is below 20%.
- [ ] **C.** Accuracy only counts False Positives and ignores True Negatives.
- [ ] **D.** `accuracy_score` automatically rescales predictions using `StandardScaler`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** On imbalanced datasets (84% non-churn, 16% churn), predicting all zeros achieves ~84% accuracy while failing completely at identifying churners; precision, recall, and F1 expose this failure.
- **Option B (Incorrect):** Accuracy divides `(TP + TN) / N`, which is well-defined whenever `N > 0`.
- **Option C (Incorrect):** Accuracy counts `(TP + TN) / (TP + TN + FP + FN)`.
- **Option D (Incorrect):** `accuracy_score` compares discrete predicted and true labels without scaling.

</details>

---

### 18. Question

How do the three supervised classifiers taught in this session differ in their primary model explainability mechanisms?

Select every accurate mapping.

- [ ] **A.** Logistic Regression provides signed coefficients (`coef_[0]`) where, on scaled features, magnitude reflects influence and sign indicates direction of risk.
- [ ] **B.** Decision Trees provide human-readable `if/else` split paths (via `export_text`) that trace an individual prediction from root to leaf.
- [ ] **C.** Random Forests aggregate many trees so single paths are unreadable; instead, `.feature_importances_` provides a ranked score of each feature's splitting usefulness.
- [ ] **D.** Random Forests output a single linear log-odds equation `z = b0 + b1·x1 + ...` identical in form to Logistic Regression.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** In `z = b0 + b1·x1 + ...`, positive coefficients raise predicted log-odds/probability and negative coefficients lower it; scaling enables direct magnitude comparison.
- **Option B (Correct):** A single decision tree's `export_text` output gives exact threshold rules leading to a leaf class.
- **Option C (Correct):** Because a Random Forest combines dozens or hundreds of trees, `feature_importances_` summarizes relative importance across the ensemble.
- **Option D (Incorrect):** Random Forests are non-linear ensembles of trees, not linear log-odds equations.

</details>

---

### 19. Question

A student observes that Lasso regression shrinks weak feature coefficients all the way to zero, effectively dropping them from the equation, and writes in their report: *"Lasso regularization is a feature importance ranking metric."*

Why is that statement flagged as a common misconception in the session notes?

- [ ] **A.** Lasso only works on unsupervised clustering tasks, never on regression.
- [ ] **B.** Regularization adds a penalty term to control overfitting/underfitting; dropping weak variables is an indirect feature-selection side effect, not a direct measurement of feature importance.
- [ ] **C.** Lasso increases all coefficients equally so none can ever become zero.
- [ ] **D.** Only `SGDRegressor` supports penalty terms, whereas Lasso and Ridge do not.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Lasso (`sklearn.linear_model.Lasso`) is a supervised linear regression model with an L1 penalty.
- **Option B (Correct):** As emphasized in the Pre-Read and Notes, Lasso and Ridge control overfitting via loss penalties; while Lasso indirectly mimics feature selection by zeroing weak predictors, regularization is not the same as measuring feature importance.
- **Option C (Incorrect):** Ridge shrinks coefficients toward zero without forcing exact zeros, whereas Lasso can drive coefficients to zero.
- **Option D (Incorrect):** Lasso, Ridge, ElasticNet, and SGDRegressor all incorporate penalty/regularization mechanisms.

</details>

---

### 20. Question

Reviewing the supervised workflow recap in the lesson notes, which statements accurately compare `model.score(X_test, y_test)` and `r2_score(y_test, y_pred)` for a fitted `LinearRegression` model?

Choose all that apply.

- [ ] **A.** Both return the R² coefficient of determination on the test set.
- [ ] **B.** `model.score(X_test, y_test)` generates predictions internally from `X_test` before computing R².
- [ ] **C.** `r2_score(y_test, y_pred)` requires you to pass predictions you already computed with `model.predict(X_test)`.
- [ ] **D.** `model.score(X_test, y_test)` computes R² on `X_train` even when `X_test` is passed.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** For Scikit-Learn regression estimators, `.score()` defaults to R², matching `sklearn.metrics.r2_score`.
- **Option B (Correct):** `model.score(X_test, y_test)` calls `predict(X_test)` under the hood and compares against `y_test`.
- **Option C (Correct):** `r2_score` is a metric function taking `(y_true, y_pred)`.
- **Option D (Incorrect):** `model.score(X_test, y_test)` evaluates strictly on the arrays passed to it (`X_test, y_test`).

</details>

---

### 21. Question

Two analysts run the exact same `train_test_split` and `RandomForestClassifier` script in separate notebooks on the same CSV file, yet one analyst changes `random_state=42` to `random_state=7`.

What is the expected effect of changing `random_state`?

- [ ] **A.** The specific integer value (`42` vs `7`) has no intrinsic quality advantage, but changing it changes the random train/test split and tree sampling/splitting choices, so fitted metrics and coefficients will differ.
- [ ] **B.** Setting `random_state=42` mathematically guarantees higher test accuracy than `random_state=7` on every dataset.
- [ ] **C.** `random_state` only affects `KMeans` and is ignored by `train_test_split` and `RandomForestClassifier`.
- [ ] **D.** Changing `random_state` raises a `ValueError` unless `n_estimators` equals `random_state`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** The choice of seed (`1`, `7`, `42`) carries no special mathematical meaning; reusing the *same* seed ensures reproducibility across runs and notebooks, while changing it alters the split and random forest sampling.
- **Option B (Incorrect):** `42` is merely a popular convention, not a superior seed.
- **Option C (Incorrect):** `random_state` controls randomness in `train_test_split`, `RandomForestClassifier`, `DecisionTreeClassifier`, and `KMeans`.
- **Option D (Incorrect):** `n_estimators` and `random_state` are completely independent parameters.

</details>

---

### 22. Question

After fitting `KMeans` on `customer_segments.csv`, a brand-new customer arrives with known `annual_spend`, `purchase_frequency_per_month`, `avg_basket_value`, and `loyalty_years`.

How does the fitted workflow assign this new customer to an existing cluster?

- [ ] **A.** Re-run `StandardScaler().fit_transform` on the single new row alone so its values all become `0`, then check `inertia_`.
- [ ] **B.** Transform the new customer's features using the *already fitted* `scaler.transform(...)`, compute the Euclidean distance from that scaled point to each learned centroid, and assign the customer to the nearest centroid (e.g., via `kmeans.predict(...)`).
- [ ] **C.** Append the customer to `X` and run `train_test_split` with `stratify=cluster`.
- [ ] **D.** Retrain `LogisticRegression` on the original unclustered data without `KMeans`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Calling `fit_transform` on a single row gives `std = 0` and outputs all zeros, destroying the feature values! You must use `.transform()` with the previously fitted `scaler`.
- **Option B (Correct):** New observations are scaled with the fitted scaler's mean/std and assigned to the cluster whose centroid has the smallest Euclidean distance.
- **Option C (Incorrect):** Assigning a single unseen observation via `kmeans.predict` does not require supervised splitting.
- **Option D (Incorrect):** Logistic Regression is supervised and unrelated to assigning a point to a K-Means centroid.

</details>

---

### 23. Question

Consider the linear regression equation `y = m₁x₁ + m₂x₂ + c` fitted via `sklearn.linear_model.LinearRegression`.

Which statements accurately map the formula components to Scikit-Learn attributes?

- [ ] **A.** `model.coef_` stores the slopes (`m₁, m₂`), showing how much `y` changes per one-unit increase in each feature holding other features fixed.
- [ ] **B.** `model.intercept_` stores `c`, the predicted value of `y` when every feature `xᵢ` equals `0`.
- [ ] **C.** An intercept of `-0.7` shifts the predicted line upward by `+0.7`.
- [ ] **D.** Models like `Ridge`, `Lasso`, `ElasticNet`, and `SGDRegressor` share the same `.fit()` and `.score()` interface, allowing comparison in a single loop.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** `coef_` holds the feature weights/slopes `m₁, m₂, ...`.
- **Option B (Correct):** `intercept_` holds the constant term `c` (value when all `xᵢ = 0`).
- **Option C (Incorrect):** A negative intercept of `-0.7` shifts the line *downward* by `0.7`.
- **Option D (Correct):** All Scikit-Learn linear regressors share the `.fit(X, y)` and `.score(X, y)` API, enabling a unified comparison loop.

</details>

---

### 24. Question

A practitioner runs `RandomForestClassifier(n_estimators=100, random_state=42)` on a dataset with 3 features (`age`, `salary`, `experience`) and 800 training rows.

Which statement accurately describes how the Random Forest makes predictions?

- [ ] **A.** It builds a single tree of depth 100 on all 800 rows and averages the leaf thresholds.
- [ ] **B.** It builds 100 decision trees, each using different samples of rows and features with different threshold splits, and combines their individual decisions into a more accurate ensemble prediction.
- [ ] **C.** It requires `StandardScaler` on `salary` because `salary` (5,000–10,000) is numerically larger than `experience` (0–10).
- [ ] **D.** It explicitly guarantees that every tree uses all 3 features at the root node.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `n_estimators=100` specifies 100 separate trees, not depth 100 of one tree.
- **Option B (Correct):** A Random Forest is an ensemble of `n_estimators` trees trained on different data/feature samples whose predictions are pooled together.
- **Option C (Incorrect):** Tree splits on numeric features (`salary > threshold`) are unaffected by feature scale.
- **Option D (Incorrect):** Because each tree samples features differently, a given tree might not even use every feature.

</details>

---

### 25. Question

Compare how `LogisticRegression` and `RandomForestClassifier` handle interpretability in a high-dimensional healthcare dataset with 500 variables.

Which statement best captures the trade-off highlighted in the lesson notes?

- [ ] **A.** Random Forest feature importance quantifies both the exact sign (positive vs. negative effect) and unit change in log-odds for each of the 500 features.
- [ ] **B.** Logistic Regression coefficients quantify both the direction (positive/negative) and magnitude of each feature's effect, whereas Random Forest `feature_importances_` ranks overall variable influence without giving a signed effect equation.
- [ ] **C.** Neither model offers any explainability once the number of features exceeds `10`.
- [ ] **D.** Decision tree path inspection (`export_text`) is impossible when `max_depth=3` is set.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `feature_importances_` values are non-negative numbers summing to `1.0`; they rank importance without indicating positive or negative direction.
- **Option B (Correct):** Logistic Regression provides signed, quantitative coefficients (when features are scaled), whereas Random Forest feature importance ranks relative splitting usefulness without quantifying direction or an exact equation.
- **Option C (Incorrect):** In fact, automated explainability tools like coefficients and feature importances matter *most* on large datasets with 70–500 variables where manual inspection is impossible.
- **Option D (Incorrect):** Setting `max_depth=3` specifically keeps `export_text` short and readable.

</details>

---
### 26. Question

In the end-to-end clustering workflow summarized in the lesson notes, what is the proper sequence of stages from raw unlabeled data to final business segment selection?

- [ ] **A.** Fit `KMeans` → Drop IDs → Scale features → Run `train_test_split` → Pick `K` with lowest inertia
- [ ] **B.** Start with unlabeled data and a business goal → Remove non-predictive IDs and scale features → Run K-Means across candidate `K` values for the elbow graph and Silhouette scores → Profile each candidate's clusters by feature means → Select the business-actionable `K`
- [ ] **C.** One-hot encode numeric columns → Run Logistic Regression → Compute R² → Pick `K` equal to `len(columns)`
- [ ] **D.** Compute Silhouette scores on unscaled data → Drop the cluster with negative scores → Fit `DecisionTreeClassifier`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Scaling must occur *before* `KMeans`, not after, and K-Means does not use `train_test_split` or blindly pick the lowest inertia.
- **Option B (Correct):** This matches the exact 6-step workflow in the notes: define goal → scale variables → run K-Means across `K` for elbow → check Silhouette score → profile clusters → choose meaningful `K`.
- **Option C (Incorrect):** Numeric columns are scaled rather than one-hot encoded, and R² is a supervised regression metric.
- **Option D (Incorrect):** Running Silhouette on unscaled features distorts distances, and dropping points is not part of standard K-Means selection.

</details>

---

### 27. Question

Which statements accurately describe the interpretation of the Silhouette score across its valid range?

Select every valid Silhouette score interpretation.

- [ ] **A.** A Silhouette score near `+1` indicates dense, well-separated clusters where intra-cluster distance `a` is much smaller than nearest-cluster distance `b`.
- [ ] **B.** A Silhouette score near `0` indicates overlapping clusters where points sit roughly equidistant between their own cluster and a neighboring cluster (`a ≈ b`).
- [ ] **C.** A Silhouette score near `-1` indicates poorly separated or misassigned clusters where `a > b`.
- [ ] **D.** A Silhouette score of `+2.0` is achieved whenever `K` equals the true number of customer segments.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** When `a << b`, `(b - a) / max(a, b)` approaches `b / b = +1`.
- **Option B (Correct):** When `a ≈ b`, `b - a ≈ 0`, indicating boundary/overlapping points.
- **Option C (Correct):** When `a > b`, `(b - a) / a < 0`, approaching `-1` when `b << a`.
- **Option D (Incorrect):** By definition `(b - a) / max(a, b)` can never exceed `+1.0`.

</details>

---

### 28. Question

An analyst is reviewing classification metrics (`accuracy`, `precision`, `recall`, `f1`) alongside a confusion matrix containing `TP`, `TN`, `FP`, and `FN`.

Select every correct statement regarding these metrics in the churn modeling workflow.

- [ ] **A.** All four classification metrics (`accuracy`, `precision`, `recall`, `f1`) are computed directly from the four confusion matrix counts `TP`, `TN`, `FP`, and `FN`.
- [ ] **B.** `Precision` measures the fraction of predicted churners that actually churned: `TP / (TP + FP)`.
- [ ] **C.** `Recall` measures the fraction of actual churners that the model successfully caught: `TP / (TP + FN)`.
- [ ] **D.** `F1-score` is the arithmetic average `(Precision + Recall) / 2` regardless of class imbalance.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** As explained in the notes, every score in this classification family is a formula over `TP`, `TN`, `FP`, and `FN`.
- **Option B (Correct):** Precision answers "of those flagged as positive, how many are true positives?" (`TP / (TP + FP)`).
- **Option C (Correct):** Recall answers "of all actual positives, how many did we catch?" (`TP / (TP + FN)`).
- **Option D (Incorrect):** F1-score is the *harmonic* mean `2 × (Precision × Recall) / (Precision + Recall)`, not the simple arithmetic mean.

</details>

---

### 29. Question

Why does the lesson recommend using `stratify=y_churn` inside `train_test_split(X_churn, y_churn, test_size=0.25, random_state=42, stratify=y_churn)`?

- [ ] **A.** It scales numeric features to mean `0` and standard deviation `1` inside each split.
- [ ] **B.** It preserves the same proportion of churned vs. non-churned observations in both `y_train` and `y_test` as in the full dataset.
- [ ] **C.** It balances the dataset by duplicating minority-class churn rows until the split is 50/50.
- [ ] **D.** It guarantees that `X_train` and `X_test` have identical customer IDs.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Scaling is handled by `StandardScaler`, not `train_test_split`.
- **Option B (Correct):** Stratified splitting keeps the target class ratio consistent across train and test sets, which is especially critical when churn is imbalanced (~16% in the Pre-Read).
- **Option C (Incorrect):** `stratify` preserves existing class proportions without oversampling or duplicating rows.
- **Option D (Incorrect):** Train and test sets must contain disjoint rows, and `customer_id` is dropped before splitting.

</details>

---

### 30. Question

Consider a `Pipeline` built with `pre_plain = ColumnTransformer([("cat", OneHotEncoder(drop="if_binary"), cat_cols)], remainder="passthrough")`.

What happens to columns not listed in `cat_cols` when `pre_plain.fit_transform(X_train)` executes?

- [ ] **A.** They are dropped from the output matrix because `ColumnTransformer` defaults to `remainder="drop"`.
- [ ] **B.** They are kept unchanged (unscaled) in the transformed matrix and prefixed with `remainder__` in `get_feature_names_out()`.
- [ ] **C.** They are automatically standardized using `StandardScaler`.
- [ ] **D.** They are converted into cluster labels by `KMeans`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Default is `"drop"`, but here `remainder="passthrough"` explicitly overrides that behavior.
- **Option B (Correct):** `remainder="passthrough"` leaves unlisted numeric columns unscaled and appends them with the `remainder__` prefix in `get_feature_names_out()`.
- **Option C (Incorrect):** Passing through means no transformation or scaling is applied.
- **Option D (Incorrect):** `ColumnTransformer` performs preprocessing only, not clustering.

</details>

---

### 31. Question

A student compares `StandardScaler` against `MinMaxScaler` while preparing `customer_segments.csv` for K-Means.

Which statements correctly distinguish `StandardScaler` from `MinMaxScaler` based on the session materials?

- [ ] **A.** `StandardScaler` centers each column at mean `0` with unit variance (standard deviation `1`), producing both positive and negative values.
- [ ] **B.** `MinMaxScaler` squeezes all feature values into the bounded `[0, 1]` interval.
- [ ] **C.** `StandardScaler` guarantees that all transformed values lie strictly between `-1` and `+1`.
- [ ] **D.** `StandardScaler` relates to the standard normal distribution (the bell curve).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** As seen in `X_scaler` (`-1.34`, `1.83`, `2.59`), z-scores are centered at `0` with both signs.
- **Option B (Correct):** Min-max scaling maps `[min, max]` to `[0, 1]`.
- **Option C (Incorrect):** Z-scores are unbounded and frequently exceed `±1` (for example, `2.79` in the Pre-Read output and `2.59` in the notebook).
- **Option D (Correct):** The notes explicitly connect standard scaling to the standard normal distribution.

</details>

---

### 32. Question

When practicing supervised ML workflows on Kaggle as suggested in the lesson notes, which resources and habits are recommended?

Select every accurate item.

- [ ] **A.** Downloading datasets as CSV files (or importing them directly inside a Kaggle hosted notebook) and implementing models in Colab, VS Code, or Jupyter.
- [ ] **B.** Using Kaggle's Learn/practice exercises (such as gradient-descent linear regression, NumPy, and Pandas) and reading discussion forums to discover stronger approaches.
- [ ] **C.** Replacing `model.fit(X_train, y_train)` with `model.fit(X_test, y_test)` whenever Kaggle notebooks run slowly.
- [ ] **D.** Building a template loop over `[LinearRegression(), Ridge(), Lasso(), ElasticNet(), SGDRegressor()]` to compare scores side by side.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Notes1 outlines downloading CSVs or loading datasets directly in Kaggle hosted runtimes.
- **Option B (Correct):** Notes1 highlights Kaggle Learn exercises and discussion forums for better solutions.
- **Option C (Incorrect):** Training on `X_test, y_test` is data leakage and defeats test evaluation.
- **Option D (Correct):** Notes1 explicitly demonstrates looping over those five regressors using `.fit()` and `.score()`.

</details>

---

### 33. Question

What role does `customer_id` play when preparing both `customer_segments.csv` (for K-Means) and `customer_churn.csv` (for churn classification)?

- [ ] **A.** It must be scaled with `StandardScaler` so high ID numbers (`9028`) dominate Euclidean distance.
- [ ] **B.** It carries no predictive or behavioral meaning for grouping or churn prediction and must be excluded/dropped from `X`.
- [ ] **C.** It should be one-hot encoded with `OneHotEncoder(drop="if_binary")` so each customer gets a unique column.
- [ ] **D.** It serves as the target variable `y` in K-Means clustering.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** ID numbers are arbitrary identifiers; including them introduces meaningless noise into distance calculations.
- **Option B (Correct):** Both `customer_segments.csv` and `customer_churn.csv` exclude `customer_id` when constructing `X` and `X_churn`.
- **Option C (Incorrect):** One-hot encoding unique customer IDs creates `n` sparse identifier columns that cause severe overfitting/memorization.
- **Option D (Incorrect):** K-Means has no target variable `y`.

</details>

---

### 34. Question

Why is it important to convert a Random Forest's `feature_importances_` output into a plain-language business statement rather than stopping at raw decimals?

- [ ] **A.** Raw decimals cannot be printed in Python unless multiplied by `100` inside `StandardScaler`.
- [ ] **B.** Stakeholders need actionable insight—for example, knowing that `support_tickets` is the top churn driver suggests improving support resolution to retain frustrated customers.
- [ ] **C.** Random Forest `feature_importances_` returns negative numbers that must be converted to positive text strings.
- [ ] **D.** Stakeholders only accept models whose top feature importance exceeds `0.95`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Raw floats print normally via `print()` or `pd.DataFrame`.
- **Option B (Correct):** Model explainability bridges technical metrics and business action using the template: `"[Model] predicts [target] mainly based on [top feature]. In practice, this means [consequence] -- so [recommended action]."`
- **Option C (Incorrect):** Feature importances are non-negative proportions summing to `1.0`.
- **Option D (Incorrect):** Even a top feature importance of `0.226` (22.6%) is completely valid when influence is distributed across multiple features.

</details>

---

### 35. Question

In K-Means clustering, what does each cluster centroid represent geometrically and numerically?

- [ ] **A.** The single median observation in the raw unscaled CSV file.
- [ ] **B.** A point in the `m`-dimensional feature space whose coordinates equal the mean of each feature across all observations currently assigned to that cluster.
- [ ] **C.** The point in the cluster with the largest Euclidean distance from all other clusters.
- [ ] **D.** A fixed intercept `c` shared across all `K` clusters.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Centroids are computed as coordinate-wise *means* (not medians) and generally do not coincide with any actual data point.
- **Option B (Correct):** Each centroid has `m` coordinates (one per dimension), recalculated each iteration as the mean vector of the points assigned to that cluster.
- **Option C (Incorrect):** A centroid is the geometric center (mean) of its cluster, not an outer boundary point.
- **Option D (Incorrect):** Each of the `K` clusters has its own distinct centroid vector.

</details>

---

### 36. Question

An e-commerce company runs K-Means (`n_clusters=3`, `StandardScaler`) on 36 customers and prints the following cluster averages:

```rust
         annual_spend_k  purchase_frequency_per_month  avg_basket_value  loyalty_years
cluster                                                                               
0                 26.40                          4.68           1375.92           2.92
1                 49.94                          1.80           3898.18           5.42
2                 15.18                          9.85            541.33           1.58
```

Which business campaign strategy best aligns with these three discovered profiles?

- [ ] **A.** Cluster 1 represents high-spend, rare-visit, luxury-basket loyalists suited for VIP/high-ticket perks; Cluster 2 represents frequent, low-basket, newer shoppers suited for bundle/upsell offers; Cluster 0 is a mid-tier bridge group.
- [ ] **B.** Cluster 2 represents the highest annual spenders (`49.94k`) and should receive luxury VIP retention offers.
- [ ] **C.** Because `loyalty_years` separates less dramatically than `avg_basket_value`, all three clusters must be merged into `K = 1`.
- [ ] **D.** Cluster 0 and Cluster 1 are statistically indistinguishable because both have `annual_spend_k > 20`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Cluster 1 spends nearly ₹50k/year across ~1.8 purchases/month with ₹3,898 baskets and 5.42 loyalty years; Cluster 2 shops nearly 10 times/month with ₹541 baskets and ₹15.18k annual spend; Cluster 0 sits cleanly in between.
- **Option B (Incorrect):** `49.94k` belongs to Cluster 1, whereas Cluster 2 has the lowest annual spend (`15.18k`) and highest frequency (`9.85`).
- **Option C (Incorrect):** As noted in the lesson, strong separation across `annual_spend_k`, `purchase_frequency_per_month`, and `avg_basket_value` makes `K = 3` clearly actionable even if `loyalty_years` overlaps somewhat more.
- **Option D (Incorrect):** ₹26.40k vs. ₹49.94k annual spend and ₹1,376 vs. ₹3,898 basket value are nearly 2x–3x apart.

</details>

---

### 37. Question

Look at the K-Means evaluation metrics observed on the synthetic customer dataset in the Pre-Read:

```rust
K=2: WCSS=50.7, silhouette=0.564
K=3: WCSS=33.4, silhouette=0.447
K=4: WCSS=25.7, silhouette=0.456
K=5: WCSS=21.7, silhouette=0.430
```

At `K = 2`, profiling merges the ₹38.4k/year group and the ₹29.8k/year group into a single ₹34.6k/year cluster. At `K = 3`, all three segments (₹38.4k, ₹29.8k, ₹15.8k) remain distinct.

What should the analytics team decide, and why?

- [ ] **A.** Choose `K = 2` unconditionally because `0.564` is the global maximum Silhouette score.
- [ ] **B.** Choose `K = 5` because WCSS is lowest at `21.7`.
- [ ] **C.** Choose `K = 3` because WCSS shows its sharpest drop from `K = 2` to `K = 3` (50.7 → 33.4) and cluster profiling confirms three meaningfully distinct, actionable customer segments.
- [ ] **D.** Choose `K = 4` because Silhouette rebounds slightly from `0.447` to `0.456`, proving `K = 3` was mathematically invalid.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Choosing `K = 2` hides a meaningful ₹8.6k annual spend distinction between mid-tier and premium shoppers just to chase a higher Silhouette number.
- **Option B (Incorrect):** WCSS always declines with higher `K`; `K = 5` lies in the flattened tail after the elbow.
- **Option C (Correct):** The steep drop `50.7 → 33.4` marks the elbow at `K = 3`, and business profiling confirms that all three clusters are actionable; paying a modest Silhouette trade-off (`0.564 → 0.447`) is worthwhile.
- **Option D (Incorrect):** A minor `0.009` Silhouette fluctuation does not invalidate `K = 3` when `K = 3` satisfies both the elbow criterion and business separation.

</details>

---

### 38. Question

Suppose an analyst tests `K = 4` on a customer dataset where `K = 3` already produced clear Low, Medium, and High value segments, and finds that the 4th cluster merely splits the Medium segment in half with nearly identical purchase behaviors.

What is the recommended action?

- [ ] **A.** Keep `K = 4` anyway because more segments always increase marketing ROI.
- [ ] **B.** Stick with `K = 3`, because adding a cluster that splits an existing group without delivering distinct, actionable behavior adds complexity without business value.
- [ ] **C.** Remove `StandardScaler` so `K = 4` separates along `annual_spend` alone.
- [ ] **D.** Switch to a Convolutional Neural Network to force 4 equal clusters.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Over-splitting creates redundant clusters that marketing teams cannot treat differently.
- **Option B (Correct):** As stated in `Notes2.md`, if trying `K = 4` just splits one cluster in two without adding meaningful insight, `K = 3` remains the better choice.
- **Option C (Incorrect):** Removing scaling biases clustering toward raw large-magnitude units rather than solving over-segmentation.
- **Option D (Incorrect):** CNN is deep learning, not a tabular clustering method.

</details>

---

### 39. Question

A healthcare researcher fits a scaled Logistic Regression model predicting heart disease risk and obtains:

```rust
z = b₀ + 2.0 × BMI + 0.5 × Age - 0.5 × HDL
risk = 1 / (1 + e⁻ᶻ)
```

Select every valid business/clinical interpretation of this fitted model.

- [ ] **A.** `BMI` is the most influential predictor among the three (assuming standardized inputs) because `|2.0|` is the largest coefficient magnitude.
- [ ] **B.** Higher `Age` increases predicted risk (positive coefficient `+0.5`), while higher `HDL` lowers predicted risk (negative coefficient `-0.5`).
- [ ] **C.** `BMI` and `HDL` are *actionable* levers (e.g., diet and exercise), whereas `Age` is informative but cannot be altered by lifestyle intervention.
- [ ] **D.** Raising `HDL` by 1 standardized unit increases `z` by `+0.5`, thereby raising predicted heart disease risk.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** On comparable scales, larger absolute coefficient `|2.0|` indicates stronger impact on `z` and risk.
- **Option B (Correct):** Positive `+0.5` increases `z` (and sigmoid risk), while negative `-0.5` decreases `z` (HDL is "good cholesterol").
- **Option C (Correct):** Explainability aims for *actionable* insights: clinicians can advise lowering BMI and raising HDL even though age cannot be changed.
- **Option D (Incorrect):** Because `HDL` has coefficient `-0.5`, raising `HDL` by 1 unit *decreases* `z` by `0.5` and lowers risk.

</details>

---

### 40. Question

On the churn dataset, Logistic Regression and Random Forest tie with an identical test F1 score of `0.889` (`Accuracy = 0.889`, `Precision = 0.80`, `Recall = 1.00`). Stakeholders from the customer retention team ask which model should be deployed so they can justify retention discounts to leadership.

Based on the session's model selection criteria, which model wins the tie and why?

- [ ] **A.** Random Forest wins because `200` trees are always safer in production than a single linear equation.
- [ ] **B.** Logistic Regression wins the tie because it offers higher direct explainability—every feature has an exact signed coefficient showing direction and magnitude of churn risk.
- [ ] **C.** Decision Tree wins because its lower F1 score (`0.750`) indicates less overfitting on the test set.
- [ ] **D.** Neither model can be deployed unless `OneHotEncoder` is replaced with `StandardScaler` on `contract_type`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** When predictive metrics tie, added ensemble complexity reduces transparency without improving test performance.
- **Option B (Correct):** Both `Notes2.md` and `video_summary.md` explicitly highlight that when Logistic Regression and Random Forest tie on F1/accuracy, Logistic Regression wins on explainability.
- **Option C (Incorrect):** Lower test F1 (`0.750` vs `0.889`) indicates worse test performance, not less overfitting.
- **Option D (Incorrect):** String categories like `contract_type` require `OneHotEncoder`, not `StandardScaler`.

</details>

---

### 41. Question

A telecom retention team faces a different scenario (Pre-Read Section D):

```rust
                 model  accuracy  precision  recall     f1
0  Logistic Regression     0.847      0.529   0.375  0.439
1        Decision Tree     0.800      0.364   0.333  0.348
2        Random Forest     0.853      0.625   0.208  0.312
```

Suppose missing a true churner costs the company ₹10,000 in lost lifetime value, while sending a retention coupon to a non-churner (false positive) costs only ₹200.

Which classifier is best aligned with this business cost structure?

- [ ] **A.** Random Forest, because its `0.853` accuracy and `0.625` precision are the highest in the table.
- [ ] **B.** Logistic Regression, because its `0.375` recall (and highest F1 of `0.439`) catches nearly twice as many true churners as Random Forest (`0.208` recall) when missing a churner is 50× costlier than a false alarm.
- [ ] **C.** Decision Tree, because `0.364` precision is closest to the dataset's 16% churn rate.
- [ ] **D.** A constant `"no churn"` predictor, because it minimizes false positives to zero.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Random Forest misses nearly 80% of actual churners (`recall = 0.208`), which is very costly when false negatives cost ₹10,000 each.
- **Option B (Correct):** When missing a true positive (False Negative) is far costlier than a False Positive, maximizing Recall (and F1 balance) takes priority over Precision or Accuracy.
- **Option C (Incorrect):** Decision Tree scores worse than Logistic Regression on every single metric (`accuracy`, `precision`, `recall`, and `f1`).
- **Option D (Incorrect):** Predicting all `"no churn"` yields `recall = 0.0`, missing 100% of churners.

</details>

---

### 42. Question

A junior analyst tries to deploy `KMeans` on a retail dataset containing `annual_spend`, `visit_frequency`, and `region` (`"North"`, `"South"`, `"West"`). First, they map `region` to `0, 1, 2` and run `StandardScaler().fit_transform(...)`.

Select every flaw or consequence introduced by this approach.

- [ ] **A.** `StandardScaler` forces artificial ordinal spacing onto `region`, treating `"West"` (`2`) as twice as far from `"North"` (`0`) as `"South"` (`1`) is.
- [ ] **B.** Swapping the integer labels (`"West"=0, "North"=1, "South"=2`) would alter Euclidean distances and potentially change the resulting K-Means clusters.
- [ ] **C.** The proper fix is to one-hot encode `region` prior to clustering instead of ordinal integer coding.
- [ ] **D.** `StandardScaler` automatically detects `0, 1, 2` integers and reverts them to one-hot dummy columns inside `KMeans`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Nominal categories have no natural numerical order; scaling `0, 1, 2` creates artificial distance geometry.
- **Option B (Correct):** Because distances depend on the numeric differences between codes, arbitrary relabeling changes cluster distances.
- **Option C (Correct):** `OneHotEncoder` converts nominal categories into equidistant orthogonal indicator columns before clustering.
- **Option D (Incorrect):** `StandardScaler` treats all numeric columns identically as continuous numbers.

</details>

---

### 43. Question

An analyst trains a churn pipeline but mistakenly runs `X_scaled = StandardScaler().fit_transform(X_num)` on the **entire** dataset *before* calling `train_test_split(...)`.

Why is that a methodological bug in supervised modeling, and how does `Pipeline` prevent it?

- [ ] **A.** Fitting `StandardScaler` on the full dataset leaks `X_test`'s mean and standard deviation into the training preprocessing; putting `StandardScaler` inside a `Pipeline` and calling `pipe.fit(X_train, y_train)` ensures statistics are learned solely from `X_train`.
- [ ] **B.** Calling `StandardScaler` before `train_test_split` causes `Stratified` splitting to fail with a `TypeError`.
- [ ] **C.** In `KMeans` clustering, you must also keep a separate unseen test split before fitting `StandardScaler`, so both tasks work identically.
- [ ] **D.** `Pipeline` fits `StandardScaler` on `y_train` instead of `X_train` to avoid leakage.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Data leakage occurs when test-set information influences training transformations; `pipe.fit(X_train, y_train)` restricts `ColumnTransformer` fitting strictly to `X_train`.
- **Option B (Incorrect):** `train_test_split(..., stratify=y)` does not throw a `TypeError` on scaled arrays; the issue is silent statistical leakage.
- **Option C (Incorrect):** Standard K-Means clustering has no target labels and fits on the full dataset without a train/test split.
- **Option D (Incorrect):** `StandardScaler` transforms feature matrix `X_train`, never target `y_train`.

</details>

---

### 44. Question

Look at the scaled Logistic Regression churn coefficients from `Pre-Read.md`:

```rust
                          feature  coefficient
cat__contract_type_month-to-month        1.503
      cat__contract_type_two-year       -1.307
               num__tenure_months       -1.194
         cat__used_mobile_app_yes       -1.154
              num__support_tickets        0.914
       cat__contract_type_one-year       -0.193
                num__monthly_spend        0.165
                          num__age       -0.123
```

Which statements accurately interpret this table for business stakeholders?

- [ ] **A.** Being on a `month-to-month` contract is the strongest positive churn driver (`+1.503`), whereas a `two-year` contract strongly reduces churn (`-1.307`).
- [ ] **B.** Encouraging customers to adopt the mobile app (`-1.154`) and reducing unresolved `support_tickets` (`+0.914`) are actionable retention levers.
- [ ] **C.** `num__age` has the smallest magnitude (`|-0.123|`), indicating the weakest standardized effect among all listed features.
- [ ] **D.** Because `num__tenure_months` has a negative coefficient (`-1.194`), longer-tenured customers are *more* likely to churn.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `1.503` is the largest positive coefficient (raises churn log-odds most), and `-1.307` is the largest negative coefficient (reduces churn log-odds most).
- **Option B (Correct):** Mobile app usage lowers churn risk (`-1.154`) and more support tickets raise churn risk (`+0.914`), giving clear operational targets.
- **Option C (Correct):** `|-0.123| = 0.123` is smaller than every other coefficient magnitude in the table.
- **Option D (Incorrect):** A negative coefficient (`-1.194`) means higher `tenure_months` *decreases* churn risk.

</details>

---

### 45. Question

In `24.2 - Clustering (Part 2).ipynb`, `RandomForestClassifier` produced the following `feature_importances_` rankings on `customer_churn.csv`:

```rust
remainder__support_tickets: 0.2260
remainder__tenure_months: 0.1882
cat__contract_type_Monthly: 0.1836
remainder__monthly_spend: 0.1467
cat__used_mobile_app_Yes: 0.1329
remainder__age: 0.1226
```

Using the explainability template from the notebook, which summary statement is both accurate and grounded in these numbers?

- [ ] **A.** Random Forest predicts churn mainly based on `support_tickets` (`22.6%`), followed by `tenure_months` (`18.8%`) and `Monthly` contract status (`18.4%`); in practice, resolving customer support issues early can help reduce churn.
- [ ] **B.** Random Forest proves that `support_tickets` has a coefficient of `+0.2260` in `z = b0 + 0.2260 × support_tickets`, so each ticket increases churn probability by `22.6%`.
- [ ] **C.** `age` (`0.1226`) is completely excluded from every tree in the Random Forest because it ranks last.
- [ ] **D.** `remainder__support_tickets` carries the prefix `remainder__` because it was standardized using `StandardScaler`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** This accurately applies the notebook's plain-language template (`[Model] predicts [target] mainly based on [top feature]. In practice, this means... -- so [recommended action].`) without misinterpreting importance as a linear slope.
- **Option B (Incorrect):** `feature_importances_` measures relative reduction in node impurity across trees, not a linear log-odds slope or probability delta.
- **Option C (Incorrect):** A non-zero importance of `0.1226` (12.26%) proves `age` actively participated in splits across the forest.
- **Option D (Incorrect):** `remainder__` comes from `pre_plain` passing numeric columns through unscaled via `remainder="passthrough"`.

</details>

---

### 46. Question

An analyst trains `KMeans(n_clusters=3, random_state=42, n_init=10)` on `X_scaled` and forgets to include `n_init=10`, instead setting `n_init=1` with `init="random"`.

What risk increases when `n_init=1` and `init="random"` are used?

- [ ] **A.** K-Means runs only once from a single random centroid draw, making it much more likely to settle in a poor local minimum with higher WCSS and unstable cluster boundaries.
- [ ] **B.** K-Means runs `300` random restarts and takes 300× longer to execute.
- [ ] **C.** `KMeans` switches from Euclidean distance to Silhouette score optimization.
- [ ] **D.** `KMeans` ignores `n_clusters=3` and automatically chooses `K` using the elbow method.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `n_init` controls how many independent centroid initializations are evaluated before keeping the best (lowest inertia) result, and `init="k-means++"` picks smarter starting centroids than pure random sampling.
- **Option B (Incorrect):** `300` is the default `max_iter` (iterations per run), not the number of restarts when `n_init=1`.
- **Option C (Incorrect):** `KMeans` always optimizes within-cluster sum of squared Euclidean distances (inertia).
- **Option D (Incorrect):** `KMeans` never picks `n_clusters` automatically.

</details>

---

### 47. Question

Suppose you plot `annual_spend_k` (x-axis) vs. `avg_basket_value` (y-axis) colored by `cluster` (`0`, `1`, `2`) after fitting `KMeans` on all 4 scaled columns (`annual_spend_k`, `purchase_frequency_per_month`, `avg_basket_value`, `loyalty_years`). One point near the boundary appears slightly close to another cluster in the 2D scatter plot.

Why might two points that look close in a 2D scatter plot belong to different K-Means clusters?

- [ ] **A.** `KMeans` was fitted on all 4 standardized dimensions, so the clusters also separate along `purchase_frequency_per_month` and `loyalty_years`, which are invisible in that 2D projection.
- [ ] **B.** `seaborn.scatterplot` randomly reassigns `hue="cluster"` colors when `y` is larger than `x`.
- [ ] **C.** K-Means ignores the first two columns of `X_scaler` whenever `n_clusters=3`.
- [ ] **D.** `StandardScaler` reverses cluster labels every time `plt.show()` runs.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** A 2D scatter plot projects 4D cluster space onto two axes; two observations near each other on spend and basket value may be far apart on monthly purchase frequency or loyalty years.
- **Option B (Incorrect):** `sns.scatterplot` faithfully colors points by the exact `cluster` column.
- **Option C (Incorrect):** `KMeans` uses all columns present in `X_scaler`.
- **Option D (Incorrect):** Plotting does not alter fitted cluster labels.

</details>

---

### 48. Question

A student builds the comparison dictionary below for churn classification:

```python
models = {
    "Logistic Regression": Pipeline([("pre", pre_plain), ("model", LogisticRegression(max_iter=1000))]),
    "Decision Tree": Pipeline([("pre", pre_scaled), ("model", DecisionTreeClassifier(random_state=42))]),
}
```

What is suboptimal about this configuration compared to the course design?

- [ ] **A.** `Logistic Regression` is paired with `pre_plain` (unscaled numeric columns), which hurts derivative-based optimization and prevents comparing coefficient magnitudes on a common scale, while `Decision Tree` gets unnecessary scaling via `pre_scaled` (making tree split thresholds harder to read in raw units).
- [ ] **B.** `Decision Tree` cannot execute when `pre_scaled` is used, raising a `NotFittedError`.
- [ ] **C.** `Logistic Regression` does not support `Pipeline` objects in Scikit-Learn.
- [ ] **D.** `max_iter=1000` is invalid for `LogisticRegression` whenever `pre_plain` is used.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** The entire reason for maintaining `pre_scaled` and `pre_plain` is to scale numeric inputs for scale-sensitive `LogisticRegression` while keeping raw interpretable units (`tenure_months <= 28.50`) for scale-invariant tree models.
- **Option B (Incorrect):** Decision Trees run without error on scaled arrays, though scaling offers no predictive benefit and obscures raw thresholds.
- **Option C (Incorrect):** `LogisticRegression` works seamlessly inside `Pipeline`.
- **Option D (Incorrect):** `max_iter=1000` is always a valid parameter regardless of preprocessor.

</details>

---

### 49. Question

An analyst is exploring `customer_segments.csv` (36 observations) and gets the following Silhouette scores from `K=2` through `K=7`:

```rust
K=2: 0.608
K=3: 0.539
K=4: 0.456
K=5: 0.352
K=6: 0.287
K=7: 0.317
```

Which statements about this Silhouette curve are valid?

- [ ] **A.** Moving from `K = 2` to `K = 6` monotonically lowers average cluster separation/cohesion before a slight uptick at `K = 7` (`0.317`).
- [ ] **B.** `K = 3` still maintains a strong positive Silhouette score (`0.539`), indicating well-formed, mostly non-overlapping clusters.
- [ ] **C.** Because `K = 6` has the lowest Silhouette score (`0.287`), `K = 6` must be the optimal elbow point.
- [ ] **D.** The uptick from `0.287` (`K=6`) to `0.317` (`K=7`) proves `K=7` is better separated than `K=2` (`0.608`).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** Reading the values directly confirms a steady decline from `0.608` down to `0.287` at `K=6`, followed by `0.317` at `K=7`.
- **Option B (Correct):** A score of `0.539` is well above `0` and solidly positive, supporting the 3-cluster split alongside the elbow drop (`40.94 → 20.81`).
- **Option C (Incorrect):** Lower Silhouette scores indicate *worse* separation, and the elbow method uses WCSS/inertia rather than Silhouette score.
- **Option D (Incorrect):** `0.317` is still far below `0.608` (`K=2`) and `0.539` (`K=3`).

</details>

---

### 50. Question

Consider a customer churn dataset with a new numeric feature `data_usage_gb` added to `X_churn`.

If you follow the exact preprocessing design in `Pre-Read.md`, how should `data_usage_gb` be integrated?

- [ ] **A.** Add `"data_usage_gb"` to `num_cols` so `pre_scaled` scales it via `StandardScaler` for Logistic Regression, while `pre_plain` (`remainder="passthrough"`) automatically passes it through unscaled for Decision Tree and Random Forest.
- [ ] **B.** Add `"data_usage_gb"` to `cat_cols` so `OneHotEncoder(drop="if_binary")` creates a dummy column for every distinct float value.
- [ ] **C.** Put `"data_usage_gb"` inside `y_churn` alongside `"churned"` so `train_test_split` stratifies on both.
- [ ] **D.** Pass `"data_usage_gb"` to `KMeans` before running `LogisticRegression`, because supervised pipelines require cluster IDs first.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Continuous numeric features belong in `num_cols` for `pre_scaled` (needed by Logistic Regression) and pass cleanly through `pre_plain` via `remainder="passthrough"` for trees.
- **Option B (Incorrect):** One-hot encoding continuous floats creates huge sparse feature explosions.
- **Option C (Incorrect):** `data_usage_gb` is an input feature, not part of the target `y_churn`.
- **Option D (Incorrect):** Supervised churn classifiers do not require `KMeans` preprocessing.

</details>

---
### 51. Question

A data scientist inspects an individual customer sitting near the corner of Cluster 0 and discovers its average distance to other points in Cluster 0 is `a = 4.0`, while its average distance to points in Cluster 1 is `b = 3.5`.

What does this scenario indicate about the clustering geometry for this customer?

- [ ] **A.** The customer is solidly centered inside Cluster 0 and far from Cluster 1.
- [ ] **B.** The customer's Silhouette score is negative (`-0.125`), indicating it lies closer on average to Cluster 1 than to its own assigned cluster (a boundary/corner point).
- [ ] **C.** The entire clustering model is invalid and must have `K = 1`.
- [ ] **D.** `KMeans` ignored Euclidean distance for this customer because `a > b`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Being centered inside its own cluster would yield `a << b` and a Silhouette score near `+1`.
- **Option B (Correct):** As worked out in `Notes2.md`, `s = (3.5 - 4.0) / 4.0 = -0.125`; a negative Silhouette score signals a boundary/corner observation sitting closer to a neighboring cluster than to members of its own cluster.
- **Option C (Incorrect):** A single boundary point having a negative score does not invalidate the whole clustering; overall quality is judged by the mean Silhouette score across all points.
- **Option D (Incorrect):** K-Means assigns points to the nearest *centroid*, which can occasionally result in a corner point having slightly smaller average pairwise distance to points in an adjacent cluster.

</details>

---

### 52. Question

Suppose you run `KMeans` on `customer_segments.csv` using `annual_spend_k` (range `10.1` to `56.8`) and `avg_basket_value` (range `541` to `3,966`) **without** running `StandardScaler` first.

What practical distortion occurs in the resulting clusters?

- [ ] **A.** `avg_basket_value` (spanning thousands) dominates the Euclidean distance calculation while `annual_spend_k` and `loyalty_years` (single digits) barely affect cluster assignments.
- [ ] **B.** `KMeans` automatically normalizes all columns to `[0, 1]` internally before computing distances.
- [ ] **C.** `loyalty_years` dominates because smaller numbers produce larger squared differences.
- [ ] **D.** `KMeans` raises a `ScaleMismatchError` whenever column ranges differ by more than `10×`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** A 500-unit difference in `avg_basket_value` adds `500² = 250,000` to squared distance, whereas a 5-year difference in `loyalty_years` adds only `5² = 25`, completely drowning out loyalty and frequency.
- **Option B (Incorrect):** `KMeans` uses raw input feature magnitudes directly without internal scaling.
- **Option C (Incorrect):** Smaller ranges contribute smaller squared differences, not larger ones.
- **Option D (Incorrect):** No such error exists; Scikit-Learn silently computes unscaled Euclidean distances.

</details>

---

### 53. Question

An analyst trains five supervised regression models in one loop as shown in `Notes1.md`:

```python
from sklearn.linear_model import LinearRegression, Ridge, Lasso, ElasticNet, SGDRegressor

models = [LinearRegression(), Ridge(), Lasso(), ElasticNet(), SGDRegressor()]
for m in models:
    m.fit(X_train, y_train)
    print(type(m).__name__, m.score(X_test, y_test))
```

Which statements accurately explain why this loop works and what each model contributes?

- [ ] **A.** Every model exposes `.fit(X_train, y_train)` and `.score(X_test, y_test)`, printing its class name alongside its test R² score.
- [ ] **B.** `Ridge`, `Lasso`, and `ElasticNet` extend the linear equation `y = mx + c` by adding a regularization penalty term to control overfitting and underfitting.
- [ ] **C.** Replacing `LinearRegression()` with `KMeans()` inside this exact loop works seamlessly because `KMeans.score(X_test, y_test)` returns test R².
- [ ] **D.** Using a loop lets you benchmark multiple penalized and unpenalized linear models cleanly side by side before selecting the best performer.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Scikit-Learn's consistent estimator API allows `type(m).__name__`, `.fit()`, and `.score()` across all five regressors.
- **Option B (Correct):** As covered in `Notes1.md`, Lasso, Ridge, and Elastic Net add penalty terms (such as L1/L2 controlled by `alpha`) to control overfitting/underfitting.
- **Option C (Incorrect):** `KMeans` is unsupervised clustering; its `.score()` returns negative inertia, not supervised R².
- **Option D (Correct):** Looping avoids duplicated boilerplate and facilitates fair comparison on the same `X_test, y_test`.

</details>

---

### 54. Question

A healthcare analytics team builds a single Decision Tree to predict heart disease risk: root split `BMI < 25` vs `BMI >= 25`, followed by splits on `Age` (`30`, `40`) and `LDL`, leading to `Low`, `Moderate`, or `High` risk leaves.

Why might a hospital compliance officer prefer this Decision Tree over a 200-tree Random Forest when both have similar accuracy?

- [ ] **A.** Every patient's prediction can be traced along a single explicit rule path (for example, `BMI >= 25` and `Age > 40` and high `LDL` → `High risk`), making individual decisions transparent to doctors and patients.
- [ ] **B.** Decision Trees guarantee zero False Negatives on unseen hospital patients.
- [ ] **C.** Random Forests cannot handle numeric features like `BMI` and `LDL` without converting them to strings.
- [ ] **D.** Decision Trees automatically calculate logistic regression sigmoid probabilities using `coef_`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** As noted in `Notes2.md`, Decision Trees offer direct path-level explainability, whereas combining hundreds of trees in a Random Forest sacrifices single-path readability.
- **Option B (Incorrect):** Single Decision Trees can still misclassify unseen patients and are often prone to overfitting if unconstrained.
- **Option C (Incorrect):** Random Forests handle continuous numeric features natively.
- **Option D (Incorrect):** Decision Trees have neither `coef_` nor a logistic sigmoid equation.

</details>

---

### 55. Question

A student fits `KMeans` on `customer_segments.csv` (`X_scaler`) and then prints `df["cluster"].value_counts()`, obtaining `0: 13, 2: 12, 1: 11`. Next, they change `random_state=42` to `random_state=99` and observe `1: 13, 0: 12, 2: 11`.

What happened when `random_state` changed from `42` to `99`?

- [ ] **A.** The underlying clusters completely collapsed because `99` is an invalid seed.
- [ ] **B.** The algorithm discovered the same 13/12/11 cluster sizes, but the arbitrary integer labels (`0`, `1`, `2`) were permuted because K-Means cluster IDs have no inherent ordering.
- [ ] **C.** `KMeans` switched from 3 clusters to 2 clusters automatically.
- [ ] **D.** `StandardScaler` changed `X_scaler` values based on `random_state`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Any non-negative integer seed is valid.
- **Option B (Correct):** Cluster IDs (`0`, `1`, `2`) are arbitrary group identifiers; different initializations often label the exact same groups with permuted integers (`0 ↔ 1 ↔ 2`).
- **Option C (Incorrect):** `n_clusters=3` always produces 3 clusters (unless clusters become empty in degenerate cases, which didn't happen here).
- **Option D (Incorrect):** `StandardScaler` is deterministic and has no `random_state` parameter.

</details>

---

### 56. Question

In a supervised tuning experiment from Cell 29 of the notebook, an analyst inspects `DecisionTreeClassifier` train and test accuracies across `max_depth` values `1` through `7`:

```rust
1: (0.62, 0.60)
2: (0.74, 0.71)
3: (0.86, 0.83)
4: (0.93, 0.90)
5: (0.97, 0.90)
6: (0.99, 0.89)
7: (1.00, 0.88)
```

Which statements accurately diagnose this tuning curve?

- [ ] **A.** Depths `1` and `2` underfit both training and test sets compared to depths `3` and `4`.
- [ ] **B.** Depths `6` and `7` exhibit overfitting: training accuracy climbs to `0.99–1.00` while test accuracy declines from `0.90` down to `0.88`.
- [ ] **C.** Between `max_depth=4` and `max_depth=5` (both achieving peak test accuracy `0.90`), `max_depth=4` is preferred because it is the simpler tree with a smaller train-test gap (`0.03` vs `0.07`).
- [ ] **D.** `max_depth=7` is optimal because `1.00` training accuracy proves zero generalization error.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** At depths `1–2`, both train (`0.62–0.74`) and test (`0.60–0.71`) accuracy are low, showing high bias / underfitting.
- **Option B (Correct):** Beyond depth `5`, memorizing the training data (`0.99–1.00`) degrades unseen test accuracy (`0.89–0.88`).
- **Option C (Correct):** `best_max_depth` in Cell 29 ties-breaks equal peak test accuracy (`0.90`) by picking `min(best_depths)` = `4`, which yields a tight `0.03` generalization gap.
- **Option D (Incorrect):** `1.00` training accuracy paired with dropping test accuracy (`0.88`) is classic overfitting.

</details>

---

### 57. Question

Suppose a data team builds a churn prediction pipeline using `ColumnTransformer` on `customer_churn.csv` (`age`, `monthly_spend`, `tenure_months`, `support_tickets`, `contract_type`, `used_mobile_app`). Months later, a new category `"Quarterly"` appears in `contract_type` in production data.

What happens by default if `OneHotEncoder(drop="if_binary")` (with default `handle_unknown="error"`) encounters `"Quarterly"` during `pipe.predict(X_new)`?

- [ ] **A.** It raises a `ValueError` because `"Quarterly"` was never seen during `.fit(X_train, y_train)`.
- [ ] **B.** It automatically creates a fourth dummy column on the fly and adds a new weight to `LogisticRegression.coef_`.
- [ ] **C.** It maps `"Quarterly"` to `StandardScaler` instead of `OneHotEncoder`.
- [ ] **D.** It drops the entire `contract_type` column silently without warning.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `OneHotEncoder` defaults to `handle_unknown="error"`, so unseen categories at inference time trigger a `ValueError` unless configured otherwise (e.g., `handle_unknown="ignore"` when `drop=None`).
- **Option B (Incorrect):** A fitted `ColumnTransformer` and `LogisticRegression` have fixed feature dimensions learned from `X_train`.
- **Option C (Incorrect):** `ColumnTransformer` routes strictly by the column list passed at initialization.
- **Option D (Incorrect):** Columns are never silently dropped mid-inference.

</details>

---

### 58. Question

A marketing team wants to predict **how much** existing customers will spend next year (`annual_spend_k` as a continuous target) using `purchase_frequency_per_month`, `avg_basket_value`, and `loyalty_years`. One team member insists on using `KMeans(n_clusters=3)` to predict the exact rupee spend directly.

Why is `KMeans` the wrong algorithm for this specific task?

- [ ] **A.** Predicting a continuous numeric target variable `y` (`annual_spend_k`) is a supervised **regression** problem (suited to `LinearRegression`, `Ridge`, `Lasso`, etc.), whereas K-Means is an unsupervised clustering algorithm that outputs discrete cluster IDs rather than continuous target values.
- [ ] **B.** `KMeans` can only run on datasets with categorical targets, never continuous columns.
- [ ] **C.** `KMeans` cannot accept `purchase_frequency_per_month` because it contains decimals.
- [ ] **D.** `KMeans` requires at least 10 clusters before it can predict continuous targets.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Supervised regression predicts a known continuous target `y`; clustering groups unlabeled data into segments without predicting a continuous target value.
- **Option B (Incorrect):** Clustering has *no* target variable at all (neither categorical nor continuous).
- **Option C (Incorrect):** `KMeans` operates naturally on continuous decimal floats.
- **Option D (Incorrect):** No value of `K` turns K-Means into a continuous regression estimator.

</details>

---

### 59. Question

An e-commerce company has 10 customer points and computes individual Silhouette scores: `[0.6, 0.5, 0.4, 0.3, 0.2, 0.5, 0.4, -0.3, 0.1, 0.2]`.

Which conclusions can be drawn from inspecting both the individual scores and their overall average (`0.29`)?

- [ ] **A.** Most points sit reasonably well inside their clusters, though one point (`-0.3`) sits noticeably closer to a neighboring cluster than to its own.
- [ ] **B.** The overall `silhouette_score` (`0.29`) is the arithmetic average of all 10 individual point scores.
- [ ] **C.** Because one point scored `-0.3`, the arithmetic average of the 10 scores must also be negative.
- [ ] **D.** An average score of `0.29` indicates moderate structure with noticeable boundary overlap compared to a crisp `0.60+` solution.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Nine points have positive scores (`0.1` to `0.6`) while one outlier/boundary point has `-0.3`.
- **Option B (Correct):** `(0.6+0.5+0.4+0.3+0.2+0.5+0.4-0.3+0.1+0.2) / 10 = 2.9 / 10 = 0.29`.
- **Option C (Incorrect):** One negative point reduces the mean, but nine positive points keep the overall average positive (`0.29`).
- **Option D (Correct):** `0.29` is positive (better than `0` or negative), yet markedly weaker than well-separated solutions above `0.5–0.6`.

</details>

---

### 60. Question

Compare two churn models trained with `Pipeline`:
- Model 1: `LogisticRegression(max_iter=1000)` with `pre_scaled`
- Model 2: `RandomForestClassifier(n_estimators=200, max_depth=4, random_state=42)` with `pre_plain`

Which statements accurately reflect how preprocessing and parameter inspection work across these two pipelines?

- [ ] **A.** Accessing `models["Logistic Regression"].named_steps["model"].coef_[0]` returns the learned log-odds weights aligned with `models["Logistic Regression"].named_steps["pre"].get_feature_names_out()`.
- [ ] **B.** Accessing `models["Random Forest"].named_steps["model"].feature_importances_` returns non-negative feature importances aligned with `models["Random Forest"].named_steps["pre"].get_feature_names_out()`.
- [ ] **C.** Numeric feature names from `pre_scaled` start with `num__`, whereas numeric feature names from `pre_plain` start with `remainder__`.
- [ ] **D.** `Random Forest` also exposes `.coef_[0]` so you can check whether `support_tickets` has a positive or negative linear slope.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** This is the exact pattern used in `Pre-Read.md` Section E (`named_steps["pre"].get_feature_names_out()` and `named_steps["model"].coef_[0]`).
- **Option B (Correct):** This is the exact pattern used in `24.2 - Clustering (Part 2).ipynb` Cell 26.
- **Option C (Correct):** Named transformer `("num", StandardScaler(), num_cols)` yields `num__`, while `remainder="passthrough"` yields `remainder__`.
- **Option D (Incorrect):** Tree ensembles (`RandomForestClassifier`) do not have a `.coef_` attribute.

</details>

---

### 61. Question

A learner is preparing `customer_segments.csv` for K-Means and considers whether to standardize `customer_id` (`9015, 9011, 9007, 9028, ...`) along with the 4 behavioral columns so "no column is wasted."

What is wrong with including standardized `customer_id` in `X`?

- [ ] **A.** Even after `StandardScaler`, `customer_id` has zero behavioral meaning; it merely adds an arbitrary dimension that pulls customers with nearby ID numbers together and distorts distances across the genuine behavioral features.
- [ ] **B.** `StandardScaler` refuses to compute the mean and standard deviation of 4-digit integers.
- [ ] **C.** `KMeans` treats any column named `customer_id` as `y_true` automatically.
- [ ] **D.** Including `customer_id` forces `OneHotEncoder` to ignore `annual_spend_k`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Scaling makes `customer_id` have variance `1` just like `annual_spend_k`—meaning an arbitrary signup ID gets 25% of the variance weight in 4-column/5-column Euclidean distance! It must be dropped.
- **Option B (Incorrect):** `StandardScaler` scales any integer column mathematically, which is why the analyst must consciously exclude IDs.
- **Option C (Incorrect):** `KMeans` has no column-name heuristics.
- **Option D (Incorrect):** `customer_segments.csv` doesn't even use `OneHotEncoder`.

</details>

---

### 62. Question

A business stakeholder asks: *"Can we use `KMeans` to automatically tell us whether `K = 2`, `K = 3`, or `K = 4` is right without us doing any analysis or profiling?"*

How should you respond based on the session material?

- [ ] **A.** No—`K` is a hyperparameter you choose before fitting; you combine the Elbow Method (WCSS), Silhouette Score, and business-driven cluster profiling to select the most actionable `K`.
- [ ] **B.** Yes—setting `n_clusters="auto"` makes `KMeans` run both Elbow and Silhouette internally and pick the business-optimal `K`.
- [ ] **C.** Yes—`KMeans` always picks the `K` that maximizes `inertia_` automatically.
- [ ] **D.** No—`K` is always fixed at `3` for every customer dataset in retail and banking.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `K` (`n_clusters`) is a user-chosen hyperparameter, and selecting it requires evaluating Elbow WCSS, Silhouette scores, and domain/business interpretability together.
- **Option B (Incorrect):** `n_clusters` must be an integer (default `8`), not `"auto"`.
- **Option C (Incorrect):** K-Means minimizes inertia for a given `K`, it does not choose `K` by maximizing inertia.
- **Option D (Incorrect):** `K = 3` was merely optimal for the specific customer dataset in class; there is no universal fixed `K`.

</details>

---

### 63. Question

An analyst runs `KMeans` on a dataset with 36 rows and wants to inspect `K = 36` clusters.

What happens conceptually and mathematically at `K = n = 36`?

- [ ] **A.** Every data point becomes its own singleton cluster, driving `WCSS` (`inertia_`) down to `0.0`, which is completely useless for segmentation.
- [ ] **B.** `WCSS` reaches its global maximum because 36 centroids repel each other.
- [ ] **C.** `silhouette_score` equals `+1.0` because every cluster has `a = 0`.
- [ ] **D.** `KMeans` merges all 36 points into 1 cluster whenever `n_clusters == len(X)`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** With `K = n`, each centroid sits directly on top of one data point (`||xᵢ - μᵢ||² = 0`), giving `WCSS = 0` and zero grouping/generalization value.
- **Option B (Incorrect):** WCSS monotonically decreases toward `0` as `K` increases toward `n`.
- **Option C (Incorrect):** `silhouette_score` in Scikit-Learn requires `2 <= n_labels <= n_samples - 1`; it raises a `ValueError` at `K = n`.
- **Option D (Incorrect):** `K = 36` forms 36 clusters (assuming distinct points), not 1.

</details>

---

### 64. Question

Look closely at the two `LogisticRegression` pipelines below for `customer_churn.csv`:
- Pipeline A omits `max_iter` (default `100`): `LogisticRegression()`
- Pipeline B sets `max_iter=1000`: `LogisticRegression(max_iter=1000)`

Why do both `Pre-Read.md` and `24.2 - Clustering (Part 2).ipynb` explicitly pass `max_iter=1000` to `LogisticRegression`?

- [ ] **A.** To give the iterative optimizer enough iterations to converge cleanly without hitting Scikit-Learn's default `100`-iteration `ConvergenceWarning`.
- [ ] **B.** Because `max_iter=1000` instructs `LogisticRegression` to train 1,000 separate decision trees like a Random Forest.
- [ ] **C.** Because `StandardScaler` requires `max_iter=1000` to compute column standard deviations.
- [ ] **D.** To force `LogisticRegression` to drop binary categorical columns automatically.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Logistic Regression solves an iterative optimization problem; increasing `max_iter` to `1000` provides ample room for solver convergence.
- **Option B (Incorrect):** `n_estimators` sets tree count in ensembles; `max_iter` is the optimization iteration cap in Logistic Regression.
- **Option C (Incorrect):** `StandardScaler` computes closed-form mean and standard deviation in one pass.
- **Option D (Incorrect):** Dropping binary columns is handled by `OneHotEncoder(drop="if_binary")`.

</details>

---

### 65. Question

A student notices that in `Notes2.md`, `RandomForest` ranked `support_tickets` first (`highest`) and `age` last (`0.12`), and asks: *"Does this mean `age` has zero relationship with churn, or just less splitting usefulness than `support_tickets`?"*

What is the accurate answer?

- [ ] **A.** `0.12` (12%) simply means `age` contributed less total impurity reduction across the forest's splits than `support_tickets`, not that `age` has zero effect or should be deleted blindly.
- [ ] **B.** Any feature with importance below `0.15` is statistically proven to be pure random noise and must be deleted.
- [ ] **C.** `0.12` means `age` has a negative correlation of `-0.12` with churn.
- [ ] **D.** Random Forest automatically drops every feature with importance under `0.15` during `.predict()`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Feature importances sum to `1.0` and measure relative share of splitting usefulness; `12%` is still a meaningful contribution, just smaller than `support_tickets`.
- **Option B (Incorrect):** With 6 features, uniform importance would be `1/6 ≈ 0.167`; `0.12` is close to average share, not noise.
- **Option C (Incorrect):** Importance values are non-negative and carry no correlation sign.
- **Option D (Incorrect):** All features in the trained model remain active during `.predict()`.

</details>

---

### 66. Question

In `Pre-Read.md`, the `DecisionTreeClassifier(max_depth=3, random_state=42)` trained on `customer_churn.csv` produced the following `export_text` tree:

```rust
|--- remainder__tenure_months <= 28.50
|   |--- cat__contract_type_month-to-month <= 0.50
|   |   |--- remainder__support_tickets <= 6.00
|   |   |   |--- class: 0
|   |   |--- remainder__support_tickets >  6.00
|   |   |   |--- class: 1
|   |--- cat__contract_type_month-to-month >  0.50
|   |   |--- cat__used_mobile_app_yes <= 0.50
|   |   |   |--- class: 1
|   |   |--- cat__used_mobile_app_yes >  0.50
|   |   |   |--- class: 0
|--- remainder__tenure_months >  28.50
|   |--- remainder__support_tickets <= 3.50
|   |   |--- remainder__tenure_months <= 52.50
|   |   |   |--- class: 0
|   |   |--- remainder__tenure_months >  52.50
|   |   |   |--- class: 0
|   |--- remainder__support_tickets >  3.50
|   |   |--- remainder__age <= 21.50
|   |   |   |--- class: 1
|   |   |--- remainder__age >  21.50
|   |   |   |--- class: 0
```

Trace Practice Exercise 3 from `Pre-Read.md`: what class does this tree predict for a customer with `tenure_months=10`, `contract_type="one-year"`, `used_mobile_app="no"`, `support_tickets=2`, `age=30`?

- [ ] **A.** `class: 1` (churn), because `used_mobile_app="no"` (`<= 0.50`) always forces churn.
- [ ] **B.** `class: 0` (no churn), via path `tenure_months <= 28.50` → `month-to-month <= 0.50` (one-year is `0`) → `support_tickets <= 6.00` (`2 <= 6.00`).
- [ ] **C.** `class: 1` (churn), because `tenure_months <= 28.50` and `age > 21.50`.
- [ ] **D.** `class: 0` (no churn), via the `tenure_months > 28.50` right branch.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `cat__used_mobile_app_yes` is only checked inside the `month-to-month > 0.50` branch, whereas `"one-year"` has `month-to-month = 0 <= 0.50`.
- **Option B (Correct):** Step by step: `10 <= 28.50` (left) → `"one-year"` gives `month-to-month = 0 <= 0.50` (left) → `support_tickets = 2 <= 6.00` (left) → `class: 0`.
- **Option C (Incorrect):** `age` is never tested in the `tenure_months <= 28.50` subtree.
- **Option D (Incorrect):** `tenure_months = 10` satisfies `<= 28.50`, not `> 28.50`.

</details>

---

### 67. Question

Using the **same** `export_text` Decision Tree from Question 66, suppose a customer has `tenure_months=36`, `support_tickets=5`, `age=20`, `contract_type="two-year"`, `used_mobile_app="yes"`.

What does the tree predict, and which exact splits are evaluated?

- [ ] **A.** `class: 1` (churn): `tenure_months > 28.50` (`36`) → `support_tickets > 3.50` (`5`) → `age <= 21.50` (`20`).
- [ ] **B.** `class: 0` (no churn): `tenure_months > 28.50` → `support_tickets <= 3.50` → `tenure_months <= 52.50`.
- [ ] **C.** `class: 0` (no churn): `tenure_months <= 28.50` → `month-to-month <= 0.50` → `support_tickets <= 6.00`.
- [ ] **D.** `class: 1` (churn): `tenure_months > 28.50` → `support_tickets > 3.50` → `age > 21.50`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `36 > 28.50` (right branch) → `5 > 3.50` (right sub-branch) → `20 <= 21.50` (top leaf of that sub-branch) → `class: 1`.
- **Option B (Incorrect):** `support_tickets = 5` is `> 3.50`, not `<= 3.50`.
- **Option C (Incorrect):** `tenure_months = 36` is `> 28.50`, not `<= 28.50`.
- **Option D (Incorrect):** `age = 20` is `<= 21.50`, not `> 21.50`.

</details>

---

### 68. Question

Look at the `tenure_months > 28.50` and `support_tickets <= 3.50` branch in the Decision Tree printout from Question 66:

```rust
|   |--- remainder__support_tickets <= 3.50
|   |   |--- remainder__tenure_months <= 52.50
|   |   |   |--- class: 0
|   |   |--- remainder__tenure_months >  52.50
|   |   |   |--- class: 0
```

Why can a decision tree split lead to `class: 0` on both the left and right leaves?

- [ ] **A.** Both child leaves have a majority of class `0` (even though their exact class probabilities/impurity differ, e.g., 80% vs. 99% non-churn), so the predicted majority class is `0` on both sides.
- [ ] **B.** It is a syntax bug in `export_text` caused by `remainder="passthrough"`.
- [ ] **C.** `DecisionTreeClassifier` forces every tree of `max_depth=3` to end in `class: 0` on the right side.
- [ ] **D.** One of the leaves actually predicts `class: 1`, but `max_depth=3` hides it.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** A split can reduce Gini impurity (e.g., separating an impure 60/40 node into a 75/25 leaf and a 98/2 leaf) even though the majority class (`0`) happens to be the same in both children.
- **Option B (Incorrect):** `export_text` prints the exact learned tree; this is normal CART behavior.
- **Option C (Incorrect):** Look right below it in Question 66—`age <= 21.50` predicts `class: 1`!
- **Option D (Incorrect):** At `max_depth=3`, those leaves are actual terminal leaves of the fitted tree.

</details>

---

### 69. Question

An analyst is working on a Kaggle tabular dataset and gets stuck on a `ColumnTransformer` shape mismatch error. According to the course practice guidance in `Notes1.md`, what structured practice workflow should they follow?

Select every recommended step.

- [ ] **A.** Download the CSV (or import it inside a Kaggle hosted runtime) and test models locally in Colab, VS Code, or Jupyter.
- [ ] **B.** Study Kaggle Learn exercises and discussion forums to inspect stronger modeling approaches.
- [ ] **C.** Raise a doubt ticket on the LMS portal so a subject expert can help resolve the blocker.
- [ ] **D.** Delete all categorical features permanently whenever `OneHotEncoder` raises an unfamiliar error.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `Notes1.md` outlines practicing with CSVs/Kaggle notebooks in Colab, VS Code, or Jupyter.
- **Option B (Correct):** Kaggle Learn and discussion forums are explicitly recommended for improving solutions.
- **Option C (Correct):** `Notes1.md` advises raising a doubt ticket on the LMS portal when stuck.
- **Option D (Incorrect):** Dropping valid categorical predictors like `contract_type` discards important churn signal rather than fixing the `ColumnTransformer` setup.

</details>

---

### 70. Question

Consider a scenario where an e-commerce team has already segmented 5,000 customers into 3 clusters using `StandardScaler` + `KMeans(n_clusters=3, random_state=42, n_init=10)`. Now they want to build a **supervised churn model** on the same customer base.

Which statement correctly compares how the two workflows handle `StandardScaler` and data splitting?

- [ ] **A.** In the clustering phase, `StandardScaler` is fitted on all 5,000 rows without `train_test_split` (no target exists); in the supervised churn phase, `train_test_split(..., stratify=y)` comes first, and `StandardScaler` inside `pre_scaled` is fitted solely on `X_train` for `LogisticRegression` (and skipped for `DecisionTree`/`RandomForest`).
- [ ] **B.** Both phases must split 75/25 first and drop `StandardScaler` for `LogisticRegression`.
- [ ] **C.** In both phases, `StandardScaler` must be replaced by `OneHotEncoder(drop="if_binary")` on all numeric columns.
- [ ] **D.** Once `KMeans` runs, `LogisticRegression` no longer needs `y_churn` because clustering becomes supervised.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** This synthesizes the entire session: unsupervised K-Means fits scaled full data without target labels, whereas supervised churn classification splits with stratification, scales only on `X_train` via `Pipeline`, and scales only for models that require it (`LogisticRegression`).
- **Option B (Incorrect):** Clustering doesn't use a train/test split, and `LogisticRegression` *needs* scaling.
- **Option C (Incorrect):** Numeric columns use `StandardScaler`, not `OneHotEncoder`.
- **Option D (Incorrect):** Supervised classification always requires labeled `y_churn`.

</details>

---

### 71. Question

Examine Cells 0–8 of `24.2 - Clustering (Part 2).ipynb`:

```python
df = pd.read_csv("customer_segments.csv")
X = df[["annual_spend_k", "purchase_frequency_per_month", "avg_basket_value", "loyalty_years"]]
scaler = StandardScaler()
X_scaler = scaler.fit_transform(X)
kmeans = KMeans(n_clusters = 3, random_state = 42, n_init = 10)
df["cluster"] = kmeans.fit_predict(X_scaler)
```

Given `df.info()` showed `RangeIndex: 36 entries, 0 to 35` and `5 columns`, **what are the exact shapes of `X_scaler` and `df` after Cell 6 executes?**

- [ ] **A.** `X_scaler.shape == (36, 5)` and `df.shape == (36, 5)`
- [ ] **B.** `X_scaler.shape == (36, 4)` and `df.shape == (36, 6)`
- [ ] **C.** `X_scaler.shape == (27, 4)` and `df.shape == (36, 5)`
- [ ] **D.** `X_scaler.shape == (36, 4)` and `df.shape == (36, 4)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `customer_id` was excluded from `X`, so `X_scaler` has 4 columns, and adding `df["cluster"]` grows `df` from 5 to 6 columns.
- **Option B (Correct):** `X` selects 4 of the 5 columns across all 36 rows, giving `(36, 4)`. Assigning `df["cluster"]` adds a 6th column to `df` (confirmable in Cell 10 `df.columns`), giving `(36, 6)`.
- **Option C (Incorrect):** No train/test split was performed, so row count stays `36`.
- **Option D (Incorrect):** `df` retains `customer_id` plus the 4 features plus `cluster` (6 columns total).

</details>

---

### 72. Question

Look closely at Cell 4's output for the first two customers in `24.2 - Clustering (Part 2).ipynb`:

```rust
Row 0 raw: annual_spend_k=56.8, purchase_frequency_per_month=2.7, avg_basket_value=3028, loyalty_years=4.3
Row 0 X_scaler: [ 1.83164871, -0.80318439,  0.78658205,  0.58994749]

Row 1 raw: annual_spend_k=10.1, purchase_frequency_per_month=11.4, avg_basket_value=623, loyalty_years=0.9
Row 1 X_scaler: [-1.34263003,  1.67277379, -0.84480552, -1.30035547]
```

What do the signs of Row 0's and Row 1's standardized values tell you directly?

- [ ] **A.** Customer 0 is above the dataset mean on `annual_spend_k`, `avg_basket_value`, and `loyalty_years`, and below the mean on `purchase_frequency_per_month`; Customer 1 has the exact opposite sign pattern.
- [ ] **B.** Customer 0 has a negative purchase frequency of `-0.803` trips per month after scaling, proving the raw CSV had a data entry error.
- [ ] **C.** Customer 1 spends `1.67` standard deviations more per year than the dataset average.
- [ ] **D.** Both rows lie within `±0.5` standard deviations of the mean on all four variables.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In `StandardScaler`, positive z-scores indicate values above the column mean and negative z-scores indicate values below the column mean.
- **Option B (Incorrect):** Negative values in `X_scaler` are normal z-scores (`2.7` trips/month is simply `0.803` standard deviations below the mean frequency).
- **Option C (Incorrect):** `+1.6728` is in column index 1 (`purchase_frequency_per_month`), whereas `annual_spend_k` (index 0) is `-1.3426` (below average).
- **Option D (Incorrect):** Several values exceed `±1.0` (`1.83`, `-1.34`, `1.67`, `-1.30`).

</details>

---

### 73. Question

Examine Cells 14 and 16 of `24.2 - Clustering (Part 2).ipynb`:

```python
inertias = []
for k in range(2, 8):
    km = KMeans(n_clusters=k, random_state=42, n_init=10)
    km.fit(X_scaler)
    inertias.append(km.inertia_)
    print(k, round(km.inertia_, 2))
```

```python
from sklearn.metrics import silhouette_score
sil_scores = []
for k in range(2, 8):
    km = KMeans(n_clusters=k, random_state=42, n_init=10)
    labels = km.fit_predict(X_scaler)
    sil = silhouette_score(X_scaler, labels)
    sil_scores.append(sil)
    print(k, round(sil, 3))
```

Which statements accurately describe the code behavior and outputs?

- [ ] **A.** `range(2, 8)` tests exactly `6` cluster counts: `K = 2, 3, 4, 5, 6, 7` (excluding `8`), leaving `len(inertias) == 6` and `len(sil_scores) == 6`.
- [ ] **B.** `km.inertia_` accesses a post-fit attribute (ending with `_`) storing WCSS, whereas `silhouette_score(X_scaler, labels)` is a standalone metric function taking both the scaled features and assigned cluster labels.
- [ ] **C.** Calling `km.fit(X_scaler)` in Cell 14 is equivalent to `km.fit_predict(X_scaler)` in Cell 16 in terms of learning centroids, except `fit_predict` also returns the cluster label array `labels`.
- [ ] **D.** Passing `X` (unscaled) instead of `X_scaler` to `silhouette_score(X, labels)` would give the exact same `sil_scores` because Silhouette divides by `max(a, b)`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Python's `range(2, 8)` yields `2, 3, 4, 5, 6, 7` (length 6).
- **Option B (Correct):** `km.inertia_` is a fitted attribute on `KMeans`, while `silhouette_score` from `sklearn.metrics` computes pairwise cluster separation from `(X, labels)`.
- **Option C (Correct):** With identical `n_clusters=k, random_state=42, n_init=10` on `X_scaler`, `fit` and `fit_predict` produce the exact same fitted model, and `fit_predict` returns `km.labels_`.
- **Option D (Incorrect):** Silhouette distances `a` and `b` depend on Euclidean distances in the input space; unscaled `X` makes `avg_basket_value` dominate `a` and `b`, changing the score completely.

</details>

---

### 74. Question

Look at Cell 15 of `24.2 - Clustering (Part 2).ipynb`:

```python
import matplotlib.pyplot as plt

plt.plot(range(2, 8), inertias, marker="o")
plt.xlabel("k")
plt.ylabel("Inertia")
plt.title("Elbow Method")
plt.show()
```

Suppose a student modifies the loop in Cell 14 to `for k in range(2, 9):` but forgets to update `range(2, 8)` in Cell 15's `plt.plot(...)`.

What happens when Cell 15 runs?

- [ ] **A.** Matplotlib raises a `ValueError` because `x` (`range(2, 8)`, length 6) and `y` (`inertias`, length 7) have different dimensions.
- [ ] **B.** Matplotlib silently drops the last element of `inertias` and plots `K = 2` through `7`.
- [ ] **C.** Matplotlib plots `K = 8` automatically at `x = 8` without raising an error.
- [ ] **D.** `KMeans` truncates `inertias` back to length 6 whenever `plt.plot` is imported.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `plt.plot(x, y)` requires `x` and `y` to have equal lengths (`x and y must have same first dimension, but have shapes (6,) and (7,)`).
- **Option B (Incorrect):** Matplotlib never silently truncates mismatched array lengths.
- **Option C (Incorrect):** `range(2, 8)` stops at `7`.
- **Option D (Incorrect):** Plotting imports have no effect on `inertias`.

</details>

---

### 75. Question

In Cell 24 of `24.2 - Clustering (Part 2).ipynb`, running `pre_plain` outputs:

```rust
ColumnTransformer(remainder='passthrough',
                  transformers=[('cat', OneHotEncoder(drop='if_binary'),
                                 ['contract_type', 'used_mobile_app'])])
```

And in Cell 25, `X_churn` has columns `["age", "monthly_spend", "tenure_months", "support_tickets", "contract_type", "used_mobile_app"]`, where `contract_type` has 3 categories (`"Monthly"`, `"Annual"`, `"Two-Year"`) and `used_mobile_app` has 2 categories (`"Yes"`, `"No"`).

How many columns does `pre_plain.fit_transform(X_train)` output, and in what order?

- [ ] **A.** 6 columns: 2 encoded categorical columns followed by 4 scaled numeric columns.
- [ ] **B.** 8 columns: 4 one-hot encoded columns (`3` for `contract_type` + `1` for `used_mobile_app`) followed by the 4 passed-through numeric columns (`age`, `monthly_spend`, `tenure_months`, `support_tickets`).
- [ ] **C.** 7 columns: 3 for `contract_type` (with `"Monthly"` dropped) + 2 for `used_mobile_app` + 2 numeric columns.
- [ ] **D.** 9 columns: 3 for `contract_type` + 2 for `used_mobile_app` + 4 numeric columns.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `drop="if_binary"` keeps all 3 categories of `contract_type` and drops 1 only from `used_mobile_app`, giving `3 + 1 = 4` categorical columns, plus 4 numeric = 8.
- **Option B (Correct):** `OneHotEncoder(drop="if_binary")` emits `3` columns for the 3-category `contract_type` and `1` column for the binary `used_mobile_app` (`3 + 1 = 4`), followed by the `4` unscaled `remainder__` numeric columns, totaling `8` columns (matching `Pre-Read.md` Section E; note that if `contract_type` only had 2 categories as in Cell 26, it would emit `6` columns).
- **Option C (Incorrect):** `drop="if_binary"` does not drop from a 3-category column, and all 4 numeric columns pass through.
- **Option D (Incorrect):** `used_mobile_app` is binary (`Yes`/`No`), so `drop="if_binary"` reduces it from 2 columns to 1.

</details>

---
### 76. Question

Examine Cell 26 of `24.2 - Clustering (Part 2).ipynb` and its exact printed output:

```python
rf_model = models["Random Forest"]
feature_names = rf_model.named_steps["pre"].get_feature_names_out()
importances = rf_model.named_steps["model"].feature_importances_

ranked = sorted(zip(feature_names, importances), key=lambda t: -t[1])
for name, score in ranked:
    print(f"{name}: {score:.4f}")
```

```rust
remainder__support_tickets: 0.2260
remainder__tenure_months: 0.1882
cat__contract_type_Monthly: 0.1836
remainder__monthly_spend: 0.1467
cat__used_mobile_app_Yes: 0.1329
remainder__age: 0.1226
```

Why does `cat__contract_type_Monthly` appear as the single column for `contract_type` here, leaving 6 total features instead of 8?

- [ ] **A.** In the notebook's `customer_churn.csv`, `contract_type` contains only 2 unique categories (`"Monthly"` and `"Annual"`), so `OneHotEncoder(drop="if_binary")` dropped `"Annual"` and kept only `"Monthly"`.
- [ ] **B.** `RandomForestClassifier` automatically deleted `"Two-Year"` because its importance was `0.00`.
- [ ] **C.** `sorted(..., key=lambda t: -t[1])` truncated the list to the top 6 items.
- [ ] **D.** `remainder="passthrough"` overwrote the other two `contract_type` columns.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Cell 19 shows `"Monthly"` and `"Annual"` in `contract_type`; because `contract_type` has 2 unique categories in that CSV, `drop="if_binary"` drops one dummy column, leaving `1 + 1 + 4 = 6` features whose importances sum to `1.0000`.
- **Option B (Incorrect):** `RandomForestClassifier` does not delete columns from `feature_names` or `feature_importances_`.
- **Option C (Incorrect):** `sorted()` returns all elements without slicing (`[:6]` is absent).
- **Option D (Incorrect):** `remainder="passthrough"` only affects columns not assigned to `"cat"`.

</details>

---

### 77. Question

Look closely at the sorting key used in Cell 26:

```python
ranked = sorted(zip(feature_names, importances), key=lambda t: -t[1])
```

What does `key=lambda t: -t[1]` accomplish, and what would happen if a learner accidentally wrote `key=lambda t: t[0]`?

- [ ] **A.** `-t[1]` sorts `(name, importance)` tuples in descending order of numeric importance; writing `t[0]` would sort alphabetically by feature name string instead.
- [ ] **B.** `-t[1]` sorts alphabetically in reverse order of feature name; `t[0]` sorts by descending importance.
- [ ] **C.** `-t[1]` filters out features whose importance is negative; `t[0]` keeps them.
- [ ] **D.** Both `t[1]` and `t[0]` produce identical output because `zip` aligns names with importances.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In each tuple `t = (feature_name, importance)`, `t[0]` is the string name and `t[1]` is the float importance; negating `-t[1]` sorts highest importance first.
- **Option B (Incorrect):** Negating a string `t[0]` would raise a `TypeError`; `t[1]` is the numeric importance.
- **Option C (Incorrect):** Sorting keys reorder items; they never filter out elements, and importances are never negative.
- **Option D (Incorrect):** Alphabetical order (`cat__...`, `remainder__...`) differs from importance order.

</details>

---

### 78. Question

Examine Cell 29 of `24.2 - Clustering (Part 2).ipynb`:

```python
results = {
    1: (0.62, 0.60),
    2: (0.74, 0.71),
    3: (0.86, 0.83),
    4: (0.93, 0.90),
    5: (0.97, 0.90),
    6: (0.99, 0.89),
    7: (1.00, 0.88),
}

def best_max_depth(tuning_results):
    highest_accuracy = max(
        test_acc for train_acc, test_acc in tuning_results.values()
    )
    best_depths = [
        depth
        for depth, (train_acc, test_acc) in tuning_results.items()
        if test_acc == highest_accuracy
    ]
    best_depth = min(best_depths)
    train_acc, test_acc = tuning_results[best_depth]
    gap = round(train_acc - test_acc, 3)
    return best_depth, gap
```

What exact output does `print("Best max_depth:", depth)` and `print("Training-test accuracy gap:", gap)` produce?

- [ ] **A.** `Best max_depth: 5` and `Training-test accuracy gap: 0.07`
- [ ] **B.** `Best max_depth: 4` and `Training-test accuracy gap: 0.03`
- [ ] **C.** `Best max_depth: 7` and `Training-test accuracy gap: 0.12`
- [ ] **D.** `Best max_depth: 4` and `Training-test accuracy gap: 0.9`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Both depths `4` and `5` tie at `highest_accuracy = 0.90`, so `min(best_depths)` selects `4`, not `5`.
- **Option B (Correct):** `highest_accuracy` is `0.90`, `best_depths` is `[4, 5]`, `min([4, 5])` is `4`, and `round(0.93 - 0.90, 3)` is `0.03`.
- **Option C (Incorrect):** Depth `7` has highest training accuracy (`1.00`) but lower test accuracy (`0.88`).
- **Option D (Incorrect):** `0.90` is `test_acc`, not `train_acc - test_acc`.

</details>

---

### 79. Question

Suppose you modify `results` in Cell 29 so that `4: (0.93, 0.90)` changes to `4: (0.93, 0.89)`, while `5: (0.97, 0.90)` remains unchanged.

What value does `best_max_depth(results)` return for `gap` now? (Enter a decimal number rounded to 2 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `0.07`

#### Explanations:
- **Step 1:** `highest_accuracy` across all `(train_acc, test_acc)` pairs is still `0.90`, now achieved uniquely at `depth = 5` (`(0.97, 0.90)`).
- **Step 2:** `best_depths` becomes `[5]`, so `best_depth = min([5]) = 5`.
- **Step 3:** `train_acc, test_acc = (0.97, 0.90)`, giving `gap = round(0.97 - 0.90, 3) = 0.07`.

</details>

---

### 80. Question

Examine the Logistic Regression explainability snippet from `Pre-Read.md` Section E:

```python
logreg_pipe = Pipeline([("pre", pre_scaled), ("model", LogisticRegression(max_iter=1000))])
logreg_pipe.fit(X_train, y_train)

feature_names = logreg_pipe.named_steps["pre"].get_feature_names_out()
coefs = logreg_pipe.named_steps["model"].coef_[0]
coef_table = pd.DataFrame({"feature": feature_names, "coefficient": coefs.round(3)}).sort_values("coefficient", key=abs, ascending=False)
```

Select every true statement about this code snippet.

- [ ] **A.** `logreg_pipe.named_steps["model"].coef_` is a 2D array of shape `(1, n_features)` for binary classification, which is why `[0]` extracts the 1D weight vector.
- [ ] **B.** `sort_values("coefficient", key=abs, ascending=False)` ranks features by largest absolute impact regardless of whether the coefficient is positive or negative.
- [ ] **C.** Removing `key=abs` would push strong negative drivers like `-1.307` (`two-year` contract) to the bottom of the table instead of ranking them near the top.
- [ ] **D.** `logreg_pipe.named_steps["pre"]` accesses the `LogisticRegression` estimator, while `named_steps["model"]` accesses the `ColumnTransformer`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** In Scikit-Learn binary `LogisticRegression`, `coef_` has shape `(1, n_features)`, so `coef_[0]` yields the 1D array matching `feature_names`.
- **Option B (Correct):** `key=abs` takes `|-1.307| = 1.307`, sorting by influence magnitude.
- **Option C (Correct):** Without `key=abs`, descending sort places positive values above all negative values, burying `-1.307` and `-1.194` at the bottom.
- **Option D (Incorrect):** In `Pipeline([("pre", pre_scaled), ("model", ...)])`, `"pre"` is the `ColumnTransformer` and `"model"` is `LogisticRegression`.

</details>

---

### 81. Question

Look at Cell 25 of `24.2 - Clustering (Part 2).ipynb`:

```python
models = {
    "Logistic Regression": Pipeline([("pre", pre_scaled), ("model", LogisticRegression(max_iter=1000))]),
    "Decision Tree": Pipeline([("pre", pre_plain), ("model", DecisionTreeClassifier(max_depth=3, random_state=42))]),
    "Random Forest": Pipeline([("pre", pre_plain), ("model", RandomForestClassifier(n_estimators=200, max_depth=4, random_state=42))]),
}
```

And its output table:

```rust
              Model  Accuracy  Precision  Recall    F1
Logistic Regression     0.889       0.80    1.00 0.889
      Decision Tree     0.778       0.75    0.75 0.750
      Random Forest     0.889       0.80    1.00 0.889
```

Which statements about this pipeline loop and output are correct?

- [ ] **A.** Because `Accuracy = 0.889` (`8/9`) and `Decision Tree Accuracy = 0.778` (`7/9`), `X_test` contained `9` observations (meaning `churn_df` had `36` rows with `test_size=0.25`).
- [ ] **B.** Both Logistic Regression and Random Forest caught every single true churner in `X_test` (`Recall = 1.00`, `FN = 0`), with `TP = 4` and `FP = 1` (`Precision = 4/5 = 0.80`).
- [ ] **C.** `RandomForestClassifier` trained `200` trees capped at `max_depth=4`.
- [ ] **D.** Calling `pipe.fit(X_train, y_train)` inside the loop mutated `X_train` in place by replacing string categories with numeric dummies.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `8/9 ≈ 0.889` and `7/9 ≈ 0.778` correspond directly to `len(X_test) = 9`, which at `test_size=0.25` implies `36` rows in `churn_df`.
- **Option B (Correct):** `Recall = 1.00` means `FN = 0`, and `Precision = 0.80` with `8/9` correct (`TP + TN = 8`, `FP + FN = 1`) uniquely gives `FP = 1`, `TP = 4`, `TN = 4`.
- **Option C (Correct):** Explicitly configured via `n_estimators=200, max_depth=4`.
- **Option D (Incorrect):** `Pipeline.fit` transforms a copy passed down the pipeline without mutating the caller's `X_train` DataFrame.

</details>

---

### 82. Question

Look at Cell 17 of `24.2 - Clustering (Part 2).ipynb`:

```python
cluster_profile = df.groupby("cluster")[["annual_spend_k", "purchase_frequency_per_month",
                                          "avg_basket_value", "loyalty_years"]].mean().round(2)
print(cluster_profile)
```

What is the specific reason `df` (unscaled raw values) is grouped here rather than `X_scaler`?

- [ ] **A.** Grouping the raw DataFrame `df` gives cluster averages in human-readable business units (₹ thousands, visits/month, basket ₹, years) rather than unitless z-scores.
- [ ] **B.** `X_scaler` is a NumPy array that lacks a `.groupby()` method and does not contain the `"cluster"` column unless converted back to a DataFrame.
- [ ] **C.** `KMeans.fit_predict(X_scaler)` automatically overwrites `X_scaler` with raw unscaled values.
- [ ] **D.** Grouping `df` excludes `customer_id` from the mean calculation because only the 4 selected columns inside `[[...]]` are averaged.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Business stakeholders need interpretable averages (`49.94k`, `1.80` visits/month, `₹3,898.18`, `5.42` years) to design targeted campaigns.
- **Option B (Correct):** `StandardScaler.fit_transform(X)` returns a 2D `numpy.ndarray`, which has no `.groupby()` method.
- **Option C (Incorrect):** `fit_predict(X_scaler)` reads `X_scaler` without modifying it.
- **Option D (Correct):** Explicitly indexing `[["annual_spend_k", ...]]` prevents Pandas from computing a meaningless average of `customer_id`.

</details>

---

### 83. Question

Suppose a student executes Cell 3 (`X_scaler = scaler.fit_transform(X)`) and then wants to transform a **new** unseen customer `new_cust = pd.DataFrame([[40.0, 2.5, 2500, 4.0]], columns=X.columns)` and predict their cluster using the fitted `kmeans` from Cell 6.

Which code snippet correctly assigns `new_cust` to its nearest cluster?

- [ ] **A.**
```python
new_scaled = StandardScaler().fit_transform(new_cust)
print(kmeans.predict(new_scaled))
```
- [ ] **B.**
```python
new_scaled = scaler.transform(new_cust)
print(kmeans.predict(new_scaled))
```
- [ ] **C.**
```python
print(kmeans.fit_predict(new_cust))
```
- [ ] **D.**
```python
new_scaled = scaler.fit_transform(new_cust)
print(kmeans.score(new_scaled))
```

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Creating a fresh `StandardScaler().fit_transform` on a 1-row DataFrame produces all zeros (`[0., 0., 0., 0.]`), losing the customer's actual values.
- **Option B (Correct):** `scaler.transform(new_cust)` scales using the training data's learned mean and standard deviation, and `kmeans.predict(new_scaled)` finds the closest learned centroid.
- **Option C (Incorrect):** `fit_predict(new_cust)` fails on 1 row (`n_samples=1 < n_clusters=3`) and passes unscaled values!
- **Option D (Incorrect):** `scaler.fit_transform` overwrites the original scaler fit with 1-row zeros, and `.score()` returns negative inertia rather than the cluster label.

</details>

---

### 84. Question

Look at the `Pre-Read.md` Section D snippet when `Pre-Read` evaluates metrics inside the loop:

```python
results.append({
    "model": name,
    "accuracy": round(accuracy_score(y_test, y_pred), 3),
    "precision": round(precision_score(y_test, y_pred, zero_division=0), 3),
    "recall": round(recall_score(y_test, y_pred, zero_division=0), 3),
    "f1": round(f1_score(y_test, y_pred, zero_division=0), 3),
})
```

Why is `zero_division=0` passed to `precision_score`, `recall_score`, and `f1_score`?

- [ ] **A.** To prevent an undefined `0/0` warning/error and cleanly return `0.0` if a model predicts zero positive churn cases (`TP + FP = 0`).
- [ ] **B.** To divide all classification metrics by `0` when accuracy exceeds `0.85`.
- [ ] **C.** To force `LogisticRegression` to ignore rows where `support_tickets == 0`.
- [ ] **D.** To drop binary columns during `OneHotEncoder` transformation.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** On imbalanced datasets, a weak or uncalibrated classifier may predict `0` for every test row (`TP = 0, FP = 0`), making `TP / (TP + FP) = 0 / 0`; `zero_division=0` safely returns `0.0` without warnings.
- **Option B (Incorrect):** Dividing by zero is never performed; `zero_division=0` sets the fallback return value when the denominator is zero.
- **Option C (Incorrect):** Metric functions operate solely on `(y_test, y_pred)` and never inspect input features like `support_tickets`.
- **Option D (Incorrect):** Binary column dropping is controlled by `OneHotEncoder(drop="if_binary")`.

</details>

---

### 85. Question

In Cell 25 of `24.2 - Clustering (Part 2).ipynb`, what happens if you accidentally pass `y_churn = churn_df["churn"]` instead of `y_churn = churn_df["churned"]`?

- [ ] **A.** Pandas raises a `KeyError: 'churn'` because Cell 19 shows the exact column name in `customer_churn.csv` is `"churned"`.
- [ ] **B.** Pandas automatically fuzzy-matches `"churn"` to `"churned"` and continues.
- [ ] **C.** `train_test_split` creates an empty `y_train` of zeros.
- [ ] **D.** `ColumnTransformer` renames `"churned"` to `"churn"`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Cell 19 prints the columns of `customer_churn.csv` (`... 'contract_type', 'used_mobile_app', 'churned'`), whereas `Pre-Read.md` uses `"churn"`; indexing a missing column name raises `KeyError`.
- **Option B (Incorrect):** Pandas DataFrame column indexing requires exact key matches.
- **Option C (Incorrect):** Execution halts on the `KeyError` before `train_test_split` runs.
- **Option D (Incorrect):** `ColumnTransformer` only receives `X_churn` and never accesses or renames `y_churn`.

</details>

---

### 86. Question

Look at `Pre-Read.md` Section C:

```python
pd.set_option("display.max_columns", None)
pd.set_option("display.width", 200)
```

What happens if these two Pandas options are omitted when printing `profile3` (`df.groupby("cluster")[X.columns].mean().round(1)`) in a narrow 80-column terminal?

- [ ] **A.** Pandas wraps or truncates middle columns with `...` (or `\`), exactly like `df.head()` wrapped `avg_basket_value` onto a second line in Cell 0/7 of the notebook.
- [ ] **B.** `KMeans` refuses to compute cluster means for more than 2 columns.
- [ ] **C.** `round(1)` converts all floating-point columns into strings.
- [ ] **D.** `groupby("cluster")` drops `loyalty_years` silently.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Setting `display.max_columns` to `None` and `display.width` to `200` keeps all 4 columns aligned on one horizontal line without wrapping or `...` truncation.
- **Option B (Incorrect):** Display options affect terminal formatting only, never computation.
- **Option C (Incorrect):** `.round(1)` returns numeric floats rounded to 1 decimal place.
- **Option D (Incorrect):** All columns in `X.columns` remain present in the DataFrame.

</details>

---

### 87. Question

Inspect the `ColumnTransformer` definition in `Pre-Read.md` Section E for the Decision Tree:

```python
cat_cols = ["contract_type", "used_mobile_app"]
pre_plain = ColumnTransformer([("cat", OneHotEncoder(drop="if_binary"), cat_cols)], remainder="passthrough")
tree_pipe = Pipeline([("pre", pre_plain), ("model", DecisionTreeClassifier(max_depth=3, random_state=42))])
tree_pipe.fit(X_train, y_train)

feature_names = tree_pipe.named_steps["pre"].get_feature_names_out()
print(export_text(tree_pipe.named_steps["model"], feature_names=list(feature_names), max_depth=3))
```

Why is `feature_names=list(feature_names)` passed to `export_text(...)`?

- [ ] **A.** Without `feature_names`, `export_text` prints generic placeholders like `feature_0`, `feature_1` instead of readable column names like `remainder__tenure_months` and `cat__contract_type_month-to-month`.
- [ ] **B.** `export_text` raises a `SyntaxError` unless `feature_names` is a `numpy.ndarray` rather than a Python `list`.
- [ ] **C.** Passing `feature_names` forces `DecisionTreeClassifier` to retrain using `StandardScaler`.
- [ ] **D.** `export_text` removes all numeric thresholds like `28.50` whenever `feature_names` is supplied.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Passing `list(feature_names)` maps numeric column indices back to human-readable transformed feature names in the printed tree rules.
- **Option B (Incorrect):** `export_text` expects a sequence/list of strings; converting the NumPy array from `get_feature_names_out()` via `list(...)` is standard and clean.
- **Option C (Incorrect):** `export_text` is strictly a read-only visualization helper on an already fitted tree.
- **Option D (Incorrect):** Numeric thresholds (`<= 28.50`) remain printed alongside the readable feature names.

</details>

---

### 88. Question

Suppose a student defines `pre_plain` *without* `remainder="passthrough"`:

```python
pre_plain = ColumnTransformer([
    ("cat", OneHotEncoder(drop="if_binary"), cat_cols),
])
```

And runs `DecisionTreeClassifier` inside `Pipeline([("pre", pre_plain), ("model", DecisionTreeClassifier(random_state=42))])` on `X_train` (which has 6 columns: 2 categorical + 4 numeric).

What silently happens during `fit` and `predict`?

- [ ] **A.** `ColumnTransformer` defaults to `remainder="drop"`, silently discarding all 4 numeric columns (`age`, `monthly_spend`, `tenure_months`, `support_tickets`) so the tree trains solely on the encoded categorical columns.
- [ ] **B.** `ColumnTransformer` automatically applies `StandardScaler` to the 4 numeric columns.
- [ ] **C.** `Pipeline` raises a `MissingRemainderError` immediately upon instantiation.
- [ ] **D.** `DecisionTreeClassifier` reads the dropped numeric columns directly from `X_train` bypassing `pre_plain`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Because `ColumnTransformer` defaults to `remainder="drop"`, omitting `remainder="passthrough"` silently drops any column not named in a transformer tuple.
- **Option B (Incorrect):** `ColumnTransformer` never applies `StandardScaler` unless explicitly specified.
- **Option C (Incorrect):** No `MissingRemainderError` exists; dropping unlisted columns is valid default behavior.
- **Option D (Incorrect):** The classifier only sees the array output by `"pre"`.

</details>

---

### 89. Question

Look at Cell 28 of `24.2 - Clustering (Part 2).ipynb`:

```python
from sklearn.cluster import KMeans
from sklearn.model_selection import train_test_split, cross_val_score, StratifiedKFold, KFold, GridSearchCV
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, silhouette_score
```

Which Scikit-Learn module imports match the exact tools used in this session?

- [ ] **A.** `KMeans` comes from `sklearn.cluster`, while `silhouette_score` comes from `sklearn.metrics`.
- [ ] **B.** `ColumnTransformer` comes from `sklearn.compose`, while `Pipeline` comes from `sklearn.pipeline`.
- [ ] **C.** `OneHotEncoder` and `StandardScaler` both come from `sklearn.preprocessing`.
- [ ] **D.** `RandomForestClassifier` comes from `sklearn.tree`, while `DecisionTreeClassifier` comes from `sklearn.ensemble`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `sklearn.cluster.KMeans` and `sklearn.metrics.silhouette_score` are the exact module paths.
- **Option B (Correct):** `sklearn.compose.ColumnTransformer` and `sklearn.pipeline.Pipeline` match Cell 28.
- **Option C (Correct):** Both scalers and encoders reside in `sklearn.preprocessing`.
- **Option D (Incorrect):** It's the reverse: `DecisionTreeClassifier` is in `sklearn.tree` and `RandomForestClassifier` is in `sklearn.ensemble`.

</details>

---

### 90. Question

Consider the linear regression code snippet from `Notes1.md`:

```python
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score

model = LinearRegression()
model.fit(X_train, y_train)
print(model.coef_, model.intercept_)
y_pred = model.predict(X_test)
print(model.score(X_test, y_test))
print(r2_score(y_test, y_pred))
```

Suppose `model.score(X_test, y_test)` prints `0.84215`. **What does `r2_score(y_test, y_pred)` print (ignoring floating-point rounding past 5 decimals)?**

- [ ] **A.** `0.84215`, because `LinearRegression.score(X_test, y_test)` computes `r2_score(y_test, model.predict(X_test))`.
- [ ] **B.** `0.15785` (`1 - 0.84215`), because `r2_score` measures error instead of explained variance.
- [ ] **C.** `0.84215²`, because `model.score` returns `R` while `r2_score` returns `R²`.
- [ ] **D.** An error, because `y_pred` was not scaled with `StandardScaler`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `Notes1.md` explicitly explains that `model.score(X_test, y_test)` and `r2_score(y_test, y_pred)` measure the exact same R² metric on the test set.
- **Option B (Incorrect):** Neither returns `1 - R²`.
- **Option C (Incorrect):** Both compute R² directly.
- **Option D (Incorrect):** Predictions `y_pred` are in target units and do not require scaling.

</details>

---

### 91. Question

Look at the `Notes2.md` implementation snippet for scaling customer features:

```python
from sklearn.preprocessing import StandardScaler
scalar = StandardScaler()
X_scaled = scalar.fit_transform(X)
```

Suppose a learner forgets `.fit_transform(X)` and writes:

```python
scalar = StandardScaler()
X_scaled = scalar.transform(X)
```

What occurs when that line executes?

- [ ] **A.** Scikit-Learn raises a `NotFittedError` because `transform` cannot run until `fit` (or `fit_transform`) has computed each column's mean and standard deviation.
- [ ] **B.** `StandardScaler` automatically fits on `X` when `.transform(X)` is called first.
- [ ] **C.** `X_scaled` becomes a copy of `X` multiplied by `1.0`.
- [ ] **D.** `StandardScaler` returns an empty `(0, 4)` array.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Calling `.transform()` on an unfitted `StandardScaler` raises `sklearn.exceptions.NotFittedError`.
- **Option B (Incorrect):** Only `.fit()` and `.fit_transform()` learn `mean_` and `scale_`.
- **Option C (Incorrect):** No pass-through fallback exists on an unfitted scaler.
- **Option D (Incorrect):** An exception is raised rather than returning an empty array.

</details>

---

### 92. Question

Look at Cell 11 and Cell 13 of `24.2 - Clustering (Part 2).ipynb`:

```python
sns.scatterplot(df, x="annual_spend_k", y="avg_basket_value", hue="cluster")
```

Suppose `df["cluster"]` contains integers `0, 1, 2`. **Why is `hue="cluster"` important, and what happens if `df["cluster"]` was NOT yet assigned before running `sns.scatterplot`?**

- [ ] **A.** `hue="cluster"` colors each point by its assigned K-Means group to visualize cluster separation; if `"cluster"` does not exist yet in `df`, Seaborn raises a `ValueError` (`Could not interpret value 'cluster' for 'hue'`).
- [ ] **B.** `sns.scatterplot` runs `KMeans(n_clusters=3)` automatically when `"cluster"` is missing from `df`.
- [ ] **C.** `hue="cluster"` filters the DataFrame to keep only Cluster 0.
- [ ] **D.** `sns.scatterplot` changes the axes to standardized z-scores whenever `hue="cluster"` is passed.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `hue="cluster"` reads the existing `"cluster"` column in `df` to color points by segment; referencing a nonexistent column triggers a `ValueError`.
- **Option B (Incorrect):** Seaborn is purely a visualization library and never runs `KMeans`.
- **Option C (Incorrect):** All clusters (`0`, `1`, `2`) are plotted simultaneously in distinct colors.
- **Option D (Incorrect):** Plotting `df` displays raw feature values on the x and y axes.

</details>

---

### 93. Question

Look at the `Pre-Read.md` Section B code and output:

```python
kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
df["cluster"] = kmeans.fit_predict(X_scaled)
print(df["cluster"].value_counts().sort_index())
```

```rust
cluster
0    13
1    13
2    12
Name: count, dtype: int64
```

Why did the Pre-Read chain `.sort_index()` onto `.value_counts()`, unlike Cell 8 (`df["cluster"].value_counts()`) which printed `0: 13, 2: 12, 1: 11`?

- [ ] **A.** `.value_counts()` sorts by *count descending* by default (putting `2: 12` before `1: 11`), whereas chaining `.sort_index()` sorts by cluster label (`0, 1, 2`) ascending.
- [ ] **B.** `.sort_index()` re-runs `KMeans` so that Cluster 0 always gets the largest count.
- [ ] **C.** Without `.sort_index()`, `.value_counts()` drops Cluster 1 from the output.
- [ ] **D.** `.sort_index()` converts counts into percentages summing to `1.0`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Pandas `.value_counts()` orders rows by frequency descending (`13, 12, 11`), so index `2` (`12`) prints before index `1` (`11`); `.sort_index()` orders cleanly by cluster ID `0, 1, 2`.
- **Option B (Incorrect):** `.sort_index()` only sorts the Pandas Series index; it never touches `KMeans`.
- **Option C (Incorrect):** All unique non-null labels appear in `.value_counts()`.
- **Option D (Incorrect):** Converting to proportions requires `normalize=True`, not `.sort_index()`.

</details>

---

### 94. Question

In Cell 25 of `24.2 - Clustering (Part 2).ipynb`, suppose a developer appends a 4th entry to `models`:

```python
"KMeans": Pipeline([("pre", pre_scaled), ("model", KMeans(n_clusters=2, random_state=42, n_init=10))])
```

and runs the existing evaluation loop:

```python
for name, pipe in models.items():
    pipe.fit(X_train, y_train)
    preds = pipe.predict(X_test)
    results.append({
        "Model": name,
        "Accuracy": round(accuracy_score(y_test, preds), 3), ...
    })
```

Why is putting `KMeans` inside this supervised classifier benchmark conceptually wrong, even though `pipe.fit(X_train, y_train)` runs without crashing?

- [ ] **A.** `KMeans.fit` completely ignores `y_train`, and cluster IDs (`0`, `1`) are arbitrary unsupervised labels that need not correspond to `"no churn"` (`0`) vs `"churn"` (`1`) (they could even be inverted!).
- [ ] **B.** `KMeans` refuses to accept `OneHotEncoder` outputs inside a `Pipeline`.
- [ ] **C.** `KMeans.predict(X_test)` returns continuous probabilities between `0.0` and `1.0` instead of integers.
- [ ] **D.** `accuracy_score` crashes whenever predictions come from `sklearn.cluster`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Unsupervised clustering does not learn from `y_train`; its `0/1` cluster assignments have arbitrary label parity and do not optimize churn classification.
- **Option B (Incorrect):** `OneHotEncoder` outputs numeric arrays that `KMeans` technically accepts without crashing.
- **Option C (Incorrect):** `KMeans.predict` returns integer cluster indices (`0, 1, ...`), not probabilities.
- **Option D (Incorrect):** `accuracy_score` compares integer arrays regardless of which estimator produced them.

</details>

---

### 95. Question

In `Notes1.md`, look at the two lines for inspecting a fitted `LinearRegression`:

```python
model = LinearRegression()
model.fit(X_train, y_train)
print(model.coef_, model.intercept_)
```

Suppose `X_train` has 3 columns (`age`, `salary`, `experience`) and the output is `[0.5, 0.002, 1.8] -4.5`.

What is the fitted linear regression prediction equation, and what are the exact lengths of `model.coef_` and `model.intercept_`?

- [ ] **A.** `y_hat = 0.5·age + 0.002·salary + 1.8·experience - 4.5`; `model.coef_` has length `3` (one slope per feature), and `model.intercept_` is a scalar float (`-4.5`).
- [ ] **B.** `y_hat = -4.5·age + 0.5·salary + 0.002·experience + 1.8`; `model.coef_` has length `1`.
- [ ] **C.** `y_hat = 0.5·age + 0.002·salary + 1.8·experience + 4.5`; `model.intercept_` has length `3`.
- [ ] **D.** `model.coef_` includes `intercept_` as its 4th element, so `len(model.coef_) == 4`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `coef_` stores the 3 feature slopes in column order, and `intercept_` stores the single constant offset `-4.5`.
- **Option B (Incorrect):** `-4.5` is the intercept `c`, not the coefficient on `age`.
- **Option C (Incorrect):** The intercept is `-4.5`, not `+4.5`, and for single-target regression it is a single scalar.
- **Option D (Incorrect):** `coef_` and `intercept_` are stored separately (`len(coef_) == 3`).

</details>

---

### 96. Question

An analyst writes the following code to find the best `K` on `X_scaler`, intending to store both `K` and its Silhouette score:

```python
sil_scores = {}
for k in range(2, 7):
    km = KMeans(n_clusters=k, random_state=42, n_init=10)
    labels = km.fit_predict(X_scaler)
    sil_scores[k] = round(silhouette_score(X_scaler, labels), 3)
```

Using the notebook's Silhouette values (`2: 0.608`, `3: 0.539`, `4: 0.456`, `5: 0.352`, `6: 0.287`, `7: 0.317`), **how many entries are in `sil_scores`, and what does `max(sil_scores, key=sil_scores.get)` return?**

- [ ] **A.** `5` entries (`2` to `6`), and `max(...)` returns `2`.
- [ ] **B.** `6` entries (`2` to `7`), and `max(...)` returns `2`.
- [ ] **C.** `5` entries (`2` to `6`), and `max(...)` returns `0.608`.
- [ ] **D.** `6` entries (`2` to `7`), and `max(...)` returns `6`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `range(2, 7)` iterates over `2, 3, 4, 5, 6` (5 items, stopping before `7`). `max(dict, key=dict.get)` returns the *key* (`2`) whose value (`0.608`) is largest.
- **Option B (Incorrect):** `range(2, 7)` excludes `7`.
- **Option C (Incorrect):** `max(sil_scores, key=sil_scores.get)` iterates over dictionary keys and returns the winning key (`2`), not the value (`0.608`).
- **Option D (Incorrect):** `range(2, 7)` has 5 items, and `6` has the *lowest* score (`0.287`).

</details>

---

### 97. Question

Suppose a user runs `KMeans(n_clusters=3, random_state=42, n_init=10)` on `X_scaler` (`shape = (36, 4)`).

What is the exact shape of `kmeans.cluster_centers_` and `kmeans.labels_` after `.fit(X_scaler)` completes?

- [ ] **A.** `cluster_centers_.shape == (3, 4)` and `labels_.shape == (36,)`
- [ ] **B.** `cluster_centers_.shape == (4, 3)` and `labels_.shape == (3,)`
- [ ] **C.** `cluster_centers_.shape == (36, 3)` and `labels_.shape == (36, 4)`
- [ ] **D.** `cluster_centers_.shape == (3, 5)` and `labels_.shape == (36,)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** There are `K = 3` centroids, each having `m = 4` coordinates (`(3, 4)`), and `n = 36` observations each receiving 1 integer label (`(36,)`).
- **Option B (Incorrect):** Rows represent clusters (`3`) and columns represent features (`4`), and `labels_` has one entry per sample (`36`).
- **Option C (Incorrect):** Centroids have one row per cluster (`3`), not per sample (`36`).
- **Option D (Incorrect):** `customer_id` was excluded from `X_scaler`, so there are `4` features, not `5`.

</details>

---

### 98. Question

Look at the `Pre-Read.md` Section B code:

```python
X = df[["annual_spend", "purchase_frequency_per_month", "avg_basket_value", "loyalty_years"]]
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)
print(X_scaled[:2].round(3))
```

Suppose instead you run `print(X_scaled.mean(axis=0).round(6))` and `print(X_scaled.std(axis=0).round(6))` right after `fit_transform(X)`.

What output will be printed?

- [ ] **A.** Means `[0. 0. 0. 0.]` and standard deviations `[1. 1. 1. 1.]`
- [ ] **B.** Means `[1. 1. 1. 1.]` and standard deviations `[0. 0. 0. 0.]`
- [ ] **C.** Means `[0.5 0.5 0.5 0.5]` and standard deviations `[0.5 0.5 0.5 0.5]`
- [ ] **D.** Means equal to the raw column means and standard deviations `[1. 1. 1. 1.]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `StandardScaler` centers every column to mean `0` and scales every column to population standard deviation `1` (`axis=0` computes across rows per column).
- **Option B (Incorrect):** Mean and standard deviation are swapped here.
- **Option C (Incorrect):** `StandardScaler` does not center at `0.5`.
- **Option D (Incorrect):** Subtracting the mean forces each column mean to `0`, not the raw mean.

</details>

---

### 99. Question

Consider a dataset with `1,000` rows split using `train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)`, where `y` has `160` positive (`1`) rows and `840` negative (`0`) rows.

How many positive (`1`) rows are placed into `y_test`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `40`

#### Explanations:
- **Step 1:** `test_size = 0.25` sends `25%` of `1,000 = 250` rows to the test set.
- **Step 2:** Because `stratify=y` preserves the positive class proportion (`160 / 1000 = 0.16` or `16%`), the test set receives `0.25 × 160 = 40` positive (`1`) rows (and `0.25 × 840 = 210` negative rows).

</details>

---

### 100. Question

In Cell 25 of `24.2 - Clustering (Part 2).ipynb`, `RandomForestClassifier` achieves:

```rust
Accuracy = 0.889, Precision = 0.80, Recall = 1.00, F1 = 0.889
```

And `DecisionTreeClassifier` achieves:

```rust
Accuracy = 0.778, Precision = 0.75, Recall = 0.75, F1 = 0.750
```

Verify the mathematical relationship between Precision, Recall, and F1-score for both models:

- [ ] **A.** For Random Forest: `2 × 0.80 × 1.00 / (0.80 + 1.00) = 1.60 / 1.80 = 0.8889 ≈ 0.889`; for Decision Tree: `2 × 0.75 × 0.75 / (0.75 + 0.75) = 0.750`.
- [ ] **B.** For Random Forest: `(0.80 + 1.00) / 2 = 0.900`, so `0.889` must be rounded down from `0.900`.
- [ ] **C.** F1-score always equals `Accuracy` for every classifier on any dataset.
- [ ] **D.** Decision Tree's F1 equals `0.750` because `Accuracy` (`0.778`) minus `0.028` defines F1.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** F1 is the harmonic mean `2PR / (P + R)`. Both `1.60 / 1.80 = 0.8888... → 0.889` and `2(0.5625)/1.5 = 0.750` match the notebook output exactly.
- **Option B (Incorrect):** `(P + R) / 2` is the arithmetic mean, not F1.
- **Option C (Incorrect):** F1 equals `0.889` here only by coincidence of the specific confusion matrix (`TP=4, TN=4, FP=1, FN=0`); generally Accuracy and F1 differ (as seen right below it on Decision Tree: `0.778` vs `0.750`).
- **Option D (Incorrect):** F1 is never computed by subtracting from Accuracy.

</details>

---
### 101. Question

Two scaled customer points in 2D feature space sit at coordinates `(3, 4)` and `(9, 12)`.

Compute the Euclidean distance `√((x₂ - x₁)² + (y₂ - y₁)²)` between these two points. (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `10`

#### Explanations:
- **Step 1:** Compute coordinate differences: `x₂ - x₁ = 9 - 3 = 6` and `y₂ - y₁ = 12 - 4 = 8`.
- **Step 2:** Square and sum: `6² + 8² = 36 + 64 = 100`.
- **Step 3:** Take the square root: `√100 = 10`.

</details>

---

### 102. Question

A data point `X` belongs to Cluster 1 and has an average intra-cluster distance `a = 1.5`. Its average distances to Cluster 2 and Cluster 3 are `4.5` and `3.0`, respectively.

What is the Silhouette score `s(X) = (b - a) / max(a, b)` for point `X`? (Enter a decimal number rounded to 2 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `0.50`

#### Explanations:
- **Step 1:** Find `b`, the average distance to the nearest *other* cluster: `min(4.5, 3.0) = 3.0`.
- **Step 2:** Apply the Silhouette formula: `s(X) = (b - a) / max(a, b) = (3.0 - 1.5) / max(1.5, 3.0) = 1.5 / 3.0 = 0.50`.

</details>

---

### 103. Question

A boundary observation in Cluster 0 has an average intra-cluster distance `a = 3.2` and an average distance to its nearest neighboring cluster `b = 2.4`.

What is the Silhouette score `s(X)` for this observation?

- [ ] **A.** `+0.25`
- [ ] **B.** `-0.25`
- [ ] **C.** `-0.33`
- [ ] **D.** `0.00`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Because `a > b`, `b - a = 2.4 - 3.2 = -0.8` is negative, not positive.
- **Option B (Correct):** `s(X) = (2.4 - 3.2) / max(3.2, 2.4) = -0.8 / 3.2 = -0.25`.
- **Option C (Incorrect):** Dividing by `b = 2.4` instead of `max(a, b) = 3.2` gives `-0.33`, which violates the denominator rule.
- **Option D (Incorrect):** `s(X) = 0` only when `a = b`.

</details>

---

### 104. Question

Four points assigned to Cluster 0 lie at `(2, 4)`, `(4, 8)`, `(6, 6)`, and `(8, 10)`.

Which statements accurately give the recalculated centroid `μ₀` and the cluster's WCSS (`∑ ||xᵢ - μ₀||²`)?

- [ ] **A.** The recalculated centroid is `(5, 7)`.
- [ ] **B.** The sum of squared Euclidean distances from these four points to `(5, 7)` is `40`.
- [ ] **C.** The recalculated centroid is `(4, 6)`.
- [ ] **D.** Adding a fifth point exactly at `(5, 7)` leaves both the centroid `(5, 7)` and the cluster's WCSS (`40`) unchanged.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Mean x = `(2 + 4 + 6 + 8) / 4 = 20 / 4 = 5`; mean y = `(4 + 8 + 6 + 10) / 4 = 28 / 4 = 7`.
- **Option B (Correct):** Squared distances to `(5, 7)`: `(2-5)²+(4-7)² = 9+9 = 18`; `(4-5)²+(8-7)² = 1+1 = 2`; `(6-5)²+(6-7)² = 1+1 = 2`; `(8-5)²+(10-7)² = 9+9 = 18`. Total WCSS = `18 + 2 + 2 + 18 = 40`.
- **Option C (Incorrect):** `(4, 6)` is not the arithmetic mean of those four points.
- **Option D (Correct):** A point sitting directly on the existing mean `(5, 7)` keeps the mean `(5, 7)` and contributes `0² + 0² = 0` to WCSS.

</details>

---

### 105. Question

A 2-cluster K-Means partition has:
- Cluster 0 points: `(0, 0)` and `(2, 0)`
- Cluster 1 points: `(6, 4)` and `(6, 8)`

Compute the total WCSS (`inertia_`) across both clusters after recalculating both centroids. (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `10`

#### Explanations:
- **Step 1:** Cluster 0 centroid = `((0+2)/2, (0+0)/2) = (1, 0)`. Squared distances: `((0-1)² + 0²) + ((2-1)² + 0²) = 1 + 1 = 2`.
- **Step 2:** Cluster 1 centroid = `((6+6)/2, (4+8)/2) = (6, 6)`. Squared distances: `(0² + (4-6)²) + (0² + (8-6)²) = 4 + 4 = 8`.
- **Step 3:** Total WCSS (`inertia_`) = `2 + 8 = 10`.

</details>

---

### 106. Question

A single numeric column has values `[10, 20, 30, 40]`. You transform it with Scikit-Learn's `StandardScaler` (`z = (x - μ) / σ`, using population standard deviation `σ = √(∑(xᵢ - μ)² / n)`).

Which statements about the standardized array are correct?

- [ ] **A.** The column mean `μ` is `25` and the population standard deviation `σ` is `√125 ≈ 11.1803`.
- [ ] **B.** The value `40` transforms to `+1.3416` (rounded to 4 decimal places).
- [ ] **C.** The value `10` transforms to `-1.3416`, matching `+1.3416` in magnitude because `10` and `40` are symmetric around `μ = 25`.
- [ ] **D.** The transformed values all lie inside `[0, 1]`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `μ = (10+20+30+40)/4 = 25`. Squared deviations: `(-15)² + (-5)² + 5² + 15² = 225 + 25 + 25 + 225 = 500`. Variance = `500 / 4 = 125`, so `σ = √125 ≈ 11.1803`.
- **Option B (Correct):** `(40 - 25) / √125 = 15 / 11.18034 ≈ 1.3416`.
- **Option C (Correct):** `(10 - 25) / √125 ≈ -1.3416`.
- **Option D (Incorrect):** `[0, 1]` bounds belong to `MinMaxScaler`; `StandardScaler` produces `-1.3416` and `+1.3416` outside `[-1, 1]`.

</details>

---

### 107. Question

A fitted K-Means model (`K = 3`) has learned centroids at `C0 = (1, 2)`, `C1 = (6, 9)`, and `C2 = (2, 8)` in scaled 2D space. A new observation arrives at scaled coordinates `x_new = (3, 5)`.

Which cluster is `x_new` assigned to, and what are its exact distances to all three centroids?

- [ ] **A.** Assigned to `C2`: `d(x_new, C0) = √13 ≈ 3.61`, `d(x_new, C1) = 5.00`, `d(x_new, C2) = √10 ≈ 3.16`.
- [ ] **B.** Assigned to `C0`: `d(x_new, C0) = 3.00`, `d(x_new, C1) = 5.00`, `d(x_new, C2) = 4.00`.
- [ ] **C.** Assigned to `C1`: `d(x_new, C1) = √7 ≈ 2.65` is smallest.
- [ ] **D.** Cannot be assigned without re-running `KMeans.fit` on the entire dataset plus `x_new`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):**
  - `d(C0) = √((3-1)² + (5-2)²) = √(4 + 9) = √13 ≈ 3.606`
  - `d(C1) = √((3-6)² + (5-9)²) = √(9 + 16) = √25 = 5.000`
  - `d(C2) = √((3-2)² + (5-8)²) = √(1 + 9) = √10 ≈ 3.162`
  The smallest distance is `√10` (`C2`).
- **Option B (Incorrect):** `√(2² + 3²) = √13 ≠ 3.00`.
- **Option C (Incorrect):** `C1` is farthest (`5.00`), not closest.
- **Option D (Incorrect):** Prediction assigns a new point directly to the nearest existing centroid without refitting.

</details>

---

### 108. Question

Look at the notebook's Elbow Method inertia sequence from Cell 14:

```rust
K=2: 40.94
K=3: 20.81
K=4: 17.49
K=5: 14.96
K=6: 12.89
K=7: 11.11
```

Calculate the absolute inertia drop from `K = 2` to `K = 3`. (Enter a number rounded to 2 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `20.13`

#### Explanations:
- **Step 1:** Subtract `WCSS(K=3)` from `WCSS(K=2)`: `40.94 - 20.81 = 20.13` (a `49.17%` reduction!).
- **Step 2:** Notice how every subsequent step drops by at most `3.32` (`20.81 - 17.49`), confirming the sharp elbow at `K = 3`.

</details>

---

### 109. Question

Using the heart disease Logistic Regression model from `Notes2.md`:

```rust
z = -1.0 + 2.0 × BMI + 0.5 × Age - 0.5 × HDL
risk = 1 / (1 + e⁻ᶻ)
```

For a patient with standardized inputs `BMI = 1.0`, `Age = 2.0`, `HDL = 4.0`, **what is the predicted heart disease probability `risk`? (Enter a decimal number rounded to 2 decimal places)**

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `0.50`

#### Explanations:
- **Step 1:** Compute log-odds `z = -1.0 + 2.0(1.0) + 0.5(2.0) - 0.5(4.0) = -1.0 + 2.0 + 1.0 - 2.0 = 0.0`.
- **Step 2:** Apply sigmoid: `risk = 1 / (1 + e⁰) = 1 / (1 + 1) = 0.50`.

</details>

---

### 110. Question

Consider a churn Logistic Regression equation with `intercept = -0.5` and scaled coefficients from `Pre-Read.md` (`cat__contract_type_month-to-month = +1.503`, `num__tenure_months = -1.194`, `num__support_tickets = +0.914`), with all other features at `0`.

For a customer on a month-to-month contract (`1`) with standardized `tenure_months = 0.5` and standardized `support_tickets = 2.0`, **which statements are correct?**

- [ ] **A.** The linear combination `z` equals `2.234`.
- [ ] **B.** Because `z > 0`, the predicted churn probability `1 / (1 + e⁻ᶻ)` exceeds `0.50` (specifically `≈ 0.903`).
- [ ] **C.** Dropping `support_tickets` from `2.0` down to `0.0` would reduce `z` by `1.828`.
- [ ] **D.** The predicted probability is below `0.20` because `tenure_months` has a negative coefficient.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `z = -0.5 + 1.503(1) - 1.194(0.5) + 0.914(2.0) = -0.5 + 1.503 - 0.597 + 1.828 = 2.234`.
- **Option B (Correct):** `1 / (1 + e⁻²·²³⁴) ≈ 1 / (1 + 0.1071) ≈ 0.9033 > 0.50`.
- **Option C (Correct):** `2.0 × 0.914 = 1.828` reduction in `z`.
- **Option D (Incorrect):** The positive contributions from month-to-month (`+1.503`) and support tickets (`+1.828`) outweigh tenure (`-0.597`).

</details>

---

### 111. Question

A dataset fed into a `ColumnTransformer` contains:
- `is_active`: 2 categories (`"Yes"`, `"No"`)
- `plan_tier`: 4 categories (`"Free"`, `"Basic"`, `"Pro"`, `"Enterprise"`)
- `region`: 3 categories (`"North"`, `"South"`, `"West"`)
- 5 numeric columns: `age`, `spend`, `tenure`, `tickets`, `logins`

Both `cat_cols` (`is_active`, `plan_tier`, `region`) use `OneHotEncoder(drop="if_binary")`, and `remainder="passthrough"` is set for the numeric columns.

How many total columns appear in the transformed output matrix? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `13`

#### Explanations:
- **Step 1:** `is_active` has 2 categories → `drop="if_binary"` produces `1` column.
- **Step 2:** `plan_tier` (4 categories) and `region` (3 categories) are non-binary → `4 + 3 = 7` columns.
- **Step 3:** The `5` numeric columns pass through unchanged → `1 + 7 + 5 = 13` total columns.

</details>

---

### 112. Question

Two customer records in 4D feature space (`annual_spend_k`, `purchase_frequency_per_month`, `avg_basket_value`, `loyalty_years`) are:
- Customer A: `(20, 4, 1500, 2)`
- Customer B: `(23, 8, 1500, 2)`

And a third customer is:
- Customer C: `(20, 4, 2000, 2)`

Compare the unscaled Euclidean distances `d(A, B)` and `d(A, C)` — what does this demonstrate?

- [ ] **A.** `d(A, B) = 5` and `d(A, C) = 500`: a moderate ₹500 basket difference inflates unscaled distance `100×` more than differing simultaneously by `₹3k` annual spend and `4` monthly purchases!
- [ ] **B.** `d(A, B) = 7` and `d(A, C) = 500`, because Euclidean distance adds absolute differences without squaring.
- [ ] **C.** `d(A, B) = 500` and `d(A, C) = 5`.
- [ ] **D.** Both `d(A, B)` and `d(A, C)` equal `5` because `avg_basket_value` is automatically divided by `100` in Euclidean distance.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `d(A, B) = √((23-20)² + (8-4)² + 0² + 0²) = √(9 + 16) = 5`. `d(A, C) = √(0² + 0² + (2000-1500)² + 0²) = 500`. This numerically proves why `StandardScaler` is mandatory before K-Means.
- **Option B (Incorrect):** `7` is the Manhattan distance `|3| + |4|` between A and B, not the Euclidean distance `5`.
- **Option C (Incorrect):** The two distances are swapped.
- **Option D (Incorrect):** Unscaled Euclidean distance applies no automatic unit division.

</details>

---

### 113. Question

Look at the `Pre-Read.md` Section C cluster profiling comparison between `K = 3` and `K = 2`:

```rust
K=3 cluster profile:
cluster 0: annual_spend=38404.6, freq=3.2, basket=2685.4, loyalty=4.7
cluster 1: annual_spend=15779.4, freq=8.9, basket=1053.1, loyalty=1.5
cluster 2: annual_spend=29836.4, freq=4.4, basket=1894.5, loyalty=3.2

K=2 cluster profile:
cluster2 0: annual_spend=16515.6, freq=8.7, basket=1064.5, loyalty=1.6
cluster2 1: annual_spend=34633.8, freq=3.7, basket=2351.3, loyalty=4.0
```

Which quantitative observations accurately explain why `K = 3` is preferred over `K = 2` despite `K = 2`'s higher Silhouette score (`0.564` vs `0.447`)?

- [ ] **A.** At `K = 2`, `cluster2 1` (`₹34,633.8`) merges `K = 3`'s Cluster 0 (`₹38,404.6`) and Cluster 2 (`₹29,836.4`), masking an `₹8,568.2` annual spend gap and a `₹790.9` basket-value gap.
- [ ] **B.** Across `K = 3`, Cluster 1 shops nearly `2.8×` more frequently (`8.9` vs `3.2` visits/month) than Cluster 0 while spending less than half per basket (`₹1,053.1` vs `₹2,685.4`).
- [ ] **C.** In `K = 2`, `cluster2 0` has an average annual spend higher than `cluster 2` in `K = 3`.
- [ ] **D.** All three clusters in `K = 3` represent distinct, actionable customer behaviors (high-spend/low-freq, mid-spend/mid-freq, low-spend/high-freq).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** `38404.6 - 29836.4 = 8568.2` and `2685.4 - 1894.5 = 790.9`, confirming `K = 2` collapses two commercially distinct groups.
- **Option B (Correct):** `8.9 / 3.2 = 2.78` and `1053.1 < 2685.4 / 2 = 1342.7`.
- **Option C (Incorrect):** `cluster2 0` (`16,515.6`) is far lower than `K = 3` Cluster 2 (`29,836.4`).
- **Option D (Correct):** Distinct behavioral separation across multiple metrics makes `K = 3` actionable.

</details>

---

### 114. Question

From Cell 17 of `24.2 - Clustering (Part 2).ipynb`:

```rust
cluster 0: annual_spend_k=26.40, avg_basket_value=1375.92
cluster 1: annual_spend_k=49.94, avg_basket_value=3898.18
cluster 2: annual_spend_k=15.18, avg_basket_value=541.33
```

Rounded to 2 decimal places, what is the ratio of Cluster 1's average basket value to Cluster 2's average basket value (`3898.18 / 541.33`)? (Enter a number rounded to 2 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `7.20`

#### Explanations:
- **Step 1:** Divide Cluster 1's average basket value by Cluster 2's: `3898.18 / 541.33 = 7.2011...`.
- **Step 2:** Rounded to 2 decimal places, Cluster 1's average basket is `7.20` times larger than Cluster 2's!

</details>

---

### 115. Question

A supervised classification dataset with `200` test observations yields the confusion matrix:
`TP = 30`, `FP = 10`, `FN = 10`, `TN = 150`.

Select every exact metric value computed from this confusion matrix.

- [ ] **A.** `Accuracy = 0.90`
- [ ] **B.** `Precision = 0.75`
- [ ] **C.** `Recall = 0.75`
- [ ] **D.** `F1-score = 0.85`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `Accuracy = (30 + 150) / 200 = 180 / 200 = 0.90`.
- **Option B (Correct):** `Precision = 30 / (30 + 10) = 30 / 40 = 0.75`.
- **Option C (Correct):** `Recall = 30 / (30 + 10) = 30 / 40 = 0.75`.
- **Option D (Incorrect):** When `Precision = 0.75` and `Recall = 0.75`, `F1 = 2(0.75)(0.75) / (0.75 + 0.75) = 0.75`, not `0.85`.

</details>

---

### 116. Question

In Cell 26 of `24.2 - Clustering (Part 2).ipynb`, the Random Forest feature importances are:

```rust
remainder__support_tickets: 0.2260
remainder__tenure_months: 0.1882
cat__contract_type_Monthly: 0.1836
remainder__monthly_spend: 0.1467
cat__used_mobile_app_Yes: 0.1329
remainder__age: 0.1226
```

What percentage of total splitting usefulness is accounted for by the top 3 features combined? (Enter a percentage rounded to 2 decimal places, e.g., 45.12)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `59.78`

#### Explanations:
- **Step 1:** Sum the top 3 feature importances: `0.2260 + 0.1882 + 0.1836 = 0.5978`.
- **Step 2:** Express as a percentage: `0.5978 × 100 = 59.78%` (i.e., `59.78`).

</details>

---

### 117. Question

Suppose a dataset contains four 2D points: `P1=(0, 0)`, `P2=(2, 0)`, `P3=(8, 0)`, and `P4=(10, 0)`. Initial centroids for `K = 2` are placed at `C0 = (1, 0)` and `C1 = (4, 0)`.

Trace one full iteration of K-Means (distance → assignment → centroid update) and select every correct statement.

- [ ] **A.** `P1=(0, 0)` and `P2=(2, 0)` are both closer to `C0=(1, 0)` (distances `1` and `1`) than to `C1=(4, 0)` (distances `4` and `2`), so both join Cluster 0.
- [ ] **B.** `P3=(8, 0)` is distance `7` from `C0` and distance `4` from `C1`, so `P3` and `P4` join Cluster 1.
- [ ] **C.** After recalculating centroids, `C0` stays at `(1, 0)` while `C1` shifts from `(4, 0)` to `(9, 0)`.
- [ ] **D.** In a second iteration using `(1, 0)` and `(9, 0)`, `P2=(2, 0)` switches from Cluster 0 to Cluster 1.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `|0-1| = 1 < |0-4| = 4`, and `|2-1| = 1 < |2-4| = 2`, so `{P1, P2}` assign to Cluster 0.
- **Option B (Correct):** `|8-4| = 4 < |8-1| = 7`, and `|10-4| = 6 < |10-1| = 9`, so `{P3, P4}` assign to Cluster 1.
- **Option C (Correct):** Mean of `{(0,0),(2,0)}` is `(1,0)`, and mean of `{(8,0),(10,0)}` is `(9,0)`.
- **Option D (Incorrect):** Against `(1,0)` and `(9,0)`, `P2=(2,0)` is distance `1` from `C0` vs `7` from `C1`, so no points switch and K-Means converges!

</details>

---

### 118. Question

Consider a 5-point dataset whose individual Silhouette scores are `[0.6, 0.4, 0.5, -0.1, 0.6]`.

What is the overall Silhouette score for this clustering? (Enter a decimal number rounded to 2 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `0.40`

#### Explanations:
- **Step 1:** Sum all 5 individual scores: `0.6 + 0.4 + 0.5 - 0.1 + 0.6 = 2.0`.
- **Step 2:** Divide by `n = 5`: `2.0 / 5 = 0.40`.

</details>

---

### 119. Question

Two points in 2D space are `A = (1, 2)` and `B = (5, 5)`.

Which statement accurately compares the Euclidean distance and Manhattan distance between `A` and `B`?

- [ ] **A.** Euclidean distance is `5`, and Manhattan distance is `7`.
- [ ] **B.** Euclidean distance is `7`, and Manhattan distance is `5`.
- [ ] **C.** Both Euclidean and Manhattan distances equal `5`.
- [ ] **D.** Euclidean distance is `25`, and Manhattan distance is `7`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `Δx = |5 - 1| = 4`, `Δy = |5 - 2| = 3`. Euclidean = `√(4² + 3²) = √25 = 5`; Manhattan = `4 + 3 = 7`.
- **Option B (Incorrect):** The two metrics are swapped here.
- **Option C (Incorrect):** Manhattan equals Euclidean only when points align strictly along a single axis (`Δx = 0` or `Δy = 0`).
- **Option D (Incorrect):** `25` is the squared Euclidean distance before taking the square root.

</details>

---

### 120. Question

Consider three customer points `(annual_spend, purchase_frequency)`:
- `A = (10000, 10)`
- `B = (10500, 2)`
- `C = (10000, 2)`

You want to know whether `C` is closer to `A` or `B`, both **before** and **after** applying Scikit-Learn's `StandardScaler` to these three rows.

Select every true statement about `d(A, C)` vs `d(B, C)`.

- [ ] **A.** Before scaling, `d(A, C) = 8` and `d(B, C) = 500`, so `C` looks `62.5×` closer to `A` than to `B` solely because `annual_spend` is measured in thousands.
- [ ] **B.** After `StandardScaler` fits on `[A, B, C]`, both `annual_spend` and `purchase_frequency` are scaled symmetrically, yielding `d_scaled(A, C) = d_scaled(B, C) ≈ 2.1213`.
- [ ] **C.** Even after `StandardScaler`, `d_scaled(B, C)` remains `500`.
- [ ] **D.** This example shows how unscaled Euclidean distance ignores behavioral differences in low-magnitude features like `purchase_frequency`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Unscaled `d(A, C) = |10 - 2| = 8` vs `d(B, C) = |10500 - 10000| = 500` (`500 / 8 = 62.5`).
- **Option B (Correct):** Each column has two equal values and one shifted value (`[10000, 10500, 10000]` and `[10, 2, 2]`), so after dividing by each column's population std, the standardized difference between the shifted row and `C` equals `√(0² + (3/√2)²) = √4.5 ≈ 2.1213` for both pairs!
- **Option C (Incorrect):** Scaling removes the raw unit magnitude difference.
- **Option D (Correct):** Without scaling, an 8-trip frequency gap (`2` vs `10`) is completely dwarfed by a `₹500` spend gap.

</details>

---

### 121. Question

A linear regression model `y = 10·x₁ - 2·x₂ - 0.7` is fitted with `LinearRegression()`.

What is the predicted value `y` when `x₁ = 3` and `x₂ = 4`? (Enter a decimal number rounded to 1 decimal place)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `21.3`

#### Explanations:
- **Step 1:** Substitute `x₁ = 3`, `x₂ = 4`: `y = 10(3) - 2(4) - 0.7 = 30 - 8 - 0.7`.
- **Step 2:** Compute result: `22 - 0.7 = 21.3`.

</details>

---

### 122. Question

Examine the five consecutive inertia drops in Cell 14 of `24.2 - Clustering (Part 2).ipynb`:

```rust
K=2 → 3: 40.94 → 20.81
K=3 → 4: 20.81 → 17.49
K=4 → 5: 17.49 → 14.96
K=5 → 6: 14.96 → 12.89
K=6 → 7: 12.89 → 11.11
```

Select every true quantitative comparison across these transitions.

- [ ] **A.** The drop from `K = 2` to `K = 3` (`20.13`, or `49.17%`) is more than `6×` larger in absolute value than the drop from `K = 3` to `K = 4` (`3.32`, or `15.95%`).
- [ ] **B.** Every step after `K = 3` reduces WCSS by less than `3.5` units (`3.32`, `2.53`, `2.07`, `1.78`).
- [ ] **C.** The total WCSS reduction across all four steps from `K = 3` to `K = 7` (`20.81 - 11.11 = 9.70`) is less than half of the single drop from `K = 2` to `K = 3` (`20.13`).
- [ ] **D.** WCSS increases between `K = 6` and `K = 7` because Silhouette rose from `0.287` to `0.317`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `20.13 / 3.32 ≈ 6.06 > 6`.
- **Option B (Correct):** The four post-elbow drops are `3.32`, `2.53`, `2.07`, and `1.78`, all under `3.5`.
- **Option C (Correct):** `9.70 < 20.13 / 2 = 10.065`.
- **Option D (Incorrect):** WCSS drops from `12.89` to `11.11` (`-1.78`); Silhouette is a separate metric and can tick up slightly even as WCSS continues decreasing.

</details>

---

### 123. Question

A dataset of `480` customers is split with `train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)`. Inside the 480 customers, `120` churned (`1`) and `360` did not churn (`0`). Next, a `ColumnTransformer` encodes 2 categorical columns (`contract_type` with 3 categories, `used_mobile_app` with 2 categories) using `OneHotEncoder(drop="if_binary")` and passes through 4 numeric columns (`remainder="passthrough"`).

Select every exact shape produced by this pipeline.

- [ ] **A.** `X_train.shape == (360, 6)` and `X_test.shape == (120, 6)`
- [ ] **B.** `y_test` contains exactly `30` churners (`1`) and `90` non-churners (`0`).
- [ ] **C.** `pre_plain.fit_transform(X_train).shape == (360, 8)`
- [ ] **D.** `pre_plain.transform(X_test).shape == (120, 6)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `0.75 × 480 = 360` train rows and `0.25 × 480 = 120` test rows, each with `6` raw input columns.
- **Option B (Correct):** Stratified split keeps `25%` of each class in `y_test`: `0.25 × 120 = 30` positives and `0.25 × 360 = 90` negatives.
- **Option C (Correct):** `3` (contract_type) + `1` (binary app) + `4` (passthrough numeric) = `8` transformed features across `360` train rows.
- **Option D (Incorrect):** `pre_plain.transform(X_test)` outputs the same `8` transformed columns as `X_train`, giving `(120, 8)`.

</details>

---

### 124. Question

Consider a 4-point Silhouette geometry:
- Cluster 0: `A = (0, 0)`, `B = (0, 2)`
- Cluster 1: `C = (4, 0)`, `D = (4, 2)`

Compute `a`, `b`, and the Silhouette score `s(A)` for point `A = (0, 0)`.

- [ ] **A.** `a = 2.0`, `b = (4 + √20) / 2 ≈ 4.236`, and `s(A) ≈ 0.528`.
- [ ] **B.** `a = 1.0`, `b = 4.0`, and `s(A) = 0.750`.
- [ ] **C.** `a = 2.0`, `b = 4.0`, and `s(A) = 0.500`.
- [ ] **D.** `a = 0.0`, `b = 2.0`, and `s(A) = 1.000`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Inside Cluster 0, the only other point is `B=(0, 2)`, so `a = d(A, B) = 2.0`. In Cluster 1, `d(A, C) = 4.0` and `d(A, D) = √(4² + 2²) = √20 ≈ 4.4721`, so `b = (4.0 + 4.4721) / 2 ≈ 4.2361`. Thus `s(A) = (4.2361 - 2.0) / 4.2361 ≈ 0.5279 ≈ 0.528`.
- **Option B (Incorrect):** `a` is the average distance to *other* points in Cluster 0 (`B` alone, distance `2`), not divided by `2` to include distance `0` to `A` itself, and `b` averages distances to *both* `C` and `D`.
- **Option C (Incorrect):** `b` must average distances to all points in Cluster 1 (`C` and `D`), not just the closest single point `C`.
- **Option D (Incorrect):** `a` excludes self-distance `d(A, A)`.

</details>

---

### 125. Question

Synthesizing the entire Module 2 capstone session (`24.2 - Clustering (Part 2)`): suppose a consumer company wants to both **segment** 2,000 unlabeled shoppers and **predict** future churn for 1,500 labeled accounts using 3 classifiers (`LogisticRegression`, `DecisionTreeClassifier`, `RandomForestClassifier`).

Select every architecturally sound decision across both pipelines.

- [ ] **A.** For segmentation, drop `customer_id`, one-hot encode any categorical attributes, scale numeric features with `StandardScaler`, fit `KMeans` on the full preprocessed table without `train_test_split`, and reconcile Elbow WCSS with Silhouette via business-driven cluster profiling.
- [ ] **B.** For churn prediction, perform `train_test_split(..., stratify=y)` first, use `pre_scaled` (with `StandardScaler`) in the `LogisticRegression` pipeline and `pre_plain` (`remainder="passthrough"`) in tree-based pipelines, and evaluate Precision, Recall, and F1 alongside Accuracy.
- [ ] **C.** Use Logistic Regression's signed coefficients (on scaled features), Decision Tree's `export_text` paths, and Random Forest's `feature_importances_` to translate model behavior into actionable business interventions—without mistaking Lasso/Ridge penalties for feature importance.
- [ ] **D.** Use `KMeans(n_clusters=2)` as a drop-in replacement for `LogisticRegression` on `y_churn` because binary clustering automatically optimizes Recall and F1.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Accurately summarizes the unsupervised clustering pipeline from `Pre-Read.md`, `Notes2.md`, and the notebook.
- **Option B (Correct):** Accurately summarizes the supervised classifier comparison pipeline (`ColumnTransformer` + `Pipeline` + balanced evaluation metrics).
- **Option C (Correct):** Accurately summarizes explainability across all three classifiers and avoids the regularization-vs-importance misconception.
- **Option D (Incorrect):** Unsupervised K-Means does not use target labels `y_churn` or optimize supervised classification metrics like Recall/F1.

</details>

---
