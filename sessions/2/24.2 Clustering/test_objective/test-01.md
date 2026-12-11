# Clustering Objective Test — Set 01

**Focus:** Unsupervised Learning Fundamentals & Clustering vs. Supervised Tasks (Questions 1–10)

---

### 1. Question

An e-commerce analytics team exports a table of 15,000 shoppers containing three columns: `avg_order_value`, `visits_per_month`, and `return_rate`. There is no column indicating whether a shopper converted, churned, or belongs to a predefined tier. The team wants to discover natural shopper personas to tailor email campaigns.

Which machine learning paradigm best fits this problem?

- [ ] **A.** Supervised binary classification, because each shopper will eventually be placed into a discrete persona bucket.
- [ ] **B.** Multiple linear regression, because all three available columns are continuous numeric measurements.
- [ ] **C.** Unsupervised clustering, because the dataset has no target variable and the goal is to discover hidden groups from feature similarity.
- [ ] **D.** Deep learning with a convolutional neural network (CNN), because discovering visual shopper personas requires image-style filters.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Classification is a supervised task that requires labeled training examples (a target column `y`) to learn decision boundaries. Here, no labels exist in advance; the group identities must be discovered directly from the feature space.
- **Option B (Incorrect):** Regression is also supervised and predicts a continuous target variable. Having continuous input columns does not make a task regression when there is no target column to predict.
- **Option C (Correct):** An `n × m` table without a target variable is an unsupervised learning setup. Grouping similar observations into natural segments without predefined labels is the exact definition of clustering (also called segmentation).
- **Option D (Incorrect):** CNNs are deep learning architectures designed primarily for grid-like data such as images, not standard tabular customer segmentation. Standard clustering algorithms include K-Means, DBSCAN, and Gaussian Mixture Models (GMM).

</details>

---

### 2. Question

A business stakeholder looks at the output of a trained K-Means model and a trained Logistic Regression model. Both models appended an integer column (`0`, `1`, or `2`) to the customer DataFrame. The stakeholder asks why K-Means is not considered a classification algorithm since both assign discrete group labels.

What is the fundamental distinction between clustering and classification?

- [ ] **A.** Classification only works on two classes (`0` and `1`), whereas clustering can produce three or more groups.
- [ ] **B.** Classification learns from known ground-truth labels during training, whereas clustering discovers group structure solely from input features without ground-truth labels.
- [ ] **C.** Clustering requires categorical features only, whereas classification requires scaled continuous features only.
- [ ] **D.** Classification outputs probabilities for every row, whereas clustering can never assign a new unseen observation to a group.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Multi-class classification easily handles three or more classes (e.g., multinomial logistic regression, decision trees, random forests). The number of groups does not separate clustering from classification.
- **Option B (Correct):** The defining boundary is supervision. Classification uses labeled `(X, y)` pairs to learn a mapping to known classes. Clustering receives only `X` and groups points based on similarity or distance without ever seeing ground-truth labels.
- **Option C (Incorrect):** Both clustering and classification routinely work with numeric features (and encoded categorical features). In fact, K-Means specifically relies on numeric distances.
- **Option D (Incorrect):** A fitted K-Means model can easily assign new unseen observations via `.predict(X_new)` by finding the nearest learned centroid.

</details>

---

### 3. Question

A junior data analyst is setting up a K-Means customer segmentation workflow and writes the following checklist before coding:

1. Load the unlabeled customer dataset `X`.
2. Split `X` into 80% training and 20% test sets to evaluate test accuracy.
3. Scale numeric columns with `StandardScaler`.
4. Fit `KMeans` and profile the resulting clusters.

Which step in this checklist is conceptually inappropriate for standard unsupervised clustering, and why?

- [ ] **A.** Step 1 — clustering requires at least one labeled target column in `X` before loading.
- [ ] **B.** Step 3 — `StandardScaler` should only be applied to supervised models like linear regression.
- [ ] **C.** Step 4 — profiling clusters after fitting leaks information back into the model.
- [ ] **D.** Step 2 — clustering has no ground-truth labels to compute test accuracy against, so the entire scaled dataset is typically passed to the clustering model.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **D**

#### Explanations:
- **Option A (Incorrect):** Unsupervised clustering explicitly operates on unlabeled feature matrices `X`; requiring a target column contradicts the premise of unsupervised learning.
- **Option B (Incorrect):** Distance-based clustering algorithms like K-Means critically require feature scaling (such as `StandardScaler`) so large-scale variables do not dominate Euclidean distance.
- **Option C (Incorrect):** Profiling cluster averages after fitting is an essential interpretation step used to name segments and validate business usefulness; it does not leak data into training.
- **Option D (Correct):** In standard exploratory clustering, there is no `y_test` ground truth to measure accuracy against. Instead of a supervised train/test accuracy split, the full scaled dataset is clustered and assessed with internal metrics (WCSS, silhouette score) and domain profiling.

</details>

---

### 4. Question

A data science team is shortlisting candidate algorithms for an unlabeled geographic store-segmentation project.

Which two algorithms from the list below belong to the clustering family?

