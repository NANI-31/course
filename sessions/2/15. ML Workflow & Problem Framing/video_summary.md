### Introduction to Machine Learning, Problem Framing, and Data Preparation

## [](https://students.masaischool.com/lectures/165423?tab=summary#overview)Overview

This lecture introduces the fundamentals of machine learning, focusing on problem definition, data handling, and essential concepts for building effective ML models. The session covers understanding what machine learning is, identifying target variables, the importance of proper data splitting, and key concepts like train-test split and cross-validation.

## [](https://students.masaischool.com/lectures/165423?tab=summary#key-topics-covered)Key Topics Covered

### [](https://students.masaischool.com/lectures/165423?tab=summary#what-is-machine-learning)**What is Machine Learning?**

- Machine learning is the process of identifying patterns in historical data and using these patterns to predict future outcomes
- Example: Analyzing past years of sales data for a retail store (like Asian Paints) to predict future sales based on patterns related to months, festivals, or seasonal trends
- ML involves learning mathematical patterns from data rather than explicitly programming rules
- Core requirement: sufficient historical data with clear patterns that can be mathematically captured

### [](https://students.masaischool.com/lectures/165423?tab=summary#essential-components-of-ml)**Essential Components of ML**

- **Target Variable**: The specific column or outcome you are trying to predict
  - Example: Sales numbers for Asian Paints, survival status in Titanic dataset, house prices, income levels, fraud detection
  - Must be clearly identified and named before building any model
- **Data**: Historical records with proper structure containing relevant features/attributes
  - Must have enough data points for the model to learn meaningful patterns
  - Cannot rely on naked eye pattern recognition; patterns must be mathematically capturable
- **Success Metrics**: Clear definition of how to measure model performance
  - Considers both false positives and false negatives
  - Must be aligned with business impact and decision requirements
- **Business Decision**: Understanding what decision will be driven by the prediction
  - Who will act on the prediction and what action will they take?
  - What is the cost of wrong predictions?

### [](https://students.masaischool.com/lectures/165423?tab=summary#problem-framing-framework-non-negotiable-checklist)**Problem Framing Framework (Non-Negotiable Checklist)**

When starting any ML project, always answer these questions:

1. **What decision will this prediction drive?** - Understand the business context
2. **Who acts and what do they do differently?** - Identify stakeholders and actions
3. **What is the target variable?** - Name the exact column you're predicting
4. **Is the target a number, category, or no label?** - Determines ML approach
5. **What does a wrong prediction cost?** - Identify false positive and false negative costs

### [](https://students.masaischool.com/lectures/165423?tab=summary#types-of-machine-learning)**Types of Machine Learning**

**Supervised Learning** - Uses labeled data (target variable exists)

- **Regression**: Predicting continuous numerical values
  - Examples: Salary prediction, house price prediction, sales forecasting
  - Output: Uncountably infinite range of numbers
- **Classification**: Predicting categorical values (finite number of classes)
  - Examples: Fraud detection (fraud/non-fraud), Titanic survival (survived/did not survive), disease diagnosis (malignant/benign)
  - Output: Countably finite categories

**Unsupervised Learning** - Works without labeled data (no target variable)

- **Clustering/Segmentation**: Grouping similar data points without predefined labels
  - Examples: Customer segmentation (high-paying/low-paying customers), image clustering
  - Model discovers patterns and creates groups independently
  - Challenge: Cannot be certain about the meaning of discovered clusters

**Key Difference**: Supervised learning requires knowing what you want to predict beforehand, while unsupervised learning discovers patterns without predefined outcomes.

### [](https://students.masaischool.com/lectures/165423?tab=summary#train-test-split)**Train-Test Split**

- **Purpose**: Divide data into training and testing sets to evaluate model performance
- **Standard Practice**:
  - 80% of data for training (model learns patterns)
  - 20% of data for testing (evaluate how well it generalizes)
- **Why It's Important**:
  - Training data teaches the model patterns
  - Testing data validates if the model learned real patterns or just memorized
  - Prevents overfitting and ensures model can handle unseen data
- **Random State Parameter**:
  - Ensures reproducibility of the split
  - Any number can be used (e.g., 42, 99, random favorite number)
  - Without it, results vary each time you run the code
  - With it, same split occurs every time for consistent results

### [](https://students.masaischool.com/lectures/165423?tab=summary#stratification)**Stratification**

- **Purpose**: Maintain class ratio in both training and testing sets (especially important for imbalanced data)
- **Application**: When using `stratify=y` in train-test split
- **Example**:
  - If data has 90% non-fraud and 10% fraud transactions
  - Stratification ensures training set has ~90% non-fraud and ~10% fraud
  - Testing set also maintains the same ~90/10 ratio
  - Prevents scenario where test set has mostly one class, making metrics meaningless

- **Why It Matters**:
  - Random splitting might accidentally put all fraud cases in training or testing
  - Stratification guarantees representative distribution in both sets
  - Ensures reliable performance evaluation

### [](https://students.masaischool.com/lectures/165423?tab=summary#cross-validation)**Cross-Validation**

- **Purpose**: Robust evaluation technique that uses data more efficiently than single train-test split
- **Process**:
  1. Divide data into multiple folds (typically 3, 5, or 10)
  2. For each fold, use it as test set and remaining folds as training set
  3. Run evaluation multiple times with different splits
  4. Average the results for final performance estimate
- **Advantages**:
  - Every row is used for validation exactly once
  - Every row is used for training multiple times
  - No data is wasted
  - Reduces bias from random splitting
  - Better estimate of model performance on unseen data
- **Common Fold Numbers**: 3, 5, or 10 folds are standard practice

### [](https://students.masaischool.com/lectures/165423?tab=summary#practical-implementation-example)**Practical Implementation Example**

Using Python with scikit-learn and pandas:

```python
from sklearn.model_selection import train_test_split
import pandas as pd

# Load data
df = pd.read_csv('customers.csv')

# Identify target variable (churned column)
X = df.drop('churned', axis=1)  # Independent variables
y = df['churned']               # Target variable

# Split with stratification
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    stratify=y,
    random_state=42
)

# Results in 80% training and 20% testing data
# Maintains same class ratio in both sets
# Reproducible results with random_state=42
```

## [](https://students.masaischool.com/lectures/165423?tab=summary#important-concepts-summary)Important Concepts Summary

- **Machine Learning**: Pattern matching from historical data to predict future outcomes
- **Never skip problem framing**: Clarify business context before building models
- **Target variable identification**: The exact column to predict must be explicitly named
- **Data quality matters**: Sufficient historical data with clear, learnable patterns
- **Train-test split**: Standard 80-20 split prevents overfitting and validates generalization
- **Stratification**: Critical for imbalanced datasets to ensure representative splits
- **Cross-validation**: More robust evaluation using multiple data folds
- **Reproducibility**: Use random_state parameter for consistent, replicable results

## [](https://students.masaischool.com/lectures/165423?tab=summary#key-takeaways)Key Takeaways

1. Every ML project begins with clear problem definition addressing business needs
2. Distinguish between regression (numerical prediction) and classification (categorical prediction)
3. Always split data into training and testing sets to properly evaluate models
4. Use stratification when dealing with imbalanced datasets
5. Consider cross-validation for more reliable performance estimation
6. Understand the cost of different types of prediction errors in your specific context
