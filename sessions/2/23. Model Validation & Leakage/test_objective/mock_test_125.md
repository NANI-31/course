# Mock Test — Model Validation & Leakage (125 Questions)

### 1. Question

In the Bengaluru fintech loan-default scenario from the Pre-Read, why did Ananya's logistic regression model achieve 91% accuracy on a single 80/20 train-test split yet perform far worse three weeks after production launch?

- [ ] **A.** Logistic regression cannot model binary loan-default targets without first applying tree-based feature importance.
- [ ] **B.** The 20% test slice happened by chance to be easier than the broader applicant population, masking performance variance across different splits.
- [ ] **C.** Using an 80/20 split automatically leaks target labels from the training set into the test set.
- [ ] **D.** Evaluating with accuracy instead of F1-score causes Scikit-Learn to update model weights on the test set.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Logistic regression is explicitly used for binary classification in the lesson; the failure was not due to algorithm incompatibility.
- **Option B (Correct):** A single train-test split evaluates the model on just one 20% slice of data. If that slice happens to be unusually easy ("one lucky slice"), the 91% accuracy hides how much the score varies across other splits and overstates real-world generalization.
- **Option C (Incorrect):** A standard 80/20 split separates training and test rows and does not inherently leak labels unless preprocessing or tuning is performed improperly.
- **Option D (Incorrect):** Accuracy can be misleading on imbalanced data, but calling a scoring metric does not modify or update model weights.

</details>

---

### 2. Question

Which problems are directly caused by relying on a single `train_test_split()` evaluation without cross-validation or a separate validation set? Select every correct statement.

- [ ] **A.** A single test score hides performance variance across different possible slices of the dataset.
- [ ] **B.** Comparing two candidate models on one split may reward whichever model happened to fit that specific slice rather than the one that generalizes better.
- [ ] **C.** Repeatedly tuning hyperparameters while checking the same test set turns evaluation into manual fitting to the test set.
- [ ] **D.** The training algorithm automatically discards 50% of the feature columns during `.fit()`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** One number from one split gives no indication of the spread (variance) you would observe across alternative splits.
- **Option B (Correct):** Model selection requires a fair contest across multiple folds; a single split can favor a model by luck of the draw.
- **Option C (Correct):** Checking test-set performance repeatedly to tune hyperparameters is a form of data leakage that fits decisions to the test set.
- **Option D (Incorrect):** `train_test_split()` partitions rows (observations), not feature columns.

</details>

---

### 3. Question

According to the evaluation-pipeline error taxonomy in the Pre-Read, which mistake is described as the most dangerous because it produces no error, no warning, and often a suspiciously good score?

- [ ] **A.** Using `KFold` with `shuffle=False` on an ordered dataset.
- [ ] **B.** Fitting a preprocessor such as `StandardScaler().fit()` on the full dataset before splitting into train and test sets.
- [ ] **C.** Setting `n_splits=5` instead of `n_splits=10` in `cross_val_score`.
- [ ] **D.** Saving a trained `RandomForestClassifier` with `joblib.dump()` before reshaping a single test sample.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Leaving `shuffle=False` on grouped data can bias splits, but the Pre-Read specifically singles out preprocessing fit before splitting as the most dangerous silent failure.
- **Option B (Correct):** Running `StandardScaler().fit()` on the full dataset before splitting leaks statistical information (mean and standard deviation) from the test rows into the training representation, yielding artificially optimistic scores without raising any exception or warning.
- **Option C (Incorrect):** Choosing 5 versus 10 folds is a bias-variance/compute trade-off, not a silent leakage error.
- **Option D (Incorrect):** Passing an unreshaped 1D sample to `.predict()` raises an explicit error rather than failing silently.

</details>

---

### 4. Question

How does `StratifiedKFold` differ from plain `KFold` when splitting a classification dataset?

- [ ] **A.** `StratifiedKFold` fits `StandardScaler` inside each fold automatically, whereas `KFold` does not.
- [ ] **B.** `StratifiedKFold` preserves approximately the same target class proportions in every fold as in the full dataset, whereas plain `KFold` ignores class labels when slicing folds.
- [ ] **C.** `StratifiedKFold` duplicates minority-class observations using synthetic examples, whereas `KFold` drops majority-class observations.
- [ ] **D.** `StratifiedKFold` evaluates every hyperparameter combination in a grid, whereas `KFold` evaluates only one model.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Neither `KFold` nor `StratifiedKFold` performs feature scaling; a `Pipeline` handles preprocessing inside folds.
- **Option B (Correct):** Plain `KFold` partitions observations without inspecting class labels, which can leave an imbalanced fold with almost no minority-class samples. `StratifiedKFold` maintains the dataset's class ratio across every fold.
- **Option C (Incorrect):** Generating synthetic minority samples is done by `SMOTE`, not `StratifiedKFold`.
- **Option D (Incorrect):** Hyperparameter grid evaluation is handled by `GridSearchCV`, not the splitter object alone.

</details>

---

### 5. Question

In the cricket selector analogy from the Pre-Read, what do the five different cricket grounds and the player's averaged score across those grounds represent in machine learning evaluation?

- [ ] **A.** The five grounds represent five hyperparameters in `GridSearchCV`, and the averaged score represents feature importance.
- [ ] **B.** Each ground represents a cross-validation fold, and the averaged score represents the cross-validated generalization estimate.
- [ ] **C.** Each ground represents a tree in a random forest, and the averaged score represents mean decrease in Gini.
- [ ] **D.** Each ground represents a feature-scaling method, and the averaged score represents the final holdout test score.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Different grounds correspond to different validation folds (varied data conditions), not hyperparameter settings.
- **Option B (Correct):** Just as a selector watches a batsman across five distinct pitch conditions instead of one flat Chennai pitch, cross-validation evaluates a model across k folds and averages the scores for an honest performance verdict.
- **Option C (Incorrect):** Trees in a random forest aggregate predictions for a single split, whereas the cricket analogy explains cross-validation folds.
- **Option D (Incorrect):** Scaling methods (`MinMaxScaler`, `StandardScaler`) transform features rather than serving as validation folds.

</details>

---

### 6. Question

Which statements accurately describe what `cross_val_score(model, X, y, cv=skf, scoring="f1")` accomplishes? Select every correct statement.

- [ ] **A.** It automates splitting `X` and `y` according to `skf`, fitting the estimator on each training split, and evaluating it on each validation fold.
- [ ] **B.** It returns an array containing one F1-score per fold defined by `skf`.
- [ ] **C.** It automatically tunes `C` and `max_depth` using a hyperparameter grid.
- [ ] **D.** It replaces the need to write a manual `for` loop over `skf.split(X, y)` for fitting and scoring.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** `cross_val_score` executes the entire train-and-score cycle across all folds generated by `cv=skf`.
- **Option B (Correct):** With `n_splits=5` and `scoring="f1"`, `cross_val_score` returns a 1D NumPy array of 5 F1-scores, one per fold.
- **Option C (Incorrect):** `cross_val_score` evaluates a fixed estimator configuration; hyperparameter searching is performed by `GridSearchCV` or `RandomizedSearchCV`.
- **Option D (Correct):** Automating the loop over splits is the primary convenience of `cross_val_score`.

</details>

---

### 7. Question

What is the key operational difference between `GridSearchCV` and `RandomizedSearchCV`, and what critical rule must both follow regarding the final test set?

- [ ] **A.** `GridSearchCV` samples a fixed number of hyperparameter combinations randomly, while `RandomizedSearchCV` tests all combinations; both must include the test set in `.fit()` for stability.
- [ ] **B.** `GridSearchCV` tests every combination in the parameter grid, while `RandomizedSearchCV` samples a fixed number of combinations; neither should ever receive the held-out test set during `.fit()`.
- [ ] **C.** `GridSearchCV` performs stratified splitting automatically, while `RandomizedSearchCV` only works with regression; both automatically pickle the final model.
- [ ] **D.** `GridSearchCV` runs without cross-validation, while `RandomizedSearchCV` uses K-fold CV; both tune parameters directly on the test set.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** The descriptions of exhaustive vs. sampled search are reversed, and passing the test set into `.fit()` causes severe hyperparameter tuning leakage.
- **Option B (Correct):** `GridSearchCV` exhaustively evaluates every combination, whereas `RandomizedSearchCV` samples a fixed budget (`n_iter`) of candidates. Both use internal CV on training/validation data only and must never touch the true holdout test set.
- **Option C (Incorrect):** Both support classification and regression and neither pickles models automatically.
- **Option D (Incorrect):** Both run cross-validation internally ("CV" stands for cross-validation), and neither should tune on the test set.

</details>

---

### 8. Question

Why must `SMOTE` and `StandardScaler` be placed inside an `imblearn.pipeline.Pipeline` when running cross-validation instead of being applied to `X` and `y` before `cross_val_score()`?

- [ ] **A.** Applying `StandardScaler` or `SMOTE` before cross-validation leaks validation-fold statistics and synthetic minority samples into the training/validation boundary.
- [ ] **B.** Putting them inside `Pipeline` ensures that in every fold, scaling parameters and synthetic minority samples are learned strictly from that fold's training rows only.
- [ ] **C.** `cross_val_score()` raises a syntax error if given data that has already been scaled.
- [ ] **D.** Putting `SMOTE` inside `Pipeline` applies oversampling to the validation fold as well so that both folds become 50/50 balanced.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** Pre-scaling leaks global mean/variance from validation folds, and pre-applying `SMOTE` allows synthetic samples generated using validation points (or duplicates/neighbors crossing folds) to contaminate validation evaluation.
- **Option B (Correct):** An `imblearn.pipeline.Pipeline` fits `StandardScaler` and applies `SMOTE` only on each fold's training split, leaving the validation fold untouched by `SMOTE` and transformed using training-only scaler statistics.
- **Option C (Incorrect):** `cross_val_score()` does not raise an error on pre-scaled data — which is why pre-scaling leakage is silent and dangerous.
- **Option D (Incorrect):** `imblearn`'s `Pipeline` explicitly skips resampling (`fit_resample`) on validation/test data during `.predict()`/`.score()`, keeping the validation fold at its real class distribution.

</details>

---

### 9. Question

In the Pre-Read's clinical trial analogy, what do the independent patient groups tested during dosage adjustment and the final approval group correspond to in a machine learning workflow?

- [ ] **A.** Dosage adjustment across patient groups corresponds to cross-validation folds; the separate final approval group corresponds to the untouched holdout test set.
- [ ] **B.** Dosage adjustment corresponds to `joblib.load()`; the final approval group corresponds to `StandardScaler`.
- [ ] **C.** Patient groups correspond to decision tree leaf nodes; the approval group corresponds to mean decrease in Gini.
- [ ] **D.** Dosage adjustment corresponds to training on the test set; the approval group corresponds to fitting on `X_train`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Just as regulators test a drug across multiple independent patient groups and tune dosage separately from the final approval cohort, ML workflows tune hyperparameters using CV folds and evaluate once on a strictly held-out test set.
- **Option B (Incorrect):** `joblib.load()` deserializes saved models and `StandardScaler` scales features; neither represents validation vs. holdout evaluation.
- **Option C (Incorrect):** Leaf nodes and Gini impurity belong to tree splitting, not experimental holdout protocol.
- **Option D (Incorrect):** Training on the test set violates the clinical trial analogy by peeking at the approval group.

</details>

---

### 10. Question

Which limitations describe what cross-validation does NOT do on its own? Select every correct statement.

- [ ] **A.** Cross-validation does not choose which features to engineer or collect.
- [ ] **B.** Cross-validation does not automatically invent a better model architecture or algorithm family.
- [ ] **C.** Cross-validation does not make business trade-off decisions such as precision vs. recall cost weighting.
- [ ] **D.** Cross-validation does not estimate how consistently a given model and configuration perform across different splits.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** As noted in the Pre-Read, feature engineering remains a separate modeling decision informed by, not made by, cross-validation.
- **Option B (Correct):** Cross-validation evaluates a specified model and configuration; it does not design architectures itself.
- **Option C (Correct):** Business trade-offs must be decided by practitioners, even though CV metrics inform those choices.
- **Option D (Incorrect):** Estimating performance and consistency across splits is precisely what cross-validation does.

</details>

---

### 11. Question

How does a Random Forest differ from logistic regression or linear regression regarding how variables enter the model?

- [ ] **A.** A Random Forest requires the data scientist to manually select every split variable via p-values before training.
- [ ] **B.** Tree-based models like Random Forest are greedy algorithms that automatically select variables at each split to maximize impurity reduction, whereas linear/logistic regression rely on the data scientist to choose input variables explicitly.
- [ ] **C.** A Random Forest assigns one global linear weight per feature across the entire dataset without splitting.
- [ ] **D.** Logistic regression performs bagging and random variable sampling at each split, while Random Forest does not.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Tree algorithms split automatically using impurity criteria without manual p-value selection.
- **Option B (Correct):** As explained in the Notes, decision trees and random forests use greedy splitting based on impurity reduction (e.g., Gini impurity) and consider random subsets of variables per split, unlike linear/logistic regression where variable selection is explicit.
- **Option C (Incorrect):** Global linear weights describe linear/logistic models, not ensembles of decision trees.
- **Option D (Incorrect):** Bagging and random variable sampling at each split define Random Forest, not logistic regression.

</details>

---

### 12. Question

How is Random Forest feature importance computed via Mean Decrease in Gini?

- [ ] **A.** By taking the unweighted sum of regression coefficients across all 100 trees and multiplying by the test accuracy.
- [ ] **B.** By computing how much each variable reduces Gini impurity across splits (giving higher weight to splits affecting more observations, such as root-node splits), averaging across all trees as a weighted mean, and normalizing so scores are comparable.
- [ ] **C.** By dropping one column at a time from `X_test` and measuring the standard deviation of `y_pred`.
- [ ] **D.** By sorting features alphabetically and assigning weights proportional to their column index.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Trees do not have regression coefficients, and feature importance is computed during training from impurity reductions, not multiplied by test accuracy.
- **Option B (Correct):** Within each tree, splits (especially root splits affecting all observations) reduce Gini impurity. These weighted decreases are averaged across all trees in the forest and normalized (summing to 1.0) so all variables share a common scale.
- **Option C (Incorrect):** Permuting or dropping columns on `X_test` describes permutation importance, not Mean Decrease in Gini (`feature_importances_`).
- **Option D (Incorrect):** Column order has no bearing on Gini importance.

</details>

---

### 13. Question

Why does a split at the root node of a decision tree typically contribute heavily to a variable's Mean Decrease in Gini?

- [ ] **A.** Because the root node is the only node where Gini impurity is defined.
- [ ] **B.** Because every observation passing through that tree traverses the root node split, maximizing the weighted impurity reduction.
- [ ] **C.** Because Scikit-Learn multiplies root-node feature importances by 100 regardless of sample count.
- [ ] **D.** Because leaf nodes always have Gini impurity equal to 1.0.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Gini impurity is computed at every internal split node, not just the root.
- **Option B (Correct):** Mean Decrease in Gini weights each split's impurity reduction by the proportion of samples reaching that node. Since 100% of observations entering the tree pass through the root node, a strong root split carries maximum sample weight.
- **Option C (Incorrect):** No arbitrary factor of 100 is applied; weighting is proportional to observations reaching the node.
- **Option D (Incorrect):** Pure leaf nodes have Gini impurity equal to 0.0, not 1.0.

</details>

---

### 14. Question

Which statements accurately characterize the explainability-versus-accuracy trade-off between a single decision tree and a 100-tree Random Forest? Select every correct statement.

- [ ] **A.** A single decision tree provides a single, traceable path of explicit rules from root to leaf for any prediction.
- [ ] **B.** A 100-tree Random Forest is a "black box" model because aggregating votes across 100 differently shaped trees leaves no single traceable decision path.
- [ ] **C.** Random Forest typically sacrifices full path explainability in exchange for higher predictive accuracy than a single decision tree.
- [ ] **D.** Feature importance restores 100% of the exact rule-by-rule decision path inside every tree of a Random Forest.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** A single tree's rules (e.g., `X1 <= 10` then `X3 <= 20`) can be traced directly from input to leaf prediction.
- **Option B (Correct):** Because 100 trees use different variable subsets and shapes, aggregating their votes hides any single traceable path—like a magic show box where inputs and outputs are visible, but internal logic is opaque.
- **Option C (Correct):** Ensembles trade interpretability for lower variance and higher accuracy (e.g., 0.9561 vs. 0.9386 on the breast cancer dataset).
- **Option D (Incorrect):** Feature importance provides only partial interpretability (ranking which variables mattered overall), not the exact per-patient rule path.

</details>

---

### 15. Question

In the "practical shortcut" (variable selection hack) described in the Notes and `video_summary.md`, how are a Random Forest and Logistic Regression combined?

- [ ] **A.** Train a Logistic Regression first to generate trees, then average them inside a Random Forest.
- [ ] **B.** Train a Random Forest first, rank variables by `feature_importances_`, select the top variables (e.g., top 20), and train an interpretable Logistic Regression model on those selected features.
- [ ] **C.** Fit `StandardScaler` using Random Forest leaf indices, then serialize the scaler with `joblib`.
- [ ] **D.** Run `KFold` on Logistic Regression and `StratifiedKFold` on Random Forest, then multiply their predictions.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Logistic regression does not generate decision trees for a random forest.
- **Option B (Correct):** Using Random Forest's greedy splitting to rank and shortlist the top 20 variables automates feature selection instead of manual EDA, while feeding those 20 variables into Logistic Regression preserves coefficient interpretability.
- **Option C (Incorrect):** Leaf indices are not used to fit `StandardScaler`.
- **Option D (Incorrect):** Predictions are not multiplied across two different CV splitters.

</details>

---

### 16. Question

What happens when `loaded_model = joblib.load('model_forest.pkl')` is executed on a deployment machine?

- [ ] **A.** `joblib.load()` re-runs `forest.fit(X_train, y_train)` from scratch using a hidden copy of the training CSV.
- [ ] **B.** `joblib.load()` performs deserialization only, restoring the trained model object so predictions can be made without the original training dataset or retraining.
- [ ] **C.** `joblib.load()` converts the `.pkl` file into a Java `.jar` archive before executing `.predict()`.
- [ ] **D.** `joblib.load()` strips out all trees except the first decision tree to reduce memory usage.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Pickling saves the fitted model structure/parameters, not the original training dataset, and does not retrain.
- **Option B (Correct):** As stated in the Notes, loading a pickled model performs deserialization only—neither the underlying dataset nor retraining is needed.
- **Option C (Incorrect):** `.jar` is simply a conceptual analogy used in the Notes for portable packaged artifacts, not an actual conversion format.
- **Option D (Incorrect):** All 100 fitted trees in `best_forest` are preserved identically upon deserialization.

</details>

---

### 17. Question

Why does predicting on a single test observation with `loaded_model.predict(X_test[0])` fail unless reshaped via `X_test[0].reshape(1, -1)`?

- [ ] **A.** `X_test[0]` is a 1D array of shape `(30,)`, whereas Scikit-Learn's `.predict()` requires a 2D array of shape `(n_samples, n_features)` such as `(1, 30)`.
- [ ] **B.** `joblib.load()` reverses the row and column axes of every NumPy array passed into `.predict()`.
- [ ] **C.** `X_test[0]` contains target labels `y_test` that must be removed by `.reshape(1, -1)`.
- [ ] **D.** Single-row prediction is only supported for `Pipeline` objects, not `RandomForestClassifier`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Indexing a single row `X_test[0]` returns a 1D vector of length 30. Scikit-Learn estimators expect a 2D matrix `(1, 30)` where the first axis indexes samples and the second indexes features.
- **Option B (Incorrect):** `joblib.load()` restores the exact estimator interface without transposing arrays.
- **Option C (Incorrect):** `X_test` contains only features, and `.reshape(1, -1)` changes dimensions without removing values.
- **Option D (Incorrect):** Both `RandomForestClassifier` and `Pipeline` support single-row predictions once reshaped to 2D.

</details>

---

### 18. Question

Why is feature scaling critical for models such as linear regression and logistic regression, even when a feature with smaller numeric values is equally predictive?

