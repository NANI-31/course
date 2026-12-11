# Random Forests & Ensemble Methods

> **Pre-Read — Academic Session 11.3** | Module 2: Classical ML

---

## Mental Map

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 55, 'rankSpacing': 65, 'diagramPadding': 24}}}%%
flowchart TB
linkStyle default stroke-width:3px
subgraph foundation[" Foundation "]
direction TB
    P0["<b>Previous Module</b><br/>Module 1: Foundations of Data<br/><i>Python & Pandas · SQL & Spreadsheets</i><br/><i>Learnt:</i> Python basics, control flow, data structures, NumPy, Pandas, visualization, EDA, SQL joins, spreadsheet formulas"]
    CURMOD["<b>Current Module Until<br/>Previous Session</b><br/><i>Module 2: Classical ML</i><br/>ML workflow & problem framing · preprocessing pipelines · Linear Regression · math of lines & gradient descent · Regularization · Logistic Regression · Classification Metrics · Decision Trees (Gini impurity, plot_tree, overfitting by depth) · Master Class: Probability & Counting"]
    CURSES["<b>Current Session</b><br/><b>Random Forests & Ensemble Methods</b><br/><i>Shift:</i> from trusting one decision tree to combining many trees for a steadier prediction<br/>RandomForestClassifier · bagging intuition · n_estimators & max_depth · feature_importances_ · comparison with a single decision tree · joblib model saving"]
end
subgraph value[" Value "]
direction LR
    CVAL["<b>Course Value</b><br/>Gives you a reliable, ready-to-deploy classifier to validate and tune with next session's cross-validation toolkit"]
    RVAL["<b>Real-Life Value</b><br/>The default go-to model for many real tabular-data problems: credit scoring, churn prediction, fraud flags"]
end
subgraph future[" Future Path "]
direction TB
    U0["<b>Upcoming Module</b><br/>Continuing Module 2: Classical ML<br/><i>Model Validation & Leakage</i><br/>Learn to evaluate any model — including this Random Forest — reliably, with cross-validation and leakage checks"]
end
START["Course Start"] ==>| Begin | CURMOD
CURMOD ==>| Progress | CURSES
CURSES ==>| Course Path | CVAL
CURSES ==>| Real-Life | RVAL
CURSES ==>| Next Module | U0
classDef prevBox fill:#E8F4FC,stroke:#2B6CB0,stroke-width:2px,color:#1A202C
classDef curModBox fill:#FFF8E6,stroke:#B7791F,stroke-width:2px,color:#1A202C
classDef curSessBox fill:#E6FFFA,stroke:#0D9488,stroke-width:3px,color:#1A202C
classDef valueBox fill:#F3E8FF,stroke:#7C3AED,stroke-width:2px,color:#1A202C
classDef futureBox fill:#ECFDF5,stroke:#047857,stroke-width:2px,color:#1A202C
classDef startBox fill:#F7FAFC,stroke:#4A5568,stroke-width:2px,color:#1A202C
class P0 prevBox
class CURMOD curModBox
class CURSES curSessBox
class CVAL,RVAL valueBox
class U0 futureBox
class START startBox

```

## [](https://students.masaischool.com/resources/169293?tab=notes#what-youll-learn)What You'll Learn

In this pre-read, you'll discover:

- **Understand** the bagging intuition behind a random forest — why many imperfect trees can outperform one carefully tuned tree
- **Implement** `RandomForestClassifier` and tune `n_estimators` and `max_depth`
- **Discover** how `feature_importances_` from a forest compares to a single decision tree's
- **Understand** where a random forest beats a single decision tree on performance and interpretability — and where it doesn't
- **Implement** saving and loading a trained model with `joblib`

---

## A. The Bagging Intuition: Why Many Trees Beat One Tree

> 💡 **Analogy:** Imagine asking one loan officer to approve or reject an application versus asking a panel of 100 loan officers, each trained slightly differently and shown a slightly different subset of past cases, then going with the majority vote. Any single officer might have quirky blind spots or have only seen a narrow slice of cases. The panel's majority vote smooths out those individual quirks — that's exactly what a random forest does with decision trees.

**A random forest trains many decision trees, each on a different random sample of the data and a different random subset of features, and combines their predictions by majority vote (for classification) — a technique called bagging (bootstrap aggregating).**

_(Session 11.1 link)_ You saw last session that a single decision tree can overfit badly as depth increases, memorizing quirks of the training data that don't generalize. A random forest attacks this same problem differently: instead of carefully limiting one tree's depth, it lets many trees each learn somewhat different (and individually imperfect) patterns, then averages out their individual mistakes through voting.

Two sources of randomness make each tree in the forest different from the others:

1. **Bootstrap sampling** — each tree trains on a random sample of the training rows, drawn _with replacement_ (so some rows appear multiple times, others not at all, for that particular tree).
2. **Random feature subsets** — at each split, each tree only considers a random subset of the available features, not all of them.

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 55, 'rankSpacing': 65, 'diagramPadding': 24}}}%%
flowchart TB
    A["Training data"] --> B["Bootstrap sample 1"]
    A --> C["Bootstrap sample 2"]
    A --> D["Bootstrap sample ... N"]
    B --> E["Tree 1"]
    C --> F["Tree 2"]
    D --> G["Tree N"]
    E --> H["Majority vote"]
    F --> H
    G --> H
    H --> I["Final prediction"]
    classDef n fill:#E6FFFA,stroke:#0D9488,stroke-width:2px,color:#1A202C
    class A,B,C,D,E,F,G,H,I n

```

