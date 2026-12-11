### 1. Question

A product manager is comparing a single decision tree to a 100-tree random forest before presenting model results to non-technical stakeholders.

Which of these statements are correct?

### Options

- [ ] Because a random forest aggregates more information than a single tree, a random forest is always the more explainable of the two models.
- [x] **A single decision tree's prediction can be traced back to an explicit sequence of simple decision rules, making it fully explainable.** _(Correct Answer)_
- [ ] Variable importance rankings are calculated only for single decision trees and cannot be produced for a random forest at all.
- [x] **A 100-tree random forest produces predictions with no single traceable path from input to output, which makes it a black-box technique.** _(Correct Answer)_

### Answer Explanation

- **A:** Wrong — this is backwards. Aggregating votes across 100 trees is exactly what removes a single traceable path from input to output; a random forest trades away explainability for higher accuracy, it does not gain explainability.
- **B (Correct):** Correct — a single decision tree can be fully explained: a new observation's prediction can be traced back through a sequence of simple decision rules, such as one threshold check followed by another, all the way to the final leaf.
- **C:** Wrong — feature importance is exactly the tool used to compensate for a random forest's lack of explainability; the mean decrease in Gini is computed across all trees in the forest, giving a ranked list of important variables even though the internal reasoning of the forest cannot be traced.
- **D (Correct):** Correct — when a prediction is made by aggregating the votes of 100 trees, there is no single traceable path from input to output, which is exactly what makes a random forest a black-box technique.

---

### 2. Question

A senior data analyst runs 5-fold cross-validation on a loan-default classifier and records these fold accuracies:

| Fold | Accuracy |
| :-- | :-- |
| 1 | 0.61 |
| 2 | 0.83 |
| 3 | 0.59 |
| 4 | 0.88 |
| 5 | 0.64 |

Which conclusions are correct?

### Options

- [ ] Because the mean accuracy is roughly 0.71, which is reasonably high, the analyst can conclude the model is both accurate and stable without checking anything else.
- [x] **The fold accuracies are inconsistent, with high variance across folds, suggesting performance depends heavily on which data subset the model happens to see.** _(Correct Answer)_
- [ ] A large spread between the lowest fold (0.59) and the highest fold (0.88) is actually a sign of a stable, low-variance model overall.
- [x] **The mean accuracy across the five folds, computed as (0.61 + 0.83 + 0.59 + 0.88 + 0.64) / 5, comes out to approximately 0.71.** _(Correct Answer)_

### Answer Explanation

- **A:** Wrong — a reasonably high mean is only half the picture. Two things matter when reading cross-validation scores: the mean accuracy should be reasonably high, and the scores across folds should be close to each other (low standard deviation); a high mean alone does not confirm stability.
- **B (Correct):** Correct — the fold accuracies swing widely (0.59 to 0.88), which is inconsistent performance; inconsistent scores, whether high or low, indicate the model's performance depends too much on which data it happens to see rather than generalizing well. Hyperparameter tuning combined with this kind of systematic multi-fold evaluation is the basis of grid search cross-validation.
- **C:** Wrong — a large spread between the lowest and highest fold accuracy is the opposite of stability; it signals inconsistent, high-variance performance, not a stable model.
- **D (Correct):** Correct — the mean is (0.61 + 0.83 + 0.59 + 0.88 + 0.64) / 5 = 3.55 / 5 = 0.71.

---

### 3. Question

A data scientist is building a loan-approval pipeline that wraps `StandardScaler` and `LogisticRegression` inside a single `Pipeline` object. The features include `annual_income` (values like 42000, 51000, 96000) and `applicant_age` (values like 22, 29, 35), split into a training set, a validation set, and a test set.

Which statements about this pipeline and split are correct?

### Options

