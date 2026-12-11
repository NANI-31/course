# Linear Regression

> **Pre-Read — Academic Session 9.1 | Module 2: Classical ML**  
> _Author: Ankur Yadav_

---

## Mental Map

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 55, 'rankSpacing': 65, 'diagramPadding': 24}}}%%
flowchart TB
linkStyle default stroke-width:3px
subgraph foundation[" Foundation "]
direction TB
    P0["<b>Previous Module</b><br/>Module 1: Foundations of Data<br/><i>Python &amp; NumPy · Pandas &amp; SQL</i><br/><i>Learnt:</i> Python fundamentals, control flow, loops, functions, data structures, file handling/JSON/APIs, NumPy, Pandas (loading, filtering, aggregation, merging), data visualisation, EDA &amp; business thinking, SQL, spreadsheets"]
    CURMOD["<b>Current Module Until<br/>Previous Session</b><br/><i>Module 2: Classical ML</i><br/>ML Workflow &amp; Problem Framing (8.1) · Data Preparation for ML (8.2): SimpleImputer, OneHotEncoder, Pipeline, ColumnTransformer, leakage prevention"]
    CURSES["<b>Current Session</b><br/><b>Linear Regression</b><br/><i>Shift:</i> from preparing clean numerical data to training a model that learns from it<br/>fit() &amp; predict() · Coefficients &amp; intercept · MAE, RMSE, R² · Residual analysis · Overfitting vs underfitting"]
end
subgraph value[" Value "]
direction LR
    CVAL["<b>Course Value</b><br/>First trained, evaluated model — the template every later algorithm in this module follows"]
    RVAL["<b>Real-Life Value</b><br/>Powers rent estimators, salary predictors, and demand forecasts used by real businesses"]
end
subgraph future[" Future Path "]
direction TB
    U0["<b>Upcoming Module</b><br/>Module 3: GenAI &amp; Agents<br/><i>LLMs · LangChain</i><br/>How language models and agent workflows build on these same evaluation habits"]
end
START["Course Start"] ==>|&nbsp;Begin&nbsp;| CURMOD
CURMOD ==>|&nbsp;Progress&nbsp;| CURSES
CURSES ==>|&nbsp;Course Path&nbsp;| CVAL
CURSES ==>|&nbsp;Real-Life&nbsp;| RVAL
CURSES ==>|&nbsp;Next Module&nbsp;| U0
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

---

## What You'll Learn

- **Train & Predict:** Learn how to train a `LinearRegression` model with `fit()` and generate predictions with `predict()`.
- **Interpret Parameters:** Understand what the model's coefficients and intercept actually mean in real-world units.
- **Evaluate Performance:** Learn how to evaluate regression models using MAE, RMSE, and R².
- **Residual Analysis:** Understand how residual analysis reveals whether model errors are patternless random noise or systematic bias.
- **Diagnose Fit:** Discover how to diagnose overfitting versus underfitting by comparing train and test performance.

---

## A. Training a Model: `fit()` and `predict()`

> 💡 **Analogy:** Think of a chaiwala pricing chai by cup size — after seeing enough (size, price) pairs, he learns a simple rule: _"roughly ₹5 more per 50ml."_ `fit()` is this exact learning-from-examples step; `predict()` is applying that learned rule to a new cup size he hasn't priced before.

Linear regression discovers the straight-line relationship between input features and a numeric continuous target, learned from training examples via `fit()`, and applied to new data via `predict()`.

_(Session 8.2 link)_ The clean, fully numeric feature matrix built by `ColumnTransformer` in the previous session is exactly the kind of input `LinearRegression()` expects — no missing values, no raw text categories.

### Worked Example: House Price Prediction

Predicting house price (in ₹ lakh) from area (sqft) and bedroom count:

```python
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

# Dataset setup
data = pd.DataFrame({
    "Area_sqft": [650, 800, 1000, 1200, 1500, 1800, 2000, 2400, 2700, 3000],
    "Bedrooms": [1, 2, 2, 3, 3, 3, 4, 4, 5, 5],
    "Price_lakh": [35, 42, 55, 68, 82, 95, 110, 128, 145, 160]
})

X = data[["Area_sqft", "Bedrooms"]]
y = data["Price_lakh"]

# Train/Test Split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Model Training & Inference
model = LinearRegression()
model.fit(X_train, y_train)

y_pred_test = model.predict(X_test)

print("Predictions:", np.round(y_pred_test, 2))  # [145.94  45.64]
print("Actuals:    ", y_test.values)             # [145    42]
```

The model was never shown these two test rows during `fit()`, yet its predictions (₹145.94 lakh and ₹45.64 lakh) land remarkably close to the actual ground truth prices (₹145 lakh and ₹42 lakh).

> ⚠️ **Common Trap:** Calling `fit()` on the test set, or fitting on the full dataset prior to train-test splitting, causes data leakage — the model "peeks" at evaluation data ahead of time, invalidating test scores.

---

## B. Interpreting Coefficients and Intercept

> 💡 **Analogy:** A tailor's pricing formula — _"₹200 base stitching charge, plus ₹15 per extra inch of fabric"_ — is composed of a coefficient (₹15 per inch) and an intercept (₹200 base charge). A regression model's parameters play this exact role.

