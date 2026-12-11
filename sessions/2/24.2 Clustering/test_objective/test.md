### 1. Question

A marketing analyst runs K-Means on raw customer data. Annual spend ranges from about 10,000 to 60,000, while loyalty years range from 1 to 8:

```python
X = df[["annual_spend", "loyalty_years"]]
kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
df["cluster"] = kmeans.fit_predict(X)
```

The three clusters split almost entirely on annual spend. Loyalty years seem to have no effect at all.

What is the most likely cause, and what fixes it?

### Options

- [ ] n_init is too low, so raising it above 10 will balance the two variables
- [ ] max_iter is too low, so raising it above 300 lets loyalty years matter
- [x] **The variables are on very different scales, so apply StandardScaler first** _(Correct Answer)_
- [ ] The data was not split, so a train/test split will let the clusters test

### Answer Explanation

- **A:** Wrong — n_init only controls how many random starting combinations are tried. More starts cannot stop a large-scale variable from dominating the distance.
- **B:** Wrong — max_iter (default 300) is a stopping limit for iterations. It has no effect on how much each variable contributes to the distance.
- **C (Correct):** Correct — annual spend is in thousands while loyalty years are single digits, so annual spend dominates the Euclidean distance. Bringing all variables to a common scale with StandardScaler before fitting fixes this.
- **D:** Wrong — clustering has no train/test split. With no labels there is nothing to test against, so the whole scaled data is passed to the model.

---

### 2. Question

An ML engineer is comparing logistic regression, a decision tree and a random forest for customer churn. Two preprocessors are ready: `pre_scaled` one-hot encodes the categorical columns and standard-scales the numeric columns; `pre_plain` one-hot encodes the categorical columns and passes the numeric columns through unscaled.

Which preprocessor assignment should the engineer use in the three pipelines?

### Options

- [x] **pre_scaled for logistic regression, pre_plain for both tree-based models** _(Correct Answer)_
- [ ] pre_scaled for all three models, since every model here needs scaling
- [ ] pre_plain for logistic regression, pre_scaled for both tree-based models
- [ ] pre_plain for all three models, since one-hot encoding alone is enough

### Answer Explanation

- **A (Correct):** Correct — logistic regression relies on derivatives during optimisation, so it needs scaled inputs. Decision trees and random forests split on threshold rules such as "X1 <= K", which scale does not affect, so pre_plain is enough for them.
- **B:** Wrong — scaling the tree-based models does no harm, but it is not needed. Their threshold splits are unaffected by scale.
- **C:** Wrong — this is reversed. Logistic regression is the model that needs scaling, while the tree models do not.
- **D:** Wrong — one-hot encoding is enough for the tree models, but logistic regression still needs its numeric columns standard-scaled.

---

### 3. Question

A marketing analyst at a bank is planning a credit card campaign. The analyst has a table of customers with only two columns, loan value and salary. There is no column that says which customers should get the offer. A scatter plot shows three visible groups of customers.

Which kind of machine learning task fits this setup?

### Options

- [ ] Supervised classification, since each customer will end up with a group label
- [ ] Regression, since the columns hold continuous values like salary and loan value
- [x] **Unsupervised clustering, since the table has no target variable to predict** _(Correct Answer)_
- [ ] Deep learning with a CNN, since the bank wants to detect the visible groups

### Answer Explanation

- **A:** Wrong — classification is supervised and needs a target variable to learn from. Here no such column exists, so the group labels must be discovered, not learned from examples.
- **B:** Wrong — regression is also supervised and predicts a numeric target. Continuous input columns do not make a task regression when there is nothing to predict.
- **C (Correct):** Correct — the data is just an n by m table with no target variable, which is unsupervised learning. Identifying groups in such data is clustering, also called segmentation.
- **D:** Wrong — a CNN is not a clustering algorithm. It belongs to deep learning. Clustering algorithms include K-Means, DBSCAN and GMM.

---

### 4. Question

A data scientist fits the following model on scaled customer data and reviews it with a teammate:

```python
kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
df["cluster"] = kmeans.fit_predict(X_scaled)
```

Which two statements about this code are correct?

### Options

- [ ] n_clusters=3 is a value that K-Means learns from the data during fitting
- [x] **random_state=42 keeps the cluster results reproducible across runs** _(Correct Answer)_
- [ ] Leaving init unset picks the starting centroids purely at random
- [x] **n_init=10 tries ten random starts and keeps the best of the results** _(Correct Answer)_

### Answer Explanation

