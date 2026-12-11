# Clustering (Part 2)

> **Pre-Read — Academic Session 24.2** | Module 2: Classical ML

---

## [](https://students.masaischool.com/resources/171071?tab=notes#mental-map)Mental Map

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 55, 'rankSpacing': 65, 'diagramPadding': 24}}}%%
flowchart TB
linkStyle default stroke-width:3px
subgraph foundation[" Foundation "]
direction TB
    P0["<b>Previous Module</b><br/>Module 1: Foundations of Data<br/><i>Python · NumPy · Pandas · SQL</i><br/><i>Learnt:</i> Python & control flow, functions, data structures, file handling & APIs, NumPy, Pandas, data visualization, EDA, SQL, spreadsheets"]
    CURMOD["<b>Current Module Until<br/>Previous Session</b><br/><i>Module 2: Classical ML</i><br/>ML workflow & problem framing, data prep, linear regression, regularization, logistic regression, classification metrics, decision trees, random forests & ensembles, model validation & leakage"]
    CURSES["<b>Current Session</b><br/><b>Clustering (Part 2)</b><br/><i>Shift:</i> From predicting a known target to discovering unknown groups, then back to comparing and explaining supervised models<br/>K-Means mechanics · elbow & silhouette · cluster profiling · pipelines across 3 classifiers · explainability"]
end
subgraph value[" Value "]
direction LR
    CVAL["<b>Course Value</b><br/>This is the last Module 2 session, tying classification, scaling and explainability together before Module 3 moves into GenAI"]
    RVAL["<b>Real-Life Value</b><br/>The exact workflow behind real customer segmentation campaigns and churn-prevention dashboards used at most consumer businesses"]
end
subgraph future[" Future Path "]
direction TB
    U0["<b>Upcoming Module</b><br/>Module 3: GenAI & Agents<br/><i>LLMs · OpenRouter</i><br/>Moving from training models on your own data to using pretrained generative models"]
end
START["Course Start"] ==>| Begin | CURMOD
CURMOD ==>| Progress | CURSES
CURSES ==>| Course Path | CVAL
CURSES ==>| Real-Life | RVAL
CURSES ==>| Next Module | U0
classDef prevBox fill:#E8F4FC,stroke:#2B6CB0,stroke-width:2px,color:#1A202C
classDef curModBox fill:#FFF8E6,stroke:#B7791F,stroke-width:2px,color:#1A202C
classDef curSessBox fill:#E6FFFA,stroke:#0D9488,stroke-width:3px,color:#1A202C
classDef valueBox fill:#F3E8FF,stroke:#7C3AED,stroke-width:2px,color:#1A202C
classDef futureBox fill:#ECFDF5,stroke:#047857,stroke-width:2px,color:#1A202C
classDef startBox fill:#F7FAFC,stroke:#4A5568,stroke-width:2px,color:#1A202C
class P0 prevBox
class CURMOD curModBox
class CURSES curSessBox
class CVAL,RVAL valueBox
class U0 futureBox
class START startBox
```

## [](https://students.masaischool.com/resources/171071?tab=notes#what-youll-learn)What You'll Learn

In this pre-read, you'll discover:

- **Understand** how K-Means finds groups in data that has no target variable at all
- **Choose** the right number of clusters using the elbow graph, the silhouette score, and business-driven cluster profiling
- **Build** a pipeline with a `ColumnTransformer` to compare three classifiers on a churn dataset in one loop
- **Explain** a model's predictions using coefficients, decision tree paths, and feature importance

> 📌 **A note on sources for this pre-read:** this session's content comes directly from the actual class notes for Clustering (Part 2), rather than the one-line curriculum summary. All code below runs on a synthetic dataset built to match the real dataset's column structure (customer segments: annual spend, purchase frequency, basket value, loyalty years; churn: age, spend, tenure, support tickets, contract type, app usage) — every number shown is freshly computed and verified, not copied from the original class.

---

## [](https://students.masaischool.com/resources/171071?tab=notes#a-clustering-fundamentals-unsupervised-learning--how-k-means-works)A. Clustering Fundamentals: Unsupervised Learning & How K-Means Works

> 💡 **Analogy:** A bank planning a credit card campaign could blast the same offer at every customer — or notice that customers naturally fall into a few groups (high salary with high loans, high salary with few loans, and so on) and aim each offer at the group it actually fits. Clustering is how you find those groups when nobody has labeled them for you.

**Unsupervised learning works on data with no target variable at all — just an n × m table — and clustering is the task of finding natural groups within it, answering "how many groups exist?" and "which point belongs to which group?"**

| Algorithm                     | Is it a clustering algorithm?              |
| ----------------------------- | ------------------------------------------ |
| K-Means                       | Yes — the most popular one                |
| DBSCAN                        | Yes                                        |
| GMM (Gaussian Mixture Models) | Yes                                        |
| CNN                           | No — that's deep learning, not clustering |

K-Means finds `K` groups by repeating a simple loop until nothing changes:

```mermaid
flowchart TD
    A["Randomly initialise K centroids"] --> B["Calculate distance from every point to every centroid"]
    B --> C["Assign each point to its closest centroid"]
    C --> D["Recalculate each centroid from its assigned points"]
    D --> E{"Any assignment changed,<br/>and max iterations not reached?"}
    E -->|Yes| B
    E -->|No| F["Final clusters"]