- [x] **Because `annual_income` and `applicant_age` live on very different numeric scales, fitting a linear model directly on unscaled data could let income dominate the weighted sum even if age is equally predictive.** _(Correct Answer)_
- [ ] Once the validation set has been used to pick the best hyperparameters, the scaler should be refit on the validation set alone before evaluating on the test set.
- [x] **Calling `pipe.fit(X_train, y_train)` applies the scaling step to the training data first and then fits the logistic regression on the scaled data, all within a single call.** _(Correct Answer)_
- [ ] The data scientist should fit the scaler on the combined training and test sets together, so the scaler sees the full range of values before the model is finalized.

### Answer Explanation

- **A (Correct):** Correct — a weighted sum such as y = b0 + b1*x1 + b2*x2 multiplies each coefficient by the raw value of its variable; income values in the tens of thousands would dominate age values under 100, giving income an outsized influence even if age is just as predictive. This is exactly why scaling brings all variables onto a common range before training.
- **B:** Wrong — refitting the scaler on the validation set alone would compute a new mean and standard deviation that the trained model never saw during fitting, which is inconsistent with how the pipeline was trained; the pipeline's scaler statistics come from `.fit()` on the training data.
- **C (Correct):** Correct — a pipeline bundles scaling and fitting into a single object, so calling `.fit()` once applies the scaling step to the training data and then fits the model on the scaled data, in order.
- **D:** Wrong — fitting the scaler on the combined training and test sets lets the scaler's statistics (mean, standard deviation) be influenced by test data, which is exactly the kind of leakage a trained model's test set should never be touched by until every training and tuning decision has already been made.

---

### 4. Question

An ML engineer sets up cross-validation on a small, imbalanced dataset using the following code:

```python
skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
```

Which of these configuration statements are correct?

### Options

- [x] **`shuffle=True` is set explicitly because scikit-learn's default for StratifiedKFold is `shuffle=False`, and without it, class-grouped data could bias the split.** _(Correct Answer)_
- [ ] `n_splits=5` means that every single observation is used for validation in all 5 rounds at once, not just one of the five rounds.
- [x] **Fixing `random_state=42` guarantees that the same shuffle, and therefore the same folds, is produced on every run of the script.** _(Correct Answer)_
- [ ] StratifiedKFold guarantees that every fold has exactly the same number of observations as every other fold, no matter the size of the dataset used.

### Answer Explanation

- **A (Correct):** Correct — `shuffle=True` is set explicitly here because scikit-learn's default is `shuffle=False`; without shuffling, data that stays grouped by class before being split into folds could bias the split.
- **B:** Wrong — with `n_splits=5`, each observation serves as validation data in exactly one of the five rounds, not all five; across the five rounds, every fold serves as the validation set exactly once while the rest form the training set.
- **C (Correct):** Correct — leaving out `random_state=42` would let StratifiedKFold reshuffle the data into a different arrangement each run; fixing it locks in one particular shuffle, so the same five folds come out every time, which is what makes the reported results reproducible.
- **D:** Wrong — what StratifiedKFold guarantees is that each fold preserves roughly the same class ratio as the full dataset, not that every fold has an identical observation count for every possible dataset size; plain KFold, by contrast, can produce folds with an uneven class split entirely, which is the exact problem StratifiedKFold is designed to fix.

---

### 5. Question

A backend engineer trains a random forest on one machine and needs to serve predictions on a separate production server without retraining the model there.

Which statement correctly describes the pickling and loading workflow?

### Options

- [ ] joblib.dump saves only the raw training dataset to disk, not the trained model itself, so the model must be fully retrained from scratch on the target machine before use.
- [ ] A pickled model file can only ever be loaded back on the exact same machine and Python session that originally created and trained it.
- [ ] Calling joblib.load automatically retrains the model on any new data it receives, keeping the loaded model continuously up to date at all times.
- [x] **joblib.dump saves the trained model to a portable file, and joblib.load on another machine deserializes it into a ready-to-predict model without the original dataset.** _(Correct Answer)_

### Answer Explanation

