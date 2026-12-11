### 1. Question

The session uses the following split:

```python
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    stratify=y,
)
```

Which statements about this call are correct?

### Options

- [x] **It creates four outputs in the order X_train, X_test, y_train, y_test** _(Correct Answer)_
- [ ] test_size=0.20 assigns 20% of the rows to training and 80% to testing
- [x] **stratify=y preserves the target-class proportions across the training and test sets** _(Correct Answer)_
- [ ] The split itself imputes missing values and one-hot encodes categorical features

### Answer Explanation

- **A (Correct):** Correct — the shown assignment receives the four outputs as X_train, X_test, y_train, and y_test in that order.
- **B:** Wrong — `test_size=0.20` assigns 20% of the rows to the test set and the remaining 80% to the training set.
- **C (Correct):** Correct — `stratify=y` preserves the target-class proportions across the two subsets.
- **D:** Wrong — splitting only partitions the rows. Imputation and one-hot encoding are performed later by the preprocessing pipelines.

---

### 2. Question

While preparing the customer dataset shown in the session, a data scientist finds missing entries in Age, Income, City, and Plan_Type.

Which statement correctly defines imputation?

### Options

- [ ] Removing every row that contains at least one missing value
- [x] **Replacing a missing value with a suitable value learned from the available data** _(Correct Answer)_
- [ ] Converting each category into its own binary indicator column
- [ ] Dividing the dataset into training and test subsets

### Answer Explanation

- **A:** Wrong — removing rows is not imputation. The notes define imputation as replacing missing values.
- **B (Correct):** Correct — imputation replaces a missing value with a suitable value learned from the available observations, such as a median or most-frequent category.
- **C:** Wrong — this describes one-hot encoding, which converts categories into binary indicator columns after categorical missing values have been handled.
- **D:** Wrong — this describes splitting the data into training and test subsets, not replacing missing values.

---

### 3. Question

Before preprocessing the customer dataset, a learner uses pandas to inspect its structure, missing values, category frequencies, and numerical summaries.

Which statements correctly match an operation to the information it reveals?

### Options

- [x] **df.head() shows the first five rows and the dataset's general structure** _(Correct Answer)_
- [x] **df.isnull().sum() reports the number of missing values in every column** _(Correct Answer)_
- [ ] df["City"].value_counts() returns the mean, standard deviation, minimum, quartiles, and maximum for City
- [x] **df[["Age", "Income"]].describe() returns count, mean, standard deviation, minimum, quartiles, and maximum for the two numerical columns** _(Correct Answer)_

### Answer Explanation

- **A (Correct):** Correct — `df.head()` displays the first five rows, helping the learner see the dataset's general structure.
- **B (Correct):** Correct — `df.isnull().sum()` counts missing entries separately for every column.
- **C:** Wrong — `df["City"].value_counts()` reports how frequently each city occurs; it does not calculate numerical descriptive statistics.
- **D (Correct):** Correct — `df[["Age", "Income"]].describe()` provides count, mean, standard deviation, minimum, quartiles, and maximum for those numerical columns.

---

### 4. Question

The observed Income values in the session dataset are:

```rust
35,000, 42,000, 47,000, 52,000, 58,000, 61,000, 68,000, 90,000
```

A `SimpleImputer(strategy="median")` is fitted on these values.

Which value will replace a missing income?

### Options

- [ ] 56,625, the arithmetic mean of the eight observed values
- [x] **55,000, the average of the two middle observed values** _(Correct Answer)_
- [ ] 52,000, the lower of the two middle observed values
- [ ] 58,000, the upper of the two middle observed values

### Answer Explanation

- **A:** Wrong — the eight values sum to 453,000, so their mean is 453,000 / 8 = 56,625. The configured strategy is median, not mean.
- **B (Correct):** Correct — with eight ordered observations, the median is the average of the fourth and fifth values: (52,000 + 58,000) / 2 = 55,000.
- **C:** Wrong — 52,000 is only the lower middle value. For an even number of observations, both middle values must be averaged.
- **D:** Wrong — 58,000 is only the upper middle value. For an even number of observations, both middle values must be averaged.

---

### 5. Question

The preprocessing setup defines `numeric_features = ["Age", "Income"]` and `categorical_features = ["City", "Plan_Type"]`, with one pipeline for each feature group.

What is the role of ColumnTransformer in this setup?

### Options

- [ ] Apply the numerical pipeline to all four feature columns and ignore the categorical pipeline
- [ ] Apply the categorical pipeline to all four feature columns and ignore the numerical pipeline
- [x] **Apply each pipeline to its assigned feature group and combine the resulting outputs** _(Correct Answer)_
- [ ] Split the rows into training and test subsets before either pipeline is created

### Answer Explanation

- **A:** Wrong — numerical and categorical features require different transformations; the numerical pipeline is assigned only to Age and Income.
- **B:** Wrong — the categorical pipeline is assigned only to City and Plan_Type, not to all four features.
- **C (Correct):** Correct — ColumnTransformer routes each feature group through its assigned pipeline and combines the transformed outputs into one dataset.
- **D:** Wrong — `train_test_split` divides the rows into training and test subsets; that is not the role of ColumnTransformer.

---

