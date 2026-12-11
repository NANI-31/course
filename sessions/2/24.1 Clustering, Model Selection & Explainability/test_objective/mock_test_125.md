### 1. Question

A machine learning engineer trains a `LogisticRegression` classifier once using a single `train_test_split` with `random_state=0`, and then repeats the exact same split-and-evaluate process with `random_state=1`, `random_state=42`, `random_state=7`, and `random_state=99` on a 40-row dataset (`test_size=0.25`).

Why does relying on a single `train_test_split` produce unreliable model evaluation compared to K-Fold cross-validation on small datasets?

- [ ] **A.** A single split leaves only 10 samples in the test set, so changing which rows land in the test set via `random_state` can swing accuracy dramatically.
- [ ] **B.** `train_test_split` automatically disables feature scaling in `Pipeline` objects, causing unscaled coefficients.
- [ ] **C.** A single `train_test_split` always puts all minority-class samples into the training set unless `cv=5` is passed.
- [ ] **D.** `LogisticRegression` ignores `max_iter=1000` unless wrapped inside `cross_val_score`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** On a 40-row dataset with `test_size=0.25`, the test set has only 10 observations (each sample equals 10% accuracy). Changing `random_state` changes which 10 rows are evaluated, causing high variance in the reported test accuracy.
- **Option B (Incorrect):** `Pipeline` applies `StandardScaler` identically whether trained on a single split or inside cross-validation; `train_test_split` does not disable scaling.
- **Option C (Incorrect):** `train_test_split` does not put all minority-class samples in training; with `stratify=y`, it preserves class proportions, and without it, it splits randomly. Moreover, `train_test_split` has no `cv` parameter.
- **Option D (Incorrect):** `max_iter=1000` is respected by `LogisticRegression` during `.fit()` regardless of whether you use a single split or `cross_val_score`.

</details>

---

### 2. Question

Consider how K-Fold Cross-Validation evaluates a supervised classification model before hyperparameter tuning begins.

Which statements accurately describe the purpose and mechanics of K-Fold and Stratified K-Fold cross-validation?

- [ ] **A.** They split the data into multiple training and validation fold combinations to test model consistency across subsets.
- [ ] **B.** Stratified K-Fold preserves the original target class proportions in every fold, whereas plain K-Fold splits without enforcing class balance.
- [ ] **C.** Increasing the number of folds from 5 to 10 guarantees zero overfitting on unseen production data.
- [ ] **D.** Cross-validation trains and evaluates a separate model on each fold, producing one validation score per fold.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** K-Fold and Stratified K-Fold create multiple train/validation splits so performance is measured across several subsets rather than one lucky or unlucky split.
- **Option B (Correct):** Stratified K-Fold maintains approximately the same class distribution in every fold as the full dataset, unlike plain K-Fold.
- **Option C (Incorrect):** More folds improve evaluation reliability, but cross-validation is an evaluation strategy—it does not guarantee zero overfitting in production (especially if features suffer from data leakage or poor generalization).
- **Option D (Correct):** With `k` folds, `k` models are fit and evaluated (one per fold), yielding `k` validation scores whose mean and standard deviation summarize performance and stability.

</details>

---

### 3. Question

During the review of model selection workflows, an instructor introduces **Grid Search** for hyperparameter tuning.

What is the core definition of Grid Search in machine learning?

- [ ] **A.** A randomized sampling method that tests a fixed budget of random points in continuous hyperparameter space.
- [ ] **B.** A systematic method that tests every combination of user-specified discrete hyperparameter values in a defined grid to find the best-performing configuration.
- [ ] **C.** An unsupervised clustering technique that partitions feature space into equal-width grid cells.
- [ ] **D.** A post-training pruning algorithm that removes correlated features from a fitted Random Forest.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Sampling random combinations from distributions describes Randomized Search, not Grid Search.
- **Option B (Correct):** Grid Search exhaustively evaluates every combination formed by the Cartesian product of the discrete hyperparameter values listed in the parameter grid.
- **Option C (Incorrect):** Grid Search is a hyperparameter optimization technique for supervised/unsupervised estimators, not a grid-based clustering algorithm.
- **Option D (Incorrect):** Grid Search tunes model hyperparameters before selecting a final estimator; it does not prune correlated features post-training.

</details>

---

### 4. Question

Look at the hyperparameter tuning strategy used in `GridSearchCV`.

Which problems does combining Grid Search with Cross-Validation (`GridSearchCV`) directly help solve?

- [ ] **A.** Selecting hyperparameters based on a single arbitrary validation split that might overfit to that split.
- [ ] **B.** Automatically eliminating post-event target leakage columns from a raw CSV file without domain knowledge.
- [ ] **C.** Assessing both average validation accuracy and score consistency (standard deviation) across multiple folds for every hyperparameter combination.
- [ ] **D.** Avoiding test-set leakage during hyperparameter tuning by evaluating candidate combinations strictly on CV folds within the training data.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C, D**

#### Explanations:
- **Option A (Correct):** Evaluating each candidate across `k` CV folds prevents tuning hyperparameters to one lucky train/validation split.
- **Option B (Incorrect):** `GridSearchCV` cannot detect or remove post-event leakage features (such as a discharge risk flag); preventing feature-level data leakage requires domain knowledge and manual feature inspection.
- **Option C (Correct):** Cross-validation produces `k` fold validation scores per candidate combination, allowing comparison of mean score and fold-to-fold standard deviation.
- **Option D (Correct):** When `grid_model.fit(X_train, y_train)` is run, hyperparameter selection uses only `X_train` and `y_train` via CV folds, keeping `X_test` untouched until final evaluation.

</details>

---

### 5. Question

In `GridSearchCV`, every hyperparameter combination is evaluated across multiple cross-validation folds to compute a mean score and a standard deviation.

What does a low standard deviation across validation fold scores primarily indicate?

- [ ] **A.** The model's performance is consistent and stable across different subsets of the training data.
- [ ] **B.** The model is guaranteed to achieve 100% accuracy on the holdout test set.
- [ ] **C.** Every hyperparameter in `param_grid` produced identical predictions.
- [ ] **D.** The training dataset contains severe data leakage.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Standard deviation measures the spread of validation scores across folds; a low standard deviation indicates stable, consistent generalization across splits.
- **Option B (Incorrect):** Low variance across folds means consistent scores, not necessarily 100% accuracy (for instance, a model scoring 0.72 ± 0.01 is consistent but not 100% accurate).
- **Option C (Incorrect):** Standard deviation here summarizes the `k` fold scores of a single candidate combination, not the similarity across different candidates.
- **Option D (Incorrect):** While leakage can inflate scores, low standard deviation by itself measures fold-to-fold consistency, not leakage.

</details>

---

### 6. Question

When comparing candidate hyperparameter configurations after running cross-validation, an analyst examines three criteria: mean training score, mean validation score, and standard deviation across folds.

Which criteria together characterize an ideal, well-tuned model selection choice?

- [ ] **A.** High mean validation score across folds.
- [ ] **B.** Low standard deviation across validation fold scores.
- [ ] **C.** Training and validation scores that are close to each other rather than showing a massive gap.
- [ ] **D.** Training accuracy of 1.00 paired with validation accuracy of 0.55.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** High mean accuracy (or target metric) ensures strong predictive quality.
- **Option B (Correct):** Low standard deviation confirms the model performs reliably across different data subsets.
- **Option C (Correct):** A small gap between training and validation performance indicates a good balance without severe overfitting or underfitting.
- **Option D (Incorrect):** Training accuracy of 1.00 with 0.55 validation accuracy is a classic symptom of severe overfitting.

</details>

---

### 7. Question

Suppose a Random Forest configuration produces training fold accuracies around 0.99 and validation fold accuracies around 0.62, while a shallower configuration produces training accuracies around 0.84 and validation accuracies around 0.81 with std dev 0.02.

Which diagnosis best matches the first (0.99 train / 0.62 validation) configuration?

- [ ] **A.** Underfitting due to insufficient tree depth
- [ ] **B.** Overfitting due to excessive model complexity on the training folds
- [ ] **C.** Ideal bias-variance balance
- [ ] **D.** Correct Stratified K-Fold balancing

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Underfitting exhibits low scores on both training and validation sets, not 0.99 on training.
- **Option B (Correct):** Near-perfect training performance (0.99) paired with poor validation performance (0.62) shows the model memorized training noise and fails to generalize—classic overfitting.
- **Option C (Incorrect):** The shallower configuration (0.84 train / 0.81 val, std 0.02) exhibits the better bias-variance balance.
- **Option D (Incorrect):** Train-vs-validation performance gap reflects model complexity/overfitting, not fold stratification.

</details>

---

### 8. Question

An engineer plans to tune a `DecisionTreeClassifier` alongside a `RandomForestClassifier` and `LogisticRegression`.

Why does `DecisionTreeClassifier` NOT accept an `n_estimators` hyperparameter in its `param_grid`?

- [ ] **A.** `DecisionTreeClassifier` uses `C` instead of `n_estimators` to set the number of trees.
- [ ] **B.** A Decision Tree builds only a single tree, whereas `n_estimators` controls the number of trees in an ensemble like Random Forest.
- [ ] **C.** `DecisionTreeClassifier` automatically determines the number of trees from `max_features`.
- [ ] **D.** `n_estimators` is only valid when `scoring="roc_auc"` in `GridSearchCV`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `C` is the inverse regularization strength hyperparameter for `LogisticRegression` (and SVMs), not a tree count parameter.
- **Option B (Correct):** As emphasized in the lecture, a Decision Tree is a single tree model (tuned via `max_depth`, `min_samples_split`, `min_samples_leaf`), so `n_estimators` does not apply to it.
- **Option C (Incorrect):** `DecisionTreeClassifier` never builds multiple trees; `max_features` only controls how many features are considered at each split.
- **Option D (Incorrect):** Valid hyperparameters depend on the estimator class, not on the `scoring` string passed to `GridSearchCV`.

</details>

---

### 9. Question

Match each classifier covered in the lecture to the hyperparameters typically tuned for it in `GridSearchCV`.

Which hyperparameter-to-model pairings are valid in scikit-learn?

- [ ] **A.** `RandomForestClassifier`: `n_estimators`, `max_depth`, `max_features`
- [ ] **B.** `DecisionTreeClassifier`: `max_depth`, `min_samples_split`, `min_samples_leaf`
- [ ] **C.** `LogisticRegression`: `C` (regularization parameter)
- [ ] **D.** `LogisticRegression`: `n_estimators`, `max_depth`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Random Forest builds an ensemble of trees, so `n_estimators`, `max_depth`, and `max_features` are all core tuning parameters.
- **Option B (Correct):** A single Decision Tree is tuned using structural constraints such as `max_depth`, `min_samples_split`, and `min_samples_leaf`.
- **Option C (Correct):** `LogisticRegression` uses `C` to control regularization strength and model complexity.
- **Option D (Incorrect):** `LogisticRegression` is a linear model, not a tree or ensemble, so it has neither `n_estimators` nor `max_depth`.

</details>

---

### 10. Question

In `LogisticRegression`, the hyperparameter `C` is tested across `[0.01, 0.1, 1, 10, 100]`.

How does changing `C` affect regularization and model complexity in scikit-learn's `LogisticRegression`?

- [ ] **A.** Larger values of `C` apply stronger regularization and force simpler coefficients toward zero.
- [ ] **B.** Smaller values of `C` apply stronger regularization, reducing model complexity and helping curb overfitting.
- [ ] **C.** `C` controls the number of cross-validation folds run inside `LogisticRegression.fit()`.
- [ ] **D.** `C` sets the maximum tree depth used when building linear decision boundaries.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** In scikit-learn, `C` is the inverse of regularization strength (`1 / λ`), so larger `C` means weaker regularization and higher complexity.
- **Option B (Correct):** Smaller `C` corresponds to stronger penalty on large weights, restricting complexity and helping reduce overfitting.
- **Option C (Incorrect):** `LogisticRegression` does not run internal CV (unlike `LogisticRegressionCV`); `C` is the inverse regularization strength.
- **Option D (Incorrect):** `LogisticRegression` does not construct decision trees.

</details>

---

### 11. Question

A data scientist builds a model to predict whether a hospital patient will be readmitted within 30 days (`readmitted_30d`). The dataset includes `discharge_note_risk_flag`, which records a doctor's risk assessment written at discharge.

Why does including `discharge_note_risk_flag` as an input feature represent data leakage?

- [ ] **A.** It is a numeric binary column (`0`/`1`) rather than a continuous variable, which breaks `StandardScaler`.
- [ ] **B.** It indirectly reveals or correlates strongly with the target using information recorded at or after the outcome/decision window that would not be reliably available prior to prediction time in deployment.
- [ ] **C.** Including any doctor-entered column automatically forces `GridSearchCV` to run 400 fits instead of 300.
- [ ] **D.** It causes `StratifiedKFold` to produce unequal fold totals when `n_splits=5`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `StandardScaler` handles binary `0`/`1` numeric columns without error (in fact, `has_chronic_condition` is binary and scaled in the notebook).
- **Option B (Correct):** Data leakage occurs when features include information that directly or indirectly reveals the target or only exists after/around the target event, producing unrealistically high evaluation accuracy (~0.95–1.0) that fails in real-world deployment.
- **Option C (Incorrect):** The number of `GridSearchCV` fits depends solely on `param_grid` size × `cv`, not on which feature columns exist.
- **Option D (Incorrect):** `StratifiedKFold` depends only on `n_splits` and target `y`, not on feature columns in `X`.

</details>

---

### 12. Question

Consider the symptoms and prevention of **Data Leakage** discussed in the lecture.

Which statements accurately characterize data leakage and how to prevent it?

- [ ] **A.** Data leakage typically produces artificially inflated evaluation accuracy (such as 0.95–1.0) compared to realistic non-leaked accuracy (such as 0.65–0.72).
- [ ] **B.** Domain knowledge should be used to verify whether every candidate feature is genuinely available at prediction time.
- [ ] **C.** Comparing model CV scores with and without a suspect feature is an effective diagnostic check for leakage.
- [ ] **D.** Passing `n_jobs=-1` to `GridSearchCV` automatically detects and drops leakage features.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** As demonstrated in both the lecture and notebook, leakage inflates accuracy near 1.0 (e.g., 0.975 mean CV vs 0.725 clean).
- **Option B (Correct):** Domain knowledge is essential to identify variables created after the target event or unavailable at inference time.
- **Option C (Correct):** Running `cross_val_score` with `X_leak` versus `X_clean` reveals whether a single suspect feature is driving suspiciously high accuracy.
- **Option D (Incorrect):** `n_jobs=-1` only enables parallel CPU execution across available cores; it has nothing to do with feature selection or leakage detection.

</details>

---

### 13. Question

In `GridSearchCV`, several parameters control how the search runs and how progress is displayed.

Which description accurately matches each `GridSearchCV` constructor parameter?

- [ ] **A.** `estimator`: the machine learning model (or pipeline) whose hyperparameters are tuned.
- [ ] **B.** `param_grid`: dictionary (or list of dicts) mapping hyperparameter names to lists of values to test.
- [ ] **C.** `n_jobs=-1`: runs fits in parallel using all available CPU processors.
- [ ] **D.** `verbose`: sets the number of cross-validation folds to use during training.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `estimator` specifies the base model or `Pipeline` object to fit and evaluate.
- **Option B (Correct):** `param_grid` defines the discrete hyperparameter grid to explore exhaustively.
- **Option C (Correct):** `n_jobs=-1` instructs joblib to use all available CPU cores to parallelize fold evaluations.
- **Option D (Incorrect):** `cv` sets the number of cross-validation folds (or splitter object); `verbose` controls logging verbosity during execution.

</details>

---

### 14. Question

After fitting a `GridSearchCV` object named `grid_model` on `(X_train, y_train)`, an engineer inspects its fitted attributes.

Which attribute returns the single fitted estimator instance corresponding to the highest mean cross-validation score?

- [ ] **A.** `grid_model.best_params_`
- [ ] **B.** `grid_model.best_score_`
- [ ] **C.** `grid_model.best_estimator_`
- [ ] **D.** `grid_model.cv_results_`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `best_params_` returns a dictionary of the winning hyperparameter values, not the fitted estimator object itself.
- **Option B (Incorrect):** `best_score_` returns a scalar float representing the mean cross-validated score of the best estimator.
- **Option C (Correct):** `best_estimator_` holds the actual estimator refitted on the entire training set (`X_train`, `y_train`) using `best_params_` (when `refit=True`, the default).
- **Option D (Incorrect):** `cv_results_` is a dictionary of arrays summarizing all evaluated candidates and fold scores.

</details>

---

### 15. Question

Consider the limitations and practical considerations of `GridSearchCV` emphasized at the end of the lecture.

Which statements represent valid limitations or best-practice considerations for Grid Search?

- [ ] **A.** Grid Search only finds the best hyperparameter combination within the defined `param_grid`, not necessarily the global optimum across all possible values.
- [ ] **B.** Setting `max_depth` far beyond the number of available features is usually illogical and unnecessary.
- [ ] **C.** Larger datasets with more observations can better support testing higher values of `n_estimators` and separate train/validation/test splits.
- [ ] **D.** Grid Search automatically invents intermediate values (like `max_depth=3.5`) if the grid misses the optimum.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Grid Search is strictly constrained to the discrete candidate combinations specified by the user; experimentation is required to refine ranges.
- **Option B (Correct):** As noted in the lecture's considerations, logical thinking helps bound the grid—for example, avoiding testing `max_depth` values well beyond the number of features.
- **Option C (Correct):** More observations support deeper/larger ensembles (`n_estimators`) and allow dedicated training, validation, and holdout test splits.
- **Option D (Incorrect):** Grid Search never interpolates or invents continuous values outside the specified discrete lists.

</details>

---

### 16. Question

Review the 6-stage **Workflow for Complete Model Development** presented in the lecture.

Which sequence places all six workflow stages in the correct chronological order?

- [ ] **A.** Train-Test Split -> Data Preparation -> Hyperparameter Tuning -> Cross-Validation -> Performance Assessment -> Model Evaluation
- [ ] **B.** Data Preparation -> Train-Test Split -> Cross-Validation -> Hyperparameter Tuning -> Model Evaluation -> Performance Assessment
- [ ] **C.** Cross-Validation -> Data Preparation -> Train-Test Split -> Model Evaluation -> Hyperparameter Tuning -> Performance Assessment
- [ ] **D.** Data Preparation -> Hyperparameter Tuning -> Train-Test Split -> Cross-Validation -> Model Evaluation -> Performance Assessment

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Data preparation (cleaning and removing leakage variables) must occur before splitting; cross-validation underpins hyperparameter tuning, and final test evaluation precedes overall performance assessment.
- **Option B (Correct):** The lecture explicitly outlines: (1) Data Preparation, (2) Train-Test Split, (3) Cross-Validation on training data, (4) Hyperparameter Tuning with `GridSearchCV`, (5) Model Evaluation on the holdout test set, and (6) Performance Assessment comparing train, validation, and test scores.
- **Option C (Incorrect):** Cross-validation cannot run before preparing data and splitting out the holdout test set.
- **Option D (Incorrect):** Hyperparameter tuning must happen after holding out the test set so test data never leaks into model selection.

</details>

---

### 17. Question

A student wraps `StandardScaler()` and `LogisticRegression(max_iter=1000)` inside a scikit-learn `Pipeline` before passing it to `cross_val_score(pipe, X, y, cv=skf)`.

Why is putting `StandardScaler()` inside the `Pipeline` critical when running `cross_val_score`?

- [ ] **A.** It ensures the scaler computes mean and standard deviation using ONLY each training fold, preventing validation-fold distribution leakage.
- [ ] **B.** It converts `LogisticRegression` into a non-linear ensemble model.
- [ ] **C.** It forces `StratifiedKFold` to ignore `random_state` so scores are non-deterministic.
- [ ] **D.** It removes the need to drop target-leaking columns like `discharge_note_risk_flag`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Inside a `Pipeline`, `.fit_transform()` of `StandardScaler` runs separately inside every CV iteration using only that fold's training split, then `.transform()` is applied to that fold's validation split—avoiding preprocessing data leakage.
- **Option B (Incorrect):** `StandardScaler` only standardizes features (`(x - μ) / σ`); `LogisticRegression` remains a linear classifier.
- **Option C (Incorrect):** `Pipeline` does not alter `StratifiedKFold`'s splitting behavior or `random_state` determinism.
- **Option D (Incorrect):** Feature scaling does not remove target-leaking columns; `discharge_note_risk_flag` must still be excluded explicitly.

