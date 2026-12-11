# Level 4: Scikit-Learn Mechanics, Coefficients & Thresholding (31–40) – Verified Answers
## Topic 05: Logistic Regression & Decision Boundaries

> **Curriculum Source**: Grounded strictly in [Session 19: Logistic Regression](file:///d:/Data/Github/course/sessions/.md/2/19.%20Logistic%20Regression)  
> **Parent Directory**: [01_core_interview_questions/](file:///d:/Data/Github/course/ML%20interview/05_logistic_regression_and_decision_boundaries/01_core_interview_questions/README.md)  
> **Target Audience**: Junior (L3) & Mid-Level (L4) Applied Machine Learning Engineers  
> **Phase**: Complete Question Suite with Verified Answers & Technical Mechanics

---

### Question 31: Why is `model.coef_` a 2D array of shape `(1, n_features)` in `LogisticRegression`, and what runtime bug occurs if you forget `[0]`?

#### Direct Answer
`model.coef_` is a 2D NumPy array because scikit-learn uses a unified array structure for both binary and multiclass logistic regression, with shape `(n_classes, n_features)`. For binary classification, scikit-learn treats it as having 1 decision hyperplane, giving shape `(1, n_features)`. Forgetting `[0]` (e.g., writing `zip(features, model.coef_)`) pairs each feature name with the entire 1D array of coefficients rather than an individual scalar, resulting in nested array formatting errors or runtime exceptions.

#### Technical Intuition & Mechanics
In `LinearRegression`, `model.coef_` for a single target is a 1D array of shape `(n_features,)`.
In `LogisticRegression`, it is always 2D:
- For binary classification (K=2): Shape is `(1, n_features)`. The single row contains the weights w₁, w₂, ..., wₙ separating class 1 from class 0.
- For multiclass classification (K ≥ 3): Shape is `(K, n_features)`. Each row k contains the weight vector wₖ for class k.

If a developer writes:
```python
# BUGGY CODE:
for feature, coef in zip(X.columns, model.coef_):
    print(f"{feature}: {coef:.4f}")
```
Python pairs `X.columns[0]` with `model.coef_[0]` (which is a numpy array of all weights). Attempting to format an array with float specifier `:.4f` throws:
`TypeError: unsupported format string passed to numpy.ndarray.__format__`

**The Correct Idiom**:
```python
for feature, coef in zip(X.columns, model.coef_[0]):
    print(f"{feature}: {coef:.4f}")
```

#### Course & Real-World Example
In Session 19 Pre-Read (Section B Trap):
- *"Common trap: `model.coef_` is a 2D array for `LogisticRegression` (shape `(1, n_features)` for binary classification), not the flat 1D array you got from `LinearRegression`. Forgetting the extra `[0]` gives you an array-of-arrays and breaks the `zip()` above."*

#### Interviewer Red Flags & Common Traps
- **Red Flag**: Assuming `model.coef_` in `LogisticRegression` is 1D like `LinearRegression`.
- **Red Flag**: Flattening `model.coef_` using `ravel()` without understanding why the 2D structure exists for multiclass consistency.

---

### Question 32: How can you manually compute the predicted probability of a single test instance using `model.coef_` and `model.intercept_` in Python?

#### Direct Answer
You compute the linear dot product between the feature values and the learned coefficients (wᵀ x), add the intercept (b), and pass the resulting scalar z through the sigmoid function: σ(z) = 1 / (1 + e⁻ᶻ). The resulting value matches `model.predict_proba(X_test)[i, 1]` to machine precision.

#### Technical Intuition & Mechanics
To manually replicate scikit-learn's internal inference in Python:
```python
import math

# Extract sample feature values as pure Python list
x_row = list(X_test.iloc[0])
weights = list(model.coef_[0])
intercept = float(model.intercept_[0])

# 1. Compute linear score z = w · x + b using pure Python sum()
z = sum(w * x for w, x in zip(weights, x_row)) + intercept

# 2. Compute sigmoid: σ(z) = 1 / (1 + e^(-z))
prob_positive = 1.0 / (1.0 + math.exp(-z))
prob_negative = 1.0 - prob_positive

# Compare with scikit-learn
sklearn_prob = float(model.predict_proba(X_test.iloc[[0]])[0, 1])
assert math.isclose(prob_positive, sklearn_prob, rel_tol=1e-6)
```

This verification proves that Logistic Regression is not an opaque black box, but a transparent linear equation wrapped in a standard exponential activation function.

#### Course & Real-World Example
In Session 19 Pre-Read (Section C):
- Test Row 0: `X_test.iloc[0]` has features `time_on_site_min = 12.7`, `pages_viewed = 4.0`, `discount_pct = 40.0`, `is_returning = 1.0`.
- Manual calculation:
  z = (0.1217 × 12.7) + (0.2820 × 4.0) + (0.0358 × 40.0) + (0.7543 × 1.0) - 4.0094 = 0.850793
  σ(0.850793) = (1) / (1 + e^{-0.850793)} = 0.700734
- `model.predict_proba()` output: `0.700734`.

#### Interviewer Red Flags & Common Traps
- **Red Flag**: Forgetting to add `model.intercept_[0]` when computing the manual score z.
- **Red Flag**: Calling `model.predict_proba(X_test.iloc[0])` passing a 1D Series instead of a 2D DataFrame/array slice (`X_test.iloc[[0]]`), raising a dimension error.

---

### Question 33: What is the shape and structure of the array returned by `model.predict_proba(X_test)` for binary classification?

#### Direct Answer
For binary classification, `model.predict_proba(X_test)` returns a 2D NumPy array of shape `(n_samples, 2)`. In each row, column index 0 contains the predicted probability of the negative class (y=0), and column index 1 contains the predicted probability of the positive class (y=1). The sum of values across any row is always exactly 1.0.

#### Technical Intuition & Mechanics
Let `X_test` contain N observations:
```rust
Array Shape: (N, 2)
Row Structure: [P(y=0 | x_i), P(y=1 | x_i)]
Row Invariant: probs[i, 0] + probs[i, 1] == 1.0
```
- If an observation has score zᵢ:
  - `probs[i, 1]` = σ(zᵢ) = (1) / (1 + e^{-zᵢ)}
  - `probs[i, 0]` = 1 - σ(zᵢ) = e⁻ᶻⁱ / (1 + e⁻ᶻⁱ) = (1) / (1 + e^{zᵢ)} = σ(-zᵢ)
- The column order corresponds to `model.classes_`: if classes are `[0, 1]`, column 0 corresponds to label 0 and column 1 corresponds to label 1.

#### Course & Real-World Example
In Session 19 Notes & Notebook:
```python
probabilities = model.predict_proba(X_test)
print(type(probabilities))  # <class 'numpy.ndarray'>
print(probabilities.shape)  # (6, 2)
```
- Row 0 output: `[0.99819165, 0.00180835]`.
- Sum check: `0.99819165 + 0.00180835 = 1.00000000`.

#### Interviewer Red Flags & Common Traps
- **Red Flag**: Extracting column 0 when aiming to compute positive-class metrics like ROC-AUC or custom thresholding.
- **Red Flag**: Assuming `predict_proba()` returns a single 1D column containing P(y=1).

---

### Question 34: Why do some probabilities in `predict_proba()` print in scientific notation (e.g., `1.23589294e-09`), and how should a data scientist interpret them?

#### Direct Answer
Probabilities print in scientific notation when the predicted likelihood is exceptionally close to 0.0 or 1.0. For example, `1.23589294e-09` represents 1.23589294 × 10^{-9} ($0.000000001235), which indicates near-absolute mathematical certainty that the observation belongs to class 0. It is standard floating-point representation for extreme values, not a different data type.

#### Technical Intuition & Mechanics
When a data point lies far from the decision boundary in feature space, its linear score |z| becomes large:
- If an applicant has a very strong credit profile, z = +20.5.
  P(y=1) = (1) / (1 + e^{-20.5)} ≈ 0.99999999876
  P(y=0) = 1 - P(y=1) ≈ 1.23589 × 10^{-9}
Python and NumPy print small floating-point values (< 10^{-4}) using scientific notation (`e-XX`) to avoid printing long strings of leading zeros.

#### Course & Real-World Example
In `Logistic_Regression.ipynb` (Cell 30):
```rust
array([[9.98191649e-01, 1.80835093e-03],
       [1.23589294e-09, 9.99999999e-01],
       [9.99895542e-01, 1.04458157e-04],
       [6.30362429e-12, 1.00000000e+00]])
```
Row 1 has P(class  0) = 1.23589 × 10^{-9} and P(class  1) ≈ 0.999999999. This indicates the applicant is unequivocally approved based on the learned weights.

#### Interviewer Red Flags & Common Traps
- **Red Flag**: Believing that `1.23589294e-09` is an error, negative number, or out-of-range value.
- **Red Flag**: Attempting to "round" probabilities to 2 decimal places before feeding them into calibration algorithms or log-loss evaluators, causing loss of critical resolution on rare events.

---

### Question 35: How do you implement custom decision thresholding in Python rather than relying on `model.predict()`?

#### Direct Answer
To implement custom decision thresholding, extract the positive-class probability column from `model.predict_proba(X_test)[:, 1]`, apply a boolean comparison against the desired threshold τ (`>= threshold`), and cast the resulting boolean array to integers (`.astype(int)`).

#### Technical Intuition & Mechanics
The standard production implementation:
```python
# 1. Get continuous positive-class probabilities
y_probs = model.predict_proba(X_test)[:, 1]

# 2. Apply custom threshold (e.g., tau = 0.35)
threshold = 0.35
y_custom_pred = (y_probs >= threshold).astype(int)
```
- If P(y=1) ≥ 0.35, the comparison evaluates to `True`, which casts to integer `1`.
- If P(y=1) < 0.35, it evaluates to `False`, which casts to integer `0`.

This decouples model inference (`predict_proba()`) from business decision rules (τ), allowing dynamic threshold adjustments in production without retraining the model.

#### Course & Real-World Example
In Session 19 Pre-Read (Section D):
```python
for thresh in [0.3, 0.5, 0.7]:
    preds_thresh = (probs[:, 1] >= thresh).astype(int)
    n_pos = preds_thresh.sum()
    acc_t = (preds_thresh == y_test.values).mean()
    print(f"Threshold {thresh}: positives={n_pos}/{len(preds_thresh)}, accuracy={acc_t:.4f}")
```

#### Interviewer Red Flags & Common Traps
- **Red Flag**: Calling `model.predict()` first and trying to adjust the threshold on the discrete 0/1 output (impossible, information is already destroyed).
- **Red Flag**: Writing manual Python `for` loops with `if-else` blocks instead of vectorized Pandas Series or list comprehension comparisons.

---

### Question 36: What is the operational trade-off of lowering the decision threshold from 0.5 to 0.3?

#### Direct Answer
Lowering the threshold from 0.5 to 0.3 casts a wider net: the model requires less confidence to classify an observation as positive. This **increases the number of predicted positives**, **increases Recall (True Positive Rate)**, and **reduces False Negatives**, but at the cost of **increasing False Positives** (more false alarms) and potentially lowering Precision.

#### Technical Intuition & Mechanics
When the threshold shifts from 0.5 to 0.3:
ŷ = 1 ⇔ P(y=1 | X) ≥ 0.3
- Any sample with probability between 0.30 and0.49 that was previously classified as `0` is now classified as `1`.
- **True Positives (TP)**: Increase or stay constant (some actual positives previously missed are now caught).
- **False Negatives (FN)**: Decrease or stay constant (Recall = (TP) / (TP + FN) increases).
- **False Positives (FP)**: Increase or stay constant (some actual negatives with moderate scores are misclassified as positive).
- **Ideal Application**: High-stakes detection where the cost of a missed positive (FN) is catastrophic compared to the cost of a false alarm (FP), such as cancer screening, fraud detection, or cyber threat alerts.

#### Course & Real-World Example
In Session 19 Pre-Read (Visitor Conversion):
- Threshold 0.5: Predicted 18 positives out of 48.
- Threshold 0.3: Predicted 29 positives out of 48.
- The marketing team flags 11 more visitors as potential converters, sending them follow-up emails. They capture more buyers at the expense of emailing several non-buyers.

#### Interviewer Red Flags & Common Traps
- **Red Flag**: Believing that lowering the threshold improves precision. Lowering the threshold almost universally degrades precision.
- **Red Flag**: Recommending a 0.5 default threshold for fraud detection where 99.9% of transactions are legitimate and missing a fraud case costs thousands of dollars.

---

### Question 37: What is the operational trade-off of raising the decision threshold from 0.5 to 0.7?

#### Direct Answer
Raising the threshold from 0.5 to 0.7 makes the classifier conservative: the model requires high confidence before predicting the positive class. This **decreases the number of predicted positives**, **increases Precision**, and **reduces False Positives (false alarms)**, but at the cost of **increasing False Negatives** (missing real positive cases) and lowering Recall.

#### Technical Intuition & Mechanics
When the threshold shifts from 0.5 to 0.7:
ŷ = 1 ⇔ P(y=1 | X) ≥ 0.7
- Any sample with probability between 0.50 and0.69 is now classified as `0`.
- **False Positives (FP)**: Decrease (only highly confident predictions are flagged as positive).
- **Precision**: Increases (Precision = (TP) / (TP + FP)).
- **False Negatives (FN)**: Increase (marginal positive cases are rejected).
- **Recall**: Decreases (Recall = (TP) / (TP + FN)).
- **Ideal Application**: Situations where taking action on a positive prediction is extremely expensive or irreversible, such as issuing a \$100 non-refundable cash voucher, blocking a VIP customer's credit card, or initiating invasive surgical procedures.

#### Course & Real-World Example
In Session 19 Pre-Read (Visitor Conversion):
- Threshold 0.5: Predicted 18 positives out of 48.
- Threshold 0.7: Predicted only 6 positives out of 48.
- The company only offers expensive 40% discount codes to the 6 most confident leads, ensuring budget is not wasted on uncommitted shoppers.

#### Interviewer Red Flags & Common Traps
- **Red Flag**: Believing that a conservative model with high precision is always better than a high-recall model. Choice of threshold is strictly an economic trade-off.
- **Red Flag**: Failing to realize that setting the threshold too high (e.g., $0.99) can cause the model to predict 0 positive cases entirely.

---

### Question 38: Does changing the decision threshold change the model's accuracy monotonically? Explain using the lecture e-commerce table.

#### Direct Answer
No. Classification accuracy does **not** change monotonically with the decision threshold. Accuracy is a non-linear metric that peaks at the threshold that best balances the true underlying class distribution and error rates. Shifting the threshold too high or too low causes accuracy to degrade.

#### Technical Intuition & Mechanics
Accuracy = (TP + TN) / (N)
- If you lower the threshold to 0.0: The model predicts class 1 for every sample. FN → 0, but TN → 0. Accuracy drops to the positive class base rate: N_pos / N.
- If you raise the threshold to 1.0: The model predicts class 0 for every sample. FP → 0, but TP → 0. Accuracy drops to the negative class base rate: N_neg / N.
- In between, accuracy reaches a local or global maximum where the combined count of (TP + TN) is maximized.

#### Course & Real-World Example
From Session 19 Pre-Read (Section D):
| Threshold | Predicted Positives | Accuracy | Behavior |
| :---: | :---: | :---: | :--- |
| **0.3** | 29 / 48 | **0.8125** (81.25%) | Wide net — many leads, more false alarms |
| **0.5** | 18 / 48 | **0.8333** (83.33%) | Balanced default — **Accuracy Peaks Here** |
| **0.7** | 6 / 48 | **0.7083** (70.83%) | Conservative — misses real converters, accuracy drops |

The table proves that accuracy does not move in one direction: it rose from 0.8125 to 0.8333, and then dropped sharply to 0.7083.

#### Interviewer Red Flags & Common Traps
- **Red Flag**: Claiming that higher thresholds always yield higher accuracy.
- **Red Flag**: Optimizing a model solely for accuracy on imbalanced datasets rather than examining the ROC-AUC or Precision-Recall curve across all thresholds.

---

### Question 39: Why is high accuracy alone misleading when evaluating a logistic regression model?

#### Direct Answer
High accuracy is misleading because it calculates an unweighted average of correct predictions across all classes, hiding whether mistakes are concentrated in the critical minority class. In datasets with severe class imbalance (e.g., 95% non-fraud, 5% fraud), a trivial baseline model that always predicts class 0 achieves 95% accuracy while possessing 0% recall on fraud detection, rendering it completely useless in production.

#### Technical Intuition & Mechanics
Consider a test set of 1,000 credit card transactions:
- 990 legitimate (y=0), 10 fraudulent (y=1).
- A naive `DummyClassifier(strategy='most_frequent')` predicts `0` for all 1,000 transactions.
- **Accuracy**: (990 + 0) / (1000) = 99.0%.
- **Recall on Fraud**: (0) / (10) = 0.0%.
- **Precision on Fraud**: Undefined (0/0).

Furthermore, accuracy treats all misclassifications as equal. In medicine, classifying a malignant tumor as benign (FN) is fatal; classifying a benign tumor as malignant (FP) triggers a follow-up biopsy. Accuracy treats both blunders as identical -1 penalties.

#### Course & Real-World Example
In Session 19 Pre-Read:
- The lecture notes explicitly warn: *"Accuracy alone also hides what kind of mistake the model is making (false positives vs false negatives) — you'll dig into that properly with the confusion matrix next session (Classification Metrics)."*

#### Interviewer Red Flags & Common Traps
- **Red Flag**: Presenting a 98% accuracy score without reporting the confusion matrix, class distribution, or baseline majority rate.
- **Red Flag**: Failing to select metrics aligned with business risk (e.g., choosing Accuracy instead of Recall or PR-AUC for credit fraud).

---

### Question 40: What is the `random_state` parameter in `LogisticRegression`, and does changing it alter the accuracy of a convex solver on standard datasets?

#### Direct Answer
`random_state` controls the pseudo-random number generator seed used by certain numerical solvers (such as `sag`, `saga`, or `liblinear`) when shuffling training data or initializing coordinate descent. For standard convex logistic regression using deterministic solvers like `lbfgs` (scikit-learn's default), changing `random_state` has **zero effect** on model coefficients or accuracy because the objective function has a unique global minimum that is reached deterministically.

#### Technical Intuition & Mechanics
1. **Deterministic Solvers (`solver='lbfgs'`, `'newton-cg'`)**:
   L-BFGS is a quasi-Newton deterministic optimization algorithm. It begins at an analytical zero vector (w=0, b=0) and iteratively calculates curvature using deterministic gradient evaluations. It does not shuffle rows or sample batches. Hence, setting `random_state=42` vs `random_state=123` produces identical coefficients.
2. **Stochastic Solvers (`solver='sag'`, `'saga'`)**:
   Stochastic Average Gradient Descent samples random individual observations or minibatches to estimate gradients. Shuffling the training order changes the optimization path taken per epoch, so `random_state` ensures reproducible trajectories.
3. **Dual Coordinate Descent (`solver='liblinear'`)**:
   `liblinear` uses random coordinate selection when optimizing the dual formulation, making `random_state` relevant for exact reproducibility.

#### Course & Real-World Example
In Session 19:
- `train_test_split` relies heavily on `random_state=42` because data splitting is stochastic.
- `LogisticRegression()` in cell 22 was initialized without `random_state` (`model = LogisticRegression()`) because default `lbfgs` converges to the identical optimal weights deterministically.

#### Interviewer Red Flags & Common Traps
- **Red Flag**: Believing that `random_state` in `LogisticRegression(solver='lbfgs')` functions like a random weight initialization in deep neural networks.
- **Red Flag**: Confusing `random_state` in the model estimator with `random_state` in `train_test_split`.
