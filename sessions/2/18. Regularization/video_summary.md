### Introduction to Regularization in Machine Learning

## [](https://students.masaischool.com/lectures/165426?tab=summary#overview)Overview

This lecture focused on understanding regularization techniques used to address the multi-collinearity problem in linear regression. The session explored why regularization is important, demonstrated its application through Ridge and Lasso regression, and showed how these techniques improve model stability and prevent overfitting.

## [](https://students.masaischool.com/lectures/165426?tab=summary#main-topics)Main Topics

### [](https://students.masaischool.com/lectures/165426?tab=summary#1-multi-collinearity-problem)1. **Multi-Collinearity Problem**

- **Definition**: Multi-collinearity occurs when two or more independent features are highly correlated with each other, making it difficult for a linear regression model to determine which feature actually drives the outcome.
- **Real Example**: In the internet house dataset, features such as square feet, number of rooms, and age showed correlations ranging from 0.92 to 0.97 with each other.
- **Impact on Model**: When multi-collinearity exists, the model assigns arbitrary and unstable coefficients to correlated features. The same feature may receive very different importance weights when trained on different random samples of data.

### [](https://students.masaischool.com/lectures/165426?tab=summary#2-model-evaluation-metrics)2. **Model Evaluation Metrics**

- **R² Score (Coefficient of Determination)**:
  - Formula: R² = 1 - (SSR / SST), where SSR is the sum of squared residuals and SST is the total sum of squares
  - Ranges from -1 to 1
  - Value of 1 indicates perfect predictions
  - Value of 0 indicates average performance
  - Value less than 0 indicates worse than average performance
  - Values less than 0.5 are considered poor model performance

- **Mean Absolute Error (MAE) and Mean Squared Error (MSE)**:
  - These metrics depend on the scale of the target variable
  - Without knowing the range of target values, it's difficult to interpret whether these errors are acceptable

### [](https://students.masaischool.com/lectures/165426?tab=summary#3-overfitting-vs-underfitting)3. **Overfitting vs. Underfitting**

- **Underfitting**: Occurs when a model is too simple to capture the underlying patterns in the data. The model performs poorly on both training and test data.
- **Overfitting**: Occurs when a model learns the training data too well, including its noise and peculiarities. The model performs well on training data but poorly on test data.
- **Goal**: Find the right balance between bias and variance to achieve good generalization

### [](https://students.masaischool.com/lectures/165426?tab=summary#4-linear-regression-loss-function)4. **Linear Regression Loss Function**

- **Standard MSE Loss**: L = (Y - Ŷ)² = (Y - WX)²
- This basic loss function doesn't account for coefficient magnitudes, which can lead to overfitting when features are correlated

### [](https://students.masaischool.com/lectures/165426?tab=summary#5-ridge-regression-l2-regularization)5. **Ridge Regression (L2 Regularization)**

- **Formula**: Loss = (Y - Ŷ)² + λ(w₁² + w₂² + ... + wₙ²)
- **Implementation**: Uses alpha parameter (equivalent to lambda) to control regularization strength
- **Key Characteristic**: Shrinks coefficients towards zero but never makes them exactly zero. All features remain in the model.
- **Benefit**: Reduces coefficient magnitudes proportionally, which stabilizes the model when dealing with correlated features
- **Impact on Multi-Collinearity**: Distributes importance among correlated features more evenly instead of arbitrarily assigning high weights to one feature

### [](https://students.masaischool.com/lectures/165426?tab=summary#6-lasso-regression-l1-regularization)6. **Lasso Regression (L1 Regularization)**

- **Formula**: Loss = (Y - Ŷ)² + λ(|w₁| + |w₂| + ... + |wₙ|)
- **Implementation**: Also uses alpha parameter for regularization strength
- **Key Characteristic**: Can shrink coefficients exactly to zero, performing automatic feature selection
- **Benefit**: Identifies and eliminates irrelevant or redundant features automatically
- **Advantage over Ridge**: Provides feature selection capability, which is useful when you have many features and want to identify the most important ones

### [](https://students.masaischool.com/lectures/165426?tab=summary#7-hyperparameter-tuning-alpha-selection)7. **Hyperparameter Tuning (Alpha Selection)**

- **Process**: Test multiple alpha values (e.g., 0.001, 0.01, 0.1, 0.5, 1, 2, 3, etc.) systematically
- **Method**: Train separate models with each alpha value and evaluate performance on test data using R² score
- **Selection Criterion**: Choose the alpha value that produces the highest R² score on the test set
- **Trade-off**: Low alpha values mean less regularization (closer to standard linear regression), while high alpha values mean strong regularization (more aggressive coefficient shrinking)

### [](https://students.masaischool.com/lectures/165426?tab=summary#8-comparison-ridge-vs-lasso)8. **Comparison: Ridge vs. Lasso**

| Aspect               | Ridge                | Lasso                      |
| -------------------- | -------------------- | -------------------------- |
| Regularization Type  | L2                   | L1                         |
| Coefficient Behavior | Shrinks to near zero | Can shrink to exactly zero |
| Feature Selection    | No                   | Yes                        |
| Use Case             | Multi-collinearity   | Feature selection needed   |

### [](https://students.masaischool.com/lectures/165426?tab=summary#9-stability-and-model-reliability)9. **Stability and Model Reliability**

- Without regularization, coefficients fluctuate significantly when training data changes slightly (different random samples)
- Regularization techniques stabilize these coefficients by penalizing large weights
- Stable models are more reliable and generalize better to new data

## [](https://students.masaischool.com/lectures/165426?tab=summary#key-takeaways)Key Takeaways

- Regularization addresses the multi-collinearity problem by constraining coefficient magnitudes
- Ridge regression is better when you want to keep all features but reduce their impact
- Lasso regression is better when you want to automatically select important features
- Alpha (lambda) is a hyperparameter that must be tuned empirically by testing multiple values
- R² score is the preferred metric for evaluating regression models as it's scale-independent