- [ ] **A.** DBSCAN (Density-Based Spatial Clustering of Applications with Noise)
- [ ] **B.** Ridge Regression
- [ ] **C.** GMM (Gaussian Mixture Models)
- [ ] **D.** Convolutional Neural Network (CNN)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C**

#### Explanations:
- **Option A (Correct):** DBSCAN is a classic density-based unsupervised clustering algorithm that groups closely packed points and marks isolated points in low-density regions as outliers/noise.
- **Option B (Incorrect):** Ridge Regression is a regularized supervised linear regression algorithm used to predict a continuous target `y` while shrinking coefficients with an L2 penalty.
- **Option C (Correct):** Gaussian Mixture Models (GMM) are probabilistic unsupervised clustering models that assume data points are generated from a mixture of Gaussian distributions and assign soft cluster membership probabilities.
- **Option D (Incorrect):** A CNN is a deep learning architecture primarily used for supervised vision and spatial representation tasks, not a tabular clustering algorithm.

</details>

---

### 5. Question

An analyst prepares a retail dataset for K-Means customer segmentation. The table schema is shown below:

| Column | Type | Sample Values | Notes |
| :--- | :--- | :--- | :--- |
| `customer_id` | Integer | `10041`, `10042`, `10043` | Auto-increment database primary key |
| `annual_spend` | Float | `42500.0`, `18200.0` | Total yearly spend |
| `purchase_freq` | Integer | `14`, `5`, `22` | Orders per year |
| `avg_basket` | Float | `3035.7`, `3640.0` | Average order size |

Which column should be excluded before scaling and fitting K-Means, and why?

- [ ] **A.** `customer_id`, because arbitrary identifier numbers carry no behavioral meaning and would distort Euclidean distances between customers.
- [ ] **B.** `purchase_freq`, because integer counts cannot be combined with floating-point columns in K-Means.
- [ ] **C.** `avg_basket`, because it is always mathematically identical to `annual_spend`.
- [ ] **D.** None of them — keeping every column guarantees the centroids capture maximum information.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `customer_id` is an arbitrary database key. Including it in distance calculations makes K-Means treat customers with nearby ID numbers (e.g., `10041` and `10042`) as behaviorally similar, corrupting the clusters. It should be dropped from `X` (though retained separately to map labels back to customers).
- **Option B (Incorrect):** Integer count features like `purchase_freq` are valid numeric behavioral variables and combine seamlessly with floats after standardization.
- **Option C (Incorrect):** `avg_basket` (`annual_spend / purchase_freq`) is not mathematically identical to `annual_spend`; two customers with the same annual spend can have very different basket sizes and purchase frequencies.
- **Option D (Incorrect):** Feeding arbitrary ID columns into distance-based algorithms adds pure noise and degrades cluster quality.

</details>

---

### 6. Question

An ML instructor draws a side-by-side comparison between supervised learning and unsupervised clustering on a whiteboard.

Which two statements accurately describe unsupervised clustering?

- [ ] **A.** The training data consists of paired inputs and targets `(X, y)`, where `y` guides every iteration of centroid updates.
- [ ] **B.** The input data is simply an `n × m` feature matrix `X` with `n` observations, `m` features, and no target vector `y`.
- [ ] **C.** Model quality is measured primarily by computing test-set F1 score and ROC-AUC against ground-truth labels.
- [ ] **D.** Cluster quality is evaluated using internal structure metrics (such as WCSS and silhouette score) alongside domain interpretability.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B, D**

#### Explanations:
- **Option A (Incorrect):** Having a target vector `y` that guides parameter updates defines supervised learning, not unsupervised clustering.
- **Option B (Correct):** Unsupervised clustering takes only an `n × m` feature table `X` (where `n` is the number of rows/observations and `m` is the number of variables) with no target column.
- **Option C (Incorrect):** F1 score and ROC-AUC require true class labels (`y_true`) to compute TP, FP, TN, and FN, which do not exist in unsupervised clustering.
- **Option D (Correct):** Because there are no ground-truth labels, clustering relies on internal geometric metrics—such as Within-Cluster Sum of Squares (WCSS / inertia) and Silhouette Score—combined with business/domain validation of the resulting segments.

</details>

---

### 7. Question

A hospital analytics team is scoping three separate machine learning initiatives summarized below:

| Project | Available Data | Goal |
| :--- | :--- | :--- |
| Project 1 | Patient lab metrics + `readmitted_30d` (`0` or `1`) | Predict whether a discharged patient will be readmitted |
| Project 2 | Patient lab metrics + `length_of_stay_days` (continuous) | Predict exact hospital stay duration in days |
| Project 3 | Patient lab metrics only (no outcome column) | Discover distinct clinical risk profiles among patients |

Which mapping correctly matches each project to its machine learning task?

