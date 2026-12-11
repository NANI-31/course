# Level 1: Basic Conceptual Questions (01–10)
## Topic 06: Classification Metrics & Threshold Tuning

> **Curriculum Source**: Grounded strictly in [Session 20: Classification Metrics](file:///d:/Data/Github/course/sessions/.md/2/20.%20Classification%20Metrics)  
> **Parent Directory**: [01_core_interview_questions/](file:///d:/Data/Github/course/ML%20interview/06_classification_metrics_and_threshold_tuning/01_core_interview_questions/README.md)  
> **Target Audience**: Junior (L3) & Mid-Level (L4) Applied Machine Learning Engineers  
> **Phase**: Phase 2 (Verified Comprehensive Answer Keys)

---

### Question 01: What is Accuracy in classification, and why can it be dangerously misleading on imbalanced datasets?
- **Core Question**: Define accuracy mathematically using confusion matrix terms, and explain the "Accuracy Paradox" using an imbalanced dataset example (e.g., 99% legitimate vs. 1% fraudulent transactions).
- **Follow-up 01.1**: If a dummy model predicts the majority class (`0`) for 100% of samples, what accuracy score does it achieve on a dataset with 77% genuine and 23% fraud cases, and what is its operational business value?
- **Follow-up 01.2**: Why does high accuracy fail to alert stakeholders that a model is completely failing to detect the minority class?

#### Direct Answer (Elevator Pitch)
Accuracy is the proportion of total predictions that a model gets right: `Accuracy = (TP + TN) / (TP + TN + FP + FN)`. On imbalanced datasets, accuracy is dangerously misleading because a naive model that predicts the majority class 100% of the time achieves a high accuracy score without learning any predictive patterns or detecting a single minority event.

#### Technical Intuition & Mechanics
The fundamental flaw of accuracy lies in its numerator: `TP + TN`. It weights True Positives and True Negatives identically. When the negative class accounts for 99% of transactions and the positive class (fraud) accounts for 1%, a model that blindly predicts "genuine" for every sample achieves 99% accuracy. This phenomenon is known as the **Accuracy Paradox**. The model is practically worthless because the business built the model specifically to catch the rare, high-stakes positive class.

#### Follow-Up Probes & Solutions
- **Follow-up 01.1 Solution**: In a dataset with 27 genuine (`0`) and 8 fraud (`1`) transactions (as in Session 20's `transactions.csv`), a dummy model that always predicts `0` scores `27 / 35 ≈ 77.14%` accuracy. Its operational business value is zero because every fraudulent transaction succeeds undetected, resulting in 100% financial loss from fraud.
- **Follow-up 01.2 Solution**: High accuracy creates a false sense of security for non-technical stakeholders because an executive sees a "77%" or "99%" score and assumes the system is succeeding. Accuracy completely conceals that Recall for the positive class is exactly 0.0, hiding that all minority cases are missed.

#### Trade-offs & Production Considerations
- **When Accuracy is Acceptable**: Only when classes are roughly balanced (e.g., 50:50 or 55:45) and the business costs of False Positives and False Negatives are symmetrical.
- **Production Standard**: For skewed classes, replace overall accuracy with class-specific Precision, Recall, and the F1 Score, evaluated alongside a `DummyClassifier(strategy='most_frequent')` sanity benchmark.

#### Scikit-Learn Implementation (Zero NumPy)
```python
import pandas as pd
from sklearn.dummy import DummyClassifier
from sklearn.metrics import accuracy_score, recall_score

# 35 transactions: 27 genuine (0), 8 fraud (1)
y_true = [0] * 27 + [1] * 8
X_dummy = [[0]] * 35

dummy = DummyClassifier(strategy="most_frequent")
dummy.fit(X_dummy, y_true)
y_pred = dummy.predict(X_dummy)

print("Dummy Accuracy :", round(accuracy_score(y_true, y_pred), 4))  # 0.7714
print("Fraud Recall   :", round(recall_score(y_true, y_pred, zero_division=0), 4))  # 0.0000
```

#### Interviewer Trap & Red Flags
- **Red Flag**: Quoting accuracy on an imbalanced dataset without reporting class prevalence or confusion matrix breakdowns.
- **Red Flag**: Believing that high accuracy implies the model is learning useful decision boundaries.

---

### Question 02: What is the medical origin of the terms "Positive" and "Negative" in classification, and how does this convention map to business problems?
- **Core Question**: Explain why "positive" in machine learning does not mean "good news" or a favorable outcome, using medical diagnostics as the foundation.
- **Follow-up 02.1**: Map the positive/negative convention across four distinct domains: fraud detection, email spam filtering, cancer screening, and customer churn.
- **Follow-up 02.2**: What happens to downstream metric calculations (Precision, Recall, F1) if a developer accidentally flips the class encoding, setting genuine transactions as `1` and fraud as `0`?

#### Direct Answer (Elevator Pitch)
In classification, "Positive" and "Negative" originate from clinical pathology: a positive test indicates the condition or disease under investigation is present, while negative means it is absent. "Positive" does not mean a desirable outcome; it designates the rare, abnormal, or action-triggering event of interest.

#### Technical Intuition & Mechanics
Every classification metric (Precision, Recall, F1) is calculated with respect to the designated "positive" class (`1`). By standard convention:
- **Positive (`1`)**: The rare, risky, abnormal event requiring intervention (disease, fraud, spam, default, defect, churn).
- **Negative (`0`)**: The normal, default, safe background condition (healthy, genuine transaction, inbox mail, performing loan, retained user).

#### Follow-Up Probes & Solutions
- **Follow-up 02.1 Solution**:
  1. *Fraud Detection*: Positive = Fraudulent transaction; Negative = Genuine transaction.
  2. *Email Spam*: Positive = Spam/phishing email; Negative = Legitimate inbox email.
  3. *Cancer Screening*: Positive = Malignant tumor present; Negative = Healthy/benign tissue.
  4. *Customer Churn*: Positive = Customer will cancel; Negative = Customer will renew.
- **Follow-up 02.2 Solution**: If classes are inverted (`1` = genuine, `0` = fraud), Precision, Recall, and F1 will evaluate the genuine class. On a 95% genuine dataset, the model will effortlessly report ~98% Precision and ~99% Recall for genuine transactions, completely concealing that fraud detection is broken.

#### Trade-offs & Production Considerations
- **Label Encoding Consistency**: Always inspect `df[target].value_counts()` and explicitly document the positive class in model metadata.
- **Scikit-Learn Parameter**: If working with string labels (`['genuine', 'fraud']`), always pass `pos_label='fraud'` to metric functions.

#### Scikit-Learn Implementation (Zero NumPy)
```python
from sklearn.metrics import classification_report

y_true = ["genuine"] * 27 + ["fraud"] * 8
y_pred = ["genuine"] * 35  # Naive baseline

# Explicit pos_label avoids ambiguity
print(classification_report(y_true, y_pred, labels=["fraud", "genuine"], zero_division=0))
```

#### Interviewer Trap & Red Flags
- **Red Flag**: Assuming "positive" means a happy customer or good performance.
- **Red Flag**: Reversing target labels to make accuracy or F1 appear deceptively high.

---

### Question 03: What is a Confusion Matrix, and what are its four fundamental quadrants?
- **Core Question**: Draw and explain the 2×2 grid of a binary confusion matrix. Define True Positive (TP), False Positive (FP), True Negative (TN), and False Negative (FN).
- **Follow-up 03.1**: What is the difference between reading the confusion matrix along the columns (predictions) versus along the rows (actual ground truth)?
- **Follow-up 03.2**: In statistical hypothesis testing, how do False Positives and False Negatives correspond to Type I and Type II errors?

#### Direct Answer (Elevator Pitch)
A confusion matrix is a 2×2 cross-tabulation table comparing ground-truth reality against model predictions. Its four quadrants are True Positive (TP, correct alert), False Positive (FP, false alarm), True Negative (TN, correct pass), and False Negative (FN, dangerous miss).

#### Technical Intuition & Mechanics
A binary confusion matrix organizes evaluation into four exhaustive categories:

| | Predicted Positive (`1`) | Predicted Negative (`0`) | Total Reality |
|---|:---:|:---:|---|
| **Actual Positive (`1`)** | **True Positive (TP)** | **False Negative (FN)** | `Actual Positives = TP + FN` |
| **Actual Negative (`0`)** | **False Positive (FP)** | **True Negative (TN)** | `Actual Negatives = TN + FP` |
| **Total Predictions** | `Predicted Positives = TP + FP` | `Predicted Negatives = TN + FN` | `Total Samples = N` |

- **True Positive (TP)**: Actual `1`, Predicted `1` (Correct catch).
- **False Positive (FP)**: Actual `0`, Predicted `1` (False alarm; Type I error).
- **True Negative (TN)**: Actual `0`, Predicted `0` (Correct pass).
- **False Negative (FN)**: Actual `1`, Predicted `0` (Missed event; Type II error).

#### Follow-Up Probes & Solutions
- **Follow-up 03.1 Solution**:
  - *Reading along columns (Predictions)*: Answers "Of everything we labeled positive, how clean is the list?" (`TP / (TP + FP)` = Precision).
  - *Reading along rows (Actuals)*: Answers "Of all actual positive cases in the real world, how many did we find?" (`TP / (TP + FN)` = Recall).
- **Follow-up 03.2 Solution**:
  - *False Positive = Type I Error*: Rejecting a true null hypothesis (flagging an innocent person as fraudulent).
  - *False Negative = Type II Error*: Failing to reject a false null hypothesis (clearing an actual fraudster).

#### Trade-offs & Production Considerations
- **Visual Presentation**: Always accompany raw metric scores with a plotted confusion matrix (`ConfusionMatrixDisplay`) so cross-functional stakeholders see the raw counts of missed cases and false alarms.

#### Scikit-Learn Implementation (Zero NumPy)
```python
from sklearn.metrics import confusion_matrix

y_true = [0, 0, 0, 1, 1, 1]
y_pred = [0, 0, 1, 0, 1, 1]

cm = confusion_matrix(y_true, y_pred)
tn, fp, fn, tp = cm.ravel()
print(f"TN: {tn}, FP: {fp}, FN: {fn}, TP: {tp}")
```

#### Interviewer Trap & Red Flags
- **Red Flag**: Mixing up False Positives and False Negatives during whiteboarding.
- **Red Flag**: Forgetting whether rows or columns represent ground truth in Scikit-Learn's output.

---

### Question 04: Why are True Negatives often considered to have "zero or negligible marginal business utility" in imbalanced classification?
- **Core Question**: In problems like fraud detection, cancer screening, or spam detection, why does correctly identifying a negative sample (a non-event) carry minimal business value compared to correctly catching a positive sample?
- **Follow-up 04.1**: How does the presence of True Negatives (TN) in the numerator of the Accuracy formula directly cause accuracy to distort model performance evaluation?
- **Follow-up 04.2**: Name two evaluation metrics that deliberately exclude True Negatives from their formulas, and explain why this exclusion makes them robust to class imbalance.

#### Direct Answer (Elevator Pitch)
True Negatives represent the normal, baseline state of the world (a healthy patient remaining healthy, a legitimate transaction processing smoothly). Correctly identifying a non-event carries zero marginal business value, whereas missing an actual positive event (FN) or sounding a false alarm (FP) carries direct operational and financial consequences.

#### Technical Intuition & Mechanics
In transactional systems, 99.9% of events are non-events. The bank does not earn a bonus when a routine coffee purchase is approved—that is the default operational baseline. However, catching a \$10,000 fraudulent wire transfer (TP) saves capital, while missing it (FN) incurs direct loss. When metrics include TN, the sheer volume of ordinary non-events overwhelms the calculation, diluting critical signals about the rare events the system exists to capture.

#### Follow-Up Probes & Solutions
- **Follow-up 04.1 Solution**: In `Accuracy = (TP + TN) / Total`, when `TN` is 990 out of 1,000 cases, the numerator is dominated by 990 regardless of whether `TP` is 10 or 0. This masks a 100% failure to detect the positive class.
- **Follow-up 04.2 Solution**: Precision (`TP / (TP + FP)`) and Recall (`TP / (TP + FN)`) both exclude `TN` completely. Because their denominators depend only on positive predictions and actual positives, they remain sensitive to model behavior on the rare class regardless of how many millions of True Negatives exist.

#### Trade-offs & Production Considerations
- **When True Negatives Matter**: Only in high-throughput infrastructure where processing negative cases consumes physical capacity (e.g., automated document triage reducing manual human processing volume).

#### Scikit-Learn Implementation (Zero NumPy)
```python
from sklearn.metrics import precision_score, recall_score

# 1,000 samples: 990 genuine, 10 fraud. Model catches 5, misses 5, triggers 10 false alarms
y_true = [0] * 990 + [1] * 10
y_pred = [0] * 980 + [1] * 10 + [0] * 5 + [1] * 5

# Precision and Recall ignore the 980 True Negatives completely
print("Precision (Purity):", round(precision_score(y_true, y_pred), 4))  # 5 / 15 = 0.3333
print("Recall (Coverage):", round(recall_score(y_true, y_pred), 4))  # 5 / 10 = 0.5000
```

#### Interviewer Trap & Red Flags
- **Red Flag**: Believing that higher True Negative counts make a fraud model more effective.
- **Red Flag**: Using accuracy as the primary KPI on datasets with less than 10% positive prevalence.

---

### Question 05: How is Scikit-Learn's `confusion_matrix` organized, and how do you unpack its four quadrants into variables?
- **Core Question**: When you execute `cm = confusion_matrix(y_true, y_pred)`, what do the rows and columns represent by default, and what numerical order does scikit-learn use?
- **Follow-up 05.1**: How does `cm.ravel()` unpack the four quadrants, and what exact variable order does it yield?
- **Follow-up 05.2**: If `y_true = [0, 0, 1, 1]` and `y_pred = [0, 1, 0, 1]`, write out the resulting 2×2 array and identify which cell contains which quadrant.

#### Direct Answer (Elevator Pitch)
Scikit-Learn's `confusion_matrix(y_true, y_pred)` organizes actual labels along rows and predicted labels along columns, ordered numerically in ascending order (`0` then `1`). Calling `tn, fp, fn, tp = cm.ravel()` unpacks the flattened 2×2 matrix in row-major order: `cm[0,0] = TN`, `cm[0,1] = FP`, `cm[1,0] = FN`, and `cm[1,1] = TP`.

#### Technical Intuition & Mechanics
Scikit-Learn indexes classes by sorted label values:
```rust
confusion_matrix layout:
                 Predicted 0    Predicted 1
Actual 0 (neg)   cm[0, 0] = TN  cm[0, 1] = FP
Actual 1 (pos)   cm[1, 0] = FN  cm[1, 1] = TP
```
A common source of bugs in junior engineering code is assuming `cm[0, 0]` is True Positive (as often depicted in medical textbooks). In Scikit-Learn, index 0 is class 0 (Negative), so `cm[0, 0]` is True Negative.

#### Follow-Up Probes & Solutions
- **Follow-up 05.1 Solution**: Calling `cm.ravel()` flattens the 2D array across rows: `[cm[0,0], cm[0,1], cm[1,0], cm[1,1]]`, which corresponds exactly to `tn, fp, fn, tp`.
- **Follow-up 05.2 Solution**:
  - Sample 1: Actual 0, Pred 0 → TN (1)
  - Sample 2: Actual 0, Pred 1 → FP (1)
  - Sample 3: Actual 1, Pred 0 → FN (1)
  - Sample 4: Actual 1, Pred 1 → TP (1)
  Resulting array:
  `[[1, 1],`
  ` [1, 1]]`
  Where `TN = 1, FP = 1, FN = 1, TP = 1`.

#### Trade-offs & Production Considerations
- **Multi-class Layout**: For $K > 2$ classes, `cm[i, j]` represents actual class $i$ predicted as class $j$. Diagonal elements `cm[i, i]` are correct predictions.

#### Scikit-Learn Implementation (Zero NumPy)
```python
from sklearn.metrics import confusion_matrix

y_true = [0, 0, 1, 1]
y_pred = [0, 1, 0, 1]

cm = confusion_matrix(y_true, y_pred)
tn, fp, fn, tp = cm.ravel()

print(f"Array:\n{cm}")
print(f"Unpacked -> TN={tn}, FP={fp}, FN={fn}, TP={tp}")
```

#### Interviewer Trap & Red Flags
- **Red Flag**: Manually assigning `tp = cm[0, 0]`, causing precision and recall to be completely inverted.
- **Red Flag**: Passing `confusion_matrix(y_pred, y_true)` with inverted arguments.

---

### Question 06: What is a True Positive (TP), and how does it differ fundamentally from a True Negative (TN)?
- **Core Question**: Define True Positive and True Negative with respect to both model prediction and ground truth, providing an intuitive real-world example of each.
- **Follow-up 06.1**: In loan default prediction (`1` = default, `0` = safe borrower), what constitutes a True Positive, and what action does the lender take?
- **Follow-up 06.2**: In email filtering (`1` = spam, `0` = inbox), what is a True Negative, and what is the consequence of this outcome?

#### Direct Answer (Elevator Pitch)
A True Positive (TP) occurs when the model predicts the positive class (`1`) and the ground truth is indeed positive (`1`)—a successful catch. A True Negative (TN) occurs when the model predicts negative (`0`) and the ground truth is indeed negative (`0`)—a correct pass of a normal case.

#### Technical Intuition & Mechanics
Both TP and TN represent correct model decisions, but they operate on opposite sides of the decision boundary:
- **TP (Hit)**: Confirms presence of the condition. Triggers an active operational protocol (blocking a card, scheduling a clinical biopsy, quarantining an email).
- **TN (Correct Rejection)**: Confirms absence of the condition. Allows routine processing to proceed uninterrupted without manual intervention.

#### Follow-Up Probes & Solutions
- **Follow-up 06.1 Solution**: In loan underwriting, a True Positive occurs when an applicant who would have defaulted is correctly predicted as a default risk (`1`). The lender denies the loan application or requires collateral, preventing capital loss.
- **Follow-up 06.2 Solution**: In email filtering, a True Negative occurs when an important work email from a client (`0`) is predicted as legitimate (`0`). The email lands directly in the primary inbox, ensuring uninterrupted business operations.

#### Trade-offs & Production Considerations
- **Monitoring Drift**: A sudden drop in TP count often signals upstream feature pipeline corruption (e.g., missing values encoded as zeros, shifting distributions).

#### Scikit-Learn Implementation (Zero NumPy)
```python
# Simulated loan evaluation
actual_defaults = [1, 0, 1, 0]
predicted_defaults = [1, 0, 0, 0]

tp = sum(1 for a, p in zip(actual_defaults, predicted_defaults) if a == 1 and p == 1)
tn = sum(1 for a, p in zip(actual_defaults, predicted_defaults) if a == 0 and p == 0)

print(f"True Positives: {tp}, True Negatives: {tn}")
```

#### Interviewer Trap & Red Flags
- **Red Flag**: Failing to articulate the operational action triggered by a True Positive.
- **Red Flag**: Confusing True Positive rate (Recall) with Precision.

---

### Question 07: What is a False Positive (FP), and what is its operational consequence across different business applications?
- **Core Question**: Define a False Positive (false alarm), and describe the direct business and user-experience costs of an FP in an email spam filter.
- **Follow-up 07.1**: Describe the cost of a False Positive in automated credit card fraud detection where a bank automatically freezes a customer's card.
- **Follow-up 07.2**: Describe the cost of a False Positive in a preliminary medical screening test where a healthy patient is flagged for further diagnostic biopsy.

#### Direct Answer (Elevator Pitch)
A False Positive (Type I error) occurs when the model predicts the positive class (`1`), but the actual ground truth is negative (`0`). It represents a false alarm where an innocent, safe, or normal sample is erroneously subjected to an intervention.

#### Technical Intuition & Mechanics
False Positives pollute the positive prediction queue. If an algorithm generates 1,000 positive alerts but only 50 are true cases, the remaining 950 are False Positives. The operational cost of an FP depends directly on the friction of the intervention:
`Cost of FP = User Friction + Operational Review Overhead + Trust Decay`.

#### Follow-Up Probes & Solutions
- **Follow-up 07.1 Solution**: In automated fraud detection, an FP occurs when a legitimate customer's grocery purchase is flagged as fraud and their card is blocked. Consequence: severe customer embarrassment at checkout, support hotline call costs (\$5–\$15/call), and customer churn to a competitor bank.
- **Follow-up 07.2 Solution**: In medical screening, an FP occurs when a benign mammogram is flagged as suspicious. Consequence: severe patient psychological anxiety, unnecessary invasive needle biopsies (\$800–\$2,000), and surgical complications.

#### Trade-offs & Production Considerations
- **Mitigating FP Costs**: Implement tiered workflows. Rather than hard-blocking, send a low-friction two-factor authentication challenge (SMS push) for borderline probabilities.

#### Scikit-Learn Implementation (Zero NumPy)
```python
# Tracking False Alarm rate among negative samples: FPR = FP / (FP + TN)
y_true = [0, 0, 0, 0, 0, 1]
y_pred = [1, 0, 0, 0, 0, 1]

fp = sum(1 for a, p in zip(y_true, y_pred) if a == 0 and p == 1)
tn = sum(1 for a, p in zip(y_true, y_pred) if a == 0 and p == 0)

fpr = fp / (fp + tn)
print(f"False Alarm Rate (FPR): {fpr:.2%}")
```

#### Interviewer Trap & Red Flags
- **Red Flag**: Claiming that False Positives have no real cost because "at least we didn't miss the fraud."
- **Red Flag**: Ignoring downstream operational queue limits when setting decision thresholds.

---

### Question 08: What is a False Negative (FN), and why is it frequently the most hazardous error type in applied ML?
- **Core Question**: Define a False Negative (miss), and explain why False Negatives in medical diagnosis or fraud prevention carry catastrophic costs compared to False Positives.
- **Follow-up 08.1**: In credit card transaction monitoring, what is the direct financial consequence of an FN on a \$10,000 fraudulent wire transfer?
- **Follow-up 08.2**: If a cancer screening model predicts negative for an at-risk patient, what happens to the patient's diagnostic and treatment timeline?

#### Direct Answer (Elevator Pitch)
A False Negative (Type II error) occurs when the model predicts negative (`0`), but the ground truth was positive (`1`). It is a silent miss where a dangerous, rare, or abnormal condition slips past automated defenses undetected.

#### Technical Intuition & Mechanics
False Negatives represent undetected liabilities. In asymmetrical risk domains, the cost ratio between an FN and an FP can exceed 100:1. Because the model predicted "safe", no human reviews the transaction, no alert fires, and no follow-up test occurs. The damage compounds silently until discovered through external failure (e.g., customer reporting stolen funds, clinical tumor metastasizing).

#### Follow-Up Probes & Solutions
- **Follow-up 08.1 Solution**: On a \$10,000 fraudulent wire transfer, an FN results in the money leaving the institution. The bank incurs a direct \$10,000 unrecoverable loss, chargeback fees, and potential anti-money laundering regulatory fines.
- **Follow-up 08.2 Solution**: If a cancer screening model predicts negative for a patient with an early-stage malignancy, the patient is discharged with false reassurance. Treatment is delayed by 6–12 months until symptoms progress to Stage III or IV, drastically reducing 5-year survival rates.

#### Trade-offs & Production Considerations
- **Minimizing False Negatives**: Lower the probability cutoff ($t < 0.5$) to prioritize Recall. Accept higher false alarm rates to ensure the safety net catches critical events.

#### Scikit-Learn Implementation (Zero NumPy)
```python
from sklearn.metrics import recall_score

# Severe FN scenario: Model missed 7 out of 8 fraud cases
y_true = [1] * 8 + [0] * 27
y_pred = [1] * 1 + [0] * 7 + [0] * 27

rec = recall_score(y_true, y_pred)
print(f"Recall (Catch Rate): {rec:.2%}")  # 12.50%
```

#### Interviewer Trap & Red Flags
- **Red Flag**: Believing that high precision compensates for a 20% recall in life-critical systems.
- **Red Flag**: Failing to quantify the monetary or clinical cost of a False Negative.

---

### Question 09: How do you derive overall Accuracy directly from the four counts of a Confusion Matrix?
- **Core Question**: State the algebraic formula for Accuracy in terms of TP, TN, FP, and FN, and calculate the accuracy for a test set where `TP = 40, FP = 10, TN = 30, FN = 20`.
- **Follow-up 09.1**: In this batch of 100 samples, what percentage of the total correct predictions came from True Negatives versus True Positives?
- **Follow-up 09.2**: If all 20 False Negatives had been correctly converted to True Positives, how would accuracy change, and what would that tell you about model sensitivity?

#### Direct Answer (Elevator Pitch)
Accuracy is derived as the sum of correct predictions divided by total predictions:
`Accuracy = (TP + TN) / (TP + TN + FP + FN)`. For `TP = 40, FP = 10, TN = 30, FN = 20`, total samples = 100, and `Accuracy = (40 + 30) / 100 = 70 / 100 = 0.70` (70%).

#### Technical Intuition & Mechanics
Accuracy computes the proportion of the entire matrix diagonal relative to the sum of all cells:
$$\text{Accuracy} = \frac{\text{Correct}}{\text{Total}} = \frac{40 + 30}{40 + 30 + 10 + 20} = \frac{70}{100} = 0.70$$
While the model achieved 70% accuracy, analyzing the quadrants reveals that actual positives equal $TP + FN = 40 + 20 = 60$. The model caught only 40 out of 60 actual positives (`Recall = 40 / 60 ≈ 66.7%`), and generated 10 false alarms (`Precision = 40 / (40 + 10) = 80.0%`).

#### Follow-Up Probes & Solutions
- **Follow-up 09.1 Solution**: Total correct predictions = $40 + 30 = 70$.
  - Contribution from True Positives: $40 / 70 \approx 57.14\%$.
  - Contribution from True Negatives: $30 / 70 \approx 42.86\%$.
- **Follow-up 09.2 Solution**: If all 20 False Negatives become True Positives, $TP = 60, FN = 0$. New Accuracy = $(60 + 30) / 100 = 90\%$. Recall jumps to $60 / 60 = 100\%$, demonstrating that resolving False Negatives drives both sensitivity and accuracy upward.

#### Trade-offs & Production Considerations
- **Diagnostic Drill-down**: Never present an accuracy figure in an engineering review without breaking down the constituent diagonal components ($TP$ vs $TN$).

#### Scikit-Learn Implementation (Zero NumPy)
```python
# Session 20 Quiz Question 1
tp, fp, tn, fn = 40, 10, 30, 20
total = tp + fp + tn + fn

accuracy = (tp + tn) / total
precision = tp / (tp + fp)
recall = tp / (tp + fn)

print(f"Accuracy : {accuracy:.2f}")
print(f"Precision: {precision:.2f}")
print(f"Recall   : {recall:.2f}")
```

#### Interviewer Trap & Red Flags
- **Red Flag**: Dividing by only `TP + TN` when computing accuracy.
- **Red Flag**: Assuming 70% accuracy means the model is catching 70% of positive cases.

---

### Question 10: What prerequisite condition must be met in the test split for a Confusion Matrix to be valid and computable?
- **Core Question**: What error or warning occurs if a random data split results in a test set that contains only genuine transactions (`0`) and zero fraud cases (`1`)?
- **Follow-up 10.1**: Why is it mathematically impossible to calculate Recall or False Positive Rate if one of the ground truth classes is completely absent from the test set?
- **Follow-up 10.2**: What data splitting parameter in Scikit-Learn guarantees that both classes are proportionally represented in the test set?

#### Direct Answer (Elevator Pitch)
For a binary confusion matrix to be structurally valid, **both classes must be present in the ground-truth test partition**. If a test split contains zero positive instances, the confusion matrix collapses to a 1×2 array, and metrics like Recall encounter division by zero (`0 / 0`).

#### Technical Intuition & Mechanics
`Recall = TP / (TP + FN)`. If the test set contains zero positive cases, then $TP = 0$ and $FN = 0$, making the denominator exactly 0. Similarly, if the test set contains zero negative cases, $FP + TN = 0$, making Specificity and False Positive Rate undefined. A valid evaluation requires support for both classes in every evaluated fold.

#### Follow-Up Probes & Solutions
- **Follow-up 10.1 Solution**: When actual positives = 0, the denominator of Recall is 0. Scikit-Learn emits an `UndefinedMetricWarning` and defaults the metric to 0.0 (or raises an error depending on `zero_division`). You cannot evaluate whether a model can detect fraud if there is zero fraud in the test data.
- **Follow-up 10.2 Solution**: Passing `stratify=y` to `train_test_split(X, y, test_size=0.2, stratify=y)` forces Scikit-Learn to perform stratified random sampling, locking the proportion of minority class samples to be identical across both training and test splits.

#### Trade-offs & Production Considerations
- **Small Dataset Alert**: On small datasets (e.g., Session 20's 35 records with 8 fraud cases), an unstratified split has a statistically significant probability of placing all 8 fraud cases in training, completely invalidating the test benchmark.

#### Scikit-Learn Implementation (Zero NumPy)
```python
from sklearn.model_selection import train_test_split

# 35 rows: 27 genuine, 8 fraud
X = [[10.0, 1]] * 35
y = [0] * 27 + [1] * 8

# Stratified split ensures minority class exists in test set
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

print("Test class distribution:", {c: y_test.count(c) for c in set(y_test)})
# Guarantees exactly ~6 genuine and ~2 fraud in test set
```

#### Interviewer Trap & Red Flags
- **Red Flag**: Forgetting `stratify=y` when working with binary classification datasets.
- **Red Flag**: Believing that increasing `test_size` solves missing minority class representation without stratification.
