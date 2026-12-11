# Clustering (Part 2)

## [](https://students.masaischool.com/resources/171393?tab=notes#1-what-youll-learn-in-this-section)1. What You'll Learn in This Section

In this lesson, you'll learn to:

- Apply K-Means with scikit-learn to group customers in an unlabelled dataset
- Choose the number of clusters using the elbow graph, the silhouette score and cluster profiling
- Build pipelines with a column transformer to compare three classifiers on a churn dataset
- Explain a model's predictions using coefficients, decision tree paths and feature importance

## [](https://students.masaischool.com/resources/171393?tab=notes#2-detailed-explanation)2. Detailed Explanation

### [](https://students.masaischool.com/resources/171393?tab=notes#supervised-versus-unsupervised-learning)Supervised versus unsupervised learning

**Supervised learning** is learning from data that has a target variable. **Unsupervised learning** is learning from data with no target variable at all. The data is simply an n by m table, where n is the number of rows (observations) and m is the number of columns.

Even without a target, patterns often jump out. Plot two variables, x1 and x2, and you may see a few visible groups. In one such plot, three groups of customers stand out, and the observations inside each group are similar to each other.

Why should you care about these groups? Picture a bank planning a credit card campaign. Running one campaign for every customer makes little sense. When customers are plotted by loan value and salary, they fall into three groups. Two of them are:

- One group has high salary and also high loans.
- Another group has salary but few loans.

Treating the three groups separately lets the bank aim the credit card campaign at the group most suited to it.

### [](https://students.masaischool.com/resources/171393?tab=notes#clustering-and-its-algorithms)Clustering and its algorithms

A **cluster** is a group. **Clustering** is the task of identifying those groups in data. It answers two core questions: how many groups exist in a dataset, and how do you identify them?

Clustering is a machine learning task that sits alongside regression and classification. It is also called **segmentation**, because it segments data points into multiple groups. Customer segmentation is the classic business use.

| Algorithm                     | Is it a clustering algorithm?   |
| ----------------------------- | ------------------------------- |
| K-Means                       | Yes, and the most popular one   |
| DBSCAN                        | Yes                             |
| GMM (Gaussian Mixture Models) | Yes                             |
| CNN                           | No, it belongs to deep learning |

### [](https://students.masaischool.com/resources/171393?tab=notes#how-the-k-means-algorithm-works)How the K-Means algorithm works

**K-Means** divides the data into K groups, where K stands for the number of clusters. Say K = 2. The algorithm forms two clusters, C1 and C2, by repeating a simple loop.

```mermaid
flowchart TD
    Start["Randomly initialise K centroids"] --> Distance["Calculate distance from every point to every centroid"]
    Distance --> Assign["Assign each point to the closest centroid"]
    Assign --> Recalc["Recalculate each centroid from its assigned points"]
    Recalc --> Check{"Any assignment changed and max iterations not reached?"}
    Check -- "Yes" --> Distance
    Check -- "No" --> Done["Final clusters"]

```

Each centroid has one value per dimension of the data. That means two values for 2-D data, three for 3-D, and so on. Because the loop keeps reassigning points to the nearest new centroid, K-Means is an **iterative process**. It stops when no assignment changes. The maximum-iterations limit is an extra stopping rule for cases where points keep moving between clusters.

To measure "closest", K-Means uses the **Euclidean distance**, the familiar distance formula from coordinate geometry:

```text
distance = sqrt( (x2 - x1)^2 + (y2 - y1)^2 )
```

A point joins the centroid it is closest to. Think of the saying "birds of a feather flock together". Similar people, with similar behaviour, end up in the same group.

### [](https://students.masaischool.com/resources/171393?tab=notes#random-starts-n_init-and-k-as-a-hyperparameter)Random starts, n_init and K as a hyperparameter

Since the starting centroids are random, two runs are not guaranteed to finish with the same clusters. Different starting combinations can occasionally produce different final clusters. This is rare, but possible.

Two settings help here:

- `n_init` tries several random starting combinations (for example 10) and keeps the best result.
- `init` can stay at its default, `k-means++`, which chooses better starting points automatically.

There is one more thing you do not know in advance: the right value of K. K is a **hyperparameter** of clustering, a setting you choose rather than one the model learns. It plays the same role as the number of estimators in a random forest.

### [](https://students.masaischool.com/resources/171393?tab=notes#predicting-the-cluster-for-a-new-customer)Predicting the cluster for a new customer

Clustering is largely a one-time exercise compared with logistic regression or classification. Still, a new customer may arrive later. To place them, compute the distance from the new observation to each centroid. The observation is assigned to the centroid with the least distance. In clustering, prediction simply means assigning an observation to the nearest cluster.

### [](https://students.masaischool.com/resources/171393?tab=notes#k-means-on-the-customer-segments-dataset)K-Means on the customer segments dataset

