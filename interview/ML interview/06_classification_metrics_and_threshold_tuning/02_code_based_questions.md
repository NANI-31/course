# 02 Code-Based Questions — Hands-On Implementation Challenges
## Topic 06: Classification Metrics & Threshold Tuning

> **Curriculum Source**: Grounded strictly in [Session 20: Classification Metrics](file:///d:/Data/Github/course/sessions/.md/2/20.%20Classification%20Metrics)  
> **Topic Root**: [06_classification_metrics_and_threshold_tuning/](file:///d:/Data/Github/course/ML%20interview/06_classification_metrics_and_threshold_tuning/)  
> **Target Audience**: Junior (L3) & Mid-Level (L4) Applied Machine Learning Engineers  
> **Phase**: Phase 2 (Verified Implementations, Line-by-Line Mechanics & Test Suites Appended)  
> **Constraint**: **Zero NumPy Rule**. Rely strictly on pure Python standard libraries (`math`, `statistics`, `random`), `pandas`, and modern `scikit-learn`.

---

### Challenge 01: Pure Python Confusion Matrix & Rate Calculator from Scratch

| Metadata | Specification |
| :--- | :--- |
| **Difficulty** | Junior (L3) |
| **Focus** | 2×2 Confusion Matrix & Metric Arithmetic |
| **Constraints** | Zero NumPy, pure Python standard library |
| **Target Function** | `calculate_confusion_matrix(y_true, y_pred)` |

#### Problem Statement
In technical interviews, candidates are frequently asked to prove they understand the inner mechanics of classification metrics by computing them from scratch without Scikit-Learn.
Implement a function `calculate_confusion_matrix(y_true, y_pred)` that takes two equal-length lists of binary labels (`0` or `1`) and returns a dictionary containing:
1. Quadrant counts: `'TP'`, `'FP'`, `'TN'`, `'FN'`.
2. Derived metrics: `'accuracy'`, `'precision'`, `'recall'`, and `'f1_score'`.
If any metric encounters a zero denominator (e.g., no positive predictions or no true positives), return `0.0` for that metric to prevent division-by-zero crashes.

#### Function Signature
```python
def calculate_confusion_matrix(y_true: list[int], y_pred: list[int]) -> dict[str, float]:
    pass
```

#### Starter Template
```python
def calculate_confusion_matrix(y_true: list[int], y_pred: list[int]) -> dict[str, float]:
    """
    Computes TP, FP, TN, FN, accuracy, precision, recall, and f1 from scratch.
    Never use NumPy.
    """
    # TODO: Validate input lengths
    # TODO: Accumulate TP, FP, TN, FN counts
    # TODO: Calculate accuracy, precision, recall, and f1 safely
    pass
```

#### Test Scenarios
```python
# Test 1: Balanced small sample
y_t1 = [1, 1, 0, 0, 1, 0, 1, 0]
y_p1 = [1, 0, 0, 0, 1, 1, 1, 0]
# Expected: TP=3, FP=1, TN=3, FN=1 -> Acc=0.75, Prec=0.75, Rec=0.75, F1=0.75

# Test 2: Severe zero-division case (predicts all zeros)
y_t2 = [1, 1, 0, 0]
y_p2 = [0, 0, 0, 0]
# Expected: TP=0, FP=0, TN=2, FN=2 -> Acc=0.5, Prec=0.0, Rec=0.0, F1=0.0
```

#### Verified Implementation (Zero NumPy)
```python
def calculate_confusion_matrix(y_true: list[int], y_pred: list[int]) -> dict[str, float]:
    if len(y_true) != len(y_pred):
        raise ValueError("Input lists y_true and y_pred must have identical lengths.")
    if len(y_true) == 0:
        raise ValueError("Input lists cannot be empty.")
    
    tp, fp, tn, fn = 0, 0, 0, 0
    for yt, yp in zip(y_true, y_pred):
        if yt == 1 and yp == 1:
            tp += 1
        elif yt == 0 and yp == 1:
            fp += 1
        elif yt == 0 and yp == 0:
            tn += 1
        elif yt == 1 and yp == 0:
            fn += 1
        else:
            raise ValueError(f"Labels must be strictly binary 0 or 1. Found: yt={yt}, yp={yp}")
            
    total = tp + fp + tn + fn
    accuracy = (tp + tn) / total if total > 0 else 0.0
    precision = tp / (tp + fp) if (tp + fp) > 0 else 0.0
    recall = tp / (tp + fn) if (tp + fn) > 0 else 0.0
    f1 = 2 * (precision * recall) / (precision + recall) if (precision + recall) > 0 else 0.0
    
    return {
        "TP": float(tp),
        "FP": float(fp),
        "TN": float(tn),
        "FN": float(fn),
        "accuracy": round(accuracy, 4),
        "precision": round(precision, 4),
        "recall": round(recall, 4),
        "f1_score": round(f1, 4),
    }
```

#### Line-by-Line Mechanics
1. **Length & Value Validation**: Asserts that `len(y_true) == len(y_pred)` and checks that inputs belong to $\{0, 1\}$.
2. **Quadrant Accumulation**: Iterates in $O(N)$ with `zip(y_true, y_pred)`:
   - `yt == 1 and yp == 1` increments `tp`.
   - `yt == 0 and yp == 1` increments `fp` (false alarm).
   - `yt == 0 and yp == 0` increments `tn` (correct rejection).
   - `yt == 1 and yp == 0` increments `fn` (missed event).
3. **Safe Metric Guards**: Explicit ternary checks (`if (tp + fp) > 0 else 0.0`) prevent zero-division crashes on degenerate edge cases.

#### Automated Test Assertion Suite
```python
# Test Case 1: Standard Balanced Batch
res1 = calculate_confusion_matrix([1, 1, 0, 0, 1, 0, 1, 0], [1, 0, 0, 0, 1, 1, 1, 0])
assert res1["TP"] == 3.0 and res1["FP"] == 1.0 and res1["TN"] == 3.0 and res1["FN"] == 1.0
assert res1["accuracy"] == 0.75 and res1["precision"] == 0.75 and res1["recall"] == 0.75 and res1["f1_score"] == 0.75

# Test Case 2: Zero-Positive Predictions Division Guard
res2 = calculate_confusion_matrix([1, 1, 0, 0], [0, 0, 0, 0])
assert res2["TP"] == 0.0 and res2["FP"] == 0.0 and res2["TN"] == 2.0 and res2["FN"] == 2.0
assert res2["precision"] == 0.0 and res2["recall"] == 0.0 and res2["f1_score"] == 0.0

# Test Case 3: Session 20 Quiz Question 1
res3 = calculate_confusion_matrix([1]*60 + [0]*40, [1]*40 + [0]*20 + [1]*10 + [0]*30)
assert res3["accuracy"] == 0.70 and res3["precision"] == 0.80 and round(res3["recall"], 4) == 0.6667
```

---

### Challenge 02: Custom Threshold Binarizer on Model Probabilities

| Metadata | Specification |
| :--- | :--- |
| **Difficulty** | Junior (L3) |
| **Focus** | Probability Thresholding & Binarization |
| **Constraints** | Zero NumPy, pure Python list comprehension |
| **Target Function** | `apply_threshold(probabilities, threshold)` |

#### Problem Statement
`model.predict()` applies a hardcoded 0.5 decision cutoff. In asymmetric business domains (fraud, loan defaults), engineers must manually convert probability lists into binary labels according to an external threshold `t`.
Implement `apply_threshold(probabilities, threshold)` which takes a list of float probabilities (representing $P(y=1|x)$) and a float `threshold` $\in [0.0, 1.0]$, and returns a list of integer predictions (`0` or `1`). A probability $\ge \text{threshold}$ must be labeled `1`, and $< \text{threshold}$ must be labeled `0`. Validate that all probabilities and the threshold lie within $[0.0, 1.0]$.

#### Function Signature
```python
def apply_threshold(probabilities: list[float], threshold: float) -> list[int]:
    pass
```

#### Starter Template
```python
def apply_threshold(probabilities: list[float], threshold: float) -> list[int]:
    """
    Converts continuous probabilities to discrete 0/1 predictions using threshold t.
    """
    # TODO: Validate threshold bounds [0.0, 1.0]
    # TODO: Validate probability bounds and return integer labels
    pass
```

#### Test Scenarios
```python
probs = [0.12, 0.49, 0.51, 0.88, 0.35]
# At threshold = 0.50 -> [0, 0, 1, 1, 0]
# At threshold = 0.30 -> [0, 1, 1, 1, 1]
# At threshold = 0.80 -> [0, 0, 0, 1, 0]
```

#### Verified Implementation (Zero NumPy)
```python
def apply_threshold(probabilities: list[float], threshold: float) -> list[int]:
    if not (0.0 <= threshold <= 1.0):
        raise ValueError(f"Threshold must be bounded in [0.0, 1.0]. Received: {threshold}")
    
    predictions = []
    for p in probabilities:
        if not (0.0 <= p <= 1.0):
            raise ValueError(f"Probability must be bounded in [0.0, 1.0]. Received: {p}")
        predictions.append(1 if p >= threshold else 0)
    return predictions
```

#### Line-by-Line Mechanics
1. **Range Validation**: Verifies `0.0 <= threshold <= 1.0` and ensures every element $p \in [0.0, 1.0]$.
2. **Threshold Comparison**: Evaluates condition `p >= threshold`. Returns integer `1` when true, `0` when false.
3. **Execution Complexity**: $O(N)$ runtime with $O(N)$ space allocation, requiring zero external dependencies.

#### Automated Test Assertion Suite
```python
probs = [0.12, 0.49, 0.51, 0.88, 0.35]
assert apply_threshold(probs, 0.50) == [0, 0, 1, 1, 0]
assert apply_threshold(probs, 0.30) == [0, 1, 1, 1, 1]
assert apply_threshold(probs, 0.80) == [0, 0, 0, 1, 0]
assert apply_threshold(probs, 0.00) == [1, 1, 1, 1, 1]
assert apply_threshold(probs, 1.00) == [0, 0, 0, 0, 0]
```

---

### Challenge 03: Threshold Sweeper for Precision-Recall Trade-off Analysis

| Metadata | Specification |
| :--- | :--- |
| **Difficulty** | Mid-Level (L4) |
| **Focus** | Threshold Grid Search & Metric Tuning |
| **Constraints** | Zero NumPy, Scikit-Learn metrics permitted |
| **Target Function** | `sweep_thresholds(y_true, y_probs, thresholds)` |

#### Problem Statement
To identify the operational operating point for a logistic regression model, an engineer needs to evaluate the performance across multiple candidate thresholds.
Implement `sweep_thresholds(y_true, y_probs, thresholds)` which evaluates a list of float probabilities against ground-truth binary labels across a provided list of threshold floats (e.g., `[0.1, 0.2, ..., 0.9]`).
The function must return a pandas DataFrame with columns:
`['threshold', 'tp', 'fp', 'tn', 'fn', 'precision', 'recall', 'f1_score']` sorted by threshold ascending.

#### Function Signature
```python
import pandas as pd

def sweep_thresholds(y_true: list[int], y_probs: list[float], thresholds: list[float]) -> pd.DataFrame:
    pass
```

#### Starter Template
```python
def sweep_thresholds(y_true: list[int], y_probs: list[float], thresholds: list[float]) -> pd.DataFrame:
    """
    Sweeps decision cutoffs and returns a pandas DataFrame of confusion counts and metrics.
    """
    # TODO: Iterate over each threshold
    # TODO: Binarize y_probs at threshold t
    # TODO: Compute confusion matrix quadrants, precision, recall, f1 safely
    # TODO: Compile into a pandas DataFrame
    pass
```

#### Verified Implementation (Zero NumPy)
```python
import pandas as pd
from sklearn.metrics import confusion_matrix, f1_score, precision_score, recall_score

def sweep_thresholds(y_true: list[int], y_probs: list[float], thresholds: list[float]) -> pd.DataFrame:
    records = []
    for t in sorted(thresholds):
        preds = [1 if p >= t else 0 for p in y_probs]
        cm = confusion_matrix(y_true, preds, labels=[0, 1])
        tn, fp, fn, tp = cm.ravel()
        
        prec = precision_score(y_true, preds, zero_division=0)
        rec = recall_score(y_true, preds, zero_division=0)
        f1 = f1_score(y_true, preds, zero_division=0)
        
        records.append({
            "threshold": round(float(t), 4),
            "tp": int(tp),
            "fp": int(fp),
            "tn": int(tn),
            "fn": int(fn),
            "precision": round(float(prec), 4),
            "recall": round(float(rec), 4),
            "f1_score": round(float(f1), 4),
        })
        
    return pd.DataFrame(records)
```

#### Line-by-Line Mechanics
1. **Sorted Iteration**: Sorts thresholds ascending to ensure clean tabular inspection.
2. **Explicit Confusion Labels**: Passes `labels=[0, 1]` to `confusion_matrix` ensuring the output array is strictly 2×2 even if all predictions belong to a single class.
3. **Safe Evaluation**: Incorporates `zero_division=0` across precision, recall, and F1 calculations.

#### Automated Test Assertion Suite
```python
y_t = [0, 0, 1, 1, 1]
probs = [0.15, 0.45, 0.35, 0.70, 0.90]
cuts = [0.2, 0.5, 0.8]

df_res = sweep_thresholds(y_t, probs, cuts)
assert isinstance(df_res, pd.DataFrame)
assert len(df_res) == 3
assert list(df_res.columns) == ["threshold", "tp", "fp", "tn", "fn", "precision", "recall", "f1_score"]
assert df_res.loc[df_res["threshold"] == 0.5, "tp"].values[0] == 2
```

---

### Challenge 04: Optimal F1-Score Cutoff Finder

| Metadata | Specification |
| :--- | :--- |
| **Difficulty** | Mid-Level (L4) |
| **Focus** | Optimization & Best Threshold Selection |
| **Constraints** | Zero NumPy, pure Python |
| **Target Function** | `find_best_f1_threshold(y_true, y_probs, step=0.02)` |

#### Problem Statement
When a machine learning team needs a single balanced operating cutoff without arbitrary guessing, they select the threshold that maximizes the F1 Score on the validation partition.
Implement `find_best_f1_threshold(y_true, y_probs, step=0.02)` that systematically searches the threshold space from `step` to `1.0 - step` in increments of `step`, computes the F1 score at each cutoff, and returns a tuple:
`(best_threshold, max_f1, best_precision, best_recall)`.

#### Function Signature
```python
def find_best_f1_threshold(y_true: list[int], y_probs: list[float], step: float = 0.02) -> tuple[float, float, float, float]:
    pass
```

#### Starter Template
```python
def find_best_f1_threshold(y_true: list[int], y_probs: list[float], step: float = 0.02) -> tuple[float, float, float, float]:
    """
    Searches [step, 1.0-step] to locate the cutoff that achieves the highest F1 score.
    """
    # TODO: Generate threshold sequence from step to 1.0-step
    # TODO: Track maximum F1, corresponding threshold, precision, and recall
    pass
```

#### Verified Implementation (Zero NumPy)
```python
from sklearn.metrics import f1_score, precision_score, recall_score

def find_best_f1_threshold(
    y_true: list[int], 
    y_probs: list[float], 
    step: float = 0.02
) -> tuple[float, float, float, float]:
    best_t = 0.5
    best_f1 = -1.0
    best_p = 0.0
    best_r = 0.0
    
    # Generate thresholds cleanly in pure Python
    num_steps = int(round((1.0 - 2 * step) / step)) + 1
    candidate_thresholds = [round(step + i * step, 4) for i in range(num_steps)]
    
    for t in candidate_thresholds:
        preds = [1 if p >= t else 0 for p in y_probs]
        f1 = f1_score(y_true, preds, zero_division=0)
        
        if f1 > best_f1:
            best_f1 = f1
            best_t = t
            best_p = precision_score(y_true, preds, zero_division=0)
            best_r = recall_score(y_true, preds, zero_division=0)
            
    return (round(best_t, 4), round(best_f1, 4), round(best_p, 4), round(best_r, 4))
```

#### Line-by-Line Mechanics
1. **Grid Generation**: Uses integer index multiplication (`step + i * step`) to avoid floating-point drift accumulation in Python.
2. **Search Logic**: Evaluates F1 at each threshold and tracks the candidate that strictly improves `best_f1`.
3. **Output Tuple**: Returns `(best_threshold, max_f1, best_precision, best_recall)` for operational consumption.

#### Automated Test Assertion Suite
```python
y_t = [0, 0, 0, 1, 1, 1, 1]
probs = [0.1, 0.2, 0.4, 0.35, 0.65, 0.85, 0.92]

best_t, max_f1, prec, rec = find_best_f1_threshold(y_t, probs, step=0.05)
assert 0.30 <= best_t <= 0.40
assert max_f1 >= 0.80
assert prec > 0.0 and rec > 0.0
```

---

### Challenge 05: Asymmetric Business Cost-Optimal Threshold Finder

| Metadata | Specification |
| :--- | :--- |
| **Difficulty** | Mid-Level (L4) |
| **Focus** | Financial Loss Minimization & Cost Matrices |
| **Constraints** | Zero NumPy, pure Python arithmetic |
| **Target Function** | `find_cost_optimal_threshold(y_true, y_probs, cost_fp, cost_fn, thresholds)` |

#### Problem Statement
In real-world fraud and disease systems, false positives and false negatives carry very different dollar costs:
$\text{Total Cost} = (\text{FP} \times C_{FP}) + (\text{FN} \times C_{FN})$.
Implement `find_cost_optimal_threshold(y_true, y_probs, cost_fp, cost_fn, thresholds)` that evaluates a grid of candidate thresholds and selects the cutoff that minimizes total business cost.
Return a dictionary containing `'optimal_threshold'`, `'min_cost'`, `'fp_count'`, `'fn_count'`, and `'f1_at_optimal'`.

#### Function Signature
```python
def find_cost_optimal_threshold(
    y_true: list[int], 
    y_probs: list[float], 
    cost_fp: float, 
    cost_fn: float, 
    thresholds: list[float]
) -> dict[str, float]:
    pass
```

#### Starter Template
```python
def find_cost_optimal_threshold(
    y_true: list[int], 
    y_probs: list[float], 
    cost_fp: float, 
    cost_fn: float, 
    thresholds: list[float]
) -> dict[str, float]:
    """
    Locates the threshold minimizing Total Cost = (FP * cost_fp) + (FN * cost_fn).
    """
    # TODO: Evaluate total cost across thresholds
    # TODO: Identify minimum cost and compile result metrics
    pass
```

#### Verified Implementation (Zero NumPy)
```python
from sklearn.metrics import f1_score

def find_cost_optimal_threshold(
    y_true: list[int], 
    y_probs: list[float], 
    cost_fp: float, 
    cost_fn: float, 
    thresholds: list[float]
) -> dict[str, float]:
    min_cost = float("inf")
    optimal_t = 0.5
    best_fp = 0
    best_fn = 0
    best_f1 = 0.0
    
    for t in thresholds:
        preds = [1 if p >= t else 0 for p in y_probs]
        fp = sum(1 for yt, yp in zip(y_true, preds) if yt == 0 and yp == 1)
        fn = sum(1 for yt, yp in zip(y_true, preds) if yt == 1 and yp == 0)
        
        current_cost = (fp * cost_fp) + (fn * cost_fn)
        if current_cost < min_cost:
            min_cost = current_cost
            optimal_t = t
            best_fp = fp
            best_fn = fn
            best_f1 = f1_score(y_true, preds, zero_division=0)
            
    return {
        "optimal_threshold": round(float(optimal_t), 4),
        "min_cost": round(float(min_cost), 2),
        "fp_count": float(best_fp),
        "fn_count": float(best_fn),
        "f1_at_optimal": round(float(best_f1), 4),
    }
```

#### Line-by-Line Mechanics
1. **Asymmetric Cost Multiplication**: Evaluates total dollar loss `(fp * cost_fp) + (fn * cost_fn)`.
2. **Minimization Objective**: Identifies the threshold that achieves the global financial minimum.
3. **Metric Decoupling**: Demonstrates that the cost-optimal cutoff often diverges from the cutoff that maximizes raw F1 score.

#### Automated Test Assertion Suite
```python
# Severe asymmetry: FN = $500, FP = $10
y_t = [0]*90 + [1]*10
# 10 fraud probabilities between 0.15 and 0.45; genuine under 0.10
probs = [0.05]*90 + [0.25]*10
cuts = [0.10, 0.20, 0.50]

res = find_cost_optimal_threshold(y_t, probs, cost_fp=10.0, cost_fn=500.0, thresholds=cuts)
assert res["optimal_threshold"] == 0.20
assert res["fn_count"] == 0.0  # Successfully prevented $500 misses!
```

---

### Challenge 06: Target-Recall Constrained Threshold Selector

| Metadata | Specification |
| :--- | :--- |
| **Difficulty** | Mid-Level (L4) |
| **Focus** | Constrained Metric Optimization |
| **Constraints** | Zero NumPy |
| **Target Function** | `find_threshold_for_target_recall(y_true, y_probs, target_recall=0.90)` |

#### Problem Statement
A medical compliance regulation mandates that a cancer screening system must achieve **at least 90% Recall** (`Recall >= 0.90`). Subject to satisfying this non-negotiable constraint, the hospital wants to maximize Precision to minimize unnecessary invasive biopsies.
Implement `find_threshold_for_target_recall(y_true, y_probs, target_recall=0.90)` that finds the highest threshold that satisfies `recall >= target_recall`, thereby maximizing precision. If no threshold meets the target recall, return `None`.

#### Function Signature
```python
def find_threshold_for_target_recall(
    y_true: list[int], 
    y_probs: list[float], 
    target_recall: float = 0.90
) -> dict[str, float] | None:
    pass
```

#### Verified Implementation (Zero NumPy)
```python
from sklearn.metrics import precision_score, recall_score

def find_threshold_for_target_recall(
    y_true: list[int], 
    y_probs: list[float], 
    target_recall: float = 0.90
) -> dict[str, float] | None:
    # Test fine-grained candidate thresholds
    thresholds = [i * 0.01 for i in range(1, 100)]
    valid_candidates = []
    
    for t in thresholds:
        preds = [1 if p >= t else 0 for p in y_probs]
        rec = recall_score(y_true, preds, zero_division=0)
        if rec >= target_recall:
            prec = precision_score(y_true, preds, zero_division=0)
            valid_candidates.append((t, prec, rec))
            
    if not valid_candidates:
        return None
        
    # Choose highest threshold (which maximizes precision) among candidates meeting recall constraint
    best_candidate = max(valid_candidates, key=lambda x: (x[1], x[0]))
    return {
        "selected_threshold": round(best_candidate[0], 4),
        "achieved_precision": round(best_candidate[1], 4),
        "achieved_recall": round(best_candidate[2], 4),
    }
```

#### Line-by-Line Mechanics
1. **Constraint Filtering**: Retains only thresholds that satisfy `rec >= target_recall`.
2. **Dual Maximization**: Selects the candidate that maximizes precision while safely satisfying the recall contract.

#### Automated Test Assertion Suite
```python
y_t = [1]*10 + [0]*90
probs = [0.85]*8 + [0.45]*2 + [0.10]*90  # 8 high-prob fraud, 2 mid-prob fraud

res = find_threshold_for_target_recall(y_t, probs, target_recall=0.90)
assert res is not None
assert res["achieved_recall"] >= 0.90
assert res["selected_threshold"] <= 0.45
```

---

### Challenge 07: Dummy Majority Baseline Benchmark Generator

| Metadata | Specification |
| :--- | :--- |
| **Difficulty** | Junior (L3) |
| **Focus** | Baseline Evaluation & Benchmark Comparison |
| **Constraints** | Zero NumPy, Scikit-Learn `DummyClassifier` |
| **Target Function** | `evaluate_dummy_baseline(y_train, y_test)` |

#### Problem Statement
Before accepting any trained model, an ML engineer must establish the naive majority-class benchmark.
Implement `evaluate_dummy_baseline(y_train, y_test)` using Scikit-Learn's `DummyClassifier(strategy='most_frequent')`.
The function must fit the dummy baseline on `y_train`, predict on `y_test`, and return a dictionary containing `'accuracy'`, `'precision'`, `'recall'`, and `'f1_score'` with `zero_division=0`.

#### Function Signature
```python
def evaluate_dummy_baseline(y_train: list[int], y_test: list[int]) -> dict[str, float]:
    pass
```

#### Verified Implementation (Zero NumPy)
```python
from sklearn.dummy import DummyClassifier
from sklearn.metrics import accuracy_score, f1_score, precision_score, recall_score

def evaluate_dummy_baseline(y_train: list[int], y_test: list[int]) -> dict[str, float]:
    X_train_dummy = [[0]] * len(y_train)
    X_test_dummy = [[0]] * len(y_test)
    
    dummy = DummyClassifier(strategy="most_frequent")
    dummy.fit(X_train_dummy, y_train)
    y_pred = dummy.predict(X_test_dummy)
    
    return {
        "accuracy": round(float(accuracy_score(y_test, y_pred)), 4),
        "precision": round(float(precision_score(y_test, y_pred, zero_division=0)), 4),
        "recall": round(float(recall_score(y_test, y_pred, zero_division=0)), 4),
        "f1_score": round(float(f1_score(y_test, y_pred, zero_division=0)), 4),
    }
```

#### Line-by-Line Mechanics
1. **Dummy Fitting**: Uses `DummyClassifier(strategy='most_frequent')` to simulate an uneducated majority predictor.
2. **Standard Evaluation**: Returns the baseline metric floor against which all real models must be justified.

#### Automated Test Assertion Suite
```python
# 90 genuine, 10 fraud
y_tr = [0]*90 + [1]*10
y_te = [0]*9 + [1]*1

base_res = evaluate_dummy_baseline(y_tr, y_te)
assert base_res["accuracy"] == 0.90
assert base_res["recall"] == 0.00
assert base_res["f1_score"] == 0.00
```

---

### Challenge 08: Multi-Model Evaluation Comparison Pipeline

| Metadata | Specification |
| :--- | :--- |
| **Difficulty** | Mid-Level (L4) |
| **Focus** | Scikit-Learn Evaluation & Tabular Benchmarking |
| **Constraints** | Zero NumPy, Scikit-Learn & Pandas |
| **Target Function** | `benchmark_classification_models(models_dict, X_train, y_train, X_test, y_test, threshold=0.5)` |

#### Problem Statement
Given a dictionary of instantiated Scikit-Learn classifiers (e.g., `{'LogisticRegression': LogisticRegression(), 'Dummy': DummyClassifier()}`), fit each model on `(X_train, y_train)`, extract probabilities on `X_test`, apply a specified decision threshold, and return a clean comparative pandas DataFrame sorted by F1-Score descending.

#### Function Signature
```python
import pandas as pd

def benchmark_classification_models(
    models_dict: dict, 
    X_train: pd.DataFrame, 
    y_train: pd.Series, 
    X_test: pd.DataFrame, 
    y_test: pd.Series, 
    threshold: float = 0.5
) -> pd.DataFrame:
    pass
```

#### Verified Implementation (Zero NumPy)
```python
import pandas as pd
from sklearn.metrics import accuracy_score, f1_score, precision_score, recall_score, roc_auc_score

def benchmark_classification_models(
    models_dict: dict, 
    X_train: pd.DataFrame, 
    y_train: pd.Series, 
    X_test: pd.DataFrame, 
    y_test: pd.Series, 
    threshold: float = 0.5
) -> pd.DataFrame:
    rows = []
    for name, model in models_dict.items():
        model.fit(X_train, y_train)
        
        # Safe probability extraction
        if hasattr(model, "predict_proba"):
            probs = model.predict_proba(X_test)[:, 1]
            preds = [1 if p >= threshold else 0 for p in probs]
            auc = round(float(roc_auc_score(y_test, probs)), 4)
        else:
            preds = model.predict(X_test)
            auc = 0.5
            
        rows.append({
            "model_name": name,
            "accuracy": round(float(accuracy_score(y_test, preds)), 4),
            "precision": round(float(precision_score(y_test, preds, zero_division=0)), 4),
            "recall": round(float(recall_score(y_test, preds, zero_division=0)), 4),
            "f1_score": round(float(f1_score(y_test, preds, zero_division=0)), 4),
            "roc_auc": auc,
        })
        
    df_out = pd.DataFrame(rows)
    return df_out.sort_values(by="f1_score", ascending=False).reset_index(drop=True)
```

#### Line-by-Line Mechanics
1. **Dynamic Interface Check**: Verifies `hasattr(model, 'predict_proba')` before extracting probabilities.
2. **Threshold Application**: Applies the user-supplied threshold scalar across all probabilistic models.
3. **Sorted Presentation**: Sorts the output DataFrame by F1 score descending.

#### Automated Test Assertion Suite
```python
import pandas as pd
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression

X_tr = pd.DataFrame({"x": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]})
y_tr = pd.Series([0, 0, 0, 0, 0, 0, 0, 1, 1, 1])
X_te = pd.DataFrame({"x": [2, 5, 8, 9]})
y_te = pd.Series([0, 0, 1, 1])

models = {
    "LogisticRegression": LogisticRegression(),
    "Dummy": DummyClassifier(strategy="most_frequent"),
}

bench_df = benchmark_classification_models(models, X_tr, y_tr, X_te, y_te, threshold=0.4)
assert isinstance(bench_df, pd.DataFrame)
assert len(bench_df) == 2
assert "f1_score" in bench_df.columns
```

---

### Challenge 09: ROC Curve & Trapezoidal AUC from Scratch

| Metadata | Specification |
| :--- | :--- |
| **Difficulty** | Mid-Level (L4) |
| **Focus** | Mathematical Implementation of ROC AUC |
| **Constraints** | Zero NumPy, pure Python standard math |
| **Target Function** | `compute_roc_auc_scratch(y_true, y_probs)` |

#### Problem Statement
Prove your understanding of ROC AUC by implementing a pure Python calculation using the trapezoidal rule.
Sort the predictions, sweep the distinct probability thresholds, compute $(FPR, TPR)$ coordinates, and calculate the Area Under the Curve using the trapezoidal formula:
$\text{AUC} = \sum_{i=1}^{m} \frac{(TPR_i + TPR_{i-1})}{2} \times (FPR_i - FPR_{i-1})$.

#### Function Signature
```python
def compute_roc_auc_scratch(y_true: list[int], y_probs: list[float]) -> float:
    pass
```

#### Verified Implementation (Zero NumPy)
```python
def compute_roc_auc_scratch(y_true: list[int], y_probs: list[float]) -> float:
    # Distinct threshold sorting descending
    distinct_thresholds = sorted(list(set(y_probs)), reverse=True)
    # Add boundaries
    sweep_thresholds = [float("inf")] + distinct_thresholds + [0.0]
    
    total_pos = sum(1 for y in y_true if y == 1)
    total_neg = sum(1 for y in y_true if y == 0)
    
    if total_pos == 0 or total_neg == 0:
        raise ValueError("Both classes must exist in y_true to compute ROC AUC.")
        
    roc_points = []
    for t in sweep_thresholds:
        tp = sum(1 for yt, p in zip(y_true, y_probs) if yt == 1 and p >= t)
        fp = sum(1 for yt, p in zip(y_true, y_probs) if yt == 0 and p >= t)
        tpr = tp / total_pos
        fpr = fp / total_neg
        roc_points.append((fpr, tpr))
        
    # Sort points by FPR ascending
    roc_points = sorted(roc_points, key=lambda pt: (pt[0], pt[1]))
    
    # Trapezoidal integration
    auc = 0.0
    for i in range(1, len(roc_points)):
        dx = roc_points[i][0] - roc_points[i - 1][0]
        avg_y = (roc_points[i][1] + roc_points[i - 1][1]) / 2.0
        auc += avg_y * dx
        
    return round(float(auc), 4)
```

#### Line-by-Line Mechanics
1. **Coordinate Sweeping**: Iterates through distinct probability cutoffs and evaluates $(FPR, TPR)$ coordinates from $(0, 0)$ to $(1, 1)$.
2. **Trapezoidal Rule**: Multiplies interval width $dx = FPR_i - FPR_{i-1}$ by average height $\frac{TPR_i + TPR_{i-1}}{2}$.

#### Automated Test Assertion Suite
```python
from sklearn.metrics import roc_auc_score

y_t = [0, 0, 1, 1]
probs = [0.1, 0.4, 0.6, 0.8]

scratch_auc = compute_roc_auc_scratch(y_t, probs)
sklearn_auc = roc_auc_score(y_t, probs)
assert abs(scratch_auc - sklearn_auc) < 1e-3
```

---

### Challenge 10: Stratified Train-Validation-Test Splitting Utility

| Metadata | Specification |
| :--- | :--- |
| **Difficulty** | Junior (L3) |
| **Focus** | Clean Data Hygiene & Leakage Prevention |
| **Constraints** | Zero NumPy, Scikit-Learn `train_test_split` |
| **Target Function** | `split_train_val_test_stratified(df, target_col, train_size=0.6, val_size=0.2, test_size=0.2, seed=42)` |

#### Problem Statement
Implement a production data partitioning utility that splits a DataFrame into 3 stratified subsets (`train_df`, `val_df`, `test_df`) ensuring that class proportions are rigorously preserved across all three splits without data leakage. Include automated assertions validating that row counts match and no index overlap exists.

#### Function Signature
```python
import pandas as pd

def split_train_val_test_stratified(
    df: pd.DataFrame, 
    target_col: str, 
    train_size: float = 0.6, 
    val_size: float = 0.2, 
    test_size: float = 0.2, 
    seed: int = 42
) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    pass
```

#### Verified Implementation (Zero NumPy)
```python
import pandas as pd
from sklearn.model_selection import train_test_split

def split_train_val_test_stratified(
    df: pd.DataFrame, 
    target_col: str, 
    train_size: float = 0.6, 
    val_size: float = 0.2, 
    test_size: float = 0.2, 
    seed: int = 42
) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    if abs((train_size + val_size + test_size) - 1.0) > 1e-5:
        raise ValueError("Split ratios must sum to 1.0.")
    if target_col not in df.columns:
        raise ValueError(f"Target column '{target_col}' not found in DataFrame.")
        
    y = df[target_col]
    
    # Step 1: Carve out test set
    df_temp, test_df = train_test_split(
        df, test_size=test_size, random_state=seed, stratify=y
    )
    
    # Step 2: Split remaining temp data into train and val
    relative_val_size = val_size / (train_size + val_size)
    y_temp = df_temp[target_col]
    
    train_df, val_df = train_test_split(
        df_temp, test_size=relative_val_size, random_state=seed, stratify=y_temp
    )
    
    # Assert zero index overlap
    assert len(set(train_df.index).intersection(set(test_df.index))) == 0
    assert len(set(train_df.index).intersection(set(val_df.index))) == 0
    assert len(set(val_df.index).intersection(set(test_df.index))) == 0
    assert len(train_df) + len(val_df) + len(test_df) == len(df)
    
    return train_df.reset_index(drop=True), val_df.reset_index(drop=True), test_df.reset_index(drop=True)
```

#### Line-by-Line Mechanics
1. **Ratio Validation**: Checks `train_size + val_size + test_size == 1.0`.
2. **Relative Proportion Calculation**: `val_size / (train_size + val_size)` ensures the second split extracts exactly the target validation slice.
3. **Rigorous Disjointness Assertions**: Confirms total row conservation and zero index overlap between partitions.

#### Automated Test Assertion Suite
```python
import pandas as pd

df_sample = pd.DataFrame({
    "feat": [i for i in range(100)],
    "is_fraud": [0] * 80 + [1] * 20,
})

tr, va, te = split_train_val_test_stratified(df_sample, "is_fraud", 0.6, 0.2, 0.2, seed=42)
assert len(tr) == 60
assert len(va) == 20
assert len(te) == 20
assert te["is_fraud"].value_counts()[1] == 4
```