- [ ] **A.** Unscaled features cause `train_test_split()` to assign biased class proportions.
- [ ] **B.** Large-magnitude features (e.g., salary in tens of thousands) multiply their coefficients by huge numbers compared to small-magnitude features (e.g., age under 100), giving large-scale variables outsized influence and disrupting gradient descent convergence.
- [ ] **C.** Logistic regression raises a `ValueError` whenever any column exceeds 1,000.
- [ ] **D.** Decision trees inside a Random Forest require all features to have mean 0 and standard deviation 1 before computing Gini impurity.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `train_test_split()` splits rows without inspecting feature magnitudes.
- **Option B (Correct):** In weighted-sum models (`y = b0 + b1*x1 + b2*x2`), differing scales (salary ~29,000–88,000 vs. age ~25–30) distort gradient descent steps and coefficient magnitudes unless features are brought onto a common scale.
- **Option C (Incorrect):** Logistic regression runs without throwing an error on unscaled inputs, though convergence and regularization behavior suffer.
- **Option D (Incorrect):** Tree-based models are scale-invariant; scaling is needed for linear/logistic models (and distance/gradient-based models), not decision trees.

</details>

---

### 19. Question

Which statements accurately compare Min-Max scaling and Standard scaling? Select every correct statement.

- [ ] **A.** Min-Max scaling computes `(x_i - min(x)) / (max(x) - min(x))` and maps all training values onto the fixed range `[0, 1]`.
- [ ] **B.** Standard scaling computes `(x_i - μ) / σ` and typically places scaled values roughly between `-3` and `+3`, without enforcing a strict `[0, 1]` bound.
- [ ] **C.** Both `[10, 20, 30, 40, 50]` and `[1000, 2000, 3000, 4000, 5000]` map to the exact same sequence `[0, 0.25, 0.5, 0.75, 1]` under Min-Max scaling.
- [ ] **D.** Standard scaling guarantees every transformed value lies strictly between `-1` and `+1`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Min-Max scaling normalizes by the range `max(x) - min(x)`, mapping training minimum to 0 and training maximum to 1.
- **Option B (Correct):** Standard scaling centers by mean `μ` and divides by standard deviation `σ`, yielding zero mean and unit variance (typically ~`-3` to `+3`, though outliers can exceed this).
- **Option C (Correct):** Because both sequences are evenly spaced over 5 points, `(x_i - min) / (max - min)` produces `0, 0.25, 0.5, 0.75, 1` for both.
- **Option D (Incorrect):** Standard-scaled values are not bounded to `[-1, +1]`; values outside 1 standard deviation exceed ±1.

</details>

---

### 20. Question