```

"Closest" is measured with ordinary Euclidean distance: `distance = sqrt((x2-x1)^2 + (y2-y1)^2)`, extended across however many columns (dimensions) your data has.

_(Session 11.3 link)_ `K` here plays the exact same role as the number of estimators in a random forest — it's a hyperparameter you choose, not something the model learns on its own.

Because the starting centroids are random, two runs aren't strictly guaranteed to land on identical clusters. Two settings help: `n_init` (e.g. 10) tries several random starts and keeps the best result, and `init="k-means++"` (the default) picks smarter starting points automatically rather than purely at random.

> ⚠️ **Common trap:** Reaching for a train/test split out of habit. Clustering has no labels, so there's nothing to test a prediction against — the entire dataset goes into fitting the model.

---

## [](https://students.masaischool.com/resources/171071?tab=notes#b-running-k-means-in-code-scaling-fitting--reading-clusters)B. Running K-Means in Code: Scaling, Fitting & Reading Clusters

> 💡 **Analogy:** Comparing a customer's "annual spend in thousands" directly against their "loyalty in single-digit years" is like comparing someone's salary in rupees against their height in metres — one number will always dominate just because of its scale, not because it actually matters more.

**Because clustering relies on distance, every numeric column must be brought to a comparable scale first — otherwise a large-magnitude column like annual spend will dominate the distance calculation regardless of how meaningful the other columns actually are.**

```python
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

df = pd.read_csv("customer_segments.csv")
X = df[["annual_spend", "purchase_frequency_per_month", "avg_basket_value", "loyalty_years"]]

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)
print("X_scaled sample (first 2 rows):")
print(X_scaled[:2].round(3))

kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
df["cluster"] = kmeans.fit_predict(X_scaled)
print()
print(df["cluster"].value_counts().sort_index())
```

```
X_scaled sample (first 2 rows):
[[ 2.79  -0.697  1.37   1.101]
 [-0.287 -1.244  0.762  1.16 ]]

cluster
0    13
1    13
2    12
Name: count, dtype: int64
```

`StandardScaler` centers each column to mean 0 and scales it to unit variance — notice the output has both negative and positive values, unlike min-max scaling which would squeeze everything into [0, 1]. The three clusters came out almost equal in size (13/13/12), which you can only know by actually running `value_counts()` after fitting.

> ⚠️ **Common trap:** Feeding categorical columns straight into `StandardScaler` or K-Means. Categorical variables need one-hot encoding _before_ clustering — scaling a category code like `0, 1, 2` would imply an order and distance between categories that doesn't actually exist.

---

## [](https://students.masaischool.com/resources/171071?tab=notes#c-choosing-k-elbow-method-silhouette-score--business-profiling)C. Choosing K: Elbow Method, Silhouette Score & Business Profiling

> 💡 **Analogy:** Two different advisors can genuinely disagree on the "right" number of customer segments — one says "two is enough, the data barely improves with a third," the other says "three, because splitting that way still carves out something meaningfully different." Picking K means actually listening to both, then asking what the business can act on.

**The elbow method and the silhouette score can genuinely disagree on the best K — when they do, business-driven cluster profiling (are the groups meaningfully different enough to act on separately?) is the tiebreaker.**

The elbow method runs K-Means across a range of K values and plots the within-cluster sum of squares (WCSS) — look for where the drop sharply flattens out:

```python
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