Now let's put this into code. The dataset has these columns: customer ID, annual spend, purchase frequency per month, average basket value, and loyalty years.

Customer ID carries no meaning for grouping, so you drop it. The other four variables live on very different scales. Annual spend is in thousands while loyalty years are single digits. So you bring everything to a common scale with `StandardScaler`.

```python
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

df = pd.read_csv("customer_segments.csv")
X = df[["annual_spend", "purchase_frequency_per_month",
        "avg_basket_value", "loyalty_years"]]

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)
```

`X_scaled` has four columns. Standard scaling produces both negative and positive values, such as -1.2, -1.54 and 2.59. This differs from min-max scaling. Standard scaling relates to the standard normal distribution, the bell curve.

**Watch out for:** reaching for a train/test split out of habit. Clustering has no labels, so there is nothing to test against. Pass the whole of `X_scaled` to the model.

Here is the fit, starting with three clusters:

```python
kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
df["cluster"] = kmeans.fit_predict(X_scaled)
df.head()
df["cluster"].value_counts()
```

A few details are worth knowing:

- `random_state=42` keeps results reproducible.
- `max_iter` defaults to 300.
- A tolerance setting also stops the algorithm automatically when centroids barely move.

Every observation now carries a cluster label of 0, 1 or 2. Cluster 0 has 13 observations, cluster 2 has 12 and cluster 1 has 11, so the clusters are almost equal in size.

A scatter plot (Seaborn / Matplotlib) of annual spend against average basket value, coloured by cluster, shows clear separation. Average basket value ranges from about 1,000to1,000to5,000, and annual spend from about 10,000 to 60,000. One group spends over 40,000 to 50,000 a year with an average purchase near 4,000.Anotherspendsonly10,000to20,000ayearwithanaveragebasketnear4,000.Anotherspendsonly10,000to20,000ayearwithanaveragebasketnear1,000.

As a quick exercise, plot annual spend against purchase frequency per month. Then rerun the code with two clusters and judge whether two or three clusters fit better.

### [](https://students.masaischool.com/resources/171393?tab=notes#choosing-k-with-the-elbow-graph)Choosing K with the elbow graph

The **elbow graph** helps you pick K. Run K-Means in a loop for K = 2, 3, 4, 5, 6, 7 and 8. For each K, record the **within-cluster sum of squares (WCSS)**. Then plot WCSS against K.

WCSS declines sharply at first and then flattens. The ideal number of clusters is where the curve bends, the "elbow". For the customer segments data, WCSS drops sharply from 2 to 3 clusters and only a little from 3 to 4. The elbow is at 3, so this graph suggests three clusters.

**Watch out for:** categorical variables. They need one-hot encoding before clustering, because min-max or standard scaling cannot be applied to them directly.

### [](https://students.masaischool.com/resources/171393?tab=notes#choosing-k-with-the-silhouette-score)Choosing K with the silhouette score

The **silhouette score** is a second metric for choosing K. It ranges from -1 to +1. A score close to -1 means the clusters are very poor, and close to +1 means they are very good. Higher is better.

The idea is intuitive. Distance within a cluster (the **intra-cluster distance**) should be small. Distance to the other cluster (the **inter-cluster** or outer-cluster distance) should be large. Well-formed clusters satisfy both.

For a single point X, define two quantities:

- **a** is the average distance from X to every other point in its own cluster.
- **b** is the average distance from X to all points of the nearest other cluster. Compute the average distance to each other cluster and take the smallest.

```text
s(X) = (b - a) / max(a, b)
```

Let's work one through. Suppose a = 2. The average distance to cluster 2 is 3.6 and to cluster 3 is 3.2. The nearest cluster gives b = 3.2. So s = (3.2 - 2) / 3.2 = 1.2 / 3.2 = 0.375.

A point can also score negative. Take a point in a cluster's corner with a = 4 and b = 3.5. Then s = (3.5 - 4) / 4 = -0.5 / 4 = -0.125. It is negative because the point sits closer to another cluster than to its own.

Every point gets its own score, and the overall silhouette score is the average across all points. In a ten-point example, individual scores such as 0.6, -0.3 and 0.4 average out to about 0.29.

For the customer segments data, the scores look like this:

| Number of clusters | Silhouette score |
| ------------------ | ---------------- |
| 2                  | 0.6              |
| 3                  | 0.5              |
| 4                  | 0.4              |

Notice the conflict. The silhouette score favours two clusters while the elbow graph favours three. So how do you decide?

### [](https://students.masaischool.com/resources/171393?tab=notes#business-convenience-and-cluster-profiling)Business convenience and cluster profiling

You do not follow the elbow graph or the silhouette score blindly. **Business convenience** is the third input. The real question is whether the business can act on two groups or on three.

