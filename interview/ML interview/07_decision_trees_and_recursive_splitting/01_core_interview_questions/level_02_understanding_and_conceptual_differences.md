# Level 2: Understanding & Conceptual Differences (11–20) – Verified Answers
## Topic 07: Decision Trees & Greedy Recursive Splitting

> **Curriculum Source**: Grounded strictly in [Session 21: Decision Trees](file:///d:/Data/Github/course/sessions/.md/2/21.%20Decision%20Trees)  
> **Parent Directory**: [01_core_interview_questions/](file:///d:/Data/Github/course/ML%20interview/07_decision_trees_and_recursive_splitting/01_core_interview_questions/README.md)  
> **Target Audience**: Junior (L3) & Mid-Level (L4) Applied Machine Learning Engineers  
> **Phase**: Phase 2 (Verified Comprehensive Answer Keys)

---

### Question 11: Why can Decision Trees capture complex non-linear class boundaries while Logistic Regression cannot?

#### Direct Answer
Logistic regression applies a sigmoid transformation to a single linear combination of input features (`B0 + B1·X1 + ... + Bm·Xm`), which mathematically restricts its decision boundary to a single flat hyperplane (a straight line in 2D). In contrast, a decision tree chains together multiple orthogonal binary splits, building a flexible non-linear boundary out of many step-like partitions that can carve out arbitrary shapes in feature space.

#### Technical Intuition & Mechanics
In logistic regression, the decision boundary is defined by the locus where predicted probability equals 0.5:
```rust
B0 + B1·X1 + B2·X2 + ... + Bm·Xm = 0
```
This is strictly a linear equation. If positive class points are clustered in an island or along a curved band surrounded by negative points (e.g., safe vs. risky borrowers), no single straight line can separate them. 

A decision tree solves this by partitioning the space into axis-aligned rectangular hyper-boxes. One branch can isolate `X1 <= 5`, while another branch isolates `X2 > 10`. Combining these conditions creates an effective non-linear boundary without requiring manual polynomial feature engineering.

#### Course & Real-World Examples
- **Course Example**: In customer credit underwriting with two features (`age` and `salary`), "risky" customers form a curved pocket in the scatter plot. Logistic regression misclassifies substantial chunks of applicants, whereas a decision tree builds a staircase of splits that wraps tightly around the risky cluster.

#### Interviewer Red Flags & Common Traps
- **Red Flag**: Believing that logistic regression's sigmoid function creates a non-linear decision boundary. The sigmoid maps log-odds to non-linear probabilities, but the spatial decision boundary where `P(y=1) = 0.5` remains strictly linear.
- **Red Flag**: Claiming decision trees draw smooth curved boundary lines. Decision tree boundaries are strictly piecewise-constant rectangular steps.

---

### Question 12: Why are Decision Trees completely invariant to monotonic feature scaling (e.g., StandardScaler or MinMaxScaler)?

#### Direct Answer
Decision trees are completely invariant to monotonic feature scaling because split points are determined strictly by the rank order of feature values, not their absolute numerical magnitude. Multiplying a feature by 1,000 or applying a standard z-score shift preserves the relative order of every data point, resulting in the exact same splits, impurity reductions, and predictions.

#### Technical Intuition & Mechanics
A decision tree split evaluates an inequality condition:
```rust
sample_value <= threshold
```
For any strictly increasing monotonic transformation `f(x)` (such as `f(x) = a·x + b` where `a > 0`, standard scaling, or logarithmic scaling on positive values):
```rust
x_i <= x_j  <===>  f(x_i) <= f(x_j)
```
If threshold `t` was the optimal split point on raw feature `X`, then `f(t)` will be the exact optimal split point on the transformed feature `f(X)`. The sample counts in left and right child nodes, the class proportions, and the resulting Gini impurities remain identical down to the last decimal place.

#### Scikit-Learn Verification (Zero NumPy)
```python
from sklearn.tree import DecisionTreeClassifier

# Raw unscaled model
tree_raw = DecisionTreeClassifier(max_depth=3, random_state=42)
tree_raw.fit(X_train, y_train)

# Scale all numeric features by 10,000
X_train_scaled = X_train * 10000
X_test_scaled = X_test * 10000

tree_scaled = DecisionTreeClassifier(max_depth=3, random_state=42)
tree_scaled.fit(X_train_scaled, y_train)

# Train and test scores are mathematically identical
print(tree_raw.score(X_test, y_test) == tree_scaled.score(X_test_scaled, y_test))  # True
```

#### Interviewer Red Flags & Common Traps
- **Red Flag**: Putting a `StandardScaler` inside a pipeline before a standalone `DecisionTreeClassifier` and claiming it is necessary for algorithm convergence.
- **Red Flag**: Assuming scaling invariance applies to all tree-like algorithms (distance-based metrics or neural nets require scaling, while pure trees do not).

---

### Question 13: How do Decision Trees handle irrelevant or noisy features compared to Linear Regression?

#### Direct Answer
Decision trees perform implicit feature selection during training by greedily evaluating candidate splits across all variables: if a feature provides little to no impurity reduction compared to other predictors, it is never chosen as a split condition and is effectively ignored. In contrast, standard linear or logistic regression assigns non-zero coefficients to noisy features unless explicitly constrained by L1 (Lasso) regularization.

#### Technical Intuition & Mechanics
At each node, the decision tree algorithm pits all candidate variables against each other:
```rust
Winner = argmax_features ( Information Gain(feature_j) )
```
A completely random, uninformative feature will yield minimal Information Gain across all of its thresholds. As long as at least one informative feature exists with higher impurity reduction, the uninformative feature receives zero splits throughout the tree, resulting in a feature importance of exactly `0.0`.

#### Course & Real-World Examples
In the Session 21 Breast Cancer dataset, out of 30 available measurements, the top splits repeatedly select `worst concave points` and `worst perimeter`. Less relevant cell nucleus measurements receive zero splits in shallow trees and exert zero influence on final tumor predictions.

#### Interviewer Red Flags & Common Traps
- **Red Flag**: Believing deep trees are immune to noisy features. In unpruned trees (`max_depth=None`), once informative features have partitioned the major clusters, the tree will greedily split on random noise in small leaves, causing severe overfitting.
- **Red Flag**: Assuming feature importance must be hand-pruned before fitting.

---

### Question 14: What is the difference between parametric models (like Logistic Regression) and non-parametric models (like Decision Trees)?

#### Direct Answer
Parametric models (like logistic regression) assume a fixed mathematical functional form with a predetermined, constant number of parameters (weights `B0, B1, ..., Bm`) regardless of dataset size. Non-parametric models (like decision trees) make no prior assumptions about the underlying distribution; their structure, number of nodes, and parameter complexity grow flexibly with the size and complexity of the training data.

#### Technical Intuition & Mechanics
| Dimension | Parametric (Logistic Regression) | Non-Parametric (Decision Trees) |
| :--- | :--- | :--- |
| **Functional Assumption** | Assumes linear relationship in log-odds | Assumes no predetermined functional form |
| **Model Parameters** | Fixed vector of weights `B ∈ R^(m+1)` | Dynamic graph of nodes, thresholds, and leaf values |
| **Capacity Growth** | Fixed capacity; cannot grow more complex with data | Capacity scales with depth, nodes, and training samples |
| **Risk Profile** | High bias if the true distribution is non-linear | High variance if unconstrained by depth/pruning limits |

#### Course & Real-World Examples
- If a dataset expands from 500 to 500,000 samples, logistic regression still only fits `m + 1` coefficients.
- An unconstrained decision tree trained on 500 samples might have 20 leaf nodes, but on 500,000 samples, it could expand to 15,000 leaf nodes, memorizing fine-grained training nuances.

#### Interviewer Red Flags & Common Traps
- **Red Flag**: Defining "non-parametric" as having "no parameters." Non-parametric means the number of parameters is not fixed in advance of training.
- **Red Flag**: Believing non-parametric models are always superior. They require substantially more data and careful regularization to avoid catastrophic overfitting.

---

### Question 15: How do Decision Trees capture feature interactions naturally without manual interaction terms?

#### Direct Answer
Decision trees naturally capture feature interactions through hierarchical nesting: a split on feature `B` occurring underneath a prior split on feature `A` means the effect and threshold of feature `B` are evaluated conditionally upon the value of feature `A`. In linear models, capturing this interaction requires manually engineering a product term (`X_A · X_B`).

#### Technical Intuition & Mechanics
Consider two features: `credit_score` and `income`. In a linear model:
```rust
y_hat = B0 + B1·credit_score + B2·income
```
The effect of income is identical regardless of whether credit score is high or low. To change this, an engineer must manually add `B3·(credit_score · income)`.

In a decision tree:
```rust
[ Node 0: credit_score > 665.5 ]
   ├── YES: [ Node 8: income > 52628 ]  --> Predict Approved
   └── NO:  [ Node 2: income > 95000 ]  --> Predict Approved only if income is exceptionally high
```
The threshold applied to `income` differs dynamically depending on which branch of `credit_score` the applicant traversed. This represents a natural conditional interaction.

#### Course & Real-World Examples
In the Session 21 Loan Approval tree, applicants with high credit score (> 665.5) require only moderate income (> ₹52,628) to secure approval. Applicants with lower credit scores are routed to an entirely separate decision subtree where income thresholds are much stricter.

#### Interviewer Red Flags & Common Traps
- **Red Flag**: Manually creating interaction terms (`X1 * X2`) before feeding data into a decision tree. While not harmful, it is largely redundant and expands the split search space unnecessarily.
- **Red Flag**: Failing to recognize that a depth-1 tree (a decision stump) cannot model any feature interactions. A tree must have `max_depth >= 2` to capture interactions.

---

### Question 16: What does an axis-parallel (orthogonal) decision boundary look like in 2D space, and what is its main limitation?

#### Direct Answer
An axis-parallel decision boundary consists strictly of horizontal and vertical line segments orthogonal to the feature coordinate axes, because every split condition tests only a single variable against a constant threshold (`X_j <= t`). Its primary limitation is that diagonal or circular class boundaries can only be approximated through a jagged, inefficient "staircase" pattern requiring many splits.

#### Technical Intuition & Mechanics
When a tree splits on `X1 <= 5`, it draws a vertical line through the 2D plane at `X1 = 5`. A subsequent split on `X2 <= 8` draws a horizontal segment within that partition. 
```rust
2D FEATURE SPACE PARTITION:
X2 ▲
   │         [ Region B ]
 8 ├────────────────┬───────────────
   │   [ Region A ] │
   │                │  [ Region C ]
───┴────────────────┼───────────────► X1
   0                5
```
If the true underlying class boundary is diagonal (e.g., `X1 + X2 > 10`), a linear model captures it with a single equation: `1·X1 + 1·X2 - 10 = 0`. A decision tree requires dozens of alternating horizontal and vertical step splits to approximate the diagonal line, consuming tree depth and risking overfitting.

#### Course & Real-World Examples
If loan approval depends strictly on the sum `income + liquid_savings > 100,000`, a single linear decision boundary models it perfectly. A decision tree must create a staircase of 10+ nested splits on `income` and `liquid_savings` to mimic that diagonal boundary.

#### Interviewer Red Flags & Common Traps
- **Red Flag**: Believing decision trees can split on linear combinations of features (like `X1 + X2 <= 10`) in standard CART algorithms. Standard trees are univariate and split on one feature at a time.
- **Red Flag**: Thinking orthogonal boundaries are an advantage for diagonal data distributions. They are an architectural trade-off.

---

### Question 17: Why does a low Gini impurity at the root node NOT necessarily indicate that the model will generalize well?

#### Direct Answer
A low Gini impurity at the root node is merely an intrinsic descriptive statistic of the training dataset's initial class distribution (reflecting class imbalance), rather than an indicator of model performance or learning quality. Model generalization depends strictly on whether the splits learned across the entire tree capture real patterns that hold up on unseen test data.

#### Technical Intuition & Mechanics
Gini impurity at node `0` is calculated directly from the training target proportions before any splits are made:
```rust
Gini(root) = 1 - (p_0² + p_1²)
```
If a fraud dataset contains 99% legitimate transactions and 1% fraud, the root node has:
```rust
Gini(root) = 1 - (0.99² + 0.01²) = 1 - (0.9801 + 0.0001) = 0.0198
```
The root Gini is extremely low (`~0.02`), yet the tree has not learned a single rule. If the model simply predicts "legitimate" everywhere, its test recall on fraud will be 0%. Gini is a **local, per-split** optimization criterion, not a global metric of model generalization.

#### Course & Real-World Examples
In the Session 21 Pre-Read common traps:
> *"Thinking a low Gini at the root means a good model. Gini impurity is a local, per-split measure used only to decide which question to ask next — it says nothing about how well the finished tree will generalize to new data."*

#### Interviewer Red Flags & Common Traps
- **Red Flag**: Celebrating a low root Gini without checking class imbalance.
- **Red Flag**: Conflating node purity (a training criterion) with test set evaluation metrics (Accuracy, F1, ROC-AUC).

---

### Question 18: How does a Decision Tree's interpretability compare to a linear model's regression coefficients?

#### Direct Answer
A linear model provides **global interpretability** through static coefficients indicating the average directional influence of each feature across the entire population, whereas a decision tree provides **local, case-specific interpretability** by allowing any individual prediction to be narrated as a transparent sequence of conditional yes/no rules.

#### Technical Intuition & Mechanics
- **Linear Model**: Outputs `y = B0 + B1·X1 + B2·X2`. A coefficient `B1 = 2.5` means: "Holding all other variables constant, a 1-unit increase in `X1` increases log-odds by 2.5 everywhere." However, if features interact non-linearly or effects reverse in sub-populations, a single global weight obscures reality.
- **Decision Tree**: Does not assign a constant marginal effect. Instead, it traces the exact decision path for a specific sample. Feature `X1` might be decisive for customer A, but completely irrelevant for customer B who branched into a different subtree.

#### Course & Real-World Examples
- **Linear Model**: In loan approval, `credit_score` has a coefficient of `-0.089`, which is difficult to explain to a rejected applicant without explaining logit algebra.
- **Decision Tree**: The loan officer traces the path: *"Applicant's credit score (734) > 665.5, income (₹100,414) > ₹52,628, and loan amount (₹64,425) <= ₹130,353.50, satisfying Rule 13 for approval."* This is directly auditable.

#### Interviewer Red Flags & Common Traps
- **Red Flag**: Claiming linear models are always more interpretable than decision trees. In high-dimensional data with collinearity, linear coefficients become unstable and misleading.
- **Red Flag**: Claiming deep decision trees (e.g., depth 25) are interpretable. When tree depth exceeds 5–6 levels, human cognitive interpretability collapses.

---

### Question 19: What is the difference between pre-pruning (early stopping) and post-pruning in Decision Trees?

#### Direct Answer
**Pre-pruning (early stopping)** halts tree growth during the training phase as soon as predefined hyperparameter thresholds (such as `max_depth`, `min_samples_split`, or `min_samples_leaf`) are reached. **Post-pruning** allows the tree to grow unconstrained until complete memorization (100% training accuracy), and then systematically collapses non-informative subtrees in a backward pass using criteria like cost-complexity pruning (`ccp_alpha`).

#### Technical Intuition & Mechanics
- **Pre-pruning**: Fast and computationally lightweight because it avoids expanding unnecessary subtrees. However, it suffers from the "horizon problem": stopping early might prevent the tree from discovering a powerful interaction split that lies just one level deeper.
- **Post-pruning (Cost-Complexity Pruning)**: Minimizes the cost function:
  ```rust
  Cost = Total_Impurity(T) + alpha · |T|
  ```
  where `|T|` is the number of terminal leaves and `alpha` penalizes tree complexity. It is mathematically thorough but requires growing and storing the full, overgrown tree first.

#### Course & Real-World Examples
In Session 21, pre-pruning is demonstrated by restricting `max_depth=3` and `min_samples_split=10`. This prevents the tree from expanding to 7 levels of memorization, keeping test accuracy stable at 63.3% rather than collapsing.

#### Interviewer Red Flags & Common Traps
- **Red Flag**: Confusing `min_samples_split` (evaluated on internal decision nodes) with `min_samples_leaf` (evaluated on prospective terminal leaves).
- **Red Flag**: Believing Scikit-Learn only supports pre-pruning. Scikit-Learn's `DecisionTreeClassifier` supports post-pruning via the `ccp_alpha` parameter.

---

### Question 20: Why are individual Decision Trees notoriously prone to high variance (structural instability)?

#### Direct Answer
Individual decision trees exhibit high variance because of their hierarchical, greedy nature: a tiny change or perturbation in the training data can cause a different feature or threshold to be selected at the root node, which completely alters the sample distributions and subsequent split conditions across all downstream branches.

#### Technical Intuition & Mechanics
Because splits are chosen sequentially and frozen permanently:
```rust
Small data shift --> Root chooses Feature B instead of Feature A
                  --> Left/Right child sample subsets completely change
                  --> Entire subtree topology becomes unrecognizable
```
This sensitivity to training sample fluctuations means a decision tree trained on 80% of a dataset can look completely different from one trained on a slightly different 80% partition, even if their overall accuracies appear similar.

#### Course & Real-World Examples
In the course transition to Session 22 (*Random Forests*), this high variance is the explicit pedagogical motivation for Ensemble Methods:
> *"A single decision tree is a greedy, high-variance learner. Combining 100 independently randomized trees (bagging + feature sampling) stabilizes the predictions through majority voting, just as a panel of doctors reaching a consensus beats any single doctor's diagnosis."*

#### Interviewer Red Flags & Common Traps
- **Red Flag**: Thinking high variance means the tree makes random predictions. It means the tree structure is hypersensitive to the specific training sample composition.
- **Red Flag**: Attempting to fix decision tree variance by simply adding more features. Adding more features without regularization increases the search space and exacerbates structural instability.
