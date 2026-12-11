# Model Validation & Leakage

## 1. What You'll Learn

Today's session moves you from a single, one-shot performance check to a cross-validated, leakage-safe evaluation pipeline you can actually trust before shipping a model.

- Explain why a single train-test split can give a misleading picture of model performance.
- Distinguish `KFold` from `StratifiedKFold` and identify which one a class-imbalanced problem needs.
- Describe what `cross_val_score` automates and why it replaces manual looping over splits.
- Explain how `GridSearchCV` and `RandomizedSearchCV` search for hyperparameters without ever touching the final test set.
- Recognize common data leakage scenarios and describe how a pipeline structure prevents them.

## 2. Detailed Explanation

### (a) The Problem With One Lucky Slice

Ananya, a data scientist at a Bengaluru fintech startup, builds a model to predict which loan applicants will default. She splits her data once — 80% train, 20% test — trains a logistic regression, and gets 91% accuracy on the test set. She tells her manager the model is production-ready. Three weeks after launch, the model quietly approves loans it should have flagged, and the default rate in that cohort is far worse than the test score promised.

Ananya didn't make an obvious mistake. Her code ran fine, her accuracy number was real. The problem was that 91% described exactly one 20% slice of her data — a slice that happened to be easier than the population it was supposed to represent. A different random slice might have given her 80%, or 95%. She had no way to know which number to trust, because she had only ever asked the question once. The problem was never the model. It was the one lucky slice of data she happened to test it on.

> **Cross-validation** is a method of testing a model on several different splits of the same data and averaging the results, so that one lucky or unlucky split cannot decide whether the model looks good or bad.

- **A single split hides variance.** One accuracy number tells you nothing about how much that number would change if you had sliced the data differently.
- **Model selection needs a fair contest.** If you compare two models on one split, you might be rewarding the model that happened to fit that split, not the model that generalizes better.
- **Hyperparameter tuning can quietly cheat.** If you tune settings by repeatedly checking performance on the same test set, you are no longer testing — you are fitting to the test set by hand.
- **Imbalanced problems need extra care.** In Ananya's data, only 8% of applicants default. A careless split can leave almost no defaulters in the test fold, making the evaluation meaningless.

### (b) Where Evaluation Pipelines Go Wrong

| # | Common Problem                        | What It Looks Like                                           |
| - | ------------------------------------- | ------------------------------------------------------------ |
| 1 | Single lucky/unlucky split            | One train_test_split(), one accuracy number, no repeat check |
| 2 | Class imbalance ignored in splitting  | A test fold with almost no defaulters in an 8%-default set   |
| 3 | Preprocessing fit before splitting    | StandardScaler().fit() run on the full dataset, then split   |
| 4 | Hyperparameters tuned on the test set | Trying several `C` values, checking test score each time   |

> **Watch out:** Problem 3 is the most dangerous because it produces no error, no warning, and often a suspiciously good score. The model looks excellent precisely because it has already seen a shadow of the test data during preprocessing.

### (c) Building the Pipeline, Step by Step

> **Analogy — Selecting a Cricket Player Across Grounds:** A selector who judges a batsman on one innings, on a flat, batting-friendly pitch in Chennai, gets a distorted picture. To know if the player is genuinely good, the selector watches them across five different grounds — one with extra bounce, one that turns sharply, one with a fresh, fast pitch. If the player performs consistently across all five, the selector trusts the average. Each cross-validation fold is a different ground, and the averaged score is the selector's honest verdict.

**Step 1 — Split the data with `KFold`.** Instead of one split, the data is divided into several equal parts, called folds. Each fold takes a turn being the test set while the rest form the training set.

```
Before:  [ ALL DATA ] --> one split --> [ TRAIN 80% ] [ TEST 20% ]
After:   [ ALL DATA ] --> 5 folds  --> [1][2][3][4][5]  (each fold tests once, trains 4 times)
```

```python
from sklearn.model_selection import KFold
kf = KFold(n_splits=5, shuffle=True, random_state=42)
```

**Step 2 — Preserve class ratios with `StratifiedKFold`.** Plain `KFold` slices data without checking class balance. `StratifiedKFold` forces every fold to keep roughly the same default rate as the full dataset, which matters because Ananya's defaulters are only 8% of the population.

```
Before (KFold):        Fold 3 defaulters: 1%   <- unreliable test of default detection
After (StratifiedKFold): Fold 3 defaulters: 8%  <- matches the true population rate
```

```python
from sklearn.model_selection import StratifiedKFold
skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
```

**Step 3 — Automate scoring with `cross_val_score`.** Rather than manually looping through folds, training, and scoring each time, `cross_val_score` runs the whole cycle and returns one score per fold.