**Cluster profiling** settles it. Group by cluster and compute the average of every variable:

| Variable                     | Cluster averages        |
| ---------------------------- | ----------------------- |
| Annual spend (thousands)     | 49, 26, 15              |
| Purchase frequency per month | 2, 5, 9                 |
| Average basket value         | 543, 1,375, about 3,090 |
| Loyalty years                | 1.5, 2.9, 5.4           |

Annual spend, purchase frequency and average basket value separate well across the three clusters. Loyalty years separate less. Since the three clusters stay clearly separated, three clusters is the better choice. The rule to hold on to is that clear separation between clusters must be maintained.

To make the segments easy to grasp, you can read them as rich, middle-class and poor customer groups (or high, medium and low). One group spends a lot per visit but buys only once or twice. Another eats out almost every day but spends little each time. This labelling is only an analogy to help you remember the clusters.

There is no strict rule fixing the number of clusters. Trying four clusters may show that one cluster just splits in two without adding meaningful insight. In that case three clusters is still better.

Here is the full clustering workflow in one place:

1. Start with unlabelled data and a goal, such as dividing customers into groups for a marketing campaign.
2. Scale the variables.
3. Run K-Means for a range of K and draw the elbow graph.
4. Check the silhouette score (range -1 to +1, closer to +1 is better).
5. Profile the clusters by their average variable values.
6. Pick the K that is meaningful for the business.

### [](https://students.masaischool.com/resources/171393?tab=notes#comparing-classifiers-on-customer-churn)Comparing classifiers on customer churn

Let's switch to supervised learning. The goal is an end-to-end experiment comparing three classifiers (logistic regression, decision tree and random forest) to decide which model to use finally.

`customer_churn.csv` has the input variables age, monthly spend, tenure (months), support tickets, contract type and used mobile app. The target variable is churn. Customer ID is not used.

The split step should become muscle memory:

```python
from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X_churn, y_churn, test_size=0.25, random_state=42, stratify=y_churn
)
```

### [](https://students.masaischool.com/resources/171393?tab=notes#column-transformers-and-which-models-need-scaling)Column transformers and which models need scaling

A **ColumnTransformer** applies different preprocessing to different columns in one object, instead of handling each column separately. Categorical columns (contract type, used mobile app) get one-hot encoding. Numeric columns (age, monthly spend, tenure, support tickets) get standard scaling.

`OneHotEncoder(drop="if_binary")` drops one dummy column for binary variables. Why? Encoding gender creates gender_male and gender_female. These two columns are not independent: if gender_male is 1, gender_female must be 0. One column is enough.

Not every model needs scaling. Logistic regression does, because it relies on derivatives during optimisation. Decision trees and random forests do not. Their splits are threshold rules such as "X1 <= K", which scale does not affect. They still need one-hot encoding for categorical variables. That is why you define two preprocessors:

```python
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler

cat_cols = ["contract_type", "used_mobile_app"]
num_cols = ["age", "monthly_spend", "tenure_months", "support_tickets"]

pre_scaled = ColumnTransformer([
    ("cat", OneHotEncoder(drop="if_binary"), cat_cols),
    ("num", StandardScaler(), num_cols),
])
pre_plain = ColumnTransformer([
    ("cat", OneHotEncoder(drop="if_binary"), cat_cols),
], remainder="passthrough")
```

`pre_scaled` does one-hot encoding plus standard scaling. `pre_plain` does one-hot encoding only, and numeric columns pass through unscaled.

### [](https://students.masaischool.com/resources/171393?tab=notes#pipelines-in-a-dictionary-and-a-training-loop)Pipelines in a dictionary and a training loop

Each model gets wrapped in a `Pipeline` with the right preprocessor, and the three pipelines go into one dictionary:

```python
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier

models = {
    "Logistic Regression": Pipeline([("pre", pre_scaled), ("model", LogisticRegression())]),
    "Decision Tree": Pipeline([("pre", pre_plain), ("model", DecisionTreeClassifier())]),
    "Random Forest": Pipeline([("pre", pre_plain), ("model", RandomForestClassifier())]),
}
```

Then a single loop trains and scores all three:

```python
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

results = []
for name, pipe in models.items():
    pipe.fit(X_train, y_train)
    y_pred = pipe.predict(X_test)
    results.append({"model": name,
                    "accuracy": accuracy_score(y_test, y_pred),
                    "precision": precision_score(y_test, y_pred),
                    "recall": recall_score(y_test, y_pred),
                    "f1": f1_score(y_test, y_pred)})

results_df = pd.DataFrame(results)
print(results_df)
```

Looping over `models.items()` works just like `for k, v in d.items()`. On the first pass, `name` is "Logistic Regression". Calling `pipe.fit` runs the preprocessing and then fits the model. Each model's metrics are appended to the `results` list, which becomes the `results_df` data frame.

