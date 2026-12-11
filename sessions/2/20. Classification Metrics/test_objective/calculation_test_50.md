# Classification Metrics — Quantitative Calculation & Pipeline Tracing Test (50 Questions)

### 1. Question

A loan-approval model (`0 = rejected`, `1 = approved`) produces the scikit-learn confusion matrix below on `60` test applications:

```rust
[[11 12]
 [ 6 31]]
```

What is the exact Precision (`TP / (TP + FP)`) for class `1`, rounded to 4 decimal places?

- [ ] **A.** `0.7209`
- [ ] **B.** `0.8378`
- [ ] **C.** `0.7000`
- [ ] **D.** `0.6471`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In scikit-learn's `[[TN, FP], [FN, TP]]` layout, `TP = 31` and `FP = 12`, so `Precision = 31 / (31 + 12) = 31 / 43 = 0.72093... ≈ 0.7209`.
- **Option B (Incorrect):** `0.8378` is Recall (`31 / (31 + 6) = 31 / 37`), not Precision.
- **Option C (Incorrect):** `0.7000` is overall Accuracy (`(11 + 31) / 60`).
- **Option D (Incorrect):** `0.6471` is Precision for class `0` (`11 / (11 + 6)`).

</details>

---

### 2. Question

A fraud classifier evaluated on `220` transactions yields `TP = 90`, `FP = 10`, `TN = 100`, and `FN = 20`.

Which calculated metric values are correct for this confusion matrix?

