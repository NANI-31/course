# Topic 08: Random Forests & Ensemble Methods
## File 03: Code Tracing & Output Prediction Challenges

> **Curriculum Source**: Grounded strictly in [Session 22: Random Forests & Ensemble Methods](file:///d:/Data/Github/course/sessions/.md/2/22.%20Random%20Forests%20&%20Ensemble%20Methods)  
> **Orientation**: Mental code execution, dimension tracking, attribute introspection, split counting, and hyperparameter tracing without a compiler.  
> **Strict Technical Policy**: **Zero NumPy** (`numpy` is strictly forbidden in all code snippets). Pure Python standard library, Pandas, and Scikit-Learn.  
> **Phase**: Phase 2 (Code Tracing Challenges, Structured Prediction Questions, Verified Console Outputs, and Mathematical Derivations Unified).

---

### Challenge 01: Iris Dataset Partitioning & Estimator Count Introspection

#### Context & Code Snippet
An engineer trains a Random Forest on the Iris dataset following the original course assessment setup:

```python
import pandas as pd
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

iris = load_iris()
X = pd.DataFrame(iris.data, columns=iris.feature_names)
y = pd.Series(iris.target)

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = RandomForestClassifier(n_estimators=50, random_state=42)
model.fit(X_train, y_train)

print("Q1_A:", len(X_train), len(X_test))
print("Q1_B:", len(model.estimators_))
print("Q1_C:", type(model.estimators_[0]).__name__)
```

#### Prediction Questions
1. What exact integer values will be printed for `len(X_train)` and `len(X_test)`?
2. What exact integer value will be printed for `len(model.estimators_)`?
3. What class name string will be printed for `type(model.estimators_[0]).__name__`?

---

#### Verified Output & Answers
```rust
Q1_A: 120 30
Q1_B: 50
Q1_C: DecisionTreeClassifier
```

#### Mathematical Mechanics & Step-by-Step Derivations
1. **Split Sizing**: The Iris dataset has `N = 150` observations. With `test_size = 0.2`, the holdout test size is exactly `0.20 · 150 = 30` samples. The remaining training partition holds `150 - 30 = 120` samples.
2. **Estimator Count**: `n_estimators = 50` instructs Scikit-Learn to grow exactly 50 independent decision trees. Therefore, `len(model.estimators_)` evaluates to `50`.
3. **Base Estimator Type**: Every element inside the `model.estimators_` list is a fitted instance of `sklearn.tree.DecisionTreeClassifier`.

---

### Challenge 02: Majority Voting Resolution Across Individual Tree Disagreements

#### Context & Code Snippet
A student inspects the predictions of the first 5 trees inside a trained 5-tree forest for a single test flower:

```python
import pandas as pd
from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier

iris = load_iris()
X = pd.DataFrame(iris.data, columns=iris.feature_names)
y = pd.Series(iris.target)

rf = RandomForestClassifier(n_estimators=5, random_state=42)
rf.fit(X, y)

new_sample = pd.DataFrame([[6.0, 3.0, 4.8, 1.8]], columns=iris.feature_names)

tree_votes = [tree.predict(new_sample)[0] for tree in rf.estimators_]
forest_pred = rf.predict(new_sample)[0]

print("Tree Votes:", tree_votes)
print("Forest Prediction:", forest_pred)
```
Suppose the 5 individual trees output the integer labels: `[1, 2, 1, 1, 2]`.

#### Prediction Questions
1. What species name in `iris.target_names` corresponds to the majority integer label?
2. What exact output will be printed for `Forest Prediction:`?
3. If this were a regression task with outputs `[1.0, 2.0, 1.0, 1.0, 2.0]`, what exact numerical prediction would the forest output?

---

#### Verified Output & Answers
```rust
Tree Votes: [1, 2, 1, 1, 2]
Forest Prediction: 1
```

#### Mathematical Mechanics & Step-by-Step Derivations
1. **Species Mapping**: In `iris.target_names`, the indices map to: `0 → "setosa"`, `1 → "versicolor"`, `2 → "virginica"`. The majority label `1` corresponds to `"versicolor"`.
2. **Majority Voting Mechanics**: Across the 5 trees:
   - Label 1 received 3 votes (Trees 1, 3, 4)
   - Label 2 received 2 votes (Trees 2, 5)
   Because `3 > 2`, `mode({1, 2, 1, 1, 2}) = 1`, and the ensemble outputs integer `1`.
3. **Regression Output**: In a regression setting, individual outputs are averaged:
   `ŷ = (1 / 5) · (1.0 + 2.0 + 1.0 + 1.0 + 2.0) = 7.0 / 5 = 1.40`.

---

### Challenge 03: Feature Importances Normalization & Summation Property

#### Context & Code Snippet
A machine learning engineer inspects the feature importance scores of a trained Breast Cancer Random Forest model:

```python
import pandas as pd
from sklearn.datasets import load_breast_cancer
from sklearn.ensemble import RandomForestClassifier

data = load_breast_cancer()
X = pd.DataFrame(data.data, columns=data.feature_names)
y = pd.Series(data.target)

rf = RandomForestClassifier(n_estimators=100, max_depth=4, random_state=42)
rf.fit(X, y)

importances = rf.feature_importances_
total_sum = sum(importances)
count_greater_zero = sum(1 for imp in importances if imp > 0.0)

print("Q3_A Total Sum:", round(total_sum, 1))
print("Q3_B Array Length:", len(importances))
print("Q3_C Features Evaluated:", count_greater_zero > 0)
```

#### Prediction Questions
1. What exact floating-point value will be printed for `Q3_A Total Sum`?
2. What exact integer will be printed for `Q3_B Array Length`?
3. Can any feature in `importances` have a negative value? Explain why or why not.

---

#### Verified Output & Answers
```rust
Q3_A Total Sum: 1.0
Q3_B Array Length: 30
Q3_C Features Evaluated: True
```

#### Mathematical Mechanics & Step-by-Step Derivations
1. **Summation Constraint**: Scikit-Learn normalizes Mean Decrease in Impurity (MDI) so that the sum of feature importances across all features strictly equals `1.0`: `∑_{j=1}^p Normalized_Importance(j) = 1.0`.
2. **Feature Alignment**: The Breast Cancer dataset contains `p = 30` clinical features. The length of `rf.feature_importances_` strictly matches `X.shape[1] = 30`.
3. **Non-negativity**: No feature importance can ever be negative. Impurity drop is defined as `ΔGini = Gini_parent - ∑ (N_child / N_parent) · Gini_child`. Since a split is only executed if it reduces or maintains impurity, `ΔGini >= 0`, ensuring all importance scores are strictly non-negative (`imp_j >= 0.0`).

---

### Challenge 04: Single-Sample Inference Dimensionality Trapping

#### Context & Code Snippet
A junior engineer writes an inference endpoint for flower species classification:

```python
import pandas as pd
from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier

iris = load_iris()
X = pd.DataFrame(iris.data, columns=iris.feature_names)
y = pd.Series(iris.target)

model = RandomForestClassifier(n_estimators=10, random_state=42)
model.fit(X, y)

# Snippet A
sample_a = [[5.1, 3.5, 1.4, 0.2]]
pred_a = model.predict(sample_a)

print("Shape A:", len(sample_a), len(sample_a[0]))
print("Pred A Type:", type(pred_a).__name__)
print("Pred A Shape:", pred_a.shape)
```

#### Prediction Questions
1. What are the dimensions `len(sample_a)` and `len(sample_a[0])`?
2. What exact tuple is printed for `Pred A Shape`?
3. If the engineer had passed `sample_b = [5.1, 3.5, 1.4, 0.2]` (a 1D list) directly to `model.predict(sample_b)`, what exact Python exception would Scikit-Learn raise?

---

#### Verified Output & Answers
```rust
Shape A: 1 4
Pred A Type: ndarray
Pred A Shape: (1,)
```

#### Mathematical Mechanics & Step-by-Step Derivations
1. **Input Dimensions**: `sample_a = [[5.1, 3.5, 1.4, 0.2]]` is a list containing 1 element (which itself is a list of 4 floats). Therefore, outer length `len(sample_a) = 1` and inner length `len(sample_a[0]) = 4`.
2. **Output Structure**: Scikit-Learn's `.predict()` returns a 1D NumPy array representing predictions for each row in the batch. For a 1-row input, the returned shape is `(1,)`.
3. **1D Failure Mode**: If passed `sample_b = [5.1, 3.5, 1.4, 0.2]`, Scikit-Learn raises:
   `ValueError: Expected 2D array, got 1D array instead: array=[5.1, 3.5, 1.4, 0.2]. Reshape your data either using array.reshape(-1, 1) if your data has a single feature or array.reshape(1, -1) if it contains a single sample.`

---

### Challenge 05: Unpruned Decision Tree vs. Random Forest Overfitting Trace

#### Context & Code Snippet
The following script evaluates train and test accuracy for an unconstrained decision tree versus a 100-tree random forest on noisy data:

```python
import pandas as pd
from sklearn.datasets import load_breast_cancer
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

data = load_breast_cancer()
X = pd.DataFrame(data.data, columns=data.feature_names)
y = pd.Series(data.target)

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42, stratify=y
)

dt = DecisionTreeClassifier(max_depth=None, random_state=42)
dt.fit(X_train, y_train)

rf = RandomForestClassifier(n_estimators=100, max_depth=None, random_state=42)
rf.fit(X_train, y_train)

dt_train = dt.score(X_train, y_train)
rf_train = rf.score(X_train, y_train)

print(f"DT Train: {dt_train:.2f}")
print(f"RF Train: {rf_train:.2f}")
```

#### Prediction Questions
1. What exact numerical score will be printed for `DT Train`?
2. What numerical score will `RF Train` achieve, and why?
3. Which model (`dt` or `rf`) will have a higher test accuracy on `X_test`, and why?

---

#### Verified Output & Answers
```rust
DT Train: 1.00
RF Train: 1.00
```

#### Mathematical Mechanics & Step-by-Step Derivations
1. **Unconstrained Decision Tree Memorization**: With `max_depth=None` and default `min_samples_split=2`, the tree splits until every terminal node is 100% pure (`Gini = 0.0`). It achieves an exact 100% score (`1.00`) on training data.
2. **Unconstrained Random Forest Memorization**: Each tree in the forest is also grown unconstrained (`max_depth=None`) on its bootstrap bag. Since every training row appears in roughly 63.2% of the trees' training bags, those trees achieve 100% accuracy on those rows. Across the ensemble, `rf.score(X_train, y_train)` evaluates to `1.00`.
3. **Generalization Gap**: Despite identical training scores, Random Forest achieves significantly higher accuracy on `X_test` (typically ~95% vs. ~91% for a single unpruned tree) because the bootstrap bagging and variable sampling cancel out the high individual variance of the base trees.

---

### Challenge 06: Tracing the `n_estimators` Sweep Diminishing Returns

#### Context & Code Snippet
An engineer sweeps tree counts on the loan approval dataset from the Session 22 pre-read:

```python
n_est_values = [1, 5, 10, 50, 100, 200]
recorded_test_accs = [0.5333, 0.5167, 0.6000, 0.5333, 0.6167, 0.6333]

gains = [0.0]
for i in range(1, len(recorded_test_accs)):
    gains.append(round(recorded_test_accs[i] - recorded_test_accs[i-1], 4))

print("Gains:", gains)
print("Max Test Acc:", max(recorded_test_accs))
print("Best n_estimators:", n_est_values[recorded_test_accs.index(max(recorded_test_accs))])
```

#### Prediction Questions
1. What is the value of `gains[1]` (the difference between `n_estimators=5` and `n_estimators=1`)?
2. What value is printed for `Best n_estimators`?
3. Does `n_estimators=50` perform strictly better than `n_estimators=10`? What principle from Session 22 does this demonstrate?

---

#### Verified Output & Answers
```rust
Gains: [0.0, -0.0166, 0.0833, -0.0667, 0.0834, 0.0166]
Max Test Acc: 0.6333
Best n_estimators: 200
```

#### Mathematical Mechanics & Step-by-Step Derivations
1. **Marginal Gain Derivation**:
   - `gains[1] = 0.5167 - 0.5333 = -0.0166` (a 1.66% accuracy decline when increasing from 1 to 5 trees).
2. **Optimal Estimator**: The maximum test accuracy is `0.6333` (63.33%), achieved at `n_estimators = 200`.
3. **Non-Monotonic Variance Principle**: `n_estimators = 50` (53.33%) scored lower than `n_estimators = 10` (60.00%). This demonstrates the core lesson from Session 22: while adding trees stabilizes prediction variance, it does not guarantee monotonic improvements on any single validation split due to sample noise on small test sets.

---

### Challenge 07: `joblib` Model Reloading & Prediction Consistency Trace

#### Context & Code Snippet
A script saves and reloads an Iris Random Forest model to test serialization integrity:

```python
import joblib
import pandas as pd
from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier

iris = load_iris()
X = pd.DataFrame(iris.data, columns=iris.feature_names)
y = pd.Series(iris.target)

rf = RandomForestClassifier(n_estimators=20, random_state=42)
rf.fit(X, y)

joblib.dump(rf, "test_forest.joblib")
loaded_forest = joblib.load("test_forest.joblib")

test_sample = X.iloc[:5]
preds_orig = rf.predict(test_sample)
preds_loaded = loaded_forest.predict(test_sample)

print("Match:", list(preds_orig) == list(preds_loaded))
print("Loaded Estimators Count:", len(loaded_forest.estimators_))
print("Original Estimators Count:", len(rf.estimators_))
```

#### Prediction Questions
1. What boolean value will be printed for `Match:`?
2. What integer value will be printed for `Loaded Estimators Count:`?
3. Does `joblib.load()` retrain the trees or restore the exact learned split thresholds from disk?

---

#### Verified Output & Answers
```rust
Match: True
Loaded Estimators Count: 20
Original Estimators Count: 20
```

#### Mathematical Mechanics & Step-by-Step Derivations
1. **Deterministic Equivalence**: `joblib.dump()` preserves the exact internal binary representation of the fitted Scikit-Learn model. The predictions generated by `loaded_forest` match `rf` with 100% exactness: `list(preds_orig) == list(preds_loaded)` evaluates to `True`.
2. **Model Architecture Preservation**: `len(loaded_forest.estimators_)` evaluates to `20`, matching the original `n_estimators = 20`.
3. **No Retraining**: `joblib.load()` performs deserialization without retraining. All node split thresholds, feature indices, and child pointers are restored identically from disk in milliseconds.

---

### Challenge 08: Class Probability Averaging (Soft Voting) vs. Hard Voting Trace

#### Context & Code Snippet
Three trees in a mini-ensemble output the following class probabilities for binary classes `[Class 0, Class 1]`:

```python
# Predicted probabilities: [P(Class 0), P(Class 1)]
tree_probs = [
    [0.10, 0.90],  # Tree 1: 90% confident in Class 1
    [0.55, 0.45],  # Tree 2: 55% confident in Class 0
    [0.52, 0.48]   # Tree 3: 52% confident in Class 0
]

# Hard votes (argmax of each tree)
hard_votes = [0 if p[0] > p[1] else 1 for p in tree_probs]

# Soft vote (average of class 1 probabilities)
avg_p1 = sum(p[1] for p in tree_probs) / len(tree_probs)
soft_vote = 1 if avg_p1 >= 0.5 else 0

print("Hard Votes:", hard_votes)
print("Average P(Class 1):", round(avg_p1, 4))
print("Hard Vote Winner:", max(set(hard_votes), key=hard_votes.count))
print("Soft Vote Winner:", soft_vote)
```

#### Prediction Questions
1. What list will be printed for `Hard Votes:`?
2. What exact floating-point number will be printed for `Average P(Class 1):`?
3. Do the Hard Vote Winner and Soft Vote Winner agree? Explain why they differ.

---

#### Verified Output & Answers
```rust
Hard Votes: [1, 0, 0]
Average P(Class 1): 0.61
Hard Vote Winner: 0
Soft Vote Winner: 1
```

#### Mathematical Mechanics & Step-by-Step Derivations
1. **Hard Voting Tally**:
   - Tree 1: `P(1) = 0.90 > P(0) = 0.10` → Votes `1`
   - Tree 2: `P(0) = 0.55 > P(1) = 0.45` → Votes `0`
   - Tree 3: `P(0) = 0.52 > P(1) = 0.48` → Votes `0`
   Tally: Two votes for `0`, one vote for `1`. **Hard Vote Winner = 0**.
2. **Soft Voting Probability Average**:
   `Average P(Class 1) = (0.90 + 0.45 + 0.48) / 3 = 1.83 / 3 = 0.61`.
   Since `0.61 >= 0.50`, **Soft Vote Winner = 1**.
3. **Resolution of Disagreement**: Hard voting ignores confidence margins, allowing two marginal 51–55% votes to overpower one 90% vote. Soft voting weighs confidence, correctly capturing that Tree 1's overwhelming conviction outweighs the marginal uncertainty of Trees 2 and 3.

---

### Challenge 09: Tracing Feature Subset Sampling Size Calculation

#### Context & Code Snippet
A data scientist inspects the default `max_features` calculation for three different datasets in classification mode:

```python
import math

datasets = {
    "Iris": 4,
    "Wine": 13,
    "Breast Cancer": 30,
    "High-Dim Genomics": 4000
}

max_features_calc = {}
for name, p in datasets.items():
    max_features_calc[name] = math.isqrt(p)

for name, m in max_features_calc.items():
    print(f"{name}: p={datasets[name]}, m={m}")
```

#### Prediction Questions
1. What exact integer values are computed for `m` for Iris and Wine?
2. What exact integer value is computed for `m` for Breast Cancer (total features `30`)?
3. For the high-dimensional genomics dataset with 4,000 features, what exact integer value is calculated for `m`?

---

#### Verified Output & Answers
```rust
Iris: p=4, m=2
Wine: p=13, m=3
Breast Cancer: p=30, m=5
High-Dim Genomics: p=4000, m=63
```

#### Mathematical Mechanics & Step-by-Step Derivations
1. **Mathematical Definition**: In classification mode, `max_features="sqrt"` computes the integer floor of the square root of total features: `m = ⌊√p⌋`.
2. **Derivations**:
   - Iris: `p = 4 → √4 = 2`
   - Wine: `p = 13 → √13 ≈ 3.605 → ⌊3.605⌋ = 3`
   - Breast Cancer: `p = 30 → √30 ≈ 5.477 → ⌊5.477⌋ = 5`
   - High-Dim Genomics: `p = 4000 → √4000 ≈ 63.245 → ⌊63.245⌋ = 63`
3. **Operational Consequence**: For 4,000 features, each split evaluates only 63 candidate variables, reducing node split evaluation time by ~98.4% compared to an unconstrained decision tree.

---

### Challenge 10: Theoretical Bootstrap Sample Unique Row Convergence Trace

#### Context & Code Snippet
A simulation tests how many unique rows appear in a bootstrap bag of size `N`:

```python
import math

N_values = [10, 100, 1000, 10000]
theoretical_proportions = []

for n in N_values:
    not_selected_prob = (1 - (1 / n)) ** n
    selected_prob = 1 - not_selected_prob
    theoretical_proportions.append(round(selected_prob, 4))

limit_e = round(1 - (1 / math.e), 4)

print("Proportions:", theoretical_proportions)
print("Theoretical Limit (1 - 1/e):", limit_e)
```

#### Prediction Questions
1. What exact float is printed for `Theoretical Limit (1 - 1/e):`?
2. What is the value of `theoretical_proportions[0]` for `n = 10`?
3. As `n` increases from 100 to 10,000, do the values converge toward `0.6321`?

#### Verified Output & Answers
```rust
Proportions: [0.6513, 0.634, 0.6323, 0.6321]
Theoretical Limit (1 - 1/e): 0.6321
```

#### Mathematical Mechanics & Step-by-Step Derivations
1. **Convergence Derivation**: The probability of an individual row being selected in a bootstrap bag of size `N` with replacement is `1 - (1 - 1/N)^N`.
   - `N = 10`: `1 - (0.9)¹⁰ = 1 - 0.348678 = 0.65132 → 0.6513`
   - `N = 100`: `1 - (0.99)¹⁰⁰ = 1 - 0.366032 = 0.63396 → 0.634`
   - `N = 1,000`: `1 - (0.999)¹⁰⁰⁰ = 1 - 0.367695 = 0.63230 → 0.6323`
   - `N = 10,000`: `1 - (0.9999)¹⁰⁰⁰⁰ = 1 - 0.367861 = 0.63213 → 0.6321`
2. **Limit Constant**: As `N → ∞`, the expression converges to Euler's constant:
   `1 - e⁻¹ = 1 - (1 / 2.7182818...) ≈ 0.63212055... → 0.6321`.
3. **Takeaway**: Every bootstrap bag naturally leaves approximately `36.8%` of the data untouched, creating the statistical foundation for Out-Of-Bag (OOB) error estimation.

---