</details>

---

### 18. Question

In `patient_readmission.csv`, the column `patient_id` contains integer identifiers (`7001`, `7002`, `7003`, ...).

Why is `patient_id` excluded from the feature matrix `X` when building the readmission classifier?

- [ ] **A.** `LogisticRegression` raises a `ValueError` if any feature has values greater than 1000.
- [ ] **B.** Arbitrary ID numbers carry no real clinical predictive meaning and can cause the model to memorize row order or IDs rather than generalizable patient patterns.
- [ ] **C.** `StandardScaler` cannot standardize columns whose names start with `"patient"`.
- [ ] **D.** Removing `patient_id` converts plain `KFold` into `StratifiedKFold`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `LogisticRegression` (especially after `StandardScaler`) handles numbers of any magnitude without raising a `ValueError`.
- **Option B (Correct):** Identifier columns like `patient_id` have no causal or generalizable relationship to future readmission; including them invites spurious correlation or memorization.
- **Option C (Incorrect):** `StandardScaler` operates on numeric array values and does not inspect column names.
- **Option D (Incorrect):** Feature selection does not alter which CV splitter class (`KFold` vs `StratifiedKFold`) is used.

</details>

---

### 19. Question

Compare `cross_val_score(pipe, X, y, cv=5)` with `cross_val_score(pipe, X, y, cv=StratifiedKFold(n_splits=5, shuffle=True, random_state=42))` for a binary classification problem.

Which statements are true about `cross_val_score` and `StratifiedKFold` in scikit-learn?

- [ ] **A.** By default, when `cv` is an integer (e.g., `cv=5`) and the estimator is a classifier, scikit-learn uses `StratifiedKFold` (without shuffling).
- [ ] **B.** Passing an explicit `StratifiedKFold(n_splits=5, shuffle=True, random_state=42)` shuffles the row order reproducibly before creating stratified folds.
- [ ] **C.** `cross_val_score` returns an array containing one score per fold (length equal to `n_splits`).
- [ ] **D.** `cross_val_score` automatically returns `best_params_` alongside the fold scores.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** In scikit-learn, passing an integer `cv=k` to `cross_val_score` (or `GridSearchCV`) for a classifier defaults to `StratifiedKFold(n_splits=k, shuffle=False)`.
- **Option B (Correct):** Creating an explicit `StratifiedKFold` object with `shuffle=True` and a fixed `random_state` shuffles samples prior to fold assignment while maintaining reproducibility and class balance.
- **Option C (Correct):** `cross_val_score` returns a 1D NumPy array of length `n_splits` containing each fold's validation score.
- **Option D (Incorrect):** `cross_val_score` only evaluates a single fixed estimator configuration and returns an array of fold scores; it performs no hyperparameter search and has no `best_params_`.

</details>

---

### 20. Question

Look closely at the `scoring` parameter in `GridSearchCV(..., scoring="accuracy")` and `cross_val_score(..., scoring="accuracy")`.

What happens when `scoring="accuracy"` is specified on a binary classifier?

- [ ] **A.** Each fold's validation score equals the fraction of correctly classified validation samples (`(TP + TN) / N_fold`).
- [ ] **B.** `GridSearchCV` selects the hyperparameter combination that minimizes validation accuracy.
- [ ] **C.** `best_score_` reports the mean validation accuracy across the `cv` folds for the winning parameter combination.
- [ ] **D.** `scoring="accuracy"` forces `RandomForestClassifier` to use `criterion="entropy"`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C**

#### Explanations:
- **Option A (Correct):** Classification accuracy is the proportion of correct predictions out of all samples in the evaluated validation fold.
- **Option B (Incorrect):** `GridSearchCV` maximizes higher-is-better metrics like `"accuracy"`, selecting the highest mean validation score.
- **Option C (Correct):** `grid_model.best_score_` stores the highest mean cross-validated `"accuracy"` across the candidate grid.
- **Option D (Incorrect):** Evaluation `scoring` in `GridSearchCV` is completely separate from the internal tree-splitting `criterion` (`"gini"` by default) of `RandomForestClassifier`.

</details>

---

### 21. Question

A colleague says: "I ran `GridSearchCV` with 5-fold CV and got `best_score_ = 0.85`, so my model is guaranteed to get 0.85 on the holdout test set `X_test`."

Why is this assumption flawed?

- [ ] **A.** `best_score_` is the average validation score across CV folds of `X_train`, whereas `X_test` is an unseen holdout sample subject to sampling variance (and possible distribution shift).
- [ ] **B.** `GridSearchCV` computes `best_score_` using `X_test` instead of `X_train`.
- [ ] **C.** Selecting the maximum over many grid candidates can introduce slight optimistic bias in `best_score_` compared to an untouched test set.
- [ ] **D.** `best_score_` always equals `1.0 - accuracy`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C**

#### Explanations:
- **Option A (Correct):** `best_score_` measures CV performance on `X_train`; test accuracy on an unseen `X_test` (especially a small one like 8 rows in the notebook) can easily be lower or higher (e.g., `0.7857` CV vs `0.625` test in the notebook).
- **Option B (Incorrect):** `GridSearchCV.fit(X_train, y_train)` never sees `X_test`.
- **Option C (Correct):** Choosing the highest CV mean among 60+ combinations slightly favors configurations that performed well on those particular CV folds ("winner's curse"), so holdout test performance can be lower.
- **Option D (Incorrect):** With `scoring="accuracy"`, `best_score_` is accuracy itself, not `1.0 - accuracy`.

</details>

---

### 22. Question

Consider why an engineer might inspect both `grid_model.best_score_` and `grid_model.score(X_test, y_test)` (plus training accuracy).

What does a large drop from `best_score_` (CV on train) or training score to `score(X_test, y_test)` suggest?

- [ ] **A.** Either the model overfit to the training/CV folds, or the test split is very small/unrepresentative (high sampling variance).
- [ ] **B.** The model is underfitting because `max_depth` was set to `1`.
- [ ] **C.** `verbose=1` slowed down prediction and reduced test accuracy.
- [ ] **D.** `StratifiedKFold` automatically deleted half of `X_test`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** A substantial drop from CV/training accuracy to test accuracy signals overfitting during tuning/training and/or high variance from a very small holdout test set (like 8 samples in a 40-row dataset).
- **Option B (Incorrect):** Underfitting manifests as low scores on training, CV, and test alike, not a high score followed by a large drop.
- **Option C (Incorrect):** `verbose=1` only prints progress messages; it has zero effect on model weights or predictions.
- **Option D (Incorrect):** `StratifiedKFold` never modifies `X_test`.

</details>

---

### 23. Question

Suppose you want to evaluate 4 values of `n_estimators`, 5 values of `max_depth`, and 4 values of `max_features` using `GridSearchCV` with `cv=5`.

Which statements correctly describe the computational workload of this `GridSearchCV` run?

- [ ] **A.** There are 80 unique hyperparameter combinations in `param_grid`.
- [ ] **B.** Across 5 CV folds, 400 cross-validation models are trained behind the scenes.
- [ ] **C.** With the default `refit=True`, one additional model is trained on the full training set using the winning parameters (making 401 total fits).
- [ ] **D.** Setting `n_jobs=-1` reduces the number of hyperparameter combinations from 80 to 40.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `4 × 5 × 4 = 80` hyperparameter combinations, matching the exact Random Forest example in the lecture.
- **Option B (Correct):** `80 combinations × 5 folds = 400` CV model fits.
- **Option C (Correct):** By default `refit=True` in `GridSearchCV`, so after finding `best_params_`, scikit-learn refits 1 final estimator on the full `X_train` (400 + 1 = 401 total fits).
- **Option D (Incorrect):** `n_jobs=-1` parallelizes fits across CPU cores to reduce wall-clock time; it does not reduce the number of candidates tested.

</details>

---

### 24. Question

In `video_summary.md`, why does the instructor warn against blindly testing very large `max_depth` values (e.g., `max_depth=20`) when a dataset only has 5 input features?

What is the practical reasoning behind bounding `max_depth` relative to feature count and dataset size?

- [ ] **A.** With only a handful of features and observations, excessively deep trees create overly complex splits that memorize training noise and overfit.
- [ ] **B.** Scikit-learn throws a `MemoryError` whenever `max_depth` is greater than the number of features.
- [ ] **C.** `GridSearchCV` cannot evaluate `max_depth > 10` when `n_jobs=-1`.
- [ ] **D.** Logical domain-informed ranges keep the grid focused and avoid wasting compute on unreasonable hyperparameter combinations.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, D**

#### Explanations:
- **Option A (Correct):** Deep trees on few features/rows partition data into tiny pure leaves, memorizing noise and hurting generalization.
- **Option B (Incorrect):** Scikit-learn allows `max_depth` larger than the feature count without raising a `MemoryError`.
- **Option C (Incorrect):** `n_jobs=-1` places no restriction on `max_depth` values.
- **Option D (Correct):** As stated in the lecture, logical thinking helps design sensible parameter ranges rather than wasting grid budget on unreasonable depths.

</details>

---

### 25. Question

A healthcare ML team discovers that their readmission model drops from 0.98 accuracy in offline CV to 0.68 in live hospital trials.

Which root causes from the lecture most likely explain this offline-to-production collapse?

- [ ] **A.** A post-event leakage feature (such as a discharge summary risk flag recorded after or alongside the readmission risk decision) was left in `X` during offline CV.
- [ ] **B.** They evaluated `GridSearchCV` using `cv=5` instead of `cv=10`.
- [ ] **C.** Feature values used during offline CV were unavailable or differently populated at the actual prediction time in production.
- [ ] **D.** They passed `scoring="accuracy"` instead of `verbose=1`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C**

#### Explanations:
- **Option A (Correct):** Leakage features inflate offline scores (~0.95–1.0) because they encode target information that fails to generalize in live deployment.
- **Option B (Incorrect):** Changing `cv=5` to `cv=10` would not cause a 0.98-to-0.68 collapse if the feature set were clean.
- **Option C (Correct):** Features unavailable at real-time inference or only generated post-event cannot provide real predictive power in production.
- **Option D (Incorrect):** `verbose=1` only controls console logging and cannot explain an accuracy collapse.

</details>

---
### 26. Question

An analyst uses `StratifiedKFold(n_splits=5, shuffle=True, random_state=42)` on a dataset with 40 rows (21 positive class `1`, 19 negative class `0`) and compares it with `KFold(n_splits=5, shuffle=True, random_state=42)`.

Why does `StratifiedKFold` produce more uniform per-fold class counts than plain `KFold`?

- [ ] **A.** `StratifiedKFold` partitions samples within each target class separately so every fold receives roughly the same positive-to-negative ratio as `y`.
- [ ] **B.** `StratifiedKFold` duplicates minority-class rows until every fold has exactly 50% positive and 50% negative samples.
- [ ] **C.** Plain `KFold` always sorts `y` ascending before slicing folds, creating all-zero first folds.
- [ ] **D.** `StratifiedKFold` ignores `random_state` and always selects consecutive rows.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `StratifiedKFold` groups indices by class label `y` and distributes each class evenly across the `n_splits` folds, preserving overall class proportions.
- **Option B (Incorrect):** `StratifiedKFold` never duplicates or oversamples rows; every row appears in exactly one test fold.
- **Option C (Incorrect):** When `shuffle=True` is passed to `KFold`, it randomly shuffles indices rather than sorting by `y`; it simply doesn't stratify by class label.
- **Option D (Incorrect):** When `shuffle=True`, `StratifiedKFold` uses `random_state` to shuffle reproducibly within each class.

</details>

---

### 27. Question

Suppose you inspect a `DecisionTreeClassifier` grid vs a `RandomForestClassifier` grid in `GridSearchCV`.

Which hyperparameters belong specifically to `DecisionTreeClassifier` (or single trees) as highlighted in the lecture?

- [ ] **A.** `max_depth`
- [ ] **B.** `min_samples_split`
- [ ] **C.** `min_samples_leaf`
- [ ] **D.** `n_estimators`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `max_depth` limits how many levels deep the decision tree can grow.
- **Option B (Correct):** `min_samples_split` sets the minimum number of samples required to split an internal node.
- **Option C (Correct):** `min_samples_leaf` sets the minimum number of samples required to be at a leaf node.
- **Option D (Incorrect):** `n_estimators` is an ensemble hyperparameter (such as in `RandomForestClassifier`), not valid for a single `DecisionTreeClassifier`.

</details>

---

### 28. Question

A team is deciding between `cv=5` and `cv=10` in `GridSearchCV` on a medium-sized tabular dataset.

What trade-off occurs when increasing `cv` from 5 to 10 in `GridSearchCV`?

- [ ] **A.** Each training fold contains 90% of `X_train` instead of 80%, while total model fits double.
- [ ] **B.** The size of the `param_grid` automatically doubles as well.
- [ ] **C.** `GridSearchCV` stops computing `best_score_` when `cv=10`.
- [ ] **D.** Increasing `cv` to 10 eliminates the need for a holdout test set `X_test`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** With 10 folds, each fold uses 9/10 (90%) of `X_train` for fitting and 1/10 (10%) for validation, and each candidate combination requires 10 fits instead of 5 (doubling CV fit count).
- **Option B (Incorrect):** `param_grid` combinations are fixed by the dictionary you pass, independent of `cv`.
- **Option C (Incorrect):** `best_score_` is always computed regardless of `cv`.
- **Option D (Incorrect):** Cross-validation on `X_train` guides model selection; a separate holdout `X_test` is still needed for unbiased final evaluation.

</details>

---

### 29. Question

Before tuning hyperparameters with `GridSearchCV`, why does the model development workflow place **Data Preparation** (including leakage removal) and **Train-Test Split** before **Cross-Validation**?

Which consequences occur if you skip holding out a test set before running `GridSearchCV`?

- [ ] **A.** You lose an untouched holdout set for unbiased final model evaluation after hyperparameter selection.
- [ ] **B.** Repeatedly tuning hyperparameters against the entire dataset can overfit the chosen configuration to that full dataset.
- [ ] **C.** `GridSearchCV` refuses to execute unless `X_test` is passed into `.fit()`.
- [ ] **D.** Data preparation steps like dropping `discharge_note_risk_flag` become impossible in pandas.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** Without a separate holdout test set, there is no unseen data left to estimate final generalization accuracy.
- **Option B (Correct):** Searching many hyperparameter combinations across the entire dataset leaks information into hyperparameter choice, inflating perceived accuracy.
- **Option C (Incorrect):** `GridSearchCV.fit()` only takes `(X_train, y_train)` (or full `X, y`), never `X_test`.
- **Option D (Incorrect):** Pandas column selection works regardless of whether a split was made.

</details>

---

### 30. Question

Consider a binary classification model tuned with `GridSearchCV` where two candidate models achieve the following 5-fold validation accuracies:

```rust
Model A: [0.80, 0.82, 0.81, 0.79, 0.83]  -> Mean: 0.810, Std: 0.014
Model B: [0.95, 0.65, 0.90, 0.68, 0.87]  -> Mean: 0.810, Std: 0.122
```

Based on the hyperparameter selection criteria from the lecture, which model should be preferred and why?

- [ ] **A.** Model B, because its peak fold accuracy of 0.95 proves it has higher potential capacity.
- [ ] **B.** Model A, because it achieves the same mean accuracy (0.810) with far lower standard deviation (0.014), indicating consistent stability across folds.
- [ ] **C.** Neither, because a standard deviation below 0.05 indicates data leakage.
- [ ] **D.** Model B, because higher variance across folds guarantees better holdout test generalization.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Cherry-picking the single highest fold score (0.95) ignores severe instability (dropping to 0.65 on another fold).
- **Option B (Correct):** The lecture explicitly stresses looking for both high mean accuracy and low standard deviation (consistency across splits). At equal mean (0.810), Model A (`std=0.014`) is dramatically more reliable than Model B (`std=0.122`).
- **Option C (Incorrect):** Low standard deviation means fold-to-fold consistency, not data leakage.
- **Option D (Incorrect):** High fold-to-fold variance signals sensitivity to specific data splits and poor reliability, not better generalization.

</details>

---

### 31. Question

During model evaluation, an engineer observes the following scores for a tuned `RandomForestClassifier`:

```rust
Mean Train Accuracy:      0.66
Mean Validation Accuracy: 0.64
Holdout Test Accuracy:    0.63
```

Which modeling issue do these scores most strongly indicate?

- [ ] **A.** Severe overfitting to the training set
- [ ] **B.** Underfitting (or limited predictive signal in features/model complexity)
- [ ] **C.** Target leakage from a post-event flag
- [ ] **D.** Improper use of `verbose=1`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Overfitting shows a high training score (e.g., 0.98) paired with a much lower validation/test score.
- **Option B (Correct):** When training, validation, and test accuracies are all consistently low (around 0.63–0.66) with almost no gap, the model is underfitting or lacks sufficient features/capacity.
- **Option C (Incorrect):** Target leakage inflates scores unrealistically high (0.95–1.0), not low (~0.64).
- **Option D (Incorrect):** `verbose=1` only controls console output and never affects model accuracy.

</details>

---

### 32. Question

When building a `Pipeline` with `StandardScaler` and `RandomForestClassifier` vs `LogisticRegression`, why is scaling especially important for `LogisticRegression`?

Which statements accurately explain the role of `StandardScaler` in the notebook's `Pipeline`?

- [ ] **A.** `StandardScaler` centers features to mean 0 and scales them to unit variance, helping gradient/optimization convergence in `LogisticRegression`.
- [ ] **B.** `StandardScaler` prevents features with larger numeric ranges (like `age` up to ~80) from dominating penalty magnitudes over binary features (like `has_chronic_condition` in `{0, 1}`) under L2 regularization `C`.
- [ ] **C.** Without `StandardScaler`, `Pipeline` raises a `TypeError` on `LogisticRegression`.
- [ ] **D.** Placing `StandardScaler` inside `Pipeline` ensures scaler statistics are fit separately on each CV training fold.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Standardizing numeric features improves optimization conditioning and convergence speed for `LogisticRegression`.
- **Option B (Correct):** Because `LogisticRegression` applies regularization (`C`) to coefficient magnitudes, unscaled features on vastly different scales receive uneven penalization unless standardized.
- **Option C (Incorrect):** `Pipeline` does not require `StandardScaler` syntactically, though omitting scaling can degrade convergence or coefficient balance.
- **Option D (Correct):** Putting `StandardScaler` inside `Pipeline` isolates scaling parameters to each training fold, avoiding data leakage.

</details>

---

### 33. Question

In `RandomForestClassifier`, what is the effect of tuning `max_features` alongside `n_estimators` and `max_depth`?

What does `max_features` control in a `RandomForestClassifier`?

- [ ] **A.** The total number of trees built in the forest.
- [ ] **B.** The number of features considered when looking for the best split at each node of each tree.
- [ ] **C.** The maximum number of rows sampled per CV fold.
- [ ] **D.** The regularization strength equivalent to `C` in `LogisticRegression`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** The number of trees in the forest is controlled by `n_estimators`.
- **Option B (Correct):** `max_features` sets how many candidate features are randomly considered at each split, controlling tree diversity and bias-variance trade-off.
- **Option C (Incorrect):** CV fold row counts are determined by `cv` (e.g., `n_splits`), not `max_features`.
- **Option D (Incorrect):** `C` is specific to linear/margin models like `LogisticRegression`; trees use structural hyperparameters (`max_depth`, `max_features`, etc.).

</details>

---

### 34. Question

An instructor notes: "More observations allow testing larger numbers of estimators, and large datasets can support separate training, validation, and test sets."

Why do very small datasets (such as the 40-row `patient_readmission.csv` in the notebook) make a separate fixed train/validation/test split impractical compared to K-Fold CV on `X_train`?

- [ ] **A.** Splitting 40 rows three ways leaves too few samples per split to train reliably or estimate validation accuracy without huge variance.
- [ ] **B.** Scikit-learn's `train_test_split` refuses datasets smaller than 100 rows.
- [ ] **C.** Cross-validation reuses the training set across folds so every training observation gets evaluated in validation once, maximizing data efficiency.
- [ ] **D.** `RandomForestClassifier` requires at least 500 rows to set `n_estimators=20`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C**