- [ ] **A.** Project 1: Clustering, Project 2: Classification, Project 3: Regression
- [ ] **B.** Project 1: Regression, Project 2: Clustering, Project 3: Classification
- [ ] **C.** Project 1: Classification, Project 2: Regression, Project 3: Clustering
- [ ] **D.** Project 1: Classification, Project 2: Classification, Project 3: Regression

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Project 1 has a labeled binary target (`0`/`1`), which is classification, not clustering. Project 2 predicts a continuous numeric target, which is regression.
- **Option B (Incorrect):** Predicting a binary outcome (`0`/`1`) is classification rather than regression, and Project 3 lacks a target column so it cannot be classification.
- **Option C (Correct):** Project 1 predicts a discrete labeled binary class (Supervised Classification). Project 2 predicts a continuous numeric outcome (Supervised Regression). Project 3 groups unlabeled observations by similarity (Unsupervised Clustering).
- **Option D (Incorrect):** Project 2 has a continuous numeric target (days), which is regression, and Project 3 has no target variable at all.

</details>

---

### 8. Question

A newly hired business analyst argues: *"Our bank dataset only has two numeric columns—`annual_salary` and `loan_value`—both measured in continuous currency amounts. Therefore, we must use regression rather than clustering."*

Why is this reasoning flawed?

- [ ] **A.** The distinction between regression and clustering depends on whether a labeled target variable exists to predict, not on whether the input columns are continuous numbers.
- [ ] **B.** Regression can only be used when there are at least five numeric columns, whereas two columns always require clustering.
- [ ] **C.** Clustering only works when the columns are measured in different currencies or units.
- [ ] **D.** Continuous variables cannot be plotted on a scatter plot for regression analysis.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Regression requires a designated continuous target variable `y` to predict from inputs `X`. If the analyst wants to group customers using both `annual_salary` and `loan_value` with no target variable to predict, the task is unsupervised clustering—even though every column is continuous.
- **Option B (Incorrect):** Simple linear regression works with just a single input feature (`m = 1`), and clustering works with two or many features. Column count does not dictate the paradigm.
- **Option C (Incorrect):** In fact, clustering works best when numeric columns are scaled to a common unitless scale (e.g., via `StandardScaler`), not mixed raw units.
- **Option D (Incorrect):** Two continuous variables are routinely plotted on scatter plots for both simple regression and 2D clustering visualization.

</details>

---

### 9. Question

A data scientist fits K-Means with `n_clusters=3` on scaled customer spend and loyalty data:

```python
kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
df["cluster"] = kmeans.fit_predict(X_scaled)
print(df["cluster"].value_counts())
```

Output:

```rust
cluster
0    420
2    310
1    270
```

A marketing manager assumes that Cluster `2` must represent the highest-spending VIP customers and Cluster `0` the lowest-spending customers because `2 > 1 > 0`.

Why is the manager's assumption incorrect?

- [ ] **A.** K-Means always assigns Cluster `0` to the highest-spending customers and Cluster `2` to the lowest.
- [ ] **B.** The integer values `0`, `1`, and `2` represent predicted churn probabilities multiplied by 2.
- [ ] **C.** K-Means labels are sorted strictly by the number of customers in each cluster.
- [ ] **D.** Cluster numbers (`0`, `1`, `2`) are arbitrary nominal identifiers assigned during initialization; their business meaning can only be known by inspecting each cluster's feature profile.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **D**

#### Explanations:
- **Option A (Incorrect):** K-Means does not rank clusters from highest to lowest spend. Changing `random_state` can easily permute which physical group receives label `0`, `1`, or `2`.
- **Option B (Incorrect):** K-Means produces hard cluster assignments, not probabilities or scaled churn scores.
- **Option C (Incorrect):** Look at the counts (`0: 420`, `2: 310`, `1: 270`); label `2` has more members than label `1`, proving labels are not sorted by cluster size.
- **Option D (Correct):** Cluster IDs are purely nominal labels with no inherent numeric ordering (`2` is not "greater than" `0`). To interpret segments (e.g., VIP vs. budget), the analyst must compute summary statistics (such as mean spend, frequency, and basket size) per cluster.

</details>

---

### 10. Question

A product analytics team is deciding which business problems are well-suited to unsupervised clustering as a primary approach.

Which three scenarios are appropriate use cases for clustering?

- [ ] **A.** Segmenting retail shoppers into behavioral tiers using unlabeled purchase history for targeted promotions.
- [ ] **B.** Grouping regional delivery zones with similar traffic and order-density patterns to design logistics playbooks.
- [ ] **C.** Training an email spam filter on 50,000 messages explicitly labeled by users as `spam` or `not_spam`.
- [ ] **D.** Grouping corporate credit accounts by unlabeled transaction ratios to surface unusual outlier clusters for audit review.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Customer segmentation on unlabeled behavioral features is the quintessential business application of clustering.
- **Option B (Correct):** Grouping geographic/operational zones by similarity when no predefined target exists is an ideal unsupervised clustering task.
- **Option C (Incorrect):** Because 50,000 emails have explicit `spam` / `not_spam` ground-truth labels, this is a classic supervised binary classification problem, not unsupervised clustering.
- **Option D (Correct):** Clustering unlabeled accounts by financial behavior helps discover natural peer groups and isolate unusual clusters or anomalies for further inspection.

</details>

---
