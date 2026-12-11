# Classification Metrics — Comprehensive Mock Test (125 Questions)

### 1. Question

A mall security guard is instructed to shout "thief!" whenever someone walks past. Only 1 in 1,000 visitors is actually a thief, so the guard stays completely silent all day and achieves 99.9% accuracy.

What fundamental limitation of classification accuracy does this analogy illustrate?

- [ ] **A.** Accuracy cannot be computed when the dataset contains more than two target classes.
- [ ] **B.** High accuracy on an imbalanced dataset can mask a classifier that fails completely on the minority class of interest.
- [ ] **C.** Accuracy systematically underestimates model performance whenever false positives are zero.
- [ ] **D.** Accuracy ignores true positives in its numerator and counts only true negatives.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Accuracy is defined for both binary and multiclass classification as the fraction of all predictions that are correct; it is not restricted to two classes.
- **Option B (Correct):** When 99.9% of cases belong to the majority negative class, predicting negative for every single case scores 99.9% accuracy while catching zero actual positives (thieves), proving that high accuracy can hide a useless model.
- **Option C (Incorrect):** Zero false positives does not cause accuracy to underestimate performance; accuracy is simply `(TP + TN) / Total`.
- **Option D (Incorrect):** Accuracy includes both `TP` and `TN` in its numerator: `(TP + TN) / (TP + TN + FP + FN)`.

</details>

---

### 2. Question

Consider a binary fraud dataset `transactions.csv` where 95% of transactions are legitimate (`0`) and 5% are fraudulent (`1`). A trivial baseline classifier always predicts `0`.

Which statements accurately describe this baseline classifier's evaluation metrics?

- [ ] **A.** Its overall accuracy is 95%.
- [ ] **B.** Its recall on the fraud class (`1`) is 0.0.
- [ ] **C.** Its false negative count equals the total number of actual fraud transactions.
- [ ] **D.** Its precision on the fraud class (`1`) is 95%.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Because 95% of transactions are actually `0` and the classifier always predicts `0`, it gets 95% of all predictions right (`TN / Total = 0.95`).
- **Option B (Correct):** With zero positive predictions (`TP = 0`), recall `TP / (TP + FN)` equals `0`.
- **Option C (Correct):** Every actual fraud case is predicted as `0`, making every actual positive a false negative (`FN`).
- **Option D (Incorrect):** Since `TP = 0` and `FP = 0`, precision `0 / 0` is undefined (or `0` with `zero_division=0`), certainly not 95%.

</details>

---

### 3. Question

In classical ML classification terminology, labels are split into **Positive (`1`)** and **Negative (`0`)** following medical diagnosis conventions.

Which mapping correctly applies the standard positive/negative convention across domains?

- [ ] **A.** Positive means "good news for the customer or patient," such as being healthy or genuine.
- [ ] **B.** Negative always refers to the minority class in an imbalanced dataset.
- [ ] **C.** Positive typically denotes the condition of interest or risky outcome being detected (such as disease, spam, fraud, or loan default), regardless of whether it is desirable.
- [ ] **D.** Positive and negative labels swap automatically whenever `predict_proba()` returns values below 0.5.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** A "true positive" in cancer screening means the model correctly detected cancer—a positive label, not good news in everyday language.
- **Option B (Incorrect):** The safe, common majority outcome (healthy, genuine, inbox email) is conventionally labeled negative (`0`).
- **Option C (Correct):** Borrowing from medical testing, positive (`1`) represents the presence of the condition of interest (disease, fraud, spam, default), while negative (`0`) represents its absence.
- **Option D (Incorrect):** Class labels `0` and `1` are fixed target definitions; probabilities below 0.5 simply map to predicted class `0` under the default cutoff.

</details>

---

### 4. Question

A student memorizes the four cells of a confusion matrix using the two-part shortcut: *"Was the prediction true or false?"* combined with *"Was the prediction positive or negative?"*

Which interpretations follow directly from this rule?

- [ ] **A.** A **False Positive** means the model predicted positive, and that prediction was wrong (the actual label was negative).
- [ ] **B.** A **False Negative** means the model predicted positive, and the actual label was positive.
- [ ] **C.** A **True Negative** means the model predicted negative, and that prediction was right (the actual label was negative).
- [ ] **D.** A **True Positive** means the model predicted negative, and the actual label was positive.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C**

#### Explanations:
- **Option A (Correct):** "Positive" tells you the model predicted `1`; "False" tells you the prediction did not match reality (actual `0`).
- **Option B (Incorrect):** Predicted positive and actually positive is a True Positive (`TP`), not a False Negative (`FN`).
- **Option C (Correct):** "Negative" tells you the model predicted `0`; "True" tells you the prediction was correct (actual `0`).
- **Option D (Incorrect):** Predicted negative when the actual label was positive is a False Negative (`FN`).

</details>

---

### 5. Question

Look closely at the two terms in the Accuracy formula derived from a confusion matrix:

```rust
Accuracy = (TP + TN) / (TP + TN + FP + FN)
```

Why does including `TN` in the numerator make accuracy poorly suited for fraud detection and disease screening?

- [ ] **A.** Because `TN` is impossible to compute using `sklearn.metrics.confusion_matrix`.
- [ ] **B.** Because correctly predicting abundant, routine negative cases (genuine transactions or healthy patients) inflates accuracy despite carrying little or no special business value compared to catching rare positives.
- [ ] **C.** Because `TN` makes accuracy exceed 1.0 whenever the dataset is imbalanced.
- [ ] **D.** Because `TN` is always smaller than `TP` in real-world banking datasets.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `confusion_matrix(y_test, y_pred)` directly outputs `TN` in cell `[0, 0]`.
- **Option B (Correct):** In imbalanced problems like fraud (99% genuine) or disease screening, `TN` dominates the numerator, giving a high accuracy score even when the model misses almost all positive cases (`TP` is tiny, `FN` is large).
- **Option C (Incorrect):** Since `TP + TN ≤ TP + TN + FP + FN`, accuracy is strictly bounded between `0.0` and `1.0`.
- **Option D (Incorrect):** In real banking datasets (~99% genuine), `TN` is vastly larger than `TP`, not smaller.

</details>

---

### 6. Question

In scikit-learn, `cm = confusion_matrix(y_test, y_pred)` arranges rows and columns in ascending label order (`0` then `1`) by default.

Which statements about scikit-learn's binary confusion matrix layout are true?

- [ ] **A.** Rows represent actual (`y_true`) classes and columns represent predicted (`y_pred`) classes.
- [ ] **B.** `cm[0, 1]` holds the count of False Positives (`FP`).
- [ ] **C.** `cm[1, 0]` holds the count of False Negatives (`FN`).
- [ ] **D.** `cm.ravel()` returns `(tp, fp, fn, tn)` in that exact order.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** By scikit-learn convention, row index `i` is true class `i` and column index `j` is predicted class `j`.
- **Option B (Correct):** Row `0` (actual negative) and column `1` (predicted positive) corresponds to False Positives (`FP`).
- **Option C (Correct):** Row `1` (actual positive) and column `0` (predicted negative) corresponds to False Negatives (`FN`).
- **Option D (Incorrect):** Row-major flattening of `[[TN, FP], [FN, TP]]` returns `(tn, fp, fn, tp)`, not `(tp, fp, fn, tn)`.

</details>

---

### 7. Question

A data analyst compares the formulas for Precision and Recall:

```rust
Precision = TP / (TP + FP)
Recall    = TP / (TP + FN)
```

Which statements accurately contrast Precision and Recall?

- [ ] **A.** Precision focuses on all predicted positives (`TP + FP`), asking how trustworthy positive predictions are.
- [ ] **B.** Recall focuses on all actual positives (`TP + FN`), asking what fraction of true positive cases the model caught.
- [ ] **C.** Both Precision and Recall ignore True Negatives (`TN`) completely.
- [ ] **D.** Raising Precision guarantees that Recall will also increase.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Precision divides `TP` by the predicted-positive total `TP + FP`, measuring how often a positive prediction is actually right.
- **Option B (Correct):** Recall divides `TP` by the actual-positive total `TP + FN`, measuring coverage of real positive cases.
- **Option C (Correct):** Neither `TP / (TP + FP)` nor `TP / (TP + FN)` uses `TN` anywhere in its formula.
- **Option D (Incorrect):** Precision and Recall typically move in opposite directions when you tune the decision threshold; raising one generally reduces the other.

</details>

---

### 8. Question

A classifier achieves **Precision = 1.00** and **Recall = 0.10**. Comparing the simple arithmetic average `(1.00 + 0.10) / 2 = 0.55` against the F1 score (`~0.18`):

Why does F1 use the harmonic mean instead of the arithmetic mean?

- [ ] **A.** Because the harmonic mean always produces a higher score than the arithmetic mean to reward extreme precision.
- [ ] **B.** Because the harmonic mean penalizes large gaps between precision and recall, pulling the combined score toward the weaker metric.
- [ ] **C.** Because the arithmetic mean cannot be computed when recall is below 0.50.
- [ ] **D.** Because the harmonic mean incorporates True Negatives (`TN`) directly into the score.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** For positive numbers that are not equal, the harmonic mean is strictly *less* than the arithmetic mean (`0.18 < 0.55`), never higher.
- **Option B (Correct):** The harmonic mean `2 × P × R / (P + R)` prevents a high score in one metric from masking near-zero performance in the other; F1 is only high when *both* precision and recall are strong.
- **Option C (Incorrect):** An arithmetic mean `(P + R) / 2` can be computed for any values of `P` and `R`; it is simply too forgiving of imbalance.
- **Option D (Incorrect):** F1 is built strictly from Precision and Recall, both of which exclude `TN`.

</details>

---

### 9. Question

Under what exact condition does the **F1 score** equal the simple arithmetic mean `(Precision + Recall) / 2`?

- [ ] **A.** Whenever `Precision = 1.0` and `Recall = 0.0`.
- [ ] **B.** Whenever `True Negatives` equal `True Positives`.
- [ ] **C.** Whenever `Precision` and `Recall` are equal (`Precision = Recall > 0`).
- [ ] **D.** Whenever the classification threshold is set to `0.5`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** When `P = 1.0` and `R = 0.0`, the arithmetic mean is `0.5`, whereas `F1 = 0.0`.
- **Option B (Incorrect):** `TN = TP` does not force `FP = FN`, so Precision and Recall need not be equal.
- **Option C (Correct):** If `P = R = c` (with `c > 0`), then `F1 = 2c² / (2c) = c = (c + c) / 2`, as seen in the notes example where `P = 80%` and `R = 80%` gives `F1 = 80%`.
- **Option D (Incorrect):** Setting the threshold to `0.5` rarely makes Precision and Recall identical.

</details>

---

### 10. Question

A candidate classifier evaluates `roc_auc_score(y_test, y_probs)` and obtains **0.88**, yet when deployed with `model.predict(X_test)` (default threshold 0.5), it misses many positive cases.

What misconception explains why a high ROC-AUC does not guarantee strong performance at the default 0.5 threshold?

- [ ] **A.** ROC-AUC measures only precision at the 0.5 threshold and ignores recall.
- [ ] **B.** ROC-AUC measures how well the model ranks positive examples above negative examples across all thresholds, without judging any single fixed threshold like 0.5.
- [ ] **C.** `roc_auc_score` automatically re-trains logistic regression with `stratify=y` before scoring.
- [ ] **D.** A high ROC-AUC always implies that `y_probs` for positives are strictly above 0.5.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** ROC-AUC evaluates `TPR` versus `FPR` across all thresholds, not precision at 0.5.
- **Option B (Correct):** A classifier can assign probabilities `[0.30, 0.35, 0.40]` to positives and `[0.05, 0.10, 0.20]` to negatives—achieving a perfect ranking (`AUC = 1.0`) while predicting `0` for every positive at threshold `0.5`.
- **Option C (Incorrect):** `roc_auc_score` is an evaluation function; it does not train models or split data.
- **Option D (Incorrect):** ROC-AUC is invariant to strictly monotonic shifts/rescalings of probabilities that preserve ordering; positive probabilities can all sit below `0.5` and still yield high AUC.

</details>

---

### 11. Question

Review the four summary values of **ROC-AUC** for a binary classifier: `1.0`, `0.76`, `0.5`, and `0.2`.

Which interpretations of ROC-AUC values are correct?

- [ ] **A.** `AUC = 1.0` means every actual positive received a higher predicted score than every actual negative.
- [ ] **B.** `AUC = 0.5` indicates ranking performance no better than random guessing.
- [ ] **C.** `AUC = 0.2` (below `0.5`) means the model's ranking is inverted—negatives are systematically scored higher than positives.
- [ ] **D.** `AUC = 0.76` guarantees that accuracy at threshold 0.5 is exactly 76%.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Perfect separation in ranking (`TP` rate reaches `1.0` while `FP` rate stays `0.0`) yields an area of `1.0`.
- **Option B (Correct):** Random probability scores trace the diagonal line `TPR = FPR`, giving an area of `0.5`.
- **Option C (Correct):** Values below `0.5` indicate worse-than-random ranking where negative instances tend to receive higher predicted probabilities than positive instances.
- **Option D (Incorrect):** ROC-AUC is a threshold-free ranking metric and does not equal accuracy at `0.5`.

</details>

---

### 12. Question

When calling `fpr, tpr, thresholds = roc_curve(y_test, y_probs)` in scikit-learn, what two quantities are plotted on the axes of the ROC curve?

- [ ] **A.** Precision on the y-axis and Recall on the x-axis.
- [ ] **B.** True Positive Rate (`TP / (TP + FN)`) on the y-axis and False Positive Rate (`FP / (FP + TN)`) on the x-axis.
- [ ] **C.** Accuracy on the y-axis and Threshold on the x-axis.
- [ ] **D.** True Negative Rate on the y-axis and False Negative Rate on the x-axis.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Plotting Precision vs. Recall defines the Precision-Recall curve, not the ROC curve.
- **Option B (Correct):** The ROC curve plots `TPR` (Recall/Sensitivity) on the vertical axis against `FPR` (`1 - Specificity`) on the horizontal axis as the decision threshold varies.
- **Option C (Incorrect):** Plotting metrics against threshold is a threshold-sweep plot, not the ROC curve.
- **Option D (Incorrect):** The ROC axes are `TPR` and `FPR`, not `TNR` and `FNR`.

</details>

---

### 13. Question

Logistic regression computes predicted probabilities using the sigmoid function before `model.predict()` converts them to class labels:

```rust
p = 1 / (1 + e^-(B0 + B1*X1 + ... + Bm*Xm))
```

Which statements about logistic regression probabilities and cutoffs are accurate?

- [ ] **A.** `model.predict(X_test)` uses a hard-coded default probability cutoff of `0.5`.
- [ ] **B.** `model.predict_proba(X_test)` returns the raw probability estimates between `0` and `1` rather than binary labels.
- [ ] **C.** Changing the decision cutoff alters the model's learned coefficients (`B0, B1, ...`) during evaluation.
- [ ] **D.** Choosing a cutoff other than `0.5` lets you trade precision for recall (or vice versa) without retraining the model.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** By default, `predict()` assigns class `1` when `P(y=1 | X) >= 0.5` (or `> 0.5`) and `0` otherwise.
- **Option B (Correct):** `predict_proba()` outputs continuous probability estimates for each class in `[0, 1]`.
- **Option C (Incorrect):** Coefficients `B0, B1, ...` are learned during `model.fit(X_train, y_train)`; threshold tuning only changes how predicted probabilities are converted to `0/1` decisions.
- **Option D (Correct):** Because `predict_proba()` already outputs the probabilities, sweeping the cutoff directly changes the confusion matrix, precision, and recall with zero retraining.

</details>

---

### 14. Question

A data scientist splits a small, imbalanced fraud dataset (`27` genuine, `8` fraud) using `train_test_split(X, y, test_size=0.2)` without setting `stratify=y`.

What critical risk arises from omitting `stratify=y` on a small, imbalanced dataset?

- [ ] **A.** `LogisticRegression` will automatically switch to linear regression.
- [ ] **B.** A random split could place all minority (`fraud`) observations into the training set, leaving zero positive cases in `y_test` and distorting evaluation metrics.
- [ ] **C.** `train_test_split` will duplicate minority samples until the dataset is 50/50 balanced.
- [ ] **D.** The training set will always contain more rows than the original dataset.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `LogisticRegression` remains a classifier regardless of how `train_test_split` is configured.
- **Option B (Correct):** Without `stratify=y`, pure chance on small imbalanced data can leave `y_test` with zero positive samples (or a wildly skewed ratio), making recall `0/0` and a full 2×2 confusion matrix impossible to interpret properly.
- **Option C (Incorrect):** `train_test_split` partitions existing rows without resampling or duplicating data.
- **Option D (Incorrect):** A split partitions rows into disjoint subsets whose sizes sum to `len(X)`.

</details>

---

### 15. Question

Suppose a dataset contains 100 observations: 60 belonging to Class 0 and 40 belonging to Class 1. You run `train_test_split(X, y, test_size=0.5, stratify=y, random_state=42)`.

What will the exact class composition of the resulting training and test sets be?

- [ ] **A.** Both sets will have 50 samples, with 30 from Class 0 and 20 from Class 1 in each.
- [ ] **B.** Both sets will have 50 samples, with 25 from Class 0 and 25 from Class 1 in each.
- [ ] **C.** Training will contain all 60 Class 0 samples, and testing will contain all 40 Class 1 samples.
- [ ] **D.** The class counts in the test set are purely random and cannot be known beforehand.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Passing `stratify=y` preserves the 60%/40% class ratio in both splits, so a 50-sample train set and 50-sample test set each receive `0.5 × 60 = 30` Class 0 samples and `0.5 × 40 = 20` Class 1 samples.
- **Option B (Incorrect):** `stratify=y` preserves the *original* class proportions (60/40), rather than forcing an artificial 50/50 balance.
- **Option C (Incorrect):** Placing only one class in train and the other in test would break supervised learning completely.
- **Option D (Incorrect):** With `stratify=y` and fixed integer counts, the exact class counts in each split are deterministic.

</details>

---

### 16. Question

In `train_test_split(X, y, test_size=0.2, random_state=42)`, what is the specific role of `random_state=42`?

- [ ] **A.** It controls the learning rate of logistic regression's gradient descent optimizer.
- [ ] **B.** It sets the decision probability threshold to 0.42 instead of 0.50.
- [ ] **C.** It fixes the pseudo-random seed so the exact same rows are assigned to train and test every time the code is run.
- [ ] **D.** It forces the classifier to repeat cross-validation 42 times.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `train_test_split` only splits data; it has no optimizer or learning rate.
- **Option B (Incorrect):** `42` is an arbitrary integer seed, not a probability cutoff.
- **Option C (Correct):** Fixing `random_state` guarantees reproducible train/test partitions across runs, whereas changing the seed produces a different random split.
- **Option D (Incorrect):** `train_test_split` performs a single hold-out split, not k-fold cross-validation.

</details>

---

### 17. Question

A classifier's `roc_curve(y_test, y_probs)` output starts with `(thresh=inf, fpr=0.0, tpr=0.0)` and ends with `(thresh=0.0759, fpr=1.0, tpr=1.0)`.

Why does the ROC curve always include `(0.0, 0.0)` at `thresh=inf` and `(1.0, 1.0)` at the lowest threshold?

- [ ] **A.** At `thresh=inf`, no sample can reach the threshold so zero positives are predicted (`TP=0, FP=0`), yielding `TPR=0, FPR=0`; at the lowest threshold, every sample is predicted positive (`FN=0, TN=0`), yielding `TPR=1, FPR=1`.
- [ ] **B.** Scikit-learn hard-codes `(0, 0)` and `(1, 1)` even when all samples are correctly classified at intermediate thresholds.
- [ ] **C.** Because `roc_curve` swaps `y_test` and `y_probs` at the boundary points.
- [ ] **D.** At `thresh=inf`, every sample is predicted positive, which forces `FPR=0` and `TPR=0`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** When the threshold exceeds the maximum probability (`inf`), the classifier predicts `0` for all observations (`TP=0, FP=0 -> TPR=0, FPR=0`). When the threshold is at or below the minimum probability, it predicts `1` for all observations (`TP=all actual positives, FP=all actual negatives -> TPR=1, FPR=1`).
- **Option B (Incorrect):** While `(0, 0)` corresponds to the extra `inf` threshold prepended by `roc_curve`, `(1, 1)` arises naturally when the threshold drops to `min(y_probs)` so every sample is classified positive.
- **Option C (Incorrect):** `roc_curve` never swaps `y_test` and `y_probs`.
- **Option D (Incorrect):** At `thresh=inf`, *no* sample is predicted positive; predicting every sample positive gives `TPR=1, FPR=1`.

</details>

---

### 18. Question