#### Explanations:
- **Option A (Correct):** On 40 rows, splitting into train/val/test (e.g., 24/8/8) leaves tiny validation and test sets where 1 misclassified patient shifts accuracy by 12.5%.
- **Option B (Incorrect):** `train_test_split` works on datasets of any size with at least 2 rows (subject to stratify minimums).
- **Option C (Correct):** K-Fold CV rotates validation subsets through all of `X_train`, making far better use of limited observations for hyperparameter tuning.
- **Option D (Incorrect):** `RandomForestClassifier` works on small datasets (`32` training rows in the notebook) with any `n_estimators`.

</details>

---

### 35. Question

In `GridSearchCV(..., verbose=1)`, what does setting `verbose` to a positive integer do during execution?

Which output behavior is triggered by `verbose=1` in `GridSearchCV`?

- [ ] **A.** It prints progress details such as the number of folds, candidate combinations, and total fits being executed.
- [ ] **B.** It automatically saves the best model to a `.pkl` file.
- [ ] **C.** It enables early stopping whenever validation accuracy exceeds 0.90.
- [ ] **D.** It switches `scoring` from `"accuracy"` to `"f1"`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** As seen in notebook Cell 16 (`Fitting 5 folds for each of 60 candidates, totalling 300 fits`), `verbose=1` logs execution progress, which is especially helpful during long training runs.
- **Option B (Incorrect):** `verbose` never serializes models to disk.
- **Option C (Incorrect):** `GridSearchCV` exhaustively evaluates every candidate regardless of `verbose`; it has no early stopping.
- **Option D (Incorrect):** `verbose` does not change the `scoring` metric.

</details>

---

### 36. Question

A hospital builds a readmission model using these columns from `patient_readmission.csv`:
`['patient_id', 'age', 'length_of_stay_days', 'num_prior_visits', 'num_medications', 'has_chronic_condition', 'discharge_note_risk_flag', 'readmitted_30d']`.
When deployed to triage **newly admitted** patients on Day 1 of their hospital stay, the model fails badly despite achieving 0.975 CV accuracy offline.

Which columns are unavailable or invalid at Day-1 admission prediction time and explain the deployment failure?