df = pd.read_csv("customer_segments.csv")
X = df[["annual_spend", "purchase_frequency_per_month", "avg_basket_value", "loyalty_years"]]
X_scaled = StandardScaler().fit_transform(X)

for k in range(2, 6):
    km = KMeans(n_clusters=k, random_state=42, n_init=10)
    labels = km.fit_predict(X_scaled)
    print(f"K={k}: WCSS={round(km.inertia_,1)}, silhouette={round(silhouette_score(X_scaled, labels),3)}")
```

```
K=2: WCSS=50.7, silhouette=0.564
K=3: WCSS=33.4, silhouette=0.447
K=4: WCSS=25.7, silhouette=0.456
K=5: WCSS=21.7, silhouette=0.43
```

Here's the genuine conflict: **silhouette score actually favors K=2** (0.564, the highest value — remember, silhouette ranges from -1 to +1, closer to +1 is better), while **WCSS drops sharply from K=2 to K=3** (50.7 → 33.4, a much bigger drop than any that follows) — an elbow-method vote for K=3.

Cluster profiling settles it. Compare what each solution's groups actually look like:

```python
import pandas as pd
pd.set_option("display.max_columns", None)  # avoid truncated "..." columns in the printout
pd.set_option("display.width", 200)
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

df = pd.read_csv("customer_segments.csv")
X = df[["annual_spend", "purchase_frequency_per_month", "avg_basket_value", "loyalty_years"]]
X_scaled = StandardScaler().fit_transform(X)

kmeans3 = KMeans(n_clusters=3, random_state=42, n_init=10)
df["cluster"] = kmeans3.fit_predict(X_scaled)
profile3 = df.groupby("cluster")[X.columns].mean().round(1)
print("K=3 cluster profile:")
print(profile3)

kmeans2 = KMeans(n_clusters=2, random_state=42, n_init=10)
df["cluster2"] = kmeans2.fit_predict(X_scaled)
profile2 = df.groupby("cluster2")[X.columns].mean().round(1)
print("\nK=2 cluster profile (what silhouette alone would pick):")
print(profile2)
```

```
K=3 cluster profile:
         annual_spend  purchase_frequency_per_month  avg_basket_value  loyalty_years
cluster
0             38404.6                           3.2            2685.4            4.7
1             15779.4                           8.9            1053.1            1.5
2             29836.4                           4.4            1894.5            3.2

K=2 cluster profile (what silhouette alone would pick):
          annual_spend  purchase_frequency_per_month  avg_basket_value  loyalty_years
cluster2
0              16515.6                           8.7            1064.5            1.6
1              34633.8                           3.7            2351.3            4.0
```

At K=2, the silhouette-preferred solution simply **merges** the two higher-spending groups (cluster 0 and cluster 2 from the K=3 view) into one — even though they're still ₹38.4K vs ₹29.8K annual spend apart, a gap a marketing team could clearly act on separately. At K=3, all three groups stay distinctly actionable: high-spend/low-frequency, mid-spend/mid-frequency, and low-spend/high-frequency. Because the three-way split still produces groups a business can genuinely target differently, **K=3 is the better choice here, even though it isn't the silhouette score's top pick.**

> ⚠️ **Common trap:** Picking K purely by whichever metric gives the highest number. Metrics are inputs to a decision, not the decision itself — a technically "worse" silhouette score is a perfectly reasonable price to pay for clusters the business can actually use.

---

## [](https://students.masaischool.com/resources/171071?tab=notes#d-comparing-classifiers-with-pipelines--columntransformer)D. Comparing Classifiers with Pipelines & ColumnTransformer

> 💡 **Analogy:** Running three model types through completely separate, copy-pasted preprocessing code is how subtle bugs creep in — one script scales a column the other forgot to. A `ColumnTransformer` inside a `Pipeline` is the single recipe every model reads from, so there's only one place that logic can go wrong.

**A `ColumnTransformer` applies different preprocessing to different columns in one object — letting you build one clean pipeline per model and compare several classifiers in a single loop, scaling only the models that actually need it.**

_(Session 10.1 / 11.1 / 11.3 links)_ Logistic Regression, Decision Trees, and Random Forests were each taught as their own topic earlier in this module — today's new work is the comparison _workflow_ around them, not re-deriving how any one of them works internally.

```python
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

