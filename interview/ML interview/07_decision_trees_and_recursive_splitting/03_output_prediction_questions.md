# Topic 07: Decision Trees & Greedy Recursive Splitting
## File 03: Code Tracing & Output Prediction Challenges

> **Curriculum Source**: Grounded strictly in [Session 21: Decision Trees](file:///d:/Data/Github/course/sessions/.md/2/21.%20Decision%20Trees)  
> **Orientation**: Mental code tracing, array dimension analysis, node traversal tracking, parameter interpretation, and runtime mechanics without executing code.  
> **Strict Constraints**: Pure Python standard library, Pandas, and Scikit-Learn only. **Zero NumPy** (`numpy` is strictly forbidden).  
> **Phase**: Complete Code Tracing Snippets, Structured Prediction Questions, Verified Outputs, and Step-by-Step Mathematical Mechanics.

---

### Challenge 01: Root Node Cython Attribute Extraction (`tree_`)

#### Code Snippet
```python
import pandas as pd
from sklearn.tree import DecisionTreeClassifier

# Mocking loan approval data with exact class balance from Session 21 Pre-Read
# 240 training samples: 91 Rejected (class 0), 149 Approved (class 1)
data = {
    "age": [25.0] * 91 + [45.0] * 149,
    "income": [35000.0] * 91 + [85000.0] * 149,
    "credit_score": [580.0] * 91 + [740.0] * 149,
    "loan_amount": [50000.0] * 91 + [120000.0] * 149,
    "approved": [0] * 91 + [1] * 149
}
df = pd.DataFrame(data)
X = df[["age", "income", "credit_score", "loan_amount"]]
y = df["approved"]

tree = DecisionTreeClassifier(max_depth=3, random_state=42)
tree.fit(X, y)

print("Root samples:", int(tree.tree_.n_node_samples[0]))
print("Root impurity:", round(float(tree.tree_.impurity[0]), 4))
print("Root value counts:", [int(c) for c in tree.tree_.value[0][0]])
```

#### Prediction Questions
1. What exact integer will be printed for `Root samples`?
2. What exact floating-point number (to 4 decimal places) will be printed for `Root impurity`?
3. What list of two integers will be printed for `Root value counts`?

#### Verified Output & Answers
```rust
Root samples: 240
Root impurity: 0.4708
Root value counts: [91, 149]
```

#### Step-by-Step Mechanics
1. **Sample Count**: The root node is node `0`. Before any split, it holds all 240 training samples (`tree_.n_node_samples[0] = 240`).
2. **Proportions**:
   - `p_rejected = 91 / 240 = 0.37916667`
   - `p_approved = 149 / 240 = 0.62083333`
3. **Impurity Calculation**:
   - `Gini = 1 - (0.37916667² + 0.62083333²) = 1 - (0.14376736 + 0.38543403) = 1 - 0.52920139 = 0.47079861 ≈ 0.4708`.
4. **Value Array**: In binary classification, `tree_.value[0][0]` stores the raw counts for class 0 and class 1: `[91, 149]`.

---

### Challenge 02: `tree.apply(X)` Leaf ID Mapping vs. `tree.predict(X)`

#### Code Snippet
```python
import pandas as pd
from sklearn.tree import DecisionTreeClassifier

X_train = pd.DataFrame({"score": [500.0, 600.0, 700.0, 800.0]})
y_train = pd.Series([0, 0, 1, 1])

# Depth-1 Decision Stump
tree = DecisionTreeClassifier(max_depth=1, random_state=42)
tree.fit(X_train, y_train)

X_test = pd.DataFrame({"score": [550.0, 750.0]})

leaf_ids = [int(i) for i in tree.apply(X_test)]
predictions = [int(p) for p in tree.predict(X_test)]

print("Leaf IDs:", leaf_ids)
print("Predictions:", predictions)
print("Root feature index:", int(tree.tree_.feature[0]))
print("Root threshold:", float(tree.tree_.threshold[0]))
```

#### Prediction Questions
1. What will be the printed list of integer `Leaf IDs` for `X_test`?
2. What will be the printed list of integer `Predictions` for `X_test`?
3. What is the root split threshold determined by the algorithm?

#### Verified Output & Answers
```rust
Leaf IDs: [1, 2]
Predictions: [0, 1]
Root feature index: 0
Root threshold: 650.0
```

#### Step-by-Step Mechanics
1. **Threshold**: The midpoints between sorted unique values are `(500+600)/2 = 550`, `(600+700)/2 = 650`, `(700+800)/2 = 750`. Splitting at `score <= 650.0` perfectly divides the data into left child `{500, 600}` (both class 0) and right child `{700, 800}` (both class 1).
2. **Node Numbering**: Root is node `0`. Its left child is node `1` (Leaf 1), and its right child is node `2` (Leaf 2).
3. **Routing**:
   - `550.0 <= 650.0` -> routes to Left Child (Node `1`), which has majority class `0`.
   - `750.0 > 650.0` -> routes to Right Child (Node `2`), which has majority class `1`.

---

### Challenge 03: Decision Path Sparse Traversal Dimensions

#### Code Snippet
```python
import pandas as pd
from sklearn.tree import DecisionTreeClassifier

# Fitting a tree with 3 nodes (1 root split, 2 leaves)
X = pd.DataFrame({"f1": [1.0, 2.0, 3.0, 4.0]})
y = pd.Series([0, 0, 1, 1])

tree = DecisionTreeClassifier(max_depth=1, random_state=42).fit(X, y)

sample = pd.DataFrame({"f1": [2.5]})
dp = tree.decision_path(sample)

print("Decision path shape:", dp.shape)
print("Number of non-zero entries:", dp.nnz)
print("Traversed node indices:", list(dp.indices))
```

#### Prediction Questions
1. What is the 2D tuple shape of `dp`?
2. How many non-zero entries (`dp.nnz`) exist in the path matrix for this 1-sample evaluation?
3. What are the exact integer indices in `dp.indices`?

#### Verified Output & Answers
```rust
Decision path shape: (1, 3)
Number of non-zero entries: 2
Traversed node indices: [0, 1]
```

#### Step-by-Step Mechanics
1. **Matrix Dimensions**: `decision_path` returns a CSR matrix of shape `(n_samples, n_nodes)`. A depth-1 tree has exactly 3 nodes (Node 0 = root, Node 1 = left leaf, Node 2 = right leaf). Since 1 sample was passed, shape is `(1, 3)`.
2. **Traversal**: Sample `f1 = 2.5 <= 2.5` routes to Node 0 (root), then to Node 1 (left leaf).
3. **Non-zero Count**: The sample touches exactly 2 nodes (Node 0 and Node 1), so `dp.nnz = 2` and `indices = [0, 1]`.

---

### Challenge 04: Pure Node Splitting & Gini Termination

#### Code Snippet
```python
import pandas as pd
from sklearn.tree import DecisionTreeClassifier

# All samples belong to the identical positive class
X = pd.DataFrame({"age": [20, 25, 30, 35, 40]})
y = pd.Series([1, 1, 1, 1, 1])

tree = DecisionTreeClassifier(max_depth=5, random_state=42)
tree.fit(X, y)

print("Tree node count:", tree.tree_.node_count)
print("Root Gini:", float(tree.tree_.impurity[0]))
print("Root left child:", int(tree.tree_.children_left[0]))
print("Root right child:", int(tree.tree_.children_right[0]))
```

#### Prediction Questions
1. What will be printed for `Tree node count`?
2. What will be printed for `Root Gini`?
3. What integer values represent `Root left child` and `Root right child` when a node does not split?

#### Verified Output & Answers
```rust
Tree node count: 1
Root Gini: 0.0
Root left child: -1
Root right child: -1
```

#### Step-by-Step Mechanics
1. **Purity**: Target `y` has 100% class 1: `p_1 = 1.0`. `Gini = 1 - 1.0² = 0.0`.
2. **Splitting Criteria**: A node with Gini = 0.0 is already perfectly pure. No split can decrease impurity further.
3. **Termination**: The root node is immediately declared a terminal leaf node. The entire tree consists of a single node (`node_count = 1`). In Scikit-Learn's tree representation, terminal leaf nodes have children pointers set to `-1`.

---

### Challenge 05: Depth Sweep Trajectory on Non-Linear XOR Data

#### Code Snippet
```python
import pandas as pd
from sklearn.tree import DecisionTreeClassifier

# Non-linear synthetic XOR problem
# Class 1 when x1 and x2 have opposite signs, Class 0 when same signs
data = {
    "x1": [-2, -1,  1,  2, -2, -1,  1,  2],
    "x2": [-2, -1, -2, -1,  2,  1,  2,  1],
    "y":  [ 0,  0,  1,  1,  1,  1,  0,  0]
}
df = pd.DataFrame(data)
X = df[["x1", "x2"]]
y = df["y"]

stump = DecisionTreeClassifier(max_depth=1, random_state=42).fit(X, y)
depth2 = DecisionTreeClassifier(max_depth=2, random_state=42).fit(X, y)

print("Depth 1 train score:", round(stump.score(X, y), 2))
print("Depth 2 train score:", round(depth2.score(X, y), 2))
```

#### Prediction Questions
1. Can a depth-1 decision stump separate an XOR pattern? What will be its `Depth 1 train score`?
2. What will be the `Depth 2 train score`?

#### Verified Output & Answers
```rust
Depth 1 train score: 0.5
Depth 2 train score: 1.0
```

#### Step-by-Step Mechanics
1. **Depth 1 Failure on XOR**: A single split tests only `x1 <= t` or `x2 <= t`. In an XOR distribution, any vertical or horizontal line cuts through an equal number of 0s and 1s, achieving zero Information Gain. The stump predicts majority class with accuracy `4 / 8 = 0.50` (50%).
2. **Depth 2 Solution**: At depth 2, the tree first splits on `x1 <= 0`, and then in each child branch splits on `x2 <= 0`. This isolates all 4 quadrants cleanly, achieving 100% training accuracy (`8 / 8 = 1.0`).

---

### Challenge 06: Mathematical Scale Invariance Verification

#### Code Snippet
```python
import pandas as pd
from sklearn.tree import DecisionTreeClassifier

X_raw = pd.DataFrame({"salary": [30000.0, 45000.0, 70000.0, 95000.0]})
y = pd.Series([0, 0, 1, 1])

# Raw model
tree_raw = DecisionTreeClassifier(max_depth=1, random_state=42).fit(X_raw, y)

# Transformed model: multiply salary by 100, add 500,000
X_transformed = (X_raw * 100.0) + 500000.0
tree_transformed = DecisionTreeClassifier(max_depth=1, random_state=42).fit(X_transformed, y)

print("Raw threshold:", float(tree_raw.tree_.threshold[0]))
print("Transformed threshold:", float(tree_transformed.tree_.threshold[0]))
print("Scores match exactly:", tree_raw.score(X_raw, y) == tree_transformed.score(X_transformed, y))
```

#### Prediction Questions
1. What is the raw threshold chosen by the algorithm?
2. What is the transformed threshold chosen by the algorithm?
3. Does `Scores match exactly` evaluate to `True` or `False`?

#### Verified Output & Answers
```rust
Raw threshold: 57500.0
Transformed threshold: 6250000.0
Scores match exactly: True
```

#### Step-by-Step Mechanics
1. **Raw Split**: The boundary between class 0 and class 1 lies between 45,000 and 70,000. Midpoint = `(45000 + 70000) / 2 = 57500.0`.
2. **Transformed Split**: Applying the monotonic linear formula to 57,500:
   `57500.0 × 100.0 + 500000.0 = 5750000.0 + 500000.0 = 6250000.0`.
3. **Equivalence**: The sorted order of applicants is identical. Both models achieve identical 1.0 accuracy.

---

### Challenge 07: Probabilistic Confidence (`predict_proba`) in Impure Leaves

#### Code Snippet
```python
import pandas as pd
from sklearn.tree import DecisionTreeClassifier

# 10 samples: 7 benign (0), 3 malignant (1)
X = pd.DataFrame({"radius": [10.0, 11.0, 12.0, 13.0, 14.0, 15.0, 16.0, 17.0, 18.0, 19.0]})
y = pd.Series([0, 0, 0, 0, 0, 0, 0, 1, 1, 1])

# Setting max_leaf_nodes to 2 (1 split) at radius <= 16.5
# Left child: 7 samples (all 0)
# Right child: 3 samples (all 1)
# Now introduce 1 noisy label: sample with radius 18.0 is labeled 0
y_noisy = pd.Series([0, 0, 0, 0, 0, 0, 0, 1, 0, 1])

clf = DecisionTreeClassifier(max_depth=1, random_state=42).fit(X, y_noisy)

# Test applicant with radius 18.5 (falls into right leaf)
applicant = pd.DataFrame({"radius": [18.5]})
probs = [round(float(p), 4) for p in clf.predict_proba(applicant)[0]]

print("Predicted class:", int(clf.predict(applicant)[0]))
print("Class probabilities:", probs)
```

#### Prediction Questions
1. What is the predicted hard class label?
2. What are the exact empirical probabilities in `probs`?

#### Verified Output & Answers
```rust
Predicted class: 1
Class probabilities: [0.3333, 0.6667]
```

#### Step-by-Step Mechanics
1. **Leaf Partition**: The split at `radius <= 16.5` places the first 7 samples in the left leaf and the last 3 samples (`radius 17.0, 18.0, 19.0`) in the right leaf.
2. **Right Leaf Counts**: The right leaf contains 3 samples with labels `[1, 0, 1]` -> 1 count of class 0, and 2 counts of class 1.
3. **Probabilities**:
   - `P(class 0) = 1 / 3 ≈ 0.3333`
   - `P(class 1) = 2 / 3 ≈ 0.6667`
4. **Prediction**: Majority class is `1` (66.7% confidence).

---

### Challenge 08: `min_samples_split` Early Stopping & Node Counts

#### Code Snippet
```python
import pandas as pd
from sklearn.tree import DecisionTreeClassifier

# 8 samples
X = pd.DataFrame({"val": [1, 2, 3, 4, 5, 6, 7, 8]})
y = pd.Series([0, 0, 0, 0, 1, 1, 1, 1])

# Tree A: Default min_samples_split=2
tree_a = DecisionTreeClassifier(min_samples_split=2, random_state=42).fit(X, y)

# Tree B: Restrictive min_samples_split=10 (greater than total samples = 8)
tree_b = DecisionTreeClassifier(min_samples_split=10, random_state=42).fit(X, y)

print("Tree A node count:", tree_a.tree_.node_count)
print("Tree B node count:", tree_b.tree_.node_count)
print("Tree B predicted class on all samples:", list(tree_b.predict(X)))
```

#### Prediction Questions
1. What is the node count of Tree A?
2. What is the node count of Tree B?
3. What class does Tree B predict for all samples?

#### Verified Output & Answers
```rust
Tree A node count: 3
Tree B node count: 1
Tree B predicted class on all samples: [0, 0, 0, 0, 0, 0, 0, 0]
```

#### Step-by-Step Mechanics
1. **Tree A**: Total samples = 8 >= 2. It performs 1 split at `val <= 4.5`, creating left leaf (4 class 0) and right leaf (4 class 1). Both leaves are pure. Total nodes = 1 root + 2 leaves = 3 nodes.
2. **Tree B**: Root has 8 samples. Since `8 < min_samples_split (10)`, splitting is prohibited. Node count = 1.
3. **Tie-Break**: The root contains 4 class 0 and 4 class 1 (exact 50/50 tie). Scikit-Learn breaks ties by picking the lowest index (class 0). All predictions are `0`.

---

### Challenge 09: Feature Importance Array Properties & Normalization

#### Code Snippet
```python
import pandas as pd
from sklearn.tree import DecisionTreeClassifier

# 3 features: f1 is perfectly predictive, f2 and f3 are random noise
X = pd.DataFrame({
    "f1": [10, 10, 10, 20, 20, 20],
    "f2": [1,  5,  2,  4,  6,  3],
    "f3": [9,  3,  8,  2,  7,  1]
})
y = pd.Series([0, 0, 0, 1, 1, 1])

tree = DecisionTreeClassifier(max_depth=2, random_state=42).fit(X, y)

importances = [round(float(v), 2) for v in tree.feature_importances_]

print("Feature importances:", importances)
print("Sum of importances:", round(sum(tree.feature_importances_), 4))
```

#### Prediction Questions
1. What will be the exact printed list for `Feature importances`?
2. What will be the printed `Sum of importances`?

#### Verified Output & Answers
```rust
Feature importances: [1.0, 0.0, 0.0]
Sum of importances: 1.0
```

#### Step-by-Step Mechanics
1. **Greedy Selection**: A single split on `f1 <= 15.0` completely purifies the dataset: Left = `{10, 10, 10}` (all class 0, Gini=0), Right = `{20, 20, 20}` (all class 1, Gini=0).
2. **Information Gain**: `f1` achieves 100% of all impurity reduction in the tree. Because the tree is completely pure, no further splits occur on `f2` or `f3`.
3. **MDI Calculation**:
   - `f1` importance = 1.0 (100%)
   - `f2` importance = 0.0
   - `f3` importance = 0.0
   - Sum = 1.0.

---

### Challenge 10: Multiclass Leaf Node Voting & Array Shapes

#### Code Snippet
```python
import pandas as pd
from sklearn.tree import DecisionTreeClassifier

# 3-class target: 0 = Setosa, 1 = Versicolor, 2 = Virginica
X = pd.DataFrame({"petal_length": [1.4, 1.5, 4.5, 4.8, 5.5, 5.8]})
y = pd.Series([0, 0, 1, 1, 2, 2])

tree = DecisionTreeClassifier(max_depth=2, random_state=42).fit(X, y)

print("Classes in tree:", list(tree.classes_))
print("Root value array shape:", tree.tree_.value[0].shape)
print("Root value counts:", [int(c) for c in tree.tree_.value[0][0]])
```

#### Prediction Questions
1. What will be printed for `Classes in tree`?
2. What is the shape tuple of `tree.tree_.value[0]`?
3. What list of integers will be printed for `Root value counts`?

#### Verified Output & Answers
```rust
Classes in tree: [0, 1, 2]
Root value array shape: (1, 3)
Root value counts: [2, 2, 2]
```

#### Step-by-Step Mechanics
1. **Classes**: Unique labels in `y` are `0, 1, 2`, so `classes_ = [0, 1, 2]`.
2. **Value Array Shape**: For a multiclass problem with `K` classes, `tree.tree_.value` stores arrays of shape `(n_nodes, 1, K)`. For node `0`, `tree_.value[0]` has shape `(1, 3)`.
3. **Counts**: Each class has exactly 2 training samples, so `value[0][0]` stores `[2, 2, 2]`.