- [ ] **A.** `discharge_note_risk_flag` (written only at discharge, leaking post-stay risk assessment)
- [ ] **B.** `length_of_stay_days` (total stay duration is unknown on Day 1 before the patient is discharged)
- [ ] **C.** `age` (patient's age at admission)
- [ ] **D.** `num_prior_visits` (count of visits prior to current admission)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** `discharge_note_risk_flag` is created at discharge and directly leaks outcome risk; it does not exist on Day 1.
- **Option B (Correct):** For a Day-1 admission prediction use case, total `length_of_stay_days` is only known after the stay ends, so using it as an admission-time predictor would also violate prediction-time availability. (Note: if prediction occurs at discharge instead, `length_of_stay_days` is known, whereas `discharge_note_risk_flag` remains target leakage.)
- **Option C (Incorrect):** `age` is known at admission and is a valid baseline feature.
- **Option D (Incorrect):** `num_prior_visits` summarizes historical visits prior to the current stay and is available on Day 1.

</details>

---

### 37. Question

Suppose a data scientist wants to tune `LogisticRegression` over `C = [0.01, 0.1, 1, 10, 100]` using a `Pipeline` with `StandardScaler` inside `GridSearchCV`.

What is the exact parameter key name that must be used in `param_grid` for `GridSearchCV` when the pipeline step is named `"model"`?

```python
pipe = Pipeline([("scaler", StandardScaler()), ("model", LogisticRegression(max_iter=1000))])
```

- [ ] **A.** `{"C": [0.01, 0.1, 1, 10, 100]}`
- [ ] **B.** `{"model__C": [0.01, 0.1, 1, 10, 100]}`
- [ ] **C.** `{"scaler__C": [0.01, 0.1, 1, 10, 100]}`
- [ ] **D.** `{"LogisticRegression.C": [0.01, 0.1, 1, 10, 100]}`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Passing `"C"` directly works only when `estimator` is a bare `LogisticRegression`, not a `Pipeline`; on a `Pipeline`, it raises `ValueError: Invalid parameter 'C' for estimator Pipeline`.
- **Option B (Correct):** Scikit-learn `Pipeline` parameter grids use double-underscore notation `<step_name>__<param_name>`, so `"model__C"` targets the `C` parameter of the `"model"` step.
- **Option C (Incorrect):** `"scaler"` is `StandardScaler`, which has no `C` hyperparameter.
- **Option D (Incorrect):** Dot notation is invalid for scikit-learn `set_params` / `param_grid`.

</details>

---

### 38. Question

An analyst accidentally writes the following preprocessing and cross-validation code:

```python
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)
scores = cross_val_score(LogisticRegression(max_iter=1000), X_scaled, y, cv=5, scoring="accuracy")
```

What subtle flaw exists in this snippet compared to the notebook's `Pipeline` approach?

- [ ] **A.** `scaler.fit_transform(X)` computes the mean and standard deviation across the entire dataset (including future validation folds), causing preprocessing data leakage.
- [ ] **B.** `cross_val_score` only accepts `Pipeline` objects and will raise a `TypeError` on `LogisticRegression`.
- [ ] **C.** `StandardScaler` modifies `y` labels into floating-point z-scores.
- [ ] **D.** `cv=5` performs 5-fold regression instead of classification when `X_scaled` is passed.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Fitting `StandardScaler` on all of `X` before `cross_val_score` leaks summary statistics (`μ`, `σ`) of the validation folds into training fold scaling. Wrapping `StandardScaler` inside a `Pipeline` prevents this.
- **Option B (Incorrect):** `cross_val_score` accepts any scikit-learn estimator, including bare `LogisticRegression`.
- **Option C (Incorrect):** `scaler.fit_transform(X)` only transforms the feature matrix `X`, never `y`.
- **Option D (Incorrect):** Passing a classifier (`LogisticRegression`) still performs stratified classification CV regardless of `X_scaled`.

</details>

---

### 39. Question

You are evaluating a medical readmission dataset where 95% of patients are NOT readmitted (`0`) and only 5% ARE readmitted (`1`). You run `GridSearchCV(..., scoring="accuracy", cv=KFold(n_splits=5))`.

Which issues arise in this scenario?

- [ ] **A.** Plain `KFold` does not guarantee that every fold receives 5% positive cases, potentially leaving a validation fold with very few or zero positive samples.
- [ ] **B.** Using `scoring="accuracy"` alone can look deceptively high (0.95) even for a trivial model that predicts `0` for every patient.
- [ ] **C.** Switching to `StratifiedKFold(n_splits=5, shuffle=True, random_state=42)` ensures every fold maintains approximately the 95:5 class ratio.
- [ ] **D.** Switching to `RandomForestClassifier` automatically converts `accuracy` into `StratifiedKFold`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Without stratification, minority-class samples (5%) can cluster unevenly across folds under plain `KFold`.
- **Option B (Correct):** On imbalanced classes (95% majority), a constant predictor achieves 95% accuracy without learning any positive-class signal.
- **Option C (Correct):** `StratifiedKFold` preserves the 95:5 proportion in every fold.
- **Option D (Incorrect):** Model choice does not change a metric (`accuracy`) into a CV splitter (`StratifiedKFold`).

</details>

---

### 40. Question

In Cell 6 of the notebook, testing `LogisticRegression(C=c, max_iter=1000)` across `C = [0.01, 0.1, 1, 10, 100]` yields:

```rust
C=0.01: mean CV accuracy = 0.650
C=0.1: mean CV accuracy = 0.700
C=1: mean CV accuracy = 0.725
C=10: mean CV accuracy = 0.675
C=100: mean CV accuracy = 0.725
```

If both `C=1` and `C=100` tie for the highest mean CV accuracy (`0.725`), which practical considerations favor choosing `C=1` over `C=100`?

- [ ] **A.** `C=1` applies stronger regularization than `C=100`, reducing the risk of overfitting on a small 40-row dataset while achieving the same validation accuracy.
- [ ] **B.** `C=1` automatically increases `max_iter` to 10,000 for better convergence.
- [ ] **C.** Simpler / more regularized models are generally preferred when cross-validation scores tie (Occam's razor / parsimony).
- [ ] **D.** `C=100` disables `StandardScaler` inside the `Pipeline`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C**

#### Explanations:
- **Option A (Correct):** Since smaller `C` means stronger L2 regularization, `C=1` keeps coefficients better constrained on a tiny 40-row dataset than `C=100` (very weak regularization) for the exact same `0.725` CV accuracy.
- **Option B (Incorrect):** `C` does not alter `max_iter`.
- **Option C (Correct):** When two hyperparameter settings tie on CV performance, choosing the more regularized (less complex) setting reduces overfitting risk.
- **Option D (Incorrect):** `C` has no effect on `StandardScaler` in the `Pipeline`.

</details>

---

### 41. Question

A student compares `RandomForestClassifier` grid outputs across four candidate settings in `GridSearchCV`:

```rust
Config 1: mean_train=0.99, mean_val=0.71, std_val=0.09
Config 2: mean_train=0.83, mean_val=0.79, std_val=0.02
Config 3: mean_train=0.62, mean_val=0.61, std_val=0.03
Config 4: mean_train=0.95, mean_val=0.79, std_val=0.11
```

Which configuration best satisfies the lecture's three hyperparameter selection criteria (high mean accuracy, consistency, and train-validation balance)?

- [ ] **A.** Config 1
- [ ] **B.** Config 2
- [ ] **C.** Config 3
- [ ] **D.** Config 4

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Config 1 has a massive train-val gap (0.99 vs 0.71, severe overfitting) and high variance (std 0.09).
- **Option B (Correct):** Config 2 achieves the highest validation mean (0.79), the lowest validation std dev (0.02), and the tightest healthy train-to-val balance (0.83 vs 0.79).
- **Option C (Incorrect):** Config 3 is consistent (std 0.03) and balanced, but its mean accuracy (0.61) is much lower (underfitting).
- **Option D (Incorrect):** Config 4 ties Config 2 on mean validation accuracy (0.79), but has a much larger train-val gap (0.95 vs 0.79) and 5.5× higher fold-to-fold std dev (0.11 vs 0.02).

</details>

---

### 42. Question

You run `GridSearchCV` with `params = {"n_estimators": [50, 100], "max_depth": [3, 4], "max_features": [2, 3]}` and find that `best_params_` chooses `n_estimators=100, max_depth=4, max_features=3`—the upper boundary of every parameter list.

Based on the lecture's "Important Considerations", what is the most appropriate next step?

- [ ] **A.** Assume `max_depth=4` and `n_estimators=100` must be the global optimum across all possible values and deploy immediately.
- [ ] **B.** Run a follow-up experiment expanding the grid modestly around the boundary (e.g., `n_estimators=[100, 150, 200]`, keeping `max_depth` logical relative to feature count) to check if validation performance improves further without overfitting.
- [ ] **C.** Remove `X_test` and refit `GridSearchCV` on the combined `X` to force higher accuracy.
- [ ] **D.** Switch `DecisionTreeClassifier` into the grid with `n_estimators=[100, 200]`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** As noted in the lecture, Grid Search only returns the best combination within the defined grid, not necessarily the absolute best parameters overall.
- **Option B (Correct):** When optimal parameters hit the edge of the grid, iterating experimentally with an expanded (yet logically bounded) grid checks whether adjacent values perform better.
- **Option C (Incorrect):** Evaluating hyperparameters on `X_test` leaks the holdout test set into model selection.
- **Option D (Incorrect):** `DecisionTreeClassifier` does not accept `n_estimators`.

</details>

---

### 43. Question

In Cell 9 of the notebook, the dataset (`40` rows) is split using `train_test_split(X, y, test_size=0.2, random_state=42)` (without `stratify=y`), and then 5-fold `GridSearchCV` is run on `(X_train, y_train)`.

What subtle risk arises when omitting `stratify=y` on a small 40-row classification split?

- [ ] **A.** The 8-row `X_test` holdout set could end up with an imbalanced class ratio compared to the full dataset, distorting test accuracy.
- [ ] **B.** `GridSearchCV` will refuse to run `cv=5` unless `stratify=y` was used in `train_test_split`.
- [ ] **C.** `X_train` and `X_test` will contain overlapping duplicate patient rows.
- [ ] **D.** `RandomForestClassifier` will switch to regression mode.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Without `stratify=y`, a small 8-row test split can randomly draw e.g. 6 positives and 2 negatives instead of ~4 and 4, adding variance and skew to test evaluation.
- **Option B (Incorrect):** `GridSearchCV` runs normally on `(X_train, y_train)` regardless of whether `stratify=y` was passed to `train_test_split`.
- **Option C (Incorrect):** `train_test_split` creates disjoint splits without overlapping indices.
- **Option D (Incorrect):** `RandomForestClassifier` always performs classification.

</details>

---

### 44. Question

A teammate wants to compare three models on the cleaned readmission dataset: `LogisticRegression`, `DecisionTreeClassifier`, and `RandomForestClassifier`.

Which workflows represent valid, leakage-free ways to compare and select among these three model families?

- [ ] **A.** Hold out `X_test, y_test` first; run `GridSearchCV` separately for each model family on `(X_train, y_train)` using the same CV strategy; compare their `best_score_` and fold std devs; then evaluate the selected winner on `X_test`.
- [ ] **B.** Put all three models inside a single `param_grid` of `RandomForestClassifier(n_estimators=...)` and pass `C` for all of them.
- [ ] **C.** Tune `RandomForestClassifier` on `X_test` and `LogisticRegression` on `X_train` to save time.
- [ ] **D.** Use `Pipeline([("scaler", StandardScaler()), ("model", LogisticRegression())])` for `LogisticRegression` so scaling happens inside each CV fold.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, D**

#### Explanations:
- **Option A (Correct):** Holding out `X_test` upfront, tuning each candidate family via CV on `X_train` with a consistent CV scheme/metric, and evaluating the final selected model on `X_test` follows the clean 6-stage workflow.
- **Option B (Incorrect):** `RandomForestClassifier` does not accept `LogisticRegression`'s `C` parameter; passing invalid parameters raises `ValueError`.
- **Option C (Incorrect):** Never tune or fit models on `X_test`; that compromises holdout evaluation and breaks fairness of comparison.
- **Option D (Correct):** Using `Pipeline` for `LogisticRegression` ensures `StandardScaler` fits strictly inside each training fold.

</details>

---

### 45. Question

During a code review of a hospital readmission pipeline, you see two lines:
1. `X = df.drop(columns=["readmitted_30d"])`
2. `pipe.fit(X_train, y_train)`
The DataFrame `df` has columns: `['patient_id', 'age', 'length_of_stay_days', 'num_prior_visits', 'num_medications', 'has_chronic_condition', 'discharge_note_risk_flag', 'readmitted_30d']`.

Which flaws exist in line 1 (`X = df.drop(columns=["readmitted_30d"])`)?

- [ ] **A.** It keeps `discharge_note_risk_flag`, causing target/post-event data leakage.
- [ ] **B.** It keeps `patient_id`, allowing the model to ingest arbitrary identifier integers.
- [ ] **C.** It accidentally drops the `age` column as well.
- [ ] **D.** It forgets to pass `inplace=True`, so `readmitted_30d` remains inside `X`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** Leaving `discharge_note_risk_flag` inside `X` reproduces the leakage flaw demonstrated in Cell 23–24.
- **Option B (Correct):** Leaving `patient_id` inside `X` feeds an arbitrary ID column as a numeric feature, whereas the notebook explicitly selects only the 5 clinical features.
- **Option C (Incorrect):** `df.drop(columns=["readmitted_30d"])` only removes `"readmitted_30d"`; `"age"` remains.
- **Option D (Incorrect):** Assigning the returned DataFrame `X = df.drop(...)` removes `"readmitted_30d"` from `X` without needing `inplace=True`.

</details>

---

### 46. Question

An analyst runs `GridSearchCV` with `cv=5` on a 10,000-row dataset using a `RandomForestClassifier` grid of 120 combinations (`600` fits). Each fit takes ~2 seconds on a single CPU core, and the analyst's machine has 8 cores.

Which parameter adjustments directly help monitor or speed up this long-running `GridSearchCV` job without changing the mathematical grid or CV splits?

- [ ] **A.** Set `n_jobs=-1` to parallelize the 600 fits across all 8 CPU cores.
- [ ] **B.** Set `verbose=1` (or higher) to monitor fit progress in real time.
- [ ] **C.** Reduce `cv` from `5` to `2` without changing anything else.
- [ ] **D.** Remove `scoring="accuracy"`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** `n_jobs=-1` parallelizes fits across all available CPU cores, speeding up wall-clock execution without altering candidate combinations or CV folds.
- **Option B (Correct):** As noted in the lecture, `verbose` prints progress updates during long training processes without changing the grid or folds.
- **Option C (Incorrect):** Changing `cv=5` to `cv=2` alters the CV split scheme itself (violating the constraint "without changing the mathematical grid or CV splits").
- **Option D (Incorrect):** Removing `scoring="accuracy"` simply falls back to the classifier's default `.score()` (which is already accuracy) and does not speed up or monitor execution.

</details>

---

### 47. Question

A `GridSearchCV` object finishes fitting and reports:
- `grid_model.best_score_ = 0.88`
- `grid_model.score(X_train, y_train) = 0.99`
- `grid_model.score(X_test, y_test) = 0.71`

What is the best interpretation of these three numbers together?

- [ ] **A.** The refitted `best_estimator_` overfit `X_train` (0.99 train vs 0.71 test), and even the 0.88 CV score did not hold up cleanly on unseen `X_test`.
- [ ] **B.** The model is severely underfitting because `0.71 < 0.88`.
- [ ] **C.** `best_score_` was computed on `X_test`, so `0.88` must be an arithmetic bug.
- [ ] **D.** Tightening complexity constraints (e.g., testing lower `max_depth` or higher `min_samples_leaf` / stronger regularization) should be explored to narrow the train-val-test gap.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, D**

#### Explanations:
- **Option A (Correct):** Near-perfect training accuracy (`0.99`) paired with lower CV (`0.88`) and much lower test accuracy (`0.71`) is classic overfitting (possibly compounded by small-test variance).
- **Option B (Incorrect):** Underfitting exhibits low training accuracy as well, not `0.99`.
- **Option C (Incorrect):** `best_score_` is the mean CV validation score computed on `X_train`, never on `X_test`.
- **Option D (Correct):** Constraining model complexity (smaller `max_depth`, larger `min_samples_leaf`, or stronger regularization) reduces overfitting and brings train, validation, and test scores closer together.

</details>

---

### 48. Question

Suppose you run `cross_val_score(pipe, X, y, cv=skf, scoring="accuracy")` with `skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)` twice in a row on the exact same `X`, `y`, and `pipe`.

What will happen to the returned fold score arrays?

- [ ] **A.** Both runs will return the exact same 5 fold scores because `random_state=42` fixes the stratified fold splits (assuming deterministic model training).
- [ ] **B.** The second run will always return higher scores because `pipe` retains weights from the first run.
- [ ] **C.** The second run will raise an error because `skf` is exhausted after one loop.
- [ ] **D.** The two runs will produce different fold splits because `shuffle=True` overrides `random_state`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `cross_val_score` clones `pipe` cleanly for each fold, and `StratifiedKFold(..., shuffle=True, random_state=42)` generates deterministic splits across calls.
- **Option B (Incorrect):** `cross_val_score` clones an unfitted copy of `pipe` on every fold; it never leaks weights from one run to the next.
- **Option C (Incorrect):** `StratifiedKFold` is a reusable splitter object, not a single-use generator.
- **Option D (Incorrect):** `random_state=42` seeds the shuffle when `shuffle=True`, making it reproducible.

</details>

---

### 49. Question

A student notices that in Cell 1 of the notebook, `len(yte)` prints `10`, while in Cell 21 `grid_model.score(X_test, y_test)` evaluates on `8` predictions (`y_pred` has length 8).

Why did the test set size change from 10 to 8 between Cell 0–1 and Cell 9–21?

- [ ] **A.** Cell 0 used `test_size=0.25` (25% of 40 = 10), whereas Cell 9 used `test_size=0.2` (20% of 40 = 8).
- [ ] **B.** `GridSearchCV` dropped 2 rows from `X_test` because `n_estimators` started at 5.
- [ ] **C.** `RandomForestClassifier` can only predict multiples of 8 samples.
- [ ] **D.** Removing `discharge_note_risk_flag` reduced the number of rows from 40 to 32.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `40 × 0.25 = 10` test samples in Cell 0 (`yte`), whereas Cell 9 switches to `test_size=0.2`, giving `40 × 0.2 = 8` test samples (`y_test`).
- **Option B (Incorrect):** `GridSearchCV` never drops rows from `X_test`.
- **Option C (Incorrect):** `RandomForestClassifier.predict()` works on any number of rows.
- **Option D (Incorrect):** Removing a column reduces feature count (`X.shape[1]`), not row count (`X.shape[0]`).

</details>

---

### 50. Question

You suspect a new feature `hospital_billing_readmit_code` in a healthcare dataset might be causing data leakage.

Following the lecture's prevention checklist, which actions should you take to verify and handle it?

- [ ] **A.** Use domain knowledge to check whether `hospital_billing_readmit_code` is recorded only after readmission occurs rather than before prediction time.
- [ ] **B.** Compare cross-validation accuracy with and without `hospital_billing_readmit_code` included in `X` (similar to `X_leak` vs `X_clean`).
- [ ] **C.** Exclude `hospital_billing_readmit_code` from `X` if it is post-event or unavailable at inference time, even if CV accuracy drops from 0.98 to 0.72.
- [ ] **D.** Keep `hospital_billing_readmit_code` in `X` as long as `GridSearchCV` gives a low CV standard deviation.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Checking temporal/prediction-time availability via domain knowledge is the first rule of leakage prevention.
- **Option B (Correct):** Comparing `cross_val_score` with and without the suspect feature quantifies its artificial inflation.
- **Option C (Correct):** Removing a leakage variable produces realistic evaluation (e.g., 0.65–0.72 instead of 0.95–1.0) that reflects true deployment performance.
- **Option D (Incorrect):** A leakage feature often produces *both* high accuracy and low standard deviation (as in Cell 23: mean `0.975`, std `0.05`), which does not make it safe to deploy.

</details>

---
### 51. Question

A data science student observes in `video_summary.md` an example where 5-fold training accuracies are `[0.92, 0.91, 0.88, 0.91, 0.90]` and validation accuracies are `[0.78, 0.71, 0.83, 0.78, 0.79]`. Later, another candidate model shows training accuracies `[0.99, 1.00, 0.99, 1.00, 0.99]` and validation accuracies `[0.64, 0.55, 0.79, 0.61, 0.58]`.

Why is the first model considered a much healthier candidate than the second?

- [ ] **A.** The first model has both higher validation scores and far smaller fold-to-fold validation spread (consistency).
- [ ] **B.** The second model has a massive train-to-validation gap (~0.99 train vs ~0.63 validation), showing severe overfitting.
- [ ] **C.** The first model exhibits a moderate, realistic gap between training and validation scores without collapsing on unseen folds.
- [ ] **D.** The second model is underfitting because its validation scores fall below 0.80.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Higher mean validation score coupled with much tighter fold-to-fold spread indicates stronger and more stable generalization.
- **Option B (Correct):** Near-1.00 training accuracy paired with ~0.63 validation accuracy demonstrates severe overfitting to training folds.
- **Option C (Correct):** Keeping training and validation scores reasonably close and consistent across folds aligns directly with the lecture's selection criteria.
- **Option D (Incorrect):** A model scoring ~0.99–1.00 on training is overfitting, not underfitting.

</details>

---

### 52. Question

You are tuning a `RandomForestClassifier` on a dataset with 5 input features (`age`, `length_of_stay_days`, `num_prior_visits`, `num_medications`, `has_chronic_condition`). A colleague proposes setting `"max_features": [2, 3, 4, 5, 6]`.

What happens when `max_features=6` is passed to `RandomForestClassifier` on a 5-feature dataset in scikit-learn?

- [ ] **A.** In modern scikit-learn, passing an integer `max_features > n_features` (6 > 5) is invalid or clamps/errors depending on version (specifically raising `ValueError: max_features must be in (0, n_features]` in current versions), and logically makes no sense because only 5 features exist.
- [ ] **B.** `RandomForestClassifier` automatically synthesizes 1 extra PCA feature so every split considers 6 features.
- [ ] **C.** `GridSearchCV` skips the entire `RandomForestClassifier` training run and switches to `LogisticRegression`.
- [ ] **D.** `max_features=6` doubles the number of trees from `n_estimators` to `2 * n_estimators`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** You cannot consider 6 distinct features at a node split when `X` only has 5 columns; modern scikit-learn validates `max_features <= n_features_in_` (or caps at `n_features`), and logically the grid should stay within `[1..5]`.
- **Option B (Incorrect):** `RandomForestClassifier` never creates synthetic PCA features.
- **Option C (Incorrect):** `GridSearchCV` never substitutes another estimator class automatically.
- **Option D (Incorrect):** `max_features` never modifies `n_estimators`.

</details>

---

### 53. Question

Suppose a junior developer writes a `GridSearchCV` script using `DecisionTreeClassifier(random_state=42)` and passes:

```python
params = {
    "n_estimators": [10, 50, 100],
    "max_depth": [2, 3, 4],
    "min_samples_split": [2, 5]
}
```

What will happen when `grid_model.fit(X_train, y_train)` executes?

- [ ] **A.** It raises a `ValueError` because `n_estimators` is not a valid parameter for `DecisionTreeClassifier`.
- [ ] **B.** It silently ignores `n_estimators` and runs `3 × 2 = 6` combinations.
- [ ] **C.** It automatically upgrades `DecisionTreeClassifier` to `RandomForestClassifier`.
- [ ] **D.** It runs `3 × 3 × 2 = 18` combinations successfully using `n_estimators` trees per fold.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Scikit-learn calls `estimator.set_params(**candidate_params)`, which immediately raises `ValueError: Invalid parameter 'n_estimators' for estimator DecisionTreeClassifier(...)`.
- **Option B (Incorrect):** Scikit-learn strictly validates parameter keys and does not silently ignore invalid keys.
- **Option C (Incorrect):** Estimators are never auto-upgraded.
- **Option D (Incorrect):** `DecisionTreeClassifier` only builds one tree and rejects `n_estimators`.

</details>

---

### 54. Question

Consider a binary classification pipeline where `RandomForestClassifier(random_state=42)` is tuned using `GridSearchCV(..., cv=5)` on 32 training samples (`80%` of 40 rows).

Why is setting `random_state=42` on `RandomForestClassifier` important when comparing parameter combinations in `GridSearchCV`?

- [ ] **A.** It fixes the random bootstrap sampling and random feature subsampling (`max_features`) inside the forest so differences between grid candidates reflect hyperparameter changes rather than random seed luck.
- [ ] **B.** It guarantees that `StratifiedKFold` uses `n_splits=42`.
- [ ] **C.** It prevents `GridSearchCV` from refitting `best_estimator_` at the end.
- [ ] **D.** It removes `discharge_note_risk_flag` automatically during `.fit()`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Random Forest relies on randomness (bootstrapping and feature subsampling at each split). Fixing `random_state` makes each candidate reproducible and ensures fair comparisons across grid combinations.
- **Option B (Incorrect):** `random_state` on the estimator does not change `cv` fold counts.
- **Option C (Incorrect):** `refit=True` remains active regardless of `random_state`.
- **Option D (Incorrect):** `random_state` never drops columns from `X`.

</details>

---

### 55. Question

Suppose you run `GridSearchCV` with `cv=StratifiedKFold(n_splits=5, shuffle=True, random_state=42)` vs `cv=5` (plain integer) on a `RandomForestClassifier`.

What is the key behavioral difference between passing `cv=5` vs `cv=StratifiedKFold(n_splits=5, shuffle=True, random_state=42)`?

- [ ] **A.** `cv=5` performs unshuffled stratified 5-fold splitting (preserving original row order within each class), whereas the explicit `StratifiedKFold` shuffles rows reproducibly before forming stratified folds.
- [ ] **B.** `cv=5` uses plain unstratified `KFold`, whereas `StratifiedKFold` is stratified.
- [ ] **C.** `cv=5` runs 5 random train-test splits with replacement (bootstrapping), whereas `StratifiedKFold` uses disjoint folds.
- [ ] **D.** Only `cv=5` populates `grid_model.best_score_`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** For classifiers in scikit-learn, `cv=5` uses `StratifiedKFold(n_splits=5, shuffle=False)` by default. If rows are ordered (e.g., sorted by patient admission time or target), failing to set `shuffle=True` can create non-representative folds.
- **Option B (Incorrect):** For classifiers, integer `cv` already defaults to `StratifiedKFold`, not plain `KFold`.
- **Option C (Incorrect):** Both create disjoint validation folds without replacement.
- **Option D (Incorrect):** Both populate `best_score_` identically.

</details>

---

### 56. Question

During cross-validation on a hospital dataset sorted chronologically by admission date, a student runs `cross_val_score(pipe, X, y, cv=KFold(n_splits=5))` with `shuffle=False` (the default). Suppose the first 20% of rows all have `readmitted_30d = 0` and the last 20% mostly have `readmitted_30d = 1`.

What problem occurs in this unshuffled `KFold` setup?

- [ ] **A.** Some folds can have severely skewed or even single-class validation sets, causing wild fold-score swings or training errors if a training fold lacks a class.
- [ ] **B.** `KFold` automatically enables `shuffle=True` whenever rows are sorted.
- [ ] **C.** `StandardScaler` refuses to transform sorted DataFrames.
- [ ] **D.** `cross_val_score` automatically deletes `KFold` and runs `GridSearchCV`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Unshuffled `KFold` takes contiguous slices of the DataFrame; on ordered data, individual folds can receive heavily skewed or single-class distributions.
- **Option B (Incorrect):** `KFold` defaults to `shuffle=False` and never turns shuffling on automatically.
- **Option C (Incorrect):** `StandardScaler` has no awareness of row order.
- **Option D (Incorrect):** `cross_val_score` always uses the exact `cv` splitter passed to it.

</details>

---

### 57. Question

A team wants to build a predictive model for 30-day readmission using `patient_readmission.csv` (40 rows) and considers using `GridSearchCV` with `cv=10` vs `cv=5`.

What happens in each fold of `cv=10` when applied to `X_train` (32 rows from an 80/20 split)?

- [ ] **A.** Each validation fold has only 3 or 4 rows (`32 / 10`), meaning a single misclassified patient shifts that fold's accuracy by ~25%–33%.
- [ ] **B.** Each training fold uses ~28 or 29 rows instead of ~25 or 26 rows under `cv=5`.
- [ ] **C.** Total CV fits double compared to `cv=5` for the same `param_grid`.
- [ ] **D.** `cv=10` reduces the size of `X_test` from 8 rows to 4 rows.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Dividing 32 training rows into 10 folds gives 2 folds of 4 rows and 8 folds of 3 rows; one error in a 3-row validation fold shifts accuracy by 33.3%!
- **Option B (Correct):** With 10 folds, training folds contain `32 - 3 = 29` or `32 - 4 = 28` rows (90%), slightly more than `cv=5` (`25` or `26` rows, 80%).
- **Option C (Correct):** `60 candidates × 10 = 600` CV fits vs `60 × 5 = 300` CV fits.
- **Option D (Incorrect):** `X_test` (8 rows) was already separated before `GridSearchCV` and is untouched by `cv`.

</details>

---

### 58. Question

An engineer evaluates `LogisticRegression` across `C = [0.01, 0.1, 1, 10, 100]` using `cross_val_score` inside a manual loop, and then asks why anyone uses `GridSearchCV` instead of a simple `for` loop.

Which advantages does `GridSearchCV` offer over writing nested `for` loops manually?

- [ ] **A.** Cleaner handling of multi-hyperparameter Cartesian grids (e.g., 3 hyperparameters in `RandomForestClassifier` without 3 nested loops).
- [ ] **B.** Automatic tracking of `best_params_`, `best_score_`, and `cv_results_` (including per-fold means and standard deviations).
- [ ] **C.** Automatic refitting of `best_estimator_` on the entire training set `(X_train, y_train)` ready for `.predict(X_test)`.
- [ ] **D.** Automatic removal of leakage columns like `discharge_note_risk_flag`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `GridSearchCV` expands arbitrary multi-key `param_grid` dictionaries cleanly without manual nested loops.
- **Option B (Correct):** It records full `cv_results_` statistics (`mean_test_score`, `std_test_score`, ranks) and exposes `best_params_` and `best_score_`.
- **Option C (Correct):** By default (`refit=True`), `GridSearchCV` retrains the best parameter set on the whole `X_train` and exposes `.predict()` / `.score()` directly on `grid_model`.
- **Option D (Incorrect):** Neither a manual loop nor `GridSearchCV` detects or drops leakage columns automatically.

</details>

---

### 59. Question

Suppose a `GridSearchCV` run completes with `refit=False` instead of the default `refit=True`.

What happens if you immediately call `grid_model.predict(X_test)` or access `grid_model.best_estimator_` when `refit=False`?

- [ ] **A.** Scikit-learn raises an `AttributeError` / `NotFittedError` because no final estimator was refitted on the full training data.
- [ ] **B.** `grid_model.best_score_` and `grid_model.best_params_` are still available when `scoring` is single-metric.
- [ ] **C.** `grid_model.predict(X_test)` averages predictions across all 60 candidate models automatically.
- [ ] **D.** `GridSearchCV` silently switches `refit` back to `True` on the first `.predict()` call.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** Without `refit=True`, `GridSearchCV` does not fit a final estimator on `(X_train, y_train)`, so `best_estimator_` and `.predict()` are unavailable (`NotFittedError` / `AttributeError`).
- **Option B (Correct):** CV evaluation still runs, so `cv_results_`, `best_score_`, and `best_params_` are computed.
- **Option C (Incorrect):** `GridSearchCV` never ensembles all grid candidates for `.predict()`.
- **Option D (Incorrect):** `.predict()` never triggers refitting.

</details>

---

### 60. Question

You are reviewing an ML workflow for predicting customer churn next month. The dataset contains a column `account_cancellation_fee_charged`, which is populated only when a customer actually cancels their account.

How does this scenario parallel the `discharge_note_risk_flag` example from the lecture?

- [ ] **A.** Both are examples of data leakage where a feature is created at or after the target event occurs.
- [ ] **B.** Both features will artificially inflate CV accuracy close to 1.00 during development while failing in real-world forward prediction.
- [ ] **C.** Both features should be removed during Step 1 (Data Preparation) using domain knowledge before model training.
- [ ] **D.** Both features can be safely kept as long as `StandardScaler` is placed inside a `Pipeline`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Just like `discharge_note_risk_flag`, `account_cancellation_fee_charged` encodes information that does not exist prior to the outcome event.
- **Option B (Correct):** Both yield unrealistically high offline scores that collapse in production when predicting future events before fees/discharge flags exist.
- **Option C (Correct):** Domain knowledge identifies post-event leakage so it can be dropped during Data Preparation.
- **Option D (Incorrect):** `StandardScaler` only rescales values (`(x - μ) / σ`); it cannot eliminate target leakage.

</details>

---

### 61. Question

A modeler runs `GridSearchCV` on a `RandomForestClassifier` with `param_grid = {"n_estimators": [50, 100, 150, 200], "max_depth": [3, 4, 5, 6, 7], "max_features": [4, 5, 6, 7]}` on a dataset with 12 features and 5,000 rows, using `cv=5`.

Which modifications would make this grid search take significantly LONGER to finish?

- [ ] **A.** Increasing `cv` from `5` to `10`
- [ ] **B.** Adding `"min_samples_leaf": [1, 2, 5]` to `param_grid`
- [ ] **C.** Changing `n_jobs=-1` to `n_jobs=1` on an 8-core machine
- [ ] **D.** Setting `verbose=1` instead of `verbose=0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Doubling `cv` from 5 to 10 doubles CV fits from 400 to 800 (and each training fold is slightly larger: 90% vs 80%).
- **Option B (Correct):** Adding a 3-value list multiplies grid combinations by 3 (`80 × 3 = 240` candidates, `1,200` fits).
- **Option C (Correct):** Running sequentially on 1 core (`n_jobs=1`) instead of parallelizing across 8 cores (`n_jobs=-1`) dramatically increases wall-clock runtime.
- **Option D (Incorrect):** `verbose=1` only prints lightweight progress lines and has negligible impact on runtime.

</details>

---

### 62. Question

A student checks `grid_model.cv_results_` after running `GridSearchCV` on 60 parameter combinations with `cv=5`.

Which information is stored inside `grid_model.cv_results_`?

- [ ] **A.** Per-candidate mean validation scores (`mean_test_score`) and standard deviations across folds (`std_test_score`).
- [ ] **B.** Individual fold validation scores (`split0_test_score` through `split4_test_score`).
- [ ] **C.** Rank of each candidate (`rank_test_score`) and hyperparameter dictionaries (`params`).
- [ ] **D.** Predictions on the unseen holdout set `X_test`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `cv_results_` stores `mean_test_score` and `std_test_score` (length 60 arrays), letting you inspect both mean accuracy and consistency across folds.
- **Option B (Correct):** With `cv=5`, `cv_results_` contains `split0_test_score` through `split4_test_score`.
- **Option C (Correct):** `cv_results_` records `rank_test_score` and `params` for every evaluated candidate.
- **Option D (Incorrect):** `GridSearchCV.fit(X_train, y_train)` never sees `X_test`, so `cv_results_` contains nothing from `X_test`.

</details>

---

### 63. Question

In `GridSearchCV`, two hyperparameter combinations happen to achieve the exact same `mean_test_score` (for example, `0.7857`).

How does `GridSearchCV` decide `best_params_` and `best_index_` when there is an exact tie in `mean_test_score`?

- [ ] **A.** It picks the first candidate encountered in `cv_results_` that achieves the maximum `mean_test_score` (rank 1).
- [ ] **B.** It automatically picks the candidate with the lowest `std_test_score`.
- [ ] **C.** It raises a `TieBreakError` and aborts `fit()`.
- [ ] **D.** It evaluates `X_test` to break the tie.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Scikit-learn's `GridSearchCV` selects the first index achieving `rank_test_score == 1` (`np.argmin(rank_test_score)`), which is why manually inspecting `cv_results_` for lower `std_test_score` or lower model complexity (like `C=1` vs `C=100`) is good practice.
- **Option B (Incorrect):** `GridSearchCV` does not automatically break ties by `std_test_score`; the practitioner inspects std dev as recommended in the lecture.
- **Option C (Incorrect):** No error is raised on ties.
- **Option D (Incorrect):** `GridSearchCV` never accesses `X_test` during `.fit()`.

</details>

---

### 64. Question

An engineer builds a `Pipeline` with `StandardScaler()` and `RandomForestClassifier(random_state=42)` vs a `RandomForestClassifier(random_state=42)` without scaling.

Why did the notebook use `Pipeline([("scaler", StandardScaler()), ("model", LogisticRegression(...))])` for Logistic Regression, while passing `RandomForestClassifier` directly without a scaler to `GridSearchCV`?

- [ ] **A.** Tree-based models like `RandomForestClassifier` split on feature thresholds and are invariant to monotonic feature scaling, whereas `LogisticRegression` depends on feature magnitudes via weights and L2 penalty `C`.
- [ ] **B.** `RandomForestClassifier` crashes if inputs have mean 0 and variance 1.
- [ ] **C.** `GridSearchCV` does not support `Pipeline` objects as its `estimator`.
- [ ] **D.** `StandardScaler` only works when `n_splits=5` is passed to `StratifiedKFold`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Decision trees and Random Forests are scale-invariant (threshold splits order values identically before and after standardization), whereas linear/regularized models like `LogisticRegression` require scaling for balanced regularization and smooth optimization.
- **Option B (Incorrect):** `RandomForestClassifier` accepts standardized features without error; scaling simply does not change its splits.
- **Option C (Incorrect):** `GridSearchCV` works seamlessly with `Pipeline` estimators (using `step__param` syntax).
- **Option D (Incorrect):** `StandardScaler` is independent of CV fold count.

</details>

---

### 65. Question

Suppose a practitioner reports:
"Using `StratifiedKFold(n_splits=5)` on `patient_readmission.csv`, my `LogisticRegression` pipeline achieved `mean = 0.975`. Then I dropped `discharge_note_risk_flag` and accuracy dropped to `0.725`, so I put `discharge_note_risk_flag` back in because 0.975 is better."

Why is putting `discharge_note_risk_flag` back in a critical engineering mistake?

- [ ] **A.** The `0.975` score is an illusion caused by target/post-event leakage; in real-world deployment, the model will fail when that discharge flag is absent or invalid at prediction time.
- [ ] **B.** `0.725` reflects realistic predictive signal from genuine pre-prediction clinical features (`age`, `length_of_stay_days`, `num_prior_visits`, `num_medications`, `has_chronic_condition`).
- [ ] **C.** Comparing `0.975` vs `0.725` proved the feature was leaking target information rather than improving real generalization.
- [ ] **D.** Leaving `discharge_note_risk_flag` out increases the number of CV folds from 5 to 6.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Optimizing offline CV accuracy by keeping a leakage variable creates a broken production model.
- **Option B (Correct):** The `0.725` score represents honest performance on clean features (`X_clean`).
- **Option C (Correct):** The massive jump from `0.725` to `0.975` upon adding one post-event assessment flag is the textbook diagnostic signature of data leakage shown in Cell 23.
- **Option D (Incorrect):** Removing a column changes `X.shape[1]`, not `n_splits`.

</details>

---

### 66. Question

Look at the notebook's `C` tuning loop (Cell 6):
- `C=0.01`: `0.650`
- `C=0.1`: `0.700`
- `C=1`: `0.725`
- `C=10`: `0.675`
- `C=100`: `0.725`

Why might increasing `C` from `1` to `10` slightly LOWER CV accuracy (`0.725` -> `0.675`) on this 40-row dataset?

- [ ] **A.** Weakening regularization (`C=10`) lets the model fit noise in small training folds, slightly hurting validation accuracy on some folds.
- [ ] **B.** `C=10` disables `LogisticRegression` intercept fitting.
- [ ] **C.** Increasing `C` forces `StratifiedKFold` to switch to `KFold`.
- [ ] **D.** `C=10` restricts `max_iter` to 10 iterations.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Higher `C` reduces regularization penalty, allowing larger coefficients that can slightly overfit a small 40-row dataset (where each misclassified patient changes overall CV accuracy by `1/40 = 0.025`).
- **Option B (Incorrect):** `fit_intercept=True` remains enabled regardless of `C`.
- **Option C (Incorrect):** `C` has no effect on `skf`.
- **Option D (Incorrect):** `max_iter=1000` is unchanged by `C`.

</details>

---

### 67. Question

A team wants to use `GridSearchCV` to find whether `RandomForestClassifier`, `DecisionTreeClassifier`, or `LogisticRegression` works best on `X_train, y_train`.

Which statement about `GridSearchCV` and model comparison is accurate?

- [ ] **A.** You can evaluate each estimator with its own `GridSearchCV` (using its own valid `param_grid`) under the exact same CV splits and scoring metric, or pass a list of grids with a `Pipeline` whose `"model"` step is swapped.
- [ ] **B.** Passing `estimator=[RandomForestClassifier(), LogisticRegression()]` directly as a Python list into `GridSearchCV` is valid syntax.
- [ ] **C.** `DecisionTreeClassifier` can share the exact same `param_grid` (`n_estimators`, `max_depth`, `max_features`) as `RandomForestClassifier`.
- [ ] **D.** Comparing `GridSearchCV` `best_score_` across models requires using a different `scoring` metric for each model.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Running separate `GridSearchCV` instances with identical `cv` and `scoring`—or using a `Pipeline` with a list of parameter-grid dicts specifying `model: [est1, est2]`—are both valid ways to compare model families fairly.
- **Option B (Incorrect):** `GridSearchCV`'s `estimator` argument must be a single scikit-learn estimator instance, not a list.
- **Option C (Incorrect):** `DecisionTreeClassifier` does not accept `n_estimators`.
- **Option D (Incorrect):** Fair comparison requires using the *same* scoring metric and CV folds across models.

</details>

---

### 68. Question

Suppose a dataset has 2,000,000 rows, and running 5-fold `GridSearchCV` over 80 hyperparameter combinations takes too long.

Which practical consideration from `video_summary.md` directly addresses how large datasets differ from small datasets in model selection?

- [ ] **A.** Large datasets can support separate fixed training, validation, and test sets instead of running full K-Fold CV across massive parameter grids.
- [ ] **B.** Large datasets require reducing `n_estimators` to `1` so `RandomForestClassifier` acts like a linear model.
- [ ] **C.** On large datasets, `GridSearchCV` automatically switches to `cv=1`.
- [ ] **D.** Large datasets eliminate the possibility of post-event data leakage.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `video_summary.md` explicitly notes: "Large datasets can support separate training, validation, and test sets." When millions of rows are available, a dedicated validation split can have plenty of statistical power without `k`-fold repetition.
- **Option B (Incorrect):** The lecture notes the opposite—more observations allow testing *larger* numbers of estimators.
- **Option C (Incorrect):** `GridSearchCV` does not allow `cv=1` (minimum is 2).
- **Option D (Incorrect):** Data leakage can affect datasets of any size.

</details>

---

### 69. Question

An analyst runs `GridSearchCV` with `scoring="accuracy"` and gets `best_score_ = 0.7857`. Next, they evaluate on a holdout test set and get `grid_model.score(X_test, y_test) = 0.625`.

Which factors can explain why `0.625` on `X_test` is lower than `0.7857` from CV?

- [ ] **A.** With only 8 rows in `X_test` (`test_size=0.2` of 40), getting 5 vs 6 correct flips accuracy from `0.625` to `0.750` (high test-set sampling variance).
- [ ] **B.** The best CV hyperparameters may have slightly overfit the 32-row training folds (`max_depth=4` on 32 samples).
- [ ] **C.** `best_score_` was selected as the maximum across many candidate combinations (`optimistic selection bias`).
- [ ] **D.** `grid_model.score(X_test, y_test)` actually computes `1 - accuracy`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** On 8 test rows, each individual sample accounts for `1/8 = 0.125` (12.5%) accuracy, making a single prediction swing `0.625` vs `0.750`.
- **Option B (Correct):** Deep trees on 32 training rows can overfit slightly to `X_train` despite CV tuning.
- **Option C (Correct):** Taking the max across 60+ grid candidates introduces mild selection optimism in `best_score_`.
- **Option D (Incorrect):** `grid_model.score(X_test, y_test)` computes accuracy (`5/8 = 0.625`), not `1 - accuracy`.

</details>

---

### 70. Question

In Cell 0 of the notebook, an engineer tests `random_state` values `[0, 1, 42, 7, 99]` in a loop with `train_test_split(..., test_size=0.25, random_state=rs, stratify=y)`.

Why did the instructor place this loop BEFORE introducing `cross_val_score` and `StratifiedKFold`?

- [ ] **A.** To demonstrate empirically that a single `train_test_split` yields unstable test accuracies that fluctuate depending on the random seed (`random_state`), motivating multi-fold cross-validation.
- [ ] **B.** To prove that `random_state=42` always produces the highest accuracy in scikit-learn.
- [ ] **C.** To show that `StandardScaler` fails when `random_state=99`.
- [ ] **D.** To tune `random_state` as a production hyperparameter inside `GridSearchCV`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Varying `random_state` across `[0, 1, 42, 7, 99]` shows how much single-split accuracy bounces around on 10 test samples, motivating `StratifiedKFold` + `cross_val_score` in Cell 3.
- **Option B (Incorrect):** `42` is just an arbitrary convention, not guaranteed to yield the highest score.
- **Option C (Incorrect):** `StandardScaler` does not depend on `random_state`.
- **Option D (Incorrect):** `random_state` of a split must never be tuned as a model hyperparameter!

</details>

---

### 71. Question

Examine Cell 0 and Cell 2 of `24.1 - Clustering, Model Selection & Explainability.ipynb`:

```python
# Cell 0
df = pd.read_csv("patient_readmission.csv")
# Output: FileNotFoundError: [Errno 2] No such file or directory: 'patient_readmission.csv'

# Cell 2
df = pd.read_csv("patient_readmission.csv")
print(df.head())
print(df.shape)
print(df["readmitted_30d"].value_counts())
```

Based on the notebook cells and outputs, which facts about `patient_readmission.csv` are directly observed?

- [ ] **A.** The dataset contains 40 rows and 8 columns (`(40, 8)`).
- [ ] **B.** The target `readmitted_30d` has 21 samples of class `1` and 19 samples of class `0`.
- [ ] **C.** Cell 0 initially failed with `FileNotFoundError` before the CSV was placed in the working directory, after which Cell 1 (`len(yte) -> 10`) and Cell 2 succeeded.
- [ ] **D.** The dataset has 100 rows and missing `NaN` values in `age`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Cell 2 explicitly outputs `(40, 8)` for `df.shape`.
- **Option B (Correct):** Cell 2 outputs `readmitted_30d`: `1 -> 21`, `0 -> 19`.
- **Option C (Correct):** Cell 0 output shows `FileNotFoundError` from an earlier run, while Cell 1 (`len(yte) -> 10`) and Cell 2 (`(40, 8)`) reflect the subsequent successful run after loading the CSV.
- **Option D (Incorrect):** The shape is `(40, 8)`, not 100 rows, and no `NaN`s are shown in `age`.

</details>

---

### 72. Question

Inspect Cell 3 of the notebook:

```python
X = df[["age", "length_of_stay_days", "num_prior_visits", "num_medications", "has_chronic_condition"]]
y = df["readmitted_30d"]

pipe = Pipeline([("scaler", StandardScaler()), ("model", LogisticRegression(max_iter=1000))])
skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)

scores = cross_val_score(pipe, X, y, cv=skf, scoring="accuracy")
print("Fold scores:", scores)
print("Mean accuracy:", scores.mean())
print("Std deviation:", scores.std())
```

```rust
Fold scores: [0.5   0.75  0.875 0.625 0.875]
Mean accuracy: 0.725
Std deviation: 0.1457737973711325
```

Which statements accurately trace Cell 3's execution?

- [ ] **A.** `X` has shape `(40, 5)`, excluding `patient_id`, `discharge_note_risk_flag`, and `readmitted_30d`.
- [ ] **B.** Each of the 5 validation folds contains `8` samples (`0.5 = 4/8`, `0.75 = 6/8`, `0.875 = 7/8`, `0.625 = 5/8`).
- [ ] **C.** `scores.std()` computes the population standard deviation (`ddof=0`) of the 5 fold scores.
- [ ] **D.** The model achieved 100% accuracy in fold 0 because `0.5` is the minimum error rate.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Five columns are selected out of the 8 columns in `df`.
- **Option B (Correct):** `40 / 5 = 8` samples per fold, and every fold score is an exact multiple of `1/8 = 0.125`: `4/8=0.5`, `6/8=0.75`, `7/8=0.875`, `5/8=0.625`, `7/8=0.875`.
- **Option C (Correct):** NumPy's `.std()` uses `ddof=0` by default, giving `0.1457737973711325`.
- **Option D (Incorrect):** `scores` holds accuracy (`0.5` = 4 out of 8 correct in fold 0), not error rate.

</details>

---

### 73. Question

Inspect Cell 5 of the notebook:

```python
kf = KFold(n_splits=5, shuffle=True, random_state=42)
print("Plain KFold - test class balance per fold:")
for i, (train_idx, test_idx) in enumerate(kf.split(X, y)):
    print(f"  fold {i}:", y.iloc[test_idx].value_counts().to_dict())

print("StratifiedKFold - test class balance per fold:")
for i, (train_idx, test_idx) in enumerate(skf.split(X, y)):
    print(f"  fold {i}:", y.iloc[test_idx].value_counts().to_dict())
```

```rust
Plain KFold - test class balance per fold:
  fold 0: {1: 6, 0: 2}
  fold 1: {1: 4, 0: 4}
  fold 2: {0: 5, 1: 3}
  fold 3: {0: 5, 1: 3}
  fold 4: {1: 5, 0: 3}
StratifiedKFold - test class balance per fold:
  fold 0: {1: 5, 0: 3}
  fold 1: {0: 4, 1: 4}
  fold 2: {0: 4, 1: 4}
  fold 3: {0: 4, 1: 4}
  fold 4: {0: 4, 1: 4}
```

What exact insight does Cell 5's printed output demonstrate?

- [ ] **A.** Plain `KFold` produces an imbalanced fold 0 (`6` positives vs `2` negatives, 75% vs 25%), whereas `StratifiedKFold` keeps every fold at `{1: 4, 0: 4}` except fold 0 (`{1: 5, 0: 3}`) because `21` total positives cannot divide evenly by `5`.
- [ ] **B.** Plain `KFold` drops 2 rows from fold 0 so only 6 rows remain.
- [ ] **C.** `StratifiedKFold` puts all `21` positive samples into fold 0.
- [ ] **D.** Both `KFold` and `StratifiedKFold` produce identical fold counts of 8 rows per fold, differing only in class balance across folds.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, D**

#### Explanations:
- **Option A (Correct):** Total positives = `21` (`4×5 + 1`), total negatives = `19` (`4×4 + 3`). `StratifiedKFold` distributes the 1 extra positive to fold 0 (`{1: 5, 0: 3}`) and balances folds 1–4 (`{0: 4, 1: 4}`), whereas plain `KFold` gives fold 0 `{1: 6, 0: 2}`.
- **Option B (Incorrect):** Fold 0 in plain `KFold` has `6 + 2 = 8` rows.
- **Option C (Incorrect):** `StratifiedKFold` distributes positives as `5 + 4 + 4 + 4 + 4 = 21` across the 5 folds.
- **Option D (Correct):** Every fold has `8` rows in both splitters; only the per-fold class distribution differs.

</details>

---

### 74. Question

Look closely at the code in Cell 8, Cell 15, Cell 16, and Cell 17 of the notebook:

```python
# Cell 8
params = {
    "n_estimators":[5,10,15,20,25],
    "max_depth" :[ 2,3,4,5],
    "max_features": [2,3,4]
}
# Cell 16 output:
# Fitting 5 folds for each of 60 candidates, totalling 300 fits
# ... param_grid={'max_depth': [2, 3, 4, 5], 'max_features': [2, 3, 4], 'n_estimators': [5, 10, 15, 20, 25]}

# Cell 17:
grid_model.best_estimator_
# Output:
# RandomForestClassifier(max_depth=4, max_features=4, n_estimators=50, random_state=42)
```

Why does Cell 17 display `n_estimators=50` even though Cell 8 and Cell 16 show `'n_estimators': [5, 10, 15, 20, 25]`?

- [ ] **A.** In Jupyter notebooks, Cell 17's saved output is stale from an earlier execution when `n_estimators=50` was in `params`, before Cell 8 was edited and re-run through Cell 16 without re-running Cell 17.
- [ ] **B.** `GridSearchCV` automatically doubles `n_estimators=25` to `50` during `best_estimator_` refitting.
- [ ] **C.** `RandomForestClassifier` defaults `n_estimators` to `50` whenever `max_depth=4`.
- [ ] **D.** `n_jobs=-1` sums `n_estimators=25` across two CPU cores to get `50`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In Jupyter, cells can be edited and partially re-executed out of order. Cell 16 ran with `[5, 10, 15, 20, 25]` (`60` candidates, `300` fits), whereas Cell 17's output (`n_estimators=50`) remained cached from an earlier run before `params` was changed!
- **Option B (Incorrect):** `GridSearchCV` refits using the exact parameter value from `param_grid`; it never doubles `n_estimators`.
- **Option C (Incorrect):** `RandomForestClassifier`'s default `n_estimators` is `100`, not `50`.
- **Option D (Incorrect):** `n_jobs=-1` never alters hyperparameter values.

</details>

---

### 75. Question

Trace Cell 9 through Cell 21 of the notebook:

```python
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size = 0.2, random_state = 42)
model = RandomForestClassifier( random_state=42)
grid_model = GridSearchCV(estimator=model, param_grid=params, cv=5, scoring="accuracy", verbose=1, n_jobs=-1)
grid_model.fit(X_train, y_train)
y_pred = grid_model.predict(X_test)
grid_model.score(X_test, y_test)
```

```rust
Cell 20 (y_pred): array([1, 0, 0, 0, 1, 0, 1, 0])
Cell 21 (score):  0.625
```

Which statements are strictly true about `y_pred` and `grid_model.score(X_test, y_test)`?

- [ ] **A.** `y_pred` has length 8, matching `len(X_test)` (`20%` of `40` rows).
- [ ] **B.** `grid_model` predicted class `1` for 3 test patients and class `0` for 5 test patients.
- [ ] **C.** Exactly `5` out of `8` predictions in `y_pred` matched `y_test` (`5 / 8 = 0.625`).
- [ ] **D.** `grid_model.score(X_test, y_test)` refits `RandomForestClassifier` on `X_test` before computing `0.625`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `40 × 0.2 = 8` test rows, and `y_pred` has 8 elements.
- **Option B (Correct):** Counting elements in `array([1, 0, 0, 0, 1, 0, 1, 0])` gives three `1`s and five `0`s.
- **Option C (Correct):** `0.625 × 8 = 5.0`, so 5 out of 8 test predictions were correct.
- **Option D (Incorrect):** `.score()` only calls `.predict(X_test)` and compares against `y_test`; it never refits on `X_test`.

</details>

---
### 76. Question

Examine Cell 23 of the notebook:

```python
X_leak = df[["age", "length_of_stay_days", "num_prior_visits",
             "num_medications", "has_chronic_condition", "discharge_note_risk_flag"]]