df = pd.read_csv("customer_churn.csv")
X_churn = df.drop(columns=["customer_id", "churn"])
y_churn = df["churn"]

X_train, X_test, y_train, y_test = train_test_split(
    X_churn, y_churn, test_size=0.25, random_state=42, stratify=y_churn
)

cat_cols = ["contract_type", "used_mobile_app"]
num_cols = ["age", "monthly_spend", "tenure_months", "support_tickets"]

pre_scaled = ColumnTransformer([
    ("cat", OneHotEncoder(drop="if_binary"), cat_cols),
    ("num", StandardScaler(), num_cols),
])
pre_plain = ColumnTransformer([
    ("cat", OneHotEncoder(drop="if_binary"), cat_cols),
], remainder="passthrough")

models = {
    "Logistic Regression": Pipeline([("pre", pre_scaled), ("model", LogisticRegression(max_iter=1000))]),
    "Decision Tree": Pipeline([("pre", pre_plain), ("model", DecisionTreeClassifier(random_state=42))]),
    "Random Forest": Pipeline([("pre", pre_plain), ("model", RandomForestClassifier(random_state=42))]),
}

results = []
for name, pipe in models.items():
    pipe.fit(X_train, y_train)
    y_pred = pipe.predict(X_test)
    results.append({
        "model": name,
        "accuracy": round(accuracy_score(y_test, y_pred), 3),
        "precision": round(precision_score(y_test, y_pred, zero_division=0), 3),
        "recall": round(recall_score(y_test, y_pred, zero_division=0), 3),
        "f1": round(f1_score(y_test, y_pred, zero_division=0), 3),
    })

results_df = pd.DataFrame(results)
print(results_df)
```

```
                 model  accuracy  precision  recall     f1
0  Logistic Regression     0.847      0.529   0.375  0.439
1        Decision Tree     0.800      0.364   0.333  0.348
2        Random Forest     0.853      0.625   0.208  0.312
```

Logistic Regression gets a `ColumnTransformer` that includes `StandardScaler` (`pre_scaled`), because it relies on derivatives during optimisation and is sensitive to feature scale. Decision Tree and Random Forest get `pre_plain` — one-hot encoding only, numeric columns passed through unscaled — because their splits are threshold rules like "`tenure_months <= 28.5`", which scale doesn't affect at all.

`OneHotEncoder(drop="if_binary")` drops one dummy column only for genuinely binary variables: notice in the output of Section E below that `used_mobile_app` (binary: yes/no) ends up with a single `used_mobile_app_yes` column, while `contract_type` (three categories) keeps all three of its dummy columns — `drop="if_binary"` only triggers when there are exactly two categories.

No single model wins on every metric here: Random Forest has the highest accuracy and precision, Logistic Regression has the best recall and F1. Which one you'd actually deploy depends on whether missing a true churner (recall) or wrongly flagging a loyal customer (precision) is the costlier mistake for the business.

> ⚠️ **Common trap:** Judging all three models by accuracy alone. With a churn rate around 16% in this data, a model that just predicts "no churn" for everyone would already score roughly 84% accuracy while being completely useless — precision, recall and F1 are what actually separate a useful model from a lazy one here.

---

## [](https://students.masaischool.com/resources/171071?tab=notes#e-model-explainability-coefficients-tree-paths--feature-importance)E. Model Explainability: Coefficients, Tree Paths & Feature Importance

> 💡 **Analogy:** A doctor who says "take this medicine" without explaining why is far less trusted — and far less actionable — than one who says "your HDL is low, raise it with these foods." A model that predicts churn without explaining _why_ leaves the business with nothing to actually do about it.

**A model should be explainable and ideally actionable: logistic regression gives you a direct coefficient per variable, decision trees give you a readable path of splits, and random forests give you a ranked feature-importance score.**

_(Session 10.1 link)_ Logistic regression computes `z = b0 + b1·x1 + b2·x2 + ...` and converts it to a probability with the sigmoid, `1 / (1 + e^-z)` — when every variable shares a common scale (exactly why `pre_scaled` used `StandardScaler` above), the variable with the largest-magnitude coefficient is the most influential, and its sign tells you the direction of the effect.

```python
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression

