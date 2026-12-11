# Random Forest Objective Test — Set 02

**Focus:** Bootstrap Aggregating (Bagging), Row Sampling with Replacement & Out-of-Bag (`oob_score`) (Questions 11–20)

---

### 11. Question

Random Forest builds directly on the ensemble technique called **Bagging**.

What does the term "Bagging" stand for, and what two operations define it?

- [ ] **A.** **B**ootstrap **Agg**regat**ing** — drawing multiple bootstrap samples (with replacement) from the training set to train independent base learners, then aggregating their predictions.
- [ ] **B.** **B**alanced **Agg**lomerative **G**rouping — clustering rows hierarchically before running K-Means on each leaf.
- [ ] **C.** **B**ackward **A**ttribute **G**radients — pruning low-importance features backward using gradient descent after training one tree.
- [ ] **D.** **B**atch **A**daptive **G**eneralization — splitting the dataset into non-overlapping equal folds where no row ever appears twice.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Introduced by Leo Breiman, Bagging stands for **B**ootstrap **Agg**regat**ing**: generate multiple bootstrap training sets by sampling rows with replacement, fit a separate base model (e.g., Decision Tree) on each sample, and aggregate all predictions via voting or averaging.
- **Option B (Incorrect):** Agglomerative grouping and K-Means are unsupervised clustering concepts unrelated to Bagging.
- **Option C (Incorrect):** Bagging does not use backward feature pruning or gradient descent.
- **Option D (Incorrect):** Partitioning data into non-overlapping folds with no duplicates describes K-Fold cross-validation, whereas bootstrap sampling explicitly draws *with replacement* so duplicates occur naturally.

</details>

---

### 12. Question

A miniature training set `X_train` contains exactly `N = 5` rows labeled `[R1, R2, R3, R4, R5]`. A Random Forest builds Tree 1 using standard default bootstrap sampling (`bootstrap=True`, `max_samples=None`).

Which of the following represents a valid default bootstrap sample for Tree 1?

- [ ] **A.** `[R1, R2, R3]` — because bootstrap samples always discard 40% of the sample size.
- [ ] **B.** `[R1, R2, R3, R4, R5, R6]` — because bootstrap sampling invents synthetic rows when needed.
- [ ] **C.** `[R2, R5, R2, R1, R2]` — length `5`, drawn with replacement so some rows repeat (`R2`) while others (`R3`, `R4`) are omitted.
- [ ] **D.** Only `[R1, R2, R3, R4, R5]` in some shuffled order, because duplicates are strictly prohibited in bagging.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** By default (`max_samples=None`), each bootstrap sample has the exact same size `N` as `X_train` (`5` rows, not `3`).
- **Option B (Incorrect):** Bootstrap sampling draws strictly from existing training rows; it never invents a non-existent row `R6`, nor does it exceed size `N` by default.
- **Option C (Correct):** Drawing `N = 5` rows uniformly *with replacement* produces a sample of length `5` where individual rows can appear multiple times (`R2` appears 3 times) and unselected rows (`R3`, `R4`) become out-of-bag samples for Tree 1.
- **Option D (Incorrect):** Drawing `N` rows *without* replacement would give every single tree the exact same set of 5 rows, eliminating row-level diversity.

</details>

---

### 13. Question

Suppose a training dataset has `N` rows, and a Random Forest draws a standard bootstrap sample of size `N` uniformly with replacement for a single tree.

Approximately what percentage of unique training rows are included in a given tree's bootstrap sample versus left Out-of-Bag (OOB) as `N` becomes large?