Each coefficient indicates how much the predicted target increases for a one-unit increase in that specific feature, holding all other features constant. The intercept is the baseline prediction when all feature values are zero.

```python
print("Coefficients:", np.round(model.coef_, 4))   # [0.0462, 4.1901]
print("Intercept:   ", round(model.intercept_, 4))  # 0.3223
```

- **Area Coefficient (0.0462):** Holding bedroom count constant, each extra square foot adds approximately ₹0.0462 lakh (~₹4,620) to predicted house price.
- **Bedrooms Coefficient (4.1901):** Holding area constant, each additional bedroom adds approximately ₹4.19 lakh.
- **Intercept (0.3223):** Baseline prediction (₹0.32 lakh) when area and bedrooms are hypothetically zero. While necessary mathematically to anchor the plane, it carries no direct physical meaning here since zero-area houses do not exist.

> ⚠️ **Common Trap:** Comparing raw coefficients without considering feature scale is misleading. `0.0462` looks minute next to `4.1901`, but area ranges in thousands while bedroom counts are single digits. Always account for standard deviation and feature spread.

---

## C. Evaluating Performance: MAE, RMSE, R²

> 💡 **Analogy:** Three different grading lenses for an exam — **MAE** is _"on average, how many marks off was I?"_, **RMSE** is the same but penalises major blunders heavily, and **R²** is _"what fraction of the total syllabus variance did I master?"_ (0 = none, 1 = perfection).

| Metric                                  | Formula (Intuition)                                                                         | Focus / Characteristics                                                                                     |
| :-------------------------------------- | :------------------------------------------------------------------------------------------ | :---------------------------------------------------------------------------------------------------------- |
| **MAE** _(Mean Absolute Error)_         | $\frac{1}{n} \sum \lvert y_{\text{true}} - y_{\text{pred}} \rvert$                          | Treats all errors linearly and equally; expressed directly in the target variable's units (e.g., ₹ lakh).   |
| **RMSE** _(Root Mean Squared Error)_    | $\sqrt{\frac{1}{n} \sum (y_{\text{true}} - y_{\text{pred}})^2}$                             | Squares residuals before averaging; heavily penalises large outlier mistakes. Same units as target.         |
| **R²** _(Coefficient of Determination)_ | $1 - \frac{\sum (y_{\text{true}} - y_{\text{pred}})^2}{\sum (y_{\text{true}} - \bar{y})^2}$ | Fraction of total target variance explained by the model (1.0 = perfect fit, 0 = baseline predicting mean). |

### Evaluation Code

```python
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

y_pred_train = model.predict(X_train)

mae_train = mean_absolute_error(y_train, y_pred_train)
mae_test = mean_absolute_error(y_test, y_pred_test)

rmse_train = np.sqrt(mean_squared_error(y_train, y_pred_train))
rmse_test = np.sqrt(mean_squared_error(y_test, y_pred_test))

r2_train = r2_score(y_train, y_pred_train)
r2_test = r2_score(y_test, y_pred_test)

print("Train MAE: {:.2f} | Test MAE: {:.2f}".format(mae_train, mae_test))     # Train: 0.37 | Test: 2.29
print("Train RMSE: {:.2f} | Test RMSE: {:.2f}".format(rmse_train, rmse_test)) # Train: 0.47 | Test: 2.66
print("Train R2: {:.4f} | Test R2: {:.4f}".format(r2_train, r2_test))         # Train: 0.9998 | Test: 0.9973
```

Both R² values sit very close to 1.0 and align tightly between train and test splits, confirming the model generalises clean linear dynamics rather than fitting arbitrary noise.

> ⚠️ **Common Trap:** MAE and RMSE are unstandardized. An RMSE of 2.66 lakh is strong when predicting homes valued between ₹35–160 lakh, but catastrophic if predicting low-cost items valued at ₹2–5 lakh. Contextualize error against target scale.

---

## D. Residual Analysis

> 💡 **Analogy:** An umpire review across a season — if misjudged calls are scattered randomly across matches, the system is balanced. If misses systematically disfavor one team, structural bias exists. Residuals reveal that difference.

A residual is the difference between actual and predicted output:
$$e_i = y_{\text{true}, i} - y_{\text{pred}, i}$$

Inspecting residuals confirms whether model errors behave as white noise or harbor systematically uncaptured dynamics.

```python
residuals_train = np.round(y_train.values - y_pred_train, 2)
print("Train Residuals:", residuals_train)
# Output: [-1.01  0.47  0.1   0.12  0.2  -0.15 -0.3   0.57]
```

Residuals are small, evenly dispersed on both sides of zero, and free of apparent parabolic or fan-shaped curvature. If residuals systematically widened for higher house values (heteroscedasticity) or curved, non-linear feature transformations would be required.

> ⚠️ **Common Trap:** Never rely on the mean residual alone. Because ordinary least squares (OLS) forces the algebraic sum of residuals to near zero, positive and negative errors cancel out even when massive systematic patterns exist. Always inspect spread, variance, and visual residual plots.