Consider a dataset with a feature containing the values `[10, 20, 30, 40, 50]`. What is the Min-Max scaled value of `35` using the parameters learned from this dataset? (Enter a number rounded to 3 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `0.625`

#### Explanations:
- Step 1: Identify `min(x) = 10` and `max(x) = 50`, so `max(x) - min(x) = 40`.
- Step 2: Apply the Min-Max scaling formula: `(35 - 10) / (50 - 10) = 25 / 40 = 0.625`.

</details>

---

### 21. Question

In a scikit-learn `Pipeline`, what happens when `pipe.fit(X_train, y_train)` is called on `Pipeline(steps=[('scaler', StandardScaler()), ('model', LogisticRegression())])`?

- [ ] **A.** It fits `LogisticRegression` on raw `X_train` first, then scales the predicted probabilities with `StandardScaler`.
- [ ] **B.** It fits `StandardScaler` on `X_train`, transforms `X_train`, and passes the scaled matrix directly into `LogisticRegression.fit()`.
- [ ] **C.** It exposes a standalone global `model` variable outside `pipe` that can be called without scaling new inputs.
- [ ] **D.** It automatically performs 5-fold cross-validation inside `pipe.fit()`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Steps execute strictly in list order (`scaler` first, then `model`).
- **Option B (Correct):** `pipe.fit()` sequentially runs `fit_transform` on all intermediate transformers (`StandardScaler`) and `fit` on the final estimator (`LogisticRegression`).
- **Option C (Incorrect):** As noted in the Notes, the fitted model lives inside the pipeline as one of its steps; the pipeline as a whole is used for prediction so incoming data gets scaled consistently.
- **Option D (Incorrect):** `Pipeline.fit()` fits once on the supplied data; cross-validation requires wrapping `pipe` inside `cross_val_score` or `GridSearchCV`.

</details>

---

### 22. Question

Why does tuning Random Forest hyperparameters (`n_estimators`, `max_depth`, `max_features`) by repeatedly evaluating on `X_test` constitute data leakage, and what is the standard structural fix?

- [ ] **A.** Because `X_test` influences tuning choices, making final evaluation optimistically biased; the fix is a three-way train-validation-test split (or train/CV-folds + untouched test set) where the test set is used exactly once at the end.
- [ ] **B.** Because Random Forest cannot evaluate `X_test` more than once without overwriting tree weights; the fix is saving the model with `joblib` after each loop iteration.
- [ ] **C.** Because `X_test` always contains missing values; the fix is running `StandardScaler` on `X_train` and `X_test` combined.
- [ ] **D.** Because `max_depth` is a parameter of `KFold` rather than `RandomForestClassifier`; the fix is switching to `StratifiedKFold`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Peeking at the test set during hyperparameter tuning is like studying from the leaked exam paper—the reported test accuracy becomes biased. Splitting into Train, Validation (or K-fold CV on train), and Test keeps the test set completely untouched until all decisions are final.
- **Option B (Incorrect):** `.score(X_test, y_test)` does not mutate tree weights, and pickling does not prevent test-set leakage.
- **Option C (Incorrect):** Scaling on combined train+test is itself data leakage, not a fix.
- **Option D (Incorrect):** `max_depth` belongs to decision trees / random forests, not `KFold`.

</details>

---

### 23. Question

What are the key advantages of K-fold cross-validation over setting aside a single fixed validation split? Select every correct statement.

- [ ] **A.** Every observation gets to serve in a validation fold once and in training folds `K - 1` times, avoiding wasted data.
- [ ] **B.** Rotating the validation slice reduces the risk that a single biased validation split misleads hyperparameter selection.
- [ ] **C.** Within any single round, no observation appears in both the training set and the validation set, keeping each fold's evaluation leakage-free.
- [ ] **D.** It eliminates the need for a final held-out test set even when performing extensive hyperparameter search.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** A fixed validation split removes training rows permanently, whereas K-fold rotates through the entire dataset.
- **Option B (Correct):** Averaging across K folds smooths out the luck of a single validation split.
- **Option C (Correct):** Training and validation indices are strictly disjoint in every round.
- **Option D (Incorrect):** Even with K-fold CV for tuning, a separate held-out test set should be reserved for the final unbiased evaluation.

</details>

---

### 24. Question

In K-fold cross-validation with `K = 5` on a dataset of `1,000` observations, how many training sets, validation sets, and trained models are produced across one full CV run? (Enter the number of validation sets as a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `5`

#### Explanations:
- With `K = 5` folds on `1,000` observations, the data is partitioned into 5 folds of 200 observations each.
- Each fold serves as the validation set in one round (`V1` through `V5`) while the remaining 4 folds (800 observations) form the training set (`T1` through `T5`), producing 5 trained models and 5 validation scores.

</details>

---

### 25. Question

How should you interpret two different 5-fold cross-validation outcomes: Model X scores `[0.70, 0.72, 0.69, 0.71, 0.73]` while Model Y scores `[0.28, 0.27, 0.29, 0.26, 0.30]`?

- [ ] **A.** Both models are inconsistent because their scores vary by 0.04 across folds.
- [ ] **B.** Model X shows both high mean accuracy (~0.71) and low standard deviation (consistent generalization), whereas Model Y is consistent (low standard deviation) yet weak (~0.28 mean accuracy).
- [ ] **C.** Model Y generalizes better because its numbers are lower and closer to 0.25.
- [ ] **D.** Model X is overfitting because all five fold scores are above 0.65.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** A spread of 0.04 across folds is tight and indicates strong consistency across splits.
- **Option B (Correct):** Reading CV results requires checking both central tendency (mean accuracy should be reasonably high) and spread (low standard deviation across folds). Model Y is stable across folds (consistent), yet weak overall, just as described in the Notes (clustered around 0.25–0.30).
- **Option C (Incorrect):** Higher validation accuracy (not lower) indicates stronger predictive performance.
- **Option D (Incorrect):** Consistent high validation scores across folds indicate good generalization, not overfitting.

</details>

---

### 26. Question

Why does the Notes snippet explicitly pass `shuffle=True` to `StratifiedKFold(n_splits=5, shuffle=True, random_state=42)` instead of relying on Scikit-Learn's default?

- [ ] **A.** Scikit-Learn's default is `shuffle=False`, so if rows are ordered or grouped by target class in the CSV, unshuffled slicing produces biased folds.
- [ ] **B.** Setting `shuffle=True` automatically applies `StandardScaler` to each fold before splitting.
- [ ] **C.** `StratifiedKFold` raises a `ValueError` unless `shuffle=True` is explicitly provided.
- [ ] **D.** Setting `shuffle=True` forces `random_state` to generate different splits on every run for extra randomness.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** By default, Scikit-Learn sets `shuffle=False`. If observations are sorted by class or collection time, contiguous slicing can yield unrepresentative folds; `shuffle=True` with `random_state=42` randomizes order reproducibly.
- **Option B (Incorrect):** Shuffling reorders row indices before partitioning and performs no feature scaling.
- **Option C (Incorrect):** `StratifiedKFold(n_splits=5)` runs without error using `shuffle=False` (though `random_state` must be `None` when `shuffle=False`).
- **Option D (Incorrect):** Fixing `random_state=42` ensures the exact same shuffled assignment is reproduced every time the code runs.

</details>

---

### 27. Question

In the patient readmission demonstration with 40 observations split into 5 folds (8 observations per fold), why did a single misclassified patient swing a fold's accuracy by 12.5 percentage points?

- [ ] **A.** Because `StratifiedKFold` weights misclassified minority observations by 10x in small datasets.
- [ ] **B.** Because `1 / 8 = 0.125` (12.5%), so each individual sample in an 8-row validation fold accounts for one-eighth of that fold's accuracy score.
- [ ] **C.** Because `cross_val_score` drops 12.5% of observations whenever `n_splits=5`.
- [ ] **D.** Because Logistic Regression rounds all probabilities to multiples of 0.125.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Standard accuracy weights every observation equally (`1 / fold_size`).
- **Option B (Correct):** With 8 observations in a validation fold, getting 1 observation wrong changes accuracy by `1 / 8 = 12.5%` (e.g., `5/8 = 0.625`, `6/8 = 0.750`, `7/8 = 0.875`), demonstrating why small folds yield noisy, high-variance estimates.
- **Option C (Incorrect):** `cross_val_score` retains all observations across the K validation folds.
- **Option D (Incorrect):** Probabilities are continuous floats, not quantized to 0.125 steps.

</details>

---

### 28. Question

In the closing scale comparison from the Notes, a simple linear regression `y = b0 + b1*x1 + b2*x2` has 3 parameters (`b0, b1, b2`), whereas Meta's Llama 70B has `70 × 10⁹` parameters. How many parameters does a 70B model have in billions? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `70`

#### Explanations:
- As explained in the Notes, "70B" denotes 70 billion parameters (`70 × 10⁹ = 70,000,000,000`), contrasting classical 3-parameter regression models with modern large language models.

</details>

---

### 29. Question

Which signs during hyperparameter tuning indicate that a model is beginning to overfit the training data? Select every correct statement.

- [ ] **A.** Training accuracy continues increasing toward 1.0 while validation accuracy plateaus or begins decreasing.
- [ ] **B.** Cross-validation fold scores swing wildly from fold to fold depending on which subset of rows is seen.
- [ ] **C.** A large positive gap emerges between training accuracy and validation/test accuracy.
- [ ] **D.** Training and validation accuracies are both consistently 0.95 across every fold.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** As noted in `video_summary.md`, training accuracy rising while validation accuracy plateaus or drops is the classic signature of overfitting.
- **Option B (Correct):** High variance across CV folds indicates the model's performance depends heavily on memorizing specific training subsets rather than generalizing.
- **Option C (Correct):** When a model memorizes training data (e.g., unconstrained tree depth achieving 1.00 train vs. lower validation/test score), the train-vs-validation gap widens.
- **Option D (Incorrect):** Consistently high scores on both training and validation sets indicate strong generalization without overfitting.

</details>

---

### 30. Question

Which properties MUST hold for an evaluation pipeline to be considered leakage-free and trustworthy according to the Pre-Read? Select every correct statement.

- [ ] **A.** Every fold's preprocessing (such as `StandardScaler`) is fit strictly on that fold's training rows, never on the validation fold or full dataset.
- [ ] **B.** Target class proportions are preserved across folds when class imbalance is present.
- [ ] **C.** Hyperparameters are chosen using validation folds only, keeping the holdout test set untouched until final evaluation.
- [ ] **D.** Resampling techniques such as `SMOTE` are applied only inside the training portion of each fold.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** Fitting preprocessors per training fold avoids leaking validation statistics.
- **Option B (Correct):** `StratifiedKFold` ensures each fold reflects the population class ratio.
- **Option C (Correct):** Tuning on validation folds keeps the final test set unbiased.
- **Option D (Correct):** Applying `SMOTE` inside an `imblearn.pipeline.Pipeline` ensures synthetic examples never contaminate validation folds.
- Notice that all four items correspond directly to the Pre-Read's five-point "What a Correct Pipeline Looks Like" checklist (along with reporting mean + spread across folds).

</details>

---

### 31. Question

What is the primary distinction between a three-way train-validation-test split and combining a holdout test set with K-fold cross-validation?

- [ ] **A.** A three-way split uses one fixed validation slice for tuning, reducing training data and risking validation-split bias; K-fold CV on the training portion rotates validation slices across K folds while still reserving the untouched test set for final evaluation.
- [ ] **B.** A three-way split prevents data leakage, whereas K-fold CV with a holdout test set always leaks the test labels into `.fit()`.
- [ ] **C.** K-fold CV requires at least 100,000 observations, whereas a three-way split works on any dataset size.
- [ ] **D.** A three-way split automatically runs `GridSearchCV`, whereas K-fold CV can only evaluate `RandomForestClassifier`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** As explained in the Notes, a fixed validation split reduces available training rows and relies on one validation slice; rotating K folds solves both while keeping the held-out test set completely separate.
- **Option B (Incorrect):** Running K-fold CV exclusively on the non-test split prevents test leakage just as cleanly as a fixed validation split.
- **Option C (Incorrect):** K-fold CV works even on small datasets (e.g., 40 rows in `Cross_validation.ipynb`), where conserving training data is especially valuable.
- **Option D (Incorrect):** Neither claim is true; K-fold CV applies to any estimator (`LogisticRegression`, `DecisionTreeClassifier`, `RandomForestClassifier`, etc.).

</details>

---

### 32. Question

Which model family is unaffected by feature scale differences (e.g., salary in `29,000–88,000` vs. age in `25–30`) during training, versus which models critically require scaling? Select every correct statement.

- [ ] **A.** Linear regression and logistic regression critically benefit from feature scaling because coefficients multiply raw feature values and gradient descent depends on feature scales.
- [ ] **B.** Decision trees and random forests split along individual feature thresholds (`x <= threshold`) to reduce Gini impurity, rather than computing weighted sums or gradient steps over raw magnitudes.
- [ ] **C.** `MinMaxScaler` and `StandardScaler` both eliminate the need for cross-validation when training logistic regression.
- [ ] **D.** Tree-based models fail to converge unless `MinMaxScaler` maps every feature into `[0, 1]`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** Both the Notes and `video_summary.md` highlight that linear and logistic regression compute weighted sums (`b0 + b1*x1 + b2*x2`) and use gradient-based optimization, so large-scale variables otherwise dominate.
- **Option B (Correct):** Tree splits compare single features against thresholds (`X1 <= 10`), making tree/forest splits invariant to monotonic feature scaling (notice `RandomForest.ipynb` trains directly on unscaled breast cancer features with values ranging from `0.005` to `1926`).
- **Option C (Incorrect):** Scaling transforms feature magnitudes; it does not evaluate generalization or replace CV.
- **Option D (Incorrect):** Decision trees do not use gradient descent over raw feature magnitudes and work directly on unscaled numeric features.

</details>

---

### 33. Question

In `GridSearchCV(model, param_grid, cv=skf, scoring="f1")` followed by `search.fit(X_train, y_train)`, how does `GridSearchCV` decide which hyperparameter setting wins?

- [ ] **A.** It picks the setting with the highest accuracy on a single random row of `X_test`.
- [ ] **B.** It computes the mean cross-validated `f1` score across the folds of `skf` for every candidate combination in `param_grid` and selects the candidate with the highest average validation score.
- [ ] **C.** It picks the combination with the highest training score on fold 0 regardless of validation performance.
- [ ] **D.** It averages the model weights of all combinations in `param_grid` into one giant ensemble.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `X_test` is never passed to `search.fit()`, and selection uses all CV folds, not a single row.
- **Option B (Correct):** `GridSearchCV` runs `skf` cross-validation internally for each hyperparameter tuple and picks the winner using average fold validation performance (`scoring="f1"`).
- **Option C (Incorrect):** Training scores reflect memorization, not out-of-fold validation generalization.
- **Option D (Incorrect):** `GridSearchCV` selects and refits the single best candidate configuration, rather than averaging weights across all grid points.

</details>

---

### 34. Question

Why does `Notes.md` describe Random Forest feature importance as providing "partial interpretability" rather than full explainability?

- [ ] **A.** Feature importance reveals which input variables mattered most overall across the forest, but still cannot trace the exact step-by-step decision rules used for an individual prediction.
- [ ] **B.** Feature importance only outputs scores for categorical variables and ignores continuous features.
- [ ] **C.** Feature importance can only be computed before `.fit()` is called.
- [ ] **D.** Feature importance returns random numbers unless `n_estimators=1`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Even though a 100-tree forest remains a black box at the individual rule-path level, `feature_importances_` tells doctors or business stakeholders which variables (e.g., `worst area`, `worst concave points`) drive predictions overall.
- **Option B (Incorrect):** In the breast cancer example, all 30 features are continuous numeric measurements and all receive importance scores.
- **Option C (Incorrect):** `feature_importances_` is a fitted attribute computed from tree splits after `.fit()`.
- **Option D (Incorrect):** `feature_importances_` averages weighted Gini impurity reductions deterministically across all trees in the fitted forest.

</details>

---

### 35. Question

If a dataset contains `600` observations and you evaluate a model using `KFold(n_splits=6)`, how many observations are in the training set of each fold? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `500`

#### Explanations:
- Each fold contains `600 / 6 = 100` validation observations.
- The remaining `6 - 1 = 5` folds form the training set for that round: `600 - 100 = 500` observations.

</details>

---

### 36. Question

A Bengaluru fintech team has 10,000 loan applications where only 8% (800 applicants) defaulted. They want to tune `C` in `[0.01, 0.1, 1, 10]` for a `StandardScaler` + `LogisticRegression` model and report an honest production estimate. Which workflow is leakage-free and statistically sound?

- [ ] **A.** Run `StandardScaler().fit_transform(X)` on all 10,000 rows, split 80/20 once, and tune `C` on the 20% test set.
- [ ] **B.** Hold out a stratified 20% test set (2,000 rows) untouched; on the 8,000-row training set, put `StandardScaler` and `LogisticRegression` inside a `Pipeline`, pass `StratifiedKFold(n_splits=5, shuffle=True, random_state=42)` to `GridSearchCV`, and evaluate `search.best_estimator_` once on the 2,000-row test set.
- [ ] **C.** Use plain `KFold(n_splits=5, shuffle=False)` on all 10,000 rows without a holdout test set, then report the highest single fold accuracy.
- [ ] **D.** Tune `C` using `cross_val_score` on the 2,000-row test set, then train the final model on the 8,000-row training set.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Scaling before splitting leaks full-dataset statistics, and tuning `C` on the test set leaks test performance into model selection.
- **Option B (Correct):** Holding out a stratified test set, wrapping scaling inside a `Pipeline`, using `StratifiedKFold` inside `GridSearchCV` on the training set (preserving the 8% default rate in every fold), and evaluating once on the test set satisfies every requirement from the Pre-Read.
- **Option C (Incorrect):** Unshuffled plain `KFold` risks uneven defaulter representation, and reporting only the best fold ignores variance and lacks an untouched test check.
- **Option D (Incorrect):** Running CV to tune hyperparameters on the test set leaks test labels directly into `C` selection.

</details>

---

### 37. Question

A Chennai telecom company predicts prepaid customer churn next month, where churners make up only 6% of customers. What happens if they use plain `KFold(n_splits=5)` instead of `StratifiedKFold(n_splits=5)`?

- [ ] **A.** Plain `KFold` raises a `ConvergenceWarning` whenever minority class prevalence is below 10%.
- [ ] **B.** Plain `KFold` splits without checking class labels, so one or more validation folds may receive far fewer (or almost no) churners, making recall/F1 evaluation across folds unstable and unrepresentative.
- [ ] **C.** Plain `KFold` automatically oversamples churners to 50% in every fold.
- [ ] **D.** Plain `KFold` drops the minority class from the training folds and tests only on majority customers.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `KFold` emits no warning about class imbalance.
- **Option B (Correct):** As illustrated in the Pre-Read (`Fold 3 defaulters: 1%` vs. true `8%`), plain `KFold` ignores class proportions, which can starve specific folds of minority churn examples.
- **Option C (Incorrect):** `KFold` never resamples data.
- **Option D (Incorrect):** `KFold` does not intentionally remove the minority class, though random/sequential slicing can leave folds heavily skewed.

</details>

---

### 38. Question

A hospital builds a model to flag patients at high risk of readmission within 30 days. During feature inspection, you notice a feature `post_discharge_followup_lab_score` recorded 7 days after discharge. Why must this feature be removed before deployment?

- [ ] **A.** Because `StandardScaler` cannot scale variables measured in days.
- [ ] **B.** Because it introduces target/temporal leakage: information recorded after discharge leaks future outcome signals that will not exist at the moment of discharge when the prediction is actually needed.
- [ ] **C.** Because Random Forest can only handle binary features like `has_chronic_condition`.
- [ ] **D.** Because `StratifiedKFold` automatically deletes any column containing timestamps.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `StandardScaler` scales any continuous numeric column regardless of units.
- **Option B (Correct):** Highlighted in Section 3 ("Where This Shows Up") of the Pre-Read: post-discharge lab results accidentally leak future information about the readmission outcome before it happens and are unavailable at prediction time.
- **Option C (Incorrect):** Random Forests handle both continuous and binary features seamlessly.
- **Option D (Incorrect):** `StratifiedKFold` never inspects or drops columns based on semantics.

</details>

---

### 39. Question

A Mumbai e-commerce platform has a large hyperparameter space for a recommendation ranking model (say 6 hyperparameters with 5–10 values each, totaling tens of thousands of combinations). Why should they choose `RandomizedSearchCV` over `GridSearchCV`?

- [ ] **A.** `RandomizedSearchCV` skips cross-validation altogether and tests only on one 10% slice.
- [ ] **B.** `RandomizedSearchCV` samples a fixed, manageable budget (`n_iter`) of combinations while still running K-fold CV per candidate, avoiding exhaustive runtime over tens of thousands of combinations.
- [ ] **C.** `RandomizedSearchCV` automatically prevents feature leakage even if `StandardScaler().fit_transform(X)` was run before splitting.
- [ ] **D.** `RandomizedSearchCV` guarantees finding the global optimum in 1 iteration.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `RandomizedSearchCV` runs K-fold cross-validation internally on every sampled candidate.
- **Option B (Correct):** As noted in Section 3 of the Pre-Read, when the search space is too large to search exhaustively, `RandomizedSearchCV` samples a fixed number of candidates (`n_iter`) and validates each across folds.
- **Option C (Incorrect):** Pre-scaling before splitting still leaks data regardless of whether `GridSearchCV` or `RandomizedSearchCV` is used.
- **Option D (Incorrect):** Sampling does not guarantee the exact global optimum in 1 iteration, though it efficiently finds near-optimal settings under a compute budget.

</details>

---

### 40. Question

A credit card fraud detection system (0.2% fraud rate) evaluates two pipelines with 5-fold `StratifiedKFold`. Pipeline 1 applies `SMOTE().fit_resample(X, y)` first and then calls `cross_val_score(LogisticRegression(), X_res, y_res, cv=5)`. Pipeline 2 passes `imblearn.pipeline.Pipeline([('scaler', StandardScaler()), ('smote', SMOTE()), ('clf', LogisticRegression())])` into `cross_val_score(..., X, y, cv=skf)`. Which statements accurately contrast the two? Select every correct statement.

- [ ] **A.** Pipeline 1 suffers from severe data leakage because synthetic fraud examples created from the whole dataset appear in the validation folds, inflating CV scores.
- [ ] **B.** Pipeline 2 evaluates each validation fold on real, un-oversampled transactions, because `SMOTE` runs only on that fold's training split.
- [ ] **C.** Pipeline 1 correctly measures real-world fraud precision because validation folds contain 50% synthetic fraud cases.
- [ ] **D.** In Pipeline 2, `StandardScaler` is also fit strictly on each training fold before `SMOTE` generates synthetic neighbors in scaled space.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Pre-applying `SMOTE` before CV puts synthetic samples (and neighbors derived from validation points) into validation folds, giving misleadingly optimistic scores.
- **Option B (Correct):** Inside `imblearn.pipeline.Pipeline`, `SMOTE` resamples only training splits during `.fit()`, leaving validation folds untouched with real class prevalence.
- **Option C (Incorrect):** Evaluating on 50% synthetic fraud distorts real-world precision and false-positive rates when actual fraud is 0.2%.
- **Option D (Correct):** Because `('scaler', StandardScaler())` precedes `('smote', SMOTE())` in the pipeline, scaling fits on the fold's training data first, then `SMOTE` synthesizes samples within that scaled training fold.

</details>

---

### 41. Question

A data scientist runs `StandardScaler().fit_transform(X)` on the full dataset, then calls `train_test_split(X_scaled, y, test_size=0.2)` and trains a `LogisticRegression` model. Why did their development F1-score reach 0.97 while production F1-score dropped to 0.78 three weeks after launch?

- [ ] **A.** Scaling `X` before splitting leaked the test set's mean and standard deviation into the training representation, inflating development F1 without raising any error or warning; if hyperparameters were also tuned on that split, optimism worsened further.
- [ ] **B.** `LogisticRegression` weights decay by 19% every three weeks automatically.
- [ ] **C.** `train_test_split` always puts all minority-class observations into `X_test` when given scaled features.
- [ ] **D.** `StandardScaler().fit_transform(X)` converts `y` from binary labels into continuous floats.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Directly grounded in Pre-Read Practice Exercise 1 & 2: pre-splitting scaling leaks full-dataset distribution statistics into training/test evaluation silently, and combined with a lucky slice or test-set tuning can create a dramatic 0.97-to-0.78 production drop.
- **Option B (Incorrect):** Saved model weights do not decay automatically over calendar time (though real-world data drift can occur alongside evaluation leakage).
- **Option C (Incorrect):** `train_test_split` partitions randomly (or stratified if specified) regardless of whether `X` is scaled.
- **Option D (Incorrect):** `StandardScaler().fit_transform(X)` transforms only feature matrix `X`, never `y`.

</details>

---

### 42. Question

A Hyderabad insurance company predicts whether policyholders will file a claim next year, where only 5% of policyholders file claims. Which evaluation choices belong in a sound setup for this problem? Select every correct statement.

- [ ] **A.** Reserve an untouched stratified holdout test set (e.g., 20%) before any tuning or preprocessing.
- [ ] **B.** Use `StratifiedKFold(n_splits=5, shuffle=True, random_state=42)` on the training partition so every fold maintains roughly the 5% claim rate.
- [ ] **C.** Use an evaluation metric suited to imbalance (such as F1-score) rather than relying solely on raw accuracy, which a trivial "always predict no-claim" baseline gets 95% on.
- [ ] **D.** Wrap preprocessing (and optional `SMOTE`) inside an `imblearn.pipeline.Pipeline` during cross-validation.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** Protecting a stratified final test set prevents tuning leakage.
- **Option B (Correct):** Stratification guarantees ~5% positive claim cases in every validation fold.
- **Option C (Correct):** With 95% negative class, raw accuracy rewards predicting the majority class; `scoring="f1"` (as used in the Pre-Read) evaluates minority detection honestly.
- **Option D (Correct):** Pipeline encapsulation ensures scaling and resampling fit only on each fold's training split.

</details>

---

### 43. Question

In Practice Exercise 4 of the Pre-Read, a `GridSearchCV` search reports a best cross-validated F1-score of `0.94`, yet on a completely fresh holdout set the F1-score drops to `0.71`. Assuming the model architecture itself is not inherently bad, which factors can explain this 0.23 F1 gap? Select every correct statement.

- [ ] **A.** Preprocessing (such as `StandardScaler`) or `SMOTE` was applied to the dataset BEFORE passing `(X, y)` into `GridSearchCV`, causing CV folds to leak into one another while the fresh holdout set remained uncontaminated.
- [ ] **B.** Searching over a very large hyperparameter grid overfit the CV validation folds (selection bias / multiple-comparisons overfitting on a small dataset), producing an optimistic best CV score of 0.94.
- [ ] **C.** Temporal or group leakage existed inside the CV data (e.g., duplicate or correlated patient/customer records split across train and validation folds via `shuffle=True`), whereas the fresh holdout set came from genuinely unseen entities or a later time window.
- [ ] **D.** `GridSearchCV` always multiplies its internal F1-score by `1.32` unless `refit=False`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Pre-CV scaling or `SMOTE` leaks distribution/synthetic information across CV folds, inflating `0.94` while failing to generalize to the fresh holdout (`0.71`).
- **Option B (Correct):** Exhaustively trying many combinations on limited data can pick a hyperparameter tuple that got lucky on the CV folds (`0.94`) but drops on fresh data.
- **Option C (Correct):** Shuffling correlated/duplicate rows across CV folds leaks shared signal across train/val folds that does not exist on truly fresh holdout data.
- **Option D (Incorrect):** `GridSearchCV` reports the exact unscaled mean CV score; `refit=True` simply refits the best estimator on the full CV training pool after search completes.

</details>

---

### 44. Question

In the breast cancer case study from `Notes.md`, a doctor asks why the Random Forest flagged a sample as malignant even though she cannot trace 100 separate tree paths. Which response best leverages the Notes' guidance on business/clinical value?

- [ ] **A.** Explain that Random Forest is a black-box ensemble, share the ranked `feature_importances_` (showing `worst area`, `worst concave points`, `worst radius`, and `mean concave points` drive the model most), or use those top features to build a secondary interpretable Logistic Regression model.
- [ ] **B.** Print all 100 decision trees verbatim in raw text and ask the doctor to average the 100 leaf paths manually.
- [ ] **C.** Tell the doctor that feature importances represent the patient's individual blood pressure readings.
- [ ] **D.** Refit the model with `max_depth=1` and `n_estimators=1` without validating accuracy, because explainability always overrides accuracy.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Both `Notes.md` and `video_summary.md` explain that feature importance compensates for black-box complexity by highlighting key domain drivers (`worst area`, etc.) for stakeholders, and the "practical shortcut" feeds top RF features into Logistic Regression when full interpretability is needed.
- **Option B (Incorrect):** Manually tracing 100 trees is impractical and defeats the purpose of feature importance summarization.
- **Option C (Incorrect):** Feature importances are model-level global Mean Decrease in Gini weights, not an individual patient's measurements.
- **Option D (Incorrect):** Blindly sacrificing accuracy to `n_estimators=1, max_depth=1` ignores the explainability-accuracy trade-off.

</details>

---

### 45. Question

You have a trained `best_forest` model on your workstation in Bengaluru and want a clinical scoring server in Mumbai to run predictions on incoming patient records without shipping the historical patient training CSV. Which deployment steps from `Notes.md` are required? Select every correct statement.

- [ ] **A.** Serialize the trained model locally with `joblib.dump(best_forest, 'model_forest.pkl')`.
- [ ] **B.** Transfer `'model_forest.pkl'` to the Mumbai server and deserialize it with `loaded_model = joblib.load('model_forest.pkl')`.
- [ ] **C.** When predicting on a single incoming patient vector `x_new` of length 30, reshape it via `x_new.reshape(1, -1)` before calling `loaded_model.predict(...)`.
- [ ] **D.** Re-run `loaded_model.fit(X_train, y_train)` on the Mumbai server before calling `.predict()`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `joblib.dump()` serializes the fitted forest to disk as a portable pickle file.
- **Option B (Correct):** `joblib.load()` deserializes the model on the target machine without needing the training dataset.
- **Option C (Correct):** Single-observation vectors must be 2D `(1, 30)` so `.predict()` receives the expected `(n_samples, n_features)` shape.
- **Option D (Incorrect):** Calling `.fit()` again would require the training data and erase/overwrite the previously trained weights.

</details>

---

### 46. Question

In `Notes.md`, a data scientist wants to build an interpretable Logistic Regression model on a dataset with 60 candidate features without spending days doing manual variable-selection EDA. Following the Notes' "practical shortcut," what is the recommended workflow?

- [ ] **A.** Fit a `RandomForestClassifier` first, inspect `feature_importances_`, select the top ranked features (e.g., top 20), and train `LogisticRegression` on those selected features (inside a scaled `Pipeline`).
- [ ] **B.** Train `LogisticRegression` on all 60 unscaled features first, then train a `RandomForestClassifier` on its predicted probabilities.
- [ ] **C.** Pick the first 20 columns alphabetically so variable selection is reproducible.
- [ ] **D.** Fit `StandardScaler` on the test set and keep the 20 columns with the largest standard deviation.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Using Random Forest's greedy splitting to identify the top 20 informative features and then training Logistic Regression gives automatic selection plus linear interpretability.
- **Option B (Incorrect):** This reverses the shortcut and skips Random Forest's feature ranking.
- **Option C (Incorrect):** Alphabetical order has no relationship to predictive power.
- **Option D (Incorrect):** Inspecting test-set statistics causes data leakage, and high variance does not guarantee predictive relevance.

</details>

---

### 47. Question

While tuning `RandomForestClassifier` on a training/validation split, a practitioner observes the following progression as `max_depth` increases from `2` to `20`:

```rust
max_depth=2  -> Train Acc: 0.890 | Val Acc: 0.885
max_depth=4  -> Train Acc: 0.993 | Val Acc: 0.956
max_depth=10 -> Train Acc: 1.000 | Val Acc: 0.954
max_depth=20 -> Train Acc: 1.000 | Val Acc: 0.941
```

Which conclusion and action follow directly from `video_summary.md`?

- [ ] **A.** `max_depth=20` is optimal because Train Accuracy reached `1.000`.
- [ ] **B.** Beyond `max_depth=4`, Train Accuracy hits `1.000` while Validation Accuracy plateaus and then declines (`0.956 -> 0.954 -> 0.941`), indicating overfitting; `max_depth=4` gives the best validation generalization before overfitting degrades validation performance.
- [ ] **C.** `max_depth=2` is overfitting because Train Accuracy (`0.890`) is slightly higher than Validation Accuracy (`0.885`).
- [ ] **D.** `n_estimators` should be reduced to `1` to force Train Accuracy down to `0.50`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Selecting based on training accuracy rewards memorization and ignores declining validation performance.
- **Option B (Correct):** `video_summary.md` explicitly defines overfitting detection as training accuracy increasing while validation accuracy plateaus or decreases. Here `max_depth=4` achieves the peak validation accuracy (`0.956`) before deeper trees degrade validation generalization.
- **Option C (Incorrect):** At `max_depth=2`, train and val are both lower (~0.89) with almost zero gap, indicating underfitting relative to `max_depth=4`, not overfitting.
- **Option D (Incorrect):** Reducing trees to `1` increases variance and hurts generalization.

</details>

---

### 48. Question

Why should a data scientist NOT call `cross_val_score(rf, X_train, y_train, cv=5)` using a `RandomForestClassifier` after running `SelectFromModel` or `feature_importances_` selection on the combined `(X_train, y_train)` OUTSIDE the CV loop?

- [ ] **A.** Because feature selection run once on all of `(X_train, y_train)` has already peeked at the validation folds' target labels `y`, creating feature-selection leakage inside CV.
- [ ] **B.** Because `cross_val_score` only accepts `LogisticRegression` estimators.
- [ ] **C.** Because `feature_importances_` deletes columns from `X_train` in place.
- [ ] **D.** Because Scikit-Learn raises a `LeakageError` if `SelectFromModel` is outside a `Pipeline`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Supervised feature selection (like RF importance ranking) uses `y` to choose columns. If run on all data before CV splitting, every validation fold influenced which features survived—another silent form of data leakage unless placed inside a `Pipeline` step.
- **Option B (Incorrect):** `cross_val_score` works with any Scikit-Learn estimator or `Pipeline`.
- **Option C (Incorrect):** Reading `feature_importances_` does not mutate `X_train`.
- **Option D (Incorrect):** Scikit-Learn has no `LeakageError`; just like pre-CV scaling, pre-CV feature selection fails silently with overly optimistic CV scores.

</details>

---

### 49. Question

You build a `Pipeline` containing `('imputer', SimpleImputer(strategy='median'))`, `('scaler', StandardScaler())`, and `('model', LogisticRegression())`. When `pipe.predict(X_test)` is called after `pipe.fit(X_train, y_train)`, which parameters are used to impute and scale `X_test`?

- [ ] **A.** The median, mean, and standard deviation recomputed from `X_test` itself.
- [ ] **B.** The training medians learned by `SimpleImputer` and the training mean/standard deviation learned by `StandardScaler` during `pipe.fit(X_train, y_train)`.
- [ ] **C.** Zero for all missing values and raw unscaled values for `X_test`.
- [ ] **D.** The average of `X_train` and `X_test` statistics combined.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Recomputing statistics from `X_test` would leak test distribution info and fail entirely when predicting a single sample (`X_test` size = 1 has std = 0!).
- **Option B (Correct):** Calling `pipe.predict(X_test)` runs `.transform()` (NOT `.fit_transform()`) on all intermediate pipeline steps, strictly applying training-learned medians, means, and standard deviations.
- **Option C (Incorrect):** `Pipeline` applies the fitted transformers consistently rather than skipping them.
- **Option D (Incorrect):** Training statistics are never blended with `X_test` during `.predict()`.

</details>

---

### 50. Question

Suppose you deploy a `Pipeline([('scaler', StandardScaler()), ('model', LogisticRegression())])` using `joblib.dump(pipe, 'churn_pipe.pkl')` instead of dumping only `LogisticRegression`. Why is saving the entire `Pipeline` strongly preferred over saving only the inner classifier?

- [ ] **A.** Saving the whole `Pipeline` bundles the fitted `StandardScaler` (its training `mean_` and `scale_`) together with the fitted `LogisticRegression`, guaranteeing raw production records receive the exact training-time transformation before `.predict()`.
- [ ] **B.** `joblib.dump()` cannot serialize a standalone `LogisticRegression` object.
- [ ] **C.** Saving a `Pipeline` automatically performs 5-fold cross-validation every time `.predict()` is called in production.
- [ ] **D.** Saving a `Pipeline` removes the requirement to reshape a single 1D sample into 2D `(1, n_features)`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** As noted in `Notes.md`, the pipeline as a whole is the prediction object. Bundling `StandardScaler` and `LogisticRegression` into one pickled `Pipeline` ensures production inputs are scaled using the exact training statistics (`mean_` and `scale_`), preventing scale-mismatch bugs.
- **Option B (Incorrect):** `joblib.dump()` can serialize standalone estimators, but doing so risks forgetting or misapplying the matching scaler in production.
- **Option C (Incorrect):** `.predict()` only runs forward inference through the fitted steps.
- **Option D (Incorrect):** `Pipeline.predict()` still expects a 2D input `(n_samples, n_features)`.

</details>

---

### 51. Question

In a dataset of `40` hospital patients (`21` readmitted within 30 days, `19` not readmitted), a colleague runs plain `KFold(n_splits=5, shuffle=True, random_state=42)` and observes one fold with 6 readmitted and 2 non-readmitted patients (`75%` positive) and another fold with 2 readmitted and 6 non-readmitted patients (`25%` positive). Why is this problematic, and what fixes it?

- [ ] **A.** The true dataset rate is `52.5%` positive (`21/40`), so uneven folds distort fold-by-fold accuracy and recall; switching to `StratifiedKFold(n_splits=5, shuffle=True, random_state=42)` keeps every fold at either `5/8` or `4/8` positive (`50%–62.5%`).
- [ ] **B.** Plain `KFold` mislabels positive patients as negative; switching to `MinMaxScaler` fixes the class ratio.
- [ ] **C.** `KFold` cannot split 40 observations into 5 folds evenly; switching to `n_splits=3` fixes it.
- [ ] **D.** The problem is caused by `random_state=42`; removing `random_state` guarantees identical class counts in every fold.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In the `Cross_validation.ipynb` patient readmission example (`21` positive, `19` negative, `52.5%` positive), plain `KFold` ignores `y`, yielding skewed fold class balances, whereas `StratifiedKFold` forces each 8-patient fold to stay as close as possible to `21/40` (`[5 pos, 3 neg]` in 1 fold and `[4 pos, 4 neg]` in 4 folds).
- **Option B (Incorrect):** `KFold` never alters target labels, and feature scaling has no effect on class counts.
- **Option C (Incorrect):** `40 / 5 = 8` divides evenly!
- **Option D (Incorrect):** Removing `random_state` simply makes plain `KFold` non-reproducible without stratifying classes.

</details>

---

### 52. Question

A data scientist compares two models on an imbalanced credit-scoring dataset (8% default rate) using 5-fold `StratifiedKFold` with `scoring="f1"`. Model A scores `[0.64, 0.66, 0.65, 0.63, 0.67]` (mean `0.65`, std `0.014`), while Model B scores `[0.82, 0.45, 0.78, 0.49, 0.71]` (mean `0.65`, std `0.150`). Which statements are valid conclusions? Select every correct statement.

- [ ] **A.** Both models have the exact same mean cross-validated F1-score (`0.65`).
- [ ] **B.** Model A generalizes much more consistently across folds (10x lower standard deviation), whereas Model B's performance depends heavily on which slice of data it happens to see.
- [ ] **C.** Model B is strictly better for production because its single highest fold (`0.82`) exceeds any fold of Model A.
- [ ] **D.** Reporting only the mean (`0.65`) without the standard deviation hides the severe instability of Model B.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** `(0.64+0.66+0.65+0.63+0.67)/5 = 0.65` and `(0.82+0.45+0.78+0.49+0.71)/5 = 0.65`.
- **Option B (Correct):** As emphasized in `Notes.md` and `video_summary.md`, low standard deviation across folds indicates reliable generalization, whereas wide swings (`0.45` to `0.82`) signal high split sensitivity.
- **Option C (Incorrect):** Picking a model based on its single luckiest fold (`0.82`) commits the exact "one lucky slice" fallacy.
- **Option D (Correct):** The Pre-Read specifically stresses reporting an average together with spread across folds, not a single summary number alone.

</details>

---

### 53. Question

During deployment, a clinic tests a pickled `RandomForestClassifier` trained on 30 breast cancer features by passing a 1D list `sample = X_test[0]`. Scikit-Learn raises a `ValueError` asking to reshape data using `array.reshape(-1, 1)` or `array.reshape(1, -1)`. Which reshape call is correct here, and why?

- [ ] **A.** `sample.reshape(-1, 1)`, because 1 sample with 30 features must become 30 rows and 1 column.
- [ ] **B.** `sample.reshape(1, -1)`, because 1 observation with 30 features must become 1 row and 30 columns `(1, 30)`.
- [ ] **C.** `sample.reshape(30, 30)`, because Random Forest has 30 features.
- [ ] **D.** Neither; `joblib.load()` requires passing `y_test[0]` alongside `X_test[0]`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `reshape(-1, 1)` turns a 30-element 1D vector into shape `(30, 1)` (30 samples, 1 feature each), which would still fail the 30-feature check.
- **Option B (Correct):** `reshape(1, -1)` creates 1 row (sample) and infers `30` columns (features) automatically, matching `Notes.md` and `RandomForest.ipynb` (`sample = X_test[0].reshape(1, -1)`).
- **Option C (Incorrect):** `30` elements cannot be reshaped into `(30, 30)` (`900` elements).
- **Option D (Incorrect):** `.predict()` takes only `X`, never `y`.

</details>

---

### 54. Question

Suppose you are inspecting `RandomForestClassifier(n_estimators=100, max_depth=4, random_state=42)` vs. `RandomForestClassifier(n_estimators=100, random_state=42)` on the breast cancer dataset. In `RandomForest.ipynb`, the unconstrained forest achieved `Train accuracy: 1.0` and `Test accuracy: 0.9561`, whereas `max_depth=4` achieved `Train accuracy: 0.9934` and `Test accuracy: 0.9561`. Why might a practitioner prefer `max_depth=4` in production?

- [ ] **A.** Limiting `max_depth=4` reduces overfitting gap (`1.0 - 0.9561 = 0.0439` down to `0.9934 - 0.9561 = 0.0373`), produces shallower/simpler trees with faster inference and smaller pickled file size, while retaining the exact same test accuracy (`0.9561`).
- [ ] **B.** `max_depth=4` forces all 100 trees to be identical so the model becomes a single decision tree.
- [ ] **C.** Unconstrained `RandomForestClassifier` cannot be saved with `joblib.dump()`.
- [ ] **D.** `max_depth=4` guarantees 100% accuracy on future unseen patients.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Both models score `0.9561` on test, but `max_depth=4` avoids memorizing every training point (`0.9934` vs `1.0`), keeps trees compact, and avoids unnecessary depth variance.
- **Option B (Incorrect):** Bagging (bootstrap sampling) and random feature subsets at each split still produce 100 distinct trees.
- **Option C (Incorrect):** Any fitted `RandomForestClassifier` can be pickled with `joblib.dump()`.
- **Option D (Incorrect):** No depth constraint guarantees 100% unseen generalization.

</details>

---

### 55. Question

In a Bengaluru fintech loan-default dataset, you include `account_closure_reason` (a field populated only after a loan finishes or defaults) as an input feature. Cross-validation yields 99.4% accuracy, yet in live loan origination (when predicting before approval), accuracy collapses. What type of leakage occurred?

- [ ] **A.** Preprocessing scaling leakage from `MinMaxScaler`.
- [ ] **B.** Target / post-outcome temporal leakage: a feature recorded after the outcome occurs is unavailable at real-world prediction time.
- [ ] **C.** Pickling deserialization leakage from `joblib.load()`.
- [ ] **D.** Stratification leakage from `StratifiedKFold`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Scaling does not introduce post-outcome columns.
- **Option B (Correct):** Just like post-discharge lab results in the Pre-Read's hospital readmission example, `account_closure_reason` is generated after the loan outcome is known and cannot exist at application time.
- **Option C (Incorrect):** `joblib.load()` merely restores the model.
- **Option D (Incorrect):** `StratifiedKFold` prevents class-imbalance split bias and does not leak target outcomes.

</details>

---

### 56. Question

A data scientist splits a `2,000`-row dataset into `80%` development (`train_val`, `1,600` rows) and `20%` holdout test (`400` rows). She runs `GridSearchCV` with `5`-fold CV on `train_val` using a `Pipeline` of `StandardScaler` + `LogisticRegression` over `6` candidate values of `C`. How many rows does `StandardScaler` compute its `mean_` and `scale_` from inside each individual CV fold fit?

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `1280`

#### Explanations:
- The `train_val` pool passed to `GridSearchCV` has `0.80 × 2,000 = 1,600` rows.
- In 5-fold CV, each fold holds out `1,600 / 5 = 320` rows for validation and uses the remaining `4` folds (`1,600 - 320 = 1,280` rows) as the training fold.
- Because `StandardScaler` is inside the `Pipeline`, it fits strictly on those `1,280` training-fold rows in each CV split.

</details>

---

### 57. Question

Which mistakes represent forms of data leakage covered across the Pre-Read, Notes, and Video Summary? Select every correct statement.

- [ ] **A.** Calling `StandardScaler().fit_transform(X)` on the full dataset before `train_test_split` or `cross_val_score`.
- [ ] **B.** Repeatedly tuning `n_estimators` and `max_depth` while checking `forest.score(X_test, y_test)` to pick the winner.
- [ ] **C.** Applying `SMOTE().fit_resample(X, y)` on the full dataset before running K-fold cross-validation.
- [ ] **D.** Including features recorded after the target event occurs (such as post-discharge lab results for 30-day readmission).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** Preprocessing leakage (Pre-Read Problem 3).
- **Option B (Correct):** Test-set hyperparameter tuning leakage (Pre-Read Problem 4, Notes Section 2, and observed in `RandomForest.ipynb` loops before CV is introduced).
- **Option C (Correct):** Resampling leakage across folds (Pre-Read Step 5 & Credit Card Fraud example).
- **Option D (Correct):** Target/temporal leakage (Pre-Read Section 3 Hospital example).

</details>

---

### 58. Question

Why does `Notes.md` caution that a Random Forest is NOT automatically immune to test-set data leakage even though it doesn't need `StandardScaler`?

- [ ] **A.** Because repeatedly tuning `n_estimators`, `max_depth`, and `max_features` against `X_test` still leaks test-set information into hyperparameter choices.
- [ ] **B.** Because `RandomForestClassifier` internally runs `StandardScaler` on `X_test` during `.fit()`.
- [ ] **C.** Because Gini impurity requires access to `y_test` during training.
- [ ] **D.** Because `joblib.dump()` writes `X_test` into the `.pkl` file.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Even without feature scaling, tuning Random Forest hyperparameters by looking at `X_test` accuracy leaks test performance into model selection.
- **Option B (Incorrect):** `RandomForestClassifier` does not scale features.
- **Option C (Incorrect):** Gini impurity is computed strictly from `y_train` in `.fit(X_train, y_train)`.
- **Option D (Incorrect):** `joblib.dump()` serializes only the fitted model parameters/trees, not `X_test`.

</details>

---

### 59. Question

When building a fraud detection pipeline with `imblearn.pipeline.Pipeline([('scaler', StandardScaler()), ('smote', SMOTE(random_state=42)), ('clf', LogisticRegression())])`, what happens when `pipeline.score(X_val, y_val)` is called during a CV fold?

- [ ] **A.** `StandardScaler` transforms `X_val` using the training-fold mean/std, `SMOTE` is bypassed (not applied to `X_val, y_val`), and `LogisticRegression` scores the real, untouched `y_val`.
- [ ] **B.** `SMOTE` generates synthetic fraud rows inside `X_val` so that `y_val` becomes 50% fraud before scoring.
- [ ] **C.** `StandardScaler` re-fits on `X_val` before `LogisticRegression` predicts.
- [ ] **D.** `Pipeline` skips `StandardScaler` during `.score()` and feeds raw unscaled `X_val` to `LogisticRegression`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `imblearn.pipeline.Pipeline` applies `fit_resample` only during `.fit()`. During `.predict()` or `.score()`, samplers (`SMOTE`) are skipped automatically, while transformers (`StandardScaler`) call `.transform()` using training-fold parameters.
- **Option B (Incorrect):** Resampling validation/test sets would evaluate the model on fake synthetic samples rather than real-world prevalence.
- **Option C (Incorrect):** `StandardScaler` never re-fits during `.score()`.
- **Option D (Incorrect):** Skipping `StandardScaler` at inference time would corrupt predictions due to scale mismatch.

</details>

---

### 60. Question

In `Notes.md`, what does the checklist item "if validation scores across all five folds are close to each other and reasonably high" verify about a model?

- [ ] **A.** That the model generalizes consistently regardless of which subset of data it sees, rather than overfitting one lucky split.
- [ ] **B.** That the model has zero training error (`1.00`) on every fold.
- [ ] **C.** That `StandardScaler` was run before splitting.
- [ ] **D.** That `n_estimators` equals `max_depth`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** This corresponds directly to the decision diamond in the `Notes.md` Mermaid flowchart: close and reasonably high CV scores indicate strong generalization, whereas wide swings indicate overfitting to particular splits.
- **Option B (Incorrect):** Training error is not what CV fold scores measure; CV scores measure validation performance.
- **Option C (Incorrect):** Running `StandardScaler` before splitting is leakage, not something verified by score consistency.
- **Option D (Incorrect):** `n_estimators` and `max_depth` are unrelated hyperparameters.

</details>

---

### 61. Question

A data scientist has two numerical features: `annual_income` ranging from `240,000` to `2,400,000` and `years_employed` ranging from `0` to `30`. She plans to train a `LogisticRegression` classifier. Which statements are true regarding scaling? Select every correct statement.

- [ ] **A.** Without scaling, `annual_income` values are roughly 10,000–100,000× larger than `years_employed`, distorting coefficient magnitudes and gradient descent convergence.
- [ ] **B.** Using `StandardScaler` inside a `Pipeline` puts both features on a zero-mean, unit-variance scale (typically roughly `-3` to `+3`) learned solely from `X_train`.
- [ ] **C.** Using `MinMaxScaler` inside a `Pipeline` maps training values of both features onto `[0, 1]`.
- [ ] **D.** If `annual_income` in a new test patient happens to be `2,600,000` (above the training max of `2,400,000`), a `MinMaxScaler` fit on `X_train` will produce a scaled value greater than `1.0` for that test observation.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** Extreme scale differences distort weighted sums and optimization in logistic/linear regression.
- **Option B (Correct):** `StandardScaler` inside `Pipeline` fits mean and std on `X_train` only and standardizes both columns.
- **Option C (Correct):** `MinMaxScaler` maps `[min_train, max_train]` to `[0, 1]`.
- **Option D (Correct):** Because `MinMaxScaler` must NOT refit on `X_test`, a test value exceeding `max_train` (`2,600,000 > 2,400,000`) transforms to `(2,600,000 - 240,000) / (2,400,000 - 240,000) = 1.0926 > 1.0` — which is completely normal and proof that leakage did not occur!

</details>

---

### 62. Question

Suppose you are comparing `DecisionTreeClassifier(max_depth=4)` (test accuracy `0.9386`) and `RandomForestClassifier(n_estimators=100, max_depth=4)` (test accuracy `0.9561`) for a regulated banking credit decision where auditors require explaining individual rejections. According to `Notes.md` and `video_summary.md`, which trade-off analysis is most accurate?

- [ ] **A.** The single decision tree is less accurate (`0.9386` vs. `0.9561`) but offers full rule-path transparency for every individual rejection; the random forest is higher accuracy (`0.9561`) but is a black box whose `feature_importances_` only gives global, not individual-path, interpretability.
- [ ] **B.** The random forest is strictly more explainable than a single decision tree because it has 100 trees instead of 1.
- [ ] **C.** The single decision tree is a black box because its depth is 4.
- [ ] **D.** Both models produce identical predictions on every observation because both use `max_depth=4`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** This captures the core explainability-versus-accuracy trade-off demonstrated directly in `RandomForest.ipynb` Cell 12 and `Notes.md`.
- **Option B (Incorrect):** Having 100 trees with bootstrap and feature sampling makes individual prediction paths untraceable (black box).
- **Option C (Incorrect):** A single depth-4 tree is easy to inspect and trace rule by rule.
- **Option D (Incorrect):** Their test accuracies already differ (`0.9386` vs. `0.9561`) because Random Forest aggregates 100 bagged, randomly sampled trees.

</details>

---

### 63. Question

You run `GridSearchCV` on `X_train, y_train` with `param_grid = {'n_estimators': [50, 100, 200], 'max_depth': [3, 4, 5], 'max_features': [3, 5, 7]}` and `cv=StratifiedKFold(n_splits=5, shuffle=True, random_state=42)` with default `refit=True`. How many total `RandomForestClassifier` fits are executed during `search.fit(X_train, y_train)`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `136`

#### Explanations:
- Number of hyperparameter combinations: `3 (n_estimators) × 3 (max_depth) × 3 (max_features) = 27` combinations.
- With `5`-fold CV, each combination is fit `5` times: `27 × 5 = 135` CV fits.
- Because `refit=True` (default in Scikit-Learn), `GridSearchCV` performs `+1` final refit of the winning combination on the full `(X_train, y_train)` set: `135 + 1 = 136` total fits.

</details>

---

### 64. Question

In the `RandomForest.ipynb` workflow, the author wrote three separate `for` loops testing `n_estimators`, then `max_depth`, then `max_features`, each time printing `f.score(X_test, y_test)`. What are the two methodological flaws with that notebook exploration if used to finalize a production model? Select every correct statement.

- [ ] **A.** Repeatedly checking `X_test` accuracy to pick `n_estimators`, `max_depth`, and `max_features` leaks the test set into hyperparameter selection.
- [ ] **B.** Tuning one hyperparameter at a time in separate loops misses interaction effects between parameters (unlike `GridSearchCV`, which searches combinations jointly across CV folds).
- [ ] **C.** Passing `random_state=42` to `RandomForestClassifier` causes data leakage between `X_train` and `X_test`.
- [ ] **D.** Evaluating `f.score(X_test, y_test)` modifies `X_test` labels in place.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** Checking `X_test` across tuning loops is Problem 4 from the Pre-Read (tuning hyperparameters on the test set).
- **Option B (Correct):** Separate 1D loops hold other parameters fixed rather than evaluating combinations jointly with CV (`GridSearchCV` or `RandomizedSearchCV`).
- **Option C (Incorrect):** `random_state=42` merely ensures reproducibility and does not leak data.
- **Option D (Incorrect):** `.score()` is read-only and never modifies `X_test` or `y_test`.

</details>

---

### 65. Question

When using `RandomizedSearchCV(pipe, param_distributions, n_iter=20, cv=skf, scoring='f1', random_state=42)` where `skf` has `n_splits=5` and `refit=True` (default), how many total pipeline fits are performed?

- [ ] **A.** `20` fits
- [ ] **B.** `100` fits
- [ ] **C.** `101` fits
- [ ] **D.** `25` fits

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `20` is only `n_iter` (the number of sampled candidates), ignoring the 5 CV folds per candidate and final refit.
- **Option B (Incorrect):** `20 × 5 = 100` counts only the CV fits and misses the `+1` final refit on all of `X_train, y_train` when `refit=True`.
- **Option C (Correct):** `20 candidates × 5 folds + 1 final refit = 101` total fits.
- **Option D (Incorrect):** `20 + 5 = 25` adds instead of multiplying `n_iter × cv`.

</details>

---

### 66. Question

Which scenario illustrates why "consistent scores across folds" is necessary BEFORE trusting a model's mean CV score?

- [ ] **A.** A 5-fold CV run yields `[0.99, 0.99, 0.99, 0.99, 0.44]` (mean `0.88`), revealing that the model fails catastrophically on one slice of the population despite a seemingly decent `0.88` average.
- [ ] **B.** A 5-fold CV run yields `[0.88, 0.87, 0.89, 0.88, 0.88]` (mean `0.88`), proving the model is overfitting.
- [ ] **C.** A 5-fold CV run yields `[0.25, 0.26, 0.24, 0.25, 0.25]`, proving the model is strong and ready for production.
- [ ] **D.** A single 80/20 split yields `0.91`, proving standard deviation across folds is `0.00`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** A high mean (`0.88`) can mask severe instability on one fold (`0.44`), warning that the model's generalization depends heavily on which data subset it sees.
- **Option B (Incorrect):** Consistent scores around `0.88` with tiny spread indicate strong, reliable generalization, not overfitting.
- **Option C (Incorrect):** Consistent scores around `0.25` indicate a stable yet weak model (`Notes.md`).
- **Option D (Incorrect):** A single split has only one score and cannot measure fold-to-fold standard deviation.

</details>

---

### 67. Question

In `Notes.md`, why is a `Pipeline` described using the analogy of a "plumbing process"?

- [ ] **A.** Because data flows sequentially through connected stages—such as imputation, encoding, scaling, and model fitting—in one `.fit()` or `.predict()` call without manually calling intermediate steps.
- [ ] **B.** Because `Pipeline` drains out rows with missing values automatically without an imputer.
- [ ] **C.** Because `Pipeline` runs all steps in parallel simultaneously on separate GPUs.
- [ ] **D.** Because `Pipeline` compresses `.pkl` files using gzip compression.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Directly from `Notes.md`: like connected plumbing pipes, data flows sequentially through preprocessing steps into the estimator in one unified call.
- **Option B (Incorrect):** Missing values are only imputed if an explicit imputer step is included in `steps`.
- **Option C (Incorrect):** Pipeline steps execute sequentially in order (`step 0 -> step 1 -> ...`), not in parallel.
- **Option D (Incorrect):** File compression is handled by `joblib.dump(..., compress=...)`, not `Pipeline`.

</details>

---

### 68. Question

A team deploys a `Pipeline` model for loan approval, then receives a raw JSON request containing 5 features for a single applicant. Before calling `loaded_pipe.predict(...)`, what transformations must the team manually code on that single applicant vector?

- [ ] **A.** Manually compute `(x - mean) / std` using hardcoded values, then pass to `loaded_pipe.predict()`.
- [ ] **B.** Only reshape the 5-element vector into 2D `(1, 5)` (e.g., `x.reshape(1, -1)`), because `loaded_pipe` automatically applies its stored `StandardScaler` inside `.predict()`.
- [ ] **C.** Run `StandardScaler().fit_transform(x.reshape(1, -1))` first so the single row is standardized to zero.
- [ ] **D.** Run `SMOTE` on the single observation to generate 5 synthetic neighbors first.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Manually scaling before passing into a `Pipeline` that already contains `StandardScaler` would double-scale the input!
- **Option B (Correct):** The loaded `Pipeline` automatically applies `.transform()` using the training scaler statistics; the caller only needs to provide a 2D shape `(1, 5)`.
- **Option C (Incorrect):** Fitting `StandardScaler` on a single row sets `x - mean = 0` and `std = 0`, destroying all feature information!
- **Option D (Incorrect):** `SMOTE` is never applied at inference time.

</details>

---

### 69. Question

Which statements accurately compare `KFold` and `StratifiedKFold` when applied to a continuous-target regression dataset (e.g., predicting house prices in INR)?

- [ ] **A.** `KFold` works directly on continuous regression targets, whereas `StratifiedKFold` is designed for discrete classification labels and raises an error on continuous float targets.
- [ ] **B.** `StratifiedKFold` automatically converts continuous prices into binary classes before splitting.
- [ ] **C.** Both `KFold` and `StratifiedKFold` require `SMOTE` for regression problems.
- [ ] **D.** Neither `KFold` nor `StratifiedKFold` can be passed to `cross_val_score()`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `StratifiedKFold` stratifies by discrete class labels (`supported target types are: ('binary', 'multiclass')`); for continuous targets, standard `KFold` is used.
- **Option B (Incorrect):** `StratifiedKFold` does not discretize continuous targets.
- **Option C (Incorrect):** `SMOTE` is an oversampling technique for imbalanced classification, not standard regression.
- **Option D (Incorrect):** Both are standard CV splitters accepted by `cross_val_score(cv=...)`.

</details>

---

### 70. Question

A model achieves `Train accuracy = 0.72` and `5-fold CV mean accuracy = 0.71` (`std = 0.015`). How should you diagnose this model compared to one with `Train accuracy = 1.00` and `5-fold CV mean accuracy = 0.71` (`std = 0.095`)?

- [ ] **A.** Both models are equally overfit because both have `0.71` CV accuracy.
- [ ] **B.** The first model (`0.72` train vs. `0.71` CV, low std) generalizes consistently with virtually no overfitting gap (though further feature/model improvements may boost capacity), whereas the second model (`1.00` train vs. `0.71` CV, high std) severely overfits training splits.
- [ ] **C.** The second model is better because its training accuracy is `1.00`.
- [ ] **D.** The first model has data leakage because `0.72` and `0.71` are too close together.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Overfitting is characterized by a large gap between training performance and validation generalization (and high fold variance), not by CV accuracy alone.
- **Option B (Correct):** Model 1 has a negligible `0.01` train-CV gap and tight fold consistency (`std=0.015`), whereas Model 2 memorizes training data (`1.00`) while losing `0.29` on validation with high variance (`std=0.095`).
- **Option C (Incorrect):** Training memorization (`1.00`) paired with `0.71` validation indicates high variance / overfitting.
- **Option D (Incorrect):** Close train and CV scores without inflated leakage reflect low variance, not leakage.

</details>

---

### 71. Question

Consider the following code snippet from `Cross_validation.ipynb`:

```python
df = pd.read_csv("patient_readmission.csv")
X = df[["age", "length_of_stay_days", "num_prior_visits", "num_medications", "has_chronic_condition"]]
y = df["readmitted_30d"]

pipe = Pipeline(steps = [("scaler", StandardScaler()), ("model", LogisticRegression(max_iter=1000))])

for rs in [0, 1, 42, 7, 99]:
    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.25, random_state=rs, stratify=y)
    pipe.fit(Xtr, ytr)
    print("random_state:", rs, "-> test accuracy:", round(pipe.score(Xte, yte), 3))
```

Given that `patient_readmission.csv` has `40` rows and `9` columns (`21` readmitted, `19` not readmitted), what does `len(yte)` (Cell 1 of the notebook) evaluate to, and why does the loop vary `rs` across `[0, 1, 42, 7, 99]`?

- [ ] **A.** `len(yte)` is `10` (`25%` of `40`); varying `random_state` demonstrates how much a single train-test split's test accuracy fluctuates purely due to which 10 patients land in `Xte`.
- [ ] **B.** `len(yte)` is `8` (`20%` of `40`); varying `random_state` tunes `LogisticRegression`'s regularization strength `C`.
- [ ] **C.** `len(yte)` is `30`; varying `random_state` performs 5-fold cross-validation where folds never overlap.
- [ ] **D.** `len(yte)` is `40`; varying `random_state` fits `StandardScaler` on the full dataset before splitting.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `test_size=0.25` on `40` observations puts `0.25 × 40 = 10` samples in `Xte, yte` (and `30` in `Xtr, ytr`). Looping over 5 different random seeds shows that a single split's accuracy changes depending on the random draw, motivating `cross_val_score` in Cell 3.
- **Option B (Incorrect):** `0.25 × 40 = 10` (not `8`), and `random_state` controls split randomness, not `C`.
- **Option C (Incorrect):** `30` is `len(ytr)`, not `len(yte)`, and repeated random splits with `train_test_split` can overlap across iterations (unlike disjoint K-fold splits).
- **Option D (Incorrect):** `StandardScaler` is inside `pipe`, so it fits only on `Xtr` (`30` rows), and `len(yte)` is `10`.

</details>

---

### 72. Question

In `Cross_validation.ipynb` Cell 0, `df` has `9` columns, yet `X` selects only `5` columns and `y` selects `1` column (`readmitted_30d`). Based on `Notes.md`, which `3` columns from the dataset were intentionally omitted from `X`?

- [ ] **A.** `age`, `num_prior_visits`, and `has_chronic_condition`
- [ ] **B.** `patient_id`, `discharge_note` (text/non-numeric), and `risk_flag` (or equivalent non-feature/ID/leakage columns described in the Notes: patient ID, discharge note, risk flag)
- [ ] **C.** `StandardScaler`, `Pipeline`, and `LogisticRegression`
- [ ] **D.** `Xtr`, `Xte`, and `ytr`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Those three columns are explicitly included in `X`.
- **Option B (Correct):** `Notes.md` lists the 9 columns of `patient_readmission.csv` as: patient ID, age, length of stay, number of prior visits, medication, chronic condition, discharge note, risk flag, and the binary target (`readmitted_30d`). Excluding the 5 numeric features in `X` and 1 target `y` leaves patient ID, discharge note, and risk flag.
- **Option C (Incorrect):** Those are Scikit-Learn classes, not CSV columns.
- **Option D (Incorrect):** Those are split variable names in Python, not CSV columns.

</details>

---

### 73. Question

Examine Cells 3 and 4 of `Cross_validation.ipynb`:

```python
pipe = Pipeline([("scaler", StandardScaler()), ("model", LogisticRegression(max_iter=1000))])
skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)

scores = cross_val_score(pipe, X, y, cv=skf, scoring="accuracy")
print("Fold scores:", scores)
print("Mean accuracy:", scores.mean())
print("Std deviation:", scores.std())
```

Which statements accurately describe what this code produces and how it executes? Select every correct statement.

- [ ] **A.** `scores` is a NumPy array of length `5`, containing one accuracy score per validation fold.
- [ ] **B.** Inside each of the `5` folds, `StandardScaler` is fit exclusively on the `32` training patients and used to transform the `8` validation patients.
- [ ] **C.** `max_iter=1000` is passed to `LogisticRegression` to ensure the optimizer has enough iterations to converge on each training fold.
- [ ] **D.** `scores.std()` computes the sample standard deviation using Bessel's correction (`ddof=1`) by default in NumPy.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `cross_val_score` with `n_splits=5` returns a 5-element NumPy array of fold scores.
- **Option B (Correct):** `40` observations across `5` folds gives `8` validation rows and `32` training rows per fold; wrapping `StandardScaler` inside `pipe` guarantees training-only fitting per fold.
- **Option C (Correct):** Increasing `max_iter` from Scikit-Learn's default `100` to `1000` prevents `ConvergenceWarning` during logistic regression optimization.
- **Option D (Incorrect):** In NumPy, `ndarray.std()` defaults to `ddof=0` (population standard deviation dividing by `N = 5`), not `ddof=1`.

</details>

---

### 74. Question

In `Cross_validation.ipynb` Cell 4:

```python
kf = KFold(n_splits=5, shuffle=True, random_state=42)
for i, (train_idx, test_idx) in enumerate(kf.split(X, y)):
    print(f"  fold {i}:", y.iloc[test_idx].value_counts().to_dict())
```

What does `train_idx` and `test_idx` represent, and what values can `i` take?

- [ ] **A.** `train_idx` contains `32` integer row positions for training, `test_idx` contains `8` integer row positions for validation, and `i` runs from `0` to `4`.
- [ ] **B.** `train_idx` contains `8` column names, `test_idx` contains `32` column names, and `i` runs from `1` to `5`.
- [ ] **C.** `train_idx` and `test_idx` contain scaled feature arrays already transformed by `StandardScaler`.
- [ ] **D.** `train_idx` and `test_idx` are identical on every fold `i` because `random_state=42` is fixed.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `.split(X, y)` yields `(train_indices, test_indices)` index arrays for each of the 5 folds (`i = 0, 1, 2, 3, 4`), with `32` train indices and `8` validation indices on a 40-row dataset.
- **Option B (Incorrect):** `.split()` returns row indices (not column names), and `enumerate(...)` starts at `0` by default (`0..4`).
- **Option C (Incorrect):** `.split()` returns integer index arrays, not transformed feature data.
- **Option D (Incorrect):** `random_state=42` makes the 5-fold partition reproducible across runs, while each fold `i = 0..4` selects a distinct disjoint 8-row `test_idx`.

</details>

---

### 75. Question

In `RandomForest.ipynb` Cells 1–2:

```python
data = load_breast_cancer()
X, y = data.data, data.target
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)
```

Given `load_breast_cancer()` has `569` samples (`212` malignant `0`, `357` benign `1`) and `30` features, how many samples are in `X_test`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `114`

#### Explanations:
- `test_size=0.2` on `569` total samples assigns `ceil(0.2 × 569) = 114` samples to `X_test` (specifically `42` class `0` and `72` class `1`), leaving `569 - 114 = 455` samples in `X_train` (`170` class `0` and `285` class `1`).

</details>

---

### 76. Question

In `RandomForest.ipynb` Cells 3–6, two models are evaluated on the breast cancer dataset (`455` train rows, `114` test rows):

```python
# Model 1 (Cell 3-4)
forest = RandomForestClassifier(n_estimators=100, random_state=42)
forest.fit(X_train, y_train)
print("Train accuracy:", forest.score(X_train, y_train))
print("Test accuracy:", forest.score(X_test, y_test))
# Output: Train accuracy: 1.0 | Test accuracy: 0.956140350877193

# Model 2 (Cell 5-6)
forest = RandomForestClassifier(n_estimators=100, max_depth=4, random_state=42)
forest.fit(X_train, y_train)
print("Train accuracy:", forest.score(X_train, y_train))
print("Test accuracy:", forest.score(X_test, y_test))
# Output: Train accuracy: 0.9934065934065934 | Test accuracy: 0.956140350877193
```

Which statements accurately explain these exact outputs? Select every correct statement.

- [ ] **A.** In Model 1 (`max_depth=None` default), trees grow until leaves are pure or reach minimum split size, memorizing all `455/455` training observations (`1.0`).
- [ ] **B.** In Model 2 (`max_depth=4`), restricting tree depth causes `3` training observations to be misclassified (`452/455 = 0.99340659...`), slightly curbing training memorization.
- [ ] **C.** Both models achieve `109/114 = 0.95614035...` test accuracy (`5` misclassified out of `114` test rows).
- [ ] **D.** Setting `max_depth=4` caused Model 2 to underfit severely because its test accuracy dropped below `0.90`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Without a depth cap (`max_depth=None`), the 100-tree forest achieves 100% accuracy (`455/455 = 1.0`) on the training set.
- **Option B (Correct):** `452 / 455 = 0.9934065934065934`, showing 3 training errors once depth is capped at 4.
- **Option C (Correct):** `109 / 114 = 0.956140350877193`, meaning both models got the exact same count (`109`) correct on the 114-row test set.
- **Option D (Incorrect):** Model 2's test accuracy (`0.9561`) matches Model 1 identically with zero degradation.

</details>

---

### 77. Question

Examine Cell 9 of `RandomForest.ipynb`:

```python
for n in [1, 5, 10, 50, 100, 200]:
    f = RandomForestClassifier(n_estimators=n, random_state=42)
    f.fit(X_train, y_train)
    print(f"n_estimators={n}: Test accuracy = {f.score(X_test, y_test):.4f}")
```

```rust
n_estimators=1: Test accuracy = 0.9474
n_estimators=5: Test accuracy = 0.9386
n_estimators=10: Test accuracy = 0.9386
n_estimators=50: Test accuracy = 0.9561
n_estimators=100: Test accuracy = 0.9561
n_estimators=200: Test accuracy = 0.9561
```

What does this output reveal about increasing `n_estimators` from `50` to `200` on this split?

- [ ] **A.** Test accuracy improves linearly with every additional tree (`200` beats `100` which beats `50`).
- [ ] **B.** Test accuracy plateaus at `0.9561` from `n_estimators=50` onward (`50`, `100`, `200` all yield `0.9561`), showing diminishing returns beyond 50–100 trees while compute cost keeps growing.
- [ ] **C.** `n_estimators=5` overfits because `0.9386` is lower than `0.9474`.
- [ ] **D.** The loop modifies `f` incrementally across iterations so `n_estimators=200` actually contains `1+5+10+50+100+200 = 366` trees.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `50`, `100`, and `200` all output the exact same `0.9561`.
- **Option B (Correct):** Beyond `n_estimators=50`, adding more trees does not improve test accuracy on this dataset (`109/114 = 0.9561`), illustrating plateauing returns.
- **Option C (Incorrect):** Having fewer trees (`n=5`) suffers higher ensemble variance, not overfitting from excessive depth/trees.
- **Option D (Incorrect):** Each iteration instantiates a brand new `RandomForestClassifier(n_estimators=n, ...)` from scratch (`warm_start` is `False` by default).

</details>

---

### 78. Question

In Cell 10 and Cell 11 of `RandomForest.ipynb`, the loops test `max_depth` and `max_features`:

```python
# Cell 10
for n in [3, 4, 5, 6, 7]:
    f = RandomForestClassifier(n_estimators=50, max_depth=n, random_state=42)
    f.fit(X_train, y_train)
    print(f"max_depth={n}: Test accuracy = {f.score(X_test, y_test):.4f}")
# Outputs: 3->0.9474, 4->0.9561, 5->0.9561, 6->0.9561, 7->0.9561

# Cell 11
for n in [3, 4, 5, 6, 7]:
    f = RandomForestClassifier(n_estimators=50, max_depth=4, max_features=n, random_state=42)
    f.fit(X_train, y_train)
    print(f"max_features={n}: Test accuracy = {f.score(X_test, y_test):.4f}")
# Outputs: 3->0.9561, 4->0.9561, 5->0.9561, 6->0.9474, 7->0.9561
```

Which statements about `max_features` and these notebook outputs are accurate? Select every correct statement.

- [ ] **A.** In `RandomForestClassifier`, the default `max_features="sqrt"` on `30` features evaluates `floor(sqrt(30)) = 5` random candidate features at each split.
- [ ] **B.** In Cell 11, `max_features=6` drops test accuracy by 1 test observation (`108/114 = 0.9474` vs. `109/114 = 0.9561`), illustrating small sensitivity on a 114-row test split.
- [ ] **C.** In Cell 10, `max_depth=4` achieves the same test accuracy (`0.9561`) as `max_depth=5, 6, 7` using shallower trees.
- [ ] **D.** Setting `max_features=3` restricts the entire dataset `X_train` to only 3 columns globally before training begins.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `sqrt(30) ≈ 5.477`, so `int(sqrt(30)) = 5` features are sampled independently at each split node by default.
- **Option B (Correct):** `108 / 114 = 0.947368... ≈ 0.9474` vs. `109 / 114 = 0.95614... ≈ 0.9561`, a difference of 1 single test sample!
- **Option C (Correct):** `max_depth=4` reaches peak test accuracy (`0.9561`) without needing deeper trees (`5, 6, 7`).
- **Option D (Incorrect):** `max_features=3` samples 3 random candidate features independently *at every individual split*, so all 30 features can still appear across different splits and trees.

</details>

---

### 79. Question

In `RandomForest.ipynb` Cell 12:

```python
single_tree = DecisionTreeClassifier(max_depth=4, random_state=42)
single_tree.fit(X_train, y_train)

best_forest = RandomForestClassifier(n_estimators=100, max_depth=4, random_state=42)
best_forest.fit(X_train, y_train)

print("Single Tree - Test:", single_tree.score(X_test, y_test))
print("Random Forest - Test:", best_forest.score(X_test, y_test))
```

```rust
Single Tree - Test: 0.9385964912280702
Random Forest - Test: 0.956140350877193
```

On the `114`-sample test set, how many MORE test samples did `best_forest` classify correctly compared to `single_tree`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `2`

#### Explanations:
- `single_tree`: `0.9385964912280702 × 114 = 107` correct predictions (7 errors).
- `best_forest`: `0.956140350877193 × 114 = 109` correct predictions (5 errors).
- Difference: `109 - 107 = 2` more test samples classified correctly (`2 / 114 = 0.01754386`).

</details>

---

### 80. Question

In `Copy_of_RandomForest.ipynb` Cells 13–14:

```python
best_forest.feature_importances_
```
```python
import pandas as pd
importances = pd.Series(best_forest.feature_importances_, index=data.feature_names)
importances.sort_values().plot(kind="barh")
```

Why does Cell 14 wrap `best_forest.feature_importances_` in `pd.Series(..., index=data.feature_names)` and call `.sort_values().plot(kind="barh")`?

- [ ] **A.** Because `best_forest.feature_importances_` returns an unlabeled NumPy array of `30` floats in column order, making it hard to read which feature is which without attaching `data.feature_names` and sorting.
- [ ] **B.** Because `pd.Series` recalculates Gini impurity from scratch using `X_test`.
- [ ] **C.** Because `.sort_values()` automatically drops the 10 least important features from `best_forest`.
- [ ] **D.** Because `kind="barh"` triggers 5-fold cross-validation inside `matplotlib`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Directly explained in `Notes.md`: printing 30 raw float scores in a flat array is hard to interpret, so labeling with `data.feature_names`, sorting ascending (`.sort_values()`), and plotting horizontally (`kind="barh"`) puts the most important features (`worst area`, `worst concave points`, `worst radius`, `mean concave points`) clearly at the top of the bar chart.
- **Option B (Incorrect):** `pd.Series` simply indexes the existing importance array with column names.
- **Option C (Incorrect):** `.sort_values()` reorders the Series for plotting without mutating `best_forest`.
- **Option D (Incorrect):** `kind="barh"` is purely a horizontal bar plot option.

</details>

---

### 81. Question

In `Copy_of_RandomForest.ipynb` Cell 13, `best_forest.feature_importances_` outputs 30 numbers starting with `[0.07096471, 0.01125813, ...]` and containing `0.14369311` (`worst area`), `0.12896617` (`worst concave points`), `0.10441628` (`worst radius`), and `0.00116775` (`smoothness error`). What MUST the sum of all 30 entries in `best_forest.feature_importances_` equal?

- [ ] **A.** `100.0` (the number of trees `n_estimators`)
- [ ] **B.** `1.0` (normalized weighted Mean Decrease in Gini across all 30 features)
- [ ] **C.** `30.0` (the number of features)
- [ ] **D.** `0.9561` (the test accuracy of `best_forest`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Importances are normalized across features, not summed to `n_estimators`.
- **Option B (Correct):** As noted in `Notes.md` ("normalized (indexed) so all variables can be compared on the same scale"), Scikit-Learn normalizes `feature_importances_` so their sum across all 30 features is exactly `1.0`.
- **Option C (Incorrect):** `30` is the length of the array, not its sum.
- **Option D (Incorrect):** Feature importances come from training splits and always sum to `1.0`, independent of test accuracy.

</details>

---

### 82. Question

Examine Cells 15–24 of `Copy_of_RandomForest.ipynb`:

```python
import joblib
joblib.dump(best_forest, "model_forest.pkl")
loaded_model = joblib.load("model_forest.pkl")
sample = X_test[0].reshape(1, -1)
y_pred = loaded_model.predict(sample)
```

Which statements accurately describe what this code executes and produces? Select every correct statement.

- [ ] **A.** `"model_forest.pkl"` is saved to the current working directory because no directory path prefix was specified.
- [ ] **B.** `sample` has shape `(1, 30)`, matching 1 patient observation and 30 breast cancer features.
- [ ] **C.** `y_pred` evaluates to `array([0])`, predicting class `0` (malignant).
- [ ] **D.** Calling `loaded_model.predict(X_test[0])` without `.reshape(1, -1)` works identically and returns `0` as a Python integer.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `Notes.md` explicitly notes that by default `joblib.dump` saves to the current working directory unless a full path is supplied.
- **Option B (Correct):** `X_test[0]` has 30 values, so `.reshape(1, -1)` yields shape `(1, 30)`.
- **Option C (Correct):** Cell 24 output is `array([0])`, and `Notes.md` states `0` corresponds to a malignant diagnosis.
- **Option D (Incorrect):** Passing a 1D array `X_test[0]` of shape `(30,)` raises `ValueError: Expected 2D array, got 1D array instead`.

</details>

---

### 83. Question

Why do Cells 25–26 at the very end of `Copy_of_RandomForest.ipynb` contain the comments:

```python
# SIngle model is not good.
# single test data ? we cannot trust on single data split (test data)
```

How do these two comments connect `Copy_of_RandomForest.ipynb` directly to `Cross_validation.ipynb`?

- [ ] **A.** They mark the exact transition in the lecture where the instructor moves from trusting a single `train_test_split` (`RandomForest.ipynb`) to evaluating across multiple splits via cross-validation (`Cross_validation.ipynb`).
- [ ] **B.** They warn that `RandomForestClassifier` should only ever contain `n_estimators=1` tree.
- [ ] **C.** They indicate `joblib.load()` failed to deserialize `model_forest.pkl`.
- [ ] **D.** They explain why `StandardScaler` must be fit on `X_test` before training.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Notice how `RandomForest.ipynb` tested hyperparameters repeatedly on a single `X_test` split, and `Notes.md` ("Why a single test set is not enough") + `Cross_validation.ipynb` pick up right from that realization: one test split cannot be trusted alone.
- **Option B (Incorrect):** "Single model / single test data" refers to single train-test split evaluation, not reducing trees to 1.
- **Option C (Incorrect):** Cell 24 succeeded (`array([0])`).
- **Option D (Incorrect):** Fitting `StandardScaler` on `X_test` is data leakage, the exact opposite of proper validation.

</details>

---

### 84. Question

In `Cross_validation.ipynb` Cell 0, why did the notebook display a `FileNotFoundError: [Errno 2] No such file or directory: 'patient_readmission.csv'` when run in Colab without uploading the CSV, and what would happen once `'patient_readmission.csv'` is present in the working directory?

- [ ] **A.** `pd.read_csv("patient_readmission.csv")` fails unless the CSV exists in the notebook's current working directory; once present, `df.shape` is `(40, 9)` and Cell 0 prints five test accuracy scores (one for each `random_state` in `[0, 1, 42, 7, 99]`).
- [ ] **B.** `patient_readmission.csv` is built into `sklearn.datasets` like `load_breast_cancer()` and failed only because `StandardScaler` wasn't imported.
- [ ] **C.** Once present, Cell 0 executes 5-fold cross-validation where `Xte` folds are guaranteed to be mutually disjoint across `[0, 1, 42, 7, 99]`.
- [ ] **D.** Once present, `len(yte)` in Cell 1 will be `8` because `test_size=0.25` divides `40` by `5`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `patient_readmission.csv` is an external CSV of 40 rows and 9 columns (`Notes.md`), and Cell 0 loops 5 times printing `test accuracy` rounded to 3 decimals for `rs` in `[0, 1, 42, 7, 99]`.
- **Option B (Incorrect):** `patient_readmission.csv` is a CSV file, not a built-in `sklearn.datasets` loader, and `StandardScaler` is imported on line 5.
- **Option C (Incorrect):** Repeated `train_test_split` with different `random_state` values draws independent random 25% test samples that generally overlap across iterations, unlike K-fold CV.
- **Option D (Incorrect):** `0.25 × 40 = 10`, not `8`.

</details>

---

### 85. Question

Suppose you debug a colleague's script modeled after `Cross_validation.ipynb`:

```python
from sklearn.model_selection import cross_val_score, StratifiedKFold
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

X_scaled = StandardScaler().fit_transform(X)
skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
scores = cross_val_score(LogisticRegression(max_iter=1000), X_scaled, y, cv=skf, scoring="accuracy")
```

What subtle bug exists in this code compared to Cell 3 of `Cross_validation.ipynb`?

- [ ] **A.** `StandardScaler().fit_transform(X)` runs on the entire `X` *before* `cross_val_score` splits into folds, leaking validation-fold mean and standard deviation into every training fold; putting `StandardScaler` inside a `Pipeline` fixes it.
- [ ] **B.** `LogisticRegression(max_iter=1000)` cannot accept scaled arrays from `StandardScaler`.
- [ ] **C.** `StratifiedKFold` requires `scoring="f1"` and fails with `scoring="accuracy"`.
- [ ] **D.** `cross_val_score` returns a Python dictionary instead of an array when `X_scaled` is a NumPy array.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** By transforming `X` outside `cross_val_score`, every validation fold contributes to the `mean_` and `scale_` used to train the model on the training folds—Pre-Read Problem 3! Cell 3 of `Cross_validation.ipynb` fixes this via `Pipeline([("scaler", StandardScaler()), ("model", LogisticRegression(max_iter=1000))])`.
- **Option B (Incorrect):** `LogisticRegression` expects scaled inputs; the bug is *where* scaling happens, not scaling itself.
- **Option C (Incorrect):** `scoring="accuracy"` works with `StratifiedKFold` (used in Cell 3).
- **Option D (Incorrect):** `cross_val_score` always returns a 1D NumPy array of floats.

</details>

---

### 86. Question

Consider another buggy script where a colleague uses `GridSearchCV`:

```python
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, stratify=y, random_state=42)
grid = GridSearchCV(pipe, param_grid={"model__C": [0.01, 0.1, 1, 10]}, cv=skf, scoring="f1")
grid.fit(X, y)
print("Final Test F1:", f1_score(y_test, grid.predict(X_test)))
```

Why is `Final Test F1` invalid and over-optimistic in this snippet?

- [ ] **A.** `grid.fit(X, y)` was passed the full dataset `(X, y)` instead of `(X_train, y_train)`, so `X_test` and `y_test` were used inside CV tuning AND in the final `refit=True` model before calling `grid.predict(X_test)`!
- [ ] **B.** The parameter name `"model__C"` is invalid syntax in Scikit-Learn `Pipeline` grids.
- [ ] **C.** `GridSearchCV` does not expose a `.predict()` method.
- [ ] **D.** `stratify=y` is incompatible with `f1_score`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Even though `X_test, y_test` was split out on line 1, line 3 accidentally passed `(X, y)` instead of `(X_train, y_train)` into `grid.fit()`! As warned in the Pre-Read ("Watch out"), feeding the full data (containing the test set) into `search.fit()` destroys holdout separation.
- **Option B (Incorrect):** `"model__C"` (double underscore `<step_name>__<param_name>`) is the exact correct syntax for `GridSearchCV` over a `Pipeline` whose step is named `"model"`.
- **Option C (Incorrect):** When `refit=True` (default), `GridSearchCV` delegates `.predict()` directly to `best_estimator_`.
- **Option D (Incorrect):** Stratified splitting pairs cleanly with `f1_score`.

</details>

---

### 87. Question

If `pipe = Pipeline([("scaler", StandardScaler()), ("model", LogisticRegression())])` is passed into `GridSearchCV`, how must the hyperparameter `C` of `LogisticRegression` be keyed inside `param_grid`?

- [ ] **A.** `{"C": [0.01, 0.1, 1, 10]}`
- [ ] **B.** `{"model__C": [0.01, 0.1, 1, 10]}`
- [ ] **C.** `{"LogisticRegression.C": [0.01, 0.1, 1, 10]}`
- [ ] **D.** `{"scaler__C": [0.01, 0.1, 1, 10]}`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Unprefixed `"C"` works only when `LogisticRegression` is passed directly (not inside a `Pipeline`); inside a `Pipeline`, `GridSearchCV` raises `ValueError: Invalid parameter 'C' for estimator Pipeline(...)`.
- **Option B (Correct):** Scikit-Learn uses `<step_name>__<parameter_name>` (double underscore), so step `"model"` + parameter `"C"` becomes `"model__C"`.
- **Option C (Incorrect):** Dot notation with class names is invalid in `param_grid`.
- **Option D (Incorrect):** `"scaler"` is `StandardScaler`, which has no `C` parameter.

</details>

---

### 88. Question

In `Notes.md`, the author writes: "A trained pipeline doesn't expose a separate, independently accessible 'model' object outside the pipeline." Suppose you DO want to inspect the `coef_` or `feature_importances_` of the fitted estimator inside a trained `Pipeline` named `pipe` (with steps `[('scaler', StandardScaler()), ('model', LogisticRegression())]`). How do you access that inner fitted step?

- [ ] **A.** `pipe.named_steps['model'].coef_` (or `pipe['model'].coef_`)
- [ ] **B.** `pipe.coef_` directly on the `Pipeline` object
- [ ] **C.** `StandardScaler.coef_`
- [ ] **D.** `joblib.load(pipe).coef_`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** While the pipeline acts as the single prediction object, individual fitted steps remain stored inside `pipe.named_steps['model']` (or `pipe['model']` / `pipe[-1]`).
- **Option B (Incorrect):** `Pipeline` does not expose `.coef_` directly at the top level (`AttributeError: 'Pipeline' object has no attribute 'coef_'`).
- **Option C (Incorrect):** `StandardScaler` has `mean_` and `scale_`, not `coef_`.
- **Option D (Incorrect):** `joblib.load` expects a filename/file-object, not a `Pipeline` instance, and returns the same `Pipeline`.

</details>

---

### 89. Question

When `pipe = Pipeline([("scaler", StandardScaler()), ("model", LogisticRegression())])` is fit on `X_train`, what happens if you accidentally pass `X_test` directly to `pipe['model'].predict(X_test)` instead of `pipe.predict(X_test)`?

- [ ] **A.** `pipe['model'].predict(X_test)` bypasses `StandardScaler`, feeding raw unscaled features to a model trained on scaled features and producing garbage predictions!
- [ ] **B.** `pipe['model'].predict(X_test)` automatically invokes `pipe['scaler'].transform(X_test)` beforehand.
- [ ] **C.** Both calls produce identical predictions on every dataset.
- [ ] **D.** `pipe['model']` raises `NotFittedError` because `pipe.fit()` only fits `'scaler'`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Calling `.predict()` on the inner `'model'` step directly skips `'scaler'`, causing a scale mismatch between training (zero-mean, unit-variance) and test (raw scales like salary `50,000`). Always call `pipe.predict(X_test)`.
- **Option B (Incorrect):** An inner step has no reference back to preceding pipeline steps.
- **Option C (Incorrect):** Predictions only match in the degenerate case where raw `X_train` already had mean `0` and std `1`.
- **Option D (Incorrect):** `pipe.fit()` fits every step including `'model'`.

</details>

---

### 90. Question

Trace the output of the following `StratifiedKFold` inspection loop on a `50`-row imbalanced dataset (`40` class-`0`, `10` class-`1`) with `n_splits=5`:

```python
skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
for i, (tr, val) in enumerate(skf.split(X, y)):
    print(i, len(tr), len(val), (y[val] == 1).sum())
```

What does every printed line contain?

- [ ] **A.** `i` from `0` to `4`, `len(tr) = 40`, `len(val) = 10`, and `(y[val] == 1).sum() = 2`
- [ ] **B.** `i` from `0` to `4`, `len(tr) = 10`, `len(val) = 40`, and `(y[val] == 1).sum() = 8`
- [ ] **C.** `i` from `1` to `5`, `len(tr) = 40`, `len(val) = 10`, and `(y[val] == 1).sum() = 10`
- [ ] **D.** `i` from `0` to `4`, `len(tr) = 45`, `len(val) = 5`, and `(y[val] == 1).sum() = 1`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `50 / 5 = 10` validation rows per fold (`len(val) = 10`), `50 - 10 = 40` training rows (`len(tr) = 40`), and `10` class-`1` samples divided evenly across `5` stratified folds gives `10 / 5 = 2` class-`1` samples (and `8` class-`0` samples) in every validation fold.
- **Option B (Incorrect):** `tr` and `val` counts are swapped.
- **Option C (Incorrect):** `enumerate` starts at `0`, and each fold gets `2` positives, not all `10`.
- **Option D (Incorrect):** Those numbers correspond to `n_splits=10`, not `n_splits=5`.

</details>

---

### 91. Question

What error or warning occurs if you run `KFold(n_splits=5, shuffle=False, random_state=42)` in Scikit-Learn?

- [ ] **A.** `ValueError`: setting a `random_state` has no effect since `shuffle` is `False`; `random_state` must be `None` when `shuffle=False`.
- [ ] **B.** It silently sets `shuffle=True` behind the scenes.
- [ ] **C.** It drops 20% of the data randomly without shuffling.
- [ ] **D.** It runs `StratifiedKFold` automatically instead of `KFold`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Scikit-Learn explicitly validates that `random_state` is only valid when `shuffle=True`, raising a `ValueError` if `shuffle=False` and `random_state` is non-None.
- **Option B (Incorrect):** Scikit-Learn refuses ambiguous configuration rather than silently overriding `shuffle=False`.
- **Option C (Incorrect):** It raises a `ValueError` at initialization before `.split()` is even called.
- **Option D (Incorrect):** `KFold` never silently becomes `StratifiedKFold`.

</details>

---

### 92. Question

In `Cross_validation.ipynb` Cell 4, what is the purpose of printing `y.iloc[test_idx].value_counts().to_dict()` for both `KFold` and `StratifiedKFold`?

- [ ] **A.** To visually compare the exact class distribution (`0`s vs. `1`s) inside each validation fold and demonstrate that `StratifiedKFold` keeps every fold balanced near the dataset's true class ratio while plain `KFold` can produce skewed folds.
- [ ] **B.** To compute the test accuracy of `LogisticRegression` on `patient_readmission.csv`.
- [ ] **C.** To verify that `train_idx` and `test_idx` contain the same patient IDs.
- [ ] **D.** To calculate Mean Decrease in Gini for the 5 patient features.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Cell 4 prints `Plain KFold - test class balance per fold:` followed by `StratifiedKFold - test class balance per fold:` so learners directly observe uneven vs. stratified counts per fold.
- **Option B (Incorrect):** Cell 4 never fits or scores any classifier; it inspects split indices only.
- **Option C (Incorrect):** `train_idx` and `test_idx` are strictly disjoint in every fold.
- **Option D (Incorrect):** Mean Decrease in Gini applies to tree ensembles, not `KFold`/`StratifiedKFold` index inspection.

</details>

---

### 93. Question

Suppose you try to use `sklearn.pipeline.Pipeline` (standard Scikit-Learn) with `SMOTE()` as a step: `Pipeline([('scaler', StandardScaler()), ('smote', SMOTE()), ('clf', LogisticRegression())])`. What happens when `.fit()` is called?

- [ ] **A.** Scikit-Learn's `Pipeline` raises a `TypeError` because `SMOTE` implements `fit_resample()` rather than `.transform()`, so `imblearn.pipeline.Pipeline` MUST be used whenever `SMOTE` is a pipeline step.
- [ ] **B.** Standard `sklearn.pipeline.Pipeline` automatically calls `fit_resample()` on both `X_train` and `X_test`.
- [ ] **C.** Standard `sklearn.pipeline.Pipeline` silently skips `SMOTE` without raising any error.
- [ ] **D.** `SMOTE` converts `StandardScaler` into `MinMaxScaler`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** That is precisely why Step 5 of the Pre-Read imports `from imblearn.pipeline import Pipeline` rather than `from sklearn.pipeline import Pipeline` when `SMOTE()` is included! Standard `sklearn.pipeline.Pipeline` requires intermediate steps to implement `transform`/`fit_transform`, raising `TypeError: All intermediate steps should be transformers and implement fit and transform...`.
- **Option B (Incorrect):** Only `imblearn.pipeline.Pipeline` knows how to handle samplers (`fit_resample` during `.fit()` and bypass during `.predict()`).
- **Option C (Incorrect):** It fails loudly with a `TypeError`.
- **Option D (Incorrect):** Samplers never change other pipeline step classes.

</details>

---

### 94. Question

Look at the following `GridSearchCV` code:

```python
search = GridSearchCV(
    RandomForestClassifier(random_state=42),
    param_grid={"n_estimators": [50, 100], "max_depth": [3, 4, 5]},
    cv=StratifiedKFold(n_splits=5, shuffle=True, random_state=42),
    scoring="accuracy",
    refit=True
)
search.fit(X_train, y_train)
```

Which attributes become available on `search` immediately after `search.fit(X_train, y_train)` completes? Select every correct statement.

- [ ] **A.** `search.best_params_` — dictionary of the hyperparameter combination with the highest mean CV accuracy.
- [ ] **B.** `search.best_score_` — mean cross-validated accuracy of the best hyperparameter combination across the 5 folds.
- [ ] **C.** `search.best_estimator_` — the `RandomForestClassifier` refit on all of `(X_train, y_train)` using `best_params_`.
- [ ] **D.** `search.test_accuracy_` — the accuracy on the untouched holdout `X_test, y_test`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `best_params_` stores the winning parameter dict (e.g., `{'max_depth': 4, 'n_estimators': 100}`).
- **Option B (Correct):** `best_score_` stores the highest mean CV validation score achieved during search.
- **Option C (Correct):** Because `refit=True`, `best_estimator_` is refit on the entire `(X_train, y_train)` passed to `search.fit()`.
- **Option D (Incorrect):** `GridSearchCV` never sees `X_test, y_test`, so it has no `test_accuracy_` attribute; you compute final test accuracy separately via `search.score(X_test, y_test)` (or `search.best_estimator_.score(X_test, y_test)`).

</details>

---

### 95. Question

In `GridSearchCV(..., refit=True)`, what is `search.best_score_` vs. `search.score(X_train, y_train)`?

- [ ] **A.** `search.best_score_` is the average out-of-fold validation score across the CV folds, whereas `search.score(X_train, y_train)` evaluates the refitted `best_estimator_` on the exact training data it was just fit on (yielding an optimistically higher training score).
- [ ] **B.** Both return the exact same number because `refit=True` averages training and validation scores.
- [ ] **C.** `search.best_score_` is evaluated on `X_test`, whereas `search.score(X_train, y_train)` is evaluated on `X_val`.
- [ ] **D.** `search.score(X_train, y_train)` raises an error unless `refit=False`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `best_score_` reflects CV validation generalization across unseen folds, whereas `search.score(X_train, y_train)` measures in-sample training fit on the refitted model.
- **Option B (Incorrect):** Validation CV scores and in-sample training scores differ whenever the model does not generalize identically to its training fit.
- **Option C (Incorrect):** `GridSearchCV` has no knowledge of `X_test`.
- **Option D (Incorrect):** In fact, `search.score(...)` *requires* `refit=True` (calling it when `refit=False` raises `NotFittedError` / `AttributeError`).

</details>

---

### 96. Question

Examine `RandomForest.ipynb` Cell 12 vs. Cell 5–6:

```python
best_forest = RandomForestClassifier(n_estimators=100, max_depth=4, random_state=42)
best_forest.fit(X_train, y_train)
```

How many total decision trees are built inside `best_forest`, and what is the maximum number of consecutive split levels from root to any leaf in each tree?

- [ ] **A.** `100` trees, each with maximum depth `4`.
- [ ] **B.** `4` trees, each with maximum depth `100`.
- [ ] **C.** `400` trees (`100 × 4`).
- [ ] **D.** `100` trees, each forced to have exactly `4` total leaf nodes.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `n_estimators=100` sets the number of decision trees in the ensemble (`len(best_forest.estimators_) == 100`), and `max_depth=4` caps each tree at 4 split levels below the root.
- **Option B (Incorrect):** `n_estimators` and `max_depth` meanings are swapped.
- **Option C (Incorrect):** Trees are not multiplied by `max_depth`.
- **Option D (Incorrect):** A binary tree of depth `4` can have up to `2⁴ = 16` leaves, not strictly `4` leaves (`max_leaf_nodes` controls leaf count, not `max_depth`).

</details>

---

### 97. Question

In `Copy_of_RandomForest.ipynb` Cell 8, `y_pred = forest.predict(X_test)` outputs an array starting with `array([0, 1, 0, 0, 0, 1, ...])` of length `114`. Why does Cell 24 (`loaded_model.predict(X_test[0].reshape(1, -1))`) output `array([0])`?

- [ ] **A.** Because `loaded_model` was deserialized from `best_forest` (`model_forest.pkl`) and evaluated on `X_test[0]` (the very first sample of `X_test`), matching the first element `0` of `y_pred`.
- [ ] **B.** Because `joblib.load()` resets all predictions to `0` by default.
- [ ] **C.** Because `reshape(1, -1)` zeros out all 30 feature values in `X_test[0]`.
- [ ] **D.** Because `0` means `100%` probability of benign class `1`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Pickling preserves the trained `best_forest` identically, so predicting on `X_test[0]` produces the exact same prediction (`0`, malignant) as index `0` of `best_forest.predict(X_test)`.
- **Option B (Incorrect):** `joblib.load()` restores the exact trained trees without altering predictions.
- **Option C (Incorrect):** `.reshape(1, -1)` preserves all 30 numerical entries (`1.955e+01`, `2.877e+01`, ..., `1.005e-01`) unchanged.
- **Option D (Incorrect):** `0` is the predicted class label (malignant), not a probability.

</details>

---

### 98. Question

Suppose you execute `len(best_forest.feature_importances_)` and `len(data.feature_names)` in `Copy_of_RandomForest.ipynb`. What integer do both expressions return? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `30`

#### Explanations:
- `load_breast_cancer()` has `30` features (`X.shape == (569, 30)`).
- `best_forest.feature_importances_` contains one Mean Decrease in Gini importance score per feature (`30`), matching `len(data.feature_names) == 30`.

</details>

---

### 99. Question

Which lines of code are needed to save a trained pipeline `pipe` to disk, reload it on another machine, and predict the probability of class `1` for a single 5-feature observation `x_new` (1D NumPy array of shape `(5,)`)?

```python
# Option A:
joblib.dump(pipe, "pipe.pkl")
loaded = joblib.load("pipe.pkl")
prob = loaded.predict_proba(x_new.reshape(1, -1))[0, 1]

# Option B:
joblib.load(pipe, "pipe.pkl")
loaded = joblib.dump("pipe.pkl")
prob = loaded.predict_proba(x_new)[0, 1]

# Option C:
joblib.dump(pipe, "pipe.pkl")
loaded = joblib.load("pipe.pkl")
prob = loaded.predict_proba(x_new.reshape(-1, 1))[0, 1]

# Option D:
joblib.dump(pipe.named_steps["model"], "pipe.pkl")
loaded = joblib.load("pipe.pkl")
prob = loaded.predict_proba(x_new.reshape(1, -1))[0, 1]
```

- [ ] **A.** Option A
- [ ] **B.** Option B
- [ ] **C.** Option C
- [ ] **D.** Option D

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `joblib.dump` saves the full `Pipeline`, `joblib.load` loads it, `x_new.reshape(1, -1)` creates `(1, 5)`, and `.predict_proba(...)[0, 1]` returns the probability of class `1` for row `0`.
- **Option B (Incorrect):** `dump` and `load` are reversed, and `x_new` is not reshaped to 2D.
- **Option C (Incorrect):** `reshape(-1, 1)` gives shape `(5, 1)` (5 samples of 1 feature) instead of `(1, 5)`.
- **Option D (Incorrect):** Dumping only `pipe.named_steps["model"]` omits `StandardScaler`, causing unscaled `x_new` to be fed directly into `LogisticRegression`.

</details>

---

### 100. Question

In `Cross_validation.ipynb` Cell 3, `scores = cross_val_score(pipe, X, y, cv=skf, scoring="accuracy")` is computed on `patient_readmission.csv` (`40` rows). Which of the following statements about `scores.mean()` and `scores.std()` are true? Select every correct statement.

- [ ] **A.** `scores` contains 5 values, each equal to `k / 8` for some integer `k` from `0` to `8` (such as `0.625 = 5/8`, `0.75 = 6/8`, `0.875 = 7/8`).
- [ ] **B.** `scores.mean()` is the arithmetic mean of the 5 fold accuracies.
- [ ] **C.** `scores.std()` measures the spread (variability) of accuracy across the 5 folds; smaller values indicate more consistent generalization across splits.
- [ ] **D.** `scores.mean()` is guaranteed to equal the training accuracy `pipe.fit(X, y).score(X, y)`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Each of the 5 stratified folds on 40 rows has exactly `8` validation observations, so every fold accuracy is a multiple of `1/8 = 0.125` (e.g., `5/8 = 0.625`, `7/8 = 0.875` as noted in `Notes.md`).
- **Option B (Correct):** `scores.mean()` averages the 5 fold scores.
- **Option C (Correct):** `scores.std()` quantifies fold-to-fold dispersion; low std signals stable generalization.
- **Option D (Incorrect):** Out-of-fold CV accuracy evaluates unseen validation folds and generally differs from (and is typically lower than) in-sample training accuracy.

</details>

---

### 101. Question

Ananya's loan dataset has `1,000` applicants with an `8%` default rate (`80` defaulters, `920` non-defaulters). Using `StratifiedKFold(n_splits=5, shuffle=True, random_state=42)` directly on these `1,000` rows, what are the exact composition counts inside each single round of cross-validation?

- [ ] **A.** Validation fold: `200` rows (`16` defaulters, `184` non-defaulters); Training fold: `800` rows (`64` defaulters, `736` non-defaulters).
- [ ] **B.** Validation fold: `200` rows (`80` defaulters, `120` non-defaulters); Training fold: `800` rows (`0` defaulters, `800` non-defaulters).
- [ ] **C.** Validation fold: `250` rows (`20` defaulters, `230` non-defaulters); Training fold: `750` rows (`60` defaulters, `690` non-defaulters).
- [ ] **D.** Validation fold: `200` rows (`8` defaulters, `192` non-defaulters); Training fold: `800` rows (`72` defaulters, `728` non-defaulters).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `1,000 / 5 = 200` rows per validation fold (`8%` of `200 = 16` defaulters, `92%` of `200 = 184` non-defaulters). The remaining `4` folds form the `800`-row training split (`64` defaulters, `736` non-defaulters).
- **Option B (Incorrect):** Putting all `80` defaulters in one fold violates stratification completely.
- **Option C (Incorrect):** `250 / 750` corresponds to `4`-fold CV (`n_splits=4`), not `5`-fold CV.
- **Option D (Incorrect):** `8` out of `200` is `4%`, half the true `8%` default rate.

</details>

---

### 102. Question

A dataset of `2,000` observations is first split using `train_test_split(..., test_size=0.15, stratify=y, random_state=42)` into `train_val` and `test`. Next, `StratifiedKFold(n_splits=5, shuffle=True, random_state=42)` is run on `train_val`. How many observations are in each individual training fold inside CV? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `1360`

#### Explanations:
- Step 1: Holdout test set size = `0.15 × 2,000 = 300` rows, leaving `train_val = 2,000 - 300 = 1,700` rows.
- Step 2: `5`-fold CV divides `1,700` into `5` validation folds of `1,700 / 5 = 340` rows each.
- Step 3: Each individual CV training fold uses `4` of the `5` folds: `1,700 - 340 = 1,360` observations.

</details>

---

### 103. Question

A data scientist configures `GridSearchCV` on `X_train, y_train` with `param_grid = {'n_estimators': [50, 100], 'max_depth': [4, 6, 8], 'max_features': [3, 5]}`, `cv=5`, and `refit=True`. Which counts accurately describe the workload of `search.fit(X_train, y_train)`? Select every correct statement.

- [ ] **A.** There are `12` unique hyperparameter combinations in `param_grid`.
- [ ] **B.** Cross-validation evaluates `60` individual fold fits across the grid.
- [ ] **C.** Including the final `refit=True` model on all of `(X_train, y_train)`, `61` total estimator fits occur.
- [ ] **D.** `GridSearchCV` fits `12 + 5 + 1 = 18` total models.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `2 × 3 × 2 = 12` combinations.
- **Option B (Correct):** `12 combinations × 5 folds = 60` CV fits.
- **Option C (Correct):** `60` CV fits `+ 1` final refit of `best_estimator_` on full `X_train, y_train` = `61` fits.
- **Option D (Incorrect):** Combinations and folds are multiplied (`12 × 5`), not added.

</details>

---

### 104. Question

In `Cross_validation.ipynb` Cell 3, suppose `scores = cross_val_score(pipe, X, y, cv=skf, scoring="accuracy")` returns `array([0.80, 0.84, 0.78, 0.82, 0.86])`. What do `scores.mean()` and `scores.std()` print?

- [ ] **A.** Mean: `0.82`, Std deviation: `0.0283` (rounded to 4 decimal places, using NumPy's default `ddof=0`)
- [ ] **B.** Mean: `0.82`, Std deviation: `0.0316` (using `ddof=0`)
- [ ] **C.** Mean: `0.80`, Std deviation: `0.0400`
- [ ] **D.** Mean: `0.82`, Std deviation: `0.0008`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `mean = (0.80 + 0.84 + 0.78 + 0.82 + 0.86) / 5 = 4.10 / 5 = 0.82`. Deviations from `0.82` are `[-0.02, +0.02, -0.04, 0.00, +0.04]`. Sum of squared deviations = `0.0004 + 0.0004 + 0.0016 + 0 + 0.0016 = 0.0040`. Variance (`ddof=0`) = `0.0040 / 5 = 0.0008`. Standard deviation = `√0.0008 ≈ 0.02828 ≈ 0.0283`.
- **Option B (Incorrect):** `0.0316` (`√(0.0040 / 4)`) uses `ddof=1`, whereas NumPy's `scores.std()` defaults to `ddof=0`.
- **Option C (Incorrect):** Neither mean nor std matches the calculation.
- **Option D (Incorrect):** `0.0008` is the variance (`σ²`), not the standard deviation (`σ`).

</details>

---

### 105. Question

A salary column in `X_train` has mean `μ = 40,000` and standard deviation `σ = 10,000`. Using `StandardScaler` fit on `X_train`, what is the standard-scaled value of a test applicant's salary of `65,000`?

- [ ] **A.** `1.625`
- [ ] **B.** `2.5`
- [ ] **C.** `0.625`
- [ ] **D.** `-2.5`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `65,000 / 40,000 = 1.625` omits subtracting `μ` and dividing by `σ`.
- **Option B (Correct):** Applying `(x_i - μ) / σ = (65,000 - 40,000) / 10,000 = 25,000 / 10,000 = 2.5`.
- **Option C (Incorrect):** `0.625` divides by `40,000` instead of `10,000`.
- **Option D (Incorrect):** Since `65,000 > μ`, the z-score is positive (`+2.5`), not negative.

</details>

---

### 106. Question

A `MinMaxScaler` is fit on a training feature whose values are `[10, 20, 30, 40, 50]`. When `.transform()` is later applied to a held-out test observation with value `60`, what scaled value is produced?

- [ ] **A.** `1.00`
- [ ] **B.** `1.25`
- [ ] **C.** `0.833`
- [ ] **D.** `1.20`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `1.00` corresponds to the training maximum (`50`), not `60`. Refitting on the test point to force `60 -> 1.00` would be data leakage!
- **Option B (Correct):** Using training parameters `min = 10` and `max - min = 40`, `(60 - 10) / 40 = 50 / 40 = 1.25`.
- **Option C (Incorrect):** `0.833` (`50/60`) inverts the fraction using test value as denominator.
- **Option D (Incorrect):** `60 / 50 = 1.20` fails to subtract `min = 10`.

</details>

---

### 107. Question

A Mumbai e-commerce ML team defines a hyperparameter space with `4` learning rates, `5` depths, `3` subsample ratios, and `3` regularization strengths. Compare exhaustive `GridSearchCV` vs. `RandomizedSearchCV(n_iter=25)` when both run `5`-fold CV with `refit=True`. Which statements are true? Select every correct statement.

- [ ] **A.** `GridSearchCV` evaluates `180` unique candidate combinations and runs `901` total model fits.
- [ ] **B.** `RandomizedSearchCV(n_iter=25)` evaluates `25` sampled combinations and runs `126` total model fits.
- [ ] **C.** `RandomizedSearchCV` reduces total model fits by `775` fits (~86% reduction) compared to exhaustive `GridSearchCV`.
- [ ] **D.** `RandomizedSearchCV(n_iter=25)` skips cross-validation on 20 of the 25 candidates and only runs 5-fold CV on the top 5.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `4 × 5 × 3 × 3 = 180` combinations; `180 × 5 + 1 = 901` total fits.
- **Option B (Correct):** `25 × 5 + 1 = 126` total fits.
- **Option C (Correct):** `901 - 126 = 775` fewer fits (`775 / 901 ≈ 86.0%` reduction).
- **Option D (Incorrect):** `RandomizedSearchCV` runs the full 5-fold CV on all `25` sampled candidates.

</details>

---

### 108. Question

In `RandomForest.ipynb`, `load_breast_cancer()` has `569` samples (`212` malignant class `0`, `357` benign class `1`), split with `train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)`. Which counts are true for the resulting splits? Select every correct statement.

- [ ] **A.** `X_train` has shape `(455, 30)` and `X_test` has shape `(114, 30)`.
- [ ] **B.** `y_train` contains `170` malignant (`0`) and `285` benign (`1`) samples.
- [ ] **C.** `y_test` contains `42` malignant (`0`) and `72` benign (`1`) samples.
- [ ] **D.** Both `y_train` and `y_test` preserve approximately `37.3%` class `0` and `62.7%` class `1`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** `114` test rows (`~20%` of `569`) and `455` training rows (`~80%` of `569`), each with `30` features.
- **Option B (Correct):** `170 + 285 = 455`, with `170 / 455 ≈ 37.36%`.
- **Option C (Correct):** `42 + 72 = 114`, with `42 / 114 ≈ 36.84%` (`170 + 42 = 212` malignant; `285 + 72 = 357` benign).
- **Option D (Correct):** Stratification keeps both splits closely matched to the full-dataset ratio `212 / 569 = 37.26%`.

</details>

---

### 109. Question

Suppose a `40`-row dataset is evaluated via `StratifiedKFold`. Compare the accuracy swing caused by `1` misclassified observation inside a single validation fold when `n_splits=5` vs. `n_splits=8` vs. `n_splits=10`. Which statements are true? Select every correct statement.

- [ ] **A.** With `n_splits=5` (`8` rows per fold), `1` error shifts that fold's accuracy by `12.5%`.
- [ ] **B.** With `n_splits=8` (`5` rows per fold), `1` error shifts that fold's accuracy by `20.0%`.
- [ ] **C.** With `n_splits=10` (`4` rows per fold), `1` error shifts that fold's accuracy by `25.0%`.
- [ ] **D.** Increasing `n_splits` on a tiny `40`-row dataset makes each individual fold smaller and therefore increases per-fold accuracy granularity/noise.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** `1 / 8 = 0.125 = 12.5%` (directly cited in `Notes.md`).
- **Option B (Correct):** `40 / 8 = 5` rows per fold, so `1 / 5 = 0.20 = 20.0%`.
- **Option C (Correct):** `40 / 10 = 4` rows per fold, so `1 / 4 = 0.25 = 25.0%`.
- **Option D (Correct):** Smaller folds (`4` or `5` samples) mean single misclassifications produce huge percentage jumps in per-fold scores.

</details>

---

### 110. Question

A fraud dataset has `1,000` transactions (`100` fraud class `1`, `900` legitimate class `0`). First, a `20%` stratified test set (`200` rows) is held out untouched. On the remaining `800` development rows, you run `4`-fold `StratifiedKFold` CV using `imblearn.pipeline.Pipeline([('scaler', StandardScaler()), ('smote', SMOTE(sampling_strategy=1.0, random_state=42)), ('clf', LogisticRegression())])`. Inside each single CV fold, how many TOTAL rows (real + synthetic) does `LogisticRegression.fit(...)` receive after `SMOTE` resamples the training fold? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `1080`

#### Explanations:
- Step 1: Development set (`80%` of `1,000`) = `800` rows (`80` fraud, `720` non-fraud).
- Step 2: `4`-fold `StratifiedKFold` assigns `800 / 4 = 200` rows (`20` fraud, `180` non-fraud) to each validation fold and `600` rows (`60` fraud, `540` non-fraud) to each training fold.
- Step 3: Inside the pipeline, `SMOTE(sampling_strategy=1.0)` oversamples the minority class (`60` fraud) up to match the majority class (`540`) inside that training fold only (`540` fraud + `540` non-fraud = `1,080` rows), while the validation fold remains untouched at `200` rows (`20` fraud, `180` non-fraud).

</details>

---

### 111. Question

Using the same `500`-row imbalanced dataset (`50` positives `1`, `450` negatives `0`), compare two `5`-fold CV setups with `SMOTE(sampling_strategy=1.0)`: (Setup 1) leaky `SMOTE` applied to all `500` rows BEFORE `5`-fold CV, vs. (Setup 2) clean `SMOTE` placed INSIDE `imblearn.pipeline.Pipeline` during `5`-fold CV. What are the exact validation-fold compositions in Setup 1 vs. Setup 2?

- [ ] **A.** Setup 1 evaluates each validation fold on `180` rows (`90` positive, `90` negative — `50%` positive due to leaked synthetic samples); Setup 2 evaluates each validation fold on `100` real rows (`10` positive, `90` negative — true `10%` prevalence).
- [ ] **B.** Setup 1 evaluates on `100` rows (`10` positive, `90` negative); Setup 2 evaluates on `180` rows (`90` positive, `90` negative).
- [ ] **C.** Both setups evaluate each validation fold on `100` real rows (`10` positive, `90` negative).
- [ ] **D.** Both setups evaluate each validation fold on `180` rows (`90` positive, `90` negative).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In Setup 1, `SMOTE` on all `500` rows generates `400` synthetic positives to balance `450` negatives (`900` total rows), so `5`-fold CV splits `900 / 5 = 180` rows per validation fold (`90` positive, `90` negative), contaminating validation with synthetic examples! Setup 2 resamples only training folds, keeping every validation fold at `500 / 5 = 100` real rows (`10` positive, `90` negative).
- **Option B (Incorrect):** The setups are reversed.
- **Option C (Incorrect):** Pre-CV `SMOTE` alters the dataset before splitting, so validation folds cannot remain `100` real rows.
- **Option D (Incorrect):** `imblearn.pipeline.Pipeline` never oversamples validation folds.

</details>

---

### 112. Question

Four candidate models for predicting 30-day hospital readmission are evaluated using `StratifiedKFold(n_splits=5)` on `train_val`, then checked once on the untouched `test` set:

| Model | Train Acc | 5-Fold CV Mean | 5-Fold CV Std | Holdout Test Acc |
| --- | --- | --- | --- | --- |
| Model 1 | `0.71` | `0.70` | `0.015` | `0.69` |
| Model 2 | `0.89` | `0.87` | `0.018` | `0.86` |
| Model 3 | `1.00` | `0.81` | `0.085` | `0.78` |
| Model 4 | `0.98` | `0.97` | `0.012` | `0.66` |

Which diagnostic conclusions are supported by this table? Select every correct statement.

- [ ] **A.** Model 2 shows the strongest trustworthy generalization (`0.87` CV mean, tight `0.018` std, minimal `0.02` train-CV gap, and `0.86` matching holdout test).
- [ ] **B.** Model 3 shows classic overfitting (`1.00` train vs. `0.81` CV mean, large `0.19` train-CV gap, and high `0.085` fold-to-fold variance).
- [ ] **C.** Model 4 exhibits a severe `0.31` collapse from CV (`0.97`) to fresh holdout test (`0.66`), strongly signaling leakage inside the CV data (such as pre-CV scaling/`SMOTE` or duplicate/group leakage across CV folds).
- [ ] **D.** Model 1 is clearly overfitting because its train accuracy (`0.71`) is higher than its test accuracy (`0.69`).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Model 2 achieves the highest unbiased test accuracy (`0.86`) with consistent CV scores (`0.87 ± 0.018`) and minimal gap from train (`0.89`).
- **Option B (Correct):** Memorizing training data (`1.00`) while dropping `0.19` on CV with `0.085` std is textbook overfitting.
- **Option C (Correct):** Directly mirrors Pre-Read Practice Exercise 4 (`0.94` CV vs. `0.71` holdout): near-perfect CV (`0.97 ± 0.012`) collapsing on fresh test (`0.66`) points to leakage within CV rather than mere variance.
- **Option D (Incorrect):** A `0.02` gap (`0.71` vs. `0.69`) is tiny; Model 1 has lower capacity/accuracy than Model 2 (underfitting relative to Model 2), not overfitting.

</details>

---

### 113. Question

You run `GridSearchCV` for `RandomForestClassifier` with `param_grid = {'n_estimators': [50, 100, 150], 'max_depth': [4, 8]}`, `cv=5`, and `refit=True`. If `search.best_params_` selects `{'max_depth': 4, 'n_estimators': 100}`, how many INDIVIDUAL decision trees are constructed across the entire `search.fit(X_train, y_train)` execution?

- [ ] **A.** `600` trees
- [ ] **B.** `3,000` trees
- [ ] **C.** `3,100` trees
- [ ] **D.** `1,600` trees

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `600` only sums `50 + 100 + 150 = 300` across `2` depths without multiplying by `5` CV folds or adding the refit.
- **Option B (Incorrect):** `3,000` (`(50 + 100 + 150) × 2 × 5`) omits the `+100` trees built during the final `refit=True` model!
- **Option C (Correct):** For each of the `2` `max_depth` values, the `5` CV folds train `(50 + 100 + 150) × 5 = 1,500` trees, giving `2 × 1,500 = 3,000` trees during CV, plus `100` trees for the final refitted `best_estimator_` (`n_estimators=100`) = `3,100` trees total.
- **Option D (Incorrect):** `1,600` only counts one `max_depth` value (`1,500 + 100`).

</details>

---

### 114. Question

In `Copy_of_RandomForest.ipynb` Cell 13, the top 4 features out of `30` in `best_forest.feature_importances_` have Mean Decrease in Gini scores: `worst area = 0.143693`, `worst concave points = 0.128966`, `worst radius = 0.104416`, and `mean concave points = 0.096931`. Roughly what percentage of the total feature importance across all 30 features do just these top 4 features account for?

- [ ] **A.** `23.7%`
- [ ] **B.** `47.4%`
- [ ] **C.** `13.3%`
- [ ] **D.** `94.8%`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `23.7%` is half of the actual sum.
- **Option B (Correct):** `0.143693 + 0.128966 + 0.104416 + 0.096931 = 0.474006`. Since all 30 normalized importances sum to `1.0`, these 4 features alone contribute `47.4%` of total importance.
- **Option C (Incorrect):** `4 / 30 = 13.3%` would only hold if all 30 features were equally important (`1/30` each).
- **Option D (Incorrect):** `94.8%` is double the actual sum.

</details>

---

### 115. Question

Following `Notes.md`'s variable selection shortcut, a dataset starts with `60` features (`X.shape == (1000, 60)`). You fit a `RandomForestClassifier`, keep only the top `20` features by `feature_importances_`, and then fit `LogisticRegression()` (with intercept `b0` plus one weight `b_j` per feature). How many total learned parameters (`weights + intercept`) does that `LogisticRegression` have compared to fitting on all `60` features?

- [ ] **A.** `21` parameters (down from `61` parameters)
- [ ] **B.** `20` parameters (down from `60` parameters)
- [ ] **C.** `40` parameters (down from `120` parameters)
- [ ] **D.** `20` trees (down from `60` trees)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Just as `y = b0 + b1*x1 + b2*x2` has `2 + 1 = 3` parameters in `Notes.md`, a binary `LogisticRegression` on `20` features has `20` slope coefficients (`b1..b20`) plus `1` intercept (`b0`) = `21` parameters, compared to `60 + 1 = 61` parameters before selection.
- **Option B (Incorrect):** `20` and `60` omit the intercept term `b0`.
- **Option C (Incorrect):** Binary logistic regression fits one coefficient vector of length `n_features`, not two.
- **Option D (Incorrect):** `LogisticRegression` has coefficients, not trees.

</details>

---

### 116. Question

In `Notes.md`'s patient readmission walkthrough (`40` patients, `5`-fold `StratifiedKFold`), suppose the 5 fold accuracies are `[0.75, 0.625, 0.75, 0.625, 0.875]`. What are the exact mean accuracy and population standard deviation (`ddof=0`)?

- [ ] **A.** Mean = `0.725`, Std = `0.0935`
- [ ] **B.** Mean = `0.750`, Std = `0.0935`
- [ ] **C.** Mean = `0.725`, Std = `0.1046`
- [ ] **D.** Mean = `0.700`, Std = `0.00875`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `mean = (0.75 + 0.625 + 0.75 + 0.625 + 0.875) / 5 = 3.625 / 5 = 0.725` (matching the `0.725` mean cited in `Notes.md`). Squared deviations from `0.725`: `(+0.025)² + (-0.10)² + (+0.025)² + (-0.10)² + (+0.15)² = 0.000625 + 0.01 + 0.000625 + 0.01 + 0.0225 = 0.04375`. Dividing by `5` (`ddof=0`) gives variance `0.00875`, and `√0.00875 ≈ 0.09354 ≈ 0.0935`.
- **Option B (Incorrect):** `0.750` is the median, not the mean.
- **Option C (Incorrect):** `0.1046` (`√(0.04375 / 4)`) uses `ddof=1` instead of NumPy's default `ddof=0`.
- **Option D (Incorrect):** `0.00875` is the variance, not standard deviation, and `0.700` is not the mean.

</details>

---

### 117. Question

In `Cross_validation.ipynb` Cell 3, `pipe = Pipeline([("scaler", StandardScaler()), ("model", LogisticRegression(max_iter=1000))])` is fit on `X` (`5` features) and `y` (binary). After calling `pipe.fit(X, y)`, which shapes/lengths are correct? Select every correct statement.

- [ ] **A.** `len(pipe.named_steps["scaler"].mean_) == 5`
- [ ] **B.** `len(pipe.named_steps["scaler"].scale_) == 5`
- [ ] **C.** `pipe.named_steps["model"].coef_.shape == (1, 5)`
- [ ] **D.** `pipe.named_steps["model"].intercept_.shape == (5,)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `StandardScaler` computes one mean per input feature (`5` features).
- **Option B (Correct):** `StandardScaler` computes one standard deviation (`scale_`) per input feature (`5` features).
- **Option C (Correct):** Binary `LogisticRegression` stores `coef_` with shape `(1, n_features) == (1, 5)`.
- **Option D (Incorrect):** Binary `LogisticRegression` has a single scalar intercept (`intercept_.shape == (1,)`), not `(5,)`.

</details>

---

### 118. Question

Quantify preprocessing leakage on a tiny numeric feature: `X_train` has values `[10, 20, 30, 40]` and `X_test` has `[90]`. Suppose you transform a validation/test value of `30`. What scaled value does `30` receive under (1) leakage-free `MinMaxScaler` fit on `X_train` only vs. (2) leaky `MinMaxScaler` fit on all data `[10, 20, 30, 40, 90]` before splitting?

- [ ] **A.** Leakage-free: `0.6667`; Leaky: `0.2500` (a `0.4167` distortion caused by `X_test`'s extreme value `90` leaking into the denominator!)
- [ ] **B.** Leakage-free: `0.2500`; Leaky: `0.6667`
- [ ] **C.** Both produce `0.5000`
- [ ] **D.** Leakage-free: `0.7500`; Leaky: `0.3333`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Fit on `X_train` `[10, 20, 30, 40]`, `min=10, max=40`, so `30 -> (30 - 10) / (40 - 10) = 20 / 30 = 0.6667`. Fit on all data `[10, 20, 30, 40, 90]`, `min=10, max=90`, so `30 -> (30 - 10) / (90 - 10) = 20 / 80 = 0.2500`. Even a single outlier in `X_test` shifts every training and validation feature coordinate when scaling happens before splitting!
- **Option B (Incorrect):** The two values are swapped.
- **Option C (Incorrect):** Changing `max` from `40` to `90` changes the scaled value directly.
- **Option D (Incorrect):** Incorrect numerator/denominator arithmetic.

</details>

---

### 119. Question

A clinical dataset has `2,400` patients (`10%` positive readmission = `240` positive, `90%` negative = `2,160` negative). You hold out `15%` as a stratified final test set, then run `StratifiedKFold(n_splits=4)` on the remaining `85%` development set. Which counts are exact? Select every correct statement.

- [ ] **A.** Holdout `test` set: `360` patients (`36` positive, `324` negative).
- [ ] **B.** Development (`train_val`) set: `2,040` patients (`204` positive, `1,836` negative).
- [ ] **C.** Each CV validation fold: `510` patients (`51` positive, `459` negative).
- [ ] **D.** Each CV training fold: `1,530` patients (`153` positive, `1,377` negative).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** `0.15 × 2,400 = 360`; `10%` of `360 = 36` positive, `324` negative.
- **Option B (Correct):** `2,400 - 360 = 2,040`; `240 - 36 = 204` positive, `2,160 - 324 = 1,836` negative.
- **Option C (Correct):** `2,040 / 4 = 510` per fold; `204 / 4 = 51` positive, `1,836 / 4 = 459` negative.
- **Option D (Correct):** `2,040 - 510 = 1,530`; `204 - 51 = 153` positive, `1,836 - 459 = 1,377` negative.

</details>

---

### 120. Question

Switching a `GridSearchCV` over `15` hyperparameter combinations from `cv=5` to `cv=10` (with `refit=True`) changes both fit count and training fraction per fold. Which statements are true? Select every correct statement.

- [ ] **A.** Total fits increase from `76` (`15 × 5 + 1`) to `151` (`15 × 10 + 1`), nearly doubling runtime.
- [ ] **B.** Each CV training fold uses `90%` of `train_val` under `cv=10`, up from `80%` under `cv=5`.
- [ ] **C.** Each CV validation fold shrinks from `20%` of `train_val` (`cv=5`) to `10%` (`cv=10`).
- [ ] **D.** Switching to `cv=10` guarantees `GridSearchCV` no longer needs a separate holdout test set.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `15 × 5 + 1 = 76` vs. `15 × 10 + 1 = 151` fits.
- **Option B (Correct):** `(K - 1) / K` is `4/5 = 80%` for 5-fold and `9/10 = 90%` for 10-fold.
- **Option C (Correct):** `1 / K` is `20%` for 5-fold and `10%` for 10-fold.
- **Option D (Incorrect):** Regardless of `K`, hyperparameter search still touches validation folds repeatedly, so an untouched holdout test set remains essential for final unbiased evaluation.

</details>

---

### 121. Question

In `RandomForest.ipynb`, on the `114`-sample breast cancer test set and `455`-sample training set, which exact fraction-to-accuracy equivalences hold? Select every correct statement.

- [ ] **A.** `best_forest` (`n_estimators=100, max_depth=4`) Train accuracy `0.9934065934065934` equals `452 / 455` (`3` training errors).
- [ ] **B.** `best_forest` Test accuracy `0.956140350877193` equals `109 / 114` (`5` test errors).
- [ ] **C.** `single_tree` (`max_depth=4`) Test accuracy `0.9385964912280702` equals `107 / 114` (`7` test errors).
- [ ] **D.** `n_estimators=5` Test accuracy `0.9386` equals `106 / 114`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `452 / 455 = 0.9934065934065934`.
- **Option B (Correct):** `109 / 114 = 0.956140350877193`.
- **Option C (Correct):** `107 / 114 = 0.9385964912280702`.
- **Option D (Incorrect):** `107 / 114 ≈ 0.9386` (`106 / 114 = 0.9298`).

</details>

---

### 122. Question

A hospital team must build an imbalanced (`4%` positive) mortality-risk classifier from `5,000` patient records with `50` clinical numeric features, tune a large hyperparameter space for `LogisticRegression` and `RandomForestClassifier`, explain the top risk drivers to physicians, and deploy to a separate server without the training CSV. Which choices belong in the end-to-end architecture? Select every correct statement.

- [ ] **A.** Split `20%` (`1,000` rows) upfront with `stratify=y` as an untouched final test set.
- [ ] **B.** Use `StratifiedKFold(n_splits=5, shuffle=True, random_state=42)` inside `RandomizedSearchCV` / `GridSearchCV` on the `4,000` training rows, keeping `StandardScaler` (and `SMOTE` if used) inside `imblearn.pipeline.Pipeline`.
- [ ] **C.** Inspect `feature_importances_` (Mean Decrease in Gini) on the fitted Random Forest to communicate top clinical predictors (and optionally train an interpretable Logistic Regression on the top 20 features).
- [ ] **D.** Save the winning pipeline with `joblib.dump(...)`, reload it on the deployment server with `joblib.load(...)`, and reshape single-patient inputs with `.reshape(1, -1)`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** Secures an unbiased stratified holdout test set.
- **Option B (Correct):** Ensures leakage-free scaling, resampling, and stratified hyperparameter tuning.
- **Option C (Correct):** Addresses the explainability-versus-accuracy trade-off and variable selection shortcut from `Notes.md`.
- **Option D (Correct):** Implements portable deployment serialization and 2D single-sample inference from `Notes.md` and `Copy_of_RandomForest.ipynb`.

</details>

---

### 123. Question

Compare the training sample size used per model fit in `Cross_validation.ipynb` Cell 0 (`train_test_split` with `test_size=0.25` on `40` patients) versus Cell 3 (`StratifiedKFold(n_splits=5)` on `40` patients). Which statement is numerically exact?

- [ ] **A.** Cell 0 trains each model on `30` patients (`75%`) and tests on `10` (`25%`), whereas Cell 3 trains each fold's model on `32` patients (`80%`) and validates on `8` (`20%`).
- [ ] **B.** Cell 0 trains on `10` patients (`25%`), whereas Cell 3 trains on `8` patients (`20%`).
- [ ] **C.** Both Cell 0 and Cell 3 train on `32` patients (`80%`).
- [ ] **D.** Cell 0 trains on `40` patients (`100%`), whereas Cell 3 trains on `32` patients (`80%`).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `test_size=0.25` leaves `0.75 × 40 = 30` rows for `Xtr` and `10` for `Xte` (`len(yte) == 10`), whereas `5`-fold CV uses `4/5 × 40 = 32` rows per training fold and `8` rows per validation fold.
- **Option B (Incorrect):** `10` and `8` are the test/validation sizes, not training sizes.
- **Option C (Incorrect):** `test_size=0.25` uses `75%` (`30`), not `80%` (`32`).
- **Option D (Incorrect):** Cell 0 splits `40` into `30/10`, not `40/0`.

</details>

---

### 124. Question

In `Notes.md`, a simple linear regression `y = b0 + b1*x1 + b2*x2` has `3` parameters while Llama 70B has `70 × 10⁹` parameters. Using `Notes.md`'s variable selection shortcut (top `20` features fed into `LogisticRegression` `y_logit = b0 + b1*x1 + ... + b20*x20`, which has `21` parameters), by roughly what factor is Llama 70B larger in parameter count than that `21`-parameter model?

- [ ] **A.** Roughly `3.33 × 10⁹` times more parameters (`~3.33 billion` times larger)
- [ ] **B.** Roughly `3.33 × 10⁶` times more parameters (`~3.33 million` times larger)
- [ ] **C.** Roughly `70` times more parameters
- [ ] **D.** Roughly `3,333` times more parameters

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `70 × 10⁹ / 21 ≈ 3.333 × 10⁹` (`~3.33 billion` times more parameters), underscoring the massive parameter-scale contrast highlighted in `Notes.md`.
- **Option B (Incorrect):** Off by a factor of `1,000` (`10⁶` vs. `10⁹`).
- **Option C (Incorrect):** Ignores the `10⁹` ("billion") multiplier.
- **Option D (Incorrect):** Off by a factor of `1,000,000`.

</details>

---

### 125. Question

Before deploying a fraud detection model for a Mumbai bank (Pre-Read Practice Exercise 5), which items belong in your five-point leakage and validation audit checklist? Select every correct statement.

- [ ] **A.** Confirm an untouched stratified holdout test set was separated before any scaling, resampling, or hyperparameter search, and evaluated only once at the very end.
- [ ] **B.** Confirm `StratifiedKFold` (not plain `KFold`) with `shuffle=True` and fixed `random_state` was used to preserve minority fraud class ratios across all CV folds.
- [ ] **C.** Confirm all preprocessing (`StandardScaler`, imputers, encoders) and resampling (`SMOTE`) live inside `imblearn.pipeline.Pipeline` so they fit strictly on each fold's training split.
- [ ] **D.** Confirm no post-outcome / future features exist in `X`, and report the mean AND standard deviation of an imbalance-appropriate CV metric (such as F1) alongside final holdout test performance.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** Prevents hyperparameter tuning leakage and guarantees an unbiased final estimate.
- **Option B (Correct):** Ensures every fold represents the rare fraud class faithfully and reproducibly.
- **Option C (Correct):** Prevents silent preprocessing and synthetic-oversampling leakage across folds.
- **Option D (Correct):** Eliminates temporal/target leakage and ensures transparent reporting of both mean performance and cross-fold stability before production deployment.

</details>

---
