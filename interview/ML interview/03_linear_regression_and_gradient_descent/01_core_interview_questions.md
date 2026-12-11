# Topic 03: 01 Core Interview Questions (Master Catalog)
## Linear Regression & Gradient Descent Mechanics

> **Curriculum Source**: Grounded strictly in [Session 17: Linear Regression](file:///d:/Data/Github/course/sessions/.md/2/17.%20Linear%20Regression)  
> **Master Index**: [ML interview/README.md](file:///d:/Data/Github/course/ML%20interview/README.md)  
> **Status**: **Phase 1 Complete** — Clean 50-Question Catalog Organized Across 5 Progressive Levels.

---

### Level 01: Basic Conceptual Questions (Q01–Q10)
*Modular File*: [level_01_basic_conceptual_questions.md](file:///d:/Data/Github/course/ML%20interview/03_linear_regression_and_gradient_descent/01_core_interview_questions/level_01_basic_conceptual_questions.md)

1. What is the fundamental connection between Machine Learning as pattern recognition and Linear Regression?
2. In `y = mx + c`, what do the parameters `m` and `c` physically and geometrically represent in an applied regression context?
3. What is the structural and mathematical distinction between Simple Linear Regression and Multiple Linear Regression?
4. How does the geometric representation change from a 2D line to a 3D plane or hyperplane when adding predictors?
5. What do observed values (`y`) and predicted values (`ŷ`) represent, and how is the individual residual graphically measured?
6. What does the term "best-fit line" mean in linear regression, and why is the vertical distance minimized?
7. Why is it impossible for a single straight line to pass through every observed data point in a real-world dataset?
8. What is an outlier in regression data, and how does a single extreme data point physically distort the fitted line?
9. Why is computing the Pearson correlation matrix (`df.corr()`) considered an essential exploratory first step before model fitting?
10. In Multiple Linear Regression with three predictors, how many slope coefficients are estimated, and how many constant intercepts exist?

---

### Level 02: Understanding & Conceptual Differences (Q11–Q20)
*Modular File*: [level_02_understanding_and_conceptual_differences.md](file:///d:/Data/Github/course/ML%20interview/03_linear_regression_and_gradient_descent/01_core_interview_questions/level_02_understanding_and_conceptual_differences.md)

11. Why cannot we simply average raw errors `(ŷ - y)` across a dataset to measure model performance or guide optimization?
12. What are the two mathematical operations used to prevent positive and negative residuals from canceling out?
13. Why is Squared Loss `(ŷ - y)²` preferred over Absolute Loss `|ŷ - y|` for gradient descent optimization?
14. Why does the Absolute Loss function fail the differentiability requirements of gradient descent at zero error?
15. How does Maximum Likelihood Estimation (MLE) under Gaussian error assumptions justify the choice of Mean Squared Error?
16. In the loss formula `L = ½ · (ŷ - y)²`, what is the specific mathematical purpose of including the constant factor `½`?
17. For a simplified model `ŷ = mx` and squared loss `L = ½ · (mx - y)²`, derive the partial derivative `∂L/∂m`.
18. What is the structural difference between point loss on a single example and the average gradient evaluated across `N` samples?
19. In what direction does a gradient vector always point, and why does the parameter update rule use subtraction?
20. What is the fundamental difference between solving for parameters via iterative gradient descent vs. the closed-form Normal Equation?

---

### Level 03: Gradient Descent Mechanics & Updates (Q21–Q30)
*Modular File*: [level_03_gradient_descent_mechanics_and_updates.md](file:///d:/Data/Github/course/ML%20interview/03_linear_regression_and_gradient_descent/01_core_interview_questions/level_03_gradient_descent_mechanics_and_updates.md)

21. What core configuration parameters and variables must be initialized before executing an iterative gradient descent loop?
22. In a from-scratch loop with initial slope `m = 0` and positive actual target values `y`, what are initial predictions and errors?
23. In the first step of gradient descent with `m = 0` and positive `y`, why is the gradient negative, and why does `m` increase?
24. What role does the learning rate `α` play during gradient descent updates, and how does it scale step sizes?
25. What happens during model training when the learning rate is chosen to be excessively small?
26. What happens during model training when the learning rate is chosen to be excessively large, and what are symptoms of divergence?
27. Why cannot the optimal learning rate be solved directly via an analytical formula, requiring hyperparameter tuning?
28. How does Python's built-in `zip()` function enable pairwise iteration across predictions, labels, and features without external libraries?
29. What stopping criteria are standardly used to terminate an iterative gradient descent loop?
30. Why do features with drastically different numerical scales cause distortion in gradient descent optimization paths if unscaled?

---

### Level 04: Scikit-Learn Fitting & Coefficients (Q31–Q40)
*Modular File*: [level_04_scikit_learn_fitting_and_coefficients.md](file:///d:/Data/Github/course/ML%20interview/03_linear_regression_and_gradient_descent/01_core_interview_questions/level_04_scikit_learn_fitting_and_coefficients.md)

31. What internal algorithmic actions occur when calling `model.fit(X_train, y_train)` on a Scikit-Learn `LinearRegression` instance?
32. Why does Scikit-Learn strictly require feature input `X` to be a 2D structure, while target `y` is 1D?
33. After fitting a `LinearRegression` model, how do you programmatically extract feature coefficients and the constant intercept?
34. In the housing price equation, what does the sign of each coefficient indicate regarding the directional relationship with price?
35. What is the exact quantitative marginal interpretation of the coefficient `-0.36013` attached to `age_years`?
36. If a feature shows only moderate correlation with the target (`Bedrooms` with `r = 0.35`), should it automatically be dropped?
37. If two predictors exhibit modest correlation with each other (`SquareFeet` and `Bedrooms` with `r = 0.20`), does this break OLS?
38. Why is `random_state` explicitly specified in `train_test_split()`, and how does altering it affect model coefficients?
39. What specific data hygiene checks (`df.isnull().sum()`, `df.describe()`, `df.dtypes`) must precede fitting `LinearRegression`?
40. When evaluating predictions, why is it mandatory to evaluate against `y_test` rather than solely examining training error?

---

### Level 05: Evaluation Metrics & Residuals (Q41–Q50)
*Modular File*: [level_05_evaluation_metrics_and_residuals.md](file:///d:/Data/Github/course/ML%20interview/03_linear_regression_and_gradient_descent/01_core_interview_questions/level_05_evaluation_metrics_and_residuals.md)

41. What is the mathematical formula for Mean Absolute Error (MAE), and in what units is it expressed?
42. What is the mathematical formula for Mean Squared Error (MSE), and why does it penalize large errors quadratically?
43. What is the mathematical formula for Root Mean Squared Error (RMSE), and what advantage does it offer over MSE for stakeholders?
44. Compare how MAE and MSE respond when a single test sample contains a massive prediction error.
45. Under what specific mathematical condition does RMSE actually exceed MSE?
46. What does the spread between an MAE of 1.74 lakhs and an RMSE of 2.04 lakhs reveal regarding residual variance?
47. What is a residual scatter plot, and what graphical pattern indicates an unbiased, well-specified linear model?
48. What is the operational distinction between the training loss function (`½ · MSE`) and downstream evaluation metrics (MAE, RMSE)?
49. What does the Coefficient of Determination (`R²`) measure, and how does it contextualize error magnitude relative to target variance?
50. How does the mental model of "tuning the tilt and starting height of a line" bridge simple regression to deep neural networks?