### 6. Question

A data scientist is deciding whether to use the preprocessing pipelines from the session or scatter equivalent manual operations across several statements.

Which statements about the pipeline-based workflow are correct?

### Options

- [x] **A Pipeline applies its steps in a fixed sequence** _(Correct Answer)_
- [ ] A Pipeline forces numerical and categorical features to use the same imputation strategy
- [ ] Using a Pipeline requires the same transformations to be repeated manually for every dataset
- [x] **Pipelines make the workflow easier to reuse, reproduce, maintain, and extend** _(Correct Answer)_

### Answer Explanation

- **A (Correct):** Correct — the notes define a Pipeline as a sequence of steps applied in a fixed order.
- **B:** Wrong — the workflow uses separate pipelines precisely because numerical and categorical features require different transformations.
- **C:** Wrong — a fitted preprocessing pipeline allows the same learned rules to be applied consistently instead of manually repeating scattered operations.
- **D (Correct):** Correct — the notes identify reusability, reproducibility, maintainability, and easier extension as benefits of the structured pipeline approach.

---

### 7. Question

A categorical preprocessing pipeline is being built for City and Plan_Type, both of which contain missing values.

Which sequence matches the workflow taught in the session?

### Options

- [x] **Apply SimpleImputer(strategy='most_frequent') first, then apply OneHotEncoder()** _(Correct Answer)_
- [ ] Apply OneHotEncoder() first, then apply SimpleImputer(strategy='most_frequent')
- [ ] Apply SimpleImputer(strategy='median') first, then apply OneHotEncoder()
- [ ] Apply only the numerical median-imputation pipeline to both categorical columns

### Answer Explanation

- **A (Correct):** Correct — the taught categorical pipeline first replaces missing categories with each column's most frequent value and then one-hot encodes the completed categorical data.
- **B:** Wrong — this reverses the required order. The notes explicitly handle missing categories before passing values to the encoder.
- **C:** Wrong — median imputation is used for numerical features; a numerical median cannot be calculated for text categories such as Delhi or Pune.
- **D:** Wrong — the numerical pipeline is designed for Age and Income, not for the categorical columns City and Plan_Type.

---

### 8. Question

The City feature contains the categories Delhi, Mumbai, and Pune.

Which output correctly describes applying OneHotEncoder to this feature?

### Options

- [ ] One unchanged text column containing Delhi, Mumbai, or Pune
- [ ] Two numerical columns named Age and Income
- [ ] One numerical column containing each city's frequency from value_counts()
- [x] **Three binary columns—City_Delhi, City_Mumbai, and City_Pune—with a value of 1 in the column matching each row's city and 0 in the other two columns** _(Correct Answer)_

### Answer Explanation

- **A:** Wrong — one-hot encoding does not leave the original text values unchanged; it converts the categories into numerical indicators.
- **B:** Wrong — Age and Income are separate numerical features and are not outputs created from City.
- **C:** Wrong — `value_counts()` reports how often each category occurs; that is not the row-level output produced by OneHotEncoder.
- **D (Correct):** Correct — one-hot encoding creates one binary indicator column for each city category, and each row has a 1 in the column for its city and 0 in the other city columns.

---

### 9. Question

For the session dataset, the fitted preprocessor produces X_train_prepared with two numerical features, three city indicators, and two plan-type indicators.

Which statements about the transformed output are correct?

### Options

- [x] **The transformed output has 2 + 3 + 2 = 7 columns** _(Correct Answer)_
- [x] **The reported number of missing values in X_train_prepared is 0** _(Correct Answer)_
- [ ] The transformed output still contains the original City and Plan_Type text values
- [x] **preprocessor.get_feature_names_out() identifies the numerical and one-hot output columns** _(Correct Answer)_

### Answer Explanation

- **A (Correct):** Correct — the output contains 2 numerical columns, 3 city indicator columns, and 2 plan-type indicator columns, giving 2 + 3 + 2 = 7 columns.
- **B (Correct):** Correct — the session's inspection reports Missing values after preprocessing: 0 because both pipelines impute their assigned missing values.
- **C:** Wrong — the categorical text values are replaced by numerical one-hot indicator columns in the transformed output.
- **D (Correct):** Correct — `preprocessor.get_feature_names_out()` returns the names that map the transformed columns to their source features and categories.

---

### 10. Question

For the session's customer dataset, pandas reports these data types:

| Column | Data Type |
| :-- | :-- |
| Age | float64 |
| Income | float64 |
| City | object |
| Plan_Type | object |
| Purchased | int64 |

Which feature columns are categorical and therefore require numerical encoding after their missing values are handled?

### Options

- [x] **City and Plan_Type** _(Correct Answer)_
- [ ] Age and Income
- [ ] Age and Purchased
- [ ] Income and City

### Answer Explanation

- **A (Correct):** Correct — City and Plan_Type contain text categories, so they are the categorical feature columns that need encoding.
- **B:** Wrong — Age and Income are numerical features; they may need imputation, but they do not need one-hot encoding.
- **C:** Wrong — Age is numerical, and Purchased is the target column rather than one of the feature columns being encoded.
- **D:** Wrong — Income is numerical, although City is correctly identified as categorical.
