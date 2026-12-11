# 04 Debug-Based Questions — Diagnostic & Silent Bug Fixing
## Topic 06: Classification Metrics & Threshold Tuning

> **Curriculum Source**: Grounded strictly in [Session 20: Classification Metrics](file:///d:/Data/Github/course/sessions/.md/2/20.%20Classification%20Metrics)  
> **Topic Root**: [06_classification_metrics_and_threshold_tuning/](file:///d:/Data/Github/course/ML%20interview/06_classification_metrics_and_threshold_tuning/)  
> **Target Audience**: Junior (L3) & Mid-Level (L4) Applied Machine Learning Engineers  
> **Phase**: Phase 2 (Diagnostic Breakdowns, Root Cause Analyses & Corrected Implementations Appended)  
> **Constraint**: Zero NumPy rule. Modern Python, Pandas, and Scikit-Learn syntax.

---

### Challenge 01: The Zero-Fraud Test Split Crash

#### Reported Symptom
A junior engineer runs `train_test_split` on a small transactions dataset with 35 transactions (27 genuine, 8 fraud). When calculating `confusion_matrix(y_test, y_pred)`, scikit-learn prints a 1×1 matrix or crashes with `ValueError: At least one label in y_true must be positive` during custom recall calculations.

#### Buggy Python Script
```python
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix
from sklearn.model_selection import train_test_split

df = pd.read_csv("transactions.csv")  # 27 genuine (0), 8 fraud (1)
X = df[["amount", "hour_of_day"]]
y = df["is_fraud"]

# Buggy split: omitted stratification
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=12
)

model = LogisticRegression()
model.fit(X_train, y_train)
y_pred = model.predict(X_test)

cm = confusion_matrix(y_test, y_pred)
print("Confusion Matrix:\n", cm)
```

#### Diagnostic Tasks
1. Identify the exact line in the splitting code causing this silent data partitioning defect.
2. Explain why random sampling without stratification can isolate all minority fraud cases in the training split.
3. Provide the corrected Scikit-Learn call that guarantees identical class proportions across both training and test sets.

#### Diagnostic Breakdown & Root Cause Analysis
1. **Faulty Line**: Lines 11–13 (`X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=12)`).
2. **Root Cause**: The dataset has only 8 positive fraud instances out of 35 total samples. Random uniform sampling without stratification does not guarantee that both classes appear in both splits. Under `random_state=12`, all 8 fraud cases happened to be allocated to the 28 training rows, leaving the 7 test rows with zero positive instances. Consequently, $TP + FN = 0$, causing metric denominators to collapse.
3. **The Fix**: Pass `stratify=y` to `train_test_split`.

#### Corrected Production Implementation (Zero NumPy)
```python
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix
from sklearn.model_selection import train_test_split

# Safe mock for 35 transactions
df = pd.DataFrame({
    "amount": [15.0] * 27 + [500.0] * 8,
    "hour_of_day": [12] * 27 + [3] * 8,
    "is_fraud": [0] * 27 + [1] * 8,
})
X = df[["amount", "hour_of_day"]]
y = df["is_fraud"]

# Corrected call: mandatory stratification
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

model = LogisticRegression()
model.fit(X_train, y_train)
y_pred = model.predict(X_test)

# Explicitly define labels=[0, 1] to guarantee a 2x2 grid
cm = confusion_matrix(y_test, y_pred, labels=[0, 1])
assert cm.shape == (2, 2)
print("Corrected 2x2 Confusion Matrix:\n", cm)
```

---

### Challenge 02: Inverted Probability Column Indexing

#### Reported Symptom
An engineer writes a custom thresholding rule to flag transactions with $\ge 20\%$ fraud risk (`threshold = 0.20`). In production testing, the model flags 95% of all legitimate transactions as fraud, while genuine fraud cases are labeled safe.

#### Buggy Python Script
```python
from sklearn.linear_model import LogisticRegression

model = LogisticRegression()
model.fit(X_train, y_train)

# Buggy probability extraction
probs = model.predict_proba(X_test)[:, 0]  # Intended to extract fraud probability

threshold = 0.20
y_custom_pred = [1 if p >= threshold else 0 for p in probs]

print("Flagged Fraud Count:", sum(y_custom_pred))
```

#### Diagnostic Tasks
1. Identify the exact indexing error on `model.predict_proba(X_test)`.
2. Explain what `probs[:, 0]` represents versus `probs[:, 1]` in binary Scikit-Learn classifiers.
3. Show the corrected line of code and explain how the error completely inverted the model's decision logic.

#### Diagnostic Breakdown & Root Cause Analysis
1. **Faulty Line**: Line 7 (`probs = model.predict_proba(X_test)[:, 0]`).
2. **Root Cause**: In Scikit-Learn, `model.predict_proba()` orders columns by sorted class label. In a binary problem with target classes `0` and `1`, column 0 represents $P(y=0|X)$ (probability of being genuine), while column 1 represents $P(y=1|X)$ (probability of fraud). Slicing `[:, 0]` extracted the *genuine* probability. Since 95% of transactions have high genuine probability ($> 0.20$), almost every normal customer transaction was flagged as fraud.
3. **The Fix**: Slice column 1: `model.predict_proba(X_test)[:, 1]`.

#### Corrected Production Implementation (Zero NumPy)
```python
from sklearn.linear_model import LogisticRegression

model = LogisticRegression()
model.fit(X_train, y_train)

# Corrected: Slicing column 1 extracts P(y=1|X)
fraud_probs = [row[1] for row in model.predict_proba(X_test)]

threshold = 0.20
y_custom_pred = [1 if p >= threshold else 0 for p in fraud_probs]

print("Correctly Flagged Fraud Cases:", sum(y_custom_pred))
```

---

### Challenge 03: The Hardcoded 0.5 Default on 99:1 Skewed Data

#### Reported Symptom
An ML engineer trains a fraud detection model on a banking dataset where 99% of transactions are genuine and 1% are fraud. The engineer reports: *"The model is production-ready because `model.score(X_test, y_test)` achieved 99.1% accuracy!"* However, in live production, the fraud losses remain completely unchanged.

#### Buggy Python Script
```python
from sklearn.linear_model import LogisticRegression

model = LogisticRegression()
model.fit(X_train, y_train)

# Evaluates accuracy directly via score()
train_acc = model.score(X_train, y_train)
test_acc = model.score(X_test, y_test)

print(f"Train Accuracy: {train_acc:.4f}")
print(f"Test Accuracy : {test_acc:.4f}")

# Model deployed using default predict()
y_pred = model.predict(X_test)
```

#### Diagnostic Tasks
1. Explain why calling `model.score()` or `model.predict()` directly is fundamentally flawed on imbalanced classification data.
2. What happened to the 1% fraud cases under the default 0.5 threshold?
3. Rewrite the evaluation pipeline to calculate Precision, Recall, and F1 Score, and show how to tune the threshold away from 0.5.

#### Diagnostic Breakdown & Root Cause Analysis
1. **Root Cause**: `model.score()` calculates Accuracy. On 99:1 data, predicting 0 for all instances achieves 99.0% accuracy. `model.predict()` applies a hardcoded threshold of 0.5. Because the prior probability of fraud is so low (1%), the model's posterior probabilities for fraud rarely cross 50%. Consequently, `model.predict()` outputted `0` for all transactions. Zero fraud was flagged, allowing 100% of fraud losses to proceed.
2. **The Fix**: Extract probabilities with `predict_proba(X)[:, 1]`, evaluate with `classification_report`, and tune the decision cutoff to a lower threshold (e.g., $t = 0.05$ to $0.15$).

#### Corrected Production Implementation (Zero NumPy)
```python
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report

model = LogisticRegression().fit(X_train, y_train)

# Extract continuous risk scores
fraud_probs = [row[1] for row in model.predict_proba(X_test)]

# Calibrate operational threshold (e.g., 10% risk threshold)
tuned_threshold = 0.10
y_tuned_pred = [1 if p >= tuned_threshold else 0 for p in fraud_probs]

# Report true minority class performance
print("Tuned Evaluation Report:\n", classification_report(y_test, y_tuned_pred, zero_division=0))
```

---

### Challenge 04: Confusion Matrix Quadrant Inversion

#### Reported Symptom
A developer creates an automated dashboard to display model performance metrics. The dashboard shows that Precision is 10% and Recall is 95%, while Scikit-Learn's `classification_report` shows Precision is 95% and Recall is 10%.

#### Buggy Python Script
```python
from sklearn.metrics import confusion_matrix

cm = confusion_matrix(y_test, y_pred)

# Buggy manual unpacking: developer assumed TP is top-left
tp = cm[0, 0]
fp = cm[0, 1]
fn = cm[1, 0]
tn = cm[1, 1]

precision = tp / (tp + fp)
recall = tp / (tp + fn)

print(f"Dashboard Precision: {precision:.4f}")
print(f"Dashboard Recall   : {recall:.4f}")
```

#### Diagnostic Tasks
1. Identify the exact quadrant assignment errors in lines 6–9.
2. Map the true positions of `TN`, `FP`, `FN`, and `TP` inside Scikit-Learn's 2×2 `confusion_matrix` array.
3. Provide the idiomatic one-line unpacking call using `.ravel()` that eliminates manual indexing errors.

#### Diagnostic Breakdown & Root Cause Analysis
1. **Faulty Lines**: Lines 6–9. The developer assumed `cm[0, 0]` was True Positive and `cm[1, 1]` was True Negative.
2. **Root Cause**: In Scikit-Learn, index 0 is class 0 (Negative). Thus, `cm[0, 0]` is True Negative, and `cm[1, 1]` is True Positive. Swapping them swapped the entire mathematical formulation of Precision and Recall.
3. **The Fix**: Use `tn, fp, fn, tp = cm.ravel()`.

#### Corrected Production Implementation (Zero NumPy)
```python
from sklearn.metrics import confusion_matrix

cm = confusion_matrix(y_test, y_pred, labels=[0, 1])

# Correct, idiomatic one-line unpacking
tn, fp, fn, tp = cm.ravel()

precision = tp / (tp + fp) if (tp + fp) > 0 else 0.0
recall = tp / (tp + fn) if (tp + fn) > 0 else 0.0

print(f"Verified Dashboard Precision: {precision:.4f}")
print(f"Verified Dashboard Recall   : {recall:.4f}")
```

---

### Challenge 05: Unhandled ZeroDivision Crash at Strict Cutoff

#### Reported Symptom
An engineer writes a script to sweep thresholds from 0.1 to 0.95. At cutoff 0.95, the script abruptly halts with `ZeroDivisionError: division by zero` or emits an ugly Scikit-Learn `UndefinedMetricWarning`.

#### Buggy Python Script
```python
from sklearn.metrics import f1_score, precision_score, recall_score

y_test = [0, 0, 0, 1, 1]
probs  = [0.10, 0.25, 0.40, 0.70, 0.85]

# Strict threshold where no sample qualifies as positive
threshold = 0.95
y_pred = [1 if p >= threshold else 0 for p in probs]

# Crashes or emits severe warning
prec = precision_score(y_test, y_pred)
rec  = recall_score(y_test, y_pred)
f1   = f1_score(y_test, y_pred)

print(f"t={threshold} -> Prec={prec}, Rec={rec}, F1={f1}")
```

#### Diagnostic Tasks
1. Why does `precision_score` encounter a division by zero when `threshold = 0.95`?
2. Which parameter in `precision_score`, `recall_score`, and `f1_score` explicitly controls the fallback value when predictions contain zero positive instances?
3. Provide the corrected, production-safe metric calls that cleanly output `0.0`.

#### Diagnostic Breakdown & Root Cause Analysis
1. **Root Cause**: Because `max(probs) = 0.85`, setting `threshold = 0.95` yields `y_pred = [0, 0, 0, 0, 0]`. Both $TP = 0$ and $FP = 0$. In `precision_score`, the denominator $TP + FP = 0$, leading to $0 / 0$.
2. **The Fix**: Pass `zero_division=0` to all Scikit-Learn metric calls.

#### Corrected Production Implementation (Zero NumPy)
```python
from sklearn.metrics import f1_score, precision_score, recall_score

y_test = [0, 0, 0, 1, 1]
probs  = [0.10, 0.25, 0.40, 0.70, 0.85]

threshold = 0.95
y_pred = [1 if p >= threshold else 0 for p in probs]

# Safe parameterization silences warnings and returns defined 0.0
prec = precision_score(y_test, y_pred, zero_division=0)
rec  = recall_score(y_test, y_pred, zero_division=0)
f1   = f1_score(y_test, y_pred, zero_division=0)

print(f"t={threshold} -> Prec={prec:.4f}, Rec={rec:.4f}, F1={f1:.4f}")
```

---

### Challenge 06: Test Set Data Leakage During Threshold Tuning

#### Reported Symptom
An engineer reports achieving an F1 score of 0.88 on their test set after trying 100 different thresholds and picking the best one. When the model is deployed to live production traffic, the F1 score plummets to 0.62.

#### Buggy Python Script
```python
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import f1_score
from sklearn.model_selection import train_test_split

# Split into train and test only
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

model = LogisticRegression()
model.fit(X_train, y_train)

probs_test = model.predict_proba(X_test)[:, 1]

# Bug: Tuning threshold directly on the final test set!
best_t, best_f1 = 0.5, 0.0
for t in [i * 0.01 for i in range(1, 100)]:
    preds = [1 if p >= t else 0 for p in probs_test]
    score = f1_score(y_test, preds, zero_division=0)
    if score > best_f1:
        best_f1 = score
        best_t = t

print(f"Optimal Threshold Selected on Test: {best_t:.2f} (F1: {best_f1:.4f})")
```

#### Diagnostic Tasks
1. Explain why selecting the decision threshold `best_t` on `(X_test, y_test)` constitutes evaluation data leakage.
2. Why did this leakage cause the model's production performance to fall drastically from 0.88 to 0.62?
3. Restructure the pipeline into a 3-way partition (Train, Validation, Test) where threshold tuning is properly isolated from final evaluation.

#### Diagnostic Breakdown & Root Cause Analysis
1. **Root Cause**: The engineer used the test set to optimize a hyperparameter (`best_t`). The selected threshold overfitted to the random noise and sample distribution of that specific test partition, creating optimization bias.
2. **The Fix**: Carve out a separate **Validation Set**. Select `best_t` on the Validation set, then evaluate that frozen threshold once on the held-out Test set.

#### Corrected Production Implementation (Zero NumPy)
```python
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import f1_score
from sklearn.model_selection import train_test_split

# 3-way split: 60% Train, 20% Val, 20% Test
X_temp, X_test, y_temp, y_test = train_test_split(
    X, y, test_size=0.20, random_state=42, stratify=y
)
X_train, X_val, y_train, y_val = train_test_split(
    X_temp, y_temp, test_size=0.25, random_state=42, stratify=y_temp
)

model = LogisticRegression().fit(X_train, y_train)

# Step 1: Tune cutoff on Validation Set
probs_val = [row[1] for row in model.predict_proba(X_val)]
best_t, best_val_f1 = 0.5, -1.0
for t in [i * 0.02 for i in range(1, 50)]:
    preds_val = [1 if p >= t else 0 for p in probs_val]
    val_f1 = f1_score(y_val, preds_val, zero_division=0)
    if val_f1 > best_val_f1:
        best_val_f1 = val_f1
        best_t = t

# Step 2: Evaluate frozen threshold on held-out Test Set
probs_test = [row[1] for row in model.predict_proba(X_test)]
final_test_preds = [1 if p >= best_t else 0 for p in probs_test]
honest_test_f1 = f1_score(y_test, final_test_preds, zero_division=0)

print(f"Tuned on Val: t={best_t:.2f} (Val F1: {best_val_f1:.4f})")
print(f"Honest Test Evaluation F1: {honest_test_f1:.4f}")
```

---

### Challenge 07: False Evaluation via `scoring='accuracy'` in Cross-Validation

#### Reported Symptom
A data scientist uses `cross_val_score` to compare a Baseline model against an expensive Gradient Boosting model on a fraud dataset with 98% non-fraud cases. Both models return cross-validation scores of `[0.981, 0.979, 0.980, 0.982, 0.980]`, leading the team to conclude the models perform identically.

#### Buggy Python Script
```python
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score

dummy = DummyClassifier(strategy="most_frequent")
logreg = LogisticRegression()

# Buggy evaluation: default scoring='accuracy'
dummy_scores = cross_val_score(dummy, X, y, cv=5)
logreg_scores = cross_val_score(logreg, X, y, cv=5)

print("Dummy CV Accuracy :", dummy_scores.mean())
print("LogReg CV Accuracy:", logreg_scores.mean())
```

#### Diagnostic Tasks
1. Explain why `cross_val_score` defaults to accuracy for classifiers and why this metric hides model divergence on imbalanced data.
2. Which alternative scoring parameters (`scoring='f1'`, `scoring='roc_auc'`, `scoring='precision'`) should be passed to properly evaluate fraud detection capability?
3. Rewrite the cross-validation script using `StratifiedKFold` and `scoring='f1'` to expose the real performance difference between the dummy and trained models.

#### Diagnostic Breakdown & Root Cause Analysis
1. **Root Cause**: `cross_val_score` defaults to `model.score()`, which computes accuracy. On a 98:2 dataset, predicting 0 everywhere yields 98% accuracy. Both models scored ~98% because accuracy is blind to the 2% minority fraud class.
2. **The Fix**: Pass `scoring='f1'` or `scoring='roc_auc'` and use `StratifiedKFold`.

#### Corrected Production Implementation (Zero NumPy)
```python
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold, cross_val_score

cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)

dummy = DummyClassifier(strategy="most_frequent")
logreg = LogisticRegression()

# Evaluate with F1 to reveal true discriminative performance
dummy_f1 = cross_val_score(dummy, X, y, cv=cv, scoring="f1")
logreg_f1 = cross_val_score(logreg, X, y, cv=cv, scoring="f1")

print(f"Dummy CV F1 : {dummy_f1.mean():.4f} (Reveals 0% fraud detection!)")
print(f"LogReg CV F1: {logreg_f1.mean():.4f} (True model learning exposed)")
```

---

### Challenge 08: Deceptive ROC-AUC on Extreme Skew

#### Reported Symptom
In an ad-click prediction pipeline (click rate = 0.05%), an engineer reports an outstanding ROC-AUC score of 0.94. However, the business reports that 98% of users served ads never clicked, wasting marketing budget.

#### Buggy Python Script
```python
from sklearn.metrics import roc_auc_score

# 10,000 impressions: only 5 actual clicks (99.95% non-clicks)
y_true = [0]*9995 + [1]*5

# Model produces 200 false alarms and catches 4 clicks
# ROC-AUC remains artificially inflated
auc = roc_auc_score(y_true, mock_predicted_probs)
print(f"Reported ROC-AUC: {auc:.4f}")  # Prints 0.9412
```

#### Diagnostic Tasks
1. Mathematically explain why the False Positive Rate ($FPR = FP / (FP + TN)$) remains tiny even when 200 false alarms occur.
2. Contrast what happens to Precision ($TP / (TP + FP)$) when $FP = 200$ and $TP = 4$.
3. Why should the engineer replace the ROC Curve with the Precision-Recall Curve and compute PR-AUC (`average_precision_score`) for this task?

#### Diagnostic Breakdown & Root Cause Analysis
1. **Root Cause**: $FPR = \frac{FP}{FP + TN} = \frac{200}{200 + 9,795} \approx 0.02$ (2%). On the ROC curve, a 2% FPR appears negligible. However, Precision is $\frac{TP}{TP + FP} = \frac{4}{4 + 200} = \frac{4}{204} \approx 0.0196$ (under 2%!). 98% of served ads are wasted.
2. **The Fix**: Evaluate using `average_precision_score` (PR-AUC) and plot the Precision-Recall curve.

#### Corrected Production Implementation (Zero NumPy)
```python
from sklearn.metrics import average_precision_score, precision_score, roc_auc_score

# Replacing deceptive ROC-AUC with Average Precision (PR-AUC)
pr_auc = average_precision_score(y_true, mock_predicted_probs)
roc_auc = roc_auc_score(y_true, mock_predicted_probs)

print(f"Deceptive ROC-AUC    : {roc_auc:.4f}")
print(f"Honest PR-AUC (Truth): {pr_auc:.4f} (Exposes poor precision!)")
```

---

### Challenge 09: Unscaled Feature Distortion in Logistic Probability Estimates

#### Reported Symptom
A logistic regression model is trained on `amount` (range: \$5.00 to \$50,000.00) and `hour_of_day` (range: 0 to 23). The resulting predicted probabilities from `predict_proba` are all clustered between 0.48 and 0.52, and regularized weights fail to converge.

#### Buggy Python Script
```python
import pandas as pd
from sklearn.linear_model import LogisticRegression

df = pd.read_csv("transactions.csv")
X = df[["amount", "hour_of_day"]]  # Raw unscaled features
y = df["is_fraud"]

model = LogisticRegression(penalty="l2", C=1.0)
model.fit(X, y)

probs = model.predict_proba(X)[:, 1]
print("Probability min-max:", min(probs), max(probs))
```

#### Diagnostic Tasks
1. Explain how high-magnitude features dominate the L2 regularization penalty and impede gradient descent convergence in Scikit-Learn's `LogisticRegression`.
2. Why does poor feature scaling compress sigmoid outputs around the center ($0.5$), preventing meaningful threshold tuning?
3. Fix the script by creating a clean `Pipeline` containing `StandardScaler` and `LogisticRegression`.

#### Diagnostic Breakdown & Root Cause Analysis
1. **Root Cause**: `amount` spans up to 50,000, while `hour_of_day` spans 0–23. Scikit-Learn applies L2 penalty $\sum B_j^2$. To minimize loss, the optimizer squashes the weight on `amount` to an infinitesimal number and suppresses `hour_of_day`, preventing the linear logit $z$ from expanding away from 0.0. Consequently, $\sigma(z) \approx \sigma(0) = 0.50$.
2. **The Fix**: Wrap `StandardScaler` and `LogisticRegression` into a `Pipeline`.

#### Corrected Production Implementation (Zero NumPy)
```python
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

pipeline = Pipeline([
    ("scaler", StandardScaler()),
    ("classifier", LogisticRegression(penalty="l2", C=1.0)),
])

pipeline.fit(X, y)
probs = pipeline.predict_proba(X)[:, 1]

print(f"Calibrated Probability Range: [{min(probs):.4f}, {max(probs):.4f}]")
```

---

### Challenge 10: Dimension Mismatch in Precision-Recall Curve Plotting

#### Reported Symptom
An engineer attempts to plot the Precision-Recall curve using Scikit-Learn's `precision_recall_curve` function and encounters:
`ValueError: x and y must have same first dimension, but have shapes (24,) and (25,)`.

#### Buggy Python Script
```python
import matplotlib.pyplot as plt
from sklearn.metrics import precision_recall_curve

precisions, recalls, thresholds = precision_recall_curve(y_test, probs)

# Buggy plotting call: array shape mismatch!
plt.plot(thresholds, precisions, label="Precision")
plt.plot(thresholds, recalls, label="Recall")
plt.legend()
plt.show()
```

#### Diagnostic Tasks
1. Why does Scikit-Learn's `precision_recall_curve` return `thresholds` with length $n - 1$ while `precisions` and `recalls` have length $n$?
2. What are the specific boundary values appended to `precisions` and `recalls` by Scikit-Learn?
3. Provide the corrected Python slicing syntax (`precisions[:-1]`, `recalls[:-1]`) that resolves the dimension mismatch.

#### Diagnostic Breakdown & Root Cause Analysis
1. **Root Cause**: Scikit-Learn appends an artificial boundary point (`precision = 1.0, recall = 0.0`) to represent the origin where no positive predictions exist. This point does not correspond to any threshold in the data, leaving `thresholds` with length $n-1$.
2. **The Fix**: Slice the last element from `precisions` and `recalls` using `[:-1]`.

#### Corrected Production Implementation (Zero NumPy)
```python
import matplotlib.pyplot as plt
from sklearn.metrics import precision_recall_curve

precisions, recalls, thresholds = precision_recall_curve(y_test, probs)

# Corrected slicing aligns arrays to length n-1
plt.plot(thresholds, precisions[:-1], label="Precision")
plt.plot(thresholds, recalls[:-1], label="Recall")
plt.xlabel("Decision Threshold")
plt.ylabel("Metric Score")
plt.legend()
plt.title("Precision-Recall Trade-off Curve")
```