- [ ] **A.** About `50.0%` in-bag and `50.0%` out-of-bag.
- [ ] **B.** About `63.2%` in-bag and `36.8%` out-of-bag.
- [ ] **C.** About `80.0%` in-bag and `20.0%` out-of-bag.
- [ ] **D.** About `95.0%` in-bag and `5.0%` out-of-bag.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `50% / 50%` is a common guess, but sampling `N` times with replacement from `N` items does not leave half the items out.
- **Option B (Correct):** On any single draw, a specific row is missed with probability `1 − 1/N`. Across `N` independent draws, the probability it is never picked is `(1 − 1/N)^N`, which converges to `1 / e ≈ 0.3679` (`36.8%` out-of-bag). Consequently, `1 − 1/e ≈ 0.6321` (`63.2%`) of unique rows appear at least once in-bag.
- **Option C (Incorrect):** `80% / 20%` is a typical manual `train_test_split` proportion, not the mathematical expectation of bootstrap sampling.
- **Option D (Incorrect):** Leaving only `5%` out-of-bag would require drawing roughly `3 × N` rows with replacement per tree, not `N`.

</details>

---

### 14. Question

Consider a very small training set with exactly `N = 4` rows. One tree draws a bootstrap sample of `4` rows uniformly with replacement.

What is the exact probability that Row 1 is Out-of-Bag (never chosen in any of the 4 draws)?