df = pd.read_csv("customer_churn.csv")
X_churn = df.drop(columns=["customer_id", "churn"])
y_churn = df["churn"]
X_train, X_test, y_train, y_test = train_test_split(X_churn, y_churn, test_size=0.25, random_state=42, stratify=y_churn)

cat_cols = ["contract_type", "used_mobile_app"]
num_cols = ["age", "monthly_spend", "tenure_months", "support_tickets"]
pre_scaled = ColumnTransformer([
    ("cat", OneHotEncoder(drop="if_binary"), cat_cols),
    ("num", StandardScaler(), num_cols),
])
logreg_pipe = Pipeline([("pre", pre_scaled), ("model", LogisticRegression(max_iter=1000))])
logreg_pipe.fit(X_train, y_train)

feature_names = logreg_pipe.named_steps["pre"].get_feature_names_out()
coefs = logreg_pipe.named_steps["model"].coef_[0]
coef_table = pd.DataFrame({"feature": feature_names, "coefficient": coefs.round(3)}).sort_values("coefficient", key=abs, ascending=False)
print(coef_table.to_string(index=False))
```

```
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

Reading this in plain business language: a **month-to-month contract raises churn risk** (positive coefficient, the largest in magnitude), a **two-year contract lowers it**, **longer tenure lowers it**, and **using the mobile app lowers it** too. The `cat__`/`num__` prefixes come straight from the `ColumnTransformer` — `get_feature_names_out()` always tags each column with which transformer produced it.

Decision trees are explainable because every prediction follows a readable path of actual splits:

```python
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.tree import DecisionTreeClassifier, export_text

df = pd.read_csv("customer_churn.csv")
X_churn = df.drop(columns=["customer_id", "churn"])
y_churn = df["churn"]
X_train, X_test, y_train, y_test = train_test_split(X_churn, y_churn, test_size=0.25, random_state=42, stratify=y_churn)

cat_cols = ["contract_type", "used_mobile_app"]
pre_plain = ColumnTransformer([("cat", OneHotEncoder(drop="if_binary"), cat_cols)], remainder="passthrough")
# max_depth=3 here purely for a readable printout -- the model in Section D used no depth limit
tree_pipe = Pipeline([("pre", pre_plain), ("model", DecisionTreeClassifier(max_depth=3, random_state=42))])
tree_pipe.fit(X_train, y_train)

feature_names = tree_pipe.named_steps["pre"].get_feature_names_out()
print(export_text(tree_pipe.named_steps["model"], feature_names=list(feature_names), max_depth=3))
```

```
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

You can literally read a customer's prediction top to bottom: a customer with under 28.5 months of tenure, on a month-to-month contract, who doesn't use the mobile app, is predicted to churn (class 1).

A random forest combines many such trees, so you can't read any single path anymore — feature importance is the workaround:

```python
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier

df = pd.read_csv("customer_churn.csv")
X_churn = df.drop(columns=["customer_id", "churn"])
y_churn = df["churn"]
X_train, X_test, y_train, y_test = train_test_split(X_churn, y_churn, test_size=0.25, random_state=42, stratify=y_churn)

