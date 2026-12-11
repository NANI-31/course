# Linear Regression

## 1. What You'll Learn in This Section

In this lesson, you'll learn to:

- Explain machine learning as pattern recognition and connect that idea to linear regression.
- Build the line equation `y = mx + c` and extend it to multiple predictors.
- Derive and apply the gradient-descent update rule that fits a line to data, step by step.
- Train, predict with, and evaluate a scikit-learn `LinearRegression` model on a housing dataset.

## 2. Detailed Explanation

### Machine learning as pattern recognition

At its core, a machine learning model looks for a pattern in data and uses that pattern to predict future values. Think of the sequence 1, 3, 5, 7, 9 — each term is 2 more than the last, so you can predict the next term without being told the rule explicitly. The sequence 2, 4, 6, 8, 10 follows the same idea. Real-world data almost never comes with such an obvious rule, and the pattern might depend on one variable or on several variables at once. Whatever the case, the underlying goal stays the same: learn the relationship between inputs and an output well enough to predict new outputs.

### The housing price example and correlation

The running example for this lesson is a housing dataset with four columns: **square feet** (the size of the house), **bedrooms** (number of bedrooms), **age (years)** (age of the house), and **price (in lakhs)** — the value to be predicted.

- If only square feet is used to predict price, that's a **single-variable (simple) linear regression** problem.
- If square feet, bedrooms, and age are all used together, that's a **multiple linear regression** problem.

Before building any model, it helps to check whether the input variables show a **correlation** with the target — a measure of how strongly two variables move together. Correlation is the first clue about whether a variable is likely to be a useful predictor.

### Simple linear regression: y = mx + c

Linear regression starts from the equation of a straight line:

```text
y = mx + c
```

- **m** is the **slope** — how much y changes for a unit change in x.
- **c** is the **intercept** (constant) — the value of y when x is 0.

Any relationship between one input and one output that a straight line can approximate is a case of linear regression. Applied to the housing example with a single predictor: `price = m × (square feet) + c`.

This simple algebraic relationship is the foundation for the whole method. The same mathematical building blocks — line equations, slopes, and eventually matrix operations and linear algebra for higher dimensions — underlie not just linear regression but deep learning and other machine learning methods too. It's one of the most basic building blocks in the field, so it's worth getting comfortable with it here.

### Multiple linear regression: from line to plane

When more than one input variable is involved, the equation extends to:

```text
y = m1*x1 + m2*x2 + m3*x3 + c
```

Applied to the housing example with three predictors:

```text
price = m1*(square feet) + m2*(bedrooms) + m3*(age years) + c
```

Each input variable gets its own multiplier. With one variable, the best-fit relationship is a line. With multiple variables, the same idea generalizes to a plane (or a higher-dimensional surface) instead of a single line.

### The best-fit line and error

Picture a scatter plot where the actual (observed) values are red points and the model's predicted values are black points lying exactly on the fitted line. The line itself is an infinite collection of points — every possible predicted value for every possible x. For any given data point:

| Point                        | Meaning                                                           |
| ---------------------------- | ----------------------------------------------------------------- |
| Red point                    | The **observed value** — the real, original y for that x |
| Black point on the line      | The **predicted value** (y-cap) for that x                |
| Vertical offset between them | The **error**, also called the **residual**         |

For example, if the actual value is 100 and the model predicts 200, the error for that point is 100 — the size of the gap between observed and predicted.

No single straight line can pass through every data point exactly. The goal of linear regression is to find the one line that minimizes the overall (average) distance between the observed points and the line — the **best-fit line**. You could find it using calculus, coordinate geometry, or matrix analysis; this lesson focuses on a calculus-based, iterative approach that builds intuition step by step.

**Watch out for:** an **outlier** — a data point that falls noticeably away from the overall pattern followed by the rest of the data. A fitted line can be pulled or distorted by unusual points like these.

### Setting up the from-scratch update loop

Rather than solving for the best slope in one step, you can find it by starting from an arbitrary value and repeatedly nudging it until it converges on a good value. Here's the setup:

- **m** can, in principle, be any real number, from negative infinity to positive infinity. The algorithm just needs a starting point — for example, m = 0.
- The **learning rate** controls how big each update step is. A starting example value is 0.01.
- The number of update iterations (**steps**) is fixed in advance — 1000 steps, for example — and the parameter updates once per step.
- For this demonstration, two small custom lists stand in for real data: a list of x values and a list of y values, each of length 12 (you'd confirm this by checking `len(x_values) == len(y_values)`). These illustrate the mechanics of the update process, separate from the housing dataset.

For this simplified demonstration, predictions use the no-intercept form `y = mx`:

```python
# predicted y for every x, using the current value of m
predictions = [m * x for x in x_values]
```

Walking through predictions and errors together, element by element, relies on Python's **`zip()`** function, which pairs up corresponding elements from two lists into tuples. For example, zipping `[1, 2, 3]` with `[10, 20, 30]` produces `(1, 10), (2, 20), (3, 30)`.

The error at each point is the difference between the predicted value and the actual (observed) value:

```python
# error = predicted value minus the actual (observed) value
errors = [p - y for p, y in zip(predictions, y_values)]
```

### Why squared loss instead of absolute loss

Simply averaging `predicted − actual` doesn't work well as a measure of overall error, because positive and negative differences cancel out. Two fixes address this: taking the **absolute value** of the difference (`|A − B|`), or **squaring** the difference (`(A − B)²`).

Squaring is generally preferred, for three reasons:

- It guarantees a positive value, so errors never cancel each other out.
- It follows from the reasoning behind maximum likelihood estimation — under the common assumption that prediction errors are normally distributed, minimizing squared error turns out to be equivalent to maximizing the likelihood of the observed data.
- Most importantly for the optimization method used here, it is smoothly **differentiable**.

The absolute value function is not differentiable, which rules it out. Since the whole method depends on taking a derivative of the loss, squared loss is the practical choice.

### The loss function and deriving the gradient

The loss (error) function used is a version of mean squared error, with a `1/2` factor included specifically to simplify the calculus:

```text
L = 1/2 * (y_cap - y)^2      where y_cap = m*x
```

The `1/2` is chosen because differentiating a square brings down a factor of 2, which then cancels with the `1/2`, leaving a clean derivative:

```text
dL/dm = (y_cap - y) * x
      = error * x
```

Averaged across all data points, this becomes the **gradient**:

```text
gradient = (1/N) * sum(error * x)   for every (error, x) pair
```

In code:

```python
# average of (error * x) across all points
gradient = sum(e * x for e, x in zip(errors, x_values)) / len(x_values)
```

The gradient tells you the **direction** in which the loss increases. Since the goal is to **minimize** the loss, you update the parameter in the *opposite* direction of the gradient — which is why the update rule subtracts the gradient rather than adding it.

### The update rule and learning rate trade-offs

```python
m = m - learning_rate * gradient
```

This single line repeats for every step (for example, 1000 times): recompute predictions from the current m, recompute errors, recompute the gradient, then update m. Over many iterations, m moves toward the value that minimizes the loss.

Walking through the first couple of iterations by hand: with m starting at 0, every prediction is 0, so every error equals the negative of the actual y value. The gradient computed from these errors is negative. Subtracting a negative gradient, scaled by the learning rate, increases m on the first update — moving it away from 0 toward a better value. Repeating this process steadily reduces the loss.

The diagram below shows this loop:

```mermaid
flowchart TD
    A["Start: pick m, e.g. m = 0"] --> B["Generate predictions: y = m * x"]
    B --> C["Compute errors: predicted - actual"]
    C --> D["Compute gradient: average of error * x"]
    D --> E["Update rule: m = m - learning_rate * gradient"]
    E --> F{"Reached fixed number of steps?"}
    F -- "No" --> B
    F -- "Yes" --> G["Converged m: best-fit slope"]

```

The learning rate itself is a tunable setting, not something solved for mathematically:

- Too **small** a learning rate means each step moves m only a tiny amount, so convergence is slow — many steps are needed to reach a good value.
- Too **large** a learning rate means each step can overshoot the ideal value, causing unstable, oscillating, or even diverging updates — in the extreme, values can blow up.

**Watch out for:** picking a learning rate at either extreme. The right value is typically found by experimentation — trying different values side by side and observing how quickly and stably m converges.

### Loading and exploring the housing data

After building intuition manually, the same problem gets solved with standard libraries on the housing dataset:

```python
import pandas as pd

df = pd.read_csv("housing_data.csv")
df.head()
df.describe()
```

`df.describe()` reports minimum, maximum, and standard deviation for each numeric column. For this dataset, the reported ranges were approximately:

- Square feet: roughly 515 to 2500
- Bedrooms: 2 to 4
- Age (years): roughly 2 to 22
- Price (lakhs): roughly 38 to 130

To check relationships between variables, `df.corr()` produces the correlation of every numeric column (square feet, bedrooms, age years) against every other column, including price. This gives an early sense of which variables are likely to matter for the prediction.

Before splitting and training, a few basic preprocessing checks are worth running:

```python
df.isnull().sum()               # check for missing values
df["Bedrooms"].value_counts()   # inspect the distribution of a column's values
```

`value_counts()` shows how many rows fall into each distinct value of a column — for example, how many houses have each bedroom count. For columns holding categorical information, **one-hot encoding** is the standard technique for converting categories into a numeric form a model can use, and checking for duplicate rows is also part of this preparation step. For this dataset, the columns were already numeric and clean, so no further preprocessing was required before splitting.

### Train-test split

```python
from sklearn.model_selection import train_test_split

X = df[["SquareFeet", "Bedrooms", "AgeYears"]]   # independent variables
y = df["PriceLakhs"]                              # target / dependent variable

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=45
)
```

**X** holds the independent variables (predictors); **y** holds the dependent variable, the target being predicted. `test_size=0.2` reserves 20% of the data for testing, and `random_state=45` fixes the random split so it's reproducible — changing the random state changes which rows land in training versus testing.

### Training a scikit-learn model and reading off coefficients

```python
from sklearn.linear_model import LinearRegression

model = LinearRegression()
model.fit(X_train, y_train)
predictions = model.predict(X_test)
```

This is the practical counterpart to the manual update loop built earlier: `fit()` internally performs the same kind of iterative parameter search, and `predict()` applies the learned parameters to new inputs. In everyday practice, you use the library's `fit`/`predict` interface directly rather than reimplementing the update loop by hand. Understanding what happens underneath — predictions, errors, gradients, updates — is still what makes the parameters and their behavior interpretable. A quick sanity check compares `predictions` against `y_test.values` to see how close the model's outputs are to the actual test values.

To recover the fitted equation, read off the coefficients and intercept:

```python
for feature, coefficient in zip(X.columns, model.coef_):
    print(feature, coefficient)

print(model.intercept_)
```

In the multi-variable equation `y = m1*x1 + m2*x2 + m3*x3 + c`, each multiplier attached to an input variable (m1, m2, m3) is called a **coefficient**. It plays the same role that the single slope **m** plays in simple linear regression. The standalone constant term **c** is the **intercept**. With multiple variables there are multiple coefficients, one per variable, but only one intercept.

In the run shown, reading off `model.coef_` and `model.intercept_` recovers the fitted equation in the form `price = m1*(square feet) + m2*(bedrooms) + m3*(age years) + c`. The fitted intercept came out to roughly 3.1 lakhs. As with any regression, the sign of each coefficient tells you the direction of the relationship — for instance, you'd expect the age coefficient to come out negative, since an older house is generally associated with a lower price, all else equal.

### Evaluating the model

Once you have predictions, error metrics tell you how good the fit is:

```python
from sklearn.metrics import mean_absolute_error, mean_squared_error
import numpy as np

mae = mean_absolute_error(y_test, predictions)
mse = mean_squared_error(y_test, predictions)
rmse = np.sqrt(mse)
```

- **Mean Absolute Error (MAE)** averages `|predicted − actual|` across all test points. In the run shown, MAE came out to about 1.74.
- **Mean Squared Error (MSE)** averages `(predicted − actual)²` across all test points. In the run shown, MSE came out to about 4.15.
- **RMSE** (root mean squared error) is the square root of MSE, computed manually with `np.sqrt`. In the run shown, this came out to a little over 2, which brings the error back to the same units as the original target (price in lakhs) rather than squared units.

### Practical notes on applying linear regression

A few things are worth keeping in mind as you apply this in practice:

- When calling `fit()`/`predict()`, particularly with a single feature, the input needs to be in the shape scikit-learn expects. **Reshaping** the array — for example, with NumPy's `reshape` — is the standard fix when the data isn't already in the correct format.
- The manual, from-scratch process (predictions → errors → gradient → update) is exactly what a library call like `.fit()` does internally; libraries just automate and hide the iteration.
- The same core ideas — a linear combination of inputs, an error/loss function, a gradient, and an iterative update — are foundational to linear regression, neural networks, and large language models alike. That's why it's worth building the mechanics up from scratch rather than starting directly from the library call.

## 3. Key Takeaways

- Linear regression fits a straight line (`y = mx + c`) to data. With multiple inputs, the same idea extends to a plane (`y = m1x1 + m2x2 + m3x3 + c`), so you can predict an output from new inputs.
- The best-fit line minimizes the overall gap — the error, or residual — between observed and predicted values. Squared loss is used instead of absolute loss because it's differentiable and never lets errors cancel out.
- Gradient descent finds that best-fit line iteratively: generate predictions, compute errors, compute the gradient, then update the parameter in the opposite direction of the gradient. A learning rate controls this process, trading off speed against stability.
- In practice, scikit-learn's `LinearRegression` automates this update loop — `fit()` learns coefficients and an intercept, and `predict()` applies them. The manual walkthrough is still what makes those outputs interpretable rather than opaque.
- Model quality is judged with error metrics like MAE, MSE, and RMSE, while watching out for outliers that can distort the fitted line.

**Mental model:** Think of linear regression as slowly tuning the tilt (slope) and starting height (intercept) of a line, checking after every small adjustment how far the line's predictions land from the real data, until you can't nudge it any closer.
