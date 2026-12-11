# Clustering (Part 2)

## [](https://students.masaischool.com/resources/171313?tab=notes#1-what-youll-learn-in-this-section)1. What You'll Learn in This Section

In this lesson, you'll learn to:

- Split a dataset into training and test sets with `train_test_split`, using `test_size` and `random_state` correctly
- Build a random forest classifier and explain how its many trees make a combined decision
- Read a linear regression model's coefficients and intercept, and compare `model.score` with `r2_score`
- Compare Lasso, Ridge, Elastic Net and the SGD regressor with a simple loop, then plan your own practice on Kaggle

## [](https://students.masaischool.com/resources/171313?tab=notes#2-detailed-explanation)2. Detailed Explanation

This lesson answers a set of common questions about supervised machine learning in scikit-learn. You'll move from splitting your data, to training models, to judging how good they are. Let's take them one at a time.

Here's the big picture of the workflow you'll build up:

```mermaid
flowchart LR
    fullData["Full dataset: features X and target y"] --> splitStep["train_test_split with test_size and random_state"]
    splitStep --> trainSet["Training set: X_train, y_train"]
    splitStep --> testSet["Test set: X_test, y_test"]
    trainSet --> fitStep["model.fit on training data"]
    fitStep --> predictStep["model.predict on X_test"]
    testSet --> predictStep
    predictStep --> scoreStep["Score the model, for example R squared"]

```

### [](https://students.masaischool.com/resources/171313?tab=notes#splitting-data-with-train_test_split)Splitting data with train_test_split

The **`train_test_split`** function, from `sklearn.model_selection`, splits arrays or matrices into random train and test subsets. You pass it your feature array `X` and your target array `y`, and it hands back four pieces.

```python
from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=1
)
```

The **`test_size`** parameter sets how much data goes to testing. When it's a float, it must lie between 0 and 1, and it means the fraction of rows sent to the test set. So `0.2` sends 20% of rows to testing and keeps 80% for training.

Two quick examples make this concrete:

| Data                | Split    | Training rows | Test rows |
| ------------------- | -------- | ------------- | --------- |
| The numbers 1 to 10 | 20% test | 8             | 2         |
| 1,000 rows          | 80-20    | 800           | 200       |

Once the split is done, the model learns only from the training data. That means `model.fit` receives `X_train` and `y_train`, never the test data.

**Watch out for:** passing the test data into `model.fit`. The test set exists so you can check the model on rows it has never seen.

### [](https://students.masaischool.com/resources/171313?tab=notes#why-random_state-matters)Why random_state matters

The split picks rows at random. Without a fixed **`random_state`**, each run can put different rows into the test set, so your results change from run to run. Setting `random_state` to a fixed number seeds the random number generator. After that, every run gets exactly the same split. So does every person who runs the same code on the same data.

A common question is "which number should I pick?" The number itself has no special meaning. Values like `1` or `42` both work fine. What matters is reusing the same value.

Here's how that plays out. Imagine two people fit the same regression model in two separate notebooks with the same `random_state`. They both get the same coefficient, for example `-7.1`. If one of them changes the value, the split changes, and the fitted values change too.

The scikit-learn glossary describes `random_state` as either a seed or a NumPy `RandomState` instance.

### [](https://students.masaischool.com/resources/171313?tab=notes#random-forests-many-trees-one-decision)Random forests: many trees, one decision

A **random forest** is an ensemble model. That means instead of relying on one decision tree, it builds many trees and combines their decisions. Pooling many trees makes the prediction more accurate. The **`n_estimators`** parameter sets how many trees to build, for example `100` or `200`.

```python
from sklearn.ensemble import RandomForestClassifier

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)
```

Let's walk through an example. Say your data has three features: age, salary and experience. Salary ranges roughly from 5,000 to 10,000, and experience runs from 0 to 10 years. You have 1,000 rows, split 800 for training and 200 for testing.

Each tree samples the data and the features differently, and it splits on different conditions. For instance:

- **Age:** greater than 30, less than 40, or greater than 50
- **Salary:** greater than some chosen value within the 5,000 to 10,000 range
- **Experience:** thresholds such as 6.1, 6.2, 6.3 or 7.1

Notice that the possible thresholds are effectively infinite. A numeric feature can be cut at any value. A split like "age greater than 18 and less than 25" is just one choice among many. This is exactly where `random_state` helps again. Fixing the classifier's `random_state` makes the forest choose the same samples and splits on every run.

You might wonder whether each tree uses different columns. Could a feature be left out entirely? For example, with 100 trees, perhaps only age and salary get used and experience never does. In practice, treat the choice of columns per tree as a black box. You don't control or inspect exactly which columns each tree picks.

### [](https://students.masaischool.com/resources/171313?tab=notes#f1-score-precision-and-recall)F1 score, precision and recall

The **F1 score** is a classification metric computed from **precision** and **recall**. All three come from the four counts in a **confusion matrix**:

- **True positives (TP)**
- **True negatives (TN)**
- **False positives (FP)**
- **False negatives (FN)**

The key idea is simple. Every classification score in this family is just a formula over these four counts. There is one core form of the F1 score, and it is built on precision and recall. Once you're comfortable reading the four counts, these metrics stop feeling mysterious.

### [](https://students.masaischool.com/resources/171313?tab=notes#linear-regression-coefficients-and-intercept)Linear regression: coefficients and intercept

**Linear regression** fits a straight line of the form `y = mx + c`. With several features, the same idea stretches into a multi-dimensional linear equation: `y = m1x1 + m2x2 + ... + c`.

The two parts have names:

- The **coefficients** are the `m` values (`m1`, `m2`, ...). Each one is the slope for its feature.
- The **intercept** is `c`. It's the value of `y` when every `x` is zero.

In scikit-learn, a fitted model exposes these as `coef_` and `intercept_`.

```python
from sklearn.linear_model import LinearRegression

model = LinearRegression()
model.fit(X_train, y_train)
print(model.coef_, model.intercept_)
y_pred = model.predict(X_test)
```

Reading them is straightforward. A coefficient of 10 means `y` rises by 10 for each unit increase in `x`. An intercept of -0.7 shifts the whole line down by 0.7.

### [](https://students.masaischool.com/resources/171313?tab=notes#modelscore-versus-r2_score)model.score versus r2_score

You'll often see two different ways to score a regression model, and it's natural to ask why. The good news is they measure the same thing.

- `model.score(X_test, y_test)` predicts internally and returns the **R²** score for a regression model.
- `r2_score(y_test, y_pred)` takes predictions you already made with `model.predict`.

```python
from sklearn.metrics import r2_score

print(model.score(X_test, y_test))
print(r2_score(y_test, y_pred))
```

Both calls measure R² on the same test data. One does the prediction step for you, and the other expects you to do it first.

### [](https://students.masaischool.com/resources/171313?tab=notes#beyond-plain-regression-lasso-ridge-elastic-net-and-sgd-regressor)Beyond plain regression: Lasso, Ridge, Elastic Net and SGD regressor

The `sklearn.linear_model` module holds more than plain linear regression. It also includes logistic regression, the Ridge classifier, Lasso, Ridge, Elastic Net and the SGD regressor.

Lasso, Ridge and Elastic Net all start from the same `y = mx + c` equation. What they add is an extra **penalty term** in the loss. This term is controlled by parameters such as alpha or an L2 setting. It helps control overfitting and underfitting, and so it changes accuracy.

Which one should you pick? That depends on your dataset. A practical approach is to write template code that loops over a list of models, fits each one and compares the scores.

```python
from sklearn.linear_model import LinearRegression, Ridge, Lasso, ElasticNet, SGDRegressor

models = [LinearRegression(), Ridge(), Lasso(), ElasticNet(), SGDRegressor()]
for m in models:
    m.fit(X_train, y_train)
    print(type(m).__name__, m.score(X_test, y_test))
```

Because every model shares the same `fit` and `score` methods, one short loop gives you a side-by-side comparison.

### [](https://students.masaischool.com/resources/171313?tab=notes#practising-on-kaggle)Practising on Kaggle

**Kaggle** is a platform for competitive machine learning practice. Think of it as LeetCode, but for machine learning. It offers:

- Datasets you can download as CSV files
- Hosted notebooks with runtimes, similar to Google Colab
- Discussion forums and challenges where others share better approaches
- Learn and practice sections, with problems like linear regression using gradient descent and NumPy or Pandas exercises

A good practice routine looks like this:

1. Download a dataset from Kaggle or scikit-learn as a CSV file.
2. Implement a model on it in Colab, VS Code or a Jupyter notebook.
3. If you're working inside a Kaggle notebook, import the dataset directly into a variable.

If you get stuck, raise your doubt as a ticket on the LMS portal, where a subject expert will answer it.

## [](https://students.masaischool.com/resources/171313?tab=notes#3-key-takeaways)3. Key Takeaways

- `train_test_split` divides `X` and `y` into train and test sets. `test_size=0.2` means 20% for testing, and `model.fit` only ever sees the training data.
- A fixed `random_state` makes splits and random forest choices repeatable. The exact number doesn't matter, only reusing it does.
- A random forest builds many trees (`n_estimators`) with different samples and splits, then combines their decisions for a more accurate prediction.
- Linear regression fits `y = mx + c`. Read slopes from `coef_` and the offset from `intercept_`. `model.score` and `r2_score` both report R² on the test data.
- Lasso, Ridge and Elastic Net add a penalty term to the same equation, so loop over several models and compare scores to pick one.

**Mental model:** Think of a random forest as a crowd of decision trees combining their decisions, and `random_state` as the fixed seed that makes the crowd behave the same way every run.
