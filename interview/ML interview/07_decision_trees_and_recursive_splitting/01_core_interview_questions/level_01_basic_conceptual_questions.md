# Level 1: Basic Conceptual Questions (1–10) – Verified Answers
## Topic 07: Decision Trees & Greedy Recursive Splitting

> **Curriculum Source**: Grounded strictly in [Session 21: Decision Trees](file:///d:/Data/Github/course/sessions/.md/2/21.%20Decision%20Trees)  
> **Parent Directory**: [01_core_interview_questions/](file:///d:/Data/Github/course/ML%20interview/07_decision_trees_and_recursive_splitting/01_core_interview_questions/README.md)  
> **Target Audience**: Junior (L3) & Mid-Level (L4) Applied Machine Learning Engineers  
> **Phase**: Phase 2 (Verified Comprehensive Answer Keys)

---

### Question 01: What is a Decision Tree, and how does it arrive at a prediction?

#### Direct Answer
A decision tree is a non-parametric supervised machine learning algorithm that makes predictions by walking an input record through a hierarchical sequence of binary (yes/no) questions on feature values until it lands in a terminal leaf node. The class assigned to that leaf node (by majority vote of the training samples that reached it) becomes the model's final prediction.

#### Technical Intuition & Mechanics
Unlike linear models that calculate a single weighted sum of all inputs, a decision tree recursively partitions the multi-dimensional feature space into axis-aligned rectangular boxes. When a new, unseen sample arrives, its feature values are tested sequentially starting at the root node. If the condition evaluates to true (e.g., `worst concave points <= 0.1465`), the sample routes down the left branch; if false, it routes down the right branch. This deterministic routing continues through intermediate decision nodes until a terminating leaf node is reached.

#### Course & Real-World Examples
- **Course IVR Analogy**: An Interactive Voice Response phone menu where pressing 1 routes to customer support and pressing 2 routes to billing. Each keypress routes the caller down a different branch.
- **Medical Triage Analogy**: A physician asking sequential diagnostic questions: "Has fever lasted > 3 days? Is there a persistent cough? Has there been sudden weight loss?" Each answer narrows down the potential diagnosis.
- **Voting Eligibility**: The simple rule "if age <= 18: ineligible to vote; if age > 18: eligible" is itself a one-level decision tree.

#### Interviewer Red Flags & Common Traps
- **Red Flag**: Claiming that a decision tree computes a continuous probability curve or optimization hyperplane like logistic regression. It computes a series of discrete feature threshold comparisons.
- **Red Flag**: Believing that every feature is evaluated simultaneously. Features are evaluated sequentially, conditionally upon prior split decisions.

---

### Question 02: What are the three structural parts of a trained Decision Tree?

#### Direct Answer
A trained decision tree consists of three structural node types:
1. **Root Node**: The single starting node at the top containing 100% of the training dataset before any split occurs.
2. **Decision Nodes (Intermediate Nodes)**: Internal nodes that evaluate a specific feature splitting condition and route data to child branches.
3. **Leaf Nodes (Terminating Nodes)**: Terminal nodes at the bottom where splitting ceases and the final class prediction is assigned.

#### Technical Intuition & Mechanics
A decision tree is conventionally drawn upside-down, with the root at the apex and leaves at the base:
```rust
TREE TOPOLOGY:
          [ Root Node ]                 <-- Contains all N training observations
             /     \
    [ Decision ]  [ Decision ]          <-- Applies condition: feature_j <= threshold
       /    \        /    \
   [Leaf]  [Leaf]  [Leaf] [Leaf]        <-- Terminal: outputs predicted class label
```
Every non-leaf node has exactly one parent (except the root) and produces exactly two child branches (for binary splits). Once a sample reaches a leaf node, no further questions are asked.

#### Course & Real-World Examples
In the Session 21 Breast Cancer classification model:
- **Root Node**: 455 total training samples (283 benign, 172 malignant) evaluated on `worst concave points <= 0.1465`.
- **Decision Node**: 303 samples routed to the left branch, evaluated on a second condition (`worst perimeter <= 114.45`).
- **Leaf Node**: A pure node of 145 malignant tumors and 0 benign tumors, outputting `malignant`.

#### Interviewer Red Flags & Common Traps
- **Red Flag**: Confusing decision nodes with leaf nodes, or claiming that predictions are made at intermediate decision nodes.
- **Red Flag**: Calling branches "nodes." A branch is an edge connecting two nodes, representing the binary outcome of a split condition.

---

### Question 03: What is the root node, and what does it represent before any split?

#### Direct Answer
The root node is the topmost entry point of a decision tree holding the entire, undivided training dataset before a single splitting condition has been applied. It represents the baseline global state of the problem, exhibiting the maximum sample size and initial class distribution.

#### Technical Intuition & Mechanics
Before tree growth begins, the root node has sample count `N_root = N_train`. Its impurity represents the raw class entropy or Gini impurity of the target variable. The algorithm evaluates every available feature and all candidate thresholds to find the single partition that produces the largest drop in impurity from this initial baseline state.

#### Course & Real-World Examples
- **Breast Cancer Dataset**: Root node contains all 455 training samples (283 benign, 172 malignant) with an initial Gini impurity of `0.4708`.
- **Loan Approval Dataset**: Root node contains all 240 training applicants (91 rejected, 149 approved) with an initial Gini impurity of `0.4708` (`tree.tree_.impurity[0]`).

#### Interviewer Red Flags & Common Traps
- **Red Flag**: Thinking that the root node is just another intermediate split. It is the only node that receives 100% of the training data and has zero incoming edges.
- **Red Flag**: Believing that the root node must be pure. By definition, before splitting, the root node is typically near maximum impurity (e.g., ~0.47 to 0.50).

---

### Question 04: What is the operational difference between a decision node and a leaf node?

#### Direct Answer
A decision node is an intermediate routing mechanism that asks a feature threshold question (`feature <= threshold`) to divide incoming samples into two sub-branches, whereas a leaf node is a terminal endpoint that asks no questions and instead outputs the final prediction.

#### Technical Intuition & Mechanics
In Scikit-Learn's underlying tree engine (`tree.tree_`):
- **Decision Node**: Has `children_left[i] != -1` and `children_right[i] != -1`. It stores an active `feature[i]` index and a continuous `threshold[i]`.
- **Leaf Node**: Has `children_left[i] == -1` and `children_right[i] == -1`, with `feature[i] == -2`. It stores the class distribution counts in `value[i]`, and the predicted class is `argmax(value[i])`.

#### Course & Real-World Examples
- **Decision Node**: `Node 0: credit_score <= 665.50` routes applicants with credit score 734 to the right child node.
- **Leaf Node**: `Node 13` contains 120 applicants where 118 are Approved and 2 are Rejected; it makes the final prediction: `Approved` (Class 1).

#### Interviewer Red Flags & Common Traps
- **Red Flag**: Believing that leaf nodes must always have 0 impurity (100% pure). In regularized trees with depth limits, leaf nodes frequently contain mixed classes and predict via majority vote.
- **Red Flag**: Attempting to extract split thresholds or feature names from a leaf node.

---

### Question 05: What are the two core questions a Decision Tree algorithm must answer at every node?

#### Direct Answer
At every internal node during training, the decision tree algorithm must simultaneously answer:
1. **Which feature** (out of all available input columns) should be chosen to split the data?
2. **What numerical threshold** should be used to divide that feature's values into left and right branches?

#### Technical Intuition & Mechanics
The algorithm conducts an exhaustive search across all `p` features and all candidate cut points for each feature. For continuous features, candidate cut points are midpoints between adjacent sorted distinct values. For each candidate pair `(feature_j, threshold_k)`, the algorithm computes the weighted child impurity. The pair that yields the lowest weighted child impurity (maximum Information Gain) wins the competition and forms the node's split condition.

#### Course & Real-World Examples
In the Breast Cancer dataset with 30 candidate features:
- Across all 30 features and thousands of potential threshold cutoffs, `worst concave points` at threshold `<= 0.1465` won the competition, yielding the largest drop from root Gini `0.470` down to weighted child Gini `0.137`.

#### Interviewer Red Flags & Common Traps
- **Red Flag**: Believing the data scientist manually chooses which variables to split on. The algorithm chooses splits autonomously through mathematical impurity optimization.
- **Red Flag**: Assuming the tree only picks the feature and uses an arbitrary median or mean as the threshold. Every midpoint between adjacent observed values is evaluated.

---

### Question 06: How does a Decision Tree Classifier assign a class prediction at a leaf node?

#### Direct Answer
A decision tree classifier assigns a prediction by taking a majority vote among the training observations that landed in that specific leaf node. For probabilistic predictions (`predict_proba`), it returns the empirical class proportions of the samples within that leaf.

#### Technical Intuition & Mechanics
Let a leaf node `L` contain `n_k` samples of class `k` across `K` classes, with total samples `N_L = ∑ n_k`:
- **Hard Label Prediction (`predict`)**:
  `ŷ = argmax_k (n_k)` (the class with the highest frequency).
- **Soft Probability Prediction (`predict_proba`)**:
  `P(y = k | x ∈ L) = n_k / N_L`
If a leaf contains 95 malignant and 5 benign samples, `predict` outputs `malignant`, and `predict_proba` outputs `[0.05, 0.95]`.

#### Course & Real-World Examples
- In the Breast Cancer tree, an applicant reaching Leaf Node B has sample values `[7 benign, 145 malignant]`. The dominant class is malignant, so the model predicts `malignant` with an estimated probability of `145 / 152 = 95.4%`.

#### Interviewer Red Flags & Common Traps
- **Red Flag**: Assuming a leaf node outputs a calculated formula or regression equation for classification. It outputs a frequency-based majority label.
- **Red Flag**: Not knowing how tie-breaking works when a binary leaf has exactly 50% class 0 and 50% class 1 (Scikit-Learn defaults to the lowest class index, class 0).

---

### Question 07: What is greedy recursive splitting, and why is the algorithm called "greedy"?

#### Direct Answer
The algorithm is called "greedy" because at every step it selects the split that produces the immediate, locally optimal reduction in impurity, without looking ahead to evaluate whether an alternative split might yield a smaller, more accurate overall tree later. It is "recursive" because the exact same splitting procedure is applied independently to each resulting child node until a stopping condition is reached.

#### Technical Intuition & Mechanics
Finding the globally optimal decision tree is an NP-complete optimization problem requiring checking all combinations of trees across all depths. Greedy recursive partitioning (such as CART) replaces this intractable search with top-down heuristics:
1. Evaluate all splits at the current node and execute the single best split.
2. Freeze that split permanently; never backtrack or reconsider previous splits.
3. Recursively split the left subset and right subset as independent sub-problems.
This greedy nature causes decision trees to be vulnerable to suboptimal global structures and extreme variance.

#### Course & Real-World Examples
In loan approval, splitting on `credit_score <= 665.5` may produce the highest immediate Gini reduction at the root. However, a slightly weaker root split on `income` might have unlocked cleaner downstream splits that produced a shallower tree overall. A greedy algorithm cannot discover this because it never backtracks.

#### Interviewer Red Flags & Common Traps
- **Red Flag**: Confusing "greedy" with fast execution speed. Greedy refers strictly to making locally optimal choices at each decision boundary without global planning.
- **Red Flag**: Believing decision trees re-evaluate or prune upper nodes during the forward building pass. Splitting decisions are irreversible during the growth phase.

---

### Question 08: Why can a Decision Tree be interpreted as a chain of simple if-else rules?

#### Direct Answer
A decision tree can be interpreted as a chain of `if-else` rules because every root-to-leaf path is mathematically equivalent to a conjunction (logical `AND`) of independent feature threshold tests. This transparent logical chain allows complex non-linear models to be narrated in plain human language.

#### Technical Intuition & Mechanics
Each internal decision node represents a boolean predicate: `Condition_i: (X_j <= t_k)`.
Following a path from root to leaf node `L` forms a composite boolean rule:
```rust
IF Condition_1 AND Condition_2 AND Condition_3 THEN Prediction = Class_C
```
Because these rules are mutually exclusive and collectively exhaustive over the feature space, they can be exported directly into SQL queries, Python conditional scripts, or regulatory audit documents.

#### Course & Real-World Examples
From the Session 21 Loan Approval dataset:
```rust
IF credit_score > 665.50
   AND income > 52628.00
   AND loan_amount <= 130353.50
THEN Prediction = Approved (Class 1)
```
A bank loan officer can literally read this exact logic out loud to an applicant or regulatory auditor to explain why their loan was approved.

#### Interviewer Red Flags & Common Traps
- **Red Flag**: Believing that non-linear models must always be unexplainable "black boxes." Decision trees are white-box models whose predictions can be fully audited.
- **Red Flag**: Thinking rules use logical `OR` across a single path. A single path is strictly a sequence of logical `AND` conditions.

---

### Question 09: What is the fundamental difference between a DecisionTreeRegressor and a DecisionTreeClassifier?

#### Direct Answer
A `DecisionTreeClassifier` predicts discrete categorical class labels using impurity metrics (Gini Impurity or Entropy) to guide splits, whereas a `DecisionTreeRegressor` predicts continuous numerical values using variance reduction (Mean Squared Error or Mean Absolute Error) to guide splits.

#### Technical Intuition & Mechanics
| Dimension | DecisionTreeClassifier | DecisionTreeRegressor |
| :--- | :--- | :--- |
| **Target Variable (`y`)** | Categorical classes (e.g., 0 or 1) | Continuous numbers (e.g., salary, price) |
| **Split Quality Metric** | Gini Impurity or Entropy | Mean Squared Error (Variance Reduction) |
| **Node Prediction** | Majority class label or class probability | Average (mean) value of samples in the leaf |
| **Formula** | `Gini = 1 - ∑(pᵢ²)` | `MSE = (1/N) · ∑(yᵢ - y_mean)²` |

#### Course & Real-World Examples
- **Classifier**: Predicting tumor malignancy (`benign` vs `malignant`) using `load_breast_cancer` or loan status (`0 = Rejected, 1 = Approved`).
- **Regressor**: Predicting house price or loan interest rate based on applicant income and age.

#### Interviewer Red Flags & Common Traps
- **Red Flag**: Using `DecisionTreeRegressor` on a binary classification problem (e.g., predicting `0` and `1` targets as continuous floats without classification metrics).
- **Red Flag**: Believing that regression trees predict a smooth curved line. Regression trees predict piecewise constant flat steps.

---

### Question 10: How does Scikit-Learn's `plot_tree` help visualize and inspect a fitted tree model?

#### Direct Answer
Scikit-Learn's `plot_tree` visualizes the entire fitted tree architecture as a visual flowchart, rendering each node's splitting rule, sample count, impurity metric, class distribution, and majority class color. Setting `filled=True` colors each node by its dominant class, allowing engineers to visually spot over-growth and node purity at a glance.

#### Technical Intuition & Mechanics
Key parameters in `plot_tree`:
- `feature_names`: Substitutes raw column indices (`X[0]`) with interpretable feature strings (`'credit_score'`).
- `class_names`: Labels the class vectors with human-readable target names (`['Rejected', 'Approved']`).
- `filled=True`: Shades nodes according to dominant class and purity (deeper color = higher purity / lower Gini).
- `fontsize`: Configures text readability for deep trees.

#### Scikit-Learn Implementation (Zero NumPy)
```python
import matplotlib.pyplot as plt
from sklearn.tree import DecisionTreeClassifier, plot_tree

# Fit shallow model for visualization
tree_model = DecisionTreeClassifier(max_depth=3, random_state=42)
tree_model.fit(X_train, y_train)

# Plot full visual hierarchy
plt.figure(figsize=(16, 8))
plot_tree(
    tree_model,
    feature_names=["age", "income", "credit_score", "loan_amount"],
    class_names=["Rejected", "Approved"],
    filled=True,
    fontsize=9
)
plt.show()
```

#### Interviewer Red Flags & Common Traps
- **Red Flag**: Trying to call `plot_tree` on an unfitted estimator (`NotFittedError`).
- **Red Flag**: Passing a tree with `max_depth=None` on a 30-feature dataset to `plot_tree` without adjusting dimensions or limiting depth, generating an unreadable wall of black text.