```python
from sklearn.model_selection import cross_val_score
scores = cross_val_score(model, X, y, cv=skf, scoring="f1")
# scores -> array of 5 f1 values, one per fold
```

**Step 4 — Search hyperparameters safely with `GridSearchCV` or `RandomizedSearchCV`.** `GridSearchCV` tries every combination of settings you specify; `RandomizedSearchCV` samples a fixed number of combinations instead of all of them, which is faster when the search space is large. Both run cross-validation internally for every candidate, so the "winning" setting is chosen by average fold performance, not by peeking at a held-out test set.

```python
from sklearn.model_selection import GridSearchCV
param_grid = {"C": [0.01, 0.1, 1, 10]}
search = GridSearchCV(model, param_grid, cv=skf, scoring="f1")
search.fit(X, y)
```

> **Watch out:** `GridSearchCV` and `RandomizedSearchCV` only protect you if the true test set is kept completely separate and never passed into `search.fit()`. Feeding the test set into the search defeats the entire purpose.

**Step 5 — Keep preprocessing and resampling inside the pipeline.** Steps like scaling or `SMOTE` (which generates synthetic examples of the minority class) must be fit only on the training portion of each fold, never on the whole dataset beforehand. Wrapping every step inside a single pipeline object guarantees this happens automatically fold by fold.

```python
from imblearn.pipeline import Pipeline
from imblearn.over_sampling import SMOTE
from sklearn.preprocessing import StandardScaler

pipeline = Pipeline([
    ("scaler", StandardScaler()),
    ("smote", SMOTE()),
    ("model", LogisticRegression())
])
```

### (d) What a Correct Pipeline Looks Like

| # | Done/Correct Property                                                                         |
| - | --------------------------------------------------------------------------------------------- |
| 1 | Every fold's preprocessing is fit only on that fold's training data, never on the test fold   |
| 2 | Class proportions are preserved in every fold                                                 |
| 3 | Hyperparameters are chosen using validation folds only, never using the true holdout test set |
| 4 | The reported metric is an average with a spread across folds, not a single number             |
| 5 | Resampling such as SMOTE is applied only inside the training portion of each fold             |

> **Analogy — Clinical Trial Rigor:** A new drug cannot be judged on one hand-picked group of patients, and it cannot be dosage-tuned on the very same group that will decide whether it works. Regulators require testing across multiple independent patient groups, with dosage adjustments made on a separate group from the one used for the final verdict. If a drug company skipped this and hand-tuned dosage using the approval group, the drug would look effective for reasons that have nothing to do with whether it actually works. A model's cross-validation and holdout test set play exactly this role.

Cross-validation does not build the model, choose the features, or decide which algorithm to use. It only tells you, honestly, how well a given model and setting are likely to perform on data they have not seen. Anything beyond that — architecture choices, feature engineering, business trade-offs — is a separate decision that cross-validation informs but does not make.

## 3. Where This Shows Up

A Chennai-based telecom company predicting which prepaid customers are likely to churn next month needs stratified cross-validation because churners are a small minority of the customer base, and a careless split could leave a test fold with almost no churn examples to evaluate against.

A hospital building a model to flag patients at high risk of readmission within 30 days must be especially careful about leakage, since lab results recorded after discharge can accidentally leak information about the outcome the model is trying to predict before it happens.

A Mumbai-based e-commerce platform tuning a recommendation ranking model uses `RandomizedSearchCV` when the hyperparameter space is too large to search exhaustively, sampling a manageable number of combinations while still validating each one across multiple folds.

A credit card fraud detection system, where fraudulent transactions are a tiny fraction of all transactions, depends on `SMOTE` applied correctly inside a cross-validation pipeline so that synthetic fraud examples never leak into the folds used to measure real-world performance.

## 4. Practice Exercises

**1. Pattern Recognition.** A colleague shows you this line of code: `X_scaled = StandardScaler().fit_transform(X)` followed later by `train_test_split(X_scaled, y)`. Identify the problem and name which taxonomy item it matches.

**2. Spot the Error.** A model trained this way reports 97% F1-score during development but performs at 78% F1 in production three weeks after launch, with no code changes in between. Predict what likely went wrong during evaluation.

**3. Real-Life Application.** A Hyderabad-based insurance company wants to predict which policyholders will file a claim in the next year, where only 5% of policyholders typically file. Describe the evaluation approach you would set up and justify each choice.

**4. Concept Detective.** A `GridSearchCV` search reports its best cross-validated F1-score as 0.94, but when the same model is evaluated once on a completely fresh holdout set, the F1-score drops to 0.71. Propose an explanation for the gap that does not assume the model is simply bad.

**5. Planning Ahead.** Before deploying a fraud detection model for a Mumbai-based bank, write a five-point checklist you would run through to confirm the evaluation pipeline is leakage-free and trustworthy.
