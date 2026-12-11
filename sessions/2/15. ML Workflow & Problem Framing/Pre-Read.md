# ML Workflow & Problem Framing

---

## Mental Map

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 55, 'rankSpacing': 65, 'diagramPadding': 24}}}%%
flowchart TB
linkStyle default stroke-width:3px

subgraph foundation[" Foundation "]
direction TB
    P0["<b>Previous Module</b><br/>Foundations of Data<br/><i>[Python · Data · SQL/Sheets]</i><br/><i>Learnt:</i> Python, NumPy, Pandas, EDA<br/>SQL joins, VLOOKUP, pivot tables<br/>Descriptive stats, visualization"]
    CURMOD["<b>Current Module Begins<br/>Here</b><br/><i>Module 2: Classical ML</i><br/>First stop: how to even set up<br/>an ML problem correctly<br/>before touching any model"]
    CURSES["<b>Current Session</b><br/><b>ML Workflow &<br/>Problem Framing</b><br/><i>Shift:</i> from analysing data<br/>to framing it as a learnable problem<br/>Supervised/Unsupervised · Split · CV · Metrics"]
end

subgraph value[" Value "]
direction LR
    CVAL["<b>Course Value</b><br/>Sets up every model you'll<br/>train for the rest of Module 2"]
    RVAL["<b>Real-Life Value</b><br/>Stops you from building the<br/>wrong kind of model for the problem"]
end

subgraph future[" Future Path "]
direction TB
    U0["<b>Next Session</b><br/>Data Preparation for ML<br/><i>[Pipelines · Encoding · Scaling]</i><br/>SimpleImputer, OneHotEncoder,<br/>StandardScaler, ColumnTransformer"]
end

P0 ==>| Foundation | CURMOD
CURMOD ==>| Progress | CURSES
CURSES ==>| Course Path | CVAL
CURSES ==>| Real-Life | RVAL
CURSES ==>| Next Session | U0

classDef prevBox fill:#E8F4FC,stroke:#2B6CB0,stroke-width:2px,color:#1A202C
classDef curModBox fill:#FFF8E6,stroke:#B7791F,stroke-width:2px,color:#1A202C
classDef curSessBox fill:#E6FFFA,stroke:#0D9488,stroke-width:3px,color:#1A202C
classDef valueBox fill:#F3E8FF,stroke:#7C3AED,stroke-width:2px,color:#1A202C
classDef futureBox fill:#ECFDF5,stroke:#047857,stroke-width:2px,color:#1A202C
class P0 prevBox
class CURMOD curModBox
class CURSES curSessBox
class CVAL,RVAL valueBox
class U0 futureBox

```

## What You'll Learn

In this pre-read, you'll discover:

- How to tell **supervised** and **unsupervised** learning apart, and frame a business problem as the correct ML problem type
- How to tell **regression** and **classification** apart — the two flavors of supervised learning
- How to split data into **train/validation/test** sets using `sklearn`, and why holding data back matters
- How to set a **baseline** before training any real model
- How to use **cross-validation** (`cross_val_score`) to get a reliable performance estimate
- How to **justify a metric choice** based on the type of problem you're solving

---

## A. Supervised vs Unsupervised Learning — Framing the Problem Type

> 💡 **Analogy:** A student studying with an answer key learns very differently from a student sorting a pile of unlabeled photos into groups by similarity alone. The first student always knows if they're right; the second only sees patterns. Machine learning has both kinds of students.

**One-line definition:** **Supervised learning** trains a model on data that already has the correct answer (the "label") attached to each example, so the model learns to predict that label on new data. **Unsupervised learning** trains a model on data with no labels at all, so the model can only find structure or grouping on its own.

```python
# Supervised: every row has a known outcome (the label) to learn from
# X = features, y = the label the model is trying to predict
X_supervised = df[["age", "income", "tenure_months"]]
y_supervised = df["churned"]          # <- the answer key

# Unsupervised: there is no "answer key" column at all
X_unsupervised = df[["age", "income", "tenure_months"]]
# no y here — the model just looks for structure in X on its own
```

**Framing a business problem correctly starts with one question:** *do I have a labeled outcome I'm trying to predict?*

- "Will this customer churn?" → the historical data has a churned/not-churned column → **supervised**
- "Which customers naturally group together by behavior?" → there's no "correct group" column to check against → **unsupervised**

> ⚠️ **Common trap:** Treating a problem as supervised just because the data is "labeled-looking" (e.g., a customer ID or a category column) without checking whether that column is actually the outcome you want to predict. The label has to be the thing you're trying to forecast — not just any column in the table.

---

## B. Regression vs Classification — Two Flavors of Supervised Learning

> 💡 **Analogy:** Asking "how much will this house sell for?" expects a number on a continuous scale. Asking "will this house sell within 30 days?" expects one of a fixed set of answers (yes/no). Same house, same data — two completely different kinds of question.

**One-line definition:** **Regression** predicts a continuous numeric value (a price, a temperature, a count). **Classification** predicts which of a fixed set of categories an example belongs to (a yes/no, a category label, a class among several).

```python
# Regression target: continuous numeric value
y_regression = df["sale_price"]              # e.g., 245000, 310500, 189900 ...