- **A:** Wrong — K is a hyperparameter of clustering. Its right value is not known in advance and must be chosen, for example with the elbow graph or silhouette score.
- **B (Correct):** Correct — random_state=42 fixes the randomness, so rerunning the code gives the same clusters.
- **C:** Wrong — the default value of init is k-means++, which chooses better starting points automatically.
- **D (Correct):** Correct — random starting centroids can occasionally lead to different final clusters. n_init tries several starting combinations, here 10, and keeps the best result.

---

### 5. Question

A data science manager reviews two churn models trained on scaled inputs. Explainability matters here, because the business wants to know which variables drive churn and what action to take. The logistic regression equation is:

```rust
z = b0 + 1.6 * support_tickets - 1.1 * tenure_months + 0.4 * monthly_spend - 0.2 * age
churn_risk = 1 / (1 + e^(-z))
```

The random forest gives these feature importances:

| Feature               | Importance |
| :-------------------- | :--------- |
| support_tickets       | 0.31       |
| tenure_months         | 0.22       |
| contract_type         | 0.17       |
| monthly_spend         | 0.12       |
| used_mobile_app (yes) | 0.10       |
| age                   | 0.08       |

Which interpretations should the manager accept?

### Options

- [ ] The forest importances show how much each extra support ticket raises churn probability
- [x] **support_tickets matters most in the logistic model, as its coefficient has the largest magnitude** _(Correct Answer)_
- [ ] Ridge regularisation would remove a weak variable such as age from the model entirely
- [x] **A longer tenure lowers the churn risk, since tenure_months has a negative coefficient** _(Correct Answer)_

### Answer Explanation

- **A:** Wrong — for explainability, random forest feature importance ranks variables but does not quantify each variable's effect. Logistic regression is the model that quantifies effects through its coefficients.
- **B (Correct):** Correct — for explainability, the inputs are on a common scale, so the variable with the highest-magnitude coefficient is the most important. 1.6 is the largest magnitude, and the forest also ranks support_tickets first.
- **C:** Wrong — that describes Lasso, which kicks weak variables out entirely. Ridge keeps weak variables but shrinks them to a small magnitude.
- **D (Correct):** Correct — a negative coefficient lowers the risk. Each extra unit of scaled tenure subtracts 1.1 from z, so a longer tenure means a lower churn probability.

---

### 6. Question

A senior data analyst builds a churn experiment. The categorical columns are `contract_type` and `used_mobile_app` (yes/no). The numeric columns are `age`, `monthly_spend`, `tenure_months` and `support_tickets`. Logistic regression and random forest both score an F1 of 0.882 on the test set.

Which statements about this experiment are correct?

### Options

- [x] **A ColumnTransformer can one-hot encode the categorical columns and scale the numeric ones in one object** _(Correct Answer)_
- [ ] With F1 tied at 0.882, random forest should be preferred, since it combines many trees
- [x] **OneHotEncoder(drop="if_binary") keeps one dummy column for used_mobile_app, as one is enough** _(Correct Answer)_
- [ ] Tree models can skip one-hot encoding, since their threshold splits are unaffected by scale

### Answer Explanation

- **A (Correct):** Correct — a ColumnTransformer applies different preprocessing to different columns in one object, such as one-hot encoding for categorical columns and standard scaling for numeric ones.
- **B:** Wrong — on a tied F1 score, logistic regression is preferred for explainability: its coefficients directly quantify how each variable relates to the prediction, whereas a random forest's many trees cannot each be read individually.
- **C (Correct):** Correct — for a binary variable, the two dummy columns are not independent. If one is 1 the other must be 0, so `drop="if_binary"` keeps just one.
- **D:** Wrong — scale does not affect tree splits, so trees skip scaling. They still need one-hot encoding for categorical variables.

---

### 7. Question

A retail data analyst has already run K-Means on two scaled variables and has three final centroids: C1 at (1, 2), C2 at (6, 9) and C3 at (5, 5). A new customer arrives at the point (4, 6). The analyst uses Euclidean distance, `sqrt((x2 - x1)^2 + (y2 - y1)^2)`.

Which cluster should the new customer be assigned to?

### Options

- [ ] C1, since its distance of 5.00 is the largest
- [ ] C2, since its distance of 3.61 is the middle value
- [ ] C1, since it was the first centroid initialised
- [x] **C3, since its distance of 1.41 is the smallest** _(Correct Answer)_

### Answer Explanation

- **A:** Wrong — the distance to C1 is `sqrt(3^2 + 4^2) = 5.00`, but a point joins the closest centroid, not the farthest one.
- **B:** Wrong — the distance to C2 is `sqrt(2^2 + 3^2) ≈ 3.61`. That is not the smallest of the three distances, so C2 does not win.
- **C:** Wrong — the order in which centroids were initialised plays no part in prediction. Only the distance from the new point to each centroid matters.
- **D (Correct):** Correct — the distance to C3 is `sqrt(1^2 + 1^2) ≈ 1.41`, the least of the three. In clustering, prediction means assigning the observation to the nearest centroid.