X_clean = df[["age", "length_of_stay_days", "num_prior_visits",
              "num_medications", "has_chronic_condition"]]
y = df["readmitted_30d"]

scores_leak = cross_val_score(pipe, X_leak, y, cv=skf, scoring="accuracy")
scores_clean = cross_val_score(pipe, X_clean, y, cv=skf, scoring="accuracy")

print("WITH leakage feature    - fold scores:", scores_leak.round(3), "mean:", round(scores_leak.mean(), 3))
print("WITHOUT leakage feature - fold scores:", scores_clean.round(3), "mean:", round(scores_clean.mean(), 3))
```

```rust
WITH leakage feature    - fold scores: [1.    1.    1.    0.875 1.   ] mean: 0.975
WITHOUT leakage feature - fold scores: [0.5   0.75  0.875 0.625 0.875] mean: 0.725
```

Which conclusions follow directly from Cell 23's output?

- [ ] **A.** Adding the single column `discharge_note_risk_flag` jumps mean 5-fold CV accuracy by `0.250` (`+25.0` percentage points), from `0.725` to `0.975`.
- [ ] **B.** In `scores_leak`, 4 out of 5 folds achieved `1.0` (`8/8` correct) and only 1 fold had a single error (`7/8 = 0.875`).
- [ ] **C.** `scores_clean` matches Cell 3's exact fold scores (`[0.5, 0.75, 0.875, 0.625, 0.875]`) because `X_clean`, `pipe`, and `skf` are identical.
- [ ] **D.** `discharge_note_risk_flag` reduced the number of folds evaluated by `cross_val_score` from 5 to 4.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `0.975 - 0.725 = 0.250` (+25 percentage points) from adding one post-event leakage column.
- **Option B (Correct):** Four folds scored `1.0` (`8/8`), and fold 3 scored `0.875` (`7/8`), totaling `39/40 = 0.975` overall accuracy across all 40 out-of-fold predictions.
- **Option C (Correct):** `X_clean` uses the exact same 5 columns and deterministic `skf` (`random_state=42`) as Cell 3.
- **Option D (Incorrect):** All 5 folds ran in both calls.

</details>

---

### 77. Question

Inspect Cell 24 of the notebook:

```python
Xtr_leak, Xte_leak, ytr, yte = train_test_split(X_leak, y, test_size=0.25, random_state=42, stratify=y)
pipe.fit(Xtr_leak, ytr)
print("Single split WITH leak - test accuracy:", pipe.score(Xte_leak, yte))