# Classification target: a fixed set of categories
y_classification = df["will_sell_in_30_days"]  # e.g., "Yes" / "No"
```

Framing the problem correctly here decides everything downstream — which model class is even appropriate, and later, which metric makes sense to evaluate it with (covered in Section F).

> ⚠️ **Common trap:** Treating a numeric-looking target as automatically a regression problem. A column like `star_rating` (1–5) or `risk_tier` (Low/Medium/High) is often better framed as classification, since the values are really discrete categories, not a continuous scale.

---

## C. Train/Validation/Test Split with sklearn

> 💡 **Analogy:** A teacher wouldn't grade a student using the exact same questions the student practiced on — that only proves they memorized the answers, not that they understood the material. A model needs to be tested on data it has never seen, the same way.

**One-line definition:** Splitting data into **train**, **validation**, and **test** sets keeps some data completely hidden from the model during training, so its performance can be honestly checked on examples it has never encountered.

```python
from sklearn.model_selection import train_test_split

# First split: separate out a test set the model will never touch until the very end
X_train_full, X_test, y_train_full, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Second split: carve a validation set out of what's left, for tuning decisions
X_train, X_val, y_train, y_val = train_test_split(
    X_train_full, y_train_full, test_size=0.25, random_state=42
)

print(len(X_train), len(X_val), len(X_test))
# roughly 60% train / 20% validation / 20% test of the original data
```

- **Train** — what the model actually learns from.
- **Validation** — used to make decisions along the way (comparing models, tuning settings) without touching the test set.
- **Test** — touched only once, at the very end, to report a final, honest performance number.

> ⚠️ **Common trap:** Peeking at the test set — even once — to make a decision (like picking a model or a setting) quietly turns it into another validation set. Once that happens, the "final" performance number is no longer a trustworthy estimate of how the model will do on truly new data.

---

## D. Baselines — The Bar Any Model Must Clear

> 💡 **Analogy:** Before praising a student for scoring 70%, it helps to know what score you'd get by guessing randomly, or by always picking the most common answer. If random guessing already gets 65%, a 70% is barely an achievement.

**One-line definition:** A **baseline** is the simplest possible prediction strategy — often just guessing the most frequent class or the average value — used as a floor that any real model must beat to prove it has actually learned something.

```python
from sklearn.dummy import DummyClassifier, DummyRegressor

# Classification baseline: always predict the most frequent class
# (using the classification split from Section C: y_train / y_val = "churned")
baseline_clf = DummyClassifier(strategy="most_frequent")
baseline_clf.fit(X_train, y_train)
print(baseline_clf.score(X_val, y_val))   # accuracy of doing nothing clever at all

# Regression baseline: always predict the mean of the training target
# (a separate split, this time on a numeric target such as "sale_price")
X_train_reg, X_val_reg, y_train_reg, y_val_reg = train_test_split(
    X, df["sale_price"], test_size=0.25, random_state=42
)
baseline_reg = DummyRegressor(strategy="mean")
baseline_reg.fit(X_train_reg, y_train_reg)
print(baseline_reg.score(X_val_reg, y_val_reg))   # R² of the simplest possible guess
```

If a trained model can't beat its baseline by a meaningful margin, that's a sign the features, the framing, or the data itself need a second look before investing more effort in modeling.

> ⚠️ **Common trap:** Skipping the baseline entirely and jumping straight to a "sophisticated" model. Without a baseline, there's no way to tell whether 85% accuracy is genuinely impressive or barely better than guessing — it depends entirely on how imbalanced the classes are.

---

## E. Cross-Validation — Getting a Reliable Performance Estimate

> 💡 **Analogy:** Judging a runner's speed from a single race can be misleading — maybe it was an unusually windy day. Timing them across five separate races and averaging the results gives a far more trustworthy picture of how fast they really are.

**One-line definition:** **Cross-validation** repeats the train/evaluate process multiple times on different slices of the data and averages the results, so the final performance estimate doesn't depend on the luck of one particular split.

```python
from sklearn.model_selection import cross_val_score
from sklearn.linear_model import LogisticRegression