- **A:** Wrong — `joblib.dump` saves the trained model itself, not just the raw dataset; the whole point of pickling is to avoid retraining on the target machine.
- **B:** Wrong — a pickled model file is portable: it can be zipped and transferred to another machine, where it is unpickled and used immediately.
- **C:** Wrong — loading a pickled model performs deserialization only; the model is not retrained, and the underlying training dataset is not needed again.
- **D (Correct):** Correct — pickling with joblib saves a trained model in a portable format (conceptually similar to packaging code into a .jar file); on another machine, `joblib.load` deserializes it into a ready-to-use model, with no retraining and no need for the original dataset.

---

### 6. Question

A data scientist wants a single object that first applies `StandardScaler` to the training data and then fits a `LogisticRegression` on the scaled data, whenever `.fit()` is called once.

Which code correctly implements this?

### Options

- [ ] `Pipeline(steps=[('model', LogisticRegression()), ('scaler', StandardScaler())])` lists the model step before the scaler step in the pipeline.
- [ ] `StandardScaler(LogisticRegression())` passes the model directly into the scaler's constructor call as an argument.
- [x] **`Pipeline(steps=[('scaler', StandardScaler()), ('model', LogisticRegression())])` lists the scaler step before the model step.** _(Correct Answer)_
- [ ] `LogisticRegression(scaler=StandardScaler())` passes the scaler in as a keyword argument to the logistic regression model.

### Answer Explanation

- **A:** Wrong — the steps are listed in the wrong order; a pipeline runs its steps in the order given, so the model would be fit before the data was ever scaled.
- **B:** Wrong — this is not valid pipeline syntax; a scaler is not constructed by passing a model into it, and this line does not chain two sequential steps.
- **C (Correct):** Correct — a pipeline bundles sequential steps into one object; listing the scaler step first and the model step second means `.fit()` applies scaling to the training data first and then fits the model on the scaled data, all in one call.
- **D:** Wrong — this is not valid pipeline syntax either; LogisticRegression does not accept a scaler argument, and this does not chain scaling before fitting.

---

### 7. Question

A machine learning engineer is min-max scaling a variable before feeding it into a logistic regression model. The variable's five observed values are:

| Value |
| :-- |
| 5 |
| 15 |
| 25 |
| 35 |
| 45 |

The min-max formula is: `x_scaled = (x_i - min(x)) / (max(x) - min(x))`.

What is the min-max scaled value for x = 35?

### Options

- [ ] 0.25
- [x] **0.75** _(Correct Answer)_
- [ ] 0.5
- [ ] 1.0

### Answer Explanation

- **A:** Wrong — 0.25 would be the scaled value for x = 15, since (15 - 5) / (45 - 5) = 10 / 40 = 0.25.
- **B (Correct):** Correct — the minimum is 5 and the maximum is 45, so the range is 40. For x = 35: (35 - 5) / 40 = 30 / 40 = 0.75.
- **C:** Wrong — 0.5 would be the scaled value for x = 25, since (25 - 5) / 40 = 20 / 40 = 0.5.
- **D:** Wrong — 1.0 is the scaled value for the maximum itself, x = 45, since (45 - 5) / 40 = 1.

---

### 8. Question

A senior data analyst is explaining, within one tree of a random forest, why the variable used at the very first (root-node) split is treated as the most important variable for that tree.

Within a single tree, what makes the root-node split's variable count as the most important one?

### Options

- [x] **The root-node split affects every observation passing through the tree, so its Gini decrease is the largest driver of that tree's importance.** _(Correct Answer)_
- [ ] The root-node variable is selected purely at random, so it carries no special importance compared to variables used at deeper splits.
- [ ] Feature importance is calculated only for leaf-node splits, never for the split made at the root node of any tree in the forest.
- [ ] The root-node split is meaningful only when the forest contains exactly one single tree instead of many trees combined together.

### Answer Explanation