Xtr_clean, Xte_clean, ytr2, yte2 = train_test_split(X_clean, y, test_size=0.25, random_state=42, stratify=y)
pipe.fit(Xtr_clean, ytr2)
print("Single split WITHOUT leak - test accuracy:", pipe.score(Xte_clean, yte2))
```

```rust
Single split WITH leak - test accuracy: 1.0
Single split WITHOUT leak - test accuracy: 0.8
```

Why does the single split WITHOUT leak give `0.8` here while Cell 23's 5-fold CV WITHOUT leak gave `0.725`?

- [ ] **A.** The single split evaluates only one fixed subset of `10` test rows (`8/10 = 0.8`), which happened to be slightly easier than the average across all `40` rows (`29/40 = 0.725`) in 5-fold CV.
- [ ] **B.** `pipe.fit(Xtr_clean, ytr2)` retained the learned weights from `Xtr_leak` because `pipe` was reused.
- [ ] **C.** `stratify=y` increases accuracy automatically compared to `StratifiedKFold`.
- [ ] **D.** `test_size=0.25` removes 25% of the features from `X_clean`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** On 10 test samples (`40 × 0.25 = 10`), `8/10 = 0.8` reflects one random draw (`random_state=42`), whereas 5-fold CV averages across all 40 samples (`(4+6+7+5+7)/40 = 29/40 = 0.725`).
- **Option B (Incorrect):** Calling `pipe.fit()` always re-initializes and overwrites previous scaler statistics and logistic regression weights.
- **Option C (Incorrect):** Both `train_test_split(..., stratify=y)` and `StratifiedKFold` stratify by `y`; neither intrinsically increases accuracy.
- **Option D (Incorrect):** `test_size=0.25` partitions rows (samples), never columns (features).

</details>

---

### 78. Question

Inspect Cell 2's printed DataFrame preview from `patient_readmission.csv`:

```rust
   patient_id  age  length_of_stay_days  num_prior_visits  num_medications  \
0        7001   79                   14                 4                8   
1        7002   46                    3                 6                9   
2        7003   79                    5                 1                2   
3        7004   27                   10                 3                8   
4        7005   42                   10                 0                9   

   has_chronic_condition  discharge_note_risk_flag  readmitted_30d  
0                      1                         1               1  
1                      0                         0               0  
2                      1                         0               0  
3                      0                         1               1  
4                      1                         1               1  
```

In these first 5 rows of `df`, how many patients have `discharge_note_risk_flag == readmitted_30d`?

- [ ] **A.** 3 out of 5
- [ ] **B.** 4 out of 5
- [ ] **C.** 5 out of 5
- [ ] **D.** 2 out of 5

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Checking all 5 rows shows zero mismatches.
- **Option B (Incorrect):** Every single one of rows 0–4 matches.
- **Option C (Correct):** Row 0 (`1==1`), Row 1 (`0==0`), Row 2 (`0==0`), Row 3 (`1==1`), and Row 4 (`1==1`) all match—5 out of 5, vividly illustrating why `discharge_note_risk_flag` acts as near-perfect target leakage!
- **Option D (Incorrect):** All 5 rows match (`1, 0, 0, 1, 1`).

</details>

---

### 79. Question

Inspect Cell 6 of the notebook:

```python
for c in [0.01, 0.1, 1, 10, 100]:
    manual_pipe = Pipeline([("scaler", StandardScaler()), ("model", LogisticRegression(C=c, max_iter=1000))])
    manual_scores = cross_val_score(manual_pipe, X, y, cv=skf, scoring="accuracy")
    print(f"C={c}: mean CV accuracy = {manual_scores.mean():.3f}")
```

Why does Cell 6 create a fresh `manual_pipe` inside each iteration of the `for` loop instead of reusing `pipe` without updating `C`?

- [ ] **A.** Each iteration needs a `LogisticRegression` configured with that iteration's `C=c` value (`0.01`, `0.1`, `1`, `10`, `100`).
- [ ] **B.** `cross_val_score` deletes the `Pipeline` object from memory after each call.
- [ ] **C.** `StandardScaler()` raises an error if passed to `cross_val_score` more than once.
- [ ] **D.** `skf` changes `n_splits` unless `manual_pipe` is re-instantiated.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Instantiating `manual_pipe` with `LogisticRegression(C=c, max_iter=1000)` cleanly tests each candidate `C` value across the same `skf` folds.
- **Option B (Incorrect):** `cross_val_score` clones the estimator internally and never deletes the user's object.
- **Option C (Incorrect):** `StandardScaler` can be reused across any number of `cross_val_score` calls.
- **Option D (Incorrect):** `skf` has fixed `n_splits=5` independent of `manual_pipe`.

</details>

---

### 80. Question

Look at Cell 0 of the notebook:

```python
pipe = Pipeline(steps = [("scaler", StandardScaler()), ("model", LogisticRegression(max_iter=1000))])

for rs in [0, 1, 42, 7, 99]:
    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.25, random_state=rs, stratify=y)
    pipe.fit(Xtr, ytr)
    print("random_state:", rs, "-> test accuracy:", round(pipe.score(Xte, yte), 3))
```

What does `pipe.score(Xte, yte)` execute internally on `Xte` and `yte`?

- [ ] **A.** It transforms `Xte` using the `StandardScaler` already fitted on `Xtr` (never refitting the scaler on `Xte`), passes the scaled array to `model.predict()`, and computes accuracy against `yte`.
- [ ] **B.** It calls `StandardScaler.fit_transform(Xte)` separately on `Xte` before predicting.
- [ ] **C.** It runs 5-fold cross-validation on `(Xte, yte)`.
- [ ] **D.** It returns the log-loss instead of accuracy.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** During `pipe.score(Xte, yte)`, scikit-learn calls `.transform(Xte)` on all intermediate transformers (`StandardScaler`) using parameters learned from `Xtr`, then calls `.score()` on the final estimator (`LogisticRegression`), which computes classification accuracy.
- **Option B (Incorrect):** Refitting `StandardScaler` on `Xte` would be test leakage and break feature alignment; `Pipeline.score` only calls `.transform()`.
- **Option C (Incorrect):** `.score()` evaluates directly on `(Xte, yte)` without CV.
- **Option D (Incorrect):** `LogisticRegression.score()` returns mean accuracy.

</details>

---

### 81. Question

Consider Cells 10, 11, and 12 of the notebook:

```python
# Cell 10
model = RandomForestClassifier( random_state=42)
# Cell 11
model2 = LogisticRegression()
# Cell 12
model3 = DecisionTreeClassifier(random_state=42)
```

If a user replaces `estimator = model` in Cell 15 (`GridSearchCV`) with `estimator = model2` while keeping Cell 8's `params` unchanged, what occurs upon calling `.fit(X_train, y_train)`?

```python
params = {
    "n_estimators":[5,10,15,20,25],
    "max_depth" :[ 2,3,4,5],
    "max_features": [2,3,4]
}
```

- [ ] **A.** `GridSearchCV.fit()` immediately raises `ValueError` because `max_depth`, `max_features`, and `n_estimators` are not parameters of `LogisticRegression`.
- [ ] **B.** `GridSearchCV` skips invalid keys and fits `LogisticRegression` with default `C=1.0`.
- [ ] **C.** `LogisticRegression` interprets `n_estimators` as `max_iter`.
- [ ] **D.** `GridSearchCV` fits 60 `RandomForestClassifier` models anyway.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `LogisticRegression` does not have `n_estimators`, `max_depth`, or `max_features` attributes/parameters, so `set_params()` raises `ValueError`.
- **Option B (Incorrect):** `GridSearchCV` never silently ignores unrecognized keys in `param_grid`.
- **Option C (Incorrect):** Scikit-learn does not alias `n_estimators` to `max_iter`.
- **Option D (Incorrect):** `GridSearchCV` only fits the estimator passed to `estimator=`.

</details>

---

### 82. Question

Inspect Cell 15 and Cell 16 of the notebook:

```python
grid_model = GridSearchCV( estimator = model,
                          param_grid = params,
                           cv = 5 ,
                           scoring = "accuracy",
                           verbose = 1,
                           n_jobs = -1
                           )
grid_model.fit(X_train, y_train)
```

Why does Cell 16 print `Fitting 5 folds for each of 60 candidates, totalling 300 fits`?

- [ ] **A.** `len(params["n_estimators"]) × len(params["max_depth"]) × len(params["max_features"]) = 5 × 4 × 3 = 60` candidates, and `60 × 5 folds = 300` CV fits.
- [ ] **B.** `X_train` has 300 rows and `cv=5` runs 60 epochs per row.
- [ ] **C.** `RandomForestClassifier` defaults to 300 trees when `n_jobs=-1`.
- [ ] **D.** `GridSearchCV` runs 50 iterations of random search across 6 folds.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `5 × 4 × 3 = 60` parameter combinations multiplied by `cv = 5` folds yields `300` CV fits.
- **Option B (Incorrect):** `X_train` has `32` rows (`80%` of `40`), not 300.
- **Option C (Incorrect):** `RandomForestClassifier` default `n_estimators` is `100`, and `params` specifies `[5, 10, 15, 20, 25]`.
- **Option D (Incorrect):** `GridSearchCV` performs exhaustive grid search, not random search.

</details>

---

### 83. Question

Suppose in Cell 15, you change `cv = 5` to `cv = KFold(n_splits=5, shuffle=True, random_state=42)` and keep `params` (`60` candidates).

Which attribute or behavior changes compared to `cv = 5`?

- [ ] **A.** The folds become unstratified (plain `KFold`) and shuffled with `random_state=42`, whereas `cv=5` uses unshuffled `StratifiedKFold(n_splits=5)`.
- [ ] **B.** Total CV fits change from 300 to 600.
- [ ] **C.** `grid_model.best_params_` becomes unavailable.
- [ ] **D.** `n_jobs=-1` is disabled when passing a splitter object to `cv`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** For classifiers, integer `cv=5` uses `StratifiedKFold(n_splits=5, shuffle=False)`, whereas `KFold(n_splits=5, shuffle=True, random_state=42)` shuffles data without class stratification.
- **Option B (Incorrect):** Both have 5 folds, so `60 × 5 = 300` CV fits remain identical.
- **Option C (Incorrect):** `best_params_` works identically with any CV splitter.
- **Option D (Incorrect):** `n_jobs=-1` works identically with splitter objects.

</details>

---

### 84. Question

Examine the `RandomForestClassifier` import and usage in Cell 0 and Cell 10, and `best_score_` in Cell 18:

```python
grid_model.best_score_
# Output: np.float64(0.7857142857142857)
```

What does `grid_model.best_score_` represent in scikit-learn?

- [ ] **A.** The highest mean cross-validated `"accuracy"` across all candidate hyperparameter combinations evaluated on `(X_train, y_train)`.
- [ ] **B.** The accuracy of `best_estimator_` on `(X_train, y_train)` after refitting.
- [ ] **C.** The accuracy of `best_estimator_` on `(X_test, y_test)`.
- [ ] **D.** The standard deviation of fold scores for the winning combination.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `best_score_` is defined as the mean cross-validated score (`cv_results_["mean_test_score"]`) of the `best_estimator_` on the training CV splits.
- **Option B (Incorrect):** Training score on full `X_train` is obtained via `grid_model.score(X_train, y_train)` (or `return_train_score=True` in `cv_results_`), not `best_score_`.
- **Option C (Incorrect):** Test accuracy is `grid_model.score(X_test, y_test)` (which was `0.625` in Cell 21).
- **Option D (Incorrect):** Fold standard deviation is stored in `cv_results_["std_test_score"]`, not `best_score_`.

</details>

---

### 85. Question

Suppose a student passes `return_train_score=True` to `GridSearchCV` so they can check the lecture's criterion: *"Training and validation scores should be close (avoiding overfitting or underfitting)."*

Which keys in `grid_model.cv_results_` become available ONLY when `return_train_score=True` (since it defaults to `False`)?

- [ ] **A.** `mean_train_score`
- [ ] **B.** `std_train_score`
- [ ] **C.** `mean_test_score`
- [ ] **D.** `split0_train_score`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** `mean_train_score` is only computed and stored when `return_train_score=True`.
- **Option B (Correct):** `std_train_score` is also added only when `return_train_score=True`.
- **Option C (Incorrect):** `mean_test_score` (the mean CV validation score) is always computed by default (`return_train_score=False`).
- **Option D (Correct):** Per-fold training scores (`split0_train_score`, ..., `split{k-1}_train_score`) require `return_train_score=True`.

</details>

---

### 86. Question

Look at the imports in Cell 0 of the notebook:

```python
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.tree import DecisionTreeClassifier
```

If you restart the notebook kernel and run ONLY Cell 0 and Cell 3 (skipping Cell 2), what happens when Cell 3 executes?

```python
# Cell 3
from sklearn.model_selection import cross_val_score, StratifiedKFold

X = df[["age", "length_of_stay_days", "num_prior_visits", "num_medications", "has_chronic_condition"]]
y = df["readmitted_30d"]
...
```

- [ ] **A.** Cell 3 works cleanly using the `df` loaded in Cell 0 (assuming `patient_readmission.csv` is present in the working directory), because `Pipeline`, `StandardScaler`, and `LogisticRegression` were already imported in Cell 0.
- [ ] **B.** Cell 3 raises `NameError: name 'cross_val_score' is not defined`.
- [ ] **C.** Cell 3 raises `NameError: name 'KFold' is not defined`.
- [ ] **D.** Cell 3 fails because `df["readmitted_30d"].value_counts()` in Cell 2 is required to initialize `y`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Cell 0 loads `df` and imports `Pipeline`, `StandardScaler`, and `LogisticRegression`, while Cell 3 imports `cross_val_score` and `StratifiedKFold`. Skipping Cell 2 (which just reloads `df` and prints head/shape/value_counts) does not break Cell 3.
- **Option B (Incorrect):** `cross_val_score` is imported right at the top of Cell 3.
- **Option C (Incorrect):** Cell 3 does not reference `KFold` (that is in Cell 5).
- **Option D (Incorrect):** `.value_counts()` is purely diagnostic and never alters `df`.

</details>

---

### 87. Question

Inspect Cell 22 of the notebook:

```python
df.columns
```

```rust
Index(['patient_id', 'age', 'length_of_stay_days', 'num_prior_visits',
       'num_medications', 'has_chronic_condition', 'discharge_note_risk_flag',
       'readmitted_30d'],
      dtype='object')