> ⚠️ **Common trap:** Assuming each tree in a random forest sees the exact same data and just uses a different random seed. It's the opposite — every tree genuinely trains on a _different_ bootstrap sample and a _different_ random feature subset at each split. That deliberate diversity between trees is what makes the ensemble's combined vote more reliable than any single tree.

---

## B. Training a Random Forest and Comparing It to a Single Tree

Continuing with the loan-approval dataset (features: `age`, `income`, `credit_score`, `loan_amount`; target: `approved`):

```python
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier

single_tree = DecisionTreeClassifier(max_depth=5, random_state=42)
single_tree.fit(X_train, y_train)

rf = RandomForestClassifier(n_estimators=100, max_depth=5, random_state=42)
rf.fit(X_train, y_train)

print(f"Single tree: train_acc={single_tree.score(X_train, y_train):.4f} test_acc={single_tree.score(X_test, y_test):.4f}")
print(f"Random Forest: train_acc={rf.score(X_train, y_train):.4f} test_acc={rf.score(X_test, y_test):.4f}")
```

Actual output:

```
Single tree: train_acc=0.8083 test_acc=0.5667
Random Forest: train_acc=0.9083 test_acc=0.6167
```

At the same `max_depth=5`, the forest outperforms the single tree on **both** train and test accuracy here — the forest's combined vote across 100 trees generalizes better than any one of those trees would alone.

**`n_estimators`** controls how many trees the forest builds. Sweeping it shows diminishing returns:

```python
for n_est in [1, 5, 10, 50, 100, 200]:
    m = RandomForestClassifier(n_estimators=n_est, max_depth=5, random_state=42)
    m.fit(X_train, y_train)
    print(f"n_estimators={n_est}: train_acc={m.score(X_train, y_train):.4f} test_acc={m.score(X_test, y_test):.4f}")
```

Actual output:

```
n_estimators=1: train_acc=0.7083 test_acc=0.5333
n_estimators=5: train_acc=0.8250 test_acc=0.5167
n_estimators=10: train_acc=0.8792 test_acc=0.6000
n_estimators=50: train_acc=0.9042 test_acc=0.5333
n_estimators=100: train_acc=0.9083 test_acc=0.6167
n_estimators=200: train_acc=0.8958 test_acc=0.6333
```

Notice `n_estimators=1` is essentially just a single (bootstrap-sampled) tree, and its accuracy is close to the standalone single tree above. As the number of trees grows, performance generally improves and stabilizes — but the gains shrink and can even wobble slightly (compare `n_estimators=50` to `100` to `200`), which is why blindly maximizing `n_estimators` isn't automatically the right move; it mainly costs more training time past a certain point.

> ⚠️ **Common trap:** Assuming a higher `n_estimators` always means a strictly better model. The accuracy numbers above don't move monotonically upward — `n_estimators=50` actually scored lower on test accuracy than `n_estimators=10` here. More trees generally stabilize the _variance_ of the forest's predictions, but they don't guarantee a monotonic accuracy improvement on any one dataset.

---

## C. Feature Importance: Forest vs Single Tree

**A random forest's `feature_importances_` averages each feature's impurity-reduction contribution across every tree in the forest, giving a more stable estimate than relying on a single tree's importances.**

```python
for name, imp in zip(feature_cols, rf.feature_importances_):
    print(f"{name}: {imp:.4f}")
print("Sum:", rf.feature_importances_.sum())
```

Actual output:

```
age: 0.1832
income: 0.2778
credit_score: 0.3802
loan_amount: 0.1589
Sum: 1.0
```

_(Session 11.1 link)_ Just as with a single decision tree, these importances sum to 1 and represent each feature's share of the total impurity reduction — but here that share is averaged across all 100 trees in the forest, rather than depending on the specific splits chosen by one tree. This makes the forest's importance ranking generally more trustworthy: a single tree's importances can shift noticeably if you retrain it with a slightly different random seed or a slightly different subset of rows, while the forest's averaged importances are more stable run to run.

---

## D. Looking Inside the Forest: Individual Trees Still Disagree

**Even though the forest votes as a whole, its individual trees genuinely see different data and can disagree with each other — the forest's strength comes from combining these different (sometimes wrong) opinions, not from every tree already agreeing.**

```python
tree0 = rf.estimators_[0]
tree1 = rf.estimators_[1]

print("Tree 0 predictions on first 5 test rows:", tree0.predict(X_test.iloc[:5].values))
print("Tree 1 predictions on first 5 test rows:", tree1.predict(X_test.iloc[:5].values))
print("Forest (majority vote) predictions on first 5 test rows:", rf.predict(X_test.iloc[:5]))
```

