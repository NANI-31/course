In Scikit-learn, Precision and Recall are two important evaluation metrics used to measure how well a classification model performs.

Both are especially useful when working with classification problems such as:

- Spam vs. Not Spam
- Fraud vs. Not Fraud
- Disease vs. No Disease
- Pass vs. Fail

Let's understand them with a simple example.

## 1. Precision

Precision tells us: Out of all the predictions that the model classified as Positive, how many were actually Positive?

Formula:

$$
Precision = \frac{TP}{TP+FP}
$$

Where:

- TP (True Positive): Model predicted Positive, and it was actually Positive.
- FP (False Positive): Model predicted Positive, but it was actually Negative.

Example:

Suppose an email classification model predicts that 100 emails are spam.

- 80 emails are actually spam.
- 20 emails are not spam.

Then:

$$
Precision = \frac{80}{80+20}=0.8
$$

Precision = 80%This means 80% of the emails predicted as spam were actually spam.

When is Precision important?

When False Positives are costly.

Example: If a model incorrectly marks an important business email as spam, that's a problem.

## 2. Recall

Recall tells us: Out of all the actual Positive cases, how many did the model correctly identify?

Formula:

$$
Recall = \frac{TP}{TP+FN}
$$

Where:

- TP (True Positive): Model predicted Positive, and it was actually Positive.
- FN (False Negative): Model predicted Negative, but it was actually Positive.

Example:

Suppose there are 100 actual spam emails.

- Model correctly identifies 80 as spam.
- Model misses 20 spam emails.

Then:

$$
Recall = \frac{80}{80+20}=0.8
$$

Recall = 80%This means the model successfully identified 80% of all actual spam emails.

When is Recall important?

When False Negatives are costly.

Example: In disease detection, missing a patient who actually has a disease can be dangerous.

## 3. Difference between Precision and Recall

| Precision                                    | Recall                                        |
| -------------------------------------------- | --------------------------------------------- |
| Focuses on predicted positives               | Focuses on actual positives                   |
| Measures correctness of positive predictions | Measures how many actual positives were found |
| Concerned with False Positives               | Concerned with False Negatives                |
| Useful when false alarms are costly          | Useful when missing positive cases is costly  |

### Easy way to remember

- Precision: When the model says YES, how often is it correct?
- Recall: Of all the actual YES cases, how many did the model find?

## 4. Understanding with a confusion matrix

Let's consider this example:

Confusion Matrix

|Actual vs. Predicted|Predicted Positive|Predicted Negative|
|---|---|---|
|Actual Positive|**80** True Positive|**20** False Negative|
Actual Negative|**20** False Positive|**80** True Negative|


```text
Confusion Matrix
Actual vs. Predicted
                     Predicted Positive    Predicted Negative
                   ┌─────────────────────┬────────────────────┐
Actual Positive    |        80           |        20          |
                   |   True Positive     |   False Negative   |
                   ├─────────────────────┼────────────────────┤
Actual Negative    |        20           |        80          |
                   |   False Positive    |   True Negative    |
                   └─────────────────────┴────────────────────┘
```
- Precision = 80 / (80 + 20) = 80%
- Recall = 80 / (80 + 20) = 80%

## 5. How to calculate Precision and Recall in Scikit-learn

Scikit-learn provides built-in functions for both metrics.


```python
from sklearn.metrics import precision_score, recall_score

# Actual values
y_true = [1, 1, 1, 1, 0, 0, 0, 0]

# Model predictions
y_pred = [1, 1, 1, 0, 1, 0, 0, 0]

# Calculate precision
precision = precision_score(y_true, y_pred)

# Calculate recall
recall = recall_score(y_true, y_pred)

print("Precision:", precision)
print("Recall:", recall)
```

Output:


```text
Precision: 0.75
Recall: 0.75
```

Here:

- TP = 3
- FP = 1
- FN = 1
- TN = 3

Therefore:

$$
Precision = \frac{3}{3+1}=0.75
$$

$$
Recall = \frac{3}{3+1}=0.75
$$

## 6. Bonus: F1 Score

Sometimes we want a balance between Precision and Recall.

For that, we use the F1 Score.

$$
F1 = 2 \times \frac{Precision \times Recall}{Precision+Recall}
$$

Scikit-learn implementation:

```python
from sklearn.metrics import f1_score

f1 = f1_score(y_true, y_pred)

print("F1 Score:", f1)
```

F1 Score is useful when you want to balance Precision and Recall.

## 7. Test your understanding

Let's check whether you understood the difference.

**Question**: Suppose a disease detection model identifies 90 patients as having a disease. Out of these, 80 actually have the disease.

Which metric tells us how reliable these 90 positive predictions are?

1. Precision
2. Recall
3. F1 Score
4. Accuracy

The most important takeaway:

- Precision = How many predicted positives were correct?
- Recall = How many actual positives did we successfully find?
- F1 Score = Balance between Precision and Recall.
