### ### Introduction to Logistic Regression for Classification Problems

This lecture covers the implementation and theoretical foundations of logistic regression as a classification algorithm, following a preliminary discussion on linear regression and its limitations for classification tasks.

## [](https://students.masaischool.com/lectures/165427?tab=summary#overview-of-classification-vs-regression)Overview of Classification vs. Regression

- **Classification Problem**: The loan approval dataset is a classification problem where the target variable (approved/rejected) has discrete outcomes (0 or 1), not continuous values
- **Why Not Linear Regression**: Linear regression produces predictions outside the 0-1 range, which is unsuitable for probability-based classification
- **Solution**: Logistic regression is introduced as the appropriate algorithm for binary classification problems

## [](https://students.masaischool.com/lectures/165427?tab=summary#data-preparation-steps)Data Preparation Steps

- **Dataset Loading**: Import pandas and load the CSV file containing loan application data
- **Feature Identification**: Extract features including age, income, credit score, loan amount, and employment type
- **Target Variable**: Loan approval status (0 = rejected, 1 = approved)
- **Train-Test Split**: Divide data using `train_test_split()` with 80-20 or 20-30 ratio
- **Stratification**: Use `stratify=y` parameter to maintain equal class distribution in training and testing sets

## [](https://students.masaischool.com/lectures/165427?tab=summary#mathematical-foundation-of-logistic-regression)Mathematical Foundation of Logistic Regression

- **Linear Equation**: Start with the linear regression equation f(x) = mx + c
- **Sigmoid Function**: Apply the sigmoid activation function g(x) = 1/(1 + e^(-x)) to bound predictions between 0 and 1
- **Function Properties**:
  - When x approaches negative infinity, g(x) approaches 0
  - When x approaches positive infinity, g(x) approaches 1
  - When x = 0, g(x) = 0.5 (decision boundary)
- **Probability Interpretation**: The output of the sigmoid function can be interpreted as the probability of belonging to class 1

## [](https://students.masaischool.com/lectures/165427?tab=summary#implementation-in-scikit-learn)Implementation in Scikit-learn

- **Model Initialization**: `from sklearn.linear_model import LogisticRegression`
- **Model Training**: `model.fit(X_train, y_train)` trains the logistic regression model
- **Predictions**: `model.predict(X_test)` returns class labels (0 or 1)
- **Accuracy Scoring**: `model.score(X_test, y_test)` calculates overall accuracy
- **Probability Predictions**: `model.predict_proba(X_test)` returns probability estimates for both classes

## [](https://students.masaischool.com/lectures/165427?tab=summary#model-coefficients-and-interpretation)Model Coefficients and Interpretation

- **Feature Coefficients**: Each feature has an associated coefficient (m1, m2, m3, etc.) indicating its impact on the prediction
- **Intercept**: The constant term (c) in the linear equation
- **Coefficient Extraction**: Features and their coefficients can be paired using `zip()` function for analysis
- **Example Coefficients**: Age (0.01), Income (0.2), Credit Score (-0.089), Loan Amount (0.2)

## [](https://students.masaischool.com/lectures/165427?tab=summary#probability-output-interpretation)Probability Output Interpretation

- **Predict_proba Output**: Returns a 2D array with probabilities for both classes
  - First column: Probability of class 0 (rejection)
  - Second column: Probability of class 1 (approval)
- **Default Threshold**: Classification uses 0.5 as the default threshold; if class 1 probability > 0.5, predict class 1
- **Probability Sum**: Probabilities for both classes sum to 1

## [](https://students.masaischool.com/lectures/165427?tab=summary#key-differences-from-linear-regression)Key Differences from Linear Regression

- **Output Range**: Logistic regression constrains predictions to [0, 1] through the sigmoid function
- **Decision Boundary**: Creates an S-shaped boundary between classes instead of a linear separation
- **Multi-class Extension**: For multiple classes, logistic regression uses softmax function and creates multiple decision boundaries

## [](https://students.masaischool.com/lectures/165427?tab=summary#practical-considerations)Practical Considerations

- **Feature Encoding**: Categorical variables like employment type require encoding (one-hot or ordinal encoding) before model training
- **Class Imbalance**: Use `stratify` parameter to handle imbalanced datasets
- **Accuracy Metrics**: The `score()` method provides accuracy percentage (0 to 1 scale)
- **Real-world Application**: Practice on Kaggle datasets to gain practical experience with classification problems

## [](https://students.masaischool.com/lectures/165427?tab=summary#revision-and-practice-recommendations)Revision and Practice Recommendations

- Review concepts of linear vs. logistic regression
- Practice implementing logistic regression on different datasets
- Experiment with feature encoding techniques
- Analyze coefficient values to understand feature importance
- Use probability predictions for threshold optimization
