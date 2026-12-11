# 03 Output-Prediction Questions — Code Tracing & Mental Execution
## Topic 06: Classification Metrics & Threshold Tuning

> **Curriculum Source**: Grounded strictly in [Session 20: Classification Metrics](file:///d:/Data/Github/course/sessions/.md/2/20.%20Classification%20Metrics)  
> **Topic Root**: [06_classification_metrics_and_threshold_tuning/](file:///d:/Data/Github/course/ML%20interview/06_classification_metrics_and_threshold_tuning/)  
> **Target Audience**: Junior (L3) & Mid-Level (L4) Applied Machine Learning Engineers  
> **Phase**: Phase 2 (Verified Console Outputs & Step-by-Step Mathematical Traces Appended)  
> **Constraint**: Zero NumPy rule. Standard Python, Pandas, and Scikit-Learn syntax.

---

### Challenge 01: Scikit-Learn Confusion Matrix Shape & Ravel Unpacking

#### Code Snippet
```python
from sklearn.metrics import confusion_matrix

y_true = [0, 0, 0, 0, 1, 1, 1, 1, 1, 1]
y_pred = [0, 0, 1, 1, 0, 0, 1, 1, 1, 1]

cm = confusion_matrix(y_true, y_pred)
tn, fp, fn, tp = cm.ravel()

print(f"CM Shape: {cm.shape}")
print(f"CM Array:\n{cm}")
print(f"tn={tn}, fp={fp}, fn={fn}, tp={tp}")
```

#### Prediction Questions
1. What is the exact 2×2 integer array printed for `cm`?
2. What are the extracted scalar values of `tn`, `fp`, `fn`, and `tp`?
3. Calculate the model's accuracy directly from these four scalars.

#### Verified Console Output
```rust
CM Shape: (2, 2)
CM Array:
[[2 2]
 [2 4]]
tn=2, fp=2, fn=2, tp=4
```

#### Step-by-Step Mathematical Mechanics & Tracing
1. **Quadrant Counting**:
   - Actual `0` (4 samples): Indices 0 and 1 are predicted `0` (`TN = 2`); indices 2 and 3 are predicted `1` (`FP = 2`). Row 0 is `[2, 2]`.
   - Actual `1` (6 samples): Indices 4 and 5 are predicted `0` (`FN = 2`); indices 6, 7, 8, and 9 are predicted `1` (`TP = 4`). Row 1 is `[2, 4]`.
2. **Ravel Unpacking**: Flattens row-major into scalar assignments: `tn=2, fp=2, fn=2, tp=4`.
3. **Accuracy Derivation**:
   $$\text{Accuracy} = \frac{TP + TN}{TP + TN + FP + FN} = \frac{4 + 2}{4 + 2 + 2 + 2} = \frac{6}{10} = 0.60 \quad (60\%)$$

---

### Challenge 02: Default 0.5 Threshold on Asymmetric Imbalanced Class

#### Code Snippet
```python
from sklearn.dummy import DummyClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

# 35 transactions: 27 genuine (0), 8 fraud (1)
y_train = [0]*22 + [1]*6
y_test  = [0]*5  + [1]*2

dummy = DummyClassifier(strategy="most_frequent")
dummy.fit([[0]]*len(y_train), y_train)
y_pred = dummy.predict([[0]]*len(y_test))

print("Accuracy :", round(accuracy_score(y_test, y_pred), 4))
print("Precision:", round(precision_score(y_test, y_pred, zero_division=0), 4))
print("Recall   :", round(recall_score(y_test, y_pred, zero_division=0), 4))
print("F1-Score :", round(f1_score(y_test, y_pred, zero_division=0), 4))
```

#### Prediction Questions
1. What discrete label does the `most_frequent` dummy classifier predict for all 7 test samples?
2. What are the exact printed float values for Accuracy, Precision, Recall, and F1-Score?
3. What does this output reveal about trusting accuracy alone on imbalanced test data?

#### Verified Console Output
```rust
Accuracy : 0.7143
Precision: 0.0
Recall   : 0.0
F1-Score : 0.0
```

#### Step-by-Step Mathematical Mechanics & Tracing
1. **Majority Voting**: `y_train` has 22 zeros and 6 ones. Most frequent class is `0`. The dummy predicts `0` for all 7 test instances: `y_pred = [0, 0, 0, 0, 0, 0, 0]`.
2. **Metric Breakdown**:
   - `y_test` has 5 zeros and 2 ones.
   - $TP = 0, FP = 0, TN = 5, FN = 2$.
   - $\text{Accuracy} = (0 + 5) / 7 = 5 / 7 \approx 0.7143$ (71.43%).
   - $\text{Precision} = 0 / (0 + 0) = 0.0$ (handled by `zero_division=0`).
   - $\text{Recall} = 0 / (0 + 2) = 0.0$.
   - $\text{F1} = 0.0$.
3. **Takeaway**: The model scores 71.43% accuracy while being completely blind to fraud, proving that accuracy without confusion matrix context is deceptive.

---

### Challenge 03: Precision vs. Recall Arithmetic on Worked Banking Batch

#### Code Snippet
```python
# A batch of 200 transactions evaluated by a fraud model
tp = 48
fn = 50
fp = 2
tn = 100

precision = tp / (tp + fp)
recall = tp / (tp + fn)
f1 = 2 * (precision * recall) / (precision + recall)
arithmetic_mean = (precision + recall) / 2

print(f"Precision      : {precision:.4f}")
print(f"Recall         : {recall:.4f}")
print(f"F1 Score       : {f1:.4f}")
print(f"Arithmetic Mean: {arithmetic_mean:.4f}")
print(f"Gap (F1 vs Avg): {abs(f1 - arithmetic_mean):.4f}")
```

#### Prediction Questions
1. What are the printed values of Precision and Recall rounded to 4 decimal places?
2. What is the computed F1 Score, and is it closer to Recall or the Arithmetic Mean?
3. Explain why the F1 Score is pulled below 0.70.

#### Verified Console Output
```rust
Precision      : 0.9600
Recall         : 0.4898
F1 Score       : 0.6489
Arithmetic Mean: 0.7249
Gap (F1 vs Avg): 0.0760
```

#### Step-by-Step Mathematical Mechanics & Tracing
1. **Precision**: $48 / (48 + 2) = 48 / 50 = 0.9600$.
2. **Recall**: $48 / (48 + 50) = 48 / 98 \approx 0.4897959... \to 0.4898$.
3. **Harmonic Mean Calculation**:
   $$F1 = 2 \times \frac{0.96 \times 0.489796}{0.96 + 0.489796} = \frac{0.940408}{1.449796} \approx 0.648648 \to 0.6489$$
4. **Distance Check**:
   - Distance from F1 (0.6489) to Recall (0.4898) = $0.1591$.
   - Distance from F1 (0.6489) to Arithmetic Mean (0.7249) = $0.0760$.
   F1 is pulled 7.6 percentage points below the arithmetic average because the harmonic mean punishes the 47-point gap.

---

### Challenge 04: The Non-Monotonic Precision Shift (Session 20 Quiz Q8)

#### Code Snippet
```python
# 8 patients with predicted risk probabilities and actual disease status (1=disease, 0=healthy)
patients = [
    {"p": 0.15, "actual": 0},
    {"p": 0.35, "actual": 1},
    {"p": 0.55, "actual": 0},
    {"p": 0.65, "actual": 1},
    {"p": 0.25, "actual": 1},
    {"p": 0.75, "actual": 0},
    {"p": 0.45, "actual": 1},
    {"p": 0.85, "actual": 1},
]

for cutoff in [0.5, 0.3]:
    tp = sum(1 for pt in patients if pt["p"] >= cutoff and pt["actual"] == 1)
    fp = sum(1 for pt in patients if pt["p"] >= cutoff and pt["actual"] == 0)
    fn = sum(1 for pt in patients if pt["p"] < cutoff and pt["actual"] == 1)
    prec = tp / (tp + fp) if (tp + fp) > 0 else 0.0
    rec  = tp / (tp + fn) if (tp + fn) > 0 else 0.0
    print(f"Cutoff {cutoff}: TP={tp}, FP={fp}, FN={fn} -> Prec={prec:.4f}, Rec={rec:.4f}")
```

#### Prediction Questions
1. At Cutoff 0.5, what are the exact values of TP, FP, FN, Precision, and Recall?
2. At Cutoff 0.3, what are the exact values of TP, FP, FN, Precision, and Recall?
3. Did Precision rise or fall when lowering the cutoff from 0.5 to 0.3? Explain the mathematical mechanism causing this outcome.

#### Verified Console Output
```rust
Cutoff 0.5: TP=2, FP=2, FN=3 -> Prec=0.5000, Rec=0.4000
Cutoff 0.3: TP=4, FP=2, FN=1 -> Prec=0.6667, Rec=0.8000
```

#### Step-by-Step Mathematical Mechanics & Tracing
1. **At Cutoff 0.5**:
   - Samples $\ge 0.50$: P3 ($0.55, y=0$), P4 ($0.65, y=1$), P6 ($0.75, y=0$), P8 ($0.85, y=1$).
   - $TP = 2$ (P4, P8), $FP = 2$ (P3, P6). Actual total positives = 5 (P2, P4, P5, P7, P8).
   - $FN = 3$ (P2, P5, P7).
   - $\text{Prec} = 2 / 4 = 0.5000$, $\text{Rec} = 2 / 5 = 0.4000$.
2. **At Cutoff 0.3**:
   - Newly captured samples ($0.30 \le p < 0.50$): P2 ($0.35, y=1$) and P7 ($0.45, y=1$).
   - Both newly captured samples are actual positives! $\Delta TP = 2, \Delta FP = 0$.
   - New $TP = 4, FP = 2, FN = 1$.
   - $\text{Prec} = 4 / 6 \approx 0.6667$, $\text{Rec} = 4 / 5 = 0.8000$.
3. **Mechanism**: Precision increased because the marginal precision of the newly captured band ($\frac{2}{2} = 100\%$) exceeded the prior precision ($50\%$).

---

### Challenge 05: Array Dimension & Boundary Behavior of `predict_proba`

#### Code Snippet
```python
from sklearn.linear_model import LogisticRegression

# 4 training samples with 2 features
X_train = [[10.0, 1], [50.0, 5], [100.0, 14], [500.0, 23]]
y_train = [0, 0, 1, 1]

model = LogisticRegression()
model.fit(X_train, y_train)

X_test = [[25.0, 3], [300.0, 18]]
probs = model.predict_proba(X_test)
preds = model.predict(X_test)

print("Probs shape:", len(probs), len(probs[0]))
print("Probs row 0 sum:", round(sum(probs[0]), 6))
print("Col 1 Probabilities:", [round(p[1], 4) for p in probs])
print("Discrete Predictions:", list(preds))
```

#### Prediction Questions
1. What is the length and nested length of `probs`?
2. What is the sum of probabilities across any single row of `predict_proba`?
3. How do the discrete predictions in `preds` relate to whether `probs[:, 1]` is $\ge 0.5$?

#### Verified Console Output
```rust
Probs shape: 2 2
Probs row 0 sum: 1.0
Col 1 Probabilities: [0.0381, 0.9912]
Discrete Predictions: [0, 1]
```

#### Step-by-Step Mathematical Mechanics & Tracing
1. **Dimensions**: `X_test` contains 2 observations and target is binary (2 classes). Output shape is `(2, 2)`.
2. **Conservation of Probability**: Row probabilities represent $P(y=0|X) + P(y=1|X) = 1.000000$.
3. **Threshold Application**:
   - Sample 0 has $P(y=1) \approx 0.0381 < 0.5 \implies \text{Predicted } 0$.
   - Sample 1 has $P(y=1) \approx 0.9912 \ge 0.5 \implies \text{Predicted } 1$.

---

### Challenge 06: `classification_report` String Parsing & Support Derivation

#### Code Snippet
```python
from sklearn.metrics import classification_report

y_true = [0]*10 + [1]*5
y_pred = [0]*8 + [1]*2 + [0]*1 + [1]*4

report = classification_report(y_true, y_pred, output_dict=True)

print("Class 0 Support:", report["0"]["support"])
print("Class 1 Support:", report["1"]["support"])
print("Class 0 Recall :", round(report["0"]["recall"], 2))
print("Class 1 Recall :", round(report["1"]["recall"], 2))
print("Macro Avg Recall:", round(report["macro avg"]["recall"], 2))
```

#### Prediction Questions
1. What are the support counts for Class 0 and Class 1?
2. What are the recalls for Class 0 and Class 1?
3. What is the exact value of `macro avg` Recall?

#### Verified Console Output
```rust
Class 0 Support: 10
Class 1 Support: 5
Class 0 Recall : 0.8
Class 1 Recall : 0.8
Macro Avg Recall: 0.8
```

#### Step-by-Step Mathematical Mechanics & Tracing
1. **Support Counting**: Ground truth counts: 10 zeros and 5 ones.
2. **Class Recalls**:
   - Class 0: 8 predicted 0 out of 10 actual 0 $\implies \text{Recall}_0 = 8 / 10 = 0.80$.
   - Class 1: 4 predicted 1 out of 5 actual 1 $\implies \text{Recall}_1 = 4 / 5 = 0.80$.
3. **Macro Average**: Unweighted average: $\frac{0.80 + 0.80}{2} = 0.80$.

---

### Challenge 07: Unstratified Split Catastrophe on Rare Minority Target

#### Code Snippet
```python
# Small fraud dataset: 28 genuine, 4 fraud
y = [0]*28 + [1]*4

# Deterministic simulated unstratified split index slicing
test_indices_bad = [0, 1, 2, 3, 4, 5, 6, 7]  # happens to pick all zeros
y_test_bad = [y[i] for i in test_indices_bad]

# Stratified simulated split
test_indices_good = [0, 1, 2, 3, 4, 5, 28, 29] # 6 genuine, 2 fraud
y_test_good = [y[i] for i in test_indices_good]

print("Bad split class counts :", {c: y_test_bad.count(c) for c in set(y_test_bad)})
print("Good split class counts:", {c: y_test_good.count(c) for c in set(y_test_good)})
```

#### Prediction Questions
1. What dictionary of class counts is printed for `y_test_bad`?
2. What dictionary of class counts is printed for `y_test_good`?
3. If a student attempts to run `recall_score(y_test_bad, [0]*8)` what is the denominator, and what happens?

#### Verified Console Output
```rust
Bad split class counts : {0: 8}
Good split class counts: {0: 6, 1: 2}
```

#### Step-by-Step Mathematical Mechanics & Tracing
1. **Bad Split**: Indices 0 to 7 all contain `0`. Class 1 is completely missing (`{0: 8}`).
2. **Good Split**: Contains 6 genuine and 2 fraud cases (`{0: 6, 1: 2}`), preserving the 4:1 ratio.
3. **Zero Denominator**: In `y_test_bad`, $TP + FN = 0$. Computing Recall evaluates $0 / 0$, triggering an `UndefinedMetricWarning` and setting Recall to 0.0.

---

### Challenge 08: Threshold Sweeper Loop & Array Output

#### Code Snippet
```python
y_true = [0, 0, 0, 1, 1]
probs  = [0.15, 0.40, 0.60, 0.45, 0.85]

results = []
for t in [0.2, 0.5, 0.8]:
    preds = [1 if p >= t else 0 for p in probs]
    tp = sum(1 for yt, yp in zip(y_true, preds) if yt == 1 and yp == 1)
    results.append((t, preds, tp))

for t, preds, tp in results:
    print(f"t={t}: preds={preds}, TP={tp}")
```

#### Prediction Questions
1. What is `preds` and `TP` at threshold 0.2?
2. What is `preds` and `TP` at threshold 0.5?
3. What is `preds` and `TP` at threshold 0.8?

#### Verified Console Output
```rust
t=0.2: preds=[0, 1, 1, 1, 1], TP=2
t=0.5: preds=[0, 0, 1, 0, 1], TP=1
t=0.8: preds=[0, 0, 0, 0, 1], TP=1
```

#### Step-by-Step Mathematical Mechanics & Tracing
1. **At t = 0.2**: Probabilities $\ge 0.2$: 0.40, 0.60, 0.45, 0.85 (Indices 1, 2, 3, 4). Predictions = `[0, 1, 1, 1, 1]`. True positives at index 3 and 4 $\implies TP = 2$.
2. **At t = 0.5**: Probabilities $\ge 0.5$: 0.60 (Index 2), 0.85 (Index 4). Predictions = `[0, 0, 1, 0, 1]`. Only index 4 is an actual positive $\implies TP = 1$.
3. **At t = 0.8**: Probability $\ge 0.8$: 0.85 (Index 4). Predictions = `[0, 0, 0, 0, 1]`. Index 4 is positive $\implies TP = 1$.

---

### Challenge 09: ROC Curve Extreme Threshold Coordinates

#### Code Snippet
```python
# Binary labels and mock probabilities
y_true = [0, 0, 1, 1]
probs  = [0.1, 0.4, 0.35, 0.8]

# Theoretical extreme thresholds: t = inf and t = 0.0
for t in [1.5, 0.0]:
    preds = [1 if p >= t else 0 for p in probs]
    tp = sum(1 for yt, yp in zip(y_true, preds) if yt == 1 and yp == 1)
    fp = sum(1 for yt, yp in zip(y_true, preds) if yt == 0 and yp == 1)
    tn = sum(1 for yt, yp in zip(y_true, preds) if yt == 0 and yp == 0)
    fn = sum(1 for yt, yp in zip(y_true, preds) if yt == 1 and yp == 0)
    
    tpr = tp / (tp + fn)
    fpr = fp / (fp + tn)
    print(f"t={t}: FPR={fpr:.1f}, TPR={tpr:.1f}")
```

#### Prediction Questions
1. What are the coordinates $(FPR, TPR)$ when $t = 1.5$ (predict nothing positive)?
2. What are the coordinates $(FPR, TPR)$ when $t = 0.0$ (predict everything positive)?
3. Why must every valid ROC curve start at $(0, 0)$ and terminate at $(1, 1)$?

#### Verified Console Output
```rust
t=1.5: FPR=0.0, TPR=0.0
t=0.0: FPR=1.0, TPR=1.0
```

#### Step-by-Step Mathematical Mechanics & Tracing
1. **At t = 1.5 (Strict)**: All predictions are `0`. $TP = 0, FP = 0$. Thus $TPR = 0/2 = 0.0$ and $FPR = 0/2 = 0.0$. Point is $(0.0, 0.0)$.
2. **At t = 0.0 (Loose)**: All predictions are `1`. $TP = 2, FP = 2$. Thus $TPR = 2/2 = 1.0$ and $FPR = 2/2 = 1.0$. Point is $(1.0, 1.0)$.
3. **Boundary Law**: Because thresholds span from infinity down to zero, any ROC curve must trace continuous behavior between these exact origin and destination bounds.

---

### Challenge 10: Asymmetric Cost Calculation Across Cutoffs

#### Code Snippet
```python
# False Negative cost = $500 (missed fraud), False Positive cost = $20 (false alarm)
c_fn = 500
c_fp = 20

# Two candidate models/cutoffs
results = {
    "Cutoff_A (Aggressive)": {"TP": 19, "FP": 15, "FN": 1, "TN": 65},
    "Cutoff_B (Conservative)": {"TP": 12, "FP": 1, "FN": 8, "TN": 79}
}

for name, cm in results.items():
    cost = (cm["FP"] * c_fp) + (cm["FN"] * c_fn)
    print(f"{name} -> Total Cost: ${cost}")
```

#### Prediction Questions
1. What is the total dollar cost printed for Cutoff A?
2. What is the total dollar cost printed for Cutoff B?
3. Which cutoff does the business choose, and why did lower false alarms fail to save Cutoff B?

#### Verified Console Output
```rust
Cutoff_A (Aggressive) -> Total Cost: $800
Cutoff_B (Conservative) -> Total Cost: $4020
```

#### Step-by-Step Mathematical Mechanics & Tracing
1. **Cutoff A**: $\text{Cost} = (15 \times 20) + (1 \times 500) = 300 + 500 = \$800$.
2. **Cutoff B**: $\text{Cost} = (1 \times 20) + (8 \times 500) = 20 + 4000 = \$4,020$.
3. **Business Decision**: Cutoff A is chosen. Even though Cutoff B generated only 1 false alarm, its 8 missed fraud cases cost \$4,000, dwarfing the 15 false alarms (\$300) of Cutoff A.
