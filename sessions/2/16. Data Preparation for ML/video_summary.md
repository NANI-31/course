### Data Preparation and Preprocessing Pipeline

## [](https://students.masaischool.com/lectures/165424?tab=summary#overview)Overview

This lecture focuses on implementing a complete data preparation and preprocessing pipeline using Python libraries like Pandas, Scikit-learn, and Google Colab. The session covers handling missing values, encoding categorical variables, and building automated preprocessing workflows using pipelines.

## [](https://students.masaischool.com/lectures/165424?tab=summary#main-topics)Main Topics

### [](https://students.masaischool.com/lectures/165424?tab=summary#1-data-exploration-and-understanding)1. **Data Exploration and Understanding**

- Loading datasets using Pandas and reading CSV files
- Examining data structure with `.head()` to view first rows
- Checking data types using `.dtypes` to identify numeric and categorical columns
- Identifying missing values using `.isnull().sum()`
- Analyzing categorical distributions with `.value_counts()`
- Computing descriptive statistics using `.describe()` to understand data distribution, mean, median, and standard deviation

### [](https://students.masaischool.com/lectures/165424?tab=summary#2-missing-values-handling)2. **Missing Values Handling**

- **Numeric Features (e.g., Income):**
  - Using median imputation strategy instead of mean to protect against outliers
  - When data has significant outliers, median is preferred over mean for more robust imputation
- **Categorical Features (e.g., Plan Type, City):**
  - Using "most frequent" strategy to fill missing values with the most common category
  - This approach maintains the distribution of categorical data

### [](https://students.masaischool.com/lectures/165424?tab=summary#3-categorical-encoding)3. **Categorical Encoding**

- **One-Hot Encoding:**
  - Converting categorical variables (like city names: Pune, Delhi, Mumbai) into binary columns
  - Each category becomes a separate column with binary values (0 or 1)
  - Example: Instead of one "City" column with text values, creates multiple binary columns
  - Necessary because machine learning models require numerical inputs, not text
- **Purpose:** Transforms non-numeric categorical features into numeric format that machine learning algorithms can process

### [](https://students.masaischool.com/lectures/165424?tab=summary#4-pipeline-architecture)4. **Pipeline Architecture**

- **Concept:** Sequential application of multiple preprocessing steps
- **Numerical Pipeline:**
  - Step 1: Simple Imputer with median strategy for filling missing values
  - Handles numeric columns like income and age
- **Categorical Pipeline:**
  - Step 1: Simple Imputer with "most frequent" strategy
  - Step 2: One-Hot Encoder to convert text categories to binary columns
  - Handles categorical columns like city and plan type

### [](https://students.masaischool.com/lectures/165424?tab=summary#5-column-transformer)5. **Column Transformer**

- Combines multiple pipelines to apply different preprocessing to different column types
- Numerical columns receive median imputation only
- Categorical columns receive both imputation and one-hot encoding
- Automatically selects which transformation to apply to which columns
- Enables consistent, automated processing across entire dataset

### [](https://students.masaischool.com/lectures/165424?tab=summary#6-train-test-split)6. **Train-Test Split**

- Splitting data into training (80%) and testing (20%) sets before preprocessing
- Using `train_test_split()` function to separate features (X) and target (Y) variables
- Creating four sets: X_Train, X_Test, Y_Train, Y_Test
- Optional stratification to maintain class distribution in both sets

### [](https://students.masaischool.com/lectures/165424?tab=summary#7-preprocessing-execution)7. **Preprocessing Execution**

- **Fitting:** `preprocessor.fit(X_train)` - learns transformation parameters from training data
- **Transforming:** `preprocessor.transform(X_train)` - applies learned transformations
- Output is a numerical array with all transformations applied
- Missing values filled, categorical variables encoded as binary columns
- Result maintains row count but increases column count due to one-hot encoding expansion

### [](https://students.masaischool.com/lectures/165424?tab=summary#8-key-differences-from-manual-approaches)8. **Key Differences from Manual Approaches**

- Pipelines automate preprocessing versus manual `.fillna()` operations
- Ensures consistency and reproducibility
- Scales efficiently with large datasets
- Makes code maintenance and modifications easier
- Enables sequential chaining of multiple transformation steps

## [](https://students.masaischool.com/lectures/165424?tab=summary#important-concepts)Important Concepts

**Feature Transformation:**

- Numerical features remain as numeric values after imputation
- Categorical features converted to multiple binary columns through one-hot encoding
- Original text/category information is preserved as binary indicators

**Output Shape:**

- Original data with missing values and mixed data types transforms into a complete numerical matrix
- Example: 247 rows × 7 columns after transformation (includes imputed income, age, and one-hot encoded city and plan type)

**Automation Benefits:**

- Reduces manual coding errors
- Handles large datasets efficiently
- Makes preprocessing reproducible and maintainable
- Prevents data leakage by fitting only on training data