Consider a Precision-Recall vs. Threshold plot where precision and recall are computed across cutoffs from `0.1` to `0.9`.

Which statements describe how these two curves behave as the cutoff increases from `0.1` toward `0.9`?

- [ ] **A.** Recall decreases (or stays flat) as the cutoff increases because fewer samples meet the stricter threshold.
- [ ] **B.** Precision generally increases as the cutoff increases because only the highest-confidence positive predictions remain.
- [ ] **C.** Near the intersection of the precision and recall curves, the F1 score tends to reach its balanced peak rather than at extreme cutoffs like 0.05 or 0.95.
- [ ] **D.** Both precision and recall reach `1.0` simultaneously at cutoff `0.9` for any imperfect classifier.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Raising the threshold is monotonically stricter: `TP` can never increase, so `TP / (TP + FN)` can only decrease or stay unchanged.
- **Option B (Correct):** As the cutoff rises, weak borderline positives (`FP`s) are filtered out faster than confident `TP`s, driving precision upward overall.
- **Option C (Correct):** Because F1 penalizes large gaps between precision and recall, F1 drops at the extremes (high recall / low precision or high precision / low recall) and peaks near the balanced crossing region.
- **Option D (Incorrect):** At cutoff `0.9`, recall typically drops sharply because many actual positives have probabilities below `0.9`.

</details>

---

### 19. Question

Two students are reading different textbooks' confusion matrix diagrams:
- Book 1 displays `[[TP, FN], [FP, TN]]` (Actual Positive in row 0, Predicted Positive in col 0).
- Book 2 (scikit-learn) displays `[[TN, FP], [FN, TP]]` (Actual Negative in row 0, Predicted Negative in col 0).

What is the safest way to verify which cell is `FP` and which is `FN` in any confusion matrix?

