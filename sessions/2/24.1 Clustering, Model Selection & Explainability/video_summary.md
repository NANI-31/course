### ### Overview of Cross-Validation, Hyperparameter Tuning, and Grid Search

This lecture covers the integration of cross-validation with hyperparameter tuning using Grid Search CV, along with practical applications and data leakage concepts.

## [](https://students.masaischool.com/lectures/169614?tab=summary#key-topics-covered)Key Topics Covered

### [](https://students.masaischool.com/lectures/169614?tab=summary#cross-validation-review)**Cross-Validation Review**

- **K-Fold and Stratified K-Fold**: Previously discussed methods for splitting data into multiple training and validation sets
- **Purpose**: Ensures robust model evaluation by testing across different data subsets
- **Multiple Folds**: Creates multiple training/validation combinations to assess model consistency

### [](https://students.masaischool.com/lectures/169614?tab=summary#introduction-to-grid-search)**Introduction to Grid Search**

**Concept**: Grid Search is a systematic method to find the best hyperparameters for a model by testing multiple parameter combinations.

**How It Works**:

- Define a grid of hyperparameter values to test
- For each combination, build and evaluate a model
- Select the combination that produces the best results
- Example with Random Forest:
  - Number of estimators: 50, 100, 150, 200
  - Max depth: 3, 4, 5, 6, 7
  - Max features: 4, 5, 6, 7
  - Total combinations: 4 × 5 × 4 = 80 different models

### [](https://students.masaischool.com/lectures/169614?tab=summary#grid-search-cv-gridsearchcv)**Grid Search CV (GridSearchCV)**

**Definition**: Combines Grid Search with Cross-Validation to find optimal hyperparameters while avoiding data leakage.

**Process**:

- Splits training data into multiple folds (typically 5 or 10)
- For each hyperparameter combination, trains models on all fold combinations
- Calculates mean and standard deviation of validation scores
- Identifies the combination with highest mean accuracy and lowest standard deviation (most consistent)

**Example Calculation**:

- 80 hyperparameter combinations × 5 folds = 400 models built behind the scenes
- Each combination produces 5 validation scores (one per fold)
- Mean score: Average of 5 validation scores
- Standard deviation: Measures consistency across folds

### [](https://students.masaischool.com/lectures/169614?tab=summary#hyperparameter-selection-criteria)**Hyperparameter Selection Criteria**

**Best Model Identification**:

1. **High Mean Accuracy**: Both training and validation scores should be high
2. **Consistency**: Low standard deviation indicates stable performance across different data splits
3. **Balance**: Training and validation scores should be close (avoiding overfitting or underfitting)

**Example Results**:

- Training scores: 0.92, 0.91, 0.88, 0.91, 0.90 → Mean: 0.91, Std Dev: 0.01
- Validation scores: 0.78, 0.71, 0.83, 0.78, 0.79 → Mean: 0.82, Std Dev: 0.04
- This indicates a good, consistent model

### [](https://students.masaischool.com/lectures/169614?tab=summary#practical-implementation)**Practical Implementation**

**Required Imports**:

```
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import GridSearchCV, cross_val_score
```

**Key Parameters for GridSearchCV**:

- `estimator`: The machine learning model to tune
- `param_grid`: Dictionary containing hyperparameter names and values to test
- `cv`: Number of cross-validation folds (typically 5 or 10)
- `scoring`: Metric to evaluate (e.g., 'accuracy')
- `n_jobs`: Number of parallel jobs (-1 uses all processors)
- `verbose`: Controls output information during execution

**Basic Workflow**:

1. Define parameter grid with hyperparameter combinations
2. Create GridSearchCV instance with model, parameter grid, and CV folds
3. Fit the grid search on training data
4. Access best parameters via `best_params_`
5. Access best score via `best_score_`
6. Use `best_estimator_` for predictions on test data

### [](https://students.masaischool.com/lectures/169614?tab=summary#hyperparameter-tuning-for-different-models)**Hyperparameter Tuning for Different Models**

**Random Forest**:

- Number of estimators (n_estimators): 50-250
- Maximum depth (max_depth): 3-10
- Maximum features (max_features): Various feature counts

**Decision Tree**:

- Maximum depth (max_depth)
- Minimum samples split
- Minimum samples leaf
- Note: Does not use n_estimators (only one tree)

**Logistic Regression**:

- Regularization parameter (C): Controls model complexity
- Values to test: 0.01, 0.1, 1, 10, 100
- Helps reduce overfitting

### [](https://students.masaischool.com/lectures/169614?tab=summary#data-leakage)**Data Leakage**

**Definition**: Including features that directly or indirectly reveal the target variable, leading to artificially inflated model performance.

**Example in Healthcare**:

- Feature: "Discharge Note Risk Flag" (doctor's assessment at discharge)
- Target: "Readmitted in 30 days"
- Problem: If doctor marks high risk and patient is readmitted, the feature is correlated with target but isn't available before prediction
- Impact: Model appears to perform perfectly (accuracy ~1.0) but fails in real-world deployment

**Prevention**:

- Identify variables that only exist after the target event occurs
- Remove or exclude such features from model input
- Use domain knowledge to verify feature relevance and availability
- Compare model performance with and without suspect features
- Ensure input features are available at prediction time

**Data Leakage Impact**:

- With leakage: Accuracy 1.0, 0.95, 0.98 (artificially high)
- Without leakage: Accuracy 0.65, 0.70, 0.72 (realistic)

### [](https://students.masaischool.com/lectures/169614?tab=summary#workflow-for-complete-model-development)**Workflow for Complete Model Development**

1. **Data Preparation**: Clean data and remove leakage variables
2. **Train-Test Split**: Separate data for training and final evaluation
3. **Cross-Validation**: Use k-fold or stratified k-fold on training data
4. **Hyperparameter Tuning**: Apply GridSearchCV to find optimal parameters
5. **Model Evaluation**: Test best model on holdout test set
6. **Performance Assessment**: Compare training, validation, and test scores for consistency

### [](https://students.masaischool.com/lectures/169614?tab=summary#important-considerations)**Important Considerations**

- Grid Search does not guarantee finding the absolute best hyperparameters—only the best within the defined grid
- Experimentation is required to determine which hyperparameter ranges to test
- Logical thinking helps: don't test max_depth values beyond the number of features
- More observations allow testing larger numbers of estimators
- Large datasets can support separate training, validation, and test sets
- Verbose output helps monitor progress during long training processes