---

### 8. Question

A junior data scientist writes the K-Means steps on four cards but shuffles them:
- **P:** Recalculate each centroid from the points assigned to it.
- **Q:** Randomly initialise K centroids.
- **R:** Assign each point to the cluster whose centroid is closest.
- **S:** Calculate the distance from every point to every centroid.

After these four steps, the algorithm repeats until no assignment changes or the maximum number of iterations is reached.

Which order of cards is correct for one pass of K-Means?

### Options

- [x] **Q → S → R → P** _(Correct Answer)_
- [ ] Q → R → S → P
- [ ] S → Q → R → P
- [ ] Q → P → S → R

### Answer Explanation

- **A (Correct):** Correct — K-Means first places K random centroids, then measures every point-to-centroid distance, assigns each point to the nearest centroid, and finally recalculates each centroid from its assigned points.
- **B:** Wrong — a point cannot be assigned to its nearest centroid before the distances to the centroids have been calculated.
- **C:** Wrong — distances need centroids to measure against, so the centroids must be initialised before any distance is calculated.
- **D:** Wrong — recalculating centroids right after initialisation is meaningless, because no points have been assigned to any cluster yet.

---

### 9. Question

A customer insights lead runs K-Means on scaled data for a grocery chain and collects these results:

|  K  | WCSS | Silhouette score |
| :-: | :--: | :--------------: |
|  2  | 410  |       0.52       |
|  3  | 230  |       0.47       |
|  4  | 215  |       0.29       |
|  5  | 205  |        —         |
|  6  | 198  |        —         |

Cluster profile at K = 3 (average of each variable per cluster):

| Variable                     | Cluster 0 | Cluster 1 | Cluster 2 |
| :--------------------------- | :-------: | :-------: | :-------: |
| Annual spend (thousands)     |    52     |    30     |    12     |
| Purchase frequency per month |     3     |     6     |    10     |
| Average basket value         |   2,950   |   1,420   |    610    |
| Loyalty years                |    2.1    |    2.6    |    3.0    |

Which conclusions are supported by these results?

### Options

- [x] **The elbow sits at K = 3, since WCSS falls sharply from 2 to 3 and only slightly after that** _(Correct Answer)_
- [x] **The silhouette score favours K = 2, which conflicts with the elbow and needs business judgement** _(Correct Answer)_
- [ ] K = 6 should be chosen, because it gives the lowest WCSS of all the values of K that were tried
- [x] **Spend, frequency and basket value separate the three clusters clearly, which supports K = 3** _(Correct Answer)_

### Answer Explanation

- **A (Correct):** Correct — WCSS drops by 180 from K = 2 to K = 3, then by only 15 from 3 to 4. The curve bends at K = 3, which is the elbow.
- **B (Correct):** Correct — a higher silhouette score is better, and 0.52 at K = 2 is the highest. Since the elbow points to 3, the two metrics conflict, and business judgement settles it.
- **C:** Wrong — WCSS keeps falling as K grows, so the lowest WCSS always sits at the largest K tried. The ideal K is where the curve bends, not where WCSS is smallest.
- **D (Correct):** Correct — spend (52, 30, 12), frequency (3, 6, 10) and basket value (2,950, 1,420, 610) are well apart. Loyalty years (2.1 to 3.0) separate less, but clear overall separation supports keeping three clusters.

---

### 10. Question

A machine learning engineer is checking the quality of one point X in a three-cluster solution. The average distance from X to the other points in its own cluster is 3.0. The average distance from X to cluster 2 is 4.5, and to cluster 3 it is 5.0. The silhouette formula is `s(X) = (b - a) / max(a, b)`.

What is the silhouette score of point X, rounded to three decimals?

### Options

- [ ] 0.400
- [x] **0.333** _(Correct Answer)_
- [ ] 0.500
- [ ] -0.333

### Answer Explanation

- **A:** Wrong — 0.400 comes from using b = 5.0. But b is the average distance to the nearest other cluster, which is cluster 2 at 4.5, not cluster 3.
- **B (Correct):** Correct — a = 3.0 and b = 4.5 (the smaller of 4.5 and 5.0). So s = (4.5 − 3.0) / max(3.0, 4.5) = 1.5 / 4.5 ≈ 0.333.
- **C:** Wrong — 0.500 comes from dividing 1.5 by a = 3.0. The formula divides by max(a, b), which here is 4.5.
- **D:** Wrong — the sign is flipped. The score is negative only when a is larger than b, meaning the point sits closer to another cluster. Here a is smaller than b.
