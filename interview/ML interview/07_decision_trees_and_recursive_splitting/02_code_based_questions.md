# Topic 07: Decision Trees & Greedy Recursive Splitting
## File 02: Hands-on Scikit-Learn Coding Challenges

> **Curriculum Source**: Grounded strictly in [Session 21: Decision Trees](file:///d:/Data/Github/course/sessions/.md/2/21.%20Decision%20Trees)  
> **Orientation**: Practical applied tree mechanics, custom Gini arithmetic, depth sweeps, decision path extraction, and interpretability.  
> **Strict Constraints**: Pure Python standard library, Pandas, and Scikit-Learn only. **Zero NumPy** (`numpy` is strictly forbidden).  
> **Phase**: Complete Coding Challenge Specifications, Starter Templates, Verified Reference Solutions, Code Mechanics, and Automated Test Assertion Suites.

---

### Challenge 01: Pure Python Gini Impurity Calculator

| Attribute | Specification |
| :--- | :--- |
| **Difficulty Level** | Junior (L3) |
| **Topic Area** | Impurity Arithmetic & Node Evaluation |
| **Core Skills** | `pandas.Series.value_counts`, Gini mathematics, Zero NumPy |

#### Problem Statement
In [Session 21](file:///d:/Data/Github/course/sessions/.md/2/21.%20Decision%20Trees), Gini impurity is introduced as the quantitative metric that scores class mixture within a node: `Gini = 1 - ∑(p_i²)`. 

Write a function named `compute_node_gini` that accepts a 1D Pandas Series `y` representing target class labels at a node, computes the empirical class proportions, and returns the Gini impurity rounded to 6 decimal places. The function must return `0.0` for empty inputs or perfectly pure nodes.

#### Function Signature
```python
def compute_node_gini(y: pd.Series) -> float:
    ...
```

#### Constraints
1. Do NOT import or use `numpy`.
2. Rely exclusively on standard Python arithmetic and `pd.Series` methods.
3. Handle empty Series gracefully by returning `0.0`.
4. The output must be a standard Python `float` rounded to 6 decimal places.

#### Starter Template
```python
import pandas as pd

def compute_node_gini(y: pd.Series) -> float:
    # TODO: Handle empty input check
    # TODO: Compute empirical class proportions p_i
    # TODO: Calculate Gini = 1 - sum(p_i^2)
    # TODO: Return rounded float
    pass
```

#### Verified Reference Implementation
```python
import pandas as pd

def compute_node_gini(y: pd.Series) -> float:
    # 1. Handle empty input gracefully
    if len(y) == 0:
        return 0.0
    
    # 2. Compute empirical class counts and total sample size
    class_counts = y.value_counts()
    n = len(y)
    
    # 3. Calculate sum of squared class proportions: sum(p_i^2)
    sum_sq_proportions = sum((count / n) ** 2 for count in class_counts)
    
    # 4. Gini Impurity = 1 - sum(p_i^2)
    gini = 1.0 - sum_sq_proportions
    return round(float(gini), 6)
```

#### Code Explanation & Mechanics
- `y.value_counts()`: Extracts the frequency of each unique class label present in node `y` without requiring external NumPy arrays or hash maps.
- `sum((count / n) ** 2 for count in class_counts)`: Computes the sum of squared empirical probabilities `∑(p_i²)`. If a node contains 32 legit and 8 fraud transactions, `p_0 = 32/40 = 0.8` and `p_1 = 8/40 = 0.2`. The squared sum is `0.64 + 0.04 = 0.68`.
- `gini = 1.0 - sum_sq_proportions`: Evaluates the node impurity. For the fraud node, `1.0 - 0.68 = 0.32`. A pure node yields `1.0 - 1.0 = 0.0`, and a 50/50 binary split reaches the theoretical maximum of `0.50`.

#### Automated Test Suite
```python
import pandas as pd

# Test Case 1: Pure Node
pure_series = pd.Series([1, 1, 1, 1, 1])
assert compute_node_gini(pure_series) == 0.0, "Pure node must have Gini = 0.0"

# Test Case 2: Maximum Impurity (50/50 split)
fifty_fifty = pd.Series([0, 1, 0, 1])
assert compute_node_gini(fifty_fifty) == 0.5, "50/50 node must have Gini = 0.5"

# Test Case 3: Session 21 Fraud Node (32 legit, 8 fraud)
fraud_node = pd.Series([0] * 32 + [1] * 8)
assert round(compute_node_gini(fraud_node), 2) == 0.32, "Fraud node must have Gini = 0.32"

# Test Case 4: Multiclass Node (10 A, 10 B, 10 C)
multiclass_node = pd.Series(["A"] * 10 + ["B"] * 10 + ["C"] * 10)
assert round(compute_node_gini(multiclass_node), 4) == round(1.0 - (3 * (1/3)**2), 4)

print("Challenge 01 Tests Passed!")
```

---

### Challenge 02: Sample-Weighted Child Gini & Information Gain Evaluator

| Attribute | Specification |
| :--- | :--- |
| **Difficulty Level** | Junior (L3) |
| **Topic Area** | Split Quality & Information Gain |
| **Core Skills** | Weighted averaging, Information Gain, Zero NumPy |

#### Problem Statement
In [Session 21](file:///d:/Data/Github/course/sessions/.md/2/21.%20Decision%20Trees), candidate splits are evaluated by computing the sample-weighted Gini impurity across the resulting child nodes: `Weighted Gini = (N_left · Gini_left + N_right · Gini_right) / (N_left + N_right)`. Information gain is the reduction: `Gini_parent - Weighted Gini`.

Write a function named `evaluate_split_gain` that accepts three Pandas Series: `y_parent`, `y_left`, and `y_right`. The function must compute the parent Gini, left child Gini, right child Gini, the sample-weighted child Gini, and the Information Gain, returning all metrics in a dictionary.

#### Function Signature
```python
def evaluate_split_gain(
    y_parent: pd.Series, 
    y_left: pd.Series, 
    y_right: pd.Series
) -> dict[str, float]:
    ...
```

#### Constraints
1. Do NOT import or use `numpy`.
2. Assert that `len(y_parent) == len(y_left) + len(y_right)`.
3. Round all output dictionary float values to 4 decimal places.

#### Starter Template
```python
import pandas as pd

def evaluate_split_gain(
    y_parent: pd.Series, 
    y_left: pd.Series, 
    y_right: pd.Series
) -> dict[str, float]:
    # TODO: Verify sample preservation (parent length == left length + right length)
    # TODO: Compute individual Gini impurities using compute_node_gini logic
    # TODO: Compute weighted child Gini
    # TODO: Compute information gain = parent_gini - weighted_gini
    # TODO: Return dictionary with keys: parent_gini, left_gini, right_gini, weighted_child_gini, information_gain
    pass
```

#### Verified Reference Implementation
```python
import pandas as pd

def evaluate_split_gain(
    y_parent: pd.Series, 
    y_left: pd.Series, 
    y_right: pd.Series
) -> dict[str, float]:
    # 1. Assert sample conservation across split
    assert len(y_parent) == len(y_left) + len(y_right), "Sample counts must be conserved across splits."
    
    # 2. Compute node impurities
    parent_gini = compute_node_gini(y_parent)
    left_gini = compute_node_gini(y_left)
    right_gini = compute_node_gini(y_right)
    
    # 3. Compute sample weights
    n_parent = len(y_parent)
    n_left = len(y_left)
    n_right = len(y_right)
    
    # 4. Calculate sample-weighted child Gini
    weighted_child_gini = (n_left * left_gini + n_right * right_gini) / n_parent
    
    # 5. Compute Information Gain
    information_gain = parent_gini - weighted_child_gini
    
    return {
        "parent_gini": round(parent_gini, 6),
        "left_gini": round(left_gini, 6),
        "right_gini": round(right_gini, 6),
        "weighted_child_gini": round(weighted_child_gini, 6),
        "information_gain": round(information_gain, 6),
    }
```

#### Code Explanation & Mechanics
- `assert len(y_parent) == len(y_left) + len(y_right)`: Enforces data integrity, verifying that no samples were dropped or duplicated during candidate threshold partitioning.
- `(n_left * left_gini + n_right * right_gini) / n_parent`: Weights child impurities by their sample representation. In the Session 21 Breast Cancer split (303 left samples at 0.162 Gini and 152 right samples at 0.088 Gini across 455 total samples), the weighted child impurity is `(303 · 0.162 + 152 · 0.088) / 455 = 0.137`.
- `information_gain = parent_gini - weighted_child_gini`: Measures the net reduction in impurity (`0.470 - 0.137 = +0.333`). The greedy CART algorithm selects the split threshold that maximizes this quantity.

#### Automated Test Suite
```python
# Session 21 Breast Cancer Root Split Test
# Parent: 283 benign (0), 172 malignant (1) -> 455 total
y_parent = pd.Series([0] * 283 + [1] * 172)
# Left: 276 benign (0), 27 malignant (1) -> 303 total
y_left = pd.Series([0] * 276 + [1] * 27)
# Right: 7 benign (0), 145 malignant (1) -> 152 total
y_right = pd.Series([0] * 7 + [1] * 145)

metrics = evaluate_split_gain(y_parent, y_left, y_right)

assert round(metrics["parent_gini"], 2) == 0.47, f"Expected 0.47, got {metrics['parent_gini']}"
assert round(metrics["left_gini"], 3) == 0.162, f"Expected 0.162, got {metrics['left_gini']}"
assert round(metrics["right_gini"], 3) == 0.088, f"Expected 0.088, got {metrics['right_gini']}"
assert round(metrics["weighted_child_gini"], 3) == 0.137, f"Expected 0.137, got {metrics['weighted_child_gini']}"
assert round(metrics["information_gain"], 3) == 0.333, f"Expected 0.333, got {metrics['information_gain']}"

print("Challenge 02 Tests Passed!")
```

---

### Challenge 03: Optimal Single-Feature Split Threshold Finder

| Attribute | Specification |
| :--- | :--- |
| **Difficulty Level** | Mid-Level (L4) |
| **Topic Area** | Greedy Split Algorithm Mechanics |
| **Core Skills** | Candidate threshold generation, sorting, Information Gain optimization |

#### Problem Statement
In [Session 21](file:///d:/Data/Github/course/sessions/.md/2/21.%20Decision%20Trees), a decision tree evaluates all candidate thresholds on a continuous feature by sorting unique values and evaluating midpoints between adjacent points where classes differ.

Write a function named `find_best_split_threshold` that accepts a 1D Pandas Series `X_col` (continuous feature) and a 1D Pandas Series `y` (binary target). The function must test all midpoints between sorted unique values, determine which threshold minimizes weighted child Gini, and return a tuple: `(best_threshold, min_weighted_gini, max_information_gain)`.

#### Function Signature
```python
def find_best_split_threshold(
    X_col: pd.Series, 
    y: pd.Series
) -> tuple[float, float, float]:
    ...
```

#### Constraints
1. Do NOT import or use `numpy`.
2. Unique feature values must be sorted in ascending order; candidate thresholds are `(v_i + v_{i+1}) / 2.0`.
3. If no split improves Gini (or if all feature values are identical), return `(None, parent_gini, 0.0)`.
4. Return results rounded to 4 decimal places.

#### Starter Template
```python
import pandas as pd

def find_best_split_threshold(
    X_col: pd.Series, 
    y: pd.Series
) -> tuple[float, float, float]:
    # TODO: Calculate parent Gini
    # TODO: Extract and sort unique values of X_col
    # TODO: Generate midpoints between adjacent sorted unique values
    # TODO: For each midpoint, partition y into left (X_col <= t) and right (X_col > t)
    # TODO: Calculate weighted Gini for each candidate
    # TODO: Track threshold with minimum weighted Gini (maximum gain)
    # TODO: Return (best_threshold, min_weighted_gini, max_information_gain)
    pass
```

#### Verified Reference Implementation
```python
import pandas as pd

def find_best_split_threshold(
    X_col: pd.Series, 
    y: pd.Series
) -> tuple[float | None, float, float]:
    parent_gini = compute_node_gini(y)
    unique_vals = sorted(X_col.unique())
    
    # Edge case: If feature is constant, no valid split exists
    if len(unique_vals) <= 1:
        return None, round(parent_gini, 4), 0.0
    
    best_thresh = None
    min_weighted_gini = float("inf")
    best_gain = -1.0
    n_total = len(y)
    
    # Evaluate midpoints between all adjacent sorted unique values
    for i in range(len(unique_vals) - 1):
        thresh = (unique_vals[i] + unique_vals[i + 1]) / 2.0
        left_mask = X_col <= thresh
        right_mask = ~left_mask
        
        y_left = y[left_mask]
        y_right = y[right_mask]
        
        if len(y_left) == 0 or len(y_right) == 0:
            continue
            
        left_gini = compute_node_gini(y_left)
        right_gini = compute_node_gini(y_right)
        
        weighted_gini = (len(y_left) * left_gini + len(y_right) * right_gini) / n_total
        gain = parent_gini - weighted_gini
        
        # Track threshold minimizing weighted child Gini
        if weighted_gini < min_weighted_gini:
            min_weighted_gini = weighted_gini
            best_thresh = thresh
            best_gain = gain
            
    if best_thresh is None or best_gain <= 0.0:
        return None, round(parent_gini, 4), 0.0
        
    return round(best_thresh, 4), round(min_weighted_gini, 4), round(best_gain, 4)
```

#### Code Explanation & Mechanics
- `sorted(X_col.unique())`: Orders distinct continuous feature values to systematically evaluate adjacent boundaries without redundant comparisons.
- `thresh = (unique_vals[i] + unique_vals[i + 1]) / 2.0`: Employs CART's canonical midpoint formula. Between credit scores 650.0 and 680.0, the candidate boundary is `(650 + 680) / 2 = 665.0`.
- `y_left = y[left_mask]` and `y_right = y[right_mask]`: Slices the target series using boolean indexing, preserving sample alignment with zero NumPy dependencies.
- `if weighted_gini < min_weighted_gini`: Tracks the optimal split. If a threshold achieves 100% purity on both child nodes, `min_weighted_gini = 0.0` and `best_gain = parent_gini`.

#### Automated Test Suite
```python
# Synthetic sample with clear separation at credit_score = 665.5
scores = pd.Series([550.0, 600.0, 650.0, 680.0, 720.0, 780.0])
approved = pd.Series([0, 0, 0, 1, 1, 1])

best_thresh, best_gini, best_gain = find_best_split_threshold(scores, approved)

assert best_thresh == 665.0, f"Expected threshold 665.0, got {best_thresh}"
assert best_gini == 0.0, f"Expected perfect purity 0.0, got {best_gini}"
assert best_gain == 0.5, f"Expected max gain 0.5, got {best_gain}"

print("Challenge 03 Tests Passed!")
```

---

### Challenge 04: Train vs. Test Depth-Sweep & Overfitting Detector

| Attribute | Specification |
| :--- | :--- |
| **Difficulty Level** | Junior (L3) |
| **Topic Area** | Hyperparameter Regularization & Model Validation |
| **Core Skills** | `DecisionTreeClassifier(max_depth=d)`, Pandas DataFrame structuring |

#### Problem Statement
In [Session 21](file:///d:/Data/Github/course/sessions/.md/2/21.%20Decision%20Trees), sweeping `max_depth` across `[1, 2, 3, 5, 8, None]` reveals the exact point where training accuracy climbs while test accuracy stalls or degrades, identifying the onset of overfitting.

Write a function named `run_depth_sweep_audit` that accepts training and testing data splits and a list of integer/None depth values. The function must fit a `DecisionTreeClassifier(random_state=42)` for each depth, compute training and testing accuracy scores, and return a structured summary DataFrame. It must also identify the optimal depth that maximizes test accuracy.

#### Function Signature
```python
def run_depth_sweep_audit(
    X_train: pd.DataFrame, 
    y_train: pd.Series, 
    X_test: pd.DataFrame, 
    y_test: pd.Series, 
    depths: list[int | None]
) -> tuple[pd.DataFrame, int | None]:
    ...
```

#### Constraints
1. Do NOT import or use `numpy`.
2. Fix `random_state=42` on every `DecisionTreeClassifier` instance.
3. The returned DataFrame must have columns: `['max_depth', 'train_acc', 'test_acc', 'accuracy_gap']`, where `accuracy_gap = train_acc - test_acc`.
4. Accuracies must be rounded to 4 decimal places.

#### Starter Template
```python
import pandas as pd
from sklearn.tree import DecisionTreeClassifier

def run_depth_sweep_audit(
    X_train: pd.DataFrame, 
    y_train: pd.Series, 
    X_test: pd.DataFrame, 
    y_test: pd.Series, 
    depths: list[int | None]
) -> tuple[pd.DataFrame, int | None]:
    # TODO: Iterate through depths
    # TODO: Fit DecisionTreeClassifier(max_depth=d, random_state=42)
    # TODO: Score train and test accuracy
    # TODO: Calculate gap = train_acc - test_acc
    # TODO: Find depth that maximizes test_acc (if tie, select lowest depth)
    # TODO: Return (summary_df, optimal_depth)
    pass
```

#### Verified Reference Implementation
```python
import pandas as pd
from sklearn.tree import DecisionTreeClassifier

def run_depth_sweep_audit(
    X_train: pd.DataFrame, 
    y_train: pd.Series, 
    X_test: pd.DataFrame, 
    y_test: pd.Series, 
    depths: list[int | None]
) -> tuple[pd.DataFrame, int | None]:
    records = []
    best_depth = None
    max_test_acc = -1.0
    
    for d in depths:
        clf = DecisionTreeClassifier(max_depth=d, random_state=42)
        clf.fit(X_train, y_train)
        
        train_acc = round(float(clf.score(X_train, y_train)), 4)
        test_acc = round(float(clf.score(X_test, y_test)), 4)
        gap = round(train_acc - test_acc, 4)
        
        depth_label = str(d) if d is not None else "None"
        records.append({
            "max_depth": depth_label,
            "train_acc": train_acc,
            "test_acc": test_acc,
            "accuracy_gap": gap,
        })
        
        # Track optimal depth maximizing generalization
        if test_acc > max_test_acc:
            max_test_acc = test_acc
            best_depth = d
            
    summary_df = pd.DataFrame(records)
    return summary_df, best_depth
```

#### Code Explanation & Mechanics
- `DecisionTreeClassifier(max_depth=d, random_state=42)`: Sweeps candidate depth constraints from shallow decision stumps (`max_depth=1`) to unpruned memorizers (`max_depth=None`).
- `train_acc - test_acc`: Directly computes the overfitting gap. When `max_depth=None`, `train_acc` typically reaches 1.0 (100%), while `test_acc` plateaus or declines, causing the gap to widen significantly.
- `summary_df = pd.DataFrame(records)`: Encapsulates the sweep metrics into a clean audit DataFrame for hyperparameter selection and stakeholder reporting.

#### Automated Test Suite
```python
# Using standard loan mock data
data = {
    "age": [25, 45, 35, 50, 23, 40, 60, 30, 22, 55] * 10,
    "income": [30000, 80000, 50000, 110000, 25000, 65000, 120000, 45000, 28000, 95000] * 10,
    "credit_score": [600, 750, 680, 800, 580, 710, 790, 640, 590, 760] * 10,
    "approved": [0, 1, 0, 1, 0, 1, 1, 0, 0, 1] * 10
}
df = pd.DataFrame(data)
X_tr, X_te = df.iloc[:80, :-1], df.iloc[80:, :-1]
y_tr, y_te = df.iloc[:80, -1], df.iloc[80:, -1]

depths_to_test = [1, 2, 3, 5, None]
summary_df, best_depth = run_depth_sweep_audit(X_tr, y_tr, X_te, y_te, depths_to_test)

assert isinstance(summary_df, pd.DataFrame)
assert list(summary_df.columns) == ['max_depth', 'train_acc', 'test_acc', 'accuracy_gap']
assert len(summary_df) == 5
assert summary_df.loc[summary_df['max_depth'] == 'None', 'train_acc'].values[0] == 1.0

print("Challenge 04 Tests Passed!")
```

---

### Challenge 05: Decision Tree Prediction Path Tracing Engine

| Attribute | Specification |
| :--- | :--- |
| **Difficulty Level** | Mid-Level (L4) |
| **Topic Area** | Model Explainability & Tree Traversal |
| **Core Skills** | `tree.decision_path`, `tree.tree_` feature/threshold extraction |

#### Problem Statement
In [Session 21](file:///d:/Data/Github/course/sessions/.md/2/21.%20Decision%20Trees), Scikit-Learn's `decision_path` is used to trace a single applicant's traversal through the tree to produce a plain-language audit rule: `"Node 0: credit_score = 734.0 > 665.50"`.

Write a function named `trace_sample_decision_path` that accepts a fitted `DecisionTreeClassifier`, a list of feature names, and a 1-row Pandas DataFrame `sample`. The function must extract every node traversed and return a list of formatted condition strings explaining the path taken down to the final predicted class.

#### Function Signature
```python
def trace_sample_decision_path(
    tree_model: DecisionTreeClassifier, 
    feature_names: list[str], 
    sample: pd.DataFrame
) -> list[str]:
    ...
```

#### Constraints
1. Do NOT import or use `numpy`.
2. Slicing of the sparse CSR matrix must use standard Python slicing on `indices` and `indptr`.
3. Intermediate nodes must be formatted as: `"Node <id>: <feature_name> = <val> <op> <threshold:.2f}"`, where `<op>` is either `"<= "` or `"> "`.
4. The terminal leaf node must be formatted as: `"Leaf node <id>: predict class <label>"`.

#### Starter Template
```python
import pandas as pd
from sklearn.tree import DecisionTreeClassifier

def trace_sample_decision_path(
    tree_model: DecisionTreeClassifier, 
    feature_names: list[str], 
    sample: pd.DataFrame
) -> list[str]:
    # TODO: Extract leaf_id via tree_model.apply(sample)[0]
    # TODO: Extract node_indicator via tree_model.decision_path(sample)
    # TODO: Extract traversed node IDs from CSR pointers
    # TODO: Iterate through traversed node IDs
    # TODO: For decision nodes, get feature index and threshold from tree_model.tree_
    # TODO: Compare sample value against threshold and format string
    # TODO: For leaf node, append prediction string
    # TODO: Return list of rule strings
    pass
```

#### Verified Reference Implementation
```python
import pandas as pd
from sklearn.tree import DecisionTreeClassifier

def trace_sample_decision_path(
    tree_model: DecisionTreeClassifier, 
    feature_names: list[str], 
    sample: pd.DataFrame
) -> list[str]:
    # 1. Extract sparse indicator matrix and leaf ID
    node_indicator = tree_model.decision_path(sample)
    leaf_id = tree_model.apply(sample)[0]
    
    # 2. Extract node index sequence for row 0 from CSR pointers
    node_index = node_indicator.indices[
        node_indicator.indptr[0] : node_indicator.indptr[1]
    ]
    
    tree_ = tree_model.tree_
    path_descriptions = []
    
    # 3. Traverse path nodes
    for node_id in node_index:
        if node_id == leaf_id:
            pred_class = int(tree_model.predict(sample)[0])
            path_descriptions.append(f"Leaf node {node_id}: predict class {pred_class}")
        else:
            feat_idx = tree_.feature[node_id]
            feat_name = feature_names[feat_idx]
            threshold = tree_.threshold[node_id]
            val = float(sample.iloc[0, feat_idx])
            
            op = "<= " if val <= threshold else "> "
            path_descriptions.append(
                f"Node {node_id}: {feat_name} = {val} {op} {threshold:.2f}"
            )
            
    return path_descriptions
```

#### Code Explanation & Mechanics
- `node_indicator.indices[node_indicator.indptr[0] : node_indicator.indptr[1]]`: Extracts the sequence of node IDs traversed by the sample from Scikit-Learn's Compressed Sparse Row (CSR) matrix using pure Python slicing.
- `tree_.feature[node_id]` & `tree_.threshold[node_id]`: Direct access to Scikit-Learn's underlying Cython tree arrays, retrieving the exact splitting variable index and numeric decision threshold.
- `op = "<= " if val <= threshold else "> "`: Compares the applicant's observed feature value against the threshold to document whether the branch took the left or right subtree.

#### Automated Test Suite
```python
from sklearn.tree import DecisionTreeClassifier

# Fit simple known tree
X = pd.DataFrame({"score": [500, 600, 700, 800], "income": [20, 30, 40, 50]})
y = pd.Series([0, 0, 1, 1])
model = DecisionTreeClassifier(max_depth=2, random_state=42).fit(X, y)

sample_row = pd.DataFrame({"score": [750], "income": [45]})
rules = trace_sample_decision_path(model, ["score", "income"], sample_row)

assert len(rules) >= 2, "Expected at least root and leaf nodes"
assert "Leaf node" in rules[-1], "Last rule must be a leaf node prediction"
assert "score" in rules[0], "First rule must test 'score'"

print("Challenge 05 Tests Passed!")
```

---

### Challenge 06: Leaf Node Sample Density & Class Distribution Extractor

| Attribute | Specification |
| :--- | :--- |
| **Difficulty Level** | Junior (L3) |
| **Topic Area** | Tree Graph Diagnostics |
| **Core Skills** | `tree.tree_.value`, `tree.tree_.n_node_samples`, leaf inspection |

#### Problem Statement
To detect whether a leaf node is predicting from a healthy sample size or a fragile single-sample outlier, an engineer must inspect the internal leaf characteristics.

Write a function named `inspect_prediction_leaf` that takes a fitted `DecisionTreeClassifier`, a training feature matrix `X`, and a 1-row DataFrame `sample`. The function must determine which leaf node the sample falls into, extract the total training samples that reached that leaf, the class sample counts, and the empirical class probabilities.

#### Function Signature
```python
def inspect_prediction_leaf(
    tree_model: DecisionTreeClassifier, 
    sample: pd.DataFrame
) -> dict[str, any]:
    ...
```

#### Constraints
1. Do NOT import or use `numpy`. Convert all internal Cython arrays to pure Python lists/ints/floats.
2. Return a dictionary containing:
   - `"leaf_node_id"`: int
   - `"n_samples_in_leaf"`: int
   - `"class_counts"`: list of ints
   - `"predicted_class"`: int
   - `"confidence"`: float (proportion of majority class in the leaf, rounded to 4 decimals)

#### Starter Template
```python
import pandas as pd
from sklearn.tree import DecisionTreeClassifier

def inspect_prediction_leaf(
    tree_model: DecisionTreeClassifier, 
    sample: pd.DataFrame
) -> dict[str, any]:
    # TODO: Determine leaf_id via tree_model.apply(sample)[0]
    # TODO: Extract n_node_samples for that leaf from tree_model.tree_
    # TODO: Extract class counts from tree_model.tree_.value[leaf_id][0]
    # TODO: Calculate majority class and empirical confidence
    # TODO: Return formatted dictionary
    pass
```

#### Verified Reference Implementation
```python
import pandas as pd
from sklearn.tree import DecisionTreeClassifier

def inspect_prediction_leaf(
    tree_model: DecisionTreeClassifier, 
    sample: pd.DataFrame
) -> dict[str, any]:
    # 1. Identify leaf node ID
    leaf_id = int(tree_model.apply(sample)[0])
    tree_ = tree_model.tree_
    
    # 2. Extract sample density and class distribution
    n_samples = int(tree_.n_node_samples[leaf_id])
    raw_counts = tree_.value[leaf_id][0]
    
    # Support both raw count arrays and normalized proportion arrays
    if sum(raw_counts) <= 1.05 and n_samples > 1:
        class_counts = [int(round(c * n_samples)) for c in raw_counts]
    else:
        class_counts = [int(round(c)) for c in raw_counts]
        
    # 3. Predict class and majority confidence
    pred_class = int(tree_model.predict(sample)[0])
    total_samples = sum(class_counts)
    confidence = round(max(class_counts) / total_samples, 4) if total_samples > 0 else 0.0
    
    return {
        "leaf_node_id": leaf_id,
        "n_samples_in_leaf": n_samples,
        "class_counts": class_counts,
        "predicted_class": pred_class,
        "confidence": confidence,
    }
```

#### Code Explanation & Mechanics
- `tree_model.apply(sample)[0]`: Returns the integer node index of the terminal leaf where the query sample lands.
- `tree_.n_node_samples[leaf_id]`: Retrieves the total number of training instances that fell into this specific leaf. If `n_samples == 1`, the prediction is vulnerable to outlier memorization.
- `confidence = max(class_counts) / sum(class_counts)`: Computes empirical leaf confidence. If a leaf has 3 samples and all 3 are class 1, confidence is 1.0 (100% pure).

#### Automated Test Suite
```python
X = pd.DataFrame({"feat": [1, 2, 3, 4, 5, 6]})
y = pd.Series([0, 0, 0, 1, 1, 1])
clf = DecisionTreeClassifier(max_depth=1, random_state=42).fit(X, y)

sample_test = pd.DataFrame({"feat": [5.5]})
leaf_info = inspect_prediction_leaf(clf, sample_test)

assert leaf_info["n_samples_in_leaf"] == 3
assert leaf_info["class_counts"] == [0, 3] or leaf_info["class_counts"] == [0.0, 3.0]
assert leaf_info["predicted_class"] == 1
assert leaf_info["confidence"] == 1.0

print("Challenge 06 Tests Passed!")
```

---

### Challenge 07: Feature Importance Normalizer & Low-Contribution Pruner

| Attribute | Specification |
| :--- | :--- |
| **Difficulty Level** | Junior (L3) |
| **Topic Area** | Feature Selection & Importance Analysis |
| **Core Skills** | `tree.feature_importances_`, filtering, dictionary mapping |

#### Problem Statement
In [Session 21](file:///d:/Data/Github/course/sessions/.md/2/21.%20Decision%20Trees), `feature_importances_` reveals each variable's share of total impurity reduction. Features with negligible importance (like `loan_amount` at 0.025) contribute minimally to decision boundaries and can be pruned.

Write a function named `filter_informative_features` that accepts a fitted `DecisionTreeClassifier`, a list of feature names, and an importance cutoff threshold (default `0.05`). The function must map features to their importance scores, verify that scores sum to 1.0, and return two lists: `retained_features` (importance >= threshold) and `pruned_features` (importance < threshold).

#### Function Signature
```python
def filter_informative_features(
    tree_model: DecisionTreeClassifier, 
    feature_names: list[str], 
    min_importance: float = 0.05
) -> dict[str, any]:
    ...
```

#### Constraints
1. Do NOT import or use `numpy`.
2. Retained features must be sorted in descending order of importance.
3. The returned dictionary must contain:
   - `"importance_map"`: dict mapping `feature_name -> float (rounded to 4 decimals)`
   - `"retained_features"`: list of strings
   - `"pruned_features"`: list of strings

#### Starter Template
```python
from sklearn.tree import DecisionTreeClassifier

def filter_informative_features(
    tree_model: DecisionTreeClassifier, 
    feature_names: list[str], 
    min_importance: float = 0.05
) -> dict[str, any]:
    # TODO: Extract raw importances from tree_model.feature_importances_
    # TODO: Build feature -> importance dictionary
    # TODO: Filter retained (>= min_importance) and pruned (< min_importance)
    # TODO: Sort retained features descending by importance score
    # TODO: Return formatted dictionary
    pass
```

#### Verified Reference Implementation
```python
import pandas as pd
from sklearn.tree import DecisionTreeClassifier

def filter_informative_features(
    tree_model: DecisionTreeClassifier, 
    feature_names: list[str], 
    min_importance: float = 0.05
) -> dict[str, any]:
    # 1. Map raw feature importances to feature names
    raw_importances = tree_model.feature_importances_
    importance_map = {
        name: round(float(imp), 4)
        for name, imp in zip(feature_names, raw_importances)
    }
    
    # 2. Filter retained features (>= threshold) sorted descending
    retained_features = [
        name for name, imp in importance_map.items() 
        if imp >= min_importance
    ]
    retained_features.sort(key=lambda name: importance_map[name], reverse=True)
    
    # 3. Filter pruned features (< threshold) sorted ascending
    pruned_features = [
        name for name, imp in importance_map.items() 
        if imp < min_importance
    ]
    pruned_features.sort(key=lambda name: importance_map[name])
    
    return {
        "importance_map": importance_map,
        "retained_features": retained_features,
        "pruned_features": pruned_features,
    }
```

#### Code Explanation & Mechanics
- `tree_model.feature_importances_`: Retrieves normalized Mean Decrease in Impurity (MDI) across all decision splits, summing to exactly 1.0.
- `importance_map`: Associates column names with their respective MDI scores, enabling programmatic feature pruning and domain validation.
- `retained_features.sort(key=..., reverse=True)`: Prioritizes the most impactful predictors (e.g., `credit_score` at 0.4486 and `income` at 0.3780) while discarding uninformative variables (e.g., `loan_amount` at 0.025).

#### Automated Test Suite
```python
X = pd.DataFrame({
    "credit_score": [500, 600, 700, 800] * 10,
    "income": [40, 20, 50, 30] * 10,
    "noise_col": [1, 2, 1, 2] * 10
})
y = pd.Series([0, 0, 1, 1] * 10)
tree = DecisionTreeClassifier(max_depth=2, random_state=42).fit(X, y)

res = filter_informative_features(tree, list(X.columns), min_importance=0.05)

assert "credit_score" in res["retained_features"]
assert "noise_col" in res["pruned_features"]
assert sum(res["importance_map"].values()) >= 0.999

print("Challenge 07 Tests Passed!")
```

---

### Challenge 08: Mathematical Verification of Monotonic Scale Invariance

| Attribute | Specification |
| :--- | :--- |
| **Difficulty Level** | Mid-Level (L4) |
| **Topic Area** | Algorithmic Invariance & Scale Robustness |
| **Core Skills** | Proving scale invariance, threshold verification, Zero NumPy |

#### Problem Statement
In [Session 21](file:///d:/Data/Github/course/sessions/.md/2/21.%20Decision%20Trees), the pre-read explicitly notes that multiplying a feature by 1,000 does not alter a single split decision.

Write a function named `verify_scale_invariance` that trains a `DecisionTreeClassifier` on raw features and a second tree on features multiplied by an arbitrary positive scalar factor `k`. The function must mathematically assert that both trees produce identical training accuracy, identical testing accuracy, and that every split threshold in the scaled tree equals exactly `k` times the threshold in the raw tree.

#### Function Signature
```python
def verify_scale_invariance(
    X_train: pd.DataFrame, 
    y_train: pd.Series, 
    X_test: pd.DataFrame, 
    y_test: pd.Series, 
    scale_factor: float = 1000.0, 
    max_depth: int = 3
) -> dict[str, bool]:
    ...
```

#### Constraints
1. Do NOT import or use `numpy`.
2. Fix `random_state=42` on both tree instances.
3. Assert that `tree_raw.score(X_test, y_test) == tree_scaled.score(X_test * scale_factor, y_test)`.
4. Return a dictionary reporting whether accuracies and scaled split thresholds matched.

#### Starter Template
```python
import pandas as pd
from sklearn.tree import DecisionTreeClassifier

def verify_scale_invariance(
    X_train: pd.DataFrame, 
    y_train: pd.Series, 
    X_test: pd.DataFrame, 
    y_test: pd.Series, 
    scale_factor: float = 1000.0, 
    max_depth: int = 3
) -> dict[str, bool]:
    # TODO: Fit raw tree on X_train, y_train
    # TODO: Create X_train_scaled = X_train * scale_factor and X_test_scaled = X_test * scale_factor
    # TODO: Fit scaled tree on X_train_scaled, y_train
    # TODO: Compare train scores and test scores
    # TODO: Compare internal tree thresholds (scaled threshold == raw threshold * scale_factor)
    # TODO: Return boolean verification dictionary
    pass
```

#### Verified Reference Implementation
```python
import pandas as pd
from sklearn.tree import DecisionTreeClassifier

def verify_scale_invariance(
    X_train: pd.DataFrame, 
    y_train: pd.Series, 
    X_test: pd.DataFrame, 
    y_test: pd.Series, 
    scale_factor: float = 1000.0, 
    max_depth: int = 3
) -> dict[str, bool]:
    # 1. Fit tree on raw unscaled features
    tree_raw = DecisionTreeClassifier(max_depth=max_depth, random_state=42)
    tree_raw.fit(X_train, y_train)
    
    # 2. Scale features by positive scalar k
    X_train_scaled = X_train * scale_factor
    X_test_scaled = X_test * scale_factor
    
    # 3. Fit second tree on scaled features
    tree_scaled = DecisionTreeClassifier(max_depth=max_depth, random_state=42)
    tree_scaled.fit(X_train_scaled, y_train)
    
    # 4. Compare performance metrics
    raw_train_score = tree_raw.score(X_train, y_train)
    scaled_train_score = tree_scaled.score(X_train_scaled, y_train)
    train_identical = bool(raw_train_score == scaled_train_score)
    
    raw_test_score = tree_raw.score(X_test, y_test)
    scaled_test_score = tree_scaled.score(X_test_scaled, y_test)
    test_identical = bool(raw_test_score == scaled_test_score)
    
    # 5. Verify threshold proportionality: scaled_thresh == raw_thresh * scale_factor
    raw_thresh = tree_raw.tree_.threshold
    scaled_thresh = tree_scaled.tree_.threshold
    
    thresholds_proportional = True
    for r_t, s_t in zip(raw_thresh, scaled_thresh):
        if r_t != -2.0:  # Cython sentinel -2 denotes leaf nodes
            expected_scaled = r_t * scale_factor
            if abs(s_t - expected_scaled) > 1e-4:
                thresholds_proportional = False
                break
                
    return {
        "train_accuracy_identical": train_identical,
        "test_accuracy_identical": test_identical,
        "thresholds_scaled_proportionally": thresholds_proportional,
    }
```

#### Code Explanation & Mechanics
- `X_train * scale_factor`: Multiplies feature values by positive scalar `k` (e.g. 1,000). Because monotonic order is strictly invariant (`x_i <= x_j <==> k · x_i <= k · x_j`), the rank sequence of splits is identical.
- `raw_train_score == scaled_train_score`: Confirms that feature scaling has 0.0% impact on model accuracy or decision boundary topology.
- `s_t == r_t * scale_factor`: Proves mathematically that Scikit-Learn simply scales the internal threshold cutoffs by `k` while preserving the identical underlying partitioning logic.

#### Automated Test Suite
```python
X_tr = pd.DataFrame({"f1": [1.0, 2.0, 3.0, 4.0], "f2": [10.0, 20.0, 30.0, 40.0]})
y_tr = pd.Series([0, 0, 1, 1])
X_te = pd.DataFrame({"f1": [1.5, 3.5], "f2": [15.0, 35.0]})
y_te = pd.Series([0, 1])

audit = verify_scale_invariance(X_tr, y_tr, X_te, y_te, scale_factor=500.0, max_depth=1)

assert audit["train_accuracy_identical"] is True
assert audit["test_accuracy_identical"] is True
assert audit["thresholds_scaled_proportionally"] is True

print("Challenge 08 Tests Passed!")
```

---

### Challenge 09: Breast Cancer Feature Reducer & Overfitting Gap Auditor

| Attribute | Specification |
| :--- | :--- |
| **Difficulty Level** | Mid-Level (L4) |
| **Topic Area** | Overfitting Mitigation & Feature Subsetting |
| **Core Skills** | Feature slicing, overfitting gap calculation, Scikit-Learn evaluation |

#### Problem Statement
In [Session 21](file:///d:/Data/Github/course/sessions/.md/2/21.%20Decision%20Trees), the practice exercise directs the student to retrain the Breast Cancer classifier using only the first 10 of the 30 available features (`X[:, :10]`) and compare test accuracy against the full 30-feature baseline to observe how feature reduction shrinks the overfitting gap.

Write a function named `audit_feature_reduction_impact` that fits an unpruned `DecisionTreeClassifier(random_state=0)` on the full feature set and on a reduced feature subset (first `k` columns), computing the train accuracy, test accuracy, and the overfitting gap `(train_acc - test_acc)` for both models.

#### Function Signature
```python
def audit_feature_reduction_impact(
    X_train: pd.DataFrame, 
    y_train: pd.Series, 
    X_test: pd.DataFrame, 
    y_test: pd.Series, 
    k_features: int = 10
) -> dict[str, any]:
    ...
```

#### Constraints
1. Do NOT import or use `numpy`. Use pure Pandas slicing (`.iloc[:, :k_features]`).
2. Fix `random_state=0` on both `DecisionTreeClassifier` instances.
3. Return dictionary containing:
   - `"full_model"`: `{"train_acc": float, "test_acc": float, "overfitting_gap": float}`
   - `"reduced_model"`: `{"train_acc": float, "test_acc": float, "overfitting_gap": float}`
   - `"gap_reduction"`: float (full gap minus reduced gap)

#### Starter Template
```python
import pandas as pd
from sklearn.tree import DecisionTreeClassifier

def audit_feature_reduction_impact(
    X_train: pd.DataFrame, 
    y_train: pd.Series, 
    X_test: pd.DataFrame, 
    y_test: pd.Series, 
    k_features: int = 10
) -> dict[str, any]:
    # TODO: Fit full tree on all columns
    # TODO: Compute full model train, test, and gap
    # TODO: Slice first k_features via .iloc[:, :k_features]
    # TODO: Fit reduced tree on sliced features
    # TODO: Compute reduced model train, test, and gap
    # TODO: Return audit dictionary
    pass
```

#### Verified Reference Implementation
```python
import pandas as pd
from sklearn.tree import DecisionTreeClassifier

def audit_feature_reduction_impact(
    X_train: pd.DataFrame, 
    y_train: pd.Series, 
    X_test: pd.DataFrame, 
    y_test: pd.Series, 
    k_features: int = 10
) -> dict[str, any]:
    # 1. Fit full unpruned tree on all features
    full_tree = DecisionTreeClassifier(random_state=0)
    full_tree.fit(X_train, y_train)
    full_tr_acc = round(float(full_tree.score(X_train, y_train)), 4)
    full_te_acc = round(float(full_tree.score(X_test, y_test)), 4)
    full_gap = round(full_tr_acc - full_te_acc, 4)
    
    # 2. Slice first k features using pure Pandas indexing
    X_train_red = X_train.iloc[:, :k_features]
    X_test_red = X_test.iloc[:, :k_features]
    
    # 3. Fit reduced tree on sliced features
    red_tree = DecisionTreeClassifier(random_state=0)
    red_tree.fit(X_train_red, y_train)
    red_tr_acc = round(float(red_tree.score(X_train_red, y_train)), 4)
    red_te_acc = round(float(red_tree.score(X_test_red, y_test)), 4)
    red_gap = round(red_tr_acc - red_te_acc, 4)
    
    # 4. Measure gap reduction
    gap_reduction = round(full_gap - red_gap, 4)
    
    return {
        "full_model": {
            "train_acc": full_tr_acc,
            "test_acc": full_te_acc,
            "overfitting_gap": full_gap,
        },
        "reduced_model": {
            "train_acc": red_tr_acc,
            "test_acc": red_te_acc,
            "overfitting_gap": red_gap,
        },
        "gap_reduction": gap_reduction,
    }
```

#### Code Explanation & Mechanics
- `X_train.iloc[:, :k_features]`: Slices the first `k` predictor columns with zero NumPy overhead, mirroring the Session 21 Breast Cancer feature reduction exercise.
- `full_tr_acc - full_te_acc`: Quantifies how much variance/overfitting the full feature space introduces. With 30 features, unconstrained trees memorize noisy dimensions.
- `gap_reduction`: Evaluates whether restricting the feature space curtails overfitting and brings training performance closer to realistic testing scores.

#### Automated Test Suite
```python
# Mock 30-feature dataset
cols = {f"feat_{i}": [float(i * j) for j in range(50)] for i in range(30)}
df_mock = pd.DataFrame(cols)
y_mock = pd.Series([j % 2 for j in range(50)])

X_tr, X_te = df_mock.iloc[:40], df_mock.iloc[40:]
y_tr, y_te = y_mock.iloc[:40], y_mock.iloc[40:]

res = audit_feature_reduction_impact(X_tr, y_tr, X_te, y_te, k_features=5)

assert "full_model" in res and "reduced_model" in res
assert "gap_reduction" in res
assert res["full_model"]["train_acc"] >= res["reduced_model"]["train_acc"]

print("Challenge 09 Tests Passed!")
```

---

### Challenge 10: Adverse Action Plain-Language Loan Explainer

| Attribute | Specification |
| :--- | :--- |
| **Difficulty Level** | Mid-Level (L4) |
| **Topic Area** | Production Compliance & Auditing |
| **Core Skills** | `decision_path` string parsing, regulatory compliance generation |

#### Problem Statement
Under financial lending regulations (e.g., the Equal Credit Opportunity Act), an automated loan rejection must be accompanied by an Adverse Action notice detailing the exact threshold criteria the applicant failed.

Write a function named `generate_adverse_action_notice` that accepts a fitted `DecisionTreeClassifier`, a list of feature names, a dictionary mapping feature names to human-readable labels (e.g., `'credit_score': 'Credit Score'`), and a 1-row rejected applicant DataFrame. The function must trace the decision path and format a formal Adverse Action letter detailing which specific financial rules led to rejection.

#### Function Signature
```python
def generate_adverse_action_notice(
    tree_model: DecisionTreeClassifier, 
    feature_names: list[str], 
    display_names: dict[str, str], 
    applicant: pd.DataFrame
) -> str:
    ...
```

#### Constraints
1. Do NOT import or use `numpy`.
2. Verify that `tree_model.predict(applicant)[0] == 0` (Rejected). If approved, raise a `ValueError("Applicant was approved; adverse action not applicable.")`.
3. The letter must list every condition traversed and explicitly state the applicant's observed value, the model's threshold, and the final rejection decision.

#### Starter Template
```python
import pandas as pd
from sklearn.tree import DecisionTreeClassifier

def generate_adverse_action_notice(
    tree_model: DecisionTreeClassifier, 
    feature_names: list[str], 
    display_names: dict[str, str], 
    applicant: pd.DataFrame
) -> str:
    # TODO: Verify applicant is rejected (class 0)
    # TODO: Extract decision path node IDs
    # TODO: Extract feature indices and thresholds from tree_model.tree_
    # TODO: Build human-readable bulleted condition statements
    # TODO: Format and return formal notice string
    pass
```

#### Verified Reference Implementation
```python
import pandas as pd
from sklearn.tree import DecisionTreeClassifier

def generate_adverse_action_notice(
    tree_model: DecisionTreeClassifier, 
    feature_names: list[str], 
    display_names: dict[str, str], 
    applicant: pd.DataFrame
) -> str:
    # 1. Verify applicant was rejected
    pred = int(tree_model.predict(applicant)[0])
    if pred == 1:
        raise ValueError("Applicant was approved; adverse action not applicable.")
        
    # 2. Extract decision path node sequence
    node_indicator = tree_model.decision_path(applicant)
    node_indices = node_indicator.indices[
        node_indicator.indptr[0] : node_indicator.indptr[1]
    ]
    leaf_id = tree_model.apply(applicant)[0]
    tree_ = tree_model.tree_
    
    # 3. Format itemized failure reasons
    conditions = []
    for node_id in node_indices:
        if node_id != leaf_id:
            feat_idx = tree_.feature[node_id]
            raw_name = feature_names[feat_idx]
            display_name = display_names.get(raw_name, raw_name)
            threshold = tree_.threshold[node_id]
            val = float(applicant.iloc[0, feat_idx])
            
            if val <= threshold:
                cond_text = f"{display_name} of {val} was at or below the approval threshold of {threshold:.2f}"
            else:
                cond_text = f"{display_name} of {val} was above the permitted threshold of {threshold:.2f}"
            conditions.append(cond_text)
            
    # 4. Assemble formal compliance letter
    notice = [
        "========================================",
        "        ADVERSE ACTION NOTICE           ",
        "========================================",
        "Decision: Rejected / Credit Denied",
        "",
        "In accordance with the Equal Credit Opportunity Act (ECOA),",
        "the principal reasons for this credit decision are:",
        "",
    ]
    for idx, cond in enumerate(conditions, 1):
        notice.append(f"  {idx}. {cond}")
        
    notice.extend([
        "",
        "If you have questions regarding this assessment,",
        "you have the right to request a formal manual credit review.",
        "========================================",
    ])
    return "\n".join(notice)
```

#### Code Explanation & Mechanics
- `pred == 1 -> raise ValueError`: Enforces regulatory logic: Adverse Action notices are strictly required for denied credit applications.
- `display_names.get(raw_name, raw_name)`: Maps internal machine learning database column names (`credit_score`, `income`) to human-readable consumer financial terms (`Credit Score`, `Annual Income`).
- `\n.join(notice)`: Generates a deterministic, audit-compliant legal document directly from the model's decision path, proving why constrained decision trees are prized in regulated fintech.

#### Automated Test Suite
```python
X = pd.DataFrame({"credit_score": [750, 550, 720, 580], "income": [80, 25, 70, 30]})
y = pd.Series([1, 0, 1, 0])
model = DecisionTreeClassifier(max_depth=2, random_state=42).fit(X, y)

rejected_applicant = pd.DataFrame({"credit_score": [580], "income": [30]})
display_map = {"credit_score": "Credit Score", "income": "Annual Income"}

notice = generate_adverse_action_notice(model, ["credit_score", "income"], display_map, rejected_applicant)

assert "ADVERSE ACTION NOTICE" in notice
assert "Credit Score" in notice
assert "Rejected" in notice

print("Challenge 10 Tests Passed!")
```