---

## E. Overfitting vs. Underfitting

> 💡 **Analogy:** A student who memorises exact wording and punctuation of practice questions scores 100% on homework but fails when questions are phrased differently on the real exam (overfitting). A student who barely studied scores terribly on both (underfitting).

- **Underfitting:** Model is too simple to capture the underlying pattern (High train error, High test error).
- **Just Right:** Captures underlying pattern without learning sample-specific noise (Low train error, Low test error of similar magnitude).
- **Overfitting:** Model is excessively complex and memorises noise (Very low train error, High test error).

```mermaid
flowchart LR
A["Model too simple<br/>High train error<br/>High test error"] -->|"Underfitting"| B["Just right<br/>Low train error<br/>Low, similar test error"]
B -->|"Adding excess complexity"| C["Model too complex<br/>Very low train error<br/>High test error"]
class A,C futureBox
class B curSessBox

```

### Comparison Demonstration

```python
from sklearn.preprocessing import PolynomialFeatures
from sklearn.pipeline import make_pipeline

np.random.seed(0)
X_demo = np.linspace(0, 10, 30).reshape(-1, 1)
y_demo = 2 * X_demo.ravel() + 3 + np.random.normal(0, 2, size=30)

X_tr, X_te, y_tr, y_te = train_test_split(X_demo, y_demo, test_size=0.3, random_state=0)

# 1. Plain Linear Model
lin_model = LinearRegression()
lin_model.fit(X_tr, y_tr)
print("Linear -> Train R2: {:.4f} | Test R2: {:.4f}".format(
    r2_score(y_tr, lin_model.predict(X_tr)),
    r2_score(y_te, lin_model.predict(X_te))
))
# Output: Linear -> Train R2: 0.8390 | Test R2: 0.8728

# 2. High-Degree Polynomial (Degree 15)
poly_model = make_pipeline(PolynomialFeatures(degree=15), LinearRegression())
poly_model.fit(X_tr, y_tr)
print("Degree-15 poly -> Train R2: {:.4f} | Test R2: {:.4f}".format(
    r2_score(y_tr, poly_model.predict(X_tr)),
    r2_score(y_te, poly_model.predict(X_te))
))
# Output: Degree-15 poly -> Train R2: 0.9311 | Test R2: -2628.8438
```

The plain linear fit demonstrates balanced generalization (0.8390 train vs 0.8728 test). The 15th-degree polynomial overfits drastically: train R² reaches 0.9311, but test R² drops to -2628.8438 because the high-order polynomial oscillates wildly between points.

> ⚠️ **Common Trap:** A negative test R² does not mean "slightly poor accuracy" — it indicates the model performs worse than a simple horizontal line predicting $\bar{y}$ (the training target mean). R² is not bounded below by 0.

---

## Quick Reference — Metric & Diagnosis Table

| Scenario / Objective                                          | Recommended Tool / Action                                                                                     | Rationale                                                            |
| :------------------------------------------------------------ | :------------------------------------------------------------------------------------------------------------ | :------------------------------------------------------------------- |
| Present error in original business units with equal weighting | **MAE**                                                                                                       | Direct average of absolute deviations; intuitive for stakeholders.   |
| Penalise severe outliers and rare large mispredictions        | **RMSE**                                                                                                      | Quadratic penalty magnifies large deviations before root extraction. |
| Determine fraction of target variance explained               | **R²**                                                                                                        | Normalized scale comparing model fit to baseline mean prediction.    |
| Train and test errors are both elevated and comparable        | **Underfitting Action:** Increase model complexity, add domain features, decrease regularization.             | Model lacks capacity to represent the true underlying signal.        |
| Train error is minimal, test error is elevated                | **Overfitting Action:** Simplify architecture, prune polynomial terms, gather data, or apply L1/L2 penalties. | Model memorized training noise at the expense of generalizability.   |

---

## Practice Exercises

1. **Predict by Hand:** Using the coefficients (`Area: 0.0462`, `Bedrooms: 4.1901`) and intercept (`0.3223`) from Section B, calculate the manual predicted price for a 1600 sqft, 3-bedroom house:
   $$\hat{y} = 0.3223 + (0.0462 \times 1600) + (4.1901 \times 3)$$
   Verify your result with `model.predict()`.
2. **Metric Comparison:** If a regression model yields $\text{MAE} = 5$ and $\text{RMSE} = 12$ on the same evaluation dataset, what does the disparity reveal about the error distribution? Validate by constructing a synthetic dataset with a single prominent outlier.
3. **Residual Pattern Diagnostic:** Compute and plot residuals against `Area_sqft` using the house price model in Section A. Confirm whether the distribution exhibits constant variance (homoscedasticity) or non-linear curvature.
4. **Overfitting Spectrum:** Using the pipeline script from Section E, evaluate polynomial degrees 1, 3, 8, and 15. Track train vs. test R² scores to pinpoint where test degradation commences.
5. **Deconstruct Negative R²:** Using the analytical formula for $R^2$, explain step-by-step why an R² value of -2628 signifies performance substantially worse than an uninformative mean baseline predictor.

---
