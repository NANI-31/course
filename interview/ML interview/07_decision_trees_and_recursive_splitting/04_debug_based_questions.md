# Topic 07: Decision Trees & Greedy Recursive Splitting
## File 04: Diagnostic & Bug Fixing Challenges

> **Curriculum Source**: Grounded strictly in [Session 21: Decision Trees](file:///d:/Data/Github/course/sessions/.md/2/21.%20Decision%20Trees)  
> **Orientation**: Practical diagnostic debugging, identifying silent tree-building bugs, resolving Scikit-Learn tree attribute errors, and preventing unregularized memorization.  
> **Strict Constraints**: Pure Python standard library, Pandas, and Scikit-Learn only. **Zero NumPy** (`numpy` is strictly forbidden).  
> **Phase**: Complete Reported Symptoms, Buggy Code Snippets, Diagnostic Tasks, Root Cause Analyses, and Corrected Production Implementations.

---

### Bug 01: The Unpruned Memorization Trap — Omission of Depth Regularization

#### Reported Symptom
A junior engineer trains a decision tree classifier on the Breast Cancer dataset (30 features) and reports a "flawless" 100% training score. However, in production, the model misclassifies roughly 1 out of every 10 patients, and the clinical team complains that the model relies on bizarre, hyper-narrow rules with 7 levels of branching.

#### Buggy Code
```python
import pandas as pd
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

data = load_breast_cancer()
X = pd.DataFrame(data.data, columns=data.feature_names)
y = pd.Series(data.target)

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=0
)

# Fitting tree without hyperparameter constraints
model = DecisionTreeClassifier(random_state=0)
model.fit(X_train, y_train)

print(f"Train Accuracy: {model.score(X_train, y_train) * 100:.2f}%")
print(f"Test Accuracy:  {model.score(X_test, y_test) * 100:.2f}%")
```

#### Diagnostic Tasks
1. Identify the exact configuration flaw on line 17 that leads to uncontrolled memorization.
2. Explain the diagnostic meaning of having a 100% training score alongside a ~90.35% test score.
3. Provide the corrected code introducing sensible pre-pruning constraints.

#### Diagnostic Breakdown & Root Cause
- **Line Causing Bug**: `model = DecisionTreeClassifier(random_state=0)`.
- **Root Cause**: By leaving `max_depth=None` and `min_samples_split=2` (the defaults), the algorithm splits recursively until every leaf is 100% pure (`Gini = 0.0`), growing down to 7 levels of depth. It memorizes individual patient measurement quirks rather than general pathology boundaries.
- **The Lesson Reality**: As established in Session 21, 100% training accuracy in a decision tree is a warning sign of severe overfitting, not a sign of quality.

#### Corrected Code
```python
# Correct: Pre-prune tree to control depth and minimum sample thresholds
model = DecisionTreeClassifier(
    max_depth=3,            # Restrict question chain to 3 levels
    min_samples_split=10,   # Prohibit splitting tiny, noisy sample subsets
    min_samples_leaf=5,     # Ensure leaves represent reliable sample cohorts
    random_state=0
)
model.fit(X_train, y_train)

print(f"Regularized Train Accuracy: {model.score(X_train, y_train) * 100:.2f}%")
print(f"Regularized Test Accuracy:  {model.score(X_test, y_test) * 100:.2f}%")
```

---

### Bug 02: Redundant Feature Scaling Pipeline Overhead

#### Reported Symptom
A machine learning engineer puts a `StandardScaler` into a Scikit-Learn `Pipeline` before a `DecisionTreeClassifier`, claiming it is mandatory to prevent features with large dollar values (e.g., `loan_amount`) from dominating small-magnitude features (e.g., `age`). The senior architect rejects the PR.

#### Buggy Code
```python
import pandas as pd
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier

# Building pipeline for loan approval
pipeline = Pipeline([
    ("scaler", StandardScaler()),
    ("tree", DecisionTreeClassifier(max_depth=3, random_state=42))
])

pipeline.fit(X_train, y_train)
```

#### Diagnostic Tasks
1. Why is the `StandardScaler` step completely unnecessary for a standalone Decision Tree?
2. Explain the mathematical principle of monotonic scale invariance in tree split selection.
3. Write the simplified, production-grade pipeline without redundant scaling steps.

#### Diagnostic Breakdown & Root Cause
- **Line Causing Bug**: `("scaler", StandardScaler())`.
- **Root Cause**: Decision trees evaluate boolean inequalities (`feature_val <= threshold`) based strictly on sorted rank order. Multiplying or shifting feature values preserves order perfectly (`x1 <= x2 <==> f(x1) <= f(x2)`). Scaling does not change a single split decision, node sample count, or accuracy score.
- **Production Impact**: Unnecessary scaling introduces superfluous CPU latency in inference pipelines and complicates interpretability when reading split thresholds.

#### Corrected Code
```python
# Correct: Train DecisionTreeClassifier directly on raw unscaled features
pipeline = Pipeline([
    ("tree", DecisionTreeClassifier(max_depth=3, random_state=42))
])

pipeline.fit(X_train, y_train)
```

---

### Bug 03: Continuous Target Mismatch in DecisionTreeClassifier

#### Reported Symptom
A developer building a real estate pricing service attempts to train a `DecisionTreeClassifier` to predict continuous house prices. The script immediately crashes at runtime with `ValueError: Unknown label type: 'continuous'`.

#### Buggy Code
```python
import pandas as pd
from sklearn.tree import DecisionTreeClassifier

# Continuous home prices target
df = pd.DataFrame({
    "sqft": [1200, 1500, 2000, 2500],
    "bedrooms": [2, 3, 3, 4],
    "price": [250000.50, 310000.00, 420000.75, 550000.00]
})

X = df[["sqft", "bedrooms"]]
y = df["price"]

# Attempting classification on continuous numeric target
model = DecisionTreeClassifier(max_depth=2, random_state=42)
model.fit(X, y)  # Crashes with ValueError
```

#### Diagnostic Tasks
1. Identify why `DecisionTreeClassifier` cannot accept `price` as its target variable.
2. Explain what loss metric classification trees use (Gini) vs. what regression trees require (MSE).
3. Write the corrected code using the appropriate tree model.

#### Diagnostic Breakdown & Root Cause
- **Line Causing Bug**: `model = DecisionTreeClassifier(max_depth=2, random_state=42)`.
- **Root Cause**: `price` is a continuous floating-point number. `DecisionTreeClassifier` expects discrete categorical class labels to compute Gini impurity (`1 - ∑(p_i²)`). Continuous floats have infinite distinct values, making categorical Gini arithmetic invalid.
- **The Correct Formulation**: Predicting continuous numerical values requires variance reduction via `DecisionTreeRegressor`.

#### Corrected Code
```python
from sklearn.tree import DecisionTreeRegressor

# Correct: Use DecisionTreeRegressor for continuous numeric targets
model = DecisionTreeRegressor(max_depth=2, random_state=42)
model.fit(X, y)
```

---

### Bug 04: The Unweighted Gini Averaging Error

#### Reported Symptom
A data scientist writes a custom validation function to verify Scikit-Learn's split quality at a node. The function's calculated child impurity does not match Scikit-Learn's internal Information Gain, erroneously rejecting valid splits.

#### Buggy Code
```python
def calculate_custom_split_purity(gini_left: float, gini_right: float) -> float:
    # Calculating simple arithmetic average of child Ginis
    average_gini = (gini_left + gini_right) / 2.0
    return average_gini
```

#### Diagnostic Tasks
1. Identify the mathematical flaw in taking an unweighted arithmetic average of child Gini values.
2. Using the cricket strike-rate analogy from Session 21, explain why sample sizes must weight child impurities.
3. Write the corrected weighted child Gini function.

#### Diagnostic Breakdown & Root Cause
- **Line Causing Bug**: `average_gini = (gini_left + gini_right) / 2.0`.
- **Root Cause**: Child nodes almost never contain equal numbers of samples. If a split sends 490 samples to a left child with Gini=0.45 and 10 samples to a right child with Gini=0.0, the unweighted average is `(0.45 + 0.0) / 2 = 0.225`. In reality, 98% of the data remains highly impure.
- **The Lecture Rule**: Child impurities must be weighted by their sample counts: `(N_left · Gini_left + N_right · Gini_right) / (N_left + N_right)`.

#### Corrected Code
```python
def calculate_custom_split_purity(
    gini_left: float, 
    n_left: int, 
    gini_right: float, 
    n_right: int
) -> float:
    # Correct: Sample-weighted average
    total_samples = n_left + n_right
    if total_samples == 0:
        return 0.0
    weighted_gini = (n_left * gini_left + n_right * gini_right) / total_samples
    return weighted_gini
```

---

### Bug 05: The Training Set Hyperparameter Tuning Trap

#### Reported Symptom
A junior engineer writes a hyperparameter tuning loop to select the optimal `max_depth` for a loan approval classifier. The loop systematically picks `max_depth=None`, deploying a completely unregularized tree to production that fails to generalize.

#### Buggy Code
```python
import pandas as pd
from sklearn.tree import DecisionTreeClassifier

depths = [1, 2, 3, 5, 8, None]
best_depth = None
best_acc = -1.0

for d in depths:
    clf = DecisionTreeClassifier(max_depth=d, random_state=42)
    clf.fit(X_train, y_train)
    
    # Flawed evaluation on training data
    train_score = clf.score(X_train, y_train)
    
    if train_score > best_acc:
        best_acc = train_score
        best_depth = d

print(f"Optimal selected depth: {best_depth}")  # Always prints 'None'
```

#### Diagnostic Tasks
1. Identify why evaluating `train_score` inside a tuning loop is structurally flawed.
2. Explain the mathematical monotonicity of decision tree training accuracy with depth.
3. Write the corrected tuning loop using holdout validation or cross-validation.

#### Diagnostic Breakdown & Root Cause
- **Line Causing Bug**: `train_score = clf.score(X_train, y_train)` and `if train_score > best_acc`.
- **Root Cause**: Training accuracy in a decision tree is monotonically non-decreasing with depth. Every additional split either improves training purity or leaves it unchanged. Therefore, evaluating on `X_train` guarantees that `max_depth=None` will always win the loop with 100% accuracy.
- **The Fix**: Hyperparameters must be evaluated strictly on unseen validation data (`X_val, y_val`) or via K-Fold Cross-Validation.

#### Corrected Code
```python
# Correct: Evaluate hyperparameter performance on holdout test/validation data
best_depth = None
best_val_acc = -1.0

for d in depths:
    clf = DecisionTreeClassifier(max_depth=d, random_state=42)
    clf.fit(X_train, y_train)
    
    # Evaluate strictly on unseen validation/test data
    val_score = clf.score(X_val, y_val)
    
    if val_score > best_val_acc:
        best_val_acc = val_score
        best_depth = d

print(f"Optimal generalized depth: {best_depth}")
```

---

### Bug 06: Leaf Node Index Out-of-Bounds in Cython Attribute Extraction

#### Reported Symptom
An engineer writes a script to inspect split thresholds across all nodes in a fitted tree using `tree.tree_.threshold`. When the script iterates into terminal leaf nodes, it extracts bizarre negative thresholds like `-2.0`, corrupting downstream rule reports.

#### Buggy Code
```python
from sklearn.tree import DecisionTreeClassifier

tree = DecisionTreeClassifier(max_depth=2, random_state=42).fit(X_train, y_train)

# Attempting to print split condition for every node in the graph
for node_id in range(tree.tree_.node_count):
    feature_idx = tree.tree_.feature[node_id]
    thresh = tree.tree_.threshold[node_id]
    feature_name = feature_names[feature_idx]  # Throws IndexError on leaves (-2)!
    print(f"Node {node_id}: {feature_name} <= {thresh:.2f}")
```

#### Diagnostic Tasks
1. What placeholder values does Scikit-Learn store in `tree.tree_.feature` and `tree.tree_.threshold` for terminal leaf nodes?
2. Identify why `feature_names[feature_idx]` crashes with `IndexError` on leaf nodes.
3. Write the corrected node iteration logic that differentiates decision nodes from leaf nodes.

#### Diagnostic Breakdown & Root Cause
- **Line Causing Bug**: `feature_name = feature_names[feature_idx]`.
- **Root Cause**: Leaf nodes do not perform splits. Scikit-Learn stores placeholder sentinel values: `tree.tree_.feature[leaf_node] == -2` and `tree.tree_.threshold[leaf_node] == -2.0`.
- **The Crash**: Trying to look up `feature_names[-2]` references the second-to-last item or crashes if the list is short, producing completely erroneous split rules.

#### Corrected Code
```python
# Correct: Check if node is a leaf node before extracting split conditions
for node_id in range(tree.tree_.node_count):
    # Leaf nodes have children_left == -1 and feature == -2
    if tree.tree_.children_left[node_id] == -1:
        majority_class = tree.tree_.value[node_id][0].argmax()
        print(f"Leaf Node {node_id}: Predict Class {majority_class}")
    else:
        feature_idx = tree.tree_.feature[node_id]
        thresh = tree.tree_.threshold[node_id]
        feature_name = feature_names[feature_idx]
        print(f"Decision Node {node_id}: {feature_name} <= {thresh:.2f}")
```

---

### Bug 07: Identifier Leakage Driving Genuine Feature Importances to Zero

#### Reported Symptom
In a loan approval pipeline, the fitted decision tree achieves 100% training accuracy. However, when inspecting `tree.feature_importances_`, `applicant_id` has an importance of 0.98, while `credit_score` and `income` have 0.00.

#### Buggy Code
```python
import pandas as pd
from sklearn.tree import DecisionTreeClassifier

df = pd.read_csv("loan_applications.csv")
# Columns: applicant_id, age, income, credit_score, loan_amount, approved

# Accidental inclusion of applicant_id in feature matrix X
X = df[["applicant_id", "age", "income", "credit_score", "loan_amount"]]
y = df["approved"]

tree = DecisionTreeClassifier(random_state=42)
tree.fit(X, y)

print("Importances:", dict(zip(X.columns, tree.feature_importances_)))
```

#### Diagnostic Tasks
1. Identify why high-cardinality unique identifiers like `applicant_id` destroy tree feature importances.
2. Explain the greedy MDI split bias toward unique identifier columns.
3. Write the corrected feature selection code.

#### Diagnostic Breakdown & Root Cause
- **Line Causing Bug**: `X = df[["applicant_id", "age", "income", "credit_score", "loan_amount"]]`.
- **Root Cause**: `applicant_id` has as many unique values as there are rows. The greedy split search algorithm finds that splitting on `applicant_id <= threshold` allows it to isolate individual rows instantly, maximizing immediate Gini reduction.
- **Production Disaster**: The model memorizes historical IDs. On new applicants with new IDs, the model's predictions are completely arbitrary.

#### Corrected Code
```python
# Correct: Explicitly drop non-predictive identifiers before modeling
X = df.drop(columns=["applicant_id", "approved"])
y = df["approved"]

tree = DecisionTreeClassifier(max_depth=3, random_state=42)
tree.fit(X, y)

print("Clean Importances:", dict(zip(X.columns, tree.feature_importances_)))
```

---

### Bug 08: Non-Deterministic Root Split Divergence Across Runs

#### Reported Symptom
An applied ML engineer runs a decision tree training script on two identical servers. Server A selects `credit_score` at the root node, while Server B selects `income` at the root node, resulting in completely different downstream rule explanations.

#### Buggy Code
```python
from sklearn.tree import DecisionTreeClassifier

# Omitting random_state
tree_model = DecisionTreeClassifier(max_depth=3)
tree_model.fit(X_train, y_train)

print("Root split feature:", feature_names[tree_model.tree_.feature[0]])
```

#### Diagnostic Tasks
1. Why does Scikit-Learn's `DecisionTreeClassifier` produce different trees when multiple features achieve identical Information Gain?
2. Identify the missing parameter on line 4 required for reproducible tree generation.
3. Write the corrected code freezing split tie-breaking behavior.

#### Diagnostic Breakdown & Root Cause
- **Line Causing Bug**: `tree_model = DecisionTreeClassifier(max_depth=3)`.
- **Root Cause**: When two candidate features or thresholds yield the exact same weighted Gini impurity drop, Scikit-Learn must break the tie. In `DecisionTreeClassifier`, tie-breaking evaluates a random permutation of features. Without setting `random_state`, the pseudo-random generator produces different tie-break selections across runs or platforms.
- **The Consequence**: Because decision trees have high variance, picking a different feature at the root cascades into an entirely different tree architecture.

#### Corrected Code
```python
# Correct: Always pin random_state for deterministic tie-breaking
tree_model = DecisionTreeClassifier(max_depth=3, random_state=42)
tree_model.fit(X_train, y_train)

print("Deterministic root split feature:", feature_names[tree_model.tree_.feature[0]])
```

---

### Bug 09: Confusing `min_samples_split` with `min_samples_leaf`

#### Reported Symptom
A healthcare data team requires that every automated diagnosis rule represent at least 15 historical patients to ensure clinical safety. The engineer sets `min_samples_split=15`, but an audit discovers a terminal leaf node containing only 1 patient.

#### Buggy Code
```python
from sklearn.tree import DecisionTreeClassifier

# Engineer intended to guarantee at least 15 samples per terminal leaf
clinical_tree = DecisionTreeClassifier(
    max_depth=5,
    min_samples_split=15,  # Flawed assumption
    random_state=42
)
clinical_tree.fit(X_train, y_train)
```

#### Diagnostic Tasks
1. Explain why setting `min_samples_split=15` does NOT prevent leaves with only 1 sample from forming.
2. What hyperparameter explicitly controls the minimum sample floor of terminal leaf nodes?
3. Write the corrected configuration satisfying clinical compliance.

#### Diagnostic Breakdown & Root Cause
- **Line Causing Bug**: `min_samples_split=15`.
- **Root Cause**: `min_samples_split=15` checks the sample count of the *parent* node before splitting. If a parent node has 16 samples, it is allowed to split. If the optimal split threshold divides those 16 samples into 15 in the left child and 1 in the right child, the split is executed legally, producing a fragile 1-sample leaf node!
- **The Compliance Solution**: To enforce a minimum sample count in the resulting leaves, the engineer must set `min_samples_leaf=15`.

#### Corrected Code
```python
# Correct: Set min_samples_leaf to enforce terminal leaf sample bounds
clinical_tree = DecisionTreeClassifier(
    max_depth=5,
    min_samples_leaf=15,   # Guarantees EVERY leaf has >= 15 samples
    random_state=42
)
clinical_tree.fit(X_train, y_train)
```

---

### Bug 10: Inverted Gini Impurity Arithmetic in Custom Splitter

#### Reported Symptom
An engineer writing an in-house decision tree library observes that their custom tree selects the worst possible splits, deliberately separating pure nodes into maximally mixed 50/50 nodes.

#### Buggy Code
```python
def compute_node_impurity(y: list[int]) -> float:
    # Calculating Gini impurity from target list
    n = len(y)
    if n == 0:
        return 0.0
    p0 = y.count(0) / n
    p1 = y.count(1) / n
    
    # Inverted formula
    gini = p0**2 + p1**2
    return gini
```

#### Diagnostic Tasks
1. Identify the mathematical inversion on line 10.
2. Explain what `p0² + p1²` represents versus `1 - (p0² + p1²)`.
3. Provide the corrected Gini impurity function.

#### Diagnostic Breakdown & Root Cause
- **Line Causing Bug**: `gini = p0**2 + p1**2`.
- **Root Cause**: The engineer calculated the Herfindahl-Hirschman index (purity), omitting `1 - ...`.
  - For a pure node `(1.0, 0.0)`: `1.0² + 0.0² = 1.0` (highest score).
  - For a 50/50 node `(0.5, 0.5)`: `0.5² + 0.5² = 0.50` (lowest score).
- **The Disaster**: Because decision tree algorithms greedily *minimize* the criterion, minimizing `p0² + p1²` actively selects splits that produce the maximally disordered 50/50 splits!

#### Corrected Code
```python
def compute_node_impurity(y: list[int]) -> float:
    # Correct: Gini Impurity = 1 - sum(p_i^2)
    n = len(y)
    if n == 0:
        return 0.0
    p0 = y.count(0) / n
    p1 = y.count(1) / n
    
    gini = 1.0 - (p0**2 + p1**2)
    return gini
```