- [ ] **A.** `0.2500` (`25.00%`)
- [ ] **B.** `0.3679` (`36.79%`)
- [ ] **C.** `0.5000` (`50.00%`)
- [ ] **D.** `0.3164` (`31.64%`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **D**

#### Explanations:
- **Option A (Incorrect):** `1 / 4 = 0.25` is the probability of selecting Row 1 on a *single* draw, not the probability of missing it across all 4 draws.
- **Option B (Incorrect):** `0.3679` (`1/e`) is the asymptotic limit as `N → ∞`. For finite `N = 4`, the exact value is noticeably smaller.
- **Option C (Incorrect):** `0.5000` does not match `(1 − 1/4)^4`.
- **Option D (Correct):** On each draw, the probability of *not* picking Row 1 is `3 / 4 = 0.75`. Across 4 independent draws, the probability Row 1 is never chosen is `(3 / 4)^4 = 81 / 256 = 0.31640625 ≈ 31.64%`.

</details>

---

### 15. Question

An ML engineer enables Out-of-Bag evaluation by setting `RandomForestClassifier(n_estimators=200, oob_score=True, random_state=42)` and inspecting `model.oob_score_` after `.fit(X_train, y_train)`.

Which two statements accurately explain how Out-of-Bag scoring works?

- [ ] **A.** Each training observation `x_i` is predicted using only the subset of trees whose bootstrap samples excluded `x_i`.
- [ ] **B.** Each training observation `x_i` is predicted using all `200` trees, including the trees that trained directly on `x_i`.
- [ ] **C.** Comparing every training row's OOB prediction against its true label `y_i` yields an internal, built-in estimate of generalization accuracy without carving out a separate validation split.
- [ ] **D.** OOB scoring requires setting `bootstrap=False` so that no duplicate rows bias the estimate.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C**

#### Explanations:
- **Option A (Correct):** To prevent memorization bias, a row `x_i` is only evaluated by trees that never saw `x_i` during training (its out-of-bag trees, roughly `36.8%` of the forest).
- **Option B (Incorrect):** Including in-bag trees would evaluate trees on rows they memorized during training, inflating the score severely.
- **Option C (Correct):** Because every training sample gets an unseen prediction from its OOB sub-ensemble, `oob_score_` acts like a fast built-in cross-validation estimate of out-of-sample performance.
- **Option D (Incorrect):** OOB scoring *requires* `bootstrap=True`. Without bootstrapping, no rows are left out of any tree.

</details>

---

### 16. Question

A 5-tree Random Forest is fitted with `bootstrap=True` and `oob_score=True` on a binary classification dataset (`0` vs. `1`). Training sample `x_7` has true label `y_7 = 1`. The table below records whether `x_7` appeared in each tree's bootstrap sample and what class each tree predicts for `x_7`:

| Tree | `x_7` in Bootstrap Sample? | Tree Prediction for `x_7` |
| :--- | :---: | :---: |
| Tree 1 | Yes (In-Bag) | `1` |
| Tree 2 | No (Out-of-Bag) | `0` |
| Tree 3 | Yes (In-Bag) | `1` |
| Tree 4 | No (Out-of-Bag) | `0` |
| Tree 5 | No (Out-of-Bag) | `1` |

What is the Out-of-Bag (OOB) majority-vote prediction for `x_7`, and is it counted as correct in `oob_score_`?

- [ ] **A.** Predicted `1` (correct), because 3 out of all 5 trees predicted `1`.
- [ ] **B.** Predicted `0` (incorrect), because only Trees 2, 4, and 5 excluded `x_7`, voting `0`, `0`, and `1` (2 votes for `0` vs. 1 vote for `1`).
- [ ] **C.** Predicted `1` (correct), because Trees 1 and 3 had `x_7` in-bag and therefore receive double weight.
- [ ] **D.** Undefined, because at least 4 out-of-bag trees are required before an OOB vote can be computed.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Counting Trees 1 and 3 uses in-bag trees that already trained on `x_7`, violating the definition of an out-of-bag prediction.
- **Option B (Correct):** Only Trees 2, 4, and 5 left `x_7` out of their bootstrap samples. Their votes are `0`, `0`, and `1`, giving a majority OOB prediction of `0`. Since the true label is `y_7 = 1`, `x_7` is counted as an OOB misclassification.
- **Option C (Incorrect):** In-bag trees receive *zero* weight in the OOB prediction for `x_7`, never double weight.
- **Option D (Incorrect):** Any observation left out-of-bag by at least 1 tree receives an OOB prediction (though more trees make the estimate far less noisy).

</details>

---

### 17. Question

A developer writes the following scikit-learn snippet to train a Random Forest without row sampling while still requesting an out-of-bag validation score:

```python
from sklearn.ensemble import RandomForestClassifier

rf = RandomForestClassifier(
    n_estimators=100,
    bootstrap=False,
    oob_score=True,
    random_state=42
)
rf.fit(X_train, y_train)
```

What happens when `rf.fit(X_train, y_train)` executes?

- [ ] **A.** Scikit-learn raises a `ValueError` because out-of-bag estimation is only available when `bootstrap=True`.
- [ ] **B.** Scikit-learn silently uses `X_test` as the out-of-bag set instead.
- [ ] **C.** `rf.oob_score_` automatically evaluates to `1.0` because every tree sees every row.
- [ ] **D.** Scikit-learn automatically overrides `bootstrap=False` to `bootstrap=True` and completes without error.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** When `bootstrap=False`, every tree is trained on the entire training dataset, leaving zero out-of-bag observations. Scikit-learn immediately raises `ValueError: Out of bag estimation only available if bootstrap=True`.
- **Option B (Incorrect):** `rf.fit(X_train, y_train)` has no access to `X_test` and never pulls external variables implicitly.
- **Option C (Incorrect):** Scikit-learn refuses to produce a misleading `1.0` OOB score; it throws a `ValueError` during parameter validation.
- **Option D (Incorrect):** Scikit-learn raises an explicit error rather than silently mutating the user's `bootstrap=False` configuration.

</details>

---

### 18. Question

An engineer fits a Random Forest on a training dataset with `1,000` rows using:

```python
rf = RandomForestClassifier(
    n_estimators=200,
    bootstrap=True,
    max_samples=0.6,
    random_state=42
)
```

How many rows are sampled (with replacement) to train each individual tree, and what is the primary effect of lowering `max_samples` from `1.0` to `0.6`?

- [ ] **A.** `60` rows per tree; lowering `max_samples` always forces every tree to grow deeper.
- [ ] **B.** `400` rows per tree; `max_samples=0.6` specifies the fraction of rows *excluded* from each tree.
- [ ] **C.** `600` rows per tree; each tree trains faster and trees become more diverse (lower correlation), though setting `max_samples` too small can increase bias.
- [ ] **D.** `1,000` rows per tree; `max_samples` only caps the number of rows allowed during `.predict()`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `0.6 × 1,000 = 600` rows, not `60`, and fewer rows per tree generally result in slightly *shallower* trees, not deeper ones.
- **Option B (Incorrect):** `max_samples=0.6` specifies the fraction of training rows *drawn* (`60% = 600`), not the fraction excluded.
- **Option C (Correct):** When `max_samples` is a float in `(0.0, 1.0]`, scikit-learn draws `round(max_samples × N)` rows with replacement (`0.6 × 1,000 = 600` rows per tree). Smaller subsamples speed up fitting and reduce overlap between trees (decorrelation), trading a slight potential rise in bias for lower variance.
- **Option D (Incorrect):** `max_samples` applies strictly to bootstrap sampling during `.fit()`, never to `.predict()`.

</details>

---

### 19. Question

A team uses `oob_score=True` during iterative model experimentation on a 500-row medical dataset.

Which two statements represent valid practical caveats or facts about `oob_score=True`?

- [ ] **A.** Setting `oob_score=True` makes it safe to fit feature selection and target encoding on the entire dataset before `train_test_split` without causing data leakage.
- [ ] **B.** If `n_estimators` is very small (for example, `n_estimators=3`), some training rows may randomly land in-bag for all trees, triggering a scikit-learn `UserWarning` about missing OOB predictions.
- [ ] **C.** Turning on `oob_score=True` alters the Gini impurity formula inside every tree split, producing different fitted trees than `oob_score=False`.
- [ ] **D.** `oob_score_` is a convenient validation metric during hyperparameter tuning, but a completely separate unseen `X_test` holdout set should still be retained for final reporting.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B, D**

#### Explanations:
- **Option A (Incorrect):** Preprocessing fitted on the full dataset leaks information across all rows, which also compromises OOB estimates; `oob_score=True` does not cure preprocessing leakage.
- **Option B (Correct):** With `n_estimators=3`, each row has a `(0.632)³ ≈ 25.2%` chance of appearing in all 3 bootstrap samples, leaving zero OOB trees for roughly a quarter of the dataset and triggering a `UserWarning`.
- **Option C (Incorrect):** `oob_score=True` is purely a post-fit bookkeeping/evaluation step; with the same `random_state`, the fitted trees are identical whether `oob_score` is `True` or `False`.
- **Option D (Correct):** Repeatedly tuning hyperparameters against `oob_score_` can subtly overfit to the training set's OOB estimate; keeping a clean untouched `X_test` ensures an unbiased final performance check.

</details>

---

### 20. Question

Compare a standard `BaggingClassifier(estimator=DecisionTreeClassifier(), n_estimators=100)` (with default `max_features=1.0`) against a `RandomForestClassifier(n_estimators=100)` (with default `max_features="sqrt"`).

What key mechanism distinguishes a Random Forest from plain Bagging of Decision Trees?

- [ ] **A.** Plain Bagging uses Logistic Regression, whereas Random Forest uses Decision Trees.
- [ ] **B.** Plain Bagging cannot use bootstrap row sampling, whereas Random Forest introduces bootstrap row sampling.
- [ ] **C.** Random Forest trains trees sequentially with boosting weights, whereas plain Bagging trains them in parallel.
- [ ] **D.** Both use bootstrap row sampling, but Random Forest additionally selects a random subset of features (`max_features`) at every node split to further decorrelate the trees.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **D**

#### Explanations:
- **Option A (Incorrect):** Both configurations specified in the prompt use `DecisionTreeClassifier` as their base learner.
- **Option B (Incorrect):** Bootstrap row sampling is the core defining feature of *both* plain Bagging and Random Forest.
- **Option C (Incorrect):** Both plain Bagging and Random Forest train trees independently in parallel; neither uses sequential boosting weights.
- **Option D (Correct):** Random Forest is literally "Bagging of Decision Trees + random feature subsampling at every split." That extra feature randomness prevents strong predictors from making every tree look alike.

</details>

---