The table reports accuracy, precision, recall and F1 score for each model. On F1 score, logistic regression and random forest tie at 0.882. Logistic regression wins the tie because of model explainability.

### [](https://students.masaischool.com/resources/171393?tab=notes#model-explainability-with-logistic-regression-coefficients)Model explainability with logistic regression coefficients

**Model explainability** means understanding how each variable relates to the prediction. Building a model is not enough. It must be explainable, and ideally actionable.

Logistic regression computes z = b0 + b1·x1 + b2·x2 + b3·x3. It then converts z to a probability with the sigmoid, 1 / (1 + e^(-z)). When the variables share a common scale, the most important variable is the one whose coefficient has the highest magnitude. The sign matters too: a positive coefficient raises the risk and a negative one lowers it.

Take a heart disease example:

```text
z = b0 + 2 * BMI + 0.5 * Age - 0.5 * HDL
risk = 1 / (1 + e^(-z))
```

- BMI has the largest coefficient, so it is the most important variable. A one-unit rise in BMI adds 2 to z.
- Age has a positive coefficient, so older age increases the risk.
- HDL has a negative coefficient. HDL is "good cholesterol" and LDL is "bad cholesterol", so more HDL lowers the risk.

This is what makes the model actionable. A patient can be told to reduce BMI by avoiding fatty food and exercising. They can raise HDL by eating low-cholesterol food and food with omega fatty acids. Age cannot be changed, but BMI can.

### [](https://students.masaischool.com/resources/171393?tab=notes#explainability-of-decision-trees-and-random-forests)Explainability of decision trees and random forests

Decision trees are also explainable, because each prediction follows a readable path of splits. In a heart disease tree, the first split is BMI less than 25 versus greater than 25. Later splits on age (for example 30 or 40) and LDL lead to low, moderate or high risk.

A random forest combines many trees, so you cannot explain each tree and explainability takes a hit. **Feature importance** is the workaround. For the churn model:

| Feature               | Importance |
| --------------------- | ---------- |
| Support tickets       | highest    |
| Tenure (months)       | 0.18       |
| Contract type         | 0.18       |
| Monthly spend         | 0.14       |
| Used mobile app (yes) | 0.13       |
| Age                   | 0.12       |

Support tickets matter most. A customer raising many tickets is frustrated and likely to leave. Tenure comes next.

You can turn feature importance into a plain-language statement with a simple template:

```text
Model type: Random Forest
Predicts: churn
Mainly based on: support tickets
In practice, this means: more support tickets lead to churn.
```

The business action follows naturally: reduce support tickets to retain customers. The same template works elsewhere too. "Random forest predicts loan default mainly based on loan-to-salary ratio. In practice, a high loan-to-salary ratio means a high risk of default."

These techniques matter most with large datasets, such as a healthcare dataset with 70 or 500 variables, where checking variables one at a time is impossible. Logistic regression and random forest usually tell a similar story. The difference is that logistic regression quantifies each variable's effect, while random forest feature importance does not.

### [](https://students.masaischool.com/resources/171393?tab=notes#regularisation-with-lasso-and-ridge)Regularisation with Lasso and Ridge

**Lasso** and **Ridge** are regularisation techniques. Lasso kicks weak variables out of the model entirely. Ridge keeps weak variables but shrinks them to a small magnitude.

**Watch out for:** treating regularisation as feature importance. It is not. By removing weak variables, though, it indirectly acts like feature selection.

### [](https://students.masaischool.com/resources/171393?tab=notes#practice-tasks)Practice tasks

Try these to lock in what you have learned:

- Rerun the customer segments clustering with two clusters and compare the plots with the three-cluster result.
- Run clustering on a completely new dataset.
- Fit a random forest on a dataset you have used before, check feature importance, and explain it with the template.
- Fit a logistic regression, write out its equation with each coefficient, and name the most important variable.

## [](https://students.masaischool.com/resources/171393?tab=notes#3-key-takeaways)3. Key Takeaways

- Clustering is unsupervised learning: it finds groups in data with no target variable, and K-Means is its most popular algorithm.
- K-Means repeats assign-to-nearest-centroid and recalculate-centroids until nothing changes, using Euclidean distance on scaled data.
- Pick K by combining the elbow graph, the silhouette score and cluster profiling, then choose what the business can act on.
- A `ColumnTransformer` inside a `Pipeline` lets you compare several classifiers in one loop, scaling only the models that need it.
- A model should be explainable and actionable: read logistic regression coefficients, follow decision tree splits, and use feature importance for random forests.

**Mental model:** Think of clustering as "birds of a feather flock together": K-Means keeps moving each customer to the flock they most resemble until every flock settles.