Actual output:

```
Tree 0 predictions on first 5 test rows: [1. 1. 0. 0. 0.]
Tree 1 predictions on first 5 test rows: [1. 1. 0. 0. 0.]
Forest (majority vote) predictions on first 5 test rows: [1 1 0 1 1]
```

Trees 0 and 1 happen to agree with each other on these five rows, but the **forest's final vote differs from both of them** on the last two rows — because it's counting votes across all 100 trees in `rf.estimators_`, not just these first two. This is direct proof that the forest's prediction isn't simply "whatever the first tree said" — it's a genuine aggregate of many trees' individual (and sometimes differing) opinions.

---

## E. Performance vs Interpretability: Random Forest vs Single Decision Tree

**A random forest generally wins on predictive performance and stability, but a single decision tree wins on interpretability — you can trace one tree's root-to-leaf reasoning in plain language, but you can't do that cleanly for a vote across 100 trees.**

| Aspect                       | Single Decision Tree                                                | Random Forest                                                                          |
| ---------------------------- | ------------------------------------------------------------------- | -------------------------------------------------------------------------------------- |
| Typical accuracy             | Lower, more prone to overfitting at depth                           | Higher, more stable across different training runs                                     |
| Explaining one prediction    | Easy — trace the exact root-to-leaf path (Session 11.1)            | Hard — would need to summarize votes across 100 separate paths                        |
| Feature importance stability | Can shift noticeably with a different random seed                   | More stable, since it's averaged across many trees                                     |
| Training speed               | Fast — one tree                                                    | Slower — trains `n_estimators` trees                                                |
| Best suited for              | Situations demanding a fully transparent, explainable decision path | Situations where predictive performance matters more than tracing individual decisions |

> ⚠️ **Common trap:** Assuming a random forest is strictly "better" in every sense because it usually scores higher. In regulated domains (like loan approval, where a rejected applicant may have a right to an explanation), a single decision tree's plain-language traceability can be a genuine, non-negotiable requirement that a random forest's opaque majority vote can't satisfy as cleanly.

---

## F. Saving and Loading a Trained Model with `joblib`

**`joblib` serializes a trained scikit-learn model to disk, so you can train once and reuse the exact same fitted model later without retraining.**

```python
import joblib

joblib.dump(rf, 'random_forest_model.joblib')

loaded_rf = joblib.load('random_forest_model.joblib')

original_preds = rf.predict(X_test)
loaded_preds = loaded_rf.predict(X_test)
print(np.array_equal(original_preds, loaded_preds))
```

Actual output:

```
True
```

The loaded model produces **identical** predictions to the original — `joblib` preserves every learned parameter exactly, including all 100 trees' individual bootstrap samples and split thresholds. This is the standard way to move a trained model from a training notebook into a deployed application without retraining it every time the application starts.

> ⚠️ **Common trap:** Using Python's general-purpose `pickle` module instead of `joblib` for large scikit-learn models. `joblib` is optimized specifically for objects containing large NumPy arrays (which a random forest's many trees certainly are), and is both faster and more memory-efficient for this use case than plain `pickle`.

---

## Quick Reference — Random Forest vs Single Decision Tree

| Your situation                                            | Use this                                             | Because                                                                         |
| --------------------------------------------------------- | ---------------------------------------------------- | ------------------------------------------------------------------------------- |
| Need the best raw predictive performance on tabular data  | Random Forest                                        | Averaging many trees generally reduces overfitting and improves generalization  |
| Need to explain one specific prediction in plain language | Single Decision Tree                                 | One clear root-to-leaf path, unlike a 100-tree vote                             |
| Need stable feature importance rankings                   | Random Forest                                        | Importances are averaged across many trees, less sensitive to one tree's quirks |
| Limited training time or compute budget                   | Single Decision Tree (or a smaller `n_estimators`) | One tree trains far faster than 100                                             |
| Deploying a trained model into an application             | `joblib.dump` / `joblib.load`                    | Preserves the exact fitted model without retraining                             |

## [](https://students.masaischool.com/resources/169293?tab=notes#practice-exercises)Practice Exercises

1. Train a single `DecisionTreeClassifier` and a `RandomForestClassifier` with the same `max_depth` on the loan-approval dataset. Compare their train and test accuracy, as shown in Section B.
2. Sweep `n_estimators` across `[1, 5, 10, 50, 100, 200]` and plot (or tabulate) how train and test accuracy change. At what point do the gains start to level off?
3. Print `feature_importances_` for both a single tree and a random forest trained on the same data. Which feature's importance changes the most between the two?
4. Access `rf.estimators_[0]` and `rf.estimators_[1]`, and compare their predictions on the same 5 test rows to the forest's overall prediction, as shown in Section D.
5. Save a trained random forest with `joblib.dump`, reload it with `joblib.load`, and confirm its predictions exactly match the original model's.
