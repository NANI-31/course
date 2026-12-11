### Overview of Model Evaluation Metrics Beyond Accuracy

This lecture focuses on understanding classification model evaluation metrics beyond accuracy, particularly emphasizing the confusion matrix, precision, recall, and F1 score.

## [](https://students.masaischool.com/lectures/165430?tab=summary#key-topics-covered)Key Topics Covered

### [](https://students.masaischool.com/lectures/165430?tab=summary#1-limitations-of-accuracy)**1. Limitations of Accuracy**

- Accuracy alone can be misleading, especially with imbalanced datasets
- Example: In fraud detection where 77% of transactions are genuine, a model predicting all transactions as genuine would achieve 77% accuracy without providing any business value
- Real value lies in identifying the minority class (fraud transactions)
- A better metric is needed to properly evaluate model performance in imbalanced classification problems

### [](https://students.masaischool.com/lectures/165430?tab=summary#2-understanding-positive-and-negative-predictions)**2. Understanding Positive and Negative Predictions**

- **Positive Prediction**: Predicts fraud (or spam, disease, etc.)
- **Negative Prediction**: Predicts genuine/non-fraud (or inbox, no disease, etc.)
- This terminology is applied consistently across different domains:
  - Fraud detection: Positive = fraud, Negative = genuine
  - Spam filtering: Positive = spam, Negative = inbox
  - Medical diagnosis: Positive = disease, Negative = no disease

### [](https://students.masaischool.com/lectures/165430?tab=summary#3-confusion-matrix---the-four-quadrants)**3. Confusion Matrix - The Four Quadrants**

The confusion matrix is a 2×2 table comparing predictions against actuals:

|                         | Predicted Positive (1) | Predicted Negative (0) |
| ----------------------- | ---------------------- | ---------------------- |
| **Actual Positive (1)** | True Positive (TP)     | False Negative (FN)    |
| **Actual Negative (0)** | False Positive (FP)    | True Negative (TN)     |

**Quadrant Definitions:**

- **True Positive (TP)**: Correctly predicted positive (prediction = 1, actual = 1)
- **False Positive (FP)**: Incorrectly predicted positive (prediction = 1, actual = 0)
- **True Negative (TN)**: Correctly predicted negative (prediction = 0, actual = 0)
- **False Negative (FN)**: Incorrectly predicted negative (prediction = 0, actual = 1)

**Why It's Called "Confusion Matrix"**: The name reflects how mathematicians creatively named it based on the concept of confusion between predictions and actuals.

### [](https://students.masaischool.com/lectures/165430?tab=summary#4-precision)**4. Precision**

**Formula**: TP / (TP + FP)

- Measures how precise the model is when making positive predictions
- Answers: "Of all the positive predictions made, how many were actually correct?"
- Focus: Precision column (positive predictions)
- **Important When**: False positives are risky
  - Example: Spam filter - incorrectly marking legitimate emails as spam is costly
  - If precision is 90%, then 90% of emails marked as spam are actually spam

### [](https://students.masaischool.com/lectures/165430?tab=summary#5-recall)**5. Recall**

**Formula**: TP / (TP + FN)

- Measures the proportion of actual positives correctly identified by the model
- Answers: "Of all actual positive cases, how many did the model correctly identify?"
- Focus: Recall row (actual positives)
- **Important When**: False negatives are risky
  - Example: Cancer detection - missing a cancer patient is dangerous
  - Example: Fraud detection - missing fraudulent transactions is costly

**Key Insight**: Recall shows what percentage of fraud transactions the model successfully catches.

### [](https://students.masaischool.com/lectures/165430?tab=summary#6-f1-score)**6. F1 Score**

**Formula**: 2 × (Precision × Recall) / (Precision + Recall)