- **A (Correct):** Correct — the root-node split affects every observation that passes through the tree, and the amount the Gini impurity drops at that split is called the decrease in Gini for that variable; across all trees this is combined into the mean decrease in Gini, the basis of feature importance. In practice, calling the feature importance attribute on a fitted forest returns one score per variable, which is converted into a labeled, sorted structure (such as a pandas Series) and plotted as a horizontal bar chart.
- **B:** Wrong — the variable used at a split is chosen because it most reduces impurity, not at random; random sampling only limits which variables are considered at each split, not which one is picked.
- **C:** Wrong — importance is derived from every split in a tree, including the root-node split; the root split simply has outsized influence because it affects every observation.
- **D:** Wrong — this reasoning applies within a single tree regardless of how many trees exist in the forest; the forest-wide mean decrease in Gini is then an average of this per-tree importance across all trees.

---

### 9. Question

A data scientist is comparing how a logistic regression model and a random forest decide which input variables actually enter the model.

Which statement correctly describes how each model handles variable selection?

### Options

- [ ] Both models are greedy: they automatically select which variables to use at every step, without any manual input from the data scientist.
- [ ] A random forest requires the data scientist to explicitly select variables before training, while logistic regression selects them automatically during fitting.
- [x] **Logistic regression requires the data scientist to explicitly select variables, while a random forest automatically picks the split variable at each node.** _(Correct Answer)_
- [ ] Neither model can use more than one variable at a time, so variable selection is not a meaningful concept for either model.

### Answer Explanation

- **A:** Wrong — logistic regression is not greedy in this sense; a data scientist explicitly chooses which variables enter a logistic regression model through variable selection, unlike a random forest.
- **B:** Wrong — this reverses the roles. A random forest does not require explicit variable selection; it is logistic regression that requires it.
- **C (Correct):** Correct — logistic and linear regression require the data scientist to explicitly choose variables through variable selection, while tree-based models such as random forests are greedy: at every split, the algorithm automatically decides which variable to use based on which split most reduces impurity.
- **D:** Wrong — both models can and do use multiple variables; the question is about who controls which variables are used, not how many variables a model can handle.

---

### 10. Question

A senior data analyst tunes the number of estimators, maximum depth, and maximum features of a random forest by repeatedly checking accuracy on the held-out test set, and then reports that same test-set accuracy as the model's final, unbiased performance.

What is the problem with this workflow, and what should the analyst change?

### Options

- [x] **This leaks test-set information into model selection; the analyst should tune using a validation set and touch the test set only once, after tuning is fully finished.** _(Correct Answer)_
- [ ] There is no problem here: repeatedly checking accuracy on the held-out test set during tuning is the standard, unbiased way to select hyperparameters for any model, including random forests.
- [ ] The real problem is that too many hyperparameters were tuned at once; reducing the number of estimators alone would fully resolve the leakage described here.
- [ ] The workflow is fine as written, but switching from a random forest to logistic regression would be enough to remove the leakage on its own.

### Answer Explanation

- **A (Correct):** Correct — using the test set repeatedly to guide hyperparameter choices is data leakage, since the test set is meant to represent completely unseen data. The fix is a three-way split: hyperparameter tuning uses only the training and validation sets, and the test set is touched exactly once, after the model is completely finalized, to get an unbiased estimate of real-world performance. This is also why relying on a single train-test split is risky in the first place — a lucky or unlucky split can misrepresent true performance, which is part of the motivation for K-fold cross-validation, evaluating a model against multiple different validation sets rather than just one.
- **B:** Wrong — repeatedly checking the test set during tuning is exactly the leakage problem described; it is equivalent to seeing exam questions in advance and biases the reported accuracy.
- **C:** Wrong — the number of hyperparameters tuned is not the issue; the issue is which data was used to evaluate each choice. Reducing estimators does nothing to stop the test set from being peeked at repeatedly.
- **D:** Wrong — the leakage comes from the evaluation workflow, not from the choice of algorithm; switching models while still repeatedly checking the test set would leak information in exactly the same way.
