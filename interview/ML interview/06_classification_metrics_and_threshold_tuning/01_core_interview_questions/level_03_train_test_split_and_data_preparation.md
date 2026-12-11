# Level 3: Train-Test Split & Data Preparation (21–30)
## Topic 06: Classification Metrics & Threshold Tuning

> **Curriculum Source**: Grounded strictly in [Session 20: Classification Metrics](file:///d:/Data/Github/course/sessions/.md/2/20.%20Classification%20Metrics)  
> **Parent Directory**: [01_core_interview_questions/](file:///d:/Data/Github/course/ML%20interview/06_classification_metrics_and_threshold_tuning/01_core_interview_questions/README.md)  
> **Target Audience**: Junior (L3) & Mid-Level (L4) Applied Machine Learning Engineers  
> **Phase**: Phase 2 (Verified Comprehensive Answer Keys)

---

### Question 21: What is Stratified Splitting, and why is `stratify=y` mandatory when evaluating classifiers on imbalanced datasets?
- **Core Question**: Explain what `train_test_split(X, y, test_size=0.2, stratify=y)` does to class distributions in both training and test partitions compared to a non-stratified random split.
- **Follow-up 21.1**: On a small dataset of 35 transactions containing 27 genuine (`0`) and 8 fraud (`1`) records, what catastrophic test set failure can happen if `stratify=y` is omitted?
- **Follow-up 21.2**: If a test set ends up with 0 fraud records due to an unstratified split, what happens when you attempt to compute `confusion_matrix(y_test, y_pred)` or `recall_score(y_test, y_pred)`?

#### Direct Answer (Elevator Pitch)
Stratified splitting enforces that both the training and testing partitions preserve the exact proportion of each class label present in the original dataset. Passing `stratify=y` to `train_test_split` is mandatory on imbalanced datasets to prevent random chance from isolating rare minority class cases in one partition and leaving the other devoid of positive samples.

#### Technical Intuition & Mechanics
When sampling randomly from a population with a small minority class, the hypergeometric probability of drawing zero minority instances in a 20% test slice is non-trivial. Stratified sampling partitions the data by class first (e.g., grouping the 27 genuine records into Bucket 0 and the 8 fraud records into Bucket 1), draws 20% from Bucket 0 and 20% from Bucket 1 independently, and recombines them. This guarantees that the test set has exactly $20\% \times 27 \approx 5$ genuine and $20\% \times 8 \approx 2$ fraud records.

#### Follow-Up Probes & Solutions
- **Follow-up 21.1 Solution**: Without `stratify=y`, a random seed (e.g., `random_state=12`) can randomly assign all 8 fraud cases to `X_train` and leave `X_test` with 7 genuine transactions and 0 fraud transactions.
- **Follow-up 21.2 Solution**: If `y_test` has 0 fraud cases:
  1. `confusion_matrix(y_test, y_pred)` will output a 1×1 or 1×2 array instead of a 2×2 grid because the positive class does not exist.
  2. `recall_score(y_test, y_pred)` encounters division by zero ($TP + FN = 0$) and raises a `ValueError` or emits an `UndefinedMetricWarning`, rendering evaluation mathematically impossible.

#### Trade-offs & Production Considerations
- **Multi-class Limitations**: `stratify=y` requires at least 2 samples per class to perform a split. For extremely rare classes ($N=1$), stratified splitting fails with a ValueError.

#### Scikit-Learn Implementation (Zero NumPy)
```python
import pandas as pd
from sklearn.model_selection import train_test_split

# 35 rows: 27 genuine, 8 fraud
X = pd.DataFrame({"amount": [10.0] * 35, "hour_of_day": [12] * 35})
y = pd.Series([0] * 27 + [1] * 8)

# Mandatory stratification
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

print("Train balance:\n", y_train.value_counts(normalize=True))
print("Test balance :\n", y_test.value_counts(normalize=True))
# Both preserve ~77% Class 0 and ~23% Class 1
```

#### Interviewer Trap & Red Flags
- **Red Flag**: Claiming that increasing `test_size` eliminates the need for `stratify=y`.
- **Red Flag**: Failing to recognize why an unstratified split breaks confusion matrix dimensions.

---

### Question 22: How does `random_state` interact with class balance and metric reproducibility during model evaluation?
- **Core Question**: Explain the precise role of `random_state=42` in `train_test_split`. Does fixing `random_state` eliminate the need for `stratify=y`?
- **Follow-up 22.1**: If an engineer changes `random_state` from 42 to 43 on a small unstratified dataset, why might model accuracy jump from 75% to 92% without any improvement in model learning?
- **Follow-up 22.2**: Why is relying on a single lucky `random_state` split considered a major data science anti-pattern in technical interviews?

#### Direct Answer (Elevator Pitch)
`random_state` seeds the pseudo-random number generator, ensuring that the exact same rows are allocated to the train and test sets every time the code runs. Fixing `random_state` guarantees **reproducibility**, but it does **not** guarantee **stratification**; an unstratified split with a fixed seed will simply reproduce an unrepresentative, skewed split consistently.

#### Technical Intuition & Mechanics
Pseudo-random generators shuffle index arrays before splitting. If a dataset has only 8 positive samples, Seed 42 might happen to place 1 positive in the test set, while Seed 43 places 4 positives in the test set. Because the test distribution changes, all evaluation metrics fluctuate wildly based purely on the seed choice rather than model quality.

#### Follow-Up Probes & Solutions
- **Follow-up 22.1 Solution**: In an unstratified split, changing the seed from 42 to 43 can alter the test set composition from 3 fraud / 4 genuine to 0 fraud / 7 genuine. A model predicting the majority class scores 4/7 (57%) on the first split and 7/7 (100%) on the second. The 17-point jump is an artifact of sampling noise, not model performance.
- **Follow-up 22.2 Solution**: Cherry-picking a "lucky seed" that inflates test metrics is a severe anti-pattern called seed-hacking. In technical interviews, candidates must demonstrate cross-validation (`StratifiedKFold`) across multiple splits rather than reporting a single lucky train-test split.

#### Trade-offs & Production Considerations
- **Seed Standard**: In production experiments, fix `random_state=42` for auditability, but combine it unconditionally with `stratify=y` or perform repeated K-fold validation.

#### Scikit-Learn Implementation (Zero NumPy)
```python
from sklearn.model_selection import train_test_split

y = [0] * 27 + [1] * 8
X = [[0]] * 35

# Without stratify: Seed 12 puts 0 fraud in test; Seed 42 puts 2 fraud in test
_, _, _, y_test_12 = train_test_split(X, y, test_size=0.2, random_state=12)
_, _, _, y_test_42 = train_test_split(X, y, test_size=0.2, random_state=42)

print("Seed 12 Fraud Count in Test:", y_test_12.count(1))  # 0 (Unrepresentative!)
print("Seed 42 Fraud Count in Test:", y_test_42.count(1))  # 2
```

#### Interviewer Trap & Red Flags
- **Red Flag**: Believing `random_state=42` makes splits balanced.
- **Red Flag**: Changing random seeds repeatedly until test accuracy looks acceptable.

---

### Question 23: What causes `ZeroDivisionError` or undefined metric warnings in Scikit-Learn during threshold evaluation, and how do you resolve it?
- **Core Question**: What mathematical condition causes `precision_score(y_test, y_pred)` to encounter a division by zero (`0 / 0`), and what warning does scikit-learn emit by default?
- **Follow-up 23.1**: What parameter in `precision_score`, `recall_score`, and `f1_score` suppresses this warning and explicitly sets the fallback value (e.g., `zero_division=0`)?
- **Follow-up 23.2**: At very strict classification thresholds (e.g., cutoff = 0.95), why is division by zero in Precision common, and what does it tell you about model predictions?

#### Direct Answer (Elevator Pitch)
A `ZeroDivisionError` or `UndefinedMetricWarning` occurs in Precision when a model **makes zero positive predictions** ($TP + FP = 0$). In this scenario, `Precision = 0 / 0`, which is mathematically undefined. Passing `zero_division=0` (or `zero_division=1`) to Scikit-Learn metric functions cleanly resolves this by assigning a defined fallback value.

#### Technical Intuition & Mechanics
Precision is $\frac{TP}{TP + FP}$. When an engineer sweeps classification cutoffs and tests a very high threshold (e.g., $t = 0.95$), no sample's predicted probability meets the strict criteria. The model predicts $0$ for every sample in the test set. Because $TP = 0$ and $FP = 0$, the denominator collapses to zero. By default, Scikit-Learn emits an `UndefinedMetricWarning` and returns `0.0`.

#### Follow-Up Probes & Solutions
- **Follow-up 23.1 Solution**: Scikit-Learn provides the parameter `zero_division=0` across `precision_score`, `recall_score`, `f1_score`, and `classification_report`. When set, it silences warnings and returns `0.0` whenever division by zero occurs.
- **Follow-up 23.2 Solution**: At $t = 0.95$, zero division indicates that the model is **infinitely conservative**—no observation in the test set is deemed confident enough to cross the 95% threshold. Precision is 0.0 (or undefined) because the model took zero risks.

#### Trade-offs & Production Considerations
- **Automated Sweepers**: When writing automated grid-search loops or threshold sweepers, always pass `zero_division=0` to prevent script execution crashes at extreme boundary thresholds.

#### Scikit-Learn Implementation (Zero NumPy)
```python
from sklearn.metrics import precision_score

y_test = [0, 0, 1, 1]
y_pred = [0, 0, 0, 0]  # No positive predictions!

# Unhandled: emits UndefinedMetricWarning
# Handled cleanly:
prec = precision_score(y_test, y_pred, zero_division=0)
print("Handled Precision at strict cutoff:", prec)  # 0.0
```

#### Interviewer Trap & Red Flags
- **Red Flag**: Letting unhandled zero division warnings flood production log files.
- **Red Flag**: Assuming division by zero indicates a bug in Scikit-Learn rather than an empty positive prediction set.

---

### Question 24: How does data scaling and preprocessing impact probability calibration in Logistic Regression?
- **Core Question**: Why does feature scaling (e.g., `StandardScaler`) directly affect the magnitude of learned logistic regression weights ($B_0, B_1, \dots, B_m$), and how does this influence the resulting sigmoid probabilities?
- **Follow-up 24.1**: If feature $X_1$ is measured in dollars (\$100,000) and feature $X_2$ is measured in hours of day (0–23), what happens to unregularized versus regularized logistic regression probability estimates without scaling?
- **Follow-up 24.2**: Does feature scaling change the relative ranking of probabilities across test observations, or does it primarily impact convergence and regularized weight shrinkage?

#### Direct Answer (Elevator Pitch)
Feature scaling directly dictates how regularization penalties (L2/L1) constrain logistic regression coefficients. Because Scikit-Learn applies L2 regularization by default (`C=1.0`), unscaled features with large numerical magnitudes receive disproportionate weight penalties, which distorts probability calibration and slows gradient descent convergence.

#### Technical Intuition & Mechanics
In logistic regression, the probability is $p = \sigma(z) = \frac{1}{1 + e^{-z}}$, where $z = B_0 + B_1 X_1 + B_2 X_2$.
The L2 regularization penalty adds $\lambda \sum B_j^2$ to the loss function.
- If $X_1$ (`amount`) ranges from 10 to 50,000 and $X_2$ (`hour`) ranges from 0 to 23, $B_1$ must be tiny ($10^{-5}$) to prevent exponent overflow.
- Regularization penalizes all coefficients with the same penalty $\lambda$. The tiny coefficient $B_1$ is penalized negligibly, while $B_2$ is heavily suppressed.
- Without scaling, the optimizer struggles to calibrate probabilities, clustering sigmoid outputs around the center ($0.48–0.52$).

#### Follow-Up Probes & Solutions
- **Follow-up 24.1 Solution**: In regularized logistic regression without scaling, the feature with the smallest magnitude ($X_2$) has its coefficient shrunk close to zero, rendering it effectively ignored, while the unscaled large feature dominates. Probabilities become poorly calibrated, skewing decision thresholds.
- **Follow-up 24.2 Solution**: For an unregularized model, scaling does not alter monotonic probability ranking. However, for Scikit-Learn's default regularized model, scaling alters both the coefficient shrinkage ratios and probability rankings, directly impacting ROC AUC and threshold tuning.

#### Trade-offs & Production Considerations
- **Pipeline Architecture**: Always wrap `StandardScaler` and `LogisticRegression` inside a Scikit-Learn `Pipeline` to prevent test set data leakage during feature scaling.

#### Scikit-Learn Implementation (Zero NumPy)
```python
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

df = pd.DataFrame({
    "amount": [15.0, 25000.0, 45.0, 12000.0],
    "hour_of_day": [2, 14, 5, 23],
    "is_fraud": [0, 1, 0, 1],
})

X = df[["amount", "hour_of_day"]]
y = df["is_fraud"]

# Proper pipeline ensures scaling before logistic probability calculation
pipeline = Pipeline([
    ("scaler", StandardScaler()),
    ("classifier", LogisticRegression()),
])

pipeline.fit(X, y)
probs = pipeline.predict_proba(X)[:, 1]
print("Calibrated probabilities:", [round(p, 4) for p in probs])
```

#### Interviewer Trap & Red Flags
- **Red Flag**: Fitting `LogisticRegression` directly on raw unscaled monetary values alongside low-cardinality integer features.
- **Red Flag**: Believing feature scaling is only necessary for distance-based models (K-Means/KNN) and not for regularized logistic regression.

---

### Question 25: Why must metric evaluation strictly occur on the test partition, and what constitutes evaluation data leakage?
- **Core Question**: What happens if an engineer evaluates confusion matrix metrics, precision, and recall on the training set (`X_train, y_train`) rather than the test set (`X_test, y_test`)?
- **Follow-up 25.1**: If a complex classifier achieves 99% precision and 99% recall on `X_train` but 60% precision and 50% recall on `X_test`, what diagnosis does this performance gap indicate?
- **Follow-up 25.2**: Can tuning a probability threshold directly on the final test set constitute a subtle form of data leakage? How should a validation split be used instead?

#### Direct Answer (Elevator Pitch)
Evaluating classification metrics on the training set measures **memorization rather than generalization**. Evaluation data leakage occurs when test set observations directly or indirectly influence model parameters or decision thresholds, producing falsely optimistic metric estimates that fail in live production.

#### Technical Intuition & Mechanics
A classification algorithm optimizes its parameters to minimize training error. High-capacity models (decision trees, deep networks) can achieve 100% Precision and 100% Recall on `X_train` by creating tiny, overfitted decision boundaries around every training observation. Metric evaluation on `X_train` completely conceals this overfitting. Only an untouched, held-out test set reveals how the model handles unseen data points.

#### Follow-Up Probes & Solutions
- **Follow-up 25.1 Solution**: A massive drop from 99% training precision/recall to 60%/50% test precision/recall is a textbook diagnosis of **severe overfitting (high variance)**. The model memorized the training noise and failed to learn robust decision boundaries.
- **Follow-up 25.2 Solution**: **Yes, absolutely.** Tuning the decision cutoff $t$ across 100 candidate values to maximize test-set F1 leaks test set ground truth into the decision rule. The selected threshold overfits to the random idiosyncrasies of that specific test partition. A third split (Validation Set) must be used to select $t^*$, and the Test Set is reserved solely for final unbiased reporting.

#### Trade-offs & Production Considerations
- **Golden Rule**: Treat the test partition as an encrypted vault opened exactly once at the end of the project.

#### Scikit-Learn Implementation (Zero NumPy)
```python
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report

# Proper separation: fit on train, report on test
model = LogisticRegression()
model.fit(X_train, y_train)

# Honest evaluation on unseen holdout
y_test_pred = model.predict(X_test)
print(classification_report(y_test, y_test_pred, zero_division=0))
```

#### Interviewer Trap & Red Flags
- **Red Flag**: Reporting metrics computed on `X_train` in an interview without clarifying it is a training fit check.
- **Red Flag**: Tuning probability thresholds directly on the final holdout test set.

---

### Question 26: How do you partition a binary classification dataset into Train, Validation, and Test sets to support threshold tuning?
- **Core Question**: Outline the standard two-step splitting protocol using `train_test_split` to create a 60% Train, 20% Validation, and 20% Test split with stratification across both stages.
- **Follow-up 26.1**: Which partition is used to fit the model parameters ($B_0, B_1, \dots$)? Which partition is used to select the optimal decision cutoff $t$? Which partition provides the unbiased final report?
- **Follow-up 26.2**: Why is evaluating the final model at the tuned threshold $t^*$ on the same validation set that selected $t^*$ an optimistic bias?

#### Direct Answer (Elevator Pitch)
To support threshold tuning without data leakage, data must be partitioned into three stratified sets: **Train (60%)**, **Validation (20%)**, and **Test (20%)**. This is implemented via a two-step split: first separating 20% for the test set, then splitting the remaining 80% into a 75:25 ratio (`0.80 * 0.25 = 0.20`) with `stratify` applied at both steps.

#### Technical Intuition & Mechanics
```rust
THREE-WAY DATA PARTITIONING PROTOCOL:
Full Dataset (100%)
├── Step 1: Split 20% -> Test Set (20%) [LOCKED IN VAULT]
└── Remaining 80%
    ├── Step 2: Split 25% of 80% -> Validation Set (20%) [FOR THRESHOLD TUNING]
    └── Remaining 75% of 80%     -> Training Set (60%)   [FOR FITTING PARAMETERS]
```
Each split has a dedicated role:
1. **Train**: Used exclusively by `model.fit()` to learn logistic regression weights.
2. **Validation**: Used to sweep probability thresholds ($t \in [0.1, 0.9]$) and identify the cutoff $t^*$ that maximizes F1 or minimizes business cost.
3. **Test**: Evaluated once at $t^*$ to provide the true production performance benchmark.

#### Follow-Up Probes & Solutions
- **Follow-up 26.1 Solution**:
  - *Train Set*: Learns the weights $B_0, B_1, \dots, B_m$.
  - *Validation Set*: Selects the operational cutoff $t^*$.
  - *Test Set*: Unbiased evaluation of the model operating at $t^*$.
- **Follow-up 26.2 Solution**: Because $t^*$ was explicitly chosen because it maximized performance on the validation set, that validation score includes an optimization bias. The test set provides the true out-of-sample performance verification.

#### Trade-offs & Production Considerations
- **Small Data Alternative**: When total sample size is very small, use Stratified K-Fold Cross-Validation out-of-fold probability predictions to select $t^*$ instead of a dedicated validation set.

#### Scikit-Learn Implementation (Zero NumPy)
```python
import pandas as pd
from sklearn.model_selection import train_test_split

X = pd.DataFrame({"feat": [i for i in range(100)]})
y = pd.Series([0] * 80 + [1] * 20)

# Step 1: Hold out 20% for final test
X_temp, X_test, y_temp, y_test = train_test_split(
    X, y, test_size=0.20, random_state=42, stratify=y
)

# Step 2: Split remaining 80% into 60% train and 20% validation (20/80 = 0.25)
X_train, X_val, y_train, y_val = train_test_split(
    X_temp, y_temp, test_size=0.25, random_state=42, stratify=y_temp
)

print(f"Train: {len(X_train)} (60%), Val: {len(X_val)} (20%), Test: {len(X_test)} (20%)")
```

#### Interviewer Trap & Red Flags
- **Red Flag**: Using a 50:50 split between Train and Test, leaving no data for threshold selection.
- **Red Flag**: Forgetting to re-calculate the relative test_size percentage (`0.25` of 80%) in the second split.

---

### Question 27: On an imbalanced dataset, how does sample size in the test split constrain the minimum detectable change in Recall?
- **Core Question**: If a test set contains only 10 actual positive cases (e.g., 10 fraud events), what is the discrete step size of Recall for each additional case caught or missed?
- **Follow-up 27.1**: If catching one extra positive case increases Recall by 10 percentage points (0.10), why are metric comparisons on tiny test sets highly volatile and untrustworthy?
- **Follow-up 27.2**: What minimum positive support would you recommend in a test partition before presenting a Recall benchmark to engineering leadership?

#### Direct Answer (Elevator Pitch)
The discrete step size of Recall is $\frac{1}{\text{Actual Positives}}$. If a test set contains only 10 actual positive cases ($TP + FN = 10$), each individual sample caught or missed shifts Recall by exactly $\frac{1}{10} = 10\%$ (0.10). Metric comparisons on tiny minority sample sizes are statistically volatile and unreliable.

#### Technical Intuition & Mechanics
Recall is discrete: $TP \in \{0, 1, 2, \dots, N_{\text{pos}}\}$.
- With $N_{\text{pos}} = 10$, Recall can only take values in $\{0.0, 0.1, 0.2, \dots, 0.9, 1.0\}$.
- A model catching 7 cases scores 70% Recall; catching 8 cases scores 80% Recall.
- An engineer who claims a new algorithm is "10% better" may have simply caught one extra random sample due to test set noise.

#### Follow-Up Probes & Solutions
- **Follow-up 27.1 Solution**: With only 10 positive cases, a single misclassified sample causes a massive 10-percentage-point swing. The 95% binomial confidence interval for 8 out of 10 hits spans from roughly 44% to 97%, meaning the reported 80% score has virtually zero statistical precision.
- **Follow-up 27.2 Solution**: In production engineering, a test set should ideally contain at least **100 to 200 actual positive cases** (yielding a step size $\le 0.5\%–1.0\%$) to detect statistically significant improvements in Recall.

#### Trade-offs & Production Considerations
- **Data Augmentation vs Collection**: If positive events are extremely rare in historical logs, use cross-validation or collect data over a longer time window rather than reporting volatile single-split metrics.

#### Scikit-Learn Implementation (Zero NumPy)
```python
# Demonstrating the discrete granularity of Recall on small positive support
support_cases = [10, 50, 100, 1000]

print("Minimum Detectable Recall Step Size:")
for n_pos in support_cases:
    step = 1.0 / n_pos
    print(f"Support = {n_pos:4d} positives -> Step Size = {step:.2%}")
```

#### Interviewer Trap & Red Flags
- **Red Flag**: Celebrating a 5% increase in Recall on a test set that contains only 8 positive cases.
- **Red Flag**: Failing to calculate confidence intervals on metrics derived from low support counts.

---

### Question 28: How does class rebalancing (e.g., `class_weight='balanced'`) in Scikit-Learn compare to post-hoc probability threshold tuning?
- **Core Question**: What does passing `class_weight='balanced'` to `LogisticRegression` do to the training loss function, and how does it shift the model's intercept and coefficients?
- **Follow-up 28.1**: How does adjusting the probability decision cutoff $t$ after model training achieve a similar operational effect to adjusting `class_weight` during training?
- **Follow-up 28.2**: Why do many production machine learning teams prefer post-hoc threshold tuning over retraining with modified class weights when business requirements change frequently?

#### Direct Answer (Elevator Pitch)
`class_weight='balanced'` alters the training objective function by weighting minority class loss terms inversely proportional to class frequencies, forcing the optimization to heavily penalize errors on minority samples. Post-hoc threshold tuning leaves the trained model untouched and instead shifts the probability decision cutoff $t$ at inference time.

#### Technical Intuition & Mechanics
- **`class_weight='balanced'`**: Multiplies the log-loss for positive samples by $w_1 = \frac{N}{2 \cdot N_1}$. This shifts the learned intercept $B_0$ upward, pushing predicted probabilities higher so that more samples exceed the default 0.5 threshold.
- **Threshold Tuning ($t^*$)**: Trains an unweighted model to learn true posterior probabilities $P(y=1|x)$, and applies an explicit decision cutoff (e.g., $t = 0.15$). Mathematically, setting a cutoff of $t = 0.15$ on unweighted probabilities is equivalent to retraining with positive class weight $w_1 \approx \frac{1 - t}{t} = \frac{0.85}{0.15} \approx 5.67$.

#### Follow-Up Probes & Solutions
- **Follow-up 28.1 Solution**: Both approaches move the decision boundary into the negative class territory to increase Recall. `class_weight` moves the boundary during model fitting by altering loss gradients; threshold tuning moves the boundary after model fitting by changing the comparison scalar.
- **Follow-up 28.2 Solution**: Post-hoc threshold tuning is vastly superior when operational requirements are dynamic. Retraining an enterprise model with new weights takes hours or days. Shifting a threshold parameter $t$ in a configuration file takes milliseconds, allowing real-time operational response to investigator staffing or seasonal fraud spikes.

#### Trade-offs & Production Considerations
- **Probability Calibration**: `class_weight='balanced'` distorts probability calibration (predicted probabilities no longer reflect real-world event frequencies). Unweighted models preserve calibrated probabilities, making post-hoc thresholding more interpretable.

#### Scikit-Learn Implementation (Zero NumPy)
```python
from sklearn.linear_model import LogisticRegression

# Approach 1: Shift weights during training
model_weighted = LogisticRegression(class_weight="balanced")
model_weighted.fit(X_train, y_train)

# Approach 2: Unweighted training + post-hoc threshold tuning (Recommended)
model_raw = LogisticRegression()
model_raw.fit(X_train, y_train)

probs_raw = model_raw.predict_proba(X_test)[:, 1]
preds_tuned = [1 if p >= 0.20 else 0 for p in probs_raw]
```

#### Interviewer Trap & Red Flags
- **Red Flag**: Retraining an entire model pipeline every time business stakeholders ask to adjust the false alarm tolerance.
- **Red Flag**: Assuming `class_weight='balanced'` is mandatory before threshold tuning can be attempted.

---

### Question 29: What is the impact of dropping unique identifier columns (`transaction_id`, `customer_id`) on classification metric evaluation?
- **Core Question**: If an identifier column with high cardinality (e.g., `transaction_id`) is accidentally included in feature matrix `X`, how does it corrupt evaluation on tree-based models vs. regularized logistic regression?
- **Follow-up 29.1**: In Session 20's `transactions.csv`, what features are legitimately predictive of fraud (`amount`, `hour_of_day`), and why must `transaction_id` be discarded during feature selection?
- **Follow-up 29.2**: How can identifier leakage produce near-perfect training accuracy while producing complete classification failure in production?

#### Direct Answer (Elevator Pitch)
Unique identifier columns (`transaction_id`, `customer_id`, `ssn`) are random database primary keys with zero causal or generalizable predictive power. Including them allows complex models to memorize individual records directly, creating 100% training metrics while completely failing to predict fraud on new, unseen transactions in production.

#### Technical Intuition & Mechanics
Identifiers have cardinality equal to sample size ($N$).
- **In Decision Trees / Random Forests**: The tree algorithm splits on `transaction_id == 1042`, cleanly isolating single positive samples into pure leaf nodes. It achieves 100% Precision and 100% Recall on `X_train` through pure lookup table memorization.
- **In Logistic Regression**: If one-hot encoded or treated as numeric, `transaction_id` introduces spurious correlation noise, inflating variance.
- When evaluated on unseen production data, new transactions carry new IDs that never appeared during training, causing the model's memorized rules to fail completely.

#### Follow-Up Probes & Solutions
- **Follow-up 29.1 Solution**: In Session 20's `transactions.csv`, legitimate behavioral signals are `amount` (e.g., fraud amounts skew higher) and `hour_of_day` (e.g., fraud spikes at 3 AM). `transaction_id` is an arbitrary sequence number generated by a SQL database. It must be dropped before calling `train_test_split`.
- **Follow-up 29.2 Solution**: The model associates specific IDs with fraud. In training, this produces 100% accuracy. In production, every incoming transaction has an unseen ID. The model predicts negative by default, resulting in a 0% fraud detection rate in production.

#### Trade-offs & Production Considerations
- **Automated Sanity Check**: In production preprocessing pipelines, always assert that no feature has uniqueness ratio equal to 1.0:
  `assert not any(df[col].nunique() == len(df) for col in feature_cols)`.

#### Scikit-Learn Implementation (Zero NumPy)
```python
import pandas as pd

# Simulating raw transactional data
df = pd.DataFrame({
    "transaction_id": [101, 102, 103, 104],
    "amount": [15.50, 450.00, 22.00, 1200.00],
    "hour_of_day": [12, 3, 15, 2],
    "is_fraud": [0, 1, 0, 1],
})

# Mandatory feature curation: drop primary keys!
feature_cols = ["amount", "hour_of_day"]
X = df[feature_cols]
y = df["is_fraud"]

print("Curated Feature Matrix:\n", X)
```

#### Interviewer Trap & Red Flags
- **Red Flag**: Feeding raw database dumps directly into Scikit-Learn without dropping ID keys.
- **Red Flag**: Believing an ID column contains predictive signal because training accuracy improved when it was added.

---

### Question 30: How do you verify that a dataset's target variable is binary and correctly formatted for Scikit-Learn metric functions?
- **Core Question**: What pandas commands verify the binary format, data type, missingness, and class balance of a target column `df['is_fraud']` before splitting?
- **Follow-up 30.1**: What happens if `y` contains string labels (`'fraud'`, `'legitimate'`) instead of integers (`1`, `0`) when passed to `roc_auc_score` vs `precision_score`?
- **Follow-up 30.2**: How does Scikit-Learn's `pos_label` parameter prevent metric miscalculation when working with non-standard binary encodings (e.g., `['no', 'yes']` or `[1, 2]`)?

#### Direct Answer (Elevator Pitch)
Before fitting models or calculating classification metrics, the target variable must be validated for: (1) exactly two unique classes, (2) zero missing values, (3) proper numeric integer encoding (`0` and `1`), and (4) verified class balance using `df['is_fraud'].value_counts(dropna=False, normalize=True)`.

#### Technical Intuition & Mechanics
Scikit-Learn metric functions handle labels differently:
- `precision_score` and `recall_score` assume by default that the positive class is labeled integer `1` (`pos_label=1`). If strings are passed without `pos_label`, Scikit-Learn raises a `ValueError: pos_label=1 is not a valid label: It should be one of ['fraud', 'legitimate']`.
- `roc_auc_score` requires binary ground-truth labels that map strictly to $\{0, 1\}$. Passing string labels causes a `ValueError: y_true is not binary`.

#### Follow-Up Probes & Solutions
- **Follow-up 30.1 Solution**:
  - `precision_score(y_true, y_pred)` with string labels crashes unless `pos_label='fraud'` is passed.
  - `roc_auc_score(y_true, y_probs)` crashes immediately with a `ValueError` because ROC AUC computes ranking between numerical class 0 and class 1.
- **Follow-up 30.2 Solution**: Passing `pos_label='yes'` explicitly tells Scikit-Learn which category constitutes the positive event, overriding the default assumption of `1` and preventing accidental inversion of Precision and Recall.

#### Trade-offs & Production Considerations
- **Production Standard**: Always map target labels explicitly using a deterministic dictionary:
  `y = df['target'].map({'legitimate': 0, 'fraud': 1}).astype(int)`. Never rely on automatic label encoders.

#### Scikit-Learn Implementation (Zero NumPy)
```python
import pandas as pd
from sklearn.metrics import precision_score

# Diagnostic validation protocol
df = pd.DataFrame({"target": ["genuine", "fraud", "genuine", "fraud"]})

# Step 1: Check uniqueness and nulls
assert df["target"].nunique() == 2, "Target is not binary!"
assert df["target"].isnull().sum() == 0, "Target has missing values!"

# Step 2: Explicit deterministic mapping
target_map = {"genuine": 0, "fraud": 1}
y_clean = df["target"].map(target_map).astype(int)

# Verified clean execution
print("Cleaned target series:\n", y_clean)
```

#### Interviewer Trap & Red Flags
- **Red Flag**: Passing string target variables into Scikit-Learn without validating class encoding.
- **Red Flag**: Assuming `LabelEncoder` will always map the minority class to 1. (It sorts alphabetically, so 'fraud' would become 0 and 'genuine' 1!).