- Harmonic mean of precision and recall
- Provides a single metric balancing both precision and recall
- **When to Use**: When both precision and recall are equally important
- **Advantage Over Arithmetic Mean**: Penalizes extreme imbalances between precision and recall
  - If precision = 80% and recall = 20%, harmonic mean ≈ 32% (penalizes the low recall)
  - If precision = 80% and recall = 80%, harmonic mean = 80%

### [](https://students.masaischool.com/lectures/165430?tab=summary#7-precision-recall-trade-off)**7. Precision-Recall Trade-off**

- **Fundamental Concept**: Improving one metric often comes at the cost of the other
- **Trade-off Decision**: Choose based on business requirements
  - **Precision Important**: Accept missing some positives (lower recall) to ensure predictions are accurate
  - **Recall Important**: Accept false alarms (lower precision) to catch as many positives as possible
  - **Both Important**: Use precision-recall curve to find optimal balance

### [](https://students.masaischool.com/lectures/165430?tab=summary#8-thresholdcutoff-analysis)**8. Threshold/Cutoff Analysis**

- Logistic regression outputs probabilities (0 to 1) rather than binary predictions
- Default cutoff is 0.5, but it can be adjusted
- **How Cutoff Affects Performance**:
  - **Lower cutoff** (e.g., 0.1): More positive predictions → Higher recall, lower precision
  - **Higher cutoff** (e.g., 0.9): Fewer positive predictions → Lower recall, higher precision
- **Precision-Recall Curve**: Plotting precision and recall for different cutoff values helps identify optimal threshold

### [](https://students.masaischool.com/lectures/165430?tab=summary#9-domain-specific-metric-selection)**9. Domain-Specific Metric Selection**

| **Domain**            | **False Positive Risk**                 | **False Negative Risk**          | **Important Metric** |
| --------------------- | --------------------------------------- | -------------------------------- | -------------------- |
| **Spam Filter**       | High (legitimate emails marked as spam) | Low                              | Precision            |
| **Cancer Detection**  | Low (cautionary measure)                | High (missed diagnosis is fatal) | Recall               |
| **Fraud Detection**   | Medium (customer frustration)           | Medium (financial loss)          | Both (F1 Score)      |
| **Disease Diagnosis** | Low (patient monitored)                 | High (undiagnosed disease)       | Recall               |

### [](https://students.masaischool.com/lectures/165430?tab=summary#10-classification-report)**10. Classification Report**

Using `classification_report()` from scikit-learn provides:

- Precision, Recall, F1 Score for each class
- Support (number of samples in each class)
- Macro and weighted averages

### [](https://students.masaischool.com/lectures/165430?tab=summary#11-why-true-negatives-are-often-overlooked)**11. Why True Negatives Are Often Overlooked**

- True negatives (correctly identifying non-cases) typically provide limited business value
- Example: A healthy person diagnosed as healthy has minimal value compared to correctly identifying a sick person
- This is why accuracy formula (TP + TN) / Total is insufficient

## [](https://students.masaischool.com/lectures/165430?tab=summary#practical-implementation-steps)Practical Implementation Steps

1. Import necessary libraries: `LogisticRegression`, confusion matrix functions, precision/recall/F1 score metrics
2. Split data into training and testing sets
3. Train logistic regression model on training data
4. Generate predictions on test data
5. Build confusion matrix comparing actual vs predicted values
6. Calculate precision, recall, and F1 score
7. Adjust threshold if needed based on business requirements
8. Visualize precision-recall curve to find optimal cutoff

## [](https://students.masaischool.com/lectures/165430?tab=summary#key-takeaways)Key Takeaways

- **Accuracy is misleading** in imbalanced datasets; use confusion matrix-based metrics instead
- **Precision and Recall** address different aspects of model performance
- **F1 Score** balances both metrics using harmonic mean
- **Trade-offs are necessary**: Choose metrics based on what's risky in your business context
- **Threshold adjustment** allows fine-tuning precision-recall balance
- Understanding **false positives vs false negatives** is critical for selecting the right metric