```

If you write `X = df.drop(columns=["patient_id", "discharge_note_risk_flag", "readmitted_30d"])`, how does `X` compare to `X_clean` in Cell 23?

- [ ] **A.** It has the exact same 5 columns in the exact same order (`['age', 'length_of_stay_days', 'num_prior_visits', 'num_medications', 'has_chronic_condition']`).
- [ ] **B.** It drops `has_chronic_condition` as well.
- [ ] **C.** It reverses the column order alphabetically.
- [ ] **D.** It returns a pandas `Series` instead of a `DataFrame`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Removing `'patient_id'`, `'discharge_note_risk_flag'`, and `'readmitted_30d'` from the 8 columns leaves the exact 5 columns of `X_clean` in original order.
- **Option B (Incorrect):** `'has_chronic_condition'` is not in the dropped list.
- **Option C (Incorrect):** `df.drop(columns=...)` preserves original column order.
- **Option D (Incorrect):** Dropping columns from a DataFrame returns a DataFrame of shape `(40, 5)`.

</details>

---

### 88. Question

Look at Cell 19 and Cell 21 of the notebook:

```python
y_pred = grid_model.predict(X_test)
grid_model.score(X_test, y_test)
```

Which alternative code snippet produces the EXACT same numeric value (`0.625`) as `grid_model.score(X_test, y_test)`?

- [ ] **A.** `from sklearn.metrics import accuracy_score; accuracy_score(y_test, y_pred)`
- [ ] **B.** `(y_pred == y_test).mean()`
- [ ] **C.** `grid_model.best_estimator_.score(X_test, y_test)`
- [ ] **D.** `grid_model.best_score_`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `accuracy_score(y_test, y_pred)` computes the exact fraction of matching labels (`5/8 = 0.625`).
- **Option B (Correct):** Elementwise equality `(y_pred == y_test)` produces a boolean Series/array whose `.mean()` equals accuracy (`0.625`).
- **Option C (Correct):** `grid_model.score(X_test, y_test)` delegates directly to `grid_model.best_estimator_.score(X_test, y_test)`.
- **Option D (Incorrect):** `best_score_` is the mean CV score on `X_train` (`0.7857...`), not the test set score (`0.625`).

</details>

---

### 89. Question

Suppose you modify Cell 6 to use `GridSearchCV` instead of a manual `for` loop:

```python
pipe = Pipeline([("scaler", StandardScaler()), ("model", LogisticRegression(max_iter=1000))])
param_grid = {"model__C": [0.01, 0.1, 1, 10, 100]}
gs = GridSearchCV(pipe, param_grid=param_grid, cv=skf, scoring="accuracy")
gs.fit(X, y)
```

Based on Cell 6's actual CV accuracies (`C=0.01: 0.650`, `C=0.1: 0.700`, `C=1: 0.725`, `C=10: 0.675`, `C=100: 0.725`), what will `gs.best_params_` and `gs.best_score_` be?

- [ ] **A.** `gs.best_params_ == {'model__C': 1}` and `gs.best_score_ ≈ 0.725`
- [ ] **B.** `gs.best_params_ == {'model__C': 100}` and `gs.best_score_ ≈ 0.725`
- [ ] **C.** `gs.best_params_ == {'model__C': 10}` and `gs.best_score_ ≈ 0.675`
- [ ] **D.** `gs.best_params_ == {'C': 1}` and `gs.best_score_ ≈ 0.725`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Both `C=1` and `C=100` achieve the highest mean CV accuracy (`0.725`). Because `GridSearchCV` selects the first tied candidate in `param_grid` order, `'model__C': 1` is selected with `best_score_ ≈ 0.725`.
- **Option B (Incorrect):** `100` appears after `1` in `[0.01, 0.1, 1, 10, 100]`, so `1` wins the tie.
- **Option C (Incorrect):** `C=10` scored `0.675`, lower than `0.725`.
- **Option D (Incorrect):** The `param_grid` key is `'model__C'`, so `best_params_` uses `'model__C'`, not `'C'`.

</details>

---

### 90. Question

Look at Cell 24 again:

```python
Xtr_leak, Xte_leak, ytr, yte = train_test_split(X_leak, y, test_size=0.25, random_state=42, stratify=y)
...
Xtr_clean, Xte_clean, ytr2, yte2 = train_test_split(X_clean, y, test_size=0.25, random_state=42, stratify=y)
```

Why is it guaranteed that `Xte_leak` and `Xte_clean` contain the EXACT same 10 patients (just with/without `discharge_note_risk_flag`)?

- [ ] **A.** Both `train_test_split` calls use the same dataset length (`40`), identical `test_size=0.25`, identical `random_state=42`, and identical `stratify=y`.
- [ ] **B.** `train_test_split` automatically remembers previous splits in global state.
- [ ] **C.** `X_clean` is modified in place whenever `X_leak` is split.
- [ ] **D.** `stratify=y` always picks rows 0–9 as the test set.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `train_test_split` determines split indices solely from `n_samples`, `test_size`, `random_state`, and `stratify=y`—not the feature values in `X`. Thus `yte` and `yte2` refer to the exact same 10 patients, making the comparison (`1.0` vs `0.8`) completely apples-to-apples!
- **Option B (Incorrect):** `train_test_split` is stateless across calls; reproducibility comes from `random_state=42`.
- **Option C (Incorrect):** Splitting `X_leak` never modifies `X_clean`.
- **Option D (Incorrect):** Stratified splitting shuffles reproducibly according to `random_state=42`, rather than taking rows 0–9.

</details>

---

### 91. Question

A student tries to run Cell 3 of the notebook with `scores = cross_val_score(pipe, X, y, cv=skf, scoring="accuracy")`, but forgets `max_iter=1000` on an unscaled `LogisticRegression()` (without `StandardScaler` in a `Pipeline`).

What warning or behavior commonly occurs in scikit-learn when `LogisticRegression` runs with default `max_iter=100` on unscaled features of varying ranges like `age` (`27–79`) vs `has_chronic_condition` (`0–1`)?

- [ ] **A.** `ConvergenceWarning: lbfgs failed to converge (status=1): STOP: TOTAL NO. of ITERATIONS REACHED LIMIT.`
- [ ] **B.** `KeyError: 'StandardScaler'`
- [ ] **C.** `StratifiedKFold` automatically rescales `X` before fitting.
- [ ] **D.** `cross_val_score` returns `NaN` for every fold.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Without feature scaling and with smaller `max_iter` (default `100`), L-BFGS frequently hits the iteration limit and emits `ConvergenceWarning`, which is why the notebook both scales via `StandardScaler` and sets `max_iter=1000`.
- **Option B (Incorrect):** `LogisticRegression` does not look for `'StandardScaler'` in `X`.
- **Option C (Incorrect):** `StratifiedKFold` only produces train/test index arrays and never transforms features.
- **Option D (Incorrect):** Reaching `max_iter` emits a warning and still returns numeric accuracy scores, not `NaN`.

</details>

---

### 92. Question

Inspect Cell 5 of the notebook where `Plain KFold` printed:
`fold 0: {1: 6, 0: 2}`, `fold 1: {1: 4, 0: 4}`, `fold 2: {0: 5, 1: 3}`, `fold 3: {0: 5, 1: 3}`, `fold 4: {1: 5, 0: 3}`.

Verify consistency with Cell 2 (`readmitted_30d`: `1 -> 21`, `0 -> 19`): what do the per-fold counts sum to across folds 0–4?

- [ ] **A.** Class `1`: `6 + 4 + 3 + 3 + 5 = 21`; Class `0`: `2 + 4 + 5 + 5 + 3 = 19`; Total = `40`.
- [ ] **B.** Class `1`: `20`; Class `0`: `20`; Total = `40`.
- [ ] **C.** Class `1`: `21`; Class `0`: `19`; Total = `32`.
- [ ] **D.** Class `1`: `25`; Class `0`: `15`; Total = `40`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In any K-Fold partition, every row appears in exactly one validation fold. Summing across the 5 folds gives `6+4+3+3+5 = 21` positives and `2+4+5+5+3 = 19` negatives, matching `df["readmitted_30d"].value_counts()` (`21` and `19`, total `40`).
- **Option B (Incorrect):** The dataset has 21 ones and 19 zeros, not 20/20.
- **Option C (Incorrect):** `21 + 19 = 40`, not 32.
- **Option D (Incorrect):** Summing the printed dictionary values gives 21 and 19, not 25 and 15.

</details>

---

### 93. Question

Look at the `StratifiedKFold` output in Cell 5:
`fold 0: {1: 5, 0: 3}`, `fold 1: {0: 4, 1: 4}`, `fold 2: {0: 4, 1: 4}`, `fold 3: {0: 4, 1: 4}`, `fold 4: {0: 4, 1: 4}`.

When fold 0 is held out as the validation fold (`{1: 5, 0: 3}`), what is the exact class count in the TRAINING fold used to fit `pipe` during iteration 0?

- [ ] **A.** `{1: 16, 0: 16}` (32 training samples)
- [ ] **B.** `{1: 17, 0: 15}` (32 training samples)
- [ ] **C.** `{1: 16, 0: 15}` (31 training samples)
- [ ] **D.** `{1: 5, 0: 3}` (8 training samples)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Total positives = `21`, total negatives = `19`. Subtracting fold 0's validation counts (`5` positives, `3` negatives) leaves `21 - 5 = 16` positives and `19 - 3 = 16` negatives (`32` training samples)!
- **Option B (Incorrect):** `21 - 5 = 16` and `19 - 3 = 16`, not 17 and 15 (those are the training counts for folds 1–4!).
- **Option C (Incorrect):** `40 - 8 = 32` training samples, not 31.
- **Option D (Incorrect):** `{1: 5, 0: 3}` is the 8-row validation fold, not the 32-row training fold.

</details>

---

### 94. Question

In Cell 16, `GridSearchCV` prints:
`GridSearchCV(cv=5, estimator=RandomForestClassifier(random_state=42), n_jobs=-1, param_grid={'max_depth': [2, 3, 4, 5], 'max_features': [2, 3, 4], 'n_estimators': [5, 10, 15, 20, 25]}, scoring='accuracy', verbose=1)`

Suppose you want to inspect the exact hyperparameter dictionary that won Cell 16's search. Which property should you print?

- [ ] **A.** `grid_model.best_params_`
- [ ] **B.** `grid_model.param_grid`
- [ ] **C.** `grid_model.scoring`
- [ ] **D.** `grid_model.n_splits_`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `grid_model.best_params_` returns the dictionary of winning hyperparameter values (e.g., `{'max_depth': ..., 'max_features': ..., 'n_estimators': ...}`).
- **Option B (Incorrect):** `param_grid` returns the full input grid of all candidate lists, not the single winner.
- **Option C (Incorrect):** `scoring` returns the string `'accuracy'`.
- **Option D (Incorrect):** `n_splits_` returns the integer `5` (number of CV splits).

</details>

---

### 95. Question

Suppose you run `grid_model.fit(X_train, y_train)` in Cell 16 with `params` having 60 candidates and `cv=5`. You want to verify how many total fits occurred, including the final `best_estimator_` refit.

How many total `RandomForestClassifier` `.fit()` calls did `GridSearchCV` execute during Cell 16?

- [ ] **A.** 300 fits (the final refit is skipped when `n_jobs=-1`)
- [ ] **B.** 301 fits (`60 × 5 = 300` CV fits + `1` final refit of `best_estimator_` on `(X_train, y_train)`)
- [ ] **C.** 60 fits (1 per candidate)
- [ ] **D.** 305 fits (`300` CV fits + `5` test fits)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `refit=True` is the default regardless of `n_jobs=-1`, so the final refit still runs.
- **Option B (Correct):** `GridSearchCV` prints `totalling 300 fits` for the `60 × 5` CV evaluations, and because `refit=True` by default, it runs 1 additional fit on all 32 rows of `(X_train, y_train)` for `best_estimator_`, totaling 301 `.fit()` calls.
- **Option C (Incorrect):** Each of the 60 candidates is fit 5 times across CV folds, not once.
- **Option D (Incorrect):** `GridSearchCV` never fits on `X_test`.

</details>

---

### 96. Question

In Cell 3, `cross_val_score` is called with `scoring="accuracy"` and returns `[0.5, 0.75, 0.875, 0.625, 0.875]`. What happens if someone changes `scoring="accuracy"` to `scoring="f1"` on the same `pipe`, `X`, `y`, and `skf`?

Which statements describe the effect of changing `scoring="accuracy"` to `scoring="f1"` in `cross_val_score`?

- [ ] **A.** The exact same 5 train/validation fold splits are used because `skf` is unchanged.
- [ ] **B.** The exact same 5 fitted `Pipeline` models are produced per fold, but each fold's validation predictions are evaluated using the F1 score of class `1` instead of accuracy.
- [ ] **C.** `StandardScaler` switches to MinMax scaling automatically.
- [ ] **D.** `cross_val_score` returns a 2D matrix of shape `(5, 2)` instead of a 1D array of length 5.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** `skf` (`random_state=42`) determines the splits independently of `scoring`.
- **Option B (Correct):** `scoring` only changes how predictions on the validation fold are scored (F1 = `2 × Precision × Recall / (Precision + Recall)` instead of accuracy), without changing model fitting.
- **Option C (Incorrect):** `scoring` never alters pipeline transformers.
- **Option D (Incorrect):** `cross_val_score` always returns a 1D array of length `n_splits` (`5`).

</details>

---

### 97. Question

A student tries to check `grid_model.cv_results_["std_test_score"][grid_model.best_index_]` right after Cell 16 finishes.

What does this expression return?

- [ ] **A.** The standard deviation of the 5 CV validation fold accuracies for the winning (`best_params_`) hyperparameter combination.
- [ ] **B.** The standard deviation of the input features in `X_train` computed by `StandardScaler`.
- [ ] **C.** The accuracy on `X_test`.
- [ ] **D.** `0.0` always, because `best_index_` has zero variance.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `best_index_` gives the array index of the winning candidate in `cv_results_`, and `std_test_score` holds the standard deviation across the `cv` validation folds for each candidate.
- **Option B (Incorrect):** `cv_results_` stores CV evaluation metrics, not feature scaling statistics.
- **Option C (Incorrect):** `X_test` is never part of `cv_results_`.
- **Option D (Incorrect):** Fold scores vary across splits, so `std_test_score` is generally nonzero.

</details>

---

### 98. Question

Look at Cell 1 of the notebook:

```python
len(yte)
# Output: 10
```

Suppose in Cell 0, you change `test_size=0.25` to `test_size=0.3` on the 40-row dataset (`patient_readmission.csv`).

What will `len(yte)` output now?

- [ ] **A.** `12`
- [ ] **B.** `10`
- [ ] **C.** `28`
- [ ] **D.** `15`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `40 × 0.3 = 12` test samples (`28` training samples).
- **Option B (Incorrect):** `10` corresponds to `test_size=0.25`.
- **Option C (Incorrect):** `28` is `len(ytr)` (training set size), not `len(yte)`.
- **Option D (Incorrect):** `15` would correspond to `test_size=0.375`.

</details>

---

### 99. Question

Suppose a notebook cell runs:

```python
scores = cross_val_score(pipe, X, y, cv=skf, scoring="accuracy")
```
where `y` has 21 ones and 19 zeros (`N = 40`), and `skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)`.
Another developer forgets `pipe` and passes `LogisticRegression(max_iter=1000)` directly, or passes `pipe` with `X` containing a string column `"patient_name"` (`"Alice"`, `"Bob"`, ...).

What happens if a raw string column `"patient_name"` is left inside `X` when calling `cross_val_score(pipe, X, y, cv=skf)`?

- [ ] **A.** `StandardScaler` inside `pipe` raises a `ValueError` (e.g., `could not convert string to float`) because it expects numeric inputs.
- [ ] **B.** `StandardScaler` automatically performs one-hot encoding on string columns.
- [ ] **C.** `StratifiedKFold` drops string columns automatically before fitting.
- [ ] **D.** `LogisticRegression` hashes strings into numeric embeddings.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `StandardScaler` computes numeric means and standard deviations and cannot convert arbitrary text strings like `"Alice"` to floats, raising `ValueError`.
- **Option B (Incorrect):** `StandardScaler` never performs one-hot encoding (`OneHotEncoder` does that).
- **Option C (Incorrect):** `StratifiedKFold` does not inspect or drop columns of `X`.
- **Option D (Incorrect):** `LogisticRegression` requires numeric arrays and does not hash strings.

</details>

---

### 100. Question

Review Cell 23 vs Cell 24 in the notebook:
- Cell 23 runs 5-fold `StratifiedKFold` CV across all 40 rows:
  - `X_leak` mean = `0.975`
  - `X_clean` mean = `0.725`
- Cell 24 runs a single `train_test_split(..., test_size=0.25, random_state=42, stratify=y)`:
  - `X_leak` test accuracy = `1.0`
  - `X_clean` test accuracy = `0.8`

Which statements correctly compare Cell 23 and Cell 24?

- [ ] **A.** Both experiments confirm that `discharge_note_risk_flag` severely inflates evaluation accuracy (`0.725 -> 0.975` in CV, `0.8 -> 1.0` in single split).
- [ ] **B.** Cell 23 evaluates every single one of the 40 patients once in validation across 5 folds, whereas Cell 24 evaluates only 10 held-out patients once.
- [ ] **C.** Cell 24 proves that a single split without leakage (`0.8`) is always more accurate than 5-fold CV (`0.725`) in production.
- [ ] **D.** Cell 23's `0.725` estimate has less split-selection luck than Cell 24's single 10-row `0.8` test score.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Both CV and single split reveal huge artificial accuracy inflation caused by `discharge_note_risk_flag`.
- **Option B (Correct):** 5-fold CV uses all `40` samples across its 5 validation folds (`8` each), whereas the `0.25` split tests only `10` samples.
- **Option C (Incorrect):** Getting `0.8` on 10 rows vs `0.725` across 40 rows reflects sampling variance on 10 rows, not superior production performance.
- **Option D (Correct):** Averaging over 5 stratified folds reduces dependence on one lucky 10-row split.

</details>

---
### 101. Question

A `RandomForestClassifier` hyperparameter grid has:
- `n_estimators`: `[50, 100, 150, 200]`
- `max_depth`: `[3, 4, 5, 6, 7]`
- `max_features`: `[4, 5, 6, 7]`

Suppose you add `"min_samples_leaf": [1, 2, 4]` to this grid and run `GridSearchCV` with `cv=5`.

How do the candidate count and CV fit count change after adding `min_samples_leaf`?

- [ ] **A.** Candidates increase from 80 to 240, and CV fits increase from 400 to 1,200.
- [ ] **B.** Candidates increase from 80 to 83, and CV fits increase from 400 to 415.
- [ ] **C.** Candidates increase from 80 to 160, and CV fits increase from 400 to 800.
- [ ] **D.** Candidates increase from 60 to 180, and CV fits increase from 300 to 900.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Original candidates = `4 × 5 × 4 = 80`, CV fits = `80 × 5 = 400`. Adding 3 values of `min_samples_leaf` multiplies candidates by 3 (`80 × 3 = 240`) and CV fits by 3 (`240 × 5 = 1,200`).
- **Option B (Incorrect):** Hyperparameter grids multiply (Cartesian product), not add (`80 + 3`).
- **Option C (Incorrect):** Multiplying by 3 gives `240` and `1,200`, not `160` and `800`.
- **Option D (Incorrect):** The original grid here has `4 × 5 × 4 = 80` candidates (from the lecture example), not 60.

</details>

---

### 102. Question

You configure `GridSearchCV` for a `RandomForestClassifier` with:
- `n_estimators`: `[50, 100, 150, 200, 250]` (5 values)
- `max_depth`: `[3, 4, 5, 6]` (4 values)
- `max_features`: `[2, 3, 4, 5]` (4 values)
and set `cv=10` (with `refit=True`, the default).

How many total cross-validation model fits (excluding the single final refit) will `GridSearchCV` perform? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `800`

#### Explanations:
- Number of hyperparameter combinations = `5 × 4 × 4 = 80` candidates.
- Multiply by `cv = 10` folds: `80 × 10 = 800` CV model fits.

</details>

---

### 103. Question

A dataset has `N = 120` patients (`72` positive, `48` negative). You first hold out `25%` of the dataset as `X_test, y_test` using `stratify=y`, and then run `StratifiedKFold(n_splits=5)` on the remaining `X_train, y_train`.

How many positive and negative samples are in `X_train`, and how many rows are in each CV validation fold of `X_train`?

- [ ] **A.** `X_train` has 90 rows (`54` positive, `36` negative); each of the 5 CV validation folds has `18` rows.
- [ ] **B.** `X_train` has 90 rows (`45` positive, `45` negative); each of the 5 CV validation folds has `18` rows.
- [ ] **C.** `X_train` has 96 rows (`58` positive, `38` negative); each of the 5 CV validation folds has `24` rows.
- [ ] **D.** `X_train` has 90 rows (`54` positive, `36` negative); each of the 5 CV validation folds has `15` rows.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Holding out `25%` of `120` leaves `75% × 120 = 90` rows in `X_train`. With stratification, `0.75 × 72 = 54` positives and `0.75 × 48 = 36` negatives. Dividing `90` into `5` folds gives `90 / 5 = 18` rows per validation fold.
- **Option B (Incorrect):** Stratification preserves the 60:40 ratio (`54:36`), not 50:50 (`45:45`).
- **Option C (Incorrect):** `25%` test split leaves 90 training rows, not 96.
- **Option D (Incorrect):** `90 / 5 = 18` rows per fold, not 15.

</details>

---

### 104. Question

A `Pipeline` evaluated with 5-fold `StratifiedKFold` produces the following fold accuracy scores:
`[0.60, 0.80, 0.70, 0.90, 0.75]`

What is the exact mean cross-validation accuracy across the 5 folds? (Enter a decimal rounded to 2 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `0.75`

#### Explanations:
- Sum of fold scores = `0.60 + 0.80 + 0.70 + 0.90 + 0.75 = 3.75`.
- Mean accuracy = `3.75 / 5 = 0.75`.

</details>

---

### 105. Question

In Cell 3 of the notebook, `cross_val_score` returns `[0.5, 0.75, 0.875, 0.625, 0.875]` across 5 stratified folds on `N = 40` rows (`8` validation samples per fold).

Out of all 40 out-of-fold validation predictions combined across the 5 folds, how many total predictions were CORRECT and how many were INCORRECT?

- [ ] **A.** 29 correct, 11 incorrect
- [ ] **B.** 28 correct, 12 incorrect
- [ ] **C.** 30 correct, 10 incorrect
- [ ] **D.** 39 correct, 1 incorrect

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Correct counts per fold (`score × 8`): `0.5×8=4`, `0.75×8=6`, `0.875×8=7`, `0.625×8=5`, `0.875×8=7`. Total correct = `4 + 6 + 7 + 5 + 7 = 29` (check: `29 / 40 = 0.725`). Total incorrect = `40 - 29 = 11`.
- **Option B (Incorrect):** `28 / 40 = 0.700`, not `0.725`.
- **Option C (Incorrect):** `30 / 40 = 0.750`, not `0.725`.
- **Option D (Incorrect):** `39` correct (`0.975`) corresponds to `scores_leak` (`[1.0, 1.0, 1.0, 0.875, 1.0]`), not Cell 3's clean model.

</details>

---

### 106. Question

A 5-fold cross-validation run produces validation accuracy scores `[0.60, 0.70, 0.75, 0.80, 0.90]` (mean = `0.75`).

Compute the population standard deviation (`ddof=0`, matching NumPy's `.std()`) of these 5 fold scores. (Enter a decimal rounded to 2 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `0.10`

#### Explanations:
- Mean `μ = (0.60 + 0.70 + 0.75 + 0.80 + 0.90) / 5 = 3.75 / 5 = 0.75`.
- Squared deviations from `0.75`:
  - `(0.60 - 0.75)² = (-0.15)² = 0.0225`
  - `(0.70 - 0.75)² = (-0.05)² = 0.0025`
  - `(0.75 - 0.75)² = 0² = 0.0000`
  - `(0.80 - 0.75)² = (+0.05)² = 0.0025`
  - `(0.90 - 0.75)² = (+0.15)² = 0.0225`
- Sum of squared deviations = `0.0225 + 0.0025 + 0 + 0.0025 + 0.0225 = 0.0500`.
- Variance (`ddof=0`) = `0.0500 / 5 = 0.0100`.
- Standard deviation `σ = √0.0100 = 0.10`.

</details>

---

### 107. Question

Suppose you run `GridSearchCV` on `DecisionTreeClassifier` with:
- `max_depth`: `[2, 3, 4, 5, 6]`
- `min_samples_split`: `[2, 5, 10]`
- `min_samples_leaf`: `[1, 2, 4, 8]`
using `cv=5` and `refit=True`.

How many candidate parameter combinations are in the grid, and how many total models are trained INCLUDING the final refit?

- [ ] **A.** 60 combinations; 301 total models trained
- [ ] **B.** 60 combinations; 300 total models trained
- [ ] **C.** 12 combinations; 61 total models trained
- [ ] **D.** 45 combinations; 226 total models trained

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Candidates = `5 × 3 × 4 = 60`. CV fits = `60 × 5 = 300`. Including `1` final refit on the full training set (`refit=True`), total models trained = `300 + 1 = 301`.
- **Option B (Incorrect):** `300` counts only CV fits and omits the final refit (`refit=True`).
- **Option C (Incorrect):** `5 + 3 + 4 = 12` incorrectly adds instead of multiplying grid dimensions.
- **Option D (Incorrect):** `5 × 3 × 4 = 60`, not 45.

</details>

---

### 108. Question

In Cell 9 of the notebook, `df` (`40` rows) is split using `test_size=0.2` (`32` rows in `X_train`, `8` rows in `X_test`), and then `GridSearchCV(..., cv=5)` runs on `X_train`. Suppose an identical single `RandomForestClassifier` fit takes `0.02` seconds per fold on 1 CPU core.

Assuming zero parallel overhead and single-core execution (`n_jobs=1`), how many seconds will 300 CV fits take (ignoring the 1 final refit)? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `6`

#### Explanations:
- `300 fits × 0.02 seconds/fit = 6 seconds`.

</details>

---

### 109. Question

An engineer evaluates a `LogisticRegression` pipeline (`StandardScaler` + `LogisticRegression`) on a clean 100-row dataset (`60` class `1`, `40` class `0`) using `StratifiedKFold(n_splits=5)`.

What are the exact class counts in EACH validation fold and EACH training fold during this 5-fold CV?

- [ ] **A.** Validation fold: `{1: 12, 0: 8}` (20 rows); Training fold: `{1: 48, 0: 32}` (80 rows)
- [ ] **B.** Validation fold: `{1: 10, 0: 10}` (20 rows); Training fold: `{1: 50, 0: 30}` (80 rows)
- [ ] **C.** Validation fold: `{1: 15, 0: 10}` (25 rows); Training fold: `{1: 45, 0: 30}` (75 rows)
- [ ] **D.** Validation fold: `{1: 48, 0: 32}` (80 rows); Training fold: `{1: 12, 0: 8}` (20 rows)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `60 / 5 = 12` positives and `40 / 5 = 8` negatives per validation fold (`20` rows), leaving `60 - 12 = 48` positives and `40 - 8 = 32` negatives in each training fold (`80` rows).
- **Option B (Incorrect):** Stratification preserves the 60:40 ratio (`12:8`), not 50:50.
- **Option C (Incorrect):** `100 / 5 = 20` validation rows per fold, not 25.
- **Option D (Incorrect):** This swaps training and validation fold sizes.

</details>

---

### 110. Question

In Cell 23 of the notebook:
- `scores_leak = [1.0, 1.0, 1.0, 0.875, 1.0]`
- `scores_clean = [0.5, 0.75, 0.875, 0.625, 0.875]`

How many MORE out-of-fold validation samples out of 40 did `X_leak` classify correctly compared to `X_clean`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `10`

#### Explanations:
- Total `X_leak` correct = `(1.0 + 1.0 + 1.0 + 0.875 + 1.0) × 8 = 8 + 8 + 8 + 7 + 8 = 39` (or `0.975 × 40 = 39`).
- Total `X_clean` correct = `(0.5 + 0.75 + 0.875 + 0.625 + 0.875) × 8 = 4 + 6 + 7 + 5 + 7 = 29` (or `0.725 × 40 = 29`).
- Difference = `39 - 29 = 10` more samples!

</details>

---

### 111. Question

A data scientist writes a `GridSearchCV` pipeline combining preprocessing and `RandomForestClassifier`:

```python
pipe = Pipeline([
    ("scaler", StandardScaler()),
    ("rf", RandomForestClassifier(random_state=42))
])
param_grid = {
    "rf__n_estimators": [50, 100, 150],
    "rf__max_depth": [3, 5, 7],
    "rf__max_features": [2, 4]
}
```
The training set `(X_train, y_train)` has `200` rows and `10` features, and `cv=5`.

How many trees in total are constructed across ALL 90 cross-validation fits (`18` candidates × `5` folds)?

- [ ] **A.** 9,000 trees (`6` candidates per `n_estimators` value × `5` folds × `(50 + 100 + 150)`)
- [ ] **B.** 3,000 trees
- [ ] **C.** 18,000 trees
- [ ] **D.** 1,500 trees

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** There are `3 × 2 = 6` combinations of `(max_depth, max_features)` for each `n_estimators` value (`50`, `100`, `150`). Average `n_estimators` = `100`, so `18 candidates × 100 avg trees = 1,800` trees per fold, and across `5` folds = `1,800 × 5 = 9,000` trees (`6 × 5 × (50 + 100 + 150) = 30 × 300 = 9,000`).
- **Option B (Incorrect):** `3,000` undercounts by a factor of 3.
- **Option C (Incorrect):** `18,000` overcounts by a factor of 2.
- **Option D (Incorrect):** `1,500` counts only `5 × 300` without multiplying by the 6 `(max_depth, max_features)` pairs.

</details>

---

### 112. Question

Suppose a `RandomForestClassifier` grid has 60 candidate combinations, and you run `GridSearchCV` with `cv=5`. Each of the 5 CV folds fits on `80%` of `X_train` (`32 × 0.8 = 25.6`, rounded across folds to 25 or 26 rows). You decide to add a 4th hyperparameter `"criterion": ["gini", "entropy"]` and increase `cv` from `5` to `10`.

How many CV fits (excluding the final refit) will this expanded `GridSearchCV` execute? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `1200`

#### Explanations:
- Adding 2 values for `criterion` doubles candidates from `60` to `60 × 2 = 120`.
- Increasing `cv` from `5` to `10` gives `120 × 10 = 1,200` CV fits.

</details>

---

### 113. Question

Examine the two candidate models evaluated with 5-fold `StratifiedKFold`:
- Candidate X: `[0.75, 0.80, 0.75, 0.80, 0.80]` -> mean = `0.78`, `std_dev = 0.0245`
- Candidate Y: `[0.90, 0.65, 0.85, 0.70, 0.80]` -> mean = `0.78`, `std_dev = 0.0927`
Suppose the holdout test set `X_test` has `20` rows and Candidate X predicts `16` correctly while Candidate Y predicts `14` correctly.

Which statements accurately synthesize these quantitative results?

- [ ] **A.** Candidate X and Candidate Y tie in mean CV accuracy (`0.78`), but Candidate X has roughly `3.78×` lower fold-to-fold standard deviation (`0.0245` vs `0.0927`).
- [ ] **B.** On `X_test`, Candidate X achieves `0.80` (`16/20`) accuracy vs Candidate Y's `0.70` (`14/20`), consistent with Candidate X's superior CV stability.
- [ ] **C.** Candidate Y should be selected because its max single-fold accuracy (`0.90`) is higher than Candidate X's (`0.80`).
- [ ] **D.** Both models achieved `0.78` on `X_test`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** Both have mean `(3.90 / 5) = 0.78`, and `0.0927 / 0.0245 ≈ 3.78`.
- **Option B (Correct):** `16 / 20 = 0.80` and `14 / 20 = 0.70`, demonstrating why consistent CV models tend to generalize more reliably to holdout data.
- **Option C (Incorrect):** Selecting based on one high fold ignores high variance (`std = 0.0927`) and weak folds (`0.65`).
- **Option D (Incorrect):** `0.78` was the CV mean; the test accuracies are `0.80` and `0.70`.

</details>

---

### 114. Question

Consider a binary classifier evaluated on a `StratifiedKFold` validation fold of `16` samples (`10` positive `1`, `6` negative `0`). A baseline dummy model predicts class `1` for every patient in that fold, while a tuned `RandomForestClassifier` gets `11` true positives/negatives combined (`9` positive correct, `2` negative correct? Wait: `9` out of `10` positives correct and `2` out of `6` negatives correct).

Compare the accuracy of the trivial all-positive predictor vs the tuned classifier on this fold.

- [ ] **A.** All-positive accuracy = `10 / 16 = 0.625`; tuned classifier accuracy = `11 / 16 = 0.6875`.
- [ ] **B.** All-positive accuracy = `6 / 16 = 0.375`; tuned classifier accuracy = `9 / 16 = 0.5625`.
- [ ] **C.** All-positive accuracy = `10 / 16 = 0.625`; tuned classifier accuracy = `13 / 16 = 0.8125`.
- [ ] **D.** Both achieve `0.625`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Predicting `1` for all `16` patients gets all `10` actual `1`s right and all `6` actual `0`s wrong: `10 / 16 = 0.625`. Getting `9` positives and `2` negatives right gives `9 + 2 = 11` correct out of `16`: `11 / 16 = 0.6875`.
- **Option B (Incorrect):** `6 / 16` is the proportion of class `0`, not all-positive accuracy.
- **Option C (Incorrect):** `9 + 2 = 11`, not `13`.
- **Option D (Incorrect):** `11 / 16 = 0.6875 ≠ 0.625`.

</details>

---

### 115. Question

In Cell 0 of the notebook, `train_test_split(X, y, test_size=0.25, random_state=rs, stratify=y)` runs on `df` (`40` rows: `21` positive, `19` negative).

How many rows are in `Xtr` (the training split)? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `30`

#### Explanations:
- `test_size = 0.25` puts `40 × 0.25 = 10` rows into `Xte` (verified by Cell 1 `len(yte) -> 10`).
- Training split `Xtr` receives `40 - 10 = 30` rows (`75%` of `40`).

</details>

---

### 116. Question

In Cell 0's `train_test_split(X, y, test_size=0.25, random_state=rs, stratify=y)` on `df` (`21` class `1`, `19` class `0`), how does stratification distribute the `10` test samples (`yte`)?

What is the exact class count in `yte` (`len(yte) = 10`)?

- [ ] **A.** `5` samples of class `1` and `5` samples of class `0`
- [ ] **B.** `6` samples of class `1` and `4` samples of class `0`
- [ ] **C.** `7` samples of class `1` and `3` samples of class `0`
- [ ] **D.** `10` samples of class `1` and `0` samples of class `0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Proportional targets for `25%` of `(21, 19)` are `5.25` and `4.75`. Rounding (`5` and `5`) sums to `10` and matches scikit-learn's `StratifiedShuffleSplit` allocation (`5` class `1`, `5` class `0`).
- **Option B (Incorrect):** `6` and `4` would be `60%` vs `40%`, further from `21/40 = 52.5%` than `5/10 = 50%`.
- **Option C (Incorrect):** `7/10 = 70%` deviates heavily from `52.5%`.
- **Option D (Incorrect):** Stratification prevents single-class splits.