model = LogisticRegression(max_iter=1000)

scores = cross_val_score(model, X_train_full, y_train_full, cv=5)

print(scores)          # one score per fold, e.g. [0.81, 0.79, 0.83, 0.80, 0.82]
print(scores.mean())   # the average — a much more stable estimate than any single split
```

`cv=5` means the data is split into 5 folds; the model is trained on 4 folds and evaluated on the 1 held-out fold, five times over, rotating which fold is held out each time — so every row gets used for evaluation exactly once.

> ⚠️ **Common trap:** Relying on a single `train_test_split` result to decide "this model is better than that one." A single split can make a mediocre model look great — or a good model look mediocre — purely by chance. `cross_val_score` averages that luck out.

---

## F. Metric Selection — Matching the Metric to the Problem

> 💡 **Analogy:** Using a bathroom scale to check someone's height would give you a number — just not a meaningful one. The measurement tool has to match the thing actually being measured.

**One-line definition:** **Metric selection** means choosing an evaluation measure that matches both the problem type (regression vs classification) and the specific business goal, since the "best" model can change depending on which metric is used to judge it.

```python
from sklearn.metrics import mean_absolute_error, r2_score, accuracy_score, f1_score

# Regression: numeric target -> numeric error metrics
y_pred_reg = baseline_reg.predict(X_val_reg)
print(mean_absolute_error(y_val_reg, y_pred_reg))   # average size of the error, in the target's units
print(r2_score(y_val_reg, y_pred_reg))              # how much variance the model explains

# Classification: categorical target -> classification metrics
y_pred_clf = baseline_clf.predict(X_val)
print(accuracy_score(y_val, y_pred_clf))        # overall % correct
print(f1_score(y_val, y_pred_clf, average="weighted"))  # balances precision and recall
```

Justifying a metric means connecting it back to the problem framing from Sections A and B — a regression problem needs an error-based metric (like MAE), a classification problem needs a correctness-based metric (like accuracy or F1) — and further, to the business goal behind the model.

> ⚠️ **Common trap:** Defaulting to accuracy for every classification problem. On an imbalanced dataset (say, 95% of customers don't churn), a model that always predicts "no churn" scores 95% accuracy while being completely useless — a case where accuracy quietly hides the real performance.

---

## Quick Reference — Which Step Am I On?

| Your situation                                   | Use this                                    | Because                                                  |
| ------------------------------------------------ | ------------------------------------------- | -------------------------------------------------------- |
| Deciding if there's a labeled outcome to predict | Supervised vs Unsupervised framing          | Determines whether you even have a "y" to train against  |
| The target is a number vs a category             | Regression vs Classification framing        | Determines which model family and metrics apply          |
| About to train any model at all                  | Train/val/test split                        | Keeps a truly unseen set aside for an honest final check |
| Before trusting any "good" score                 | A baseline (DummyClassifier/DummyRegressor) | Shows whether the model beat simply guessing             |
| Comparing two models or settings                 | Cross-validation (`cross_val_score`)      | Averages out the luck of any single data split           |
| Reporting or comparing performance               | The right metric for the problem type       | The wrong metric can make a bad model look good          |

---

## Practice Exercises

**1. Pattern Recognition** In Section A, the deciding question was "do I have a labeled outcome I'm trying to predict?" Take a scenario — predicting next month's sales vs. grouping customers by browsing behavior — and identify which one is supervised and which is unsupervised, and why.

**2. Concept Detective** A classmate says, "Regression and classification are basically the same thing, they both just predict an output." Explain in one or two sentences why the type of output actually matters.

**3. Real-Life Application** Describe a real situation (outside of ML) where judging performance without a baseline — the way Section D warns against — could lead someone to celebrate a result that isn't actually good.

**4. Spot the Error** A developer trains a model, tunes its settings by repeatedly checking performance on the test set, then reports that same test score as the "final" result. Using Section C, explain what went wrong.

**5. Planning Ahead** You're asked to build a model that predicts whether a loan application will default (Yes/No), and only 3% of applications in the historical data actually defaulted. Using Sections D, E, and F, describe which steps you'd take before trusting any accuracy number this model reports.

---

> You now understand how to frame an ML problem before ever training a model: telling supervised from unsupervised, regression from classification, splitting data so evaluation stays honest, setting a baseline to beat, using cross-validation for a stable performance estimate, and picking a metric that actually matches the problem. Next up: **Data Preparation for ML**, where this correctly-framed problem gets its data cleaned, encoded, and scaled for training.