- [ ] **A.** `Precision = 0.9000` (`90 / 100`)
- [ ] **B.** `Recall = 0.8182` (`90 / 110`)
- [ ] **C.** `F1 Score = 0.8571` (`180 / 210`)
- [ ] **D.** `Accuracy = 0.9091` (`200 / 220`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `Precision = TP / (TP + FP) = 90 / (90 + 10) = 0.9000`.
- **Option B (Correct):** `Recall = TP / (TP + FN) = 90 / (90 + 20) = 90 / 110 ≈ 0.8182`.
- **Option C (Correct):** `F1 = 2 × TP / (2 × TP + FP + FN) = 180 / (180 + 10 + 20) = 180 / 210 = 6/7 ≈ 0.8571`.
- **Option D (Incorrect):** `Accuracy = (TP + TN) / 220 = (90 + 100) / 220 = 190 / 220 ≈ 0.8636`, not `0.9091`.

</details>

---

### 3. Question

Out of `200` genuinely negative (healthy) patients in a screening batch, a classifier correctly clears `TN = 180` and falsely flags `FP = 20`.

What are the Specificity (`TNR`) and False Positive Rate (`FPR`) of this model?

- [ ] **A.** `Specificity = 0.90`, `FPR = 0.10`
- [ ] **B.** `Specificity = 0.10`, `FPR = 0.90`
- [ ] **C.** `Specificity = 0.80`, `FPR = 0.20`
- [ ] **D.** `Specificity = 0.89`, `FPR = 0.11`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `Specificity = TN / (TN + FP) = 180 / 200 = 0.90`, and `FPR = FP / (FP + TN) = 20 / 200 = 0.10` (satisfying `Specificity + FPR = 1.0`).
- **Option B (Incorrect):** Swaps Specificity and FPR.
- **Option C (Incorrect):** Miscomputes `180 / 200` as `0.80`.
- **Option D (Incorrect):** Uses `180 / 202` or an incorrect denominator.

</details>

---

### 4. Question

A classifier achieves **Precision = 0.80** and **Recall = 0.20**.

Calculate the exact F1 score using `F1 = 2 × P × R / (P + R)`. (Enter a decimal rounded to 2 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `0.32`

#### Explanations:
- Step 1: Numerator `= 2 × Precision × Recall = 2 × 0.80 × 0.20 = 0.32`.
- Step 2: Denominator `= Precision + Recall = 0.80 + 0.20 = 1.00`.
- Step 3: `F1 = 0.32 / 1.00 = 0.32`. Notice how the harmonic mean pulls the score toward the low `0.20` recall rather than the arithmetic average `0.50`.

</details>

---

### 5. Question

Given `Precision = 0.60` and `Recall = 0.90`, compute the **F2 score** (`β = 2`) using `Fβ = (1 + β²) × (P × R) / (β² × P + R)`:

What is the exact value of `F2`, rounded to 4 decimal places?

- [ ] **A.** `0.8182`
- [ ] **B.** `0.6429`
- [ ] **C.** `0.7200`
- [ ] **D.** `0.7500`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `F2 = (1 + 4) × (0.60 × 0.90) / (4 × 0.60 + 0.90) = 5 × 0.54 / (2.40 + 0.90) = 2.70 / 3.30 = 9 / 11 ≈ 0.8182`.
- **Option B (Incorrect):** `0.6429` (`9 / 14`) is the `F0.5` score (`β = 0.5`), which favors Precision (`0.60`) instead of Recall (`0.90`).
- **Option C (Incorrect):** `0.7200` is the `F1` score (`2 × 0.54 / 1.50`).
- **Option D (Incorrect):** `0.7500` is the plain arithmetic mean `(0.60 + 0.90) / 2`.

</details>

---

### 6. Question

In a banking fraud deployment, each False Positive (`FP`) costs `25 USD` in investigation overhead and each False Negative (`FN`) costs `200 USD` in unrecovered loss. On a test batch, the model produces `FP = 14` and `FN = 6`.

What is the total asymmetric error cost in USD (`FP × 25 + FN × 200`)? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `1550`

#### Explanations:
- Step 1: False Positive cost `= 14 × 25 = 350 USD`.
- Step 2: False Negative cost `= 6 × 200 = 1200 USD`.
- Step 3: Total misclassification cost `= 350 + 1200 = 1550 USD`.

</details>

---

### 7. Question

A dataset contains `2,500` credit card transactions, of which `75` are fraudulent (`1`) and `2,425` are genuine (`0`). A dummy classifier predicts `0` for every transaction.

What are the exact Accuracy and class-`1` Recall of this dummy classifier?

- [ ] **A.** `Accuracy = 0.9700`, `Recall = 0.0000`
- [ ] **B.** `Accuracy = 0.9700`, `Recall = 0.9700`
- [ ] **C.** `Accuracy = 0.0300`, `Recall = 1.0000`
- [ ] **D.** `Accuracy = 0.9400`, `Recall = 0.0000`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Predicting `0` everywhere gets all `2,425` genuine transactions right (`TN = 2425`) and misses all `75` fraud cases (`FN = 75`, `TP = 0`). Thus `Accuracy = 2425 / 2500 = 0.9700` and `Recall = 0 / 75 = 0.0000`.
- **Option B (Incorrect):** With `TP = 0`, class-`1` Recall cannot be `0.9700`.
- **Option C (Incorrect):** `0.0300` is the fraud prevalence (`75 / 2500`), not the dummy accuracy.
- **Option D (Incorrect):** `2425 / 2500 = 0.97`, not `0.94`.

</details>

---

### 8. Question

A cancer-screening test set contains `60` actual positive cases (`TP + FN = 60`). If the deployed model achieves **Recall = 0.85**,

how many actual positive patients did the model correctly identify (`TP`)? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `51`

#### Explanations:
- Step 1: Recall is defined as `Recall = TP / (TP + FN)`.
- Step 2: Substitute `Recall = 0.85` and `TP + FN = 60`: `TP = 0.85 × 60 = 51` (leaving `FN = 9` missed patients).

</details>

---

### 9. Question

A spam filter catches `TP = 36` actual spam emails and achieves **Precision = 0.75**.

How many False Positives (`FP` — legitimate emails wrongly sent to spam) did it produce?

- [ ] **A.** `12`
- [ ] **B.** `9`
- [ ] **C.** `48`
- [ ] **D.** `27`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `Precision = TP / (TP + FP) -> 0.75 = 36 / (36 + FP) -> 36 + FP = 36 / 0.75 = 48 -> FP = 48 - 36 = 12`.
- **Option B (Incorrect):** `9` corresponds to `(1 - 0.75) × 36`, which wrongly multiplies `0.25` by `TP` instead of `TP + FP`.
- **Option C (Incorrect):** `48` is the total predicted positives (`TP + FP`), before subtracting `TP = 36`.
- **Option D (Incorrect):** `27` is `0.75 × 36`, unrelated to `FP`.

</details>

---

### 10. Question

In a binary test set of `N = 150` observations, a classifier yields `TP = 35`, `FP = 15`, and `FN = 10`.

How many True Negatives (`TN`) are there, and what is the resulting Accuracy?

- [ ] **A.** `TN = 90` and `Accuracy = 0.8333` (`125 / 150`)
- [ ] **B.** `TN = 90` and `Accuracy = 0.6000` (`90 / 150`)
- [ ] **C.** `TN = 100` and `Accuracy = 0.9000` (`135 / 150`)
- [ ] **D.** `TN = 105` and `Accuracy = 0.9333` (`140 / 150`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `TN = N - TP - FP - FN = 150 - 35 - 15 - 10 = 90`, so `Accuracy = (TP + TN) / 150 = (35 + 90) / 150 = 125 / 150 = 5/6 ≈ 0.8333`.
- **Option B (Incorrect):** `90 / 150` omits `TP = 35` from the numerator of Accuracy.
- **Option C (Incorrect):** Incorrectly computes `150 - 35 - 15 - 10` as `100`.
- **Option D (Incorrect):** Omits `FP` or `FN` when subtracting from `150`.

</details>

---

### 11. Question

A binary model evaluated on `200` samples produces the scikit-learn confusion matrix `[[152, 8], [12, 28]]`.

Which metric computations for this matrix are exact?

- [ ] **A.** `Accuracy = 0.9000` (`180 / 200`)
- [ ] **B.** `Precision = 0.7778` (`28 / 36`) and `Recall = 0.7000` (`28 / 40`)
- [ ] **C.** `Specificity = 0.9500` (`152 / 160`) and `FPR = 0.0500` (`8 / 160`)
- [ ] **D.** `F1 Score = 0.7368` (`56 / 76`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** `TN=152, FP=8, FN=12, TP=28`, so `Accuracy = (152 + 28) / 200 = 180 / 200 = 0.9000`.
- **Option B (Correct):** `Precision = 28 / (28 + 8) = 28 / 36 ≈ 0.7778`; `Recall = 28 / (28 + 12) = 28 / 40 = 0.7000`.
- **Option C (Correct):** `Specificity = 152 / (152 + 8) = 152 / 160 = 0.9500`; `FPR = 8 / 160 = 0.0500`.
- **Option D (Correct):** `F1 = 2 × TP / (2 × TP + FP + FN) = 56 / (56 + 8 + 12) = 56 / 76 ≈ 0.7368`.

</details>

---

### 12. Question

In a `classification_report` over `200` test samples:
- `class 0`: `f1-score = 0.94`, `support = 150`
- `class 1`: `f1-score = 0.74`, `support = 50`

What is the `weighted avg` F1-score?

- [ ] **A.** `0.8900`
- [ ] **B.** `0.8400`
- [ ] **C.** `0.7900`
- [ ] **D.** `0.9150`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `weighted avg F1 = (150 × 0.94 + 50 × 0.74) / 200 = (141 + 37) / 200 = 178 / 200 = 0.8900`.
- **Option B (Incorrect):** `0.8400` is the `macro avg` F1 `(0.94 + 0.74) / 2`, ignoring support weights.
- **Option C (Incorrect):** Swaps the supports (`50 × 0.94 + 150 × 0.74`) / `200 = 0.7900`.
- **Option D (Incorrect):** Mis-weights `150` and `50`.

</details>

---

### 13. Question

For `200` test records, `class 0` has `precision = 0.95` (`support = 180`), and `class 1` has `precision = 0.55` (`support = 20`).

What are the `macro avg` precision and `weighted avg` precision?

- [ ] **A.** `macro avg = 0.7500`, `weighted avg = 0.9100`
- [ ] **B.** `macro avg = 0.9100`, `weighted avg = 0.7500`
- [ ] **C.** `macro avg = 0.7500`, `weighted avg = 0.5900`
- [ ] **D.** `macro avg = 0.9500`, `weighted avg = 0.9100`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `macro avg = (0.95 + 0.55) / 2 = 0.7500`; `weighted avg = (180 × 0.95 + 20 × 0.55) / 200 = (171 + 11) / 200 = 182 / 200 = 0.9100`.
- **Option B (Incorrect):** Swaps macro and weighted averages.
- **Option C (Incorrect):** Swaps supports when computing weighted average (`(20×0.95 + 180×0.55)/200 = 0.59`).
- **Option D (Incorrect):** Uses class `0` precision for macro average.

</details>

---

### 14. Question

A logistic regression model computes the linear combination `z = B0 + B1*X1 + B2*X2 = -1.0` for a patient. Using the sigmoid function `p = 1 / (1 + e⁻ᶻ)` with `e¹ ≈ 2.7183`:

What is the predicted positive-class probability `p`, and how is it classified at cutoffs `0.5` and `0.2`?

- [ ] **A.** `p ≈ 0.2689` -> predicted `0` at cutoff `0.5`, and predicted `1` at cutoff `0.2`
- [ ] **B.** `p ≈ 0.7311` -> predicted `1` at both cutoffs `0.5` and `0.2`
- [ ] **C.** `p ≈ 0.2689` -> predicted `0` at both cutoffs `0.5` and `0.2`
- [ ] **D.** `p ≈ 0.3679` -> predicted `0` at cutoff `0.5`, and predicted `1` at cutoff `0.2`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** For `z = -1.0`, `-z = +1.0`, so `p = 1 / (1 + e¹) = 1 / 3.7183 ≈ 0.2689`. Since `0.2 ≤ 0.2689 < 0.5`, the label is `0` at cutoff `0.5` and `1` at cutoff `0.2`.
- **Option B (Incorrect):** `0.7311` corresponds to `z = +1.0`, not `z = -1.0`.
- **Option C (Incorrect):** `0.2689 >= 0.2`, so cutoff `0.2` predicts `1`, not `0`.
- **Option D (Incorrect):** `0.3679` is `e⁻¹` (`1 / 2.7183`), forgetting the `+ 1` in `1 / (1 + e¹)`.

</details>

---

### 15. Question

In the Notes worked example at threshold `0.1`, a classifier yields `TP = 5`, `FP = 3`, `TN = 2`, and `FN = 0`.

Which statements accurately hold for this confusion matrix?

- [ ] **A.** `Precision = 0.6250` (`5 / 8`)
- [ ] **B.** `Recall = 1.0000` (`5 / 5`)
- [ ] **C.** `F1 Score ≈ 0.7692` (`10 / 13`)
- [ ] **D.** `Accuracy = 0.7000` (`7 / 10`) and `FPR = 0.6000` (`3 / 5`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** `Precision = 5 / (5 + 3) = 5/8 = 0.6250`.
- **Option B (Correct):** `Recall = 5 / (5 + 0) = 1.0000`.
- **Option C (Correct):** `F1 = 2 × 0.625 × 1.0 / (0.625 + 1.0) = 1.25 / 1.625 = 10 / 13 ≈ 0.7692`.
- **Option D (Correct):** `Accuracy = (5 + 2) / 10 = 0.7000` and `FPR = FP / (FP + TN) = 3 / (3 + 2) = 3/5 = 0.6000`.

</details>

---

### 16. Question

A classifier tested on `250` actual negative samples achieves a False Positive Rate of **FPR = 0.12**.

How many False Positives (`FP`) and True Negatives (`TN`) occurred, and what is the Specificity?

- [ ] **A.** `FP = 30`, `TN = 220`, `Specificity = 0.88`
- [ ] **B.** `FP = 220`, `TN = 30`, `Specificity = 0.12`
- [ ] **C.** `FP = 12`, `TN = 238`, `Specificity = 0.88`
- [ ] **D.** `FP = 30`, `TN = 220`, `Specificity = 0.92`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `FP = FPR × (FP + TN) = 0.12 × 250 = 30`, so `TN = 250 - 30 = 220` and `Specificity = 1 - 0.12 = 220 / 250 = 0.88`.
- **Option B (Incorrect):** Swaps `FP` and `TN` and swaps `FPR` and `Specificity`.
- **Option C (Incorrect):** Treats `0.12` as `12` raw counts instead of `12%` of `250`.
- **Option D (Incorrect):** `1 - 0.12 = 0.88`, not `0.92`.

</details>

---

### 17. Question

On a dataset of `4,000` rows with `120` actual positives (`1`) and `3,880` actual negatives (`0`), what are the **random-classifier baselines** for **ROC-AUC** and **Precision-Recall AUC (PR-AUC)**?

- [ ] **A.** `ROC-AUC = 0.50`, `PR-AUC = 0.03`
- [ ] **B.** `ROC-AUC = 0.03`, `PR-AUC = 0.50`
- [ ] **C.** `ROC-AUC = 0.50`, `PR-AUC = 0.97`
- [ ] **D.** `ROC-AUC = 0.97`, `PR-AUC = 0.03`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Random ranking gives `ROC-AUC = 0.50` regardless of class balance, while random Precision equals the positive class prevalence `120 / 4000 = 0.03` (`3%`), giving `PR-AUC = 0.03`.
- **Option B (Incorrect):** Swaps `ROC-AUC` and `PR-AUC` baselines.
- **Option C (Incorrect):** `0.97` is the negative prevalence, not `PR-AUC`.
- **Option D (Incorrect):** `0.97` is dummy majority accuracy, not `ROC-AUC`.

</details>

---

### 18. Question

Compare the **arithmetic mean** and **harmonic mean (F1)** when `Precision = 0.40` and `Recall = 0.80`:

By what percentage (relative to `1.00` scale) is F1 lower than the arithmetic mean?

- [ ] **A.** Arithmetic mean `= 0.6000`, `F1 ≈ 0.5333` (`0.0667` lower)
- [ ] **B.** Arithmetic mean `= 0.6000`, `F1 = 0.6400` (`0.0400` higher)
- [ ] **C.** Arithmetic mean `= 0.5333`, `F1 = 0.6000` (`0.0667` higher)
- [ ] **D.** Arithmetic mean `= 0.6000`, `F1 = 0.3200` (`0.2800` lower)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Arithmetic mean `= (0.40 + 0.80) / 2 = 0.6000`. Harmonic mean `F1 = 2 × 0.40 × 0.80 / (0.40 + 0.80) = 0.64 / 1.20 = 8 / 15 ≈ 0.5333`. Difference `= 0.6000 - 0.5333 = 0.0667`.
- **Option B (Incorrect):** `0.6400` is `2 × P × R` before dividing by `P + R = 1.20`.
- **Option C (Incorrect):** Swaps arithmetic mean and F1.
- **Option D (Incorrect):** `0.3200` is `P × R`, not `F1`.

</details>

---

### 19. Question

A diagnostic classifier evaluated on `100` sick patients (`1`) and `200` healthy patients (`0`) achieves **Sensitivity = 0.92** and **Specificity = 0.85**.

Which confusion matrix counts and metrics follow from these values?

- [ ] **A.** `TP = 92` and `FN = 8`
- [ ] **B.** `TN = 170` and `FP = 30`
- [ ] **C.** `Accuracy ≈ 0.8733` (`262 / 300`)
- [ ] **D.** `Precision ≈ 0.7541` (`92 / 122`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** `Sensitivity = TP / 100 = 0.92 -> TP = 92`, leaving `FN = 100 - 92 = 8`.
- **Option B (Correct):** `Specificity = TN / 200 = 0.85 -> TN = 170`, leaving `FP = 200 - 170 = 30`.
- **Option C (Correct):** `Accuracy = (92 + 170) / 300 = 262 / 300 ≈ 0.8733`.
- **Option D (Correct):** `Precision = 92 / (92 + 30) = 92 / 122 ≈ 0.7541`.

</details>

---

### 20. Question

Compute the exact **ROC-AUC** score using pairwise ranking concordance on the 5 samples below:

```python
y_true  = [0,   0,   0,   1,   1]
y_probs = [0.1, 0.3, 0.6, 0.5, 0.8]
```

What is `roc_auc_score(y_true, y_probs)`?

- [ ] **A.** `0.8333` (`5 / 6`)
- [ ] **B.** `0.6667` (`4 / 6`)
- [ ] **C.** `1.0000` (`6 / 6`)
- [ ] **D.** `0.5000` (`3 / 6`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** There are `3` negatives (`0.1, 0.3, 0.6`) and `2` positives (`0.5, 0.8`), giving `3 × 2 = 6` pairs. Five pairs satisfy `prob(pos) > prob(neg)`: `(0.5>0.1), (0.5>0.3), (0.8>0.1), (0.8>0.3), (0.8>0.6)`; only `(0.5 < 0.6)` is discordant. Thus `ROC-AUC = 5 / 6 ≈ 0.8333`.
- **Option B (Incorrect):** Only one pair (`0.6` vs `0.5`) is misordered, not two.
- **Option C (Incorrect):** `0.6` (negative) exceeds `0.5` (positive), preventing a perfect `1.0`.
- **Option D (Incorrect):** Five of six pairs are correctly ordered, far above `0.5`.

</details>

---

### 21. Question

Two candidate classifiers are evaluated on the same fraud validation set where each False Positive costs `15 USD` and each False Negative costs `100 USD`:
- **Model 1**: `FP = 40`, `FN = 12`
- **Model 2**: `FP = 15`, `FN = 20`

What are the total error costs of Model 1 and Model 2, and which model saves money?

- [ ] **A.** `Model 1 = 1800 USD`, `Model 2 = 2225 USD` -> **Model 1** saves `425 USD`
- [ ] **B.** `Model 1 = 2225 USD`, `Model 2 = 1800 USD` -> **Model 2** saves `425 USD`
- [ ] **C.** `Model 1 = 1800 USD`, `Model 2 = 1800 USD` -> both tie in cost
- [ ] **D.** `Model 1 = 4180 USD`, `Model 2 = 1700 USD` -> **Model 2** saves `2480 USD`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Model 1 cost `= (40 × 15) + (12 × 100) = 600 + 1200 = 1800 USD`. Model 2 cost `= (15 × 15) + (20 × 100) = 225 + 2000 = 2225 USD`. Model 1 is cheaper by `2225 - 1800 = 425 USD` despite having more total mistakes (`52` vs `35`).
- **Option B (Incorrect):** Swaps Model 1 and Model 2 costs.
- **Option C (Incorrect):** Their costs differ by `425 USD`.
- **Option D (Incorrect):** Multiplies `FP` by `100` and `FN` by `15` (reversed cost weights).

</details>

---

### 22. Question

A binary classifier evaluated on `N = 250` test samples achieves **Accuracy = 0.88**, **Precision = 0.75**, and **Recall = 0.60**.

By solving the system of equations, what are the exact confusion matrix counts `(TN, FP, FN, TP)`?

- [ ] **A.** `(190, 10, 20, 30)`
- [ ] **B.** `(190, 20, 10, 30)`
- [ ] **C.** `(180, 10, 20, 40)`
- [ ] **D.** `(200, 10, 15, 25)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Total misclassifications `FP + FN = (1 - 0.88) × 250 = 30`. From `Precision = 3/4`, `FP = TP / 3`. From `Recall = 3/5`, `FN = 2 × TP / 3`. Summing gives `FP + FN = TP = 30`. Hence `FP = 10`, `FN = 20`, and `TN = 250 - 30 - 10 - 20 = 190`.
- **Option B (Incorrect):** Swaps `FP` and `FN`, which would give `Precision = 30/50 = 0.60` and `Recall = 30/40 = 0.75`.
- **Option C (Incorrect):** `TP=40, FP=10` gives `Precision = 0.80 ≠ 0.75`.
- **Option D (Incorrect):** `TP=25, FP=10` gives `Precision = 25/35 ≈ 0.714 ≠ 0.75`.

</details>

---

### 23. Question

Examine the full `classification_report` metrics for the Pre-Read loan-approval confusion matrix `[[11, 12], [6, 31]]` (`N = 60`):

Which statements about the `macro avg` and `weighted avg` rows of `classification_report` are exact?

- [ ] **A.** `class 0` has `precision = 0.6471`, `recall = 0.4783`, `f1-score = 0.5500`, `support = 23`.
- [ ] **B.** `class 1` has `precision = 0.7209`, `recall = 0.8378`, `f1-score = 0.7750`, `support = 37`.
- [ ] **C.** `macro avg f1-score` is `0.6625` (`(0.5500 + 0.7750) / 2`).
- [ ] **D.** `weighted avg f1-score` is `0.6888` (`(23 × 0.5500 + 37 × 0.7750) / 60`).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** `P0 = 11/17 ≈ 0.6471`, `R0 = 11/23 ≈ 0.4783`, `F1_0 = 22/40 = 0.5500`, `support = 11 + 12 = 23`.
- **Option B (Correct):** `P1 = 31/43 ≈ 0.7209`, `R1 = 31/37 ≈ 0.8378`, `F1_1 = 62/80 = 0.7750`, `support = 6 + 31 = 37`.
- **Option C (Correct):** `(0.5500 + 0.7750) / 2 = 1.3250 / 2 = 0.6625`.
- **Option D (Correct):** `(23 × 0.5500 + 37 × 0.7750) / 60 = (12.65 + 28.675) / 60 = 41.325 / 60 = 0.68875 ≈ 0.6888`.

</details>

---

### 24. Question

Compare **Model A** (`Precision = 0.90, Recall = 0.50`) and **Model B** (`Precision = 0.60, Recall = 0.85`) across `F0.5`, `F1`, and `F2`:

Which model wins on each F-beta metric?

- [ ] **A.** Model A wins on `F0.5` (`0.7759` vs. `0.6375`); Model B wins on `F1` (`0.7034` vs. `0.6429`) and `F2` (`0.7846` vs. `0.5488`).
- [ ] **B.** Model A wins on all three (`F0.5`, `F1`, and `F2`) because its Precision (`0.90`) is highest.
- [ ] **C.** Model B wins on all three (`F0.5`, `F1`, and `F2`) because its Recall (`0.85`) is highest.
- [ ] **D.** Model A wins on `F2`, while Model B wins on `F0.5`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Model A: `F0.5 = 1.25×0.45/(0.225+0.50) = 0.7759`, `F1 = 0.90/1.40 = 0.6429`, `F2 = 2.25/(3.60+0.50) = 0.5488`. Model B: `F0.5 = 1.25×0.51/(0.15+0.85) = 0.6375`, `F1 = 1.02/1.45 = 0.7034`, `F2 = 2.55/(2.40+0.85) = 0.7846`. Thus `F0.5` favors high-precision Model A, while `F1` and `F2` favor Model B.
- **Option B (Incorrect):** Precision alone does not win `F1` or `F2`.
- **Option C (Incorrect):** `F0.5` weights Precision 4× more than Recall in the denominator weight (`β² = 0.25`), favoring Model A.
- **Option D (Incorrect):** Reverses `F0.5` and `F2`.

</details>

---

### 25. Question

On a validation set of `200` samples (`80` actual positives, `120` actual negatives), a model at threshold `0.5` has `TP = 56` and `FP = 14`. Lowering the threshold from `0.5` to `0.3` adds `12` new True Positives and `22` new False Positives.

Which statements accurately reflect the metrics at `t = 0.5` versus `t = 0.3`?

- [ ] **A.** At `t = 0.5`: `Precision = 0.8000` (`56/70`), `Recall = 0.7000` (`56/80`), `F1 ≈ 0.7467`, `Accuracy = 0.8100`.
- [ ] **B.** At `t = 0.3`: `TP = 68` and `FP = 36`, giving `Recall = 0.8500` (`68/80`) and `Precision ≈ 0.6538` (`68/104`).
- [ ] **C.** Lowering the threshold from `0.5` to `0.3` lowered Accuracy from `0.8100` to `0.7600` (`(68 + 84) / 200`).
- [ ] **D.** Lowering the threshold increased F1 score from `0.7467` to `0.7850`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** At `0.5`: `TN = 120 - 14 = 106`, `FN = 80 - 56 = 24`. `P = 56/70 = 0.80`, `R = 56/80 = 0.70`, `F1 = 2×0.8×0.7/1.5 = 0.7467`, `Acc = (56+106)/200 = 0.81`.
- **Option B (Correct):** At `0.3`: `TP = 56+12 = 68`, `FP = 14+22 = 36`, `TN = 120-36 = 84`, `FN = 80-68 = 12`. `R = 68/80 = 0.85`, `P = 68/104 ≈ 0.6538`.
- **Option C (Correct):** At `0.3`, `Accuracy = (68 + 84) / 200 = 152 / 200 = 0.7600`, dropping by `0.05`.
- **Option D (Incorrect):** At `0.3`, `F1 = 2 × (68/104) × (68/80) / (68/104 + 68/80) ≈ 0.7391`, slightly *lower* than `0.7467` (not `0.7850`).

</details>

---
### 26. Question

Two classifiers are evaluated on the same imbalanced test set (`950` negative, `50` positive):
- **Model X**: `cm = [[930, 20], [10, 40]]`
- **Model Y**: `cm = [[945, 5], [25, 25]]`

Which quantitative comparisons between Model X and Model Y are accurate?

- [ ] **A.** Both models have the exact same overall **Accuracy** (`0.9700`).
- [ ] **B.** Model X achieves higher **Recall** (`0.8000` vs. `0.5000`), higher **F1** (`0.7273` vs. `0.6250`), and higher **macro-avg F1** (`0.8557` vs. `0.8047`).
- [ ] **C.** Model Y achieves higher **Precision** (`0.8333` vs. `0.6667`).
- [ ] **D.** Model Y catches more actual positive cases than Model X.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Model X accuracy `= (930 + 40)/1000 = 0.9700`; Model Y accuracy `= (945 + 25)/1000 = 0.9700`.
- **Option B (Correct):** Model X: `R = 40/50 = 0.8000`, `P = 40/60 = 0.6667`, `F1 = 80/110 ≈ 0.7273`, `macro F1 ≈ 0.8557`. Model Y: `R = 25/50 = 0.5000`, `P = 25/30 ≈ 0.8333`, `F1 = 50/80 = 0.6250`, `macro F1 ≈ 0.8047`.
- **Option C (Correct):** `25 / 30 = 0.8333 > 40 / 60 = 0.6667`.
- **Option D (Incorrect):** Model X catches `40` positives, while Model Y catches only `25`.

</details>

---

### 27. Question

An ROC curve consists of four `(FPR, TPR)` points connected sequentially by straight line segments: `(0.0, 0.0)`, `(0.1, 0.6)`, `(0.4, 0.9)`, and `(1.0, 1.0)`.

Using the trapezoidal rule `∑ (xᵢ₊₁ − xᵢ) × (yᵢ + yᵢ₊₁) / 2`, what is the exact ROC-AUC? (Enter a decimal rounded to 3 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `0.825`

#### Explanations:
- Step 1: Segment 1 from `(0.0, 0.0)` to `(0.1, 0.6)`: width `= 0.1`, avg height `= (0.0 + 0.6) / 2 = 0.30` -> area `= 0.1 × 0.30 = 0.030`.
- Step 2: Segment 2 from `(0.1, 0.6)` to `(0.4, 0.9)`: width `= 0.3`, avg height `= (0.6 + 0.9) / 2 = 0.75` -> area `= 0.3 × 0.75 = 0.225`.
- Step 3: Segment 3 from `(0.4, 0.9)` to `(1.0, 1.0)`: width `= 0.6`, avg height `= (0.9 + 1.0) / 2 = 0.95` -> area `= 0.6 × 0.95 = 0.570`.
- Step 4: Total `ROC-AUC = 0.030 + 0.225 + 0.570 = 0.825`.

</details>

---

### 28. Question

A Precision-Recall curve has four `(Recall, Precision)` points: `(0.0, 1.0)`, `(0.4, 1.0)`, `(0.8, 0.8)`, and `(1.0, 0.5)`.

Using trapezoidal integration `sklearn.metrics.auc(recalls, precisions)`, what is the exact PR-AUC?

- [ ] **A.** `0.890`
- [ ] **B.** `0.825`
- [ ] **C.** `0.760`
- [ ] **D.** `0.920`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Segment 1 `(0.0->0.4)`: `0.4 × (1.0 + 1.0)/2 = 0.40`. Segment 2 `(0.4->0.8)`: `0.4 × (1.0 + 0.8)/2 = 0.36`. Segment 3 `(0.8->1.0)`: `0.2 × (0.8 + 0.5)/2 = 0.13`. Total `PR-AUC = 0.40 + 0.36 + 0.13 = 0.890`.
- **Option B (Incorrect):** `0.825` is from the previous ROC example, not these PR coordinates.
- **Option C (Incorrect):** Omits the final trapezoid `0.13` (`0.40 + 0.36 = 0.76`).
- **Option D (Incorrect):** Uses rectangular max-height instead of trapezoidal averages.

</details>

---

### 29. Question

On a validation set of `500` cases (`50` positives, `450` negatives), each `FP` costs `40 USD` and each `FN` costs `500 USD`. Three thresholds give:
- `t = 0.2`: `TP = 48`, `FP = 120`
- `t = 0.4`: `TP = 44`, `FP = 45`
- `t = 0.6`: `TP = 35`, `FP = 15`

Which cost and metric conclusions hold across these three thresholds?

- [ ] **A.** At `t = 0.2`, `FN = 2`, giving total cost `5800 USD` (`120 × 40 + 2 × 500`).
- [ ] **B.** At `t = 0.4`, `FN = 6`, giving total cost `4800 USD` (`45 × 40 + 6 × 500`) — the minimum cost among the three thresholds.
- [ ] **C.** At `t = 0.6`, `FN = 15`, giving total cost `8100 USD` (`15 × 40 + 15 × 500`).
- [ ] **D.** `t = 0.6` is optimal because it has the fewest False Positives (`15`).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `FN = 50 - 48 = 2`; `120 × 40 + 2 × 500 = 4800 + 1000 = 5800 USD`.
- **Option B (Correct):** `FN = 50 - 44 = 6`; `45 × 40 + 6 × 500 = 1800 + 3000 = 4800 USD`, beating both `5800` and `8100`.
- **Option C (Correct):** `FN = 50 - 35 = 15`; `15 × 40 + 15 × 500 = 600 + 7500 = 8100 USD`.
- **Option D (Incorrect):** Minimizing `FP` at `t = 0.6` triggers `15` expensive False Negatives (`7500 USD`), making `t = 0.6` the worst threshold by far.

</details>

---

### 30. Question

Currently, a fraud classifier catches `TP = 60` frauds at **Precision = 0.40**. After feature engineering, `TP` stays fixed at `60`, and **Precision** rises to **0.60**.

By how many False Positives (`FP`) did the model's false alarms decrease? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `50`

#### Explanations:
- Step 1: Initially, `60 / (60 + FP₁) = 0.40 -> 60 + FP₁ = 60 / 0.40 = 150 -> FP₁ = 90`.
- Step 2: Afterward, `60 / (60 + FP₂) = 0.60 -> 60 + FP₂ = 60 / 0.60 = 100 -> FP₂ = 40`.
- Step 3: Reduction in False Positives `= FP₁ − FP₂ = 90 − 40 = 50`.

</details>

---

### 31. Question

A classifier achieves **Precision = Recall** with **F1 = 0.75** and **TP = 45**.

What are the exact values of `FP` and `FN`?

- [ ] **A.** `FP = 15` and `FN = 15`
- [ ] **B.** `FP = 30` and `FN = 15`
- [ ] **C.** `FP = 15` and `FN = 30`
- [ ] **D.** `FP = 11` and `FN = 11`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** When `Precision = Recall`, `F1 = Precision = Recall = 0.75`, and `FP = FN`. Solving `45 / (45 + FP) = 0.75` gives `45 + FP = 60 -> FP = 15`, so `FN = 15`.
- **Option B (Incorrect):** `FP = 30` gives `Precision = 45 / 75 = 0.60 ≠ 0.75`.
- **Option C (Incorrect):** `FN = 30` gives `Recall = 45 / 75 = 0.60 ≠ 0.75`.
- **Option D (Incorrect):** `45 / 56 ≈ 0.8036 ≠ 0.75`.

</details>

---

### 32. Question

In a binary `classification_report` over `500` test records:
- `class 0` has `recall = 0.95` and `support = 400`
- `class 1` has `recall = 0.55` and `support = 100`

What are `macro avg` recall and overall Accuracy (`weighted avg` recall)?

- [ ] **A.** `macro avg recall = 0.7500` and `Accuracy = 0.8700`
- [ ] **B.** `macro avg recall = 0.8700` and `Accuracy = 0.7500`
- [ ] **C.** `macro avg recall = 0.7500` and `Accuracy = 0.6300`
- [ ] **D.** `macro avg recall = 0.9500` and `Accuracy = 0.8700`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `macro avg recall = (0.95 + 0.55) / 2 = 0.7500`. Weighted recall (= overall Accuracy) `= (400 × 0.95 + 100 × 0.55) / 500 = (380 + 55) / 500 = 435 / 500 = 0.8700`.
- **Option B (Incorrect):** Swaps macro average and weighted average / Accuracy.
- **Option C (Incorrect):** Swaps `400` and `100` supports (`(100×0.95 + 400×0.55)/500 = 0.63`).
- **Option D (Incorrect):** Uses class `0` recall instead of the macro mean.

</details>

---

### 33. Question

Compute the exact **ROC-AUC** when predicted probabilities include a **tie** between a negative and a positive sample (tied pairs contribute `0.5` to concordance):

```python
y_true  = [0,   0,   1,   1]
y_probs = [0.3, 0.6, 0.6, 0.9]
```

What does `roc_auc_score(y_true, y_probs)` return?

- [ ] **A.** `0.875`
- [ ] **B.** `0.750`
- [ ] **C.** `1.000`
- [ ] **D.** `0.625`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** There are `2 × 2 = 4` `(positive, negative)` pairs: `(0.6 vs 0.3)` -> win `1.0`; `(0.9 vs 0.3)` -> win `1.0`; `(0.6 vs 0.6)` -> tie `0.5`; `(0.9 vs 0.6)` -> win `1.0`. Sum `= 3.5 / 4 = 0.875` (matching the trapezoidal area across `(0,0) -> (0,0.5) -> (0.5,1.0) -> (1,1)`).
- **Option B (Incorrect):** `0.750` treats the tied pair `(0.6, 0.6)` as `0` instead of `0.5`.
- **Option C (Incorrect):** `1.000` treats the tied pair as a strict win `1.0`.
- **Option D (Incorrect):** Miscounts concordant pairs.

</details>

---

### 34. Question

Suppose `Precision = 0.50` and `Recall = 0.90`. Using `Fβ = (1 + β²) × (P × R) / (β² × P + R)`:

Which value of `β` produces an `Fβ` score of exactly `0.75`?

- [ ] **A.** `β = √3 ≈ 1.732` (`β² = 3`)
- [ ] **B.** `β = 2` (`β² = 4`)
- [ ] **C.** `β = 1` (`β² = 1`)
- [ ] **D.** `β = 0.5` (`β² = 0.25`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Solve `0.75 = (1 + β²) × (0.50 × 0.90) / (0.50 × β² + 0.90)`: `0.375 β² + 0.675 = 0.45 + 0.45 β² -> 0.225 = 0.075 β² -> β² = 3 -> β = √3 ≈ 1.732`. Checking: `4 × 0.45 / (1.50 + 0.90) = 1.80 / 2.40 = 0.75`.
- **Option B (Incorrect):** For `β = 2`, `F2 = 5 × 0.45 / (2.0 + 0.90) = 2.25 / 2.90 ≈ 0.7759 ≠ 0.75`.
- **Option C (Incorrect):** For `β = 1`, `F1 = 0.90 / 1.40 ≈ 0.6429 ≠ 0.75`.
- **Option D (Incorrect):** For `β = 0.5`, `F0.5 = 1.25 × 0.45 / (0.125 + 0.90) ≈ 0.5488 ≠ 0.75`.

</details>

---

### 35. Question

A model makes `FP = 5` False Positives and `FN = 10` False Negatives. Remember `F1 = 2 × TP / (2 × TP + FP + FN)`.

What is the minimum integer `TP` required for the F1 score to reach at least `0.80`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `30`

#### Explanations:
- Step 1: Set `2 × TP / (2 × TP + 5 + 10) >= 0.80`, i.e., `2 × TP / (2 × TP + 15) >= 0.80`.
- Step 2: Multiply both sides by `(2 × TP + 15)`: `2 × TP >= 1.6 × TP + 12`.
- Step 3: Simplify: `0.4 × TP >= 12 -> TP >= 12 / 0.4 = 30`. (Verify: at `TP=30`, `F1 = 60/75 = 0.80`; at `TP=29`, `F1 = 58/73 ≈ 0.7945 < 0.80`.)

</details>

---

### 36. Question

Trace the exact output of `confusion_matrix(y_true, y_pred).ravel()`:

```python
from sklearn.metrics import confusion_matrix

y_true = [0, 1, 0, 1, 0, 1, 1, 0]
y_pred = [0, 1, 1, 1, 0, 0, 1, 0]
print(confusion_matrix(y_true, y_pred).ravel())
```

What array is printed?

- [ ] **A.** `[3 1 1 3]`
- [ ] **B.** `[3 2 0 3]`
- [ ] **C.** `[1 3 3 1]`
- [ ] **D.** `[4 0 0 4]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Checking index by index `(y_true, y_pred)`: `(0,0)` at indices `0, 4, 7` (`TN = 3`); `(0,1)` at index `2` (`FP = 1`); `(1,0)` at index `5` (`FN = 1`); `(1,1)` at indices `1, 3, 6` (`TP = 3`). Thus `ravel()` prints `[3 1 1 3]`.
- **Option B (Incorrect):** Miscounts index `5` (`(1, 0)`) and index `2` (`(0, 1)`).
- **Option C (Incorrect):** Swaps diagonal `(3, 3)` with errors `(1, 1)`.
- **Option D (Incorrect):** Two indices (`2` and `5`) are misclassified, so `FP` and `FN` are not `0`.

</details>

---

### 37. Question

Trace this threshold-sweep loop on an 8-sample test array:

```python
import numpy as np
from sklearn.metrics import precision_score, recall_score, f1_score

y_true = np.array([0, 0, 1, 0, 1, 1, 0, 1])
y_probs = np.array([0.15, 0.45, 0.35, 0.65, 0.55, 0.85, 0.25, 0.75])

for t in [0.3, 0.5, 0.7]:
    preds = (y_probs >= t).astype(int)
    print(t, round(precision_score(y_true, preds), 4),
          round(recall_score(y_true, preds), 4),
          round(f1_score(y_true, preds), 4))
```

Which printed lines from this loop are exact?

- [ ] **A.** `0.3 0.6667 1.0 0.8`
- [ ] **B.** `0.5 0.75 0.75 0.75`
- [ ] **C.** `0.7 1.0 0.5 0.6667`
- [ ] **D.** `0.5 0.8 0.75 0.7742`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** At `0.3`, probabilities `>= 0.3` are `[0.45, 0.35, 0.65, 0.55, 0.85, 0.75]` (`4` positives + `2` negatives -> `TP=4, FP=2, FN=0`), giving `P=4/6=0.6667`, `R=4/4=1.0`, `F1=8/10=0.8`.
- **Option B (Correct):** At `0.5`, `[0.65, 0.55, 0.85, 0.75]` are predicted `1` (`3` positives + `1` negative -> `TP=3, FP=1, FN=1`), giving `P=3/4=0.75`, `R=3/4=0.75`, `F1=0.75`.
- **Option C (Correct):** At `0.7`, `[0.85, 0.75]` are predicted `1` (`2` positives + `0` negatives -> `TP=2, FP=0, FN=2`), giving `P=1.0`, `R=2/4=0.5`, `F1=4/6=0.6667`.
- **Option D (Incorrect):** Precision at `0.5` is `3/4 = 0.75`, not `0.8`.

</details>

---

### 38. Question

Trace `precision_recall_curve(y_true, y_probs)` on this 5-sample dataset containing duplicate probabilities (`0.8`):

```python
import numpy as np
from sklearn.metrics import precision_recall_curve

y_true = np.array([0, 1, 0, 1, 1])
y_probs = np.array([0.2, 0.4, 0.6, 0.8, 0.8])
p, r, th = precision_recall_curve(y_true, y_probs)
```

What are the exact arrays `th`, `p`, and `r` returned by `precision_recall_curve`?

- [ ] **A.** `th = [0.2, 0.4, 0.6, 0.8]`, `p = [0.6, 0.75, 0.6667, 1.0, 1.0]`, `r = [1.0, 1.0, 0.6667, 0.6667, 0.0]`
- [ ] **B.** `th = [0.2, 0.4, 0.6, 0.8, 0.8]`, `p = [0.6, 0.75, 0.6667, 1.0, 1.0]`, `r = [1.0, 1.0, 0.6667, 0.6667, 0.0]`
- [ ] **C.** `th = [0.2, 0.4, 0.6, 0.8]`, `p = [0.6, 0.75, 0.6667, 1.0]`, `r = [1.0, 1.0, 0.6667, 0.6667]`
- [ ] **D.** `th = [0.8, 0.6, 0.4, 0.2]`, `p = [1.0, 1.0, 0.6667, 0.75, 0.6]`, `r = [0.0, 0.6667, 0.6667, 1.0, 1.0]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `precision_recall_curve` uses the *4 unique* ascending thresholds `[0.2, 0.4, 0.6, 0.8]`. At `0.2`: `TP=3, FP=2 -> P=0.6, R=1.0`. At `0.4`: `TP=3, FP=1 -> P=0.75, R=1.0`. At `0.6`: `TP=2, FP=1 -> P=2/3, R=2/3`. At `0.8`: `TP=2, FP=0 -> P=1.0, R=2/3`. Plus the final anchor `(P=1.0, R=0.0)` gives length `5` for `p` and `r`.
- **Option B (Incorrect):** Duplicate thresholds (`0.8` twice) are deduplicated into 4 unique thresholds.
- **Option C (Incorrect):** Missing the extra `(1.0, 0.0)` endpoint in `p` and `r`.
- **Option D (Incorrect):** `precision_recall_curve` returns `th` in ascending order (`0.2 -> 0.8`), unlike `roc_curve` which returns descending thresholds.

</details>

---

### 39. Question

Trace `roc_curve(y_true, y_probs)` (with default `drop_intermediate=True`) on:

```python
import numpy as np
from sklearn.metrics import roc_curve, roc_auc_score

y_true = np.array([0, 0, 1, 1])
y_probs = np.array([0.1, 0.4, 0.35, 0.8])
fpr, tpr, thresholds = roc_curve(y_true, y_probs)
```

What exact arrays are returned for `fpr`, `tpr`, and `thresholds`?

- [ ] **A.** `fpr = [0.0, 0.0, 0.5, 0.5, 1.0]`, `tpr = [0.0, 0.5, 0.5, 1.0, 1.0]`, `thresholds = [inf, 0.8, 0.4, 0.35, 0.1]`
- [ ] **B.** `fpr = [0.0, 0.5, 0.5, 1.0]`, `tpr = [0.0, 0.5, 1.0, 1.0]`, `thresholds = [0.8, 0.4, 0.35, 0.1]`
- [ ] **C.** `fpr = [0.0, 0.0, 0.5, 1.0]`, `tpr = [0.0, 0.5, 1.0, 1.0]`, `thresholds = [inf, 0.8, 0.35, 0.1]`
- [ ] **D.** `fpr = [1.0, 0.5, 0.5, 0.0, 0.0]`, `tpr = [1.0, 1.0, 0.5, 0.5, 0.0]`, `thresholds = [0.1, 0.35, 0.4, 0.8, inf]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Descending thresholds: `inf -> (0.0, 0.0)`, `0.8 -> (0.0, 0.5)`, `0.4 -> (0.5, 0.5)`, `0.35 -> (0.5, 1.0)`, `0.1 -> (1.0, 1.0)`. None of these points are collinear intermediate points, so all 5 are kept (`ROC-AUC = 0.75`).
- **Option B (Incorrect):** Missing the initial `(inf, 0.0, 0.0)` entry.
- **Option C (Incorrect):** Drops `(0.5, 0.5)` at `0.4`, which is a corner point, not collinear.
- **Option D (Incorrect):** Reverses the order of `roc_curve` outputs (`roc_curve` always goes `(0,0)` to `(1,1)`).

</details>

---

### 40. Question

Trace the exact summary values printed by `classification_report(y_true, y_pred)` for:

```python
from sklearn.metrics import classification_report

y_true = [0, 0, 0, 0, 1, 1]
y_pred = [0, 0, 1, 0, 1, 0]
print(classification_report(y_true, y_pred, digits=4))
```

Which lines appear accurately in the printed report?

- [ ] **A.** Class `0`: `precision = 0.7500`, `recall = 0.7500`, `f1-score = 0.7500`, `support = 4`
- [ ] **B.** Class `1`: `precision = 0.5000`, `recall = 0.5000`, `f1-score = 0.5000`, `support = 2`
- [ ] **C.** `macro avg`: `0.6250` across precision, recall, and f1-score (`support = 6`)
- [ ] **D.** `weighted avg`: `0.6667` across precision, recall, and f1-score (`support = 6`, matching `accuracy = 0.6667`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** `TN=3, FP=1, FN=1, TP=1`. For class `0`: `P0 = 3/(3+1) = 0.75`, `R0 = 3/4 = 0.75`, `F1_0 = 0.75`, `support = 4`.
- **Option B (Correct):** For class `1`: `P1 = 1/(1+1) = 0.50`, `R1 = 1/2 = 0.50`, `F1_1 = 0.50`, `support = 2`.
- **Option C (Correct):** `(0.75 + 0.50) / 2 = 0.6250` for precision, recall, and F1.
- **Option D (Correct):** `(4 × 0.75 + 2 × 0.50) / 6 = 4 / 6 = 0.6667` for precision, recall, F1, and accuracy.

</details>

---

### 41. Question

Suppose you modify Cell 5 of `Classification Metrics.ipynb` (`35` rows: `27` class `0`, `8` class `1`; `X` has `2` columns) to use `test_size=0.3` and `stratify=y`:

```python
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, stratify=y, random_state=42
)
print(X_train.shape, X_test.shape, y_test.value_counts().to_dict())
```

What exact shapes and `y_test` class counts are printed?

- [ ] **A.** `(24, 2) (11, 2) {0: 8, 1: 3}`
- [ ] **B.** `(25, 2) (10, 2) {0: 8, 1: 2}`
- [ ] **C.** `(24, 5) (11, 5) {0: 8, 1: 3}`
- [ ] **D.** `(28, 2) (7, 2) {0: 5, 1: 2}`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `35 × 0.3 = 10.5`, which scikit-learn's `ceil` rounds to `11` test samples and `24` train samples (`shape = (24, 2)` and `(11, 2)`). Stratified proportion of class `1`: `11 × (8/35) = 2.51 -> 3` class-`1` samples and `8` class-`0` samples in `y_test`.
- **Option B (Incorrect):** Scikit-learn uses `ceil(35 × 0.3) = 11` for test size, not `10`.
- **Option C (Incorrect):** `X` has `2` selected columns (`amount`, `hour_of_day`), not `5`.
- **Option D (Incorrect):** `(28, 2)` and `(7, 2)` correspond to `test_size=0.2`, not `0.3`.

</details>

---

### 42. Question

Trace what `precision_score`, `recall_score`, and `f1_score` return with `zero_division=0` when threshold `0.95` exceeds every predicted probability:

```python
import numpy as np
from sklearn.metrics import precision_score, recall_score, f1_score

y_true = np.array([0, 0, 1, 1])
y_probs = np.array([0.2, 0.4, 0.7, 0.9])
preds = (y_probs >= 0.95).astype(int)

p = precision_score(y_true, preds, zero_division=0)
r = recall_score(y_true, preds, zero_division=0)
f1 = f1_score(y_true, preds, zero_division=0)
```

Which statements about `preds`, `p`, `r`, and `f1` are true?

- [ ] **A.** `preds` is `array([0, 0, 0, 0])`, so `TP = 0, FP = 0, FN = 2, TN = 2`.
- [ ] **B.** `p = 0.0` (thanks to `zero_division=0` handling `0 / 0`).
- [ ] **C.** `r = 0.0` and `f1 = 0.0`.
- [ ] **D.** `accuracy_score(y_true, preds)` equals `0.0` as well.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Every probability in `[0.2, 0.4, 0.7, 0.9]` is `< 0.95`, so `preds = [0, 0, 0, 0]` (`TN=2, FN=2, TP=0, FP=0`).
- **Option B (Correct):** `Precision = 0 / 0` triggers `zero_division=0` and returns `0.0`.
- **Option C (Correct):** `Recall = 0 / 2 = 0.0`, and `F1 = 0 / 2 = 0.0`.
- **Option D (Incorrect):** `accuracy_score(y_true, preds) = (0 + 2) / 4 = 0.50`, not `0.0`.

</details>

---

### 43. Question

Trace the bug when `confusion_matrix` arguments are accidentally swapped:

```python
from sklearn.metrics import confusion_matrix

y_true = [0, 0, 0, 0, 0, 1, 1, 1]
y_pred = [0, 0, 0, 1, 1, 1, 1, 0]

correct_cm = confusion_matrix(y_true, y_pred).ravel()
buggy_cm   = confusion_matrix(y_pred, y_true).ravel()
```

What are `correct_cm` and `buggy_cm`?

- [ ] **A.** `correct_cm = [3, 2, 1, 2]` and `buggy_cm = [3, 1, 2, 2]`
- [ ] **B.** `correct_cm = [3, 2, 1, 2]` and `buggy_cm = [2, 2, 1, 3]`
- [ ] **C.** `correct_cm = [3, 1, 2, 2]` and `buggy_cm = [3, 2, 1, 2]`
- [ ] **D.** Both equal `[3, 2, 1, 2]` because confusion matrices are symmetric.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In `correct_cm`, `TN=3, FP=2` (indices `3, 4`), `FN=1` (index `7`), `TP=2` (indices `5, 6`), giving `[3, 2, 1, 2]`. Reversing the arguments transposes the 2×2 matrix, swapping `FP` (`2`) and `FN` (`1`) to produce `[3, 1, 2, 2]`.
- **Option B (Incorrect):** Reversing arguments swaps off-diagonals `(FP, FN)`, never the diagonal `(TN, TP)`.
- **Option C (Incorrect):** Swaps `correct_cm` and `buggy_cm`.
- **Option D (Incorrect):** Confusion matrices are only symmetric when `FP == FN`.

</details>

---

### 44. Question

A developer mistakenly passes column `0` (`[:, 0]`, the probability of class `0`) instead of column `1` (`[:, 1]`) into `roc_auc_score`:

```python
import numpy as np
from sklearn.metrics import roc_auc_score

y_true = np.array([0, 0, 1, 1])
proba_2d = np.array([[0.9, 0.1],
                     [0.7, 0.3],
                     [0.3, 0.7],
                     [0.1, 0.9]])

auc_good = roc_auc_score(y_true, proba_2d[:, 1])
auc_bug  = roc_auc_score(y_true, proba_2d[:, 0])
```

What exact values do `auc_good` and `auc_bug` evaluate to?

- [ ] **A.** `auc_good = 1.0` and `auc_bug = 0.0`
- [ ] **B.** `auc_good = 1.0` and `auc_bug = 0.5`
- [ ] **C.** `auc_good = 0.0` and `auc_bug = 1.0`
- [ ] **D.** `auc_good = 1.0` and `auc_bug = 1.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `proba_2d[:, 1]` = `[0.1, 0.3, 0.7, 0.9]` ranks positives strictly above negatives (`auc_good = 1.0`). `proba_2d[:, 0] = 1 - proba_2d[:, 1] = [0.9, 0.7, 0.3, 0.1]` completely inverts the ranking (`auc_bug = 1 - 1.0 = 0.0`).
- **Option B (Incorrect):** Inverting a perfect `1.0` ranking yields `0.0`, not `0.5`.
- **Option C (Incorrect):** Reverses `auc_good` and `auc_bug`.
- **Option D (Incorrect):** `roc_auc_score` assumes higher scores correspond to positive class `1`.

</details>

---

### 45. Question

Compare `roc_auc_score` on continuous probabilities versus hard binary predictions (`0/1` at cutoff `0.5`):

```python
import numpy as np
from sklearn.metrics import roc_auc_score

y_true  = np.array([0, 0, 0, 1, 1, 1])
y_probs = np.array([0.1, 0.4, 0.6, 0.45, 0.7, 0.8])
y_pred  = (y_probs >= 0.5).astype(int)

auc_probs = roc_auc_score(y_true, y_probs)
auc_hard  = roc_auc_score(y_true, y_pred)
```

What are the exact values of `auc_probs` and `auc_hard`?

- [ ] **A.** `auc_probs = 0.8889` (`8 / 9`) and `auc_hard = 0.6667` (`2 / 3`)
- [ ] **B.** `auc_probs = 0.8889` and `auc_hard = 0.8889`
- [ ] **C.** `auc_probs = 0.6667` and `auc_hard = 0.8889`
- [ ] **D.** `auc_probs = 0.7778` (`7 / 9`) and `auc_hard = 0.5000`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** For `y_probs`, out of `3 × 3 = 9` `(pos, neg)` pairs, only `(0.45 < 0.6)` is misordered, giving `auc_probs = 8 / 9 ≈ 0.8889`. For `y_pred = [0, 0, 1, 0, 1, 1]`, `TPR = 2/3` and `FPR = 1/3`, so the single-kink ROC area `(TPR + 1 - FPR) / 2 = (2/3 + 2/3) / 2 = 2/3 ≈ 0.6667`.
- **Option B (Incorrect):** Thresholding `y_probs` into `0/1` loses ranking resolution and drops AUC from `0.8889` to `0.6667`.
- **Option C (Incorrect):** Swaps `auc_probs` and `auc_hard`.
- **Option D (Incorrect):** Miscounts concordant pairs (`8/9`, not `7/9`).

</details>

---

### 46. Question

Trace this `fbeta_score` loop:

```python
import numpy as np
from sklearn.metrics import fbeta_score

y_true = np.array([1, 1, 1, 1, 0, 0, 0, 0])
y_pred = np.array([1, 1, 0, 0, 0, 0, 0, 0])

scores = [round(fbeta_score(y_true, y_pred, beta=b), 4) for b in [0.5, 1, 2]]
print(scores)
```

What exact list of three numbers is printed?

- [ ] **A.** `[0.8333, 0.6667, 0.5556]`
- [ ] **B.** `[0.5556, 0.6667, 0.8333]`
- [ ] **C.** `[0.6667, 0.6667, 0.6667]`
- [ ] **D.** `[1.0, 0.6667, 0.5]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `TP=2, FP=0, FN=2, TN=4`, giving `P = 1.0` and `R = 0.50`. `F0.5 = 1.25×0.5 / (0.25+0.5) = 0.625/0.75 = 5/6 ≈ 0.8333`; `F1 = 2×0.5 / 1.5 = 2/3 ≈ 0.6667`; `F2 = 5×0.5 / (4+0.5) = 2.5/4.5 = 5/9 ≈ 0.5556`.
- **Option B (Incorrect):** Reverses `F0.5` and `F2`.
- **Option C (Incorrect):** `F0.5`, `F1`, and `F2` differ because `P (1.0) ≠ R (0.5)`.
- **Option D (Incorrect):** Confuses `F0.5` with `P (1.0)` and `F2` with `R (0.5)`.

</details>

---

### 47. Question

Trace the cost-minimization script below across `t in [0.2, 0.5, 0.8]`:

```python
import numpy as np
from sklearn.metrics import confusion_matrix

y_true  = np.array([0, 0, 0, 1, 1, 1])
y_probs = np.array([0.1, 0.3, 0.6, 0.4, 0.7, 0.9])

best_cost = float("inf")
for t in [0.2, 0.5, 0.8]:
    preds = (y_probs >= t).astype(int)
    tn, fp, fn, tp = confusion_matrix(y_true, preds).ravel()
    cost = fp * 30 + fn * 150
    best_cost = min(best_cost, cost)
print(best_cost)
```

What integer does `print(best_cost)` output? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `60`

#### Explanations:
- Step 1: At `t = 0.2`, `preds = [0, 1, 1, 1, 1, 1]` -> `fp = 2, fn = 0`, so `cost = 2 × 30 + 0 × 150 = 60`.
- Step 2: At `t = 0.5`, `preds = [0, 0, 1, 0, 1, 1]` -> `fp = 1, fn = 1`, so `cost = 1 × 30 + 1 × 150 = 180`.
- Step 3: At `t = 0.8`, `preds = [0, 0, 0, 0, 0, 1]` -> `fp = 0, fn = 2`, so `cost = 0 × 30 + 2 × 150 = 300`.
- Step 4: `min(60, 180, 300) = 60`.

</details>

---

### 48. Question

In Question 38 (`y_true = [0, 1, 0, 1, 1]`, `y_probs = [0.2, 0.4, 0.6, 0.8, 0.8]`), `precision_recall_curve` returned `r = [1.0, 1.0, 0.6667, 0.6667, 0.0]` and `p = [0.6, 0.75, 0.6667, 1.0, 1.0]`.

What is the exact `average_precision_score(y_true, y_probs)` (`∑ (Rₙ − Rₙ₋₁) × Pₙ`, step-function AP) versus trapezoidal `auc(r, p)`?

- [ ] **A.** `average_precision_score = 0.9167` (`11/12`), while trapezoidal `auc(r, p) = 0.9028` (`65/72`)
- [ ] **B.** `average_precision_score = 0.9028`, while trapezoidal `auc(r, p) = 0.9167`
- [ ] **C.** Both equal `0.9167` identically
- [ ] **D.** Both equal `0.7500`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `average_precision_score` sums rectangular steps from `R=0` to `R=1`: `(2/3 - 0) × 1.0 + (2/3 - 2/3) × 0.6667 + (1.0 - 2/3) × 0.75 = 2/3 + 0 + 1/4 = 11/12 ≈ 0.9167`. Trapezoidal `auc(r, p)` integrates linearly between points: `(2/3)(1.0) + (1/3)(0.75 + 0.6667)/2 = 2/3 + 17/72 = 65/72 ≈ 0.9028`.
- **Option B (Incorrect):** Swaps `average_precision_score` and trapezoidal `auc(r, p)`.
- **Option C (Incorrect):** `average_precision_score` uses rectangular right-step interpolation whereas `auc()` uses linear trapezoids, so they differ slightly (`0.9167` vs. `0.9028`).
- **Option D (Incorrect):** `0.7500` is the ROC-AUC only if there were one discordant pair (`1 - 1/6 = 0.8333` here actually).

</details>

---

### 49. Question

Inspect the exact probabilities from Cell 14 of `Classification Metrics.ipynb`:

```python
import numpy as np
from sklearn.metrics import confusion_matrix, precision_score, recall_score, f1_score

y_test = np.array([0, 0, 0, 1, 0, 1, 0])
probs = np.array([1.72900978e-06, 1.06430626e-06, 1.20788818e-06, 1.0,
                  9.78215654e-07, 1.0, 8.80303617e-07])
preds = (probs >= 1e-6).astype(int)
```

Which statements accurately describe the resulting evaluation metrics at `t = 1e-6`?

- [ ] **A.** `confusion_matrix(y_test, preds).ravel()` equals `[2, 3, 0, 2]` (`TN=2, FP=3, FN=0, TP=2`).
- [ ] **B.** `precision_score` drops from `1.0000` (at `t >= 0.1`) to `0.4000` (`2 / 5`).
- [ ] **C.** `recall_score` remains `1.0000` (`2 / 2`).
- [ ] **D.** `f1_score` equals `0.5714` (`4 / 7`).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** Five entries (`1.729e-6, 1.064e-6, 1.208e-6, 1.0, 1.0`) are `>= 1e-6`: the `2` actual frauds (`TP=2`) plus `3` genuine rows (`FP=3`), while the remaining `2` genuine rows (`9.782e-7, 8.803e-7`) are predicted `0` (`TN=2, FN=0`).
- **Option B (Correct):** `Precision = 2 / (2 + 3) = 2 / 5 = 0.4000`.
- **Option C (Correct):** `Recall = 2 / (2 + 0) = 1.0000`.
- **Option D (Correct):** `F1 = 2 × 0.4 × 1.0 / (0.4 + 1.0) = 0.8 / 1.4 = 4 / 7 ≈ 0.5714`.

</details>

---

### 50. Question

Trace the end-to-end logistic regression scoring pipeline below (`e⁻² ≈ 0.1353`, `e⁻¹ ≈ 0.3679`):

```python
import numpy as np
from sklearn.metrics import confusion_matrix, f1_score

z = np.array([-2.0, 0.0, 1.0, 2.0])
y_true = np.array([0, 1, 0, 1])

probs = 1 / (1 + np.exp(-z))
y_pred = (probs >= 0.6).astype(int)

cm = confusion_matrix(y_true, y_pred).ravel()
f1 = f1_score(y_true, y_pred)
print(cm, round(f1, 4))
```

What exact output is printed?

- [ ] **A.** `[1 1 1 1] 0.5`
- [ ] **B.** `[2 0 1 1] 0.6667`
- [ ] **C.** `[1 1 0 2] 0.8`
- [ ] **D.** `[0 2 1 1] 0.4`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Computing sigmoid `1 / (1 + e⁻ᶻ)` gives `probs ≈ [0.1192, 0.5000, 0.7311, 0.8808]`. At cutoff `0.6`, `y_pred = [0, 0, 1, 1]`. Comparing against `y_true = [0, 1, 0, 1]` yields `TN=1` (idx 0), `FN=1` (idx 1), `FP=1` (idx 2), `TP=1` (idx 3), so `cm = [1 1 1 1]` and `F1 = 2×1/(2+1+1) = 0.5`.
- **Option B (Incorrect):** At `z=1.0`, `p ≈ 0.7311 >= 0.6`, so index `2` is predicted `1` (`FP=1`), not `0`.
- **Option C (Incorrect):** At `z=0.0`, `p = 0.5000 < 0.6`, so index `1` is predicted `0` (`FN=1`), not `1`.
- **Option D (Incorrect):** At `z=-2.0`, `p ≈ 0.1192 < 0.6`, so index `0` is predicted `0` (`TN=1`), not `1`.

</details>

---