</details>

---

### 117. Question

Suppose a `RandomForestClassifier` grid has `80` combinations and `cv=5` (`400` CV fits). Each fit takes `0.5` seconds on 1 CPU core. You run `GridSearchCV` on an 8-core machine with `n_jobs=-1` (assuming ideal 8× parallel speedup and negligible overhead).

How long does the 400-fit CV search take with `n_jobs=1` vs `n_jobs=-1`?

- [ ] **A.** `200` seconds with `n_jobs=1` vs `25` seconds with `n_jobs=-1`
- [ ] **B.** `400` seconds with `n_jobs=1` vs `50` seconds with `n_jobs=-1`
- [ ] **C.** `200` seconds with `n_jobs=1` vs `100` seconds with `n_jobs=-1`
- [ ] **D.** `80` seconds with `n_jobs=1` vs `10` seconds with `n_jobs=-1`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Sequential (`n_jobs=1`): `400 × 0.5 s = 200` seconds. Across `8` cores (`n_jobs=-1`): `200 / 8 = 25` seconds.
- **Option B (Incorrect):** `400 × 0.5` is `200`, not `400`.
- **Option C (Incorrect):** `200 / 8 = 25`, not `100` (which would be 2 cores).
- **Option D (Incorrect):** Total fits are `400`, not `80`.

</details>

---

### 118. Question

A clinical dataset has `200` rows. You hold out `20%` (`40` rows) for `X_test`, leaving `160` rows in `X_train`. You then run `GridSearchCV` with `cv=8` on `X_train`.

How many rows are used to FIT each fold's model during CV (the training fold size inside `cv=8`)? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `140`

#### Explanations:
- `X_train` has `200 × 0.80 = 160` rows.
- With `cv = 8`, each validation fold has `160 / 8 = 20` rows.
- Each training fold uses the remaining `7` folds: `160 - 20 = 140` rows.

</details>

---

### 119. Question

Compare two `LogisticRegression` pipelines trained on a standardized dataset (`X_clean`, `5` features) using `StratifiedKFold(n_splits=5)`:
- `C = 0.01`: train accuracy = `0.66`, val accuracy = `0.65`, val std = `0.02`
- `C = 1`: train accuracy = `0.78`, val accuracy = `0.75`, val std = `0.03`
- `C = 1000`: train accuracy = `0.89`, val accuracy = `0.71`, val std = `0.11`

Which interpretation best synthesizes the bias-variance progression from `C=0.01` -> `C=1` -> `C=1000`?

- [ ] **A.** `C=0.01` underfits (strong regularization caps both train and val around 0.65–0.66); `C=1` achieves the best validation mean (`0.75`), low std (`0.03`), and tight train-val gap; `C=1000` overfits (train rises to `0.89` while val drops to `0.71` and std jumps to `0.11`).
- [ ] **B.** `C=1000` is the best model because its training accuracy (`0.89`) is highest.
- [ ] **C.** `C=0.01` overfits because `0.66 > 0.65`.
- [ ] **D.** Increasing `C` always increases validation accuracy monotonically.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Increasing `C` weakens regularization and raises model complexity: moving from underfitting (`C=0.01`), through the sweet spot (`C=1`: highest val mean `0.75`, low std `0.03`, small gap `0.03`), into overfitting (`C=1000`: train `0.89` vs val `0.71`, high std `0.11`).
- **Option B (Incorrect):** Selecting on training accuracy ignores generalization failure and high fold variance.
- **Option C (Incorrect):** A 0.01 gap at low accuracy (`0.66` vs `0.65`) is underfitting, not overfitting.
- **Option D (Incorrect):** Validation accuracy peaks at `C=1` (`0.75`) and declines at `C=1000` (`0.71`).

</details>

---

### 120. Question

In Cell 2, `df` has shape `(40, 8)` (`patient_id`, `5` clean features, `discharge_note_risk_flag`, `readmitted_30d`). Suppose a modeler feeds `X_leak` (`6` features, including `discharge_note_risk_flag`) into a `StandardScaler` + `LogisticRegression` `Pipeline` and runs `GridSearchCV(..., cv=5)` on `X_train` (`32` rows from an 80/20 split).

What is the shape of the NumPy array entering `LogisticRegression.fit()` inside EACH CV training fold of `GridSearchCV` (assuming a `32`-row `X_train` divided into folds of sizes `7, 7, 6, 6, 6`) for the two folds where validation size is `7`?

- [ ] **A.** `(25, 6)`
- [ ] **B.** `(26, 5)`
- [ ] **C.** `(32, 6)`
- [ ] **D.** `(25, 8)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** When `X_train` has `32` rows and the validation fold takes `7` rows, the CV training fold has `32 - 7 = 25` rows. Because `X_leak` has `6` columns and `StandardScaler` preserves column count, the array shape entering `LogisticRegression.fit()` is `(25, 6)`.
- **Option B (Incorrect):** `(26, 5)` corresponds to a 6-row validation fold on `X_clean` (5 columns), not a 7-row validation fold on `X_leak`.
- **Option C (Incorrect):** `(32, 6)` is the size during the final `refit=True` on all of `X_train`, not inside a CV training fold.
- **Option D (Incorrect):** `8` is the column count of raw `df` before excluding `patient_id` and `readmitted_30d`.

</details>

---

### 121. Question

A `RandomForestClassifier` hyperparameter grid specifies:
- `n_estimators`: `[50, 100, 150, 200]`
- `max_depth`: `[3, 4, 5, 6, 7]`
- `max_features`: `[4, 5, 6, 7]`
How many MORE CV fits are required if you switch from `cv=5` to `cv=10` (counting only CV fits, excluding final refits)? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `400`

#### Explanations:
- Number of grid combinations = `4 × 5 × 4 = 80`.
- At `cv=5`: `80 × 5 = 400` CV fits.
- At `cv=10`: `80 × 10 = 800` CV fits.
- Difference = `800 - 400 = 400` additional CV fits.

</details>

---

### 122. Question

Suppose you build a `GridSearchCV` pipeline for `LogisticRegression` testing `C = [0.01, 0.1, 1, 10, 100]` and `penalty = ["l2"]` with `cv=5`, and separately a `GridSearchCV` for `DecisionTreeClassifier` testing `max_depth = [2, 3, 4, 5]`, `min_samples_split = [2, 4, 6]`, and `min_samples_leaf = [1, 2]` with `cv=5`.

Across BOTH grid searches combined, how many total models are trained (including the 1 final `best_estimator_` refit for each `GridSearchCV`)?

- [ ] **A.** 147 total models (`(5 × 5 + 1) + (24 × 5 + 1) = 26 + 121 = 147`)
- [ ] **B.** 145 total models (`25 + 120`)
- [ ] **C.** 29 total models (`5 + 24`)
- [ ] **D.** 150 total models

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** First `GridSearchCV`: `5 × 1 = 5` candidates × `5` folds + `1` refit = `26` models. Second `GridSearchCV`: `4 × 3 × 2 = 24` candidates × `5` folds + `1` refit = `121` models. Total = `26 + 121 = 147`.
- **Option B (Incorrect):** `145` omits the 2 final `refit=True` models.
- **Option C (Incorrect):** `29` is just the sum of candidate counts (`5 + 24`).
- **Option D (Incorrect):** Arithmetic check gives `26 + 121 = 147`, not `150`.

</details>

---

### 123. Question

In Cell 21 of the notebook, `grid_model.score(X_test, y_test)` outputs `0.625` on `8` test rows, whereas Cell 18's `grid_model.best_score_` was `0.7857142857142857`.

What is the exact difference `best_score_ - test_score`, and by how many correctly predicted test samples out of `8` did `X_test` fall short of `0.75` (`6/8`)?

- [ ] **A.** Difference ≈ `0.1607`; `X_test` had `5/8` (`0.625`) correct, just `1` sample short of `6/8` (`0.75`).
- [ ] **B.** Difference ≈ `0.2500`; `X_test` had `4/8` (`0.500`) correct, `2` samples short of `6/8`.
- [ ] **C.** Difference ≈ `0.1607`; `X_test` had `6/8` (`0.750`) correct.
- [ ] **D.** Difference ≈ `0.0625`; `X_test` had `7/8` (`0.875`) correct.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `0.785714... - 0.625 = 0.160714...` (~`0.1607`). Since `0.625 × 8 = 5`, `5/8` test rows were predicted correctly—only `1` patient away from `6/8 = 0.750`.
- **Option B (Incorrect):** `0.7857 - 0.625 ≠ 0.25`, and `5/8 = 0.625`, not `4/8`.
- **Option C (Incorrect):** `0.625` corresponds to `5/8`, not `6/8`.
- **Option D (Incorrect):** `7/8 = 0.875`, which is higher than `0.7857`.

</details>

---

### 124. Question

A dataset has `100` rows (`80` class `0`, `20` class `1`). You hold out `20%` (`20` rows) stratified for `X_test`, and run 4-fold `StratifiedKFold` on `X_train`.

How many class `1` (positive) samples are in EACH validation fold of `X_train` during the 4-fold CV? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `4`

#### Explanations:
- Stratified `20%` holdout removes `20 × 0.20 = 4` positive samples into `y_test`, leaving `20 - 4 = 16` positive samples in `y_train` (`80` total rows in `X_train`).
- Dividing `16` positive samples evenly across `4` stratified folds puts `16 / 4 = 4` positive samples in each validation fold (alongside `64 / 4 = 16` negative samples, `20` rows per fold).

</details>

---

### 125. Question

Synthesize the entire model development workflow from `video_summary.md` and `24.1 - Clustering, Model Selection & Explainability.ipynb`:
Suppose you inherit a 500-row hospital readmission CSV containing `patient_id`, `5` pre-admission clinical features, `discharge_note_risk_flag`, and `readmitted_30d`.

Which sequence of actions represents the ONLY methodologically sound end-to-end pipeline?

- [ ] **A.** Drop `patient_id` and `discharge_note_risk_flag`; perform stratified `train_test_split` into `(X_train, y_train)` and holdout `(X_test, y_test)`; wrap `StandardScaler` inside a `Pipeline` for linear models; run `GridSearchCV` with `StratifiedKFold` on `(X_train, y_train)` checking mean CV score, std dev, and train-val gap; evaluate `best_estimator_` once on `(X_test, y_test)` and compare train/CV/test consistency.
- [ ] **B.** Fit `StandardScaler` on all 500 rows including `discharge_note_risk_flag`, run `GridSearchCV` on all 500 rows, then split out `X_test` to score `best_estimator_`.
- [ ] **C.** Keep `discharge_note_risk_flag` if it achieves `mean CV = 0.975`, run `KFold(shuffle=False)` on sorted rows, and tune `n_estimators` on `DecisionTreeClassifier`.
- [ ] **D.** Run `train_test_split` with 5 different `random_state` values and pick whichever `random_state` gives the highest `X_test` accuracy as your production model.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** This strictly follows all 6 stages of the lecture's Model Development Workflow: (1) Data Preparation & leakage removal, (2) Train-Test Split, (3) Stratified Cross-Validation with leakage-free `Pipeline`, (4) `GridSearchCV` Hyperparameter Tuning with mean/std/balance criteria, (5) Holdout Model Evaluation, and (6) Performance Assessment across splits.
- **Option B (Incorrect):** It suffers from three separate leaks: `discharge_note_risk_flag` leakage, pre-split `StandardScaler` leakage, and tuning on all 500 rows (leaking `X_test`).
- **Option C (Incorrect):** Keeping leakage features, using unshuffled `KFold` on sorted data, and passing `n_estimators` to `DecisionTreeClassifier` are all invalid.
- **Option D (Incorrect):** Cherry-picking a lucky `random_state` on `train_test_split` defeats unbiased evaluation.

</details>

---