cat_cols = ["contract_type", "used_mobile_app"]
pre_plain = ColumnTransformer([("cat", OneHotEncoder(drop="if_binary"), cat_cols)], remainder="passthrough")
rf_pipe = Pipeline([("pre", pre_plain), ("model", RandomForestClassifier(random_state=42))])
rf_pipe.fit(X_train, y_train)

rf_features = rf_pipe.named_steps["pre"].get_feature_names_out()
rf_importances = rf_pipe.named_steps["model"].feature_importances_
rf_table = pd.DataFrame({"feature": rf_features, "importance": rf_importances.round(3)}).sort_values("importance", ascending=False)
print(rf_table.to_string(index=False))
```

```
                          feature  importance
         remainder__tenure_months       0.298
         remainder__monthly_spend       0.212
                   remainder__age       0.187
       remainder__support_tickets       0.155
cat__contract_type_month-to-month       0.059
         cat__used_mobile_app_yes       0.047
      cat__contract_type_two-year       0.027
      cat__contract_type_one-year       0.017
```

Turn this into a plain-language statement with a simple template — _"[Model] predicts [target] mainly based on [top feature]. In practice, this means [plain-language interpretation]."_ — here: "Random Forest predicts churn mainly based on tenure. In practice, newer customers are the ones most at risk, and support tickets are the next biggest factor."

_(Session 9.3 link)_ Lasso and Ridge regularisation are a different tool entirely — Lasso drops weak variables out of the model, Ridge shrinks them — and shrinking or dropping a variable isn't the same thing as _measuring_ its importance.

> ⚠️ **Common trap:** Treating regularisation as feature importance. It isn't — by removing weak variables, Lasso indirectly acts a bit like feature selection, but that's a side effect, not its actual purpose.

---

## [](https://students.masaischool.com/resources/171071?tab=notes#quick-reference--choosing-a-method)Quick Reference — Choosing a Method

| Your situation                                                                                              | Use this                                                                  | Because                                                                                                                         |
| ----------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------- |
| Grouping unlabeled data for the first time                                                                  | K-Means, checked with elbow + silhouette                                  | It finds structure with no target variable, and the two metrics together catch cases either one would miss alone (Section A, C) |
| Elbow and silhouette score disagree                                                                         | Profile each candidate K's clusters and pick what the business can act on | A technically lower silhouette score is a fine trade for groups that are genuinely distinct and useful (Section C)              |
| Comparing Logistic Regression against tree-based models                                                     | Build two separate `ColumnTransformer`s — one scaled, one not          | Logistic regression needs scaling for its optimisation; tree splits are scale-invariant (Section D)                             |
| Need to quantify each variable's exact effect and direction                                                 | Read logistic regression coefficients                                     | Each coefficient's sign and magnitude map directly to a plain-language statement (Section E)                                    |
| Need a single number ranking every variable's overall influence, without picking one model's exact equation | Use random forest feature importance                                      | It aggregates influence across many trees into one ranked, if less precisely interpretable, score (Section E)                   |

## [](https://students.masaischool.com/resources/171071?tab=notes#practice-exercises)Practice Exercises

1. **Hand-check a silhouette score.** For a point with `a = 2` (average distance to its own cluster) and average distances of 3.6 and 3.2 to the two other clusters, compute `s(X)` by hand before checking the formula `(b-a)/max(a,b)`.
2. **Rerun with K=2 and K=4.** Using the code in Section C, print the K=4 cluster profile and judge whether the extra cluster adds a genuinely new, actionable group or just splits an existing one.
3. **Trace a prediction through the tree.** Using the decision tree in Section E, write out, step by step, which path a customer with `tenure_months=10`, `contract_type="one-year"`, `used_mobile_app="no"`, `support_tickets=2` would follow, and what it predicts.
4. **Extend the ColumnTransformer.** Add a new numeric column (e.g. `data_usage_gb`) to the churn dataset and decide, using the reasoning in Section D, which of the two preprocessors it belongs in.
5. **Apply the decision table.** Using the Quick Reference table, write two sentences on which classifier you'd actually deploy for this churn problem, and why, given that missing a real churner is more costly than a false alarm.