- [ ] **A.** Always assume top-right is `FP` regardless of axis labels.
- [ ] **B.** Always check both the row/column axis meanings (Actual vs. Predicted) and the label order (`0` vs. `1`) before reading any cell.
- [ ] **C.** Sum the diagonal elements; the larger diagonal element is always `FP`.
- [ ] **D.** Call `roc_auc_score` because it prints the matrix orientation automatically.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Top-right is `FN` in Book 1 (`Actual + / Predicted -`) and `FP` in Book 2 (`Actual 0 / Predicted 1`). Assuming fixed positions causes mistakes.
- **Option B (Correct):** Different conventions exist (e.g., Course Notes vs. scikit-learn's ascending `0, 1` order). Checking which axis is Actual vs. Predicted and where `1` vs. `0` sit eliminates ambiguity.
- **Option C (Incorrect):** Diagonal elements represent correct predictions (`TP` and `TN`), never `FP` or `FN`.
- **Option D (Incorrect):** `roc_auc_score` returns a single float scalar and prints nothing about matrix layout.

</details>

---

### 20. Question

In scikit-learn's `classification_report(y_test, y_pred)`, four columns appear for each class: `precision`, `recall`, `f1-score`, and `support`.

What does the `support` column represent?

- [ ] **A.** The number of times the model *predicted* each class in `y_pred`.
- [ ] **B.** The actual number of true occurrences of each class in `y_test`.
- [ ] **C.** The predicted probability threshold used for each class.
- [ ] **D.** The number of features used to predict each class.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Predicted counts are `TP + FP` (for class 1) and `TN + FN` (for class 0), whereas support counts actual ground-truth occurrences.
- **Option B (Correct):** Support is the true class count in `y_test` (`TN + FP` for class 0, and `TP + FN` for class 1), and the total support equals `len(y_test)`.
- **Option C (Incorrect):** `classification_report` evaluates hard labels `y_pred` and does not store thresholds.
- **Option D (Incorrect):** Feature count comes from `X_test.shape[1]`, not `classification_report`.

</details>

---

### 21. Question

Review the two summary rows at the bottom of `classification_report(y_test, y_pred)`: **`macro avg`** and **`weighted avg`**.

Which statements accurately distinguish `macro avg` from `weighted avg`?

- [ ] **A.** `macro avg` computes the unweighted arithmetic mean of a metric across all classes, treating minority and majority classes equally.
- [ ] **B.** `weighted avg` weights each class's metric by its `support` (true sample count) in `y_test`.
- [ ] **C.** On a severely imbalanced dataset, `weighted avg` can look strong even when the minority class F1-score is near zero, whereas `macro avg` exposes that failure.
- [ ] **D.** `macro avg` recall is always mathematically identical to overall accuracy.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** For binary classification, `macro avg = (metric_0 + metric_1) / 2`, giving equal weight to both classes regardless of size.
- **Option B (Correct):** `weighted avg = (support_0 × metric_0 + support_1 × metric_1) / (support_0 + support_1)`.
- **Option C (Correct):** Because `weighted avg` gives huge weight to the majority class's support, poor minority performance is diluted; `macro avg` gives the minority class 50% weight in binary tasks and reveals the weakness.
- **Option D (Incorrect):** *Weighted avg* recall equals overall accuracy (`(support_0×TN/support_0 + support_1×TP/support_1)/N = (TN+TP)/N`), whereas *macro avg* recall is balanced accuracy `(TNR + TPR)/2`.

</details>

---

### 22. Question

Examine the Precision and Recall formulas again in terms of rows and columns of the standard table where **Rows = Actual** and **Columns = Predicted**:

Which geometric pairing is correct?

- [ ] **A.** Precision is a column-based ratio (Predicted Positive column); Recall is a row-based ratio (Actual Positive row).
- [ ] **B.** Precision is a row-based ratio (Actual Positive row); Recall is a column-based ratio (Predicted Positive column).
- [ ] **C.** Both Precision and Recall use the same denominator `TP + TN`.
- [ ] **D.** Precision uses `TN` as its denominator while Recall uses `FP + FN`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** When Actuals are rows and Predictions are columns, the Predicted Positive column contains `TP` and `FP` (Precision's denominator `TP + FP`), and the Actual Positive row contains `TP` and `FN` (Recall's denominator `TP + FN`).
- **Option B (Incorrect):** This reverses the row and column definitions of Recall and Precision.
- **Option C (Incorrect):** `TP + TN` is the numerator of Accuracy, not the denominator of Precision or Recall.
- **Option D (Incorrect):** Neither Precision nor Recall uses `TN` or `FP + FN` as its denominator.

</details>

---

### 23. Question

A classmate says: *"False Positive Rate (`FPR`) and False Discovery Rate (`1 - Precision`) are the exact same quantity because both have `FP` in the numerator."*

Why is the classmate's statement incorrect?

- [ ] **A.** `FPR` has `FP` in the numerator and `FP + TN` (all actual negatives) in the denominator, whereas `1 - Precision` has `FP + TP` (all predicted positives) in the denominator.
- [ ] **B.** `FPR` equals `FN / (FN + TP)`, not `FP / (FP + TN)`.
- [ ] **C.** `1 - Precision` equals `TN / (TN + FN)`.
- [ ] **D.** `FPR` can exceed `1.0`, whereas `1 - Precision` cannot.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `FPR = FP / (FP + TN)` measures the fraction of *actual negatives* falsely flagged positive (`1 - Specificity`), whereas `1 - Precision = FP / (TP + FP)` measures the fraction of *predicted positives* that are wrong. Their denominators differ completely.
- **Option B (Incorrect):** `FN / (FN + TP)` is the False Negative Rate (`1 - Recall`), not `FPR`.
- **Option C (Incorrect):** `1 - Precision = 1 - TP/(TP+FP) = FP / (TP + FP)`.
- **Option D (Incorrect):** Both `FPR` and `1 - Precision` are proportions strictly bounded between `0` and `1`.

</details>

---

### 24. Question

In medical diagnostics and classification evaluation, **Sensitivity** and **Specificity** are frequently paired with ROC curves.

Which equations correctly express Sensitivity and Specificity in terms of confusion matrix counts?

- [ ] **A.** `Sensitivity = TP / (TP + FN)`, which is identical to Recall (`TPR`).
- [ ] **B.** `Specificity = TN / (TN + FP)`, which equals `1 - FPR`.
- [ ] **C.** `Sensitivity = TP / (TP + FP)`, which is identical to Precision.
- [ ] **D.** `Specificity = FN / (FN + TP)`, which equals `1 - Recall`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** Sensitivity (True Positive Rate) measures the proportion of actual positives correctly identified: `TP / (TP + FN)`.
- **Option B (Correct):** Specificity (True Negative Rate) measures the proportion of actual negatives correctly cleared: `TN / (TN + FP) = 1 - FP / (TN + FP) = 1 - FPR`.
- **Option C (Incorrect):** `TP / (TP + FP)` is Precision (Positive Predictive Value), not Sensitivity.
- **Option D (Incorrect):** `FN / (FN + TP)` is the False Negative Rate (`1 - Sensitivity`), not Specificity.

</details>

---

### 25. Question

Suppose a binary classifier achieves **100% Recall (`1.0`)** on a dataset with both positive and negative classes, without necessarily achieving 100% Accuracy.

What must be true about its confusion matrix?

- [ ] **A.** `FP = 0`
- [ ] **B.** `FN = 0`
- [ ] **C.** `TN = 0`
- [ ] **D.** `Precision = 1.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** A model can predict every sample as positive (`TP > 0, FN = 0, FP > 0`), achieving `1.0` Recall while still having many False Positives (`FP > 0`).
- **Option B (Correct):** `Recall = TP / (TP + FN) = 1.0` implies `TP = TP + FN`, which requires `FN = 0` (assuming `TP > 0`). Zero actual positives were missed.
- **Option C (Incorrect):** `TN` can be positive (for example, `TP=5, FP=3, TN=2, FN=0` from the Notes gives `Recall = 1.0` with `TN = 2`).
- **Option D (Incorrect):** Precision is `TP / (TP + FP)`, which is less than `1.0` whenever `FP > 0`.

</details>

---
### 26. Question

A classifier achieves **100% Precision (`1.0`)** on a binary test set containing 40 positive samples and 60 negative samples, and makes at least one positive prediction.

What does 100% Precision guarantee about the confusion matrix?

- [ ] **A.** `FN = 0`
- [ ] **B.** `FP = 0`
- [ ] **C.** `TP = 40`
- [ ] **D.** `Recall = 1.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** A model that predicts positive for only 2 clear cases and misses the other 38 positives still has `100%` precision (`2/2 = 1.0`), with `FN = 38`.
- **Option B (Correct):** `Precision = TP / (TP + FP) = 1.0` requires `FP = 0` (when `TP > 0`), meaning every positive prediction made by the model was truly positive.
- **Option C (Incorrect):** `TP` only needs to be at least `1`; it does not have to catch all 40 actual positives.
- **Option D (Incorrect):** Recall can be very low (e.g., `10/20 = 0.50` in the cancer-screening example from the Notes) even when Precision is `1.0`.

</details>

---

### 27. Question

When comparing **F1**, **F2**, and **F0.5** scores (`Fβ = (1 + β²) × (P × R) / (β² × P + R)`), how does the parameter `β` shift the priority between Precision and Recall?

- [ ] **A.** `β > 1` (such as `F2`) gives more weight to Recall, whereas `0 < β < 1` (such as `F0.5`) gives more weight to Precision.
- [ ] **B.** `β > 1` (such as `F2`) gives more weight to Precision, whereas `0 < β < 1` (such as `F0.5`) gives more weight to Recall.
- [ ] **C.** `β = 1` weights True Negatives twice as heavily as True Positives.
- [ ] **D.** `Fβ` equals the arithmetic mean of Precision and Recall for all values of `β`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In `(1 + β²) × (P × R) / (β² × P + R)`, `β` represents how many times more important Recall is than Precision: `F2` (`β=2`) emphasizes Recall, `F1` (`β=1`) weights them equally, and `F0.5` (`β=0.5`) emphasizes Precision.
- **Option B (Incorrect):** This reverses the roles of `β > 1` and `β < 1`.
- **Option C (Incorrect):** Neither `F1` nor `Fβ` uses True Negatives (`TN`).
- **Option D (Incorrect):** `Fβ` is a weighted harmonic mean, not an arithmetic mean.

</details>

---

### 28. Question

In a binary classification problem, what happens to the **Macro-averaged F1 score** and **Weighted-averaged F1 score** if the two classes have identical support (50/50 balanced test set)?

- [ ] **A.** Macro-averaged F1 becomes strictly larger than Weighted-averaged F1.
- [ ] **B.** Macro-averaged F1 and Weighted-averaged F1 become identical.
- [ ] **C.** Weighted-averaged F1 becomes equal to Accuracy, while Macro-averaged F1 becomes `0.5`.
- [ ] **D.** Macro-averaged F1 cannot be computed on balanced datasets.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Equal weights `(0.5, 0.5)` produce the exact same average as `(N/2)/N = 0.5`.
- **Option B (Correct):** When `support_0 = support_1 = N/2`, the support weights are both `0.5`, which reduces the weighted average `(0.5 × F1_0 + 0.5 × F1_1)` to the exact macro average `(F1_0 + F1_1) / 2`.
- **Option C (Incorrect):** Weighted F1 is not generally equal to Accuracy (weighted *recall* equals Accuracy), and macro F1 depends on actual `TP, FP, FN`.
- **Option D (Incorrect):** Macro average is valid whenever both classes are present.

</details>

---

### 29. Question

Two candidate logistic regression models (Model X and Model Y) are evaluated on the exact same imbalanced test set (`99%` negative, `1%` positive):
- Model X scores `ROC-AUC = 0.91`, `Accuracy = 0.99`, `Recall = 0.20`, `Precision = 0.80` at threshold `0.5`.
- Model Y scores `ROC-AUC = 0.84`, `Accuracy = 0.96`, `Recall = 0.85`, `Precision = 0.18` at threshold `0.5`.

Which conclusions are justified from these metrics?

- [ ] **A.** Model X ranks positive cases above negative cases better overall across all thresholds because its ROC-AUC (`0.91`) is higher.
- [ ] **B.** Comparing Model X and Model Y solely at threshold `0.5` hides the fact that lowering Model X's threshold could potentially improve its recall beyond `0.20`.
- [ ] **C.** Model X must be strictly worse than Model Y for cancer screening even after threshold tuning.
- [ ] **D.** Model X's 99% accuracy alone does not prove it catches fraud or disease cases well, since a trivial all-zero classifier also scores 99% accuracy here.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** ROC-AUC evaluates ranking across all possible cutoffs, so `0.91 > 0.84` means Model X has stronger overall rank ordering.
- **Option B (Correct):** At `0.5`, Model X is conservative (`Precision=0.80, Recall=0.20`), whereas lowering its threshold trades precision for higher recall.
- **Option C (Incorrect):** Because Model X has a higher ROC-AUC (`0.91`), tuning its threshold downward could match or beat Model Y's recall at a higher precision—you cannot declare Model X worse after tuning without inspecting its curve.
- **Option D (Correct):** With `99%` negative class prevalence, `99%` accuracy is identical to predicting negative for every sample.

</details>

---

### 30. Question

Why does the **Precision-Recall curve** (`precision_recall_curve`) often reveal model weaknesses on heavily imbalanced datasets more sharply than the **ROC curve** (`roc_curve`)?

- [ ] **A.** Because `FPR = FP / (FP + TN)` in the ROC curve has a huge `TN` denominator on imbalanced data, keeping `FPR` small even when `FP` is large relative to `TP`, whereas Precision `TP / (TP + FP)` directly exposes false alarms.
- [ ] **B.** Because `roc_curve` automatically removes negative samples before computing `TPR`.
- [ ] **C.** Because `precision_recall_curve` includes `TN` in the numerator of Precision.
- [ ] **D.** Because `roc_curve` only works when classes are 50/50 balanced.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** When negatives vastly outnumber positives (e.g., `TN = 10,000`), `100` false positives produce `FPR ≈ 0.01` (tiny on an ROC plot), yet if `TP = 50`, Precision is only `50 / 150 = 33.3%`, which is immediately visible on a PR curve.
- **Option B (Incorrect):** `roc_curve` keeps all positive and negative samples.
- **Option C (Incorrect):** Precision `TP / (TP + FP)` excludes `TN` completely.
- **Option D (Incorrect):** `roc_curve` works on imbalanced binary datasets; its x-axis (`FPR`) simply looks optimistic when `TN` is massive.

</details>

---

### 31. Question

Suppose you multiply every predicted probability from a classifier by `0.5` (so `y_probs_new = 0.5 * y_probs`), while keeping `y_test` unchanged.

Which metric(s) remain completely unchanged, and which can change?

- [ ] **A.** `roc_auc_score(y_test, y_probs_new)` remains unchanged because the rank ordering of samples is preserved.
- [ ] **B.** Confusion matrix, precision, and recall at a fixed `0.5` cutoff will change because probabilities that were between `0.5` and `1.0` drop below `0.5`.
- [ ] **C.** `roc_auc_score` will drop by exactly `50%`.
- [ ] **D.** Precision at `0.5` always increases when probabilities are halved.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** Scaling all probabilities by a positive constant `0.5` preserves every pairwise ordering (`p_i > p_j` iff `0.5*p_i > 0.5*p_j`), so ROC-AUC is unchanged.
- **Option B (Correct):** At the fixed cutoff `0.5`, halving all probabilities maps every probability in `[0, 1]` into `[0, 0.5]`, turning almost all predictions into `0` (only `1.0 -> 0.5` remains `>= 0.5`), changing `CM`, `Precision`, and `Recall`.
- **Option C (Incorrect):** ROC-AUC is rank-invariant under positive scaling, so it does not halve.
- **Option D (Incorrect):** If all probabilities drop below `0.5`, `TP = FP = 0` and precision drops to `0` (with `zero_division=0`), not upward.

</details>

---

### 32. Question

A developer inspects the output of `precision_score(y_test, y_pred)` when a very high threshold (`0.98`) causes the classifier to predict `0` for every sample in `y_test`.

What happens when `TP = 0` and `FP = 0`, and how does `zero_division=0` handle it?

- [ ] **A.** Precision is `0 / 0` (mathematically undefined); passing `zero_division=0` instructs scikit-learn to return `0.0` without raising a warning.
- [ ] **B.** Precision automatically evaluates to `1.0` by default in scikit-learn without any parameter.
- [ ] **C.** Recall becomes `0 / 0` as well, even when `y_test` contains positive instances.
- [ ] **D.** `zero_division=0` forces the threshold back to `0.5`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** When no positive predictions are made (`TP + FP = 0`), `Precision = TP / (TP + FP) = 0 / 0`. Setting `zero_division=0` (as shown in the Pre-Read threshold sweep loop) cleanly returns `0.0`.
- **Option B (Incorrect):** By default (`zero_division="warn"`), scikit-learn emits an `UndefinedMetricWarning` and returns `0.0`, not `1.0`.
- **Option C (Incorrect):** Recall's denominator is `TP + FN` (actual positives in `y_test`), which is non-zero whenever `y_test` contains at least one positive sample; Recall simply equals `0.0`.
- **Option D (Incorrect):** `zero_division` only controls the return behavior when a metric denominator is zero; it does not alter thresholds.

</details>

---

### 33. Question

What is the relationship between **Threshold**, **True Positives (`TP`)**, **False Positives (`FP`)**, **False Negatives (`FN`)**, and **True Negatives (`TN`)** as you *lower* a classifier's decision threshold from `0.7` to `0.3`?

- [ ] **A.** `TP` increases or stays the same, and `FN` decreases or stays the same.
- [ ] **B.** `FP` increases or stays the same, and `TN` decreases or stays the same.
- [ ] **C.** `TP + FN` (total actual positives) increases as the threshold is lowered.
- [ ] **D.** `TN + FP` (total actual negatives) decreases as the threshold is lowered.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** Lowering the threshold moves observations from predicted-negative to predicted-positive: actual positives move from `FN` into `TP`, so `TP` never drops and `FN` never rises.
- **Option B (Correct):** Actual negatives move from `TN` into `FP`, so `FP` never drops and `TN` never rises.
- **Option C (Incorrect):** `TP + FN` equals the count of actual positives in `y_test`, which is fixed ground truth and never depends on the threshold.
- **Option D (Incorrect):** `TN + FP` equals the count of actual negatives in `y_test`, which is fixed ground truth.

</details>

---

### 34. Question

A student checks a dataset `df` where 77% of records are class `0` and 23% are class `1`. Another dataset has 50% class `0` and 50% class `1`.

Under what specific pair of conditions is Accuracy considered sufficient as the primary evaluation metric (per the Pre-Read Quick Reference)?

- [ ] **A.** The classes are roughly balanced AND False Positives and False Negatives carry roughly equal real-world cost.
- [ ] **B.** The classes are heavily imbalanced AND False Negatives are fatal.
- [ ] **C.** The model uses `predict_proba()` AND `random_state=42`.
- [ ] **D.** False Positives are 100 times more expensive than False Negatives AND `TN` is large.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** As summarized in the Pre-Read Quick Reference, Accuracy is simple and sufficient only when classes are roughly balanced and both types of mistakes cost about the same.
- **Option B (Incorrect):** Under heavy imbalance and high FN cost, Accuracy hides minority-class failures and Recall is required.
- **Option C (Incorrect):** Using `predict_proba()` or `random_state=42` does not fix accuracy's blindness to imbalance or asymmetric error costs.
- **Option D (Incorrect):** When FP is far costlier than FN, Precision (or a cost-weighted threshold) should be prioritized over Accuracy.

</details>

---

### 35. Question

Suppose a classifier has **Accuracy = 0.90**, **Precision = 0.00**, and **Recall = 0.00** on a dataset of 1,000 samples.

What happened in this model's confusion matrix?

- [ ] **A.** There are 900 actual negative samples and 100 actual positive samples, and the classifier predicted `0` for every sample (or missed all positives while making 0 positive predictions, or made `0` TP and `100` combined `FP+FN`).
- [ ] **B.** Specifically, if it predicted `0` for all 1,000 samples, `TN = 900`, `FN = 100`, `TP = 0`, `FP = 0`.
- [ ] **C.** There must be `900` True Positives (`TP = 900`).
- [ ] **D.** ROC-AUC must equal `0.90`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** `Precision = 0` and `Recall = 0` imply `TP = 0`. Since `Accuracy = (TP + TN) / 1000 = 0.90`, we must have `TN = 900` and `FP + FN = 100`.
- **Option B (Correct):** A majority-class dummy predictor (`y_pred = 0` everywhere) on a 90/10 split yields `TN = 900, FN = 100, TP = 0, FP = 0`, producing `Accuracy = 0.90`, `Precision = 0.0`, `Recall = 0.0`.
- **Option C (Incorrect):** If `TP = 900`, neither Precision nor Recall could be `0.0`.
- **Option D (Incorrect):** Accuracy of `0.90` on an imbalanced dataset can happen with a constant predictor whose ROC-AUC is `0.50`.

</details>

---

### 36. Question

In a **cancer-screening** program with 100 patients (20 genuinely at risk, 80 healthy), a model flags only 10 patients as positive, and all 10 truly have cancer risk (`Precision = 100%`, `Recall = 50%`).

Why is this model dangerous to deploy as-is despite its 100% precision and 90% accuracy?

- [ ] **A.** Because it produces 10 False Positives that overwhelm follow-up clinics.
- [ ] **B.** Because it misses 10 of the 20 actual at-risk patients (`FN = 10`), and in cancer screening a False Negative (missed diagnosis) can be fatal.
- [ ] **C.** Because 90% accuracy means 90 patients were misclassified.
- [ ] **D.** Because lowering the cutoff below `0.5` would reduce recall even further.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** With 10 predicted positives all being true positives, `FP = 0` (zero false alarms).
- **Option B (Correct):** As detailed in the Notes, `Recall = 10/20 = 50%` means half of the sick patients were sent home as "safe" (`FN = 10`). Recall must be prioritized (e.g., by lowering the decision cutoff) because missing a cancer case is far costlier than ordering a cautious follow-up test.
- **Option C (Incorrect):** `90%` accuracy (`(10 + 80)/100`) means 90 patients were *correctly* classified, yet the 10 missed cases are critical.
- **Option D (Incorrect):** Lowering the cutoff increases positive predictions, which increases (never decreases) recall.

</details>

---

### 37. Question

An **email spam filter** blocks promotional spam (`positive = 1`) from reaching a corporate executive's inbox (`negative = 0`). Currently, out of 10 emails sent to the spam folder, 8 are actual spam and 2 are critical client contract emails.

Which metric and threshold adjustment best align with this business risk?

- [ ] **A.** Prioritize **Precision** and **raise** the decision threshold so only very high-confidence spam is diverted, minimizing False Positives (legitimate emails marked as spam).
- [ ] **B.** Prioritize **Recall** and **lower** the decision threshold to `0.1` so zero spam ever reaches the inbox, even if many client emails are flagged.
- [ ] **C.** Prioritize **Accuracy** by predicting all emails as inbox (`0`) regardless of content.
- [ ] **D.** Maximize **False Positive Rate** so more inbox emails are reviewed in the spam folder.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In spam filtering, users rarely check their spam folder, so a False Positive (missing an important business email) is much more costly than a False Negative (one spam email in the inbox). Raising the threshold increases Precision.
- **Option B (Incorrect):** Lowering the threshold to `0.1` creates many False Positives, burying more legitimate client emails in spam.
- **Option C (Incorrect):** Predicting everything as inbox defeats the spam filter completely.
- **Option D (Incorrect):** Maximizing `FPR` means misrouting legitimate emails to spam—the exact failure mode to avoid.

</details>

---

### 38. Question

In a **credit card fraud detection** pipeline, missing a fraudulent transaction (`FN`) causes direct financial loss to the bank, while wrongly blocking a genuine cardholder's transaction (`FP`) causes customer frustration and card abandonment.

How should the data science team frame metric selection and tuning for this problem?

- [ ] **A.** Ignore Precision completely and set the threshold to `0.01`.
- [ ] **B.** Ignore Recall completely and set the threshold to `0.99`.
- [ ] **C.** Balance both errors using **F1 score** (and precision-recall tradeoff curves or explicit cost-weighted threshold optimization) rather than maximizing one metric blindly.
- [ ] **D.** Use raw **Accuracy** alone because True Negatives represent the most important fraud cases.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Setting the threshold to `0.01` blocks massive numbers of genuine customers (`FP`), causing severe customer churn.
- **Option B (Incorrect):** Setting the threshold to `0.99` misses most fraud (`FN`), causing heavy financial losses.
- **Option C (Correct):** As noted in `video_summary.md` and the Notes, when both `FP` (customer frustration) and `FN` (financial loss) carry substantial risk, balancing Precision and Recall via F1 score or cost-based threshold tuning is appropriate.
- **Option D (Incorrect):** True Negatives are routine genuine transactions; Accuracy hides minority fraud performance.

</details>

---

### 39. Question

A bank builds a **loan-approval** classifier (`1 = approved`, `0 = rejected`) and sweeps decision thresholds:

```rust
threshold=0.3: precision=0.6379 recall=1.0000
threshold=0.5: precision=0.7209 recall=0.8378
threshold=0.7: precision=0.8261 recall=0.5135
```

Which statements accurately interpret this threshold sweep?

- [ ] **A.** At `threshold=0.3`, the model approves every deserving applicant (`Recall = 1.0000`), while letting more undeserving applicants through (`Precision = 0.6379`).
- [ ] **B.** Raising the threshold from `0.5` to `0.7` cuts False Positives (bad approvals) and raises Precision to `0.8261`, at the cost of rejecting nearly half of deserving applicants (`Recall = 0.5135`).
- [ ] **C.** At `threshold=0.7`, `FN` is smaller than at `threshold=0.3`.
- [ ] **D.** Raising the threshold from `0.3` to `0.7` shifts the operating point toward higher Precision and lower Recall.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** `Recall = 1.0000` means zero deserving applicants were rejected (`FN = 0`), while `Precision = 0.6379` reflects more false approvals (`FP`).
- **Option B (Correct):** At `0.7`, only the strongest applicants are approved (`Precision = 0.8261`), but `48.65%` of deserving applicants are missed (`Recall = 0.5135`).
- **Option C (Incorrect):** As Recall drops from `1.0000` (`FN = 0`) to `0.5135`, `FN` increases substantially, not decreases.
- **Option D (Correct):** Moving `0.3 -> 0.5 -> 0.7` monotonically raises Precision (`0.6379 -> 0.7209 -> 0.8261`) and lowers Recall (`1.0000 -> 0.8378 -> 0.5135`).

</details>

---

### 40. Question

In a **heart-stroke risk** model (`1 = high risk`, `0 = low risk`), a patient receives a predicted probability of `0.25` (25% chance of stroke). With `model.predict(X_test)`, the patient is labeled `0` (safe).

Why should a clinical decision system avoid blindly trusting `model.predict()`'s `0.5` cutoff here?

- [ ] **A.** Because `model.predict()` ignores the sigmoid function and outputs random labels.
- [ ] **B.** Because a 25% stroke probability is clinically serious enough to warrant flagging/monitoring (`cutoff = 0.1` or `0.2`), whereas `0.5` treats `0.25` the same as `0.001`.
- [ ] **C.** Because `model.predict()` cannot be used on logistic regression models.
- [ ] **D.** Because lowering the cutoff from `0.5` to `0.2` will eliminate all False Positives.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `model.predict()` deterministically applies the `0.5` threshold to the sigmoid probabilities from `predict_proba()`.
- **Option B (Correct):** As emphasized in the Notes, `0.5` is just a software default, not a medical rule. A 25% risk of stroke or 49% risk of loan default is high enough to trigger action when False Negatives are costly.
- **Option C (Incorrect):** `LogisticRegression.predict()` is standard in scikit-learn, though its default `0.5` threshold is often suboptimal.
- **Option D (Incorrect):** Lowering the cutoff *increases* False Positives in exchange for fewer False Negatives (higher recall).

</details>

---

### 41. Question

A bank runs a **manual fraud investigation team** that costs $250 in analyst time for every transaction flagged positive, while each missed fraud averages $50 in chargeback loss.

Which strategy should the bank consider?

- [ ] **A.** Prioritize **Precision** (higher threshold) so the expensive manual review team only investigates high-confidence alerts, avoiding costly False Positives.
- [ ] **B.** Prioritize **Recall** (very low threshold `0.05`) even if 95% of flagged alerts are false alarms.
- [ ] **C.** Optimize `F2` score because `FN` is 5 times costlier than `FP`.
- [ ] **D.** Switch the positive label to `0` so `TN` is added to Precision.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** As listed in the Pre-Read Quick Reference, when acting on a false alarm (`FP`, triggering costly manual review) is more expensive than missing a low-value positive (`FN`), prioritizing Precision with a higher threshold minimizes total cost.
- **Option B (Incorrect):** Flooding analysts with 95% false alarms at $250 per investigation would destroy profitability.
- **Option C (Incorrect):** Here `FP` ($250) is 5 times costlier than `FN` ($50), not the reverse.
- **Option D (Incorrect):** Swapping label definitions does not change business costs, and Precision never includes `TN` for the positive class.

</details>

---

### 42. Question

A loan-approval model (`1 = approved`, `0 = rejected`) outputs a confusion matrix where **12 applicants who would have defaulted/been rejected were approved**, and **6 applicants who deserved approval were rejected**.

In the Pre-Read loan-approval convention (`0 = rejected, 1 = approved`), how are these two errors labeled?

- [ ] **A.** 12 False Negatives (`FN`) and 6 False Positives (`FP`).
- [ ] **B.** 12 False Positives (`FP`) and 6 False Negatives (`FN`).
- [ ] **C.** 12 True Positives (`TP`) and 6 True Negatives (`TN`).
- [ ] **D.** 12 True Negatives (`TN`) and 6 False Positives (`FP`).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** This reverses `FP` and `FN`. Approving someone (`pred = 1`) who actually belongs to rejected (`actual = 0`) is a False Positive.
- **Option B (Correct):** Under `1 = approved, 0 = rejected`, predicting approved (`1`) when actual is rejected (`0`) is `FP = 12`, and predicting rejected (`0`) when actual is approved (`1`) is `FN = 6`.
- **Option C (Incorrect):** Both cases are prediction mistakes, not True Positives or True Negatives.
- **Option D (Incorrect):** Approving an undeserving applicant is not a True Negative.

</details>

---

### 43. Question

During an experiment on `transactions.csv` (`27` genuine, `8` fraud), a student uses `train_test_split(X, y, test_size=0.2, random_state=7)` without `stratify=y`, and by bad luck all 8 fraud rows end up in `y_train` while `y_test` has 7 genuine rows (`0`) and 0 fraud rows (`1`).

Which problems occur when evaluating on this `y_test`?

- [ ] **A.** `confusion_matrix(y_test, y_pred)` collapses to a `1×1` array `[[7]]` (if `y_pred` is all `0`) instead of a `2×2` matrix unless `labels=[0, 1]` is explicitly passed.
- [ ] **B.** Recall for class `1` cannot meaningfully measure fraud detection because there are zero actual fraud cases in `y_test` (`TP + FN = 0`).
- [ ] **C.** `roc_auc_score(y_test, y_probs)` raises a `ValueError` because only one class is present in `y_test`.
- [ ] **D.** `stratify=y` would have prevented `y_test` from having zero fraud cases.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** By default, `confusion_matrix` uses only the unique labels present in `y_test` and `y_pred`; if both contain only `0`, it returns a `1×1` matrix instead of `2×2`.
- **Option B (Correct):** With zero actual positives in `y_test`, the model is never tested on catching fraud (`TP + FN = 0`).
- **Option C (Correct):** `roc_auc_score` requires both classes in `y_test` and raises `ValueError: Only one class present in y_true` otherwise.
- **Option D (Correct):** Passing `stratify=y` preserves the ~23% fraud proportion (`~2` fraud cases in a 7-row test set).

</details>

---

### 44. Question

Two models are built for **loan default prediction** (`1 = customer defaults`, `0 = safe customer`). On a test set of 1,000 applicants (100 defaulters, 900 safe):
- Model 1 flags 120 applicants, catching 90 defaulters and 30 safe customers.
- Model 2 flags 50 applicants, catching 45 defaulters and 5 safe customers.

Which statements accurately compare Model 1 and Model 2?

- [ ] **A.** Model 1 has higher Recall (`0.90` vs. `0.45`).
- [ ] **B.** Model 2 has higher Precision (`0.90` vs. `0.75`).
- [ ] **C.** Model 1 misses fewer defaulters (`FN = 10` vs. `FN = 55`).
- [ ] **D.** Model 2 has higher Accuracy (`0.94` vs. `0.96`).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Model 1 catches `90/100 = 0.90` defaulters; Model 2 catches `45/100 = 0.45`.
- **Option B (Correct):** Model 2's precision is `45/50 = 0.90`; Model 1's precision is `90/120 = 0.75`.
- **Option C (Correct):** Model 1 has `FN = 100 - 90 = 10`, whereas Model 2 has `FN = 100 - 45 = 55`.
- **Option D (Incorrect):** Model 1's accuracy is `(90 + 870)/1000 = 0.96`, while Model 2's accuracy is `(45 + 895)/1000 = 0.94`, so Model 1 actually has higher Accuracy too!

</details>

---

### 45. Question

In a disease-screening experiment from the Notes, a logistic regression classifier evaluates patients across thresholds `0.1`, `0.2`, `0.3`, ..., `0.9`. At `cutoff = 0.1`, `TP = 5, FP = 3, TN = 2, FN = 0`. As the cutoff increases toward `0.4`, precision rises and recall drops until the two curves cross around `0.35`.

Why does a data scientist inspect the crossing region of the Precision-Recall vs. Threshold plot?

- [ ] **A.** Because `ROC-AUC` reaches `1.0` exclusively at the crossing threshold.
- [ ] **B.** Because the intersection region identifies the threshold where precision and recall are best balanced and F1 score typically peaks.
- [ ] **C.** Because at the crossing point `TP` equals `TN` by mathematical necessity.
- [ ] **D.** Because scikit-learn requires the deployment threshold to sit at the intersection.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** ROC-AUC is threshold-independent and does not belong to a single cutoff.
- **Option B (Correct):** As explained in the Notes, F1 rewards precision and recall being strong and close together; away from the intersection, one metric drops sharply and pulls F1 down.
- **Option C (Incorrect):** When Precision = Recall (`TP/(TP+FP) = TP/(TP+FN)`), `FP = FN` (assuming `TP > 0`), which says nothing about `TP = TN`.
- **Option D (Incorrect):** Deployment thresholds are business decisions; if FN is fatal, you deliberately choose a threshold lower than the F1-peak crossing point.

</details>

---

### 46. Question

A marketing team runs a churn-prediction classifier (`1 = customer will churn`, `0 = stays`). Sending a retention coupon costs `$10` per flagged customer (`FP` cost = `$10`), while failing to retain a churning customer costs `$200` in lost lifetime value (`FN` cost = `$200`).

Which threshold-tuning direction makes business sense?

- [ ] **A.** Lower the threshold below `0.5` to prioritize Recall, because losing a churner (`FN`) costs 20× more than sending an unnecessary coupon (`FP`).
- [ ] **B.** Raise the threshold to `0.9` to prioritize Precision, because sending a `$10` coupon to a loyal customer is devastating.
- [ ] **C.** Set the threshold to `1.0` so `FP = 0`.
- [ ] **D.** Optimize Accuracy alone, since churned customers are only 5% of the user base.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Since `FN` ($200) is 20 times costlier than `FP` ($10), the team should accept extra false alarms (coupons sent to loyal customers) by lowering the threshold to catch more true churners.
- **Option B (Incorrect):** Raising the threshold to `0.9` saves small coupon costs while incurring massive `$200` churn losses.
- **Option C (Incorrect):** Threshold `1.0` flags almost no one, leaving nearly every churner unaddressed.
- **Option D (Incorrect):** With 5% churn, accuracy rewards predicting `0` for everyone and misses the churn problem.

</details>

---

### 47. Question

A classifier evaluates 100 emails in a spam benchmark (`precision_recall.md` scenario): 80 are predicted spam and actually spam (`TP = 80`), 20 are predicted spam but actually not spam (`FP = 20`), 0 are missed spam (`FN = 0`), and 0 are not-spam predicted not-spam (`TN = 0`). Actually suppose instead there are 100 actual spam and 100 actual non-spam (`TP = 80, FN = 20, FP = 20, TN = 80`).

Which statements hold for the symmetric confusion matrix `TP = 80, FN = 20, FP = 20, TN = 80`?

- [ ] **A.** Precision equals `0.80` (`80%`).
- [ ] **B.** Recall equals `0.80` (`80%`).
- [ ] **C.** F1 score equals `0.80` (`80%`).
- [ ] **D.** Accuracy equals `0.80` (`80%`).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** `Precision = 80 / (80 + 20) = 0.80`.
- **Option B (Correct):** `Recall = 80 / (80 + 20) = 0.80`.
- **Option C (Correct):** Since `Precision = Recall = 0.80`, `F1 = 2 × 0.80 × 0.80 / (0.80 + 0.80) = 0.80`.
- **Option D (Correct):** `Accuracy = (80 + 80) / (80 + 20 + 20 + 80) = 160 / 200 = 0.80`.

</details>

---

### 48. Question

An engineering team deploys a **manufacturing defect detector** (`1 = defective part`, `0 = good part`). If a defective part ships to an aircraft customer (`FN`), safety failure occurs; if a good part is flagged (`FP`), it undergoes a quick 2-minute visual re-check.

Which evaluation strategy is most appropriate?

- [ ] **A.** Maximize Recall (and monitor F2 score) by lowering the threshold so nearly zero defective parts slip through.
- [ ] **B.** Maximize Precision by raising the threshold to `0.95` so inspectors never re-check a good part.
- [ ] **C.** Use Accuracy only, assuming 99.5% of manufactured parts are defect-free.
- [ ] **D.** Remove `predict_proba()` and keep only `y_pred = 0`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Safety-critical alerts have severe `FN` costs and low `FP` costs, so maximizing Recall (lowering the threshold) ensures defective parts are caught for quick inspection.
- **Option B (Incorrect):** Prioritizing Precision at `0.95` lets defective parts ship to aircraft customers.
- **Option C (Incorrect):** At 99.5% defect-free parts, predicting everything as `0` yields 99.5% accuracy while shipping 100% of defects.
- **Option D (Incorrect):** Hardcoding `0` catches zero defects.

</details>

---

### 49. Question

A data scientist trains a logistic regression model on a balanced dataset, gets `ROC-AUC = 0.42`, and notices that predictions at threshold `0.5` are worse than random guessing.

What does `ROC-AUC = 0.42` specifically indicate about the model's probability scores?

- [ ] **A.** The model has an inverted ranking—it tends to assign *higher* probabilities to actual negatives than to actual positives (perhaps due to inverted target labels or a bug).
- [ ] **B.** The model's Recall at `0.5` is exactly `0.42`.
- [ ] **C.** `42%` of the test set rows had missing values.
- [ ] **D.** Raising the threshold to `0.9` will raise `ROC-AUC` above `0.8`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** As noted in the Pre-Read AUC table, an AUC below `0.5` means the ranking is worse than random guessing (inverted), meaning flipping `1 - y_probs` would actually yield `AUC = 1 - 0.42 = 0.58`.
- **Option B (Incorrect):** ROC-AUC is the area under the full `TPR` vs. `FPR` curve, not Recall at `0.5`.
- **Option C (Incorrect):** ROC-AUC does not measure missing-value proportions.
- **Option D (Incorrect):** Changing the decision threshold moves along the existing ROC curve; it does not change `ROC-AUC`.

</details>

---

### 50. Question

Suppose two models are evaluated on a dataset with 1,000 test instances, and **Model A** has `Precision = 0.80, Recall = 0.20`, while **Model B** has `Precision = 0.50, Recall = 0.50`.

Which statements correctly compare Model A and Model B?

- [ ] **A.** Both models have the exact same arithmetic mean of Precision and Recall (`0.50`).
- [ ] **B.** Model B has a significantly higher F1 score (`0.50`) than Model A (`0.32`).
- [ ] **C.** Model A's F1 score is pulled down toward `0.20` because the harmonic mean penalizes the large gap between `0.80` and `0.20`.
- [ ] **D.** Model A has higher F1 score because `0.80 > 0.50`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `(0.80 + 0.20) / 2 = 0.50` and `(0.50 + 0.50) / 2 = 0.50`.
- **Option B (Correct):** Model B's `F1 = 2 × 0.50 × 0.50 / 1.00 = 0.50`, whereas Model A's `F1 = 2 × 0.80 × 0.20 / (0.80 + 0.20) = 0.32`.
- **Option C (Correct):** As demonstrated in the Notes (`P=80%, R=20% -> F1=32%`), the harmonic mean penalizes imbalance harshly.
- **Option D (Incorrect):** Model A's high precision cannot rescue its low recall in the harmonic mean (`0.32 < 0.50`).

</details>

---
### 51. Question

A hospital builds an automated **triage alert system** (`1 = sepsis risk`, `0 = stable`). On a test batch of 500 patients, 50 actually develop sepsis. The model flags 150 patients, catching 48 of the 50 sepsis patients.

Which evaluation statement best describes this triage model's suitability?

- [ ] **A.** With `Recall = 48/50 = 96%` and `Precision = 48/150 = 32%`, it catches almost all sepsis cases while triggering manageable extra screenings (`FP = 102`), fitting a high-recall medical screening profile.
- [ ] **B.** Because `Precision = 32%` is below `50%`, the model is strictly worse than random guessing (`ROC-AUC < 0.5`).
- [ ] **C.** Its `Accuracy = 79.2%` proves the model is unusable in healthcare.
- [ ] **D.** Raising the decision threshold to `0.95` will automatically raise Recall to `100%`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In life-threatening screening like sepsis or cancer, catching 96% of actual positive cases (`Recall = 0.96`) is prioritized over high precision, because follow-up clinical checks for `FP = 102` are safe compared to missing fatal cases (`FN = 2`).
- **Option B (Incorrect):** With 10% base prevalence (`50/500`), `32%` precision is more than 3× better than random precision (`10%`), and says nothing about `ROC-AUC < 0.5`.
- **Option C (Incorrect):** Accuracy `(48 + 348)/500 = 79.2%` is depressed precisely because the threshold was tuned for high recall (`FP = 102`).
- **Option D (Incorrect):** Raising the threshold reduces positive predictions, lowering Recall rather than raising it to `100%`.

</details>

---

### 52. Question

A student notices that in `precision_recall.md`, an example says: *"Suppose a disease detection model identifies 90 patients as having a disease. Out of these, 80 actually have the disease."*

Which metric directly measures how reliable those 90 positive predictions are?

- [ ] **A.** Recall (`80 / total actual sick`)
- [ ] **B.** Precision (`80 / 90 = 88.9%`)
- [ ] **C.** Specificity (`TN / (TN + 10)`)
- [ ] **D.** Accuracy (`(80 + TN) / total`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Recall asks "of all actual sick patients, how many did we find?", which cannot even be calculated without knowing `FN`.
- **Option B (Correct):** Directly from `precision_recall.md`, Precision measures how trustworthy the 90 positive predictions are: `TP / (TP + FP) = 80 / 90 ≈ 0.8889`.
- **Option C (Incorrect):** Specificity requires `TN`, which is not given, and measures negative-class accuracy.
- **Option D (Incorrect):** Accuracy requires `TN` and `FN` and does not isolate reliability of positive predictions.

</details>

---

### 53. Question

Consider a binary classifier whose predicted probabilities for all test observations are identical (`y_probs = [0.4, 0.4, 0.4, 0.4, 0.4, 0.4]`) on a balanced test set (`y_test = [0, 0, 0, 1, 1, 1]`).

Which outcomes occur when evaluating this constant-probability model?

- [ ] **A.** At the default `0.5` cutoff, all predictions are `0`, giving `Accuracy = 0.50`, `Recall = 0.00`, and `Precision = 0.00` (with `zero_division=0`).
- [ ] **B.** If the threshold is lowered from `0.5` to `0.3`, all predictions jump simultaneously to `1`, flipping `Recall` from `0.0` to `1.0` and `Precision` to `0.50`.
- [ ] **C.** `roc_auc_score(y_test, y_probs)` equals `0.50` because every sample ties in rank.
- [ ] **D.** Changing the threshold to `0.45` yields `F1 = 1.0`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Every `0.4 < 0.5`, so `y_pred = [0,0,0,0,0,0]`, catching 0 positives (`Recall=0`, `Precision=0` with `zero_division=0`) and 3 negatives (`Accuracy = 3/6 = 0.50`).
- **Option B (Correct):** At `t = 0.3`, every `0.4 >= 0.3`, so `y_pred = [1,1,1,1,1,1]`, yielding `TP=3, FP=3, FN=0, TN=0 -> Recall = 1.0, Precision = 3/6 = 0.50`.
- **Option C (Correct):** Constant probabilities carry zero discriminative ranking power, giving `ROC-AUC = 0.50`.
- **Option D (Incorrect):** At `0.45`, all probabilities (`0.4`) are still below `0.45`, so all predictions remain `0` (`F1 = 0.0`).

</details>

---

### 54. Question

A classifier evaluates two candidate thresholds on the same validation set of 200 samples (`40` actual positives, `160` actual negatives):
- Threshold `0.4`: `TP = 32`, `FP = 48`, `TN = 112`, `FN = 8`
- Threshold `0.6`: `TP = 24`, `FP = 16`, `TN = 144`, `FN = 16`

Which statements about shifting from `0.4` to `0.6` are true?

- [ ] **A.** Precision increases from `0.40` (`32/80`) to `0.60` (`24/40`).
- [ ] **B.** Recall decreases from `0.80` (`32/40`) to `0.60` (`24/40`).
- [ ] **C.** Overall Accuracy increases from `0.72` (`144/200`) to `0.84` (`168/200`).
- [ ] **D.** F1 score decreases because `0.60` is lower than `0.5333`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** At `0.4`, `Precision = 32 / (32 + 48) = 0.40`; at `0.6`, `Precision = 24 / (24 + 16) = 0.60`.
- **Option B (Correct):** At `0.4`, `Recall = 32 / 40 = 0.80`; at `0.6`, `Recall = 24 / 40 = 0.60`.
- **Option C (Correct):** At `0.4`, `Accuracy = (32 + 112) / 200 = 0.72`; at `0.6`, `Accuracy = (24 + 144) / 200 = 0.84`.
- **Option D (Incorrect):** At `0.4`, `F1 = 2 × 0.40 × 0.80 / (0.40 + 0.80) = 0.5333`; at `0.6`, `Precision = Recall = 0.60`, so `F1 = 0.60`, which *increased* from `0.5333` to `0.60`!

</details>

---

### 55. Question

Suppose a data scientist reverses the class labels by mistake (`0 = fraud`, `1 = genuine`) before calling `precision_score(y_test, y_pred)` and `recall_score(y_test, y_pred)` without setting `pos_label`.

What goes wrong when the label meaning is flipped without updating `pos_label`?

- [ ] **A.** Scikit-learn's `precision_score` and `recall_score` default to `pos_label=1`, so they now report precision and recall for *genuine* transactions instead of *fraud* transactions.
- [ ] **B.** Because genuine transactions are the 95% majority, precision and recall on class `1` look deceptively high even if fraud detection (`0`) is terrible.
- [ ] **C.** Overall Accuracy changes dramatically when `0` and `1` are swapped.
- [ ] **D.** `confusion_matrix` refuses to run when `0` is the minority class.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** By default, `precision_score`, `recall_score`, and `f1_score` evaluate `pos_label=1`. Flipping `0` and `1` makes `1` represent genuine transactions.
- **Option B (Correct):** Majority-class precision and recall remain high even if the minority class (`0`) is mostly missed; inspecting per-class rows in `classification_report` catches this immediately.
- **Option C (Incorrect):** Swapping `0` and `1` in both `y_test` and `y_pred` merely swaps `TP` with `TN` and `FP` with `FN`, leaving `(TP + TN) / N` (Accuracy) unchanged.
- **Option D (Incorrect):** `confusion_matrix` computes counts for whatever labels exist regardless of class imbalance.

</details>

---

### 56. Question

In the Pre-Read, a loan-approval classifier (`0 = rejected`, `1 = approved`) yields `ROC-AUC = 0.7568`, `Accuracy = 0.7000`, `Precision = 0.7209`, `Recall = 0.8378`, `F1 = 0.7750` at the default `0.5` cutoff.

If a bank decides that approving a risky borrower (`FP`) costs 4× more than rejecting a qualified borrower (`FN`), what concrete adjustment should it make?

- [ ] **A.** Raise the approval probability threshold above `0.5` (e.g., toward `0.7`), trading lower Recall for higher Precision (`0.8261`).
- [ ] **B.** Lower the approval probability threshold to `0.3` to push Recall to `1.0000`.
- [ ] **C.** Remove `credit_score` from `X_test` before calling `predict_proba()`.
- [ ] **D.** Switch from `predict_proba()` to `model.score()` so thresholds are ignored.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** When `FP` (approving an applicant who should be rejected) is 4× costlier than `FN`, raising the threshold enforces stricter approval standards, cutting `FP` and boosting Precision.
- **Option B (Incorrect):** Lowering to `0.3` increases `FP` (bad approvals), worsening the bank's costliest error.
- **Option C (Incorrect):** Dropping a trained feature from `X_test` raises a feature-count mismatch error at inference.
- **Option D (Incorrect):** `model.score()` returns Accuracy at the fixed `0.5` threshold, offering no cost-based control.

</details>

---

### 57. Question

A teammate claims: *"If a binary classifier has `Accuracy = 92%` on an imbalanced fraud dataset (`90%` genuine, `10%` fraud), it must be outperforming a dummy majority-class baseline."*

How should you evaluate this claim?

- [ ] **A.** Acknowledge `92% > 90%`, so it beats the dummy baseline in accuracy, *yet* verify its Recall, Precision, F1, and confusion matrix because even `92%` accuracy can hide poor fraud recall (for instance, `TN=900, FP=0, TP=20, FN=80` gives `92%` accuracy with only `20%` fraud recall).
- [ ] **B.** Reject the claim immediately because `92%` is impossible when genuine transactions are `90%`.
- [ ] **C.** Conclude that `ROC-AUC` must be `0.92`.
- [ ] **D.** Confirm that `Recall` on fraud must be at least `92%`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** A dummy all-zero classifier scores `90%` accuracy (`TN=900, FN=100`). Scoring `92%` only guarantees `20` more correct predictions—if `TP=20, FN=80, TN=900, FP=0`, fraud recall is a weak `20%`. Confusion matrix metrics are still essential.
- **Option B (Incorrect):** Accuracy above `90%` is completely possible when the model gets most negatives and some positives right.
- **Option C (Incorrect):** Accuracy `0.92` does not imply `ROC-AUC = 0.92`.
- **Option D (Incorrect):** Overall accuracy of `92%` can occur alongside `20%` recall on the `10%` minority class.

</details>

---

### 58. Question

Look at what happens when two different models are evaluated on the **exact same** 100-patient cancer screening set (`20` sick, `80` healthy):
- Model 1: `TP = 18, FN = 2, FP = 18, TN = 62`
- Model 2: `TP = 18, FN = 2, FP = 40, TN = 40`

Which metrics are identical between Model 1 and Model 2, and which differ?

- [ ] **A.** Both models have the exact same **Recall** (`18/20 = 0.90`).
- [ ] **B.** Model 1 has higher **Precision** (`0.50` vs. `0.3103`), higher **F1**, and higher **Accuracy** (`0.80` vs. `0.58`).
- [ ] **C.** Model 1 has a lower **False Positive Rate** (`18/80 = 0.225` vs. `40/80 = 0.50`).
- [ ] **D.** Both models have the exact same **Precision** because `TP = 18` for both.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Both catch `18` out of `20` sick patients, so `Recall = 18/20 = 0.90` for both.
- **Option B (Correct):** Model 1's `Precision = 18/(18+18) = 0.50`, whereas Model 2's `Precision = 18/(18+40) = 18/58 ≈ 0.3103`. With equal Recall and higher Precision, Model 1 has higher F1, and higher Accuracy (`80/100` vs. `58/100`).
- **Option C (Correct):** Model 1 has `FPR = 18/80 = 0.225`, while Model 2 has `FPR = 40/80 = 0.50`.
- **Option D (Incorrect):** Equal `TP` does not yield equal Precision when `FP` differs (`18` vs. `40`).

</details>

---

### 59. Question

Why can raising a classifier's threshold *occasionally* cause a tiny local drop in Precision on a small test set, even though the broad trend is Precision increasing with threshold?

- [ ] **A.** If the sample(s) whose probability sits just below the higher threshold happen to be True Positives (`TP`) while a False Positive (`FP`) has an even higher probability above the new threshold, removing a `TP` shrinks `TP / (TP + FP)`.
- [ ] **B.** Because Recall always rises when the threshold increases.
- [ ] **C.** Because `predict_proba()` changes randomly on every threshold iteration.
- [ ] **D.** Precision is strictly non-decreasing mathematically with threshold in every finite dataset without exception.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Unlike Recall (which is strictly monotonic non-increasing as threshold increases), Precision `TP / (TP + FP)` can dip locally whenever an eliminated positive prediction is a `TP` while remaining higher-scored predictions still contain `FP`s.
- **Option B (Incorrect):** Recall never rises when threshold increases; it only decreases or stays flat.
- **Option C (Incorrect):** `predict_proba()` outputs are deterministic once the model is fitted.
- **Option D (Incorrect):** Recall is strictly monotonic with threshold, whereas Precision is only *generally* increasing (hence the Notes' wording: *"Precision generally rises as the cutoff increases"*).

</details>

---

### 60. Question

A data scientist trains a logistic regression classifier and observes:
- `train accuracy = 0.99`, `test accuracy = 0.98`
- On the test set, `class 0 support = 980`, `class 1 support = 20`, and `class 1 recall = 0.00`.

What is the most accurate diagnosis of this model?

- [ ] **A.** The model is simply predicting the majority class (`0`), achieving `98%` test accuracy while completely failing to detect class `1`.
- [ ] **B.** The model has `0` False Negatives on class `1`.
- [ ] **C.** The model is ideal for rare disease diagnosis because `98%` accuracy exceeds `95%`.
- [ ] **D.** In `classification_report`, `weighted avg` recall will be `0.98`, masking the `0.00` recall on class `1`, whereas `macro avg` recall will drop to `0.50`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, D**

#### Explanations:
- **Option A (Correct):** `class 1 recall = 0.00` means `TP = 0` and `FN = 20`. Since total test accuracy is `0.98 = 980 / 1000`, `TN = 980` and `FP = 0`—it predicted `0` for every test instance!
- **Option B (Incorrect):** All 20 actual class `1` samples were missed (`FN = 20`).
- **Option C (Incorrect):** Catching zero sick patients (`Recall = 0`) makes it useless for disease diagnosis.
- **Option D (Correct):** Weighted recall equals overall accuracy (`(980×1.0 + 20×0.0)/1000 = 0.98`), whereas macro recall is `(1.0 + 0.0)/2 = 0.50`, immediately flagging the collapse.

</details>

---

### 61. Question

An insurance company trains a **claim fraud detector** (`1 = fraudulent claim`, `0 = genuine claim`). After fitting `LogisticRegression`, they want to pick a deployment threshold that maximizes business savings rather than blindly accepting `0.5`.

Which workflow correctly implements cost-aware threshold selection?

- [ ] **A.** Compute `y_probs = model.predict_proba(X_val)[:, 1]`, evaluate `(y_probs >= t).astype(int)` across candidate thresholds `t`, compute `FP` and `FN` at each `t`, and pick the `t` minimizing `FP × cost_fp + FN × cost_fn`.
- [ ] **B.** Fit a separate `LogisticRegression` model for every threshold `t` using `y_test`.
- [ ] **C.** Pick the threshold `t` that maximizes `TN` regardless of `FN`.
- [ ] **D.** Use `roc_auc_score` at each threshold `t` after thresholding `y_probs` to `0/1` to pick the highest accuracy.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Threshold optimization takes the continuous probabilities `predict_proba()[:, 1]`, sweeps candidate cutoffs `t`, tracks the resulting confusion matrix counts `(FP, FN)`, and selects the cutoff minimizing expected error cost `FP × cost_fp + FN × cost_fn`.
- **Option B (Incorrect):** You never refit on `y_test` or refit per threshold—thresholding only converts already-predicted probabilities.
- **Option C (Incorrect):** Maximizing `TN` alone corresponds to setting `t = 1.0` (`FP = 0`), ignoring massive `FN` fraud losses.
- **Option D (Incorrect):** `roc_auc_score` is designed for continuous scores across all thresholds, not selecting a single threshold's accuracy.

</details>

---

### 62. Question

A classifier produces `Precision = 0.50` and `Recall = 0.50` on a test set. A colleague claims: *"Since Precision and Recall are equal, False Positives and False Negatives must both be zero."*

Why is the colleague's claim false?

- [ ] **A.** `Precision = Recall` (with `TP > 0`) only implies `FP = FN`, not that `FP = FN = 0`. For example, `TP = 3, FP = 3, FN = 3` gives `Precision = 0.50` and `Recall = 0.50`.
- [ ] **B.** `Precision = Recall` implies `TP = TN`, not `FP = FN = 0`.
- [ ] **C.** Whenever `FP = FN`, `Precision` and `Recall` must both equal `1.0`.
- [ ] **D.** `Precision` can never equal `Recall` unless `Accuracy = 1.0`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `TP / (TP + FP) = TP / (TP + FN)` cancels `TP` (when `TP > 0`) to yield `FP = FN`. As seen in `precision_recall.md` (`TP=3, FP=1, FN=1, TN=3 -> P=0.75, R=0.75`), `FP` and `FN` only have to be equal, not zero.
- **Option B (Incorrect):** Neither Precision nor Recall depends on `TN`.
- **Option C (Incorrect):** When `FP = FN > 0`, `Precision = Recall < 1.0`.
- **Option D (Incorrect):** `precision_recall.md` explicitly shows `Precision = 0.75, Recall = 0.75` while `Accuracy = 0.75 < 1.0`.

</details>

---

### 63. Question

Which real-world pairing from the Course Notes & Video Summary matches each domain to the **primary risk and metric priority**?

- [ ] **A.** Cancer screening -> High False Negative risk (missed patient) -> Prioritize **Recall**.
- [ ] **B.** Email spam filtering -> High False Positive risk (lost important email) -> Prioritize **Precision**.
- [ ] **C.** Fraud detection -> Meaningful risk for both False Positives (customer friction) and False Negatives (financial loss) -> Balance both using **F1 score** / threshold tuning.
- [ ] **D.** Disease diagnosis -> High False Positive risk (patient monitored) -> Prioritize **Precision** and ignore missed cases.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Missing a cancer case (`FN`) is potentially fatal, so Recall is paramount.
- **Option B (Correct):** Sending an important email to spam (`FP`) is costly, so Precision is prioritized.
- **Option C (Correct):** Fraud detection balances customer inconvenience (`FP`) against direct monetary loss (`FN`).
- **Option D (Incorrect):** As explicitly tabulated in `video_summary.md`, disease diagnosis has *low* FP risk (patient monitored) and *high* FN risk (undiagnosed disease), so it prioritizes **Recall**, not Precision.

</details>

---

### 64. Question

Suppose you build a classifier for **loan default** (`1 = defaults`, `0 = pays back`) and test it on 200 customers (`20` actual defaults, `180` safe). If you set the cutoff to `0.0` (`y_probs >= 0.0`), what happens to all four confusion matrix counts?

- [ ] **A.** `TP = 20, FP = 180, FN = 0, TN = 0` (`Recall = 1.0`, `FPR = 1.0`).
- [ ] **B.** `TP = 0, FP = 0, FN = 20, TN = 180` (`Recall = 0.0`, `FPR = 0.0`).
- [ ] **C.** `TP = 20, FP = 0, FN = 0, TN = 180` (`Accuracy = 1.0`).
- [ ] **D.** `TP = 0, FP = 180, FN = 20, TN = 0`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Because every predicted probability is `>= 0.0`, every customer is predicted positive (`1`). All 20 actual defaulters become `TP = 20` (`FN = 0`), and all 180 safe customers become `FP = 180` (`TN = 0`), corresponding to the `(FPR=1.0, TPR=1.0)` corner of the ROC curve.
- **Option B (Incorrect):** That occurs when the cutoff is strictly above all probabilities (e.g., `thresh=inf` or `1.01`).
- **Option C (Incorrect):** A cutoff of `0.0` does not magically eliminate all errors.
- **Option D (Incorrect):** Actual defaulters predicted positive are `TP = 20`, not `FN = 20`.

</details>

---

### 65. Question

A classmate observes that in `Classification Metrics.ipynb`, the test set has only 7 samples (`5` legitimate, `2` fraud) and all 5 `threshold` values `[0.1, 0.3, 0.5, 0.7, 0.9]` print `precision=1.000, recall=1.000`.

Why did precision and recall not visibly trade off across `[0.1, 0.3, 0.5, 0.7, 0.9]` in that specific notebook run?

- [ ] **A.** Because `probs` on those 7 test samples were cleanly separated near `0.000001` (for the 5 legitimate rows) and `1.000000` (for the 2 fraud rows), so no sample fell between `0.1` and `0.9`.
- [ ] **B.** Because `precision_score` ignores thresholds when `test_size=0.2`.
- [ ] **C.** Because `LogisticRegression` only produces `0.0` and `1.0` probabilities on any dataset.
- [ ] **D.** Because `(probs >= t).astype(int)` always returns `y_test`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Cell 14 of `Classification Metrics.ipynb` outputs `probs = array([1.729e-06, 1.064e-06, 1.208e-06, 1.0, 9.782e-07, 1.0, 8.803e-07])`. Since every negative probability is `< 0.1` and every positive probability is `> 0.9`, sweeping `t` between `0.1` and `0.9` produces identical `1.0` predictions.
- **Option B (Incorrect):** `precision_score` evaluates whatever binary vector `preds_at_t` is passed in.
- **Option C (Incorrect):** Logistic regression outputs continuous probabilities in `(0, 1)`; they only approached `0` and `1` here due to extreme separation on a tiny 35-row dataset.
- **Option D (Incorrect):** `(probs >= t).astype(int)` converts probabilities using cutoff `t`, never reading `y_test`.

</details>

---

### 66. Question

If a binary dataset has **zero positive samples predicted (`TP + FP = 0`)** at a high threshold `0.95`, which statements hold true?

- [ ] **A.** `Recall` equals `0.0` (assuming at least one actual positive exists in `y_test`).
- [ ] **B.** `FPR` (`FP / (FP + TN)`) equals `0.0` (assuming at least one actual negative exists in `y_test`).
- [ ] **C.** `Precision` has a zero denominator (`0 / 0`), requiring `zero_division=0` (or default warning handling) in `precision_score`.
- [ ] **D.** `Accuracy` equals `1.0` automatically.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `TP = 0` means `Recall = 0 / (0 + FN) = 0.0`.
- **Option B (Correct):** `FP = 0` means `FPR = 0 / (0 + TN) = 0.0`.
- **Option C (Correct):** `Precision = TP / (TP + FP) = 0 / 0`, which triggers `zero_division` handling in scikit-learn.
- **Option D (Incorrect):** Accuracy equals `TN / (TN + FN)`, which is `1.0` only if there are zero actual positives (`FN = 0`).

</details>

---

### 67. Question

Suppose Model A has `ROC-AUC = 0.85` and Model B has `ROC-AUC = 0.85` on the same imbalanced test set (`1%` positive). Model A places most errors among the top-ranked positive predictions, while Model B achieves very high precision in its top 5% highest-probability predictions.

Which metric helps distinguish Model A and Model B's performance on the rare positive class better than ROC-AUC alone?

- [ ] **A.** Comparing their **Precision-Recall curves** (and PR-AUC / F1 across thresholds), because Precision directly reflects false positives relative to true positives in the top-scored positive predictions.
- [ ] **B.** Computing `Accuracy` at threshold `0.5` only, because `99%` negatives dominate it.
- [ ] **C.** Checking `train_test_split` `random_state`.
- [ ] **D.** Computing `TN / Total` because `TN` captures minority precision.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Two models with identical `ROC-AUC` can behave very differently in the high-confidence positive tail; the Precision-Recall curve exposes differences in early false positives (`FP` vs `TP`).
- **Option B (Incorrect):** Accuracy at `0.5` on `99%` negative data is dominated by `TN` and obscures minority performance.
- **Option C (Incorrect):** `random_state` only controls data splitting, not ranking quality between two trained models.
- **Option D (Incorrect):** `TN / Total` measures true negatives over all samples, not minority precision.

</details>

---

### 68. Question

Why does the Course Notes say *"True negatives usually have no business value"* when comparing Accuracy against Precision and Recall?

- [ ] **A.** Because in operational use cases (fraud, cancer, spam), correctly leaving a routine safe case alone (genuine transaction, healthy patient, normal inbox email) is the baseline expectation, whereas catching threats (`TP`) and avoiding false alarms (`FP`) or missed threats (`FN`) drive real business impact.
- [ ] **B.** Because `confusion_matrix` omits `TN` from its output array.
- [ ] **C.** Because `TN` is mathematically impossible to count in binary classification.
- [ ] **D.** Because `TN` is subtracted from `TP` when computing F1 score.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** As stated in the Notes and `video_summary.md`, correctly classifying abundant normal cases (`TN`) rarely creates special value on its own—yet Accuracy places `TN` right in the numerator, letting routine negatives dominate the metric.
- **Option B (Incorrect):** `confusion_matrix` always includes `TN` in `[0, 0]`.
- **Option C (Incorrect):** `TN` is straightforward to count (`actual=0, pred=0`).
- **Option D (Incorrect):** F1 score never uses `TN` (neither added nor subtracted).

</details>

---

### 69. Question

A team evaluates a loan-default model on 500 validation applicants and finds that **Precision = 0.80** and **Recall = 0.40** at cutoff `0.5`.

What happens if the team instead wants Precision and Recall to meet near an F1-maximizing balance point?

- [ ] **A.** They should test lower cutoffs below `0.5` (e.g., `0.4`, `0.3`) to increase Recall toward Precision, monitoring where F1 peaks.
- [ ] **B.** They should raise the cutoff above `0.5` (e.g., `0.8`) to push Recall up to `0.80`.
- [ ] **C.** They should keep `0.5` because F1 is mathematically guaranteed to peak at `0.5` for every model.
- [ ] **D.** They should drop `y_test` positives until Recall reaches `0.80`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Currently Precision (`0.80`) is much higher than Recall (`0.40`). Lowering the cutoff increases positive predictions, raising Recall and lowering Precision toward their intersection where F1 typically peaks.
- **Option B (Incorrect):** Raising the cutoff reduces Recall even further below `0.40`.
- **Option C (Incorrect):** As shown in the Notes (where the crossing landed near `0.3–0.4`), F1 does not have to peak at `0.5`.
- **Option D (Incorrect):** Deleting real test samples falsifies evaluation and does not tune the classifier.

</details>

---

### 70. Question

In `Classification Metrics.ipynb`, why did the instructor examine `df["is_fraud"].value_counts(normalize=True)` in the very first cell before fitting `LogisticRegression`?

- [ ] **A.** To inspect the class balance (`77.14%` genuine vs. `22.86%` fraud) so they know right away whether Accuracy alone could be misleading.
- [ ] **B.** To normalize the numeric `amount` feature to zero mean and unit variance.
- [ ] **C.** To compute the ROC-AUC score of the raw data before modeling.
- [ ] **D.** To remove all fraudulent transactions before splitting into train and test.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Checking `value_counts(normalize=True)` immediately reveals the class proportions (`0.771429` vs. `0.228571`), establishing the majority-class accuracy baseline (`~77.1%`) and signaling that precision, recall, and F1 are needed.
- **Option B (Incorrect):** `value_counts(normalize=True)` computes relative class frequencies on `is_fraud`, not feature scaling on `amount`.
- **Option C (Incorrect):** ROC-AUC requires model scores (`y_probs`), not raw target counts.
- **Option D (Incorrect):** Fraud rows are the target minority class we need to predict, never removed before modeling.

</details>

---

### 71. Question

Examine Cells 0–2 of `Classification Metrics.ipynb` and their exact outputs:

```python
import pandas as pd
df = pd.read_csv("transactions.csv")
print(df["is_fraud"].value_counts())
print(df["is_fraud"].value_counts(normalize=True))
```

```rust
is_fraud
0    27
1     8
Name: count, dtype: int64
is_fraud
0    0.771429
1    0.228571
Name: proportion, dtype: float64
```

Which statements about `transactions.csv` are directly confirmed by Cells 0–2?

- [ ] **A.** The dataset contains `35` rows and `5` columns (`transaction_id`, `amount`, `merchant_category`, `hour_of_day`, `is_fraud`).
- [ ] **B.** `merchant_category` has dtype `object`, while the other four columns are `int64`.
- [ ] **C.** Out of `35` transactions, `8` are fraudulent (`~22.86%`) and `27` are genuine (`~77.14%`).
- [ ] **D.** All `5` columns are passed directly into `LogisticRegression` as `X` in Cell 5.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `df.info()` in Cell 1 shows `RangeIndex: 35 entries` and `Data columns (total 5 columns)`.
- **Option B (Correct):** `df.info()` reports `dtypes: int64(4), object(1)`, with `merchant_category` as `object`.
- **Option C (Correct):** `value_counts()` shows `27` (`0`) and `8` (`1`), whose proportions are `27/35 = 0.771429` and `8/35 = 0.228571`.
- **Option D (Incorrect):** Cell 5 selects only two numeric columns: `X = df[["amount", "hour_of_day"]]`.

</details>

---

### 72. Question

Inspect Cell 5 and Cell 6 of `Classification Metrics.ipynb`:

```python
X = df[["amount", "hour_of_day"]]
y = df["is_fraud"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=4)
model = LogisticRegression()
model.fit(X_train, y_train)
y_pred = model.predict(X_test)
cm = confusion_matrix(y_test, y_pred)
print(cm)
```

```rust
[[5 0]
 [0 2]]
```

What does this output reveal about the test set and predictions?

- [ ] **A.** `X_test` has `7` rows (`20%` of `35`): `5` genuine (`0`) and `2` fraud (`1`).
- [ ] **B.** The model made `0` False Positives and `0` False Negatives (`TN=5, TP=2`).
- [ ] **C.** `precision_score(y_test, y_pred)`, `recall_score(y_test, y_pred)`, and `f1_score(y_test, y_pred)` all equal `1.0`.
- [ ] **D.** `cm[0, 1]` equals `5` because there are `5` fraud predictions.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `5 + 0 + 0 + 2 = 7` test samples (`35 × 0.2 = 7`), matching Cell 6 `y_test.value_counts()`: `0 -> 5, 1 -> 2`.
- **Option B (Correct):** In scikit-learn's `[[TN, FP], [FN, TP]]` layout, `FP = cm[0,1] = 0` and `FN = cm[1,0] = 0`.
- **Option C (Correct):** Cell 9 confirms `Precision: 1.0`, `Recall: 1.0`, `F1 Score: 1.0`.
- **Option D (Incorrect):** `cm[0, 1]` is `0` (`FP`), while `5` sits at `cm[0, 0]` (`TN`).

</details>

---

### 73. Question

Look at Cell 7 of `Classification Metrics.ipynb`:

```python
ConfusionMatrixDisplay(confusion_matrix=cm, display_labels=["Legitimate", "Fraud"]).plot()
plt.show()
```

Why is `display_labels=["Legitimate", "Fraud"]` passed in that exact order?

- [ ] **A.** Because `cm` rows/columns follow ascending target label order `[0, 1]`, so index `0` corresponds to `"Legitimate"` and index `1` corresponds to `"Fraud"`.
- [ ] **B.** Because `ConfusionMatrixDisplay` always places positive class `1` first and negative class `0` second.
- [ ] **C.** Because `display_labels` sorts strings alphabetically, putting `"Fraud"` at index `0`.
- [ ] **D.** Because `ConfusionMatrixDisplay` requires `y_probs` instead of `cm` if `display_labels` is omitted.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `confusion_matrix(y_test, y_pred)` orders labels ascending (`0`, then `1`), so `display_labels=["Legitimate", "Fraud"]` maps `0 -> "Legitimate"` and `1 -> "Fraud"` accurately on the plot axes.
- **Option B (Incorrect):** Scikit-learn orders `[0, 1]` by default, not `[1, 0]`.
- **Option C (Incorrect):** `display_labels` assigns labels in the positional order provided (`[0]` -> `"Legitimate"`, `[1]` -> `"Fraud"`), without alphabetical re-sorting.
- **Option D (Incorrect):** `ConfusionMatrixDisplay(confusion_matrix=cm)` works with `0` and `1` tick labels if `display_labels` is omitted.

</details>

---

### 74. Question

Look at Cell 16 of `Classification Metrics.ipynb`:

```python
from sklearn.metrics import precision_recall_curve
import matplotlib.pyplot as plt

precisions, recalls, thresholds = precision_recall_curve(y_test, probs)

plt.plot(thresholds, precisions[:-1], label="Precision")
plt.plot(thresholds, recalls[:-1], label="Recall")
plt.xlabel("Threshold")
plt.legend()
plt.show()
```

Why are `precisions[:-1]` and `recalls[:-1]` sliced with `[:-1]` when plotting against `thresholds`?

- [ ] **A.** Because `precision_recall_curve` returns arrays `precisions` and `recalls` of length `len(thresholds) + 1` (the final element corresponds to `precision=1.0, recall=0.0` with no matching threshold), so slicing `[:-1]` prevents a `ValueError` due to mismatched x/y array lengths in `plt.plot`.
- [ ] **B.** Because `thresholds` is always 1 element longer than `precisions`.
- [ ] **C.** Because the last element of `precisions` is always `NaN`.
- [ ] **D.** Because `[:-1]` reverses the array order to match descending thresholds.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In scikit-learn's `precision_recall_curve`, `len(precisions) == len(recalls) == len(thresholds) + 1`; the extra last point is `(precision=1.0, recall=0.0)` beyond the highest threshold. Slicing `[:-1]` aligns the lengths with `thresholds`.
- **Option B (Incorrect):** `thresholds` is 1 element *shorter* than `precisions` and `recalls`, not longer.
- **Option C (Incorrect):** The last element is `1.0` for `precisions` and `0.0` for `recalls`, never `NaN`.
- **Option D (Incorrect):** `[:-1]` drops the final element; `[::-1]` would reverse an array.

</details>

---

### 75. Question

Examine the Pre-Read code snippet in Section D:

```python
from sklearn.metrics import roc_curve, roc_auc_score

y_probs = model.predict_proba(X_test)[:, 1]
fpr, tpr, thresholds = roc_curve(y_test, y_probs)
auc = roc_auc_score(y_test, y_probs)
```

What does `[:, 1]` select from `model.predict_proba(X_test)`, and what error happens if `[:, 1]` is omitted?

- [ ] **A.** `[:, 1]` selects the predicted probabilities for the positive class (`1`), producing a 1D array of shape `(n_samples,)`; omitting it passes a 2D `(n_samples, 2)` array and raises a `ValueError` in `roc_curve` / `roc_auc_score` for binary classification.
- [ ] **B.** `[:, 1]` selects the predicted probabilities for the negative class (`0`).
- [ ] **C.** `[:, 1]` selects only row `1` of `X_test`.
- [ ] **D.** Omitting `[:, 1]` makes `roc_auc_score` automatically compute F1 score instead.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** For binary targets `[0, 1]`, `predict_proba(X_test)` returns a 2D array with column `0` = `P(y=0)` and column `1` = `P(y=1)`. Binary `roc_curve` and `roc_auc_score` expect the 1D positive-class probability vector `[:, 1]`.
- **Option B (Incorrect):** Column `0` (`[:, 0]`) holds `P(y=0)`, while column `1` (`[:, 1]`) holds `P(y=1)`.
- **Option C (Incorrect):** `:` selects all rows, and `1` selects column index `1`.
- **Option D (Incorrect):** Passing a 2D array for binary `y_test` raises `ValueError: y should be a 1d array` / shape mismatch, never computing F1.

</details>

---
### 76. Question

Examine the following code from `precision_recall.md` and predict what `confusion_matrix(y_true, y_pred).ravel()` returns:

```python
from sklearn.metrics import confusion_matrix

y_true = [1, 1, 1, 1, 0, 0, 0, 0]
y_pred = [1, 1, 1, 0, 1, 0, 0, 0]

tn, fp, fn, tp = confusion_matrix(y_true, y_pred).ravel()
print(tn, fp, fn, tp)
```

What exact four integers are printed?

- [ ] **A.** `3 1 1 3`
- [ ] **B.** `1 3 3 1`
- [ ] **C.** `4 0 0 4`
- [ ] **D.** `3 3 1 1`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Comparing element-by-element: `(0,0)` occurs 3 times (`TN=3`), `(0,1)` occurs 1 time (`FP=1`), `(1,0)` occurs 1 time (`FN=1`), and `(1,1)` occurs 3 times (`TP=3`), so `ravel()` outputs `3 1 1 3`.
- **Option B (Incorrect):** This swaps the diagonal (`3, 3`) with the off-diagonal errors (`1, 1`).
- **Option C (Incorrect):** Two samples were misclassified (indices `3` and `4`), so `FP` and `FN` cannot be `0`.
- **Option D (Incorrect):** `ravel()` returns `(tn, fp, fn, tp)`, not `(tn, tp, fp, fn)`.

</details>

---

### 77. Question

Inspect the Pre-Read snippet for unpacking a binary confusion matrix:

```python
from sklearn.metrics import confusion_matrix

cm = confusion_matrix(y_test, y_pred)
tn, fp, fn, tp = cm.ravel()
```

Suppose `y_test = [1, 1, 1, 1, 1]` and `y_pred = [1, 1, 1, 1, 1]` (only class `1` appears in both arrays).

What happens when `tn, fp, fn, tp = cm.ravel()` executes?

- [ ] **A.** It raises a `ValueError: not enough values to unpack (expected 4, got 1)` because `confusion_matrix` returns a `1×1` array `[[5]]` unless `labels=[0, 1]` is supplied.
- [ ] **B.** It unpacks `tn=0, fp=0, fn=0, tp=5` automatically.
- [ ] **C.** It unpacks `tn=5, fp=0, fn=0, tp=0`.
- [ ] **D.** It returns `None` without raising an exception.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** When only one unique label exists across `y_test` and `y_pred`, `confusion_matrix` outputs shape `(1, 1)` (`ravel()` has length 1), causing tuple unpacking into 4 variables to fail unless `labels=[0, 1]` is passed.
- **Option B (Incorrect):** Scikit-learn only pads missing class rows/columns with zeros if `labels=[0, 1]` is explicitly specified.
- **Option C (Incorrect):** It neither pads zeros nor places `5` in `tn`.
- **Option D (Incorrect):** `cm.ravel()` returns a 1-element NumPy array, triggering a Python `ValueError` on 4-target unpacking.

</details>

---

### 78. Question

Look at Cell 10 of `Classification Metrics.ipynb`:

```python
from sklearn.metrics import classification_report
print(classification_report(y_test, y_pred))
```

```rust
              precision    recall  f1-score   support

           0       1.00      1.00      1.00         5
           1       1.00      1.00      1.00         2

    accuracy                           1.00         7
   macro avg       1.00      1.00      1.00         7
weighted avg       1.00      1.00      1.00         7
```

Which statements accurately describe what this `classification_report` code and output show?

- [ ] **A.** Passing `y_test` before `y_pred` is required because the first argument is ground truth (`y_true`) and the second is predicted labels (`y_pred`).
- [ ] **B.** Class `0` (`Legitimate`) has support `5`, and Class `1` (`Fraud`) has support `2`, totaling `7` test observations.
- [ ] **C.** All metrics (`precision`, `recall`, `f1-score`, `accuracy`) are `1.00` because `cm` was `[[5, 0], [0, 2]]`.
- [ ] **D.** The `support` value `7` in the `accuracy` row means 7% accuracy.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** All scikit-learn classification metrics follow the signature `(y_true, y_pred)`.
- **Option B (Correct):** `support` counts actual occurrences in `y_test`: 5 rows of class `0` and 2 rows of class `1`.
- **Option C (Correct):** Zero errors (`FP=0, FN=0`) yield `1.00` across every row and average.
- **Option D (Incorrect):** `7` is the total number of samples evaluated (`5 + 2`), while `1.00` is the accuracy.

</details>

---

### 79. Question

A student tries to run `classification_report(y_test, y_probs)` where `y_probs = model.predict_proba(X_test)[:, 1]` contains continuous floats like `[0.12, 0.87, 0.45]`.

What happens when continuous probabilities are passed to `classification_report`, `confusion_matrix`, or `precision_score`?

- [ ] **A.** Scikit-learn raises `ValueError: Classification metrics can't handle a mix of binary and continuous targets`.
- [ ] **B.** Scikit-learn automatically rounds `y_probs` at `0.5` and prints the report normally.
- [ ] **C.** Scikit-learn computes `ROC-AUC` instead of `precision` and `recall`.
- [ ] **D.** Scikit-learn treats every unique float as a separate discrete class label without error.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Label-based metrics (`confusion_matrix`, `precision_score`, `recall_score`, `f1_score`, `classification_report`) require discrete binary/class predictions (e.g., `(y_probs >= t).astype(int)`), raising a `ValueError` on continuous probabilities.
- **Option B (Incorrect):** Unlike `model.predict()`, metric functions never threshold probabilities automatically.
- **Option C (Incorrect):** `classification_report` never switches to `ROC-AUC`.
- **Option D (Incorrect):** Scikit-learn explicitly detects continuous vs. binary target types and rejects continuous `y_pred`.

</details>

---

### 80. Question

Examine the threshold-sweeping loop from the Pre-Read (Section E) and Cell 15 of `Classification Metrics.ipynb`:

```python
for t in [0.3, 0.5, 0.7]:
    preds_t = (y_probs >= t).astype(int)
    p_t = precision_score(y_test, preds_t, zero_division=0)
    r_t = recall_score(y_test, preds_t, zero_division=0)
    print(f"threshold={t}: precision={p_t:.4f} recall={r_t:.4f}")
```

What does `(y_probs >= t).astype(int)` produce when `y_probs = np.array([0.29, 0.30, 0.50, 0.69, 0.70])` and `t = 0.5`?

- [ ] **A.** `array([0, 0, 1, 1, 1])`
- [ ] **B.** `array([0, 0, 0, 1, 1])`
- [ ] **C.** `array([False, False, True, True, True])`
- [ ] **D.** `array([1, 1, 1, 0, 0])`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Because `>=` is inclusive, `0.50 >= 0.5` evaluates to `True`, and `.astype(int)` converts `[False, False, True, True, True]` into `array([0, 0, 1, 1, 1])`.
- **Option B (Incorrect):** `0.50 >= 0.5` is `True` (`1`), not `0` (strict `>` would give `0`).
- **Option C (Incorrect):** `.astype(int)` casts booleans to integers `0` and `1`.
- **Option D (Incorrect):** That inverts the inequality to `<=`.

</details>

---

### 81. Question

Look closely at Cell 5 of `Classification Metrics.ipynb`:

```python
X = df[["amount", "hour_of_day"]]
y = df["is_fraud"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=4)
```

Suppose a developer accidentally forgets to extract column `is_fraud` and instead writes `X = df[["amount", "hour_of_day", "is_fraud"]]`.

What bug would occur in the resulting pipeline?

- [ ] **A.** Target leakage: the model gets the ground-truth answer `is_fraud` inside its input features `X`, causing unrealistically perfect scores (`1.0`) that will fail in production where `is_fraud` is unknown at prediction time.
- [ ] **B.** `train_test_split` raises a `KeyError` because `y` cannot share a column name with `df`.
- [ ] **C.** `LogisticRegression` automatically ignores any column whose name matches `y`.
- [ ] **D.** `confusion_matrix` swaps `FP` and `FN` when `X` has 3 columns.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Including the target column `is_fraud` in `X` leaks the label into training and testing (`X_test`), yielding fake 100% performance that collapses in deployment.
- **Option B (Incorrect):** `train_test_split` happily splits any DataFrame `X` and Series `y` with matching row counts.
- **Option C (Incorrect):** `LogisticRegression` uses every numeric column present in `X` without inspecting column names against `y`.
- **Option D (Incorrect):** `confusion_matrix` depends only on `y_test` and `y_pred`, not on the column count of `X`.

</details>

---

### 82. Question

Inspect the `roc_curve` indexing loop from Pre-Read Section D:

```python
fpr, tpr, thresholds = roc_curve(y_test, y_probs)
for i in [0, len(thresholds)//4, len(thresholds)//2, -1]:
    print(f"thresh={thresholds[i]:.4f} fpr={fpr[i]:.4f} tpr={tpr[i]:.4f}")
```

```rust
thresh=inf fpr=0.0000 tpr=0.0000
thresh=0.6992 fpr=0.1739 tpr=0.5405
thresh=0.5712 fpr=0.4348 tpr=0.7568
thresh=0.0759 fpr=1.0000 tpr=1.0000
```

Which statements about `fpr`, `tpr`, and `thresholds` returned by `roc_curve` are correct?

- [ ] **A.** Unlike `precision_recall_curve`, `fpr`, `tpr`, and `thresholds` returned by `roc_curve` all have the exact same length (`26` here).
- [ ] **B.** `thresholds` are ordered from highest (`inf`) down to lowest (`0.0759`), so both `fpr` and `tpr` increase from `0.0000` to `1.0000` as index `i` increases.
- [ ] **C.** `thresholds[0]` is `inf` so that `(fpr[0], tpr[0])` anchors the ROC curve at `(0.0, 0.0)`.
- [ ] **D.** `thresholds[-1]` corresponds to predicting all samples as negative (`0`).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** In `roc_curve`, `len(fpr) == len(tpr) == len(thresholds)` (all `26` in the Pre-Read example).
- **Option B (Correct):** `roc_curve` sorts thresholds in descending order (`inf` down to `0.0759`), moving from `(0, 0)` up to `(1, 1)`.
- **Option C (Correct):** Prepending `inf` guarantees the curve starts cleanly at `(FPR=0, TPR=0)` when zero samples are predicted positive.
- **Option D (Incorrect):** `thresholds[-1] = 0.0759` is the lowest probability, predicting *all* samples positive (`FPR=1.0, TPR=1.0`).

</details>

---

### 83. Question

Look at Cell 11, Cell 13, and Cell 14 of `Classification Metrics.ipynb`:

```python
# Cell 11
y_pred
# array([0, 0, 0, 1, 0, 1, 0])

# Cell 13-14
probs = model.predict_proba(X_test)[:, 1]
# array([1.72900978e-06, 1.06430626e-06, 1.20788818e-06, 1.00000000e+00,
#        9.78215654e-07, 1.00000000e+00, 8.80303617e-07])
```

What would `model.predict_proba(X_test)[3]` (without `[:, 1]`) return for row index `3`?

- [ ] **A.** Approximately `[0.0, 1.0]` (`[P(class 0), P(class 1)]`), because `P(class 0) = 1 - P(class 1)` and `probs[3] ≈ 1.0`.
- [ ] **B.** Approximately `[1.0, 0.0]`, because class `1` is always stored in column `0`.
- [ ] **C.** A single scalar `1.0`.
- [ ] **D.** The integer label `1`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `predict_proba` returns a 2-column array `[P(y=0), P(y=1)]` whose entries sum to `1.0` per row. Since row `3` has `P(y=1) = 1.0`, `P(y=0) ≈ 0.0`.
- **Option B (Incorrect):** Column `0` is class `0` and column `1` is class `1` (matching `model.classes_ = [0, 1]`).
- **Option C (Incorrect):** Without `[:, 1]`, indexing row `3` returns a 1D array of length 2 (`[P(0), P(1)]`), not a scalar.
- **Option D (Incorrect):** `predict()` returns integers; `predict_proba()` returns float probabilities.

</details>

---

### 84. Question

Consider a binary test set with `y_test = np.array([0, 0, 1, 0, 1, 1])` and `y_probs = np.array([0.1, 0.4, 0.35, 0.2, 0.8, 0.9])`. You run:

```python
from sklearn.metrics import precision_recall_curve
precisions, recalls, thresholds = precision_recall_curve(y_test, y_probs)
```

What are the exact lengths of `precisions`, `recalls`, and `thresholds`?

- [ ] **A.** `len(precisions) = 7`, `len(recalls) = 7`, `len(thresholds) = 6`
- [ ] **B.** `len(precisions) = 6`, `len(recalls) = 6`, `len(thresholds) = 6`
- [ ] **C.** `len(precisions) = 7`, `len(recalls) = 7`, `len(thresholds) = 7`
- [ ] **D.** `len(precisions) = 6`, `len(recalls) = 6`, `len(thresholds) = 5`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** There are 6 unique probability values `[0.1, 0.2, 0.35, 0.4, 0.8, 0.9]`, so `thresholds` has length `6`, and `precisions` and `recalls` each have length `6 + 1 = 7` (with the extra endpoint `(1.0, 0.0)`).
- **Option B (Incorrect):** `precisions` and `recalls` always have 1 more element than `thresholds`.
- **Option C (Incorrect):** `thresholds` has 6 unique probabilities, not 7.
- **Option D (Incorrect):** Both counts are off by 1.

</details>

---

### 85. Question

Suppose a developer forgets `[:-1]` in Cell 16 of `Classification Metrics.ipynb` and runs:

```python
precisions, recalls, thresholds = precision_recall_curve(y_test, probs)
plt.plot(thresholds, precisions, label="Precision")
```

What error does Matplotlib raise?

- [ ] **A.** `ValueError: x and y must have same first dimension, but have shapes (n,) and (n+1,)`
- [ ] **B.** `KeyError: 'thresholds'`
- [ ] **C.** `TypeError: 'numpy.ndarray' object is not callable`
- [ ] **D.** No error; Matplotlib automatically drops the last element of `precisions`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Because `len(thresholds)` is `n` while `len(precisions)` is `n + 1`, `plt.plot(thresholds, precisions)` fails with a dimension mismatch `ValueError`.
- **Option B (Incorrect):** `thresholds` is a local NumPy array, not a dictionary key.
- **Option C (Incorrect):** Neither array is being called as a function.
- **Option D (Incorrect):** Matplotlib never silently truncates mismatched x and y arrays.

</details>

---

### 86. Question

Look at the manual vs. scikit-learn comparison in Pre-Read Section C:

```python
manual_prec = tp / (tp + fp)
manual_rec = tp / (tp + fn)
manual_f1 = 2 * manual_prec * manual_rec / (manual_prec + manual_rec)
```

For `TN=11, FP=12, FN=6, TP=31`, `manual_f1` prints `0.7749999999999999`, whereas `f1_score(y_test, y_pred)` prints `0.7750`.

Why is there a `1e-16` difference between `manual_f1` and `0.775`?

- [ ] **A.** Standard IEEE-754 floating-point rounding when dividing `31/43` and `31/37` before combining them (`0.775` is the exact mathematical value `62/80`).
- [ ] **B.** `f1_score` uses `TP + TN` in its denominator while `manual_f1` does not.
- [ ] **C.** `f1_score` rounds all answers to 3 decimal places internally.
- [ ] **D.** `manual_f1` uses `beta=2` instead of `beta=1`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Mathematically `2 × (31/43) × (31/37) / (31/43 + 31/37) = 62 / 80 = 0.775`. Intermediate float representation of `31/43` and `31/37` introduces a `1e-16` floating-point rounding difference.
- **Option B (Incorrect):** `f1_score` never uses `TN`.
- **Option C (Incorrect):** `f1_score` returns full double-precision float (`0.775`); the Pre-Read used `:.4f` when printing `f1`.
- **Option D (Incorrect):** `2 * P * R / (P + R)` is exact `F1` (`beta = 1`).

</details>

---

### 87. Question

Inspect the following code that compares `model.score(X_test, y_test)` with `accuracy_score(y_test, y_pred)` for a fitted `LogisticRegression` model:

```python
y_pred = model.predict(X_test)
s1 = model.score(X_test, y_test)
s2 = accuracy_score(y_test, y_pred)
```

Which statements about `s1` and `s2` are true?

- [ ] **A.** `s1` and `s2` are numerically identical (`s1 == s2`), because `LogisticRegression.score()` computes mean classification accuracy at the default `0.5` cutoff.
- [ ] **B.** Note the argument order difference: `model.score` takes `(X_test, y_test)`, whereas `accuracy_score` takes `(y_test, y_pred)`.
- [ ] **C.** `model.score(X_test, y_test)` returns `ROC-AUC` for `LogisticRegression`.
- [ ] **D.** `model.score(X_test, y_test)` returns `F1` score whenever `y_test` is imbalanced.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** As referenced in Pre-Read Section A, `LogisticRegression.score(X_test, y_test)` calls `predict(X_test)` internally and returns accuracy (`accuracy_score(y_test, y_pred)`).
- **Option B (Correct):** Estimators' `.score(X, y)` takes features and true labels, whereas `sklearn.metrics` functions take `(y_true, y_pred)`.
- **Option C (Incorrect):** `LogisticRegression.score()` returns accuracy, not `ROC-AUC`.
- **Option D (Incorrect):** `score()` does not inspect class imbalance or switch to `F1`.

</details>

---

### 88. Question

Trace the following Python snippet using `sklearn.metrics`:

```python
from sklearn.metrics import precision_score, recall_score, f1_score

y_true = [0, 0, 0, 0, 1, 1]
y_pred = [0, 0, 1, 1, 1, 0]

print(round(precision_score(y_true, y_pred), 4),
      round(recall_score(y_true, y_pred), 4),
      round(f1_score(y_true, y_pred), 4))
```

What exact output is printed?

- [ ] **A.** `0.3333 0.5 0.4`
- [ ] **B.** `0.5 0.3333 0.4`
- [ ] **C.** `0.3333 0.3333 0.3333`
- [ ] **D.** `0.5 0.5 0.5`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Counting pairs `(y_true, y_pred)`: `(0,0)` twice (`TN=2`), `(0,1)` twice (`FP=2`), `(1,1)` once (`TP=1`), `(1,0)` once (`FN=1`). Thus `Precision = 1/(1+2) = 1/3 ≈ 0.3333`, `Recall = 1/(1+1) = 0.5`, and `F1 = 2×(1/3)×(1/2) / (1/3 + 1/2) = (1/3) / (5/6) = 2/5 = 0.4`.
- **Option B (Incorrect):** This swaps Precision (`1/3`) and Recall (`1/2`).
- **Option C (Incorrect):** Recall is `1/2 = 0.5`, not `0.3333`.
- **Option D (Incorrect):** Precision is `1/3`, not `0.5`.

</details>

---

### 89. Question

Consider a confusion matrix `cm = np.array([[45, 5], [10, 40]])` generated by `confusion_matrix(y_test, y_pred)`.

Which expressions correctly compute **False Positive Rate** (`FPR`) and **Specificity** from `cm`?

- [ ] **A.** `tn, fp, fn, tp = cm.ravel(); fpr = fp / (fp + tn); spec = tn / (tn + fp)`
- [ ] **B.** `fpr = cm[0, 1] / cm[0].sum()`
- [ ] **C.** `spec = cm[0, 0] / cm[0].sum()`
- [ ] **D.** `fpr = cm[1, 0] / cm[1].sum()`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `cm.ravel()` gives `tn=45, fp=5, fn=10, tp=40`, so `fpr = 5/50 = 0.10` and `spec = 45/50 = 0.90`.
- **Option B (Correct):** Row `0` is all actual negatives (`TN + FP`), and `cm[0, 1]` is `FP`, so `cm[0, 1] / cm[0].sum()` equals `FP / (TN + FP) = FPR`.
- **Option C (Correct):** `cm[0, 0]` is `TN`, so `cm[0, 0] / cm[0].sum()` equals `TN / (TN + FP) = Specificity`.
- **Option D (Incorrect):** `cm[1, 0] / cm[1].sum()` computes `FN / (FN + TP)`, which is the False Negative Rate (`1 - Recall`).

</details>

---

### 90. Question

Look at the `classification_report` behavior when `pos_label` is changed vs. left default:

```python
from sklearn.metrics import precision_score, classification_report

y_true = [0, 0, 0, 1, 1]
y_pred = [0, 1, 0, 1, 0]

p0 = precision_score(y_true, y_pred, pos_label=0)
p1 = precision_score(y_true, y_pred, pos_label=1)
```

What are the exact values of `p0` and `p1`, and where do they appear in `classification_report(y_true, y_pred)`?

- [ ] **A.** `p0 = 2/3 ≈ 0.6667` (shown in row `0` precision) and `p1 = 1/2 = 0.5000` (shown in row `1` precision).
- [ ] **B.** `p0 = 1/2 = 0.5000` and `p1 = 2/3 ≈ 0.6667`.
- [ ] **C.** `p0 = 2/3` and `p1 = 2/3` because precision is symmetric across classes.
- [ ] **D.** `precision_score(..., pos_label=0)` raises an error because `0` cannot be a positive label.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Predictions of `0` occur at indices `0, 2, 4` (2 of which are truly `0`), so class-`0` precision is `2/3 ≈ 0.6667`. Predictions of `1` occur at indices `1, 3` (1 of which is truly `1`), so class-`1` precision is `1/2 = 0.5000`. Both appear in their respective rows of `classification_report`.
- **Option B (Incorrect):** This swaps `p0` and `p1`.
- **Option C (Incorrect):** Precision is computed per target class and is not generally equal for class `0` and class `1`.
- **Option D (Incorrect):** `pos_label` explicitly lets you treat `0` (or any label) as the class of interest.

</details>

---

### 91. Question

A student checks `Classification Metrics.ipynb` Cell 15 and modifies it to use `t = 0.5` versus `predict()`:

```python
probs = model.predict_proba(X_test)[:, 1]
preds_default = model.predict(X_test)
preds_manual = (probs >= 0.5).astype(int)
```

When can `preds_default` and `preds_manual` ever differ?

- [ ] **A.** Only in the ultra-rare boundary case where a sample's probability is *exactly* `0.5`, because scikit-learn's `LogisticRegression.predict()` uses `decision_function(X) > 0` (`prob > 0.5`), whereas `(probs >= 0.5)` includes `0.5` as `1`.
- [ ] **B.** They always differ on 50% of samples because `predict()` uses `0.3` internally.
- [ ] **C.** `preds_manual` returns probabilities while `preds_default` returns strings.
- [ ] **D.** `predict()` uses `[:, 0]` instead of `[:, 1]`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In scikit-learn's `LinearClassifierMixin.predict`, binary classification checks `scores > 0` (equivalent to `P(y=1) > 0.5`), whereas `(probs >= 0.5)` uses `>=`. On any non-boundary probability (`!= 0.5`), both agree identically.
- **Option B (Incorrect):** `predict()` uses `0.5` (decision score `0`), never `0.3`.
- **Option C (Incorrect):** `.astype(int)` yields integer `0/1` predictions, matching `predict()`'s dtype.
- **Option D (Incorrect):** `predict()` predicts class `1` when `P(y=1) > 0.5`.

</details>

---

### 92. Question

Inspect the code below for plotting an ROC curve and computing AUC:

```python
from sklearn.metrics import roc_curve, roc_auc_score

y_probs = model.predict_proba(X_test)[:, 1]
fpr, tpr, thresholds = roc_curve(y_test, y_probs)
auc_val = roc_auc_score(y_test, y_probs)
```

Suppose a student accidentally passes `y_pred` (hard `0/1` labels from `model.predict(X_test)`) instead of `y_probs` into `roc_auc_score(y_test, y_pred)`.

What happens when hard `0/1` predictions are passed to `roc_auc_score` instead of `y_probs`?

- [ ] **A.** It runs without raising an error, but produces a single-kink 3-point ROC curve (`(0,0) -> (FPR, TPR) -> (1,1)`) whose area equals `(TPR + (1 - FPR)) / 2` (balanced accuracy) rather than the true ranking AUC across all probability thresholds.
- [ ] **B.** It raises a `ValueError` because `roc_auc_score` rejects integer arrays.
- [ ] **C.** It computes the exact same AUC as passing `y_probs`.
- [ ] **D.** It automatically calls `model.predict_proba()` under the hood.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Passing binary `0/1` values treats the predictions as having only two thresholds (`1` and `0`), collapsing the ROC curve to a single operating point `(FPR, TPR)` and under-reporting the classifier's ranking ability.
- **Option B (Incorrect):** `roc_auc_score` accepts numeric arrays including `0/1` integers without crashing, which is why this bug is subtle and dangerous!
- **Option C (Incorrect):** Discarding continuous probability rankings changes the ROC curve and AUC.
- **Option D (Incorrect):** `roc_auc_score` has no access to `model` or `X_test`.

</details>

---

### 93. Question

Examine the following bug in a student's notebook:

```python
from sklearn.metrics import confusion_matrix

cm = confusion_matrix(y_pred, y_test)  # Note: reversed arguments!
tn, fp, fn, tp = cm.ravel()
```

What exact corruption happens when `y_pred` and `y_test` are passed in reversed order to `confusion_matrix`?

- [ ] **A.** The matrix is transposed: `FP` and `FN` swap places, while `TN` and `TP` stay unchanged; consequently, `precision_score` and `recall_score` values swap if the same mistake is made there too.
- [ ] **B.** `TN` and `TP` swap places, while `FP` and `FN` remain unchanged.
- [ ] **C.** Accuracy changes completely.
- [ ] **D.** Scikit-learn detects the swap and transposes it back automatically.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Passing `(y_pred, y_test)` puts `y_pred` on rows and `y_test` on columns—the transpose of `[[TN, FP], [FN, TP]]`, which is `[[TN, FN], [FP, TP]]`. `fp` and `fn` swap!
- **Option B (Incorrect):** Diagonal entries (`TN` and `TP`) stay on the diagonal during a matrix transpose.
- **Option C (Incorrect):** `(TP + TN) / N` is unchanged by swapping `FP` and `FN`.
- **Option D (Incorrect):** Scikit-learn has no way to know which vector is ground truth vs. predictions; it assumes the first argument is `y_true`.

</details>

---

### 94. Question

Look at the following stratified splitting snippet:

```python
import pandas as pd
from sklearn.model_selection import train_test_split

df = pd.read_csv("transactions.csv")  # 27 class-0, 8 class-1 (35 total)
X = df[["amount", "hour_of_day"]]
y = df["is_fraud"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=42
)
```

What is the shape of `X_train` and `X_test`, and how many fraud rows (`1`) land in `y_test`?

- [ ] **A.** `X_train` is `(28, 2)`, `X_test` is `(7, 2)`, and `y_test` contains `2` fraud rows (`round(7 × 8/35) = 2`).
- [ ] **B.** `X_train` is `(28, 5)`, `X_test` is `(7, 5)`, and `y_test` contains `4` fraud rows.
- [ ] **C.** `X_train` is `(30, 2)`, `X_test` is `(5, 2)`, and `y_test` contains `1` fraud row.
- [ ] **D.** `X_train` is `(28, 2)`, `X_test` is `(7, 2)`, and `y_test` contains `0` fraud rows.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `35 × 0.2 = 7` test rows and `28` train rows, with `2` selected columns (`"amount"`, `"hour_of_day"`). Stratification allocates `8 × 0.2 = 1.6 -> 2` fraud cases to `y_test` and `6` to `y_train` (`5` genuine in `y_test`, `22` in `y_train`).
- **Option B (Incorrect):** `X` selects only 2 columns, not 5, and `2` (not `4`) fraud rows go to `y_test`.
- **Option C (Incorrect):** `20%` of `35` is `7`, not `5`.
- **Option D (Incorrect):** With `stratify=y`, `0` fraud cases in `y_test` cannot occur here.

</details>

---

### 95. Question

Trace the exact length of `thresholds` returned by `roc_curve(y_true, y_probs)` for the 6-sample dataset below:

```python
import numpy as np
from sklearn.metrics import roc_curve

y_true = np.array([0, 0, 1, 0, 1, 1])
y_probs = np.array([0.1, 0.4, 0.35, 0.2, 0.8, 0.9])
fpr, tpr, thresholds = roc_curve(y_true, y_probs, drop_intermediate=False)
print(len(thresholds))
```

What integer is printed by `print(len(thresholds))`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `7`

#### Explanations:
- Step 1: With `drop_intermediate=False`, `roc_curve` evaluates every unique score in `y_probs` (`0.9, 0.8, 0.4, 0.35, 0.2, 0.1` — 6 unique values) plus one extra initial threshold `inf` at the start so the curve begins at `(0.0, 0.0)`.
- Step 2: Therefore `len(thresholds) = 6 + 1 = 7`. (Note: with default `drop_intermediate=True`, scikit-learn drops collinear intermediate points like `0.4`, reducing length to `6`.)

</details>

---

### 96. Question

Look at the `fbeta_score` call below in scikit-learn:

```python
from sklearn.metrics import f1_score, fbeta_score

y_true = [1, 1, 1, 1, 0, 0, 0, 0]
y_pred = [1, 1, 1, 0, 0, 0, 0, 0]
```

Which statements about `f1_score(y_true, y_pred)`, `fbeta_score(y_true, y_pred, beta=2)`, and `fbeta_score(y_true, y_pred, beta=0.5)` are true?

- [ ] **A.** `Precision = 1.0` (`3/3`) and `Recall = 0.75` (`3/4`).
- [ ] **B.** `fbeta_score(..., beta=0.5)` is *higher* than `f1_score` because Precision (`1.0`) exceeds Recall (`0.75`), and `beta=0.5` weights Precision more heavily.
- [ ] **C.** `fbeta_score(..., beta=2)` is *lower* than `f1_score` because `beta=2` weights the lower Recall (`0.75`) more heavily.
- [ ] **D.** `fbeta_score(..., beta=1)` differs from `f1_score`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `TP=3, FP=0, FN=1, TN=4`, giving `Precision = 3/3 = 1.0` and `Recall = 3/4 = 0.75`.
- **Option B (Correct):** `F0.5 = 1.25 × 1 × 0.75 / (0.25×1 + 0.75) = 0.9375`, which exceeds `F1 = 1.5 / 1.75 = 0.8571`.
- **Option C (Correct):** `F2 = 5 × 1 × 0.75 / (4×1 + 0.75) = 3.75 / 4.75 ≈ 0.7895`, which is lower than `F1 = 0.8571`.
- **Option D (Incorrect):** By definition, `fbeta_score(..., beta=1)` is mathematically identical to `f1_score`.

</details>

---

### 97. Question

Inspect the following code that computes metrics from `y_probs` at threshold `0.6`:

```python
import numpy as np
from sklearn.metrics import accuracy_score, precision_score, recall_score

y_true = np.array([0, 0, 0, 0, 0, 1, 1, 1, 1, 1])
y_probs = np.array([0.10, 0.25, 0.45, 0.55, 0.70, 0.30, 0.52, 0.65, 0.80, 0.90])
y_pred = (y_probs >= 0.6).astype(int)
```

What are `(accuracy, precision, recall)` for `y_pred`?

- [ ] **A.** `(0.70, 0.75, 0.60)`
- [ ] **B.** `(0.80, 0.67, 0.80)`
- [ ] **C.** `(0.70, 0.60, 0.75)`
- [ ] **D.** `(0.60, 0.75, 0.60)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** At `t = 0.6`, `y_pred = [0, 0, 0, 0, 1, 0, 0, 1, 1, 1]`. Thus `TN=4, FP=1, FN=2, TP=3`. Accuracy `= (4+3)/10 = 0.70`, Precision `= 3/(3+1) = 0.75`, Recall `= 3/(3+2) = 0.60`.
- **Option B (Incorrect):** `(0.70)` is accuracy here; `(0.67, 0.80)` corresponds to threshold `0.5`, not `0.6`.
- **Option C (Incorrect):** Swaps Precision (`0.75`) and Recall (`0.60`).
- **Option D (Incorrect):** Accuracy is `7/10 = 0.70`, not `0.60`.

</details>

---

### 98. Question

A student writes a helper function to find the threshold `t` from `[0.1, 0.3, 0.5, 0.7, 0.9]` that maximizes `f1_score`:

```python
best_t, best_f1 = None, -1
for t in [0.1, 0.3, 0.5, 0.7, 0.9]:
    preds = (y_probs >= t).astype(int)
    score = f1_score(y_test, preds, zero_division=0)
    if score > best_f1:
        best_f1 = score
        best_t = t
```

Which potential edge cases or behaviors apply to this code?

- [ ] **A.** If two thresholds tie for the exact same highest `f1_score` (for example, `0.3` and `0.5` both yield `1.0` as in Cell 15), strict `>` keeps the *first* (lowest) tied threshold (`0.3`).
- [ ] **B.** Passing `zero_division=0` prevents warnings if `t = 0.9` yields zero positive predictions (`TP = FP = 0`).
- [ ] **C.** Choosing `best_t` using `y_test` directly (without a separate validation set) can slightly overfit threshold selection to the test set.
- [ ] **D.** Initializing `best_f1 = -1` fails because `f1_score` can be negative.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Because `score > best_f1` is strict inequality, later tied values do not overwrite `best_t`, so the earliest tied threshold in the list is retained.
- **Option B (Correct):** When `TP + FP = 0`, `zero_division=0` safely returns `0.0` instead of emitting a warning.
- **Option C (Correct):** Best practice tunes thresholds on a validation split (or CV) and evaluates once on a held-out test split.
- **Option D (Incorrect):** `f1_score` is strictly in `[0.0, 1.0]`, so `-1` is a valid sentinel initialization.

</details>

---

### 99. Question

Look at what happens in `LogisticRegression` if a developer calls `model.predict_proba(X_test)` BEFORE calling `model.fit(X_train, y_train)`:

```python
from sklearn.linear_model import LogisticRegression
model = LogisticRegression()
probs = model.predict_proba(X_test)[:, 1]
```

What exception does scikit-learn raise?

- [ ] **A.** `NotFittedError` (a subclass of `ValueError`), stating that this `LogisticRegression` instance is not fitted yet.
- [ ] **B.** `ZeroDivisionError` because `B0` and `B1` are initialized to `0`.
- [ ] **C.** `TypeError` because `predict_proba` requires `y_test` as a second argument.
- [ ] **D.** No error; it returns `0.5` for every test row.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Scikit-learn estimators raise `sklearn.exceptions.NotFittedError` whenever `predict`, `predict_proba`, or `score` is invoked before `fit()`.
- **Option B (Incorrect):** Coefficients do not exist until `fit()` runs; no division by zero occurs.
- **Option C (Incorrect):** `predict_proba(X_test)` takes only `X_test`, never `y_test`.
- **Option D (Incorrect):** Unfitted estimators never return dummy `0.5` probabilities.

</details>

---

### 100. Question

In Cell 15 of `Classification Metrics.ipynb`, the test set `y_test` has 7 samples (`5` class `0`, `2` class `1`), and `probs` is:

```python
probs = np.array([1.72900978e-06, 1.06430626e-06, 1.20788818e-06, 1.0,
                  9.78215654e-07, 1.0, 8.80303617e-07])
y_test = np.array([0, 0, 0, 1, 0, 1, 0])
```

Suppose you run the threshold loop with `t = 1e-6` (`0.000001`).

How many samples in `probs` will be predicted as `1` (`(probs >= 1e-6).astype(int).sum()`)? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `5`

#### Explanations:
- Step 1: Compare each element of `probs` against `1e-6` (`1.00000000e-06`):
  - `1.72900978e-06 >= 1e-6` -> `1` (True)
  - `1.06430626e-06 >= 1e-6` -> `1` (True)
  - `1.20788818e-06 >= 1e-6` -> `1` (True)
  - `1.0 >= 1e-6` -> `1` (True)
  - `9.78215654e-07 >= 1e-6` -> `0` (False, since `9.78e-07 = 0.978e-06 < 1e-6`)
  - `1.0 >= 1e-6` -> `1` (True)
  - `8.80303617e-07 >= 1e-6` -> `0` (False)
- Step 2: Total predicted positives = `5` (`TP=2, FP=3, TN=2, FN=0`).

</details>

---
### 101. Question

A loan-approval classifier (`0 = rejected`, `1 = approved`) produces the scikit-learn confusion matrix below on 60 test applications:

```rust
[[11 12]
 [ 6 31]]
```

What are the exact values of `(Accuracy, Precision, Recall, F1)` for class `1`?

- [ ] **A.** `(0.7000, 0.7209, 0.8378, 0.7750)`
- [ ] **B.** `(0.7000, 0.8378, 0.7209, 0.7750)`
- [ ] **C.** `(0.5167, 0.7209, 0.8378, 0.7794)`
- [ ] **D.** `(0.7000, 0.6471, 0.4783, 0.5500)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `TN=11, FP=12, FN=6, TP=31`. `Accuracy = (11+31)/60 = 0.7000`; `Precision = 31/(31+12) = 31/43 ≈ 0.7209`; `Recall = 31/(31+6) = 31/37 ≈ 0.8378`; `F1 = 2 × (31/43) × (31/37) / (31/43 + 31/37) = 62/80 = 0.7750`.
- **Option B (Incorrect):** Swaps Precision (`0.7209`) and Recall (`0.8378`).
- **Option C (Incorrect):** Uses `TP/60` (`0.5167`) instead of `(TP+TN)/60`, and uses the arithmetic mean (`0.7794`) instead of harmonic mean F1 (`0.7750`).
- **Option D (Incorrect):** Reports Precision (`11/17`), Recall (`11/23`), and F1 (`0.5500`) for class `0` instead of class `1`.

</details>

---

### 102. Question

A binary classifier evaluated on `100` test observations yields `TP = 39`, `TN = 39`, `FP = 12`, and `FN = 10`.

What is the model's Accuracy on this test set? (Enter a decimal rounded to 2 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `0.78`

#### Explanations:
- Step 1: Total test samples `N = TP + TN + FP + FN = 39 + 39 + 12 + 10 = 100`.
- Step 2: Total correct predictions `= TP + TN = 39 + 39 = 78`.
- Step 3: `Accuracy = 78 / 100 = 0.78`.

</details>

---

### 103. Question

An imbalanced fraud classifier evaluated on `1,000` transactions produces the scikit-learn confusion matrix `[[880, 20], [15, 85]]`.

Which metric values are mathematically accurate for this confusion matrix?

- [ ] **A.** Overall Accuracy is `0.9650` (`965 / 1,000`).
- [ ] **B.** Fraud (`1`) Recall is `0.8500` (`85 / 100`), and Fraud (`1`) Precision is `85 / 105 ≈ 0.8095`.
- [ ] **C.** Specificity (`TNR`) is `880 / 900 ≈ 0.9778`, and False Positive Rate (`FPR`) is `20 / 900 ≈ 0.0222`.
- [ ] **D.** Legitimate (`0`) Precision is `0.9500`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `TN=880, FP=20, FN=15, TP=85`, so `Accuracy = (880 + 85)/1000 = 0.9650`.
- **Option B (Correct):** Actual frauds `= 15 + 85 = 100` (`Recall = 85/100 = 0.8500`); predicted frauds `= 20 + 85 = 105` (`Precision = 85/105 ≈ 0.8095`).
- **Option C (Correct):** Actual negatives `= 880 + 20 = 900`, so `Specificity = 880/900 ≈ 0.9778` and `FPR = 20/900 ≈ 0.0222`.
- **Option D (Incorrect):** Class `0` Precision is `TN / (TN + FN) = 880 / (880 + 15) = 880 / 895 ≈ 0.9832`, not `0.9500`.

</details>

---

### 104. Question

Continuing with the confusion matrix `[[880, 20], [15, 85]]` (`N = 1,000`), class `0` has `F1 = 0.9805` (`support = 900`) and class `1` has `F1 = 0.8293` (`support = 100`).

What are the `macro avg` F1-score and `weighted avg` F1-score in `classification_report`?

- [ ] **A.** `macro avg F1 ≈ 0.9049` and `weighted avg F1 ≈ 0.9654`
- [ ] **B.** `macro avg F1 ≈ 0.9654` and `weighted avg F1 ≈ 0.9049`
- [ ] **C.** `macro avg F1 ≈ 0.9049` and `weighted avg F1 ≈ 0.9049`
- [ ] **D.** `macro avg F1 ≈ 0.8293` and `weighted avg F1 ≈ 0.9805`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `macro avg F1 = (0.9805 + 0.8293) / 2 = 0.9049`; `weighted avg F1 = (900 × 0.9805 + 100 × 0.8293) / 1000 = (882.45 + 82.93) / 1000 ≈ 0.9654`.
- **Option B (Incorrect):** Swaps macro average and weighted average.
- **Option C (Incorrect):** Weighted average equals macro average only when class supports are equal (`500` vs `500`), not `900` vs `100`.
- **Option D (Incorrect):** Lists the individual class `1` and class `0` F1 scores instead of the averages.

</details>

---

### 105. Question

A test set has `N = 200` samples. A classifier achieves `Accuracy = 0.85`, `Precision = 0.75`, and `TP = 45`.

How many True Negatives (`TN`) are in this confusion matrix? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `125`

#### Explanations:
- Step 1: From `Accuracy = (TP + TN) / N`, we have `0.85 = (45 + TN) / 200`.
- Step 2: Multiply both sides by `200`: `TP + TN = 0.85 × 200 = 170`.
- Step 3: Subtract `TP = 45`: `TN = 170 - 45 = 125`. (As a consistency check, `Precision = 45 / (45 + FP) = 0.75` gives `FP = 15`, leaving `FN = 200 - 170 - 15 = 15`.)

</details>

---

### 106. Question

A classifier achieves **Precision = 0.90** and **Recall = 0.30**.

How much lower is its F1 score compared to the arithmetic mean of Precision and Recall?

- [ ] **A.** Arithmetic mean is `0.60`, F1 is `0.45`, so F1 is `0.15` lower.
- [ ] **B.** Arithmetic mean is `0.60`, F1 is `0.54`, so F1 is `0.06` lower.
- [ ] **C.** Arithmetic mean is `0.45`, F1 is `0.60`, so F1 is `0.15` higher.
- [ ] **D.** Arithmetic mean is `0.60`, F1 is `0.30`, so F1 is `0.30` lower.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Arithmetic mean `= (0.90 + 0.30) / 2 = 0.60`. Harmonic mean `F1 = 2 × 0.90 × 0.30 / (0.90 + 0.30) = 0.54 / 1.20 = 0.45`. Difference `= 0.60 - 0.45 = 0.15`.
- **Option B (Incorrect):** `0.54` is only the numerator `2 × P × R`, before dividing by `P + R = 1.20`.
- **Option C (Incorrect):** Harmonic mean is never greater than the arithmetic mean.
- **Option D (Incorrect):** F1 equals `0.45`, not `0.30`.

</details>

---

### 107. Question

A medical screening model obtains **Precision = 0.50** and **Recall = 0.80**. Using the generalized F-beta formula `Fβ = (1 + β²) × (P × R) / (β² × P + R)`:

What is the model's `F2` score (`β = 2`)? (Enter a decimal rounded to 2 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `0.71`

#### Explanations:
- Step 1: Substitute `β = 2`, `P = 0.50`, `R = 0.80` into `F2 = (1 + 2²) × (P × R) / (2² × P + R)`:
- Step 2: Numerator `= 5 × (0.50 × 0.80) = 5 × 0.40 = 2.00`.
- Step 3: Denominator `= 4 × 0.50 + 0.80 = 2.00 + 0.80 = 2.80`.
- Step 4: `F2 = 2.00 / 2.80 = 5 / 7 ≈ 0.7143`, which rounds to `0.71`.

</details>

---

### 108. Question

For the Pre-Read loan-approval confusion matrix `[[11, 12], [6, 31]]`, class `1` has `Precision = 0.7209` (`31/43`) and `Recall = 0.8378` (`31/37`).

How do `F0.5`, `F1`, and `F2` rank from lowest to highest for this model?

- [ ] **A.** `F0.5 (0.7416) < F1 (0.7750) < F2 (0.8115)`
- [ ] **B.** `F2 (0.7416) < F1 (0.7750) < F0.5 (0.8115)`
- [ ] **C.** `F1 (0.7750) < F0.5 (0.7900) < F2 (0.8115)`
- [ ] **D.** `F0.5 = F1 = F2 = 0.7750`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Because `Recall (0.8378) > Precision (0.7209)`, weighting Recall more heavily (`F2`) pulls the score up toward `0.8378` (`F2 ≈ 0.8115`), whereas weighting Precision more heavily (`F0.5`) pulls it down toward `0.7209` (`F0.5 ≈ 0.7416`), with `F1 = 0.7750` in between.
- **Option B (Incorrect):** Reverses `F0.5` and `F2`.
- **Option C (Incorrect):** Because `P < R`, `F0.5` must sit *below* `F1`, not above `F1`.
- **Option D (Incorrect):** `F0.5`, `F1`, and `F2` are equal only when `Precision == Recall`.

</details>

---

### 109. Question

A binary `classification_report` on `200` test samples reports:
- `class 0`: `support = 120`
- `class 1`: `precision = 0.80`, `recall = 0.75`, `support = 80`

Which confusion matrix counts and summary metrics are uniquely determined by these numbers?

- [ ] **A.** `TP = 60` and `FN = 20`
- [ ] **B.** `FP = 15` and `TN = 105`
- [ ] **C.** Overall Accuracy is `0.8250` (`165 / 200`)
- [ ] **D.** `weighted avg recall` is `0.8125`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `class 1 support = TP + FN = 80`. `Recall = TP / 80 = 0.75` gives `TP = 60` and `FN = 80 - 60 = 20`.
- **Option B (Correct):** `Precision = 60 / (60 + FP) = 0.80` gives `60 + FP = 75 -> FP = 15`. Since `class 0 support = TN + FP = 120`, `TN = 120 - 15 = 105`.
- **Option C (Correct):** `Accuracy = (TP + TN) / 200 = (60 + 105) / 200 = 165 / 200 = 0.8250`.
- **Option D (Incorrect):** `weighted avg recall` always equals overall Accuracy (`0.8250`), whereas `0.8125` is `macro avg recall` `((105/120 + 60/80) / 2 = (0.875 + 0.75) / 2 = 0.8125)`.

</details>

---

### 110. Question

In a `classification_report` for `100` test records:
- `class 0` has `precision = 0.90` and `support = 80`
- `class 1` has `precision = 0.60` and `support = 20`

What is the `weighted avg` precision reported by scikit-learn? (Enter a decimal rounded to 2 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `0.84`

#### Explanations:
- Step 1: Weighted average weights each class's metric by its `support` divided by total support (`80 + 20 = 100`).
- Step 2: `weighted avg precision = (80 × 0.90 + 20 × 0.60) / 100 = (72 + 12) / 100 = 84 / 100 = 0.84`.

</details>

---

### 111. Question

For the Pre-Read loan-approval confusion matrix `[[11, 12], [6, 31]]`, `class 0` has `recall = 11/23 ≈ 0.4783` (`support = 23`), and `class 1` has `recall = 31/37 ≈ 0.8378` (`support = 37`).

Why does `weighted avg recall` in `classification_report` always equal overall Accuracy (`0.7000` here)?

- [ ] **A.** Because each class's recall is `correctly_predicted_in_class / class_support`, so multiplying by `class_support` and summing recovers `TN + TP`, and dividing by total support `N` gives `(TN + TP) / N = Accuracy`.
- [ ] **B.** Because `macro avg recall` and `weighted avg recall` are always identical.
- [ ] **C.** Because scikit-learn copies the `accuracy` variable into `weighted avg recall` without computing class recalls.
- [ ] **D.** It only equals Accuracy here by coincidence because `TN + FP = 23`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Algebraically, `[ (TN+FP) × TN/(TN+FP) + (TP+FN) × TP/(TP+FN) ] / N = (TN + TP) / N = Accuracy` for *every* confusion matrix with non-zero class supports.
- **Option B (Incorrect):** Here `macro avg recall = (0.4783 + 0.8378)/2 = 0.6580 ≠ 0.7000`.
- **Option C (Incorrect):** It is an exact algebraic identity, not a hardcoded copy.
- **Option D (Incorrect):** It holds universally for all multi-class and binary confusion matrices.

</details>

---

### 112. Question

A fraud model evaluated on `120` transactions gives `cm = [[92, 8], [5, 15]]`. Suppose each False Positive (`FP`) costs `$50` in analyst review and customer friction, while each False Negative (`FN`) costs `$300` in unrecovered fraud loss.

What is the total misclassification cost in dollars (`FP × 50 + FN × 300`)? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `1900`

#### Explanations:
- Step 1: Read `FP` and `FN` from `cm = [[TN, FP], [FN, TP]] = [[92, 8], [5, 15]]`: `FP = 8` and `FN = 5`.
- Step 2: Compute `Total Cost = (8 × 50) + (5 × 300) = 400 + 1500 = 1900`.

</details>

---

### 113. Question

Consider a 10-sample validation set `y_true = [0, 0, 0, 0, 0, 1, 1, 1, 1, 1]` with predicted probabilities `y_probs = [0.10, 0.25, 0.45, 0.55, 0.70, 0.30, 0.52, 0.65, 0.80, 0.90]`. Suppose each `FP` costs `$20` and each `FN` costs `$100`.

Which threshold among `[0.2, 0.4, 0.5, 0.6]` achieves the lowest total error cost `FP × 20 + FN × 100`?

- [ ] **A.** `t = 0.2` (total cost = `$80`, `FP = 4, FN = 0`)
- [ ] **B.** `t = 0.4` (total cost = `$160`, `FP = 3, FN = 1`)
- [ ] **C.** `t = 0.5` (total cost = `$140`, `FP = 2, FN = 1`)
- [ ] **D.** `t = 0.6` (total cost = `$220`, `FP = 1, FN = 2`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** At `t = 0.2`, negatives `[0.25, 0.45, 0.55, 0.70]` are flagged (`FP = 4`), while all 5 positives `[0.30..0.90]` are caught (`FN = 0`), yielding cost `4 × 20 + 0 × 100 = $80`—the lowest among the four options.
- **Option B (Incorrect):** At `t = 0.4`, `FP = 3` and `FN = 1` (missed `0.30`), yielding `3 × 20 + 1 × 100 = $160`.
- **Option C (Incorrect):** At `t = 0.5`, `FP = 2` and `FN = 1`, yielding `2 × 20 + 1 × 100 = $140` (even though `F1` peaks at `0.5` with `0.7273`, cost is minimized at `0.2`!).
- **Option D (Incorrect):** At `t = 0.6`, `FP = 1` and `FN = 2`, yielding `1 × 20 + 2 × 100 = $220`.

</details>

---

### 114. Question

On a validation set of `100` samples (`40` actual positives, `60` actual negatives), lowering a classifier's threshold from `0.5` to `0.3` changes the confusion matrix from `(TP=30, FP=10, FN=10, TN=50)` to `(TP=38, FP=26, FN=2, TN=34)`.

Which exact metric changes occur when shifting from `0.5` to `0.3`?

- [ ] **A.** Recall increases by `+0.2000` (from `0.7500` to `0.9500`).
- [ ] **B.** Precision decreases from `0.7500` (`30/40`) to `0.5938` (`38/64`).
- [ ] **C.** False Positive Rate (`FPR`) increases from `0.1667` (`10/60`) to `0.4333` (`26/60`).
- [ ] **D.** Overall Accuracy increases from `0.8000` to `0.8800`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `30/40 = 0.7500` rises to `38/40 = 0.9500` (`+0.2000`).
- **Option B (Correct):** `30/(30+10) = 0.7500` drops to `38/(38+26) = 38/64 = 0.59375 ≈ 0.5938`.
- **Option C (Correct):** `10/60 ≈ 0.1667` rises to `26/60 ≈ 0.4333`.
- **Option D (Incorrect):** Accuracy *drops* from `(30+50)/100 = 0.8000` to `(38+34)/100 = 0.7200` because `16` extra `FP`s outweigh the `8` newly caught `TP`s.

</details>

---

### 115. Question

Compute the exact **ROC-AUC** score for the 5-sample predictions below using pairwise ranking concordance (fraction of `(positive, negative)` pairs where `prob(positive) > prob(negative)`):

```python
y_true  = [0,   0,   1,   1,   1]
y_probs = [0.2, 0.5, 0.4, 0.7, 0.9]
```

What is `roc_auc_score(y_true, y_probs)`? (Enter a decimal rounded to 2 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `0.83`

#### Explanations:
- Step 1: There are `2` negatives (`0.2`, `0.5`) and `3` positives (`0.4`, `0.7`, `0.9`), giving `2 × 3 = 6` total `(positive, negative)` pairs.
- Step 2: Check which pairs have `prob(pos) > prob(neg)`:
  - `pos=0.4` vs `neg=0.2` -> concordant (`1`)
  - `pos=0.4` vs `neg=0.5` -> discordant (`0`)
  - `pos=0.7` vs `neg=0.2`, `neg=0.5` -> both concordant (`2`)
  - `pos=0.9` vs `neg=0.2`, `neg=0.5` -> both concordant (`2`)
- Step 3: `ROC-AUC = 5 / 6 = 0.8333...`, which rounds to `0.83`.

</details>

---

### 116. Question

In Pre-Read Section D, the loan-approval dataset has `23` actual negatives (`0`) and `37` actual positives (`1`). One intermediate point printed from `roc_curve(y_test, y_probs)` is:

```rust
thresh=0.6992 fpr=0.1739 tpr=0.5405
```

How many False Positives (`FP`) and True Positives (`TP`) exist at `thresh = 0.6992`?

- [ ] **A.** `FP = 4` (`4/23 ≈ 0.1739`) and `TP = 20` (`20/37 ≈ 0.5405`)
- [ ] **B.** `FP = 20` and `TP = 4`
- [ ] **C.** `FP = 10` (`10/23 ≈ 0.4348`) and `TP = 28` (`28/37 ≈ 0.7568`)
- [ ] **D.** `FP = 12` and `TP = 31`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `FP = round(0.1739 × 23) = 4` (`4 / 23 = 0.17391...`), and `TP = round(0.5405 × 37) = 20` (`20 / 37 = 0.54054...`).
- **Option B (Incorrect):** Swaps `FP` and `TP`.
- **Option C (Incorrect):** `10/23 = 0.4348` and `28/37 = 0.7568` correspond to the next printed threshold `thresh = 0.5712`, not `0.6992`.
- **Option D (Incorrect):** `12` and `31` are the counts at the default `0.5` threshold.

</details>

---

### 117. Question

A classifier is tested on `500` records containing `400` actual negatives and `100` actual positives. It achieves **Specificity = 0.95** and **Recall = 0.80**.

Which derived metrics are correct for this classifier?

- [ ] **A.** `TN = 380` and `FP = 20` (`FPR = 0.05`)
- [ ] **B.** `TP = 80` and `FN = 20`
- [ ] **C.** `Precision = 0.80` (`80 / 100`) and `F1 = 0.80`
- [ ] **D.** `Accuracy = 0.88` (`440 / 500`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `Specificity = TN / 400 = 0.95 -> TN = 380`, leaving `FP = 400 - 380 = 20` and `FPR = 1 - 0.95 = 0.05`.
- **Option B (Correct):** `Recall = TP / 100 = 0.80 -> TP = 80`, leaving `FN = 100 - 80 = 20`.
- **Option C (Correct):** `Precision = 80 / (80 + 20) = 0.80`; since `P = R = 0.80`, `F1 = 0.80`.
- **Option D (Incorrect):** `Accuracy = (380 + 80) / 500 = 460 / 500 = 0.92`, not `0.88`.

</details>

---

### 118. Question

A test set contains `100` actual positive observations (`TP + FN = 100`). A classifier achieves **Recall = 0.60** and **Precision = 0.80**.

How many False Positives (`FP`) did the classifier make? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `15`

#### Explanations:
- Step 1: `Recall = TP / 100 = 0.60`, so `TP = 60`.
- Step 2: `Precision = TP / (TP + FP) = 60 / (60 + FP) = 0.80`.
- Step 3: Solve `60 + FP = 60 / 0.80 = 75`, giving `FP = 75 - 60 = 15`.

</details>

---

### 119. Question

Compare the majority-class dummy baseline (predicting `0` always) across two fraud datasets from the course materials:
1. `transactions.csv` (`27` genuine, `8` fraud)
2. Real banking dataset (`9,900` genuine, `100` fraud)

What are the exact dummy baseline accuracies and fraud recalls on Dataset 1 and Dataset 2?

- [ ] **A.** Dataset 1: `Accuracy ≈ 77.14%`, `Fraud Recall = 0%`; Dataset 2: `Accuracy = 99.00%`, `Fraud Recall = 0%`
- [ ] **B.** Dataset 1: `Accuracy ≈ 22.86%`, `Fraud Recall = 100%`; Dataset 2: `Accuracy = 1.00%`, `Fraud Recall = 100%`
- [ ] **C.** Dataset 1: `Accuracy = 77.14%`, `Fraud Recall = 77.14%`; Dataset 2: `Accuracy = 99.00%`, `Fraud Recall = 99.00%`
- [ ] **D.** Dataset 1: `Accuracy = 50.00%`, `Fraud Recall = 0%`; Dataset 2: `Accuracy = 50.00%`, `Fraud Recall = 0%`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Predicting `0` always achieves `27 / 35 = 77.14%` accuracy on `transactions.csv` and `9900 / 10000 = 99.00%` on the banking dataset, while achieving `0%` recall on fraud in both cases.
- **Option B (Incorrect):** Predicting all `0`s never gives `100%` fraud recall (`TP = 0`).
- **Option C (Incorrect):** Fraud recall is `0%`, not equal to accuracy.
- **Option D (Incorrect):** Accuracy of an all-zero baseline equals the prevalence of class `0`, not `50%`.

</details>

---

### 120. Question

In logistic regression, the linear score `z = B0 + B1*X1 + ... + Bm*Xm` is passed through the sigmoid `p = 1 / (1 + e⁻ᶻ)`. Suppose two customers produce `z = 0` and `z = 2`.

Using `e⁻² ≈ 0.1353`, what are their predicted probabilities, and how are they classified at cutoffs `0.5` and `0.9`?

- [ ] **A.** `z = 0 -> p = 0.5000` (predicted `1` at cutoff `0.5` with `>=`, `0` at cutoff `0.9`); `z = 2 -> p ≈ 0.8808` (predicted `1` at cutoff `0.5`, `0` at cutoff `0.9`).
- [ ] **B.** `z = 0 -> p = 0.0000` (`0` at both cutoffs); `z = 2 -> p ≈ 0.9800` (`1` at both cutoffs).
- [ ] **C.** `z = 0 -> p = 0.5000`; `z = 2 -> p ≈ 0.9200` (`1` at cutoff `0.9`).
- [ ] **D.** `z = 0 -> p = 1.0000`; `z = 2 -> p ≈ 0.1353`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** At `z = 0`, `p = 1 / (1 + e⁰) = 1 / 2 = 0.5000`. At `z = 2`, `p = 1 / (1 + 0.1353) = 1 / 1.1353 ≈ 0.8808`. Neither exceeds `0.9`, so both are `0` at cutoff `0.9` and `1` at `(p >= 0.5)`.
- **Option B (Incorrect):** `1 / (1 + 1) = 0.5`, not `0.0`, and `1 / 1.1353 ≈ 0.8808 < 0.90`.
- **Option C (Incorrect):** `0.8808` is below `0.9`, not `0.92`.
- **Option D (Incorrect):** `0.1353` is `e⁻²`, before computing `1 / (1 + e⁻²)`.

</details>

---

### 121. Question

A fraud classifier evaluated on `1,000` test transactions (`50` actual frauds, `950` actual genuine) yields `TP = 40, FP = 60, FN = 10, TN = 890`.

Which statements accurately synthesize these evaluation results?

- [ ] **A.** The model's `Accuracy` (`0.9300`) is actually *lower* than a naive all-genuine baseline (`0.9500`), yet the model catches `80%` of frauds (`Recall = 0.80`) compared to `0%` for the naive baseline.
- [ ] **B.** Fraud `Precision` is `0.4000` (`40 / 100`) and `F1` score is `0.5333` (`2 × 0.4 × 0.8 / 1.2`).
- [ ] **C.** False Positive Rate (`FPR`) is `60 / 950 ≈ 0.0632`.
- [ ] **D.** Because `0.9300 < 0.9500`, the naive all-genuine model is strictly superior for fraud detection.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `Accuracy = (40 + 890)/1000 = 0.9300 < 950/1000 = 0.9500`, illustrating why accuracy can look *worse* than a useless majority-class dummy even while catching `40/50 = 80%` of real fraud!
- **Option B (Correct):** `Precision = 40/(40+60) = 0.4000`, `F1 = 2 × 0.4 × 0.8 / (0.4 + 0.8) = 0.64 / 1.2 = 0.5333`.
- **Option C (Correct):** `FPR = FP / (FP + TN) = 60 / (60 + 890) = 60 / 950 ≈ 0.0632`.
- **Option D (Incorrect):** The naive baseline catches `0` frauds (`Recall = 0.0`), making it completely useless compared to catching 80% of frauds.

</details>

---

### 122. Question

A binary test set has `N = 120` samples. A classifier achieves **Accuracy = 0.85**, **Recall = 0.75**, and **Precision = 0.60**.

How many actual positive samples (`TP + FN`) are in this test set? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `24`

#### Explanations:
- Step 1: Total errors `FP + FN = (1 - Accuracy) × N = 0.15 × 120 = 18`.
- Step 2: From `Recall = TP / (TP + FN) = 3 / 4`, `FN = TP / 3`. From `Precision = TP / (TP + FP) = 3 / 5`, `FP = 2 × TP / 3`.
- Step 3: Substitute into `FP + FN = 18`: `(2/3)TP + (1/3)TP = TP = 18`.
- Step 4: Therefore `FN = 18 / 3 = 6`, so actual positives `= TP + FN = 18 + 6 = 24`. (Check: `FP = 12`, `TN = 120 - 18 - 12 - 6 = 84`, `(18+84)/120 = 0.85`.)

</details>

---

### 123. Question

On a heavily imbalanced dataset with **5% positive cases** and **95% negative cases**, what are the expected baseline scores of a **random uniform classifier** (guessing probabilities uniformly) for **ROC-AUC** versus **Precision-Recall AUC (PR-AUC)**?

- [ ] **A.** `ROC-AUC ≈ 0.50` and `PR-AUC ≈ 0.05` (equal to the positive class prevalence)
- [ ] **B.** `ROC-AUC ≈ 0.50` and `PR-AUC ≈ 0.50`
- [ ] **C.** `ROC-AUC ≈ 0.05` and `PR-AUC ≈ 0.95`
- [ ] **D.** `ROC-AUC ≈ 0.95` and `PR-AUC ≈ 0.50`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** A random classifier achieves `ROC-AUC = 0.50` regardless of class balance, whereas its expected Precision at any recall level equals the positive base rate `0.05`, giving a horizontal PR baseline of `PR-AUC = 0.05`.
- **Option B (Incorrect):** `0.50` is only the PR baseline on a 50/50 balanced dataset, not a 5% positive dataset.
- **Option C (Incorrect):** `0.05` is the positive prevalence (PR baseline), not ROC-AUC.
- **Option D (Incorrect):** `0.95` is the negative prevalence (dummy accuracy), not ROC-AUC.

</details>

---

### 124. Question

Trace the entire mini-pipeline below on `50` records (`40` class `0`, `10` class `1`):

```python
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=42
)
```

Suppose on `y_test`, the model makes `1` False Positive and `0` False Negatives (`cm = [[7, 1], [0, 2]]`).

What is the `weighted avg` F1-score in `classification_report(y_test, y_pred)`?

- [ ] **A.** `0.9067` (with class `0` F1 = `0.9333` and class `1` F1 = `0.8000`)
- [ ] **B.** `0.8667` (with class `0` F1 = `0.9333` and class `1` F1 = `0.8000`)
- [ ] **C.** `0.9000`
- [ ] **D.** `0.9333`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `y_test` has `10` samples (`8` class `0`, `2` class `1`). Class `0`: `P0 = 7/7 = 1.0`, `R0 = 7/8 = 0.875`, `F1_0 = 2×1×0.875/1.875 = 14/15 ≈ 0.9333`. Class `1`: `P1 = 2/3 ≈ 0.6667`, `R1 = 2/2 = 1.0`, `F1_1 = 2×(2/3)×1/(5/3) = 4/5 = 0.8000`. Thus `weighted avg F1 = (8 × 14/15 + 2 × 0.80) / 10 = (7.4667 + 1.6) / 10 ≈ 0.9067`.
- **Option B (Incorrect):** `0.8667` is the `macro avg` F1 `(0.9333 + 0.8000) / 2`, not `weighted avg`.
- **Option C (Incorrect):** `0.9000` is overall `Accuracy` (`9/10`), not `weighted avg` F1.
- **Option D (Incorrect):** `0.9333` is class `0` F1 alone.

</details>

---

### 125. Question

A classifier evaluated on a validation set yields `TP = 45`, `FP = 15`, and `FN = 30`.

What are its Precision, Recall, and F1 score?

- [ ] **A.** `Precision = 0.7500`, `Recall = 0.6000`, `F1 = 0.6667`
- [ ] **B.** `Precision = 0.6000`, `Recall = 0.7500`, `F1 = 0.6667`
- [ ] **C.** `Precision = 0.7500`, `Recall = 0.6000`, `F1 = 0.6750`
- [ ] **D.** `Precision = 0.7500`, `Recall = 0.5000`, `F1 = 0.6000`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `Precision = 45 / (45 + 15) = 45 / 60 = 0.7500`; `Recall = 45 / (45 + 30) = 45 / 75 = 0.6000`; `F1 = 2 × 0.75 × 0.60 / (0.75 + 0.60) = 0.90 / 1.35 = 2/3 ≈ 0.6667`.
- **Option B (Incorrect):** Swaps Precision and Recall.
- **Option C (Incorrect):** `0.6750` is the arithmetic mean `(0.75 + 0.60) / 2`, not the harmonic mean F1.
- **Option D (Incorrect):** Recall is `45/75 = 0.60`, not `0.50`.

</details>

---
