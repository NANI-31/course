### 1. Question

In the machine learning workflow, what primary problem does `SimpleImputer` solve before fitting a model?

- [ ] **A.** It removes duplicate rows so the training set does not over-represent repeated customers.
- [ ] **B.** It replaces `NaN` or missing entries with a learned statistic or constant because most scikit-learn models fail on missing values.
- [ ] **C.** It rescales numeric columns to a mean of 0 and standard deviation of 1.
- [ ] **D.** It converts categorical string labels into binary 0/1 indicator columns.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Deduplicating rows is a data cleaning step in pandas (such as `drop_duplicates()`), not the responsibility of `SimpleImputer`.
- **Option B (Correct):** Most scikit-learn algorithms cannot run on data containing `NaN`; `SimpleImputer` fills those missing entries using a strategy such as mean, median, most frequent, or constant.
- **Option C (Incorrect):** Rescaling numeric columns to mean 0 and standard deviation 1 is performed by `StandardScaler`, not `SimpleImputer`.
- **Option D (Incorrect):** Converting categorical strings into binary 0/1 indicator columns is performed by `OneHotEncoder`, not `SimpleImputer`.

</details>

---

### 2. Question

Which statements accurately compare `SimpleImputer` strategies for numeric and categorical columns? Select every correct statement.

- [ ] **A.** `strategy="mean"` is best suited for numeric columns that do not have extreme outliers.
- [ ] **B.** `strategy="median"` is preferred over `"mean"` for numeric columns that are skewed or contain extreme outliers.
- [ ] **C.** `strategy="most_frequent"` replaces missing entries with the mode and works for categorical columns.
- [ ] **D.** `strategy="mean"` can compute an average directly on string categories such as `"Pune"` and `"Delhi"`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** When numeric data lacks extreme outliers, the arithmetic mean is a balanced and appropriate summary statistic for imputation.
- **Option B (Correct):** Extreme high or low values pull the mean toward them, whereas the median (middle value) resists outliers.
- **Option C (Correct):** `strategy="most_frequent"` identifies the mode of each column and is suitable for categorical columns (as well as discrete numeric columns).
- **Option D (Incorrect):** An arithmetic mean cannot be computed on text categories; categorical features require `"most_frequent"` or `"constant"`.

</details>

---

### 3. Question

Why does using `LabelEncoder` on an unordered categorical input feature such as `city` (`"Delhi"`, `"Mumbai"`, `"Pune"`) create a modeling hazard?

- [ ] **A.** It drops one of the cities automatically without notifying the user.
- [ ] **B.** It assigns integers (`0`, `1`, `2`) that can mislead models into assuming an artificial ranking or numerical distance between unrelated categories.
- [ ] **C.** It raises a `ValueError` whenever a feature column contains more than two unique strings.
- [ ] **D.** It automatically leaks test-set target labels into the training feature matrix.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `LabelEncoder` maps every unique category to an integer; it does not drop categories.
- **Option B (Correct):** Encoding `"Delhi" -> 0`, `"Mumbai" -> 1`, `"Pune" -> 2` implies `"Pune" > "Mumbai" > "Delhi"` and equal spacing between them, a false ordinality that does not exist for nominal city names.
- **Option C (Incorrect):** `LabelEncoder` handles any number of unique categories without raising an error for multi-class inputs.
- **Option D (Incorrect):** `LabelEncoder` transforms a single 1D array of labels; leakage only occurs if fit improperly across train and test splits, not inherently because there are multiple classes.

</details>

---

### 4. Question

For which use cases is `LabelEncoder` appropriately designed in scikit-learn? Select every correct statement.

- [ ] **A.** Encoding a categorical target/label column `y` into integer class IDs (`0, 1, 2, ...`).
- [ ] **B.** Encoding nominal multi-city feature columns in a `ColumnTransformer` without creating extra columns.
- [ ] **C.** Representing categories that possess a genuine sequential order when a single integer per row is desired.
- [ ] **D.** Replacing `NaN` values in continuous floating-point columns like `income`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C**

#### Explanations:
- **Option A (Correct):** `LabelEncoder` is specifically intended for encoding target labels (`y`) into `0` to `n_classes - 1`.
- **Option B (Incorrect):** Nominal feature columns with no natural order should use `OneHotEncoder` to avoid introducing false numerical ordering, and `LabelEncoder` does not even accept 2D feature matrices inside `ColumnTransformer`.
- **Option C (Correct):** When categories have a real inherent order (or for target labels), a single ordered integer representation per row aligns with `LabelEncoder` semantics (though `OrdinalEncoder` is preferred for 2D feature pipelines).
- **Option D (Incorrect):** Missing value replacement in numeric columns is handled by `SimpleImputer`, not `LabelEncoder`.

</details>

---

### 5. Question

How does `OneHotEncoder` prevent models from inferring a false ranking among nominal categories like `"Delhi"`, `"Mumbai"`, and `"Pune"`?

- [ ] **A.** It hashes every string into a continuous negative floating-point number.
- [ ] **B.** It replaces the single text column with separate binary (`0`/`1`) indicator columns, one per category.
- [ ] **C.** It sorts categories by target correlation before assigning integer ranks.
- [ ] **D.** It imputes missing categories with the column mean before scaling.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `OneHotEncoder` creates binary indicator columns, not continuous hashes.
- **Option B (Correct):** Each unique category gets its own `0`/`1` column (`1` if the row belongs to that category, `0` otherwise), placing every category on equal footing with no implied order.
- **Option C (Incorrect):** `OneHotEncoder` orders its output columns alphabetically (by default) and creates binary indicators rather than target-sorted ranks.
- **Option D (Incorrect):** `OneHotEncoder` does not compute means or perform imputation.

</details>

---

### 6. Question

Which statement accurately distinguishes `StandardScaler` from `MinMaxScaler`?

- [ ] **A.** `StandardScaler` bounds every output value strictly between `0` and `1`, whereas `MinMaxScaler` produces unbounded negative values.
- [ ] **B.** `StandardScaler` centers features to mean `0` and standard deviation `1`, whereas `MinMaxScaler` rescales every feature into the fixed `[0, 1]` range.
- [ ] **C.** `StandardScaler` works only on categorical columns, whereas `MinMaxScaler` works only on binary target columns.
- [ ] **D.** `StandardScaler` automatically imputes `NaN` values using the median, whereas `MinMaxScaler` drops rows with `NaN`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** This reverses the two scalers: `MinMaxScaler` produces `[0, 1]` bounds by default, while `StandardScaler` is unbounded (typically around `-3` to `+3` for roughly normal data).
- **Option B (Correct):** `StandardScaler` applies `(x - μ) / σ` (mean `0`, std `1`), and `MinMaxScaler` applies `(x - min) / (max - min)` (exact `[0, 1]` interval on training data).
- **Option C (Incorrect):** Both are numeric feature scalers.
- **Option D (Incorrect):** Neither scaler imputes missing values; imputation must happen prior to scaling in a pipeline.

</details>

---

### 7. Question

Why is feature scaling (`StandardScaler` or `MinMaxScaler`) important when a dataset contains columns like `age` (22 to 60) and `income` (15,000 to 110,000)?

- [ ] **A.** Without scaling, features with larger raw numerical magnitudes can dominate distance-based or gradient-based calculations.
- [ ] **B.** Without scaling, pandas refuses to store integer and float columns in the same DataFrame.
- [ ] **C.** Scaling converts missing `NaN` entries into valid `0.0` entries automatically.
- [ ] **D.** Scaling reduces the number of columns produced by `OneHotEncoder`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Comparing numbers living on vastly different scales (e.g., tens vs hundreds of thousands) causes models sensitive to magnitude or distances to weight the larger-scale column disproportionately.
- **Option B (Incorrect):** Pandas DataFrames routinely store mixed numeric dtypes (`int64` and `float64`) without scaling.
- **Option C (Incorrect):** Scalers preserve `NaN` values rather than imputing them.
- **Option D (Incorrect):** Feature scaling transforms numeric feature magnitudes and does not alter one-hot encoded column counts.

</details>

---

### 8. Question

Which algorithm types align best with `StandardScaler` versus `MinMaxScaler`? Select every correct statement.

- [ ] **A.** `StandardScaler` is well suited for algorithms assuming roughly normal-shaped features, such as linear regression and logistic regression.
- [ ] **B.** `MinMaxScaler` is well suited for algorithms that benefit from inputs in a fixed `[0, 1]` range, such as neural networks.
- [ ] **C.** `StandardScaler` guarantees that no transformed value in the training set will ever exceed `1.0`.
- [ ] **D.** Both `StandardScaler` and `MinMaxScaler` must be fit only on training data before transforming test data.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Linear and logistic regression commonly pair with `StandardScaler` (mean `0`, unit variance).
- **Option B (Correct):** Neural networks often benefit from inputs bounded cleanly within `[0, 1]` via `MinMaxScaler`.
- **Option C (Incorrect):** Z-scores from `StandardScaler` frequently exceed `1.0` (e.g., `1.414` or `1.5` even in small 5-element arrays).
- **Option D (Correct):** Fitting either scaler on test data leaks test-set statistics (`μ`, `σ`, `min`, `max`) into preprocessing.

</details>

---

### 9. Question

In scikit-learn, what is the distinct role of `Pipeline` compared to `ColumnTransformer`?

- [ ] **A.** `Pipeline` runs a sequence of steps in order on a dataset, while `ColumnTransformer` routes different column subsets to separate transformers or pipelines and concatenates the outputs side by side.
- [ ] **B.** `Pipeline` splits `X` and `y` into train and test sets, while `ColumnTransformer` performs SMOTE oversampling.
- [ ] **C.** `Pipeline` handles only categorical columns, while `ColumnTransformer` handles only numeric columns.
- [ ] **D.** `Pipeline` can only hold one transformer at a time, while `ColumnTransformer` runs transformers sequentially on the same column.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `Pipeline` chains steps sequentially (e.g., impute then scale), whereas `ColumnTransformer` dispatches specific columns (e.g., numeric vs categorical) to dedicated pipelines in parallel and merges the transformed columns into one matrix.
- **Option B (Incorrect):** Splitting is handled by `train_test_split`, and oversampling by `SMOTE`.
- **Option C (Incorrect):** Both work with numeric and categorical features depending on the steps configured inside them.
- **Option D (Incorrect):** `Pipeline` holds arbitrarily many sequential steps, whereas `ColumnTransformer` applies distinct branches to distinct column lists and stacks their outputs horizontally.

</details>

---

### 10. Question

Why must `SimpleImputer(strategy="most_frequent")` come BEFORE `OneHotEncoder()` inside a categorical `Pipeline`?

- [ ] **A.** `OneHotEncoder` requires its input columns to have zero variance.
- [ ] **B.** Missing values must be filled with a valid category first so `OneHotEncoder` does not treat `NaN` as an unexpected or missing category indicator when only known categories should be encoded.
- [ ] **C.** `SimpleImputer` deletes all string columns if `OneHotEncoder` runs first.
- [ ] **D.** `OneHotEncoder` outputs a DataFrame with string headers that `SimpleImputer` cannot parse.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Zero-variance columns are uninformative and not required by `OneHotEncoder`.
- **Option B (Correct):** Imputing missing categories with `"most_frequent"` fills `NaN` with the column mode first, ensuring `OneHotEncoder` encodes only clean, valid category values rather than creating an extra `nan` indicator column or failing downstream assumptions.
- **Option C (Incorrect):** `SimpleImputer` does not delete string columns; moreover, `OneHotEncoder` outputs numeric matrices, not strings.
- **Option D (Incorrect):** `OneHotEncoder` produces a numeric sparse/dense array, not string headers for `SimpleImputer`.

</details>

---

### 11. Question

What happens silently when you configure a `ColumnTransformer` on a DataFrame with columns `["age", "income", "city", "plan_type"]`, but only pass `["income"]` and `["city", "plan_type"]` to its transformers (leaving `remainder` at its default)?

- [ ] **A.** Scikit-learn raises a `KeyError` reminding you that `"age"` was omitted.
- [ ] **B.** `"age"` is automatically passed through unchanged at the end of the transformed matrix.
- [ ] **C.** `"age"` is silently dropped from the transformed output matrix with no error or warning raised.
- [ ] **D.** `"age"` is automatically imputed with the median and scaled with `StandardScaler`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** No error is raised for omitted columns by default.
- **Option B (Incorrect):** Passing omitted columns through unchanged only happens if `remainder="passthrough"` is explicitly set.
- **Option C (Correct):** `ColumnTransformer` defaults to `remainder="drop"`, which silently drops any column not listed in `transformers`.
- **Option D (Incorrect):** Scikit-learn never guesses or applies default imputation/scaling to unlisted columns.

</details>

---

### 12. Question

Which statements describe genuine benefits of using `Pipeline` and `ColumnTransformer` instead of manual `.fillna()` and `pd.get_dummies()` statements? Select every correct statement.

- [ ] **A.** Preprocessing steps execute in a fixed, reproducible order every time.
- [ ] **B.** Parameters learned from `X_train` (medians, modes, categories) are encapsulated and reused consistently on `X_test`.
- [ ] **C.** It reduces the risk of accidentally leaking test-set statistics into training preprocessing.
- [ ] **D.** It guarantees that the underlying dataset contains zero outliers before collection.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Pipelines enforce deterministic sequential execution across stages.
- **Option B (Correct):** Calling `fit(X_train)` stores all learned statistics inside the single `preprocessor` object for consistent `.transform(X_test)` calls.
- **Option C (Correct):** Encapsulating preprocessing in one object makes `fit(X_train)` followed by `transform(X_test)` clean and prevents accidental re-fitting on test data.
- **Option D (Incorrect):** Pipelines transform data; they cannot retroactively prevent outliers from existing in raw collected data.

</details>

---

### 13. Question

What is "feature engineering" in data preparation for machine learning?

- [ ] **A.** Deleting every column whose standard deviation exceeds its mean.
- [ ] **B.** Creating new, more informative input features from existing raw columns (such as computing `tenure_days` from a raw `join_date`).
- [ ] **C.** Fitting `StandardScaler` on the combined training and test sets before splitting.
- [ ] **D.** Converting target labels from integers into human-readable paragraphs.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Deleting columns with large standard deviations discards valid signal rather than engineering features.
- **Option B (Correct):** Feature engineering derives meaningful numerical signals from raw fields (e.g., `(today - join_date).dt.days` to measure customer tenure) so models can learn better patterns.
- **Option C (Incorrect):** Fitting a scaler before splitting is data leakage, not feature engineering.
- **Option D (Incorrect):** Models require numerical inputs and targets, not raw text paragraphs.

</details>

---

### 14. Question

Why is **data leakage** considered especially dangerous in machine learning evaluation?

- [ ] **A.** It immediately crashes Python with a `MemoryError` during `.fit()`.
- [ ] **B.** It silently inflates validation/test performance metrics because unseen test-set information influenced training/preprocessing, without raising any error.
- [ ] **C.** It forces `OneHotEncoder` to output `NaN` in every row of `X_test`.
- [ ] **D.** It permanently deletes the original CSV file from disk.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Data leakage produces no runtime exception or memory crash.
- **Option B (Correct):** Leakage happens silently when preprocessing statistics (means, medians, modes, scalers, or synthetic samples) use test-set rows, making test evaluation look unrealistically optimistic compared to real-world deployment.
- **Option C (Incorrect):** Leakage does not cause `OneHotEncoder` to output `NaN`.
- **Option D (Incorrect):** Scikit-learn transformers operate in memory and never delete source CSV files.

</details>

---

### 15. Question

Which preprocessing sequence prevents data leakage when splitting, imputing, encoding, and scaling?

- [ ] **A.** Impute full dataset -> Scale full dataset -> `train_test_split` -> Train model
- [ ] **B.** `train_test_split` -> `preprocessor.fit(X_train)` -> `preprocessor.transform(X_train)` and `preprocessor.transform(X_test)`
- [ ] **C.** `train_test_split` -> `preprocessor.fit_transform(X_train)` -> `preprocessor.fit_transform(X_test)`
- [ ] **D.** `OneHotEncoder.fit(X)` -> `train_test_split` -> `SimpleImputer.fit(X_test)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Imputing and scaling before `train_test_split` leaks test-set statistics into training representations.
- **Option B (Correct):** Splitting first keeps `X_test` unseen; fitting only on `X_train` learns parameters strictly from training rows, and calling `.transform()` applies those exact training rules to both `X_train` and `X_test`.
- **Option C (Incorrect):** Calling `fit_transform(X_test)` re-fits a brand new set of medians, modes, and scalers on test data, violating consistency and leaking/corrupting evaluation.
- **Option D (Incorrect):** Fitting `OneHotEncoder` on full `X` and `SimpleImputer` on `X_test` leaks test information and uses test statistics directly.

</details>

---

### 16. Question

What problem does SMOTE (Synthetic Minority Over-sampling Technique) address, and how does it work conceptually?

- [ ] **A.** It removes missing values from numeric columns by interpolating across rows of the majority class.
- [ ] **B.** It addresses class imbalance by generating new synthetic minority-class examples rather than simply duplicating existing minority rows.
- [ ] **C.** It balances feature scales by dividing every column by its interquartile range.
- [ ] **D.** It balances the number of columns produced by `ColumnTransformer` between numeric and categorical branches.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Missing value imputation is done by `SimpleImputer`, not SMOTE.
- **Option B (Correct):** When one target class is rare (e.g., 10 fraud cases vs 990 normal transactions), SMOTE synthesizes new minority-class points in feature space so the classifier does not learn to ignore the rare class.
- **Option C (Incorrect):** Dividing by interquartile range is robust scaling, unrelated to SMOTE.
- **Option D (Incorrect):** SMOTE resamples rows to balance target class counts, not feature column counts.

</details>

---

### 17. Question

Why must SMOTE be applied ONLY to the training set after `train_test_split`, and NEVER before splitting or on the test set?

- [ ] **A.** Applying SMOTE before splitting generates synthetic training points influenced by test rows (causing data leakage), and resampling the test set distorts real-world class prevalence during evaluation.
- [ ] **B.** `imblearn.over_sampling.SMOTE` throws a `SyntaxError` if the input array contains more than 20 rows.
- [ ] **C.** SMOTE deletes all majority-class rows from `y_test` if called after splitting.
- [ ] **D.** SMOTE only works on string columns before `OneHotEncoder` runs.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Generating synthetic samples before splitting allows test-row neighborhoods to shape training samples (leakage), while oversampling the test set evaluates the model on artificial balanced data rather than true imbalanced real-world data.
- **Option B (Incorrect):** SMOTE works on datasets of arbitrary size (provided enough minority neighbors exist) and never throws a `SyntaxError` based on row count.
- **Option C (Incorrect):** SMOTE only operates on whatever `(X, y)` pair you pass to `fit_resample()`, leaving `y_test` untouched when applied only to `(X_train, y_train)`.
- **Option D (Incorrect):** SMOTE computes distances between feature vectors and requires numerical features (after encoding and imputation), not raw strings.

</details>

---

### 18. Question

Which pandas inspection calls and their purposes are correctly matched? Select every correct statement.

- [ ] **A.** `df.head()` displays the first five rows to verify table structure and sample values.
- [ ] **B.** `df.dtypes` reveals which columns are numeric (`int64`, `float64`) versus text/categorical (`object`/`str`).
- [ ] **C.** `df.isnull().sum()` counts the number of missing (`NaN`) values in each column.
- [ ] **D.** `df["City"].value_counts()` automatically imputes missing cities with the mode and returns a NumPy array.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `df.head()` defaults to showing the first 5 rows of the DataFrame.
- **Option B (Correct):** `df.dtypes` shows the data type of every column, helping separate numeric and categorical features.
- **Option C (Correct):** `df.isnull().sum()` sums boolean `True` flags per column to give exact missing counts.
- **Option D (Incorrect):** `value_counts()` is strictly a read-only EDA frequency count returning a pandas Series; it never modifies or imputes missing values in `df`.

</details>

---

### 19. Question

What does `df[["Age", "Income"]].describe()` return by default for numeric columns?

- [ ] **A.** Only the mode and the count of unique string values.
- [ ] **B.** Count, mean, standard deviation, minimum, 25th percentile, 50th percentile (median), 75th percentile, and maximum.
- [ ] **C.** A fitted `ColumnTransformer` ready to call `.transform()` on test data.
- [ ] **D.** The correlation matrix between `Age`, `Income`, and the target column.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `unique`, `top`, and `freq` appear when `.describe()` is called on categorical/object columns, not numeric columns.
- **Option B (Correct):** For numeric columns, `.describe()` computes the 8 standard summary statistics: `count`, `mean`, `std`, `min`, `25%`, `50%`, `75%`, and `max`.
- **Option C (Incorrect):** `.describe()` produces a summary DataFrame, not a scikit-learn transformer.
- **Option D (Incorrect):** Pairwise correlations are computed by `.corr()`, not `.describe()`.

</details>

---

### 20. Question

In `train_test_split(X, y, test_size=0.20, stratify=y)`, what specific guarantee does `stratify=y` provide?

- [ ] **A.** It sorts `X_train` and `X_test` in ascending order of the first numeric feature.
- [ ] **B.** It preserves the class proportions of `y` identically (as closely as integer counts allow) across both `y_train` and `y_test`.
- [ ] **C.** It fills missing values in `X_train` using class-specific medians.
- [ ] **D.** It sets the random seed so the split is reproducible across runs.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `stratify=y` does not sort rows by feature values.
- **Option B (Correct):** Stratified splitting ensures that if `y` has 50% class `1` and 50% class `0` (or 5% minority class), both train and test splits keep that same class ratio.
- **Option C (Incorrect):** `train_test_split` performs no imputation.
- **Option D (Incorrect):** Reproducibility of the random shuffling is controlled by `random_state`, not `stratify`.

</details>

---

### 21. Question

Which statements about `SimpleImputer(strategy="constant", fill_value=...)` are true? Select every correct statement.

- [ ] **A.** It is useful when a fixed domain-specific placeholder (such as `"Unknown"` or `0`) makes more sense than a column mean or mode.
- [ ] **B.** Unlike `strategy="mean"`, it can be applied safely to both categorical string columns and numeric columns when an appropriate `fill_value` is given.
- [ ] **C.** If `fill_value` is omitted, `SimpleImputer(strategy="constant")` defaults to `0` for numeric data and `"missing_value"` for string/object data.
- [ ] **D.** It computes the arithmetic average of non-null values in `X_test` before filling `X_train`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Constant imputation replaces `NaN` with an explicit sentinel value when missingness itself carries meaning or a fixed default is preferred.
- **Option B (Correct):** `"constant"` works on both numeric and categorical features provided `fill_value` matches the column dtype.
- **Option C (Correct):** In scikit-learn, `fill_value=None` with `strategy="constant"` uses `0` for numeric arrays and `"missing_value"` for strings/objects.
- **Option D (Incorrect):** Constant imputation uses a fixed value and never touches `X_test` statistics.

</details>

---

### 22. Question

In scikit-learn, what is the difference between calling `preprocessor.fit(X_train)` and calling `preprocessor.transform(X_train)`?

- [ ] **A.** `fit()` learns preprocessing parameters (medians, modes, categories, means, stds) from `X_train` without returning the transformed array, whereas `transform()` applies those learned parameters to produce the transformed numerical matrix.
- [ ] **B.** `fit()` modifies `X_train` in-place on disk, whereas `transform()` plots a histogram.
- [ ] **C.** `fit()` should only be called on `X_test`, whereas `transform()` should only be called on `X_train`.
- [ ] **D.** `fit()` runs `OneHotEncoder` only, whereas `transform()` runs `SimpleImputer` only.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `fit(X_train)` computes and stores transformation statistics and returns the fitted transformer object (`self`); `transform(X)` uses those stored parameters to output the transformed feature matrix.
- **Option B (Incorrect):** Scikit-learn transformers do not modify CSVs on disk or plot charts.
- **Option C (Incorrect):** `fit()` must be called on `X_train` (never `X_test`), and `transform()` is called on both `X_train` and `X_test`.
- **Option D (Incorrect):** Both `fit()` and `transform()` traverse all pipelines registered in the `ColumnTransformer`.

</details>

---

### 23. Question

Why does `OneHotEncoder` increase the column count of a dataset while keeping the row count unchanged?

- [ ] **A.** Each row stays one observation, while each categorical column expands into multiple binary indicator columns (one per category).
- [ ] **B.** It duplicates every row once for each unique category in the dataset.
- [ ] **C.** It appends summary rows for mean, min, and max at the bottom of the matrix.
- [ ] **D.** It splits every numeric column into separate integer and decimal columns.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Every customer/sample still corresponds to one row, but a single categorical column with `k` categories expands horizontally into `k` (or `k - 1` if `drop='first'`) binary columns.
- **Option B (Incorrect):** One-hot encoding never duplicates rows.
- **Option C (Incorrect):** Summary statistics are not appended as rows to the transformed feature matrix.
- **Option D (Incorrect):** `OneHotEncoder` acts on categorical features, not numeric columns (unless explicitly routed to it).

</details>

---

### 24. Question

Which statements accurately characterize `OneHotEncoder` parameters `sparse_output` and `handle_unknown`? Select every correct statement.

- [ ] **A.** By default in modern scikit-learn, `OneHotEncoder()` has `sparse_output=True` and returns a SciPy sparse matrix unless `sparse_output=False` is specified (or `ColumnTransformer` stacks dense outputs above its `sparse_threshold`).
- [ ] **B.** Setting `sparse_output=False` forces `OneHotEncoder` to return a dense NumPy array directly.
- [ ] **C.** Setting `handle_unknown="ignore"` prevents a `ValueError` at `.transform(X_test)` time if `X_test` contains a category never seen in `X_train`, encoding that unseen category as all zeros.
- [ ] **D.** Setting `handle_unknown="ignore"` causes `OneHotEncoder` to re-fit on `X_test` and dynamically add new columns to the test matrix.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `OneHotEncoder()` defaults to `sparse_output=True` (returning a sparse CSR matrix), though `ColumnTransformer` converts mixed sparse/dense blocks to dense if the density exceeds `sparse_threshold=0.3`.
- **Option B (Correct):** `sparse_output=False` returns a standard dense NumPy array directly.
- **Option C (Correct):** With `handle_unknown="ignore"`, an unseen category in `X_test` produces a row of all `0.0` across that feature's indicator columns instead of raising an error.
- **Option D (Incorrect):** `transform()` never adds new columns or re-fits on `X_test`; column count must remain identical between `X_train_transformed` and `X_test_transformed`.

</details>

---

### 25. Question

Why is `pd.DataFrame` column inspection (`df.isnull().sum()` and `df.dtypes`) performed BEFORE writing the `ColumnTransformer` definition?

- [ ] **A.** Because `ColumnTransformer` requires you to explicitly route numerical columns and categorical columns to separate pipelines based on their types and missingness patterns.
- [ ] **B.** Because `pd.read_csv()` deletes any column that is not checked with `.dtypes`.
- [ ] **C.** Because `SimpleImputer` refuses to run unless `df.isnull().sum()` has been printed to stdout first.
- [ ] **D.** Because `train_test_split` only accepts DataFrames whose missing values have already been zeroed out.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Knowing which columns are numeric vs categorical and which contain missing values determines which columns enter the numeric pipeline (e.g., median imputation + optional scaling) versus the categorical pipeline (most-frequent imputation + one-hot encoding).
- **Option B (Incorrect):** `pd.read_csv()` loads all columns regardless of whether `.dtypes` is called.
- **Option C (Incorrect):** `SimpleImputer` has no runtime dependency on calling `.isnull().sum()`.
- **Option D (Incorrect):** `train_test_split` splits raw DataFrames containing `NaN` values directly without requiring prior imputation.

</details>

---
### 26. Question

In the Pre-Read's categorical encoding mental model, how does `SimpleImputer(strategy="most_frequent")` behave when given TWO categorical columns (`"City"` and `"Plan_Type"`), both with missing values?

- [ ] **A.** It pools values from `"City"` and `"Plan_Type"` together and fills missing entries in both columns with one global mode.
- [ ] **B.** It computes the mode independently for `"City"` and independently for `"Plan_Type"`, replacing each column's missing entries with its own most frequent category.
- [ ] **C.** It fills `"City"` using the mode and automatically falls back to `"constant"` for `"Plan_Type"`.
- [ ] **D.** It drops whichever column has fewer unique categories.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Imputers never mix categories across separate columns; a city name cannot meaningfully impute a plan type.
- **Option B (Correct):** `SimpleImputer` learns a separate statistic per column (`statistics_` has one entry per input column), so `"City"` gets the most frequent city and `"Plan_Type"` gets the most frequent plan.
- **Option C (Incorrect):** All columns passed to the same `SimpleImputer` use the configured `strategy="most_frequent"`.
- **Option D (Incorrect):** `SimpleImputer` preserves every column passed to it (unless all values in a column are missing and `keep_empty_features=False`).

</details>

---

### 27. Question

Which statements accurately describe why `MinMaxScaler` reacts differently to extreme outliers than `StandardScaler`? Select every correct statement.

- [ ] **A.** `MinMaxScaler` compresses all non-outlier values into a tiny sub-interval near `0` because the single extreme maximum inflates `(max - min)` in the denominator.
- [ ] **B.** `StandardScaler` uses mean and standard deviation, which are also shifted by extreme outliers, though it does not force every point into a hard `[0, 1]` box.
- [ ] **C.** `MinMaxScaler` ignores values outside the interquartile range when computing `min` and `max`.
- [ ] **D.** If a test-set observation exceeds the training maximum, `MinMaxScaler.transform(X_test)` can output a value greater than `1.0`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Since `MinMaxScaler` divides by `(max - min)`, one huge outlier stretches the denominator and squashes typical values tightly together near `0`.
- **Option B (Correct):** Mean and population standard deviation are sensitive to outliers too, shifting z-scores, without hard clamping to `[0, 1]`.
- **Option C (Incorrect):** `MinMaxScaler` uses the actual `min` and `max` of the training data, not IQR fences.
- **Option D (Correct):** Because `min` and `max` are learned only from `X_train` (unless `clip=True`), a larger unseen value in `X_test` transforms to `(x_test - min_train) / (max_train - min_train) > 1.0`.

</details>

---

### 28. Question

In the Notes' mental model of preprocessing as a "two-lane cleaning station," what does each component correspond to?

- [ ] **A.** Numerical features enter one lane for median imputation (and optional scaling), categorical features enter another lane for mode imputation and one-hot encoding, and `ColumnTransformer` merges both cleaned lanes into one complete numerical matrix.
- [ ] **B.** Training rows enter one lane for `SMOTE`, test rows enter another lane for `SMOTE`, and `train_test_split` merges them back together.
- [ ] **C.** `LabelEncoder` encodes the features, `OneHotEncoder` encodes the target `y`, and `df.describe()` concatenates them.
- [ ] **D.** `df.head()` filters outliers, while `df.dtypes` drops columns with missing values.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** The Notes explicitly frame preprocessing as a two-lane cleaning station: a numeric `Pipeline` lane, a categorical `Pipeline` lane, and a `ColumnTransformer` that merges both cleaned lanes into a unified numerical array.
- **Option B (Incorrect):** `SMOTE` is never applied to test rows, and `train_test_split` separates rather than merges splits.
- **Option C (Incorrect):** `OneHotEncoder` is for nominal features and `LabelEncoder` is for targets—this reverses their roles.
- **Option D (Incorrect):** `.head()` and `.dtypes` are read-only inspection methods.

</details>

---

### 29. Question

What does `OneHotEncoder(drop="first")` accomplish, and when is it commonly chosen?

- [ ] **A.** It drops the first row of the DataFrame before fitting to prevent header leakage.
- [ ] **B.** For a categorical feature with `k` categories, it drops the first category column to produce `k - 1` indicator columns, avoiding redundant multicollinearity (the dummy variable trap) in linear models.
- [ ] **C.** It drops any category that appears fewer than 5 times in `X_train`.
- [ ] **D.** It drops missing `NaN` values from the target vector `y`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `drop="first"` drops one encoded category column per feature, never a sample row.
- **Option B (Correct):** When all `k` binary indicators sum to `1` on every row, one column is linearly redundant (`1 - sum of the rest`); `drop="first"` drops the first category alphabetically to emit `k - 1` columns.
- **Option C (Incorrect):** Rare-category grouping is controlled by `min_frequency` / `max_categories`, not `drop="first"`.
- **Option D (Incorrect):** `OneHotEncoder` never alters `y`.

</details>

---

### 30. Question

Why does `LabelEncoder` map `["Pune", "Mumbai", "Pune", "Delhi"]` to `[2, 1, 2, 0]` rather than `[0, 1, 0, 2]`?

- [ ] **A.** Because `LabelEncoder` orders unique labels by frequency, assigning `2` to the most frequent city.
- [ ] **B.** Because `LabelEncoder` sorts unique categories alphabetically (`"Delhi"`, `"Mumbai"`, `"Pune"`) before assigning `0, 1, 2`.
- [ ] **C.** Because `"Pune"` has 4 characters, `"Mumbai"` has 6, and `"Delhi"` has 5.
- [ ] **D.** Because `LabelEncoder` assigns random integers unless `random_state` is set.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Frequency order is not used; `"Pune"` appears twice and gets `2`, while `"Delhi"` appears once and gets `0` strictly because `"D" < "M" < "P"`.
- **Option B (Correct):** Scikit-learn's `LabelEncoder` stores sorted unique values in `classes_` (`['Delhi', 'Mumbai', 'Pune']`), mapping them to `0, 1, 2` respectively.
- **Option C (Incorrect):** String length plays no role in `LabelEncoder`.
- **Option D (Incorrect):** `LabelEncoder` is deterministic via alphabetical sorting and has no `random_state` parameter.

</details>

---

### 31. Question

Which derived features represent valid examples of feature engineering from raw columns? Select every correct statement.

- [ ] **A.** Computing `tenure_days` from `(reference_date - join_date).dt.days` instead of feeding a raw date string.
- [ ] **B.** Extracting `title` (e.g., `"Dr."`, `"Mr."`, `"Ms."`) or `name_length` from a raw `full_name` text field.
- [ ] **C.** Computing `price_per_sqft` from raw `total_amount` and `area_sqft` columns.
- [ ] **D.** Calling `StandardScaler.fit(df)` before `train_test_split` to create standardized copies of every feature.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Turning a raw date into numeric `tenure_days` is the exact feature engineering example from Pre-Read Section E.
- **Option B (Correct):** Deriving structured signals like title or character length from an uninformative raw full name gives models usable patterns.
- **Option C (Correct):** Ratio features like `price_per_sqft` capture domain relationships more directly than raw amounts alone.
- **Option D (Incorrect):** Fitting a scaler on the full dataset before splitting is data leakage, not feature engineering.

</details>

---

### 32. Question

If your model achieves suspiciously high accuracy during evaluation, which preprocessing mistake from the Pre-Read should you check first?

- [ ] **A.** Whether `df.head()` was called too many times during EDA.
- [ ] **B.** Whether data leakage occurred because a scaler, imputer, encoder, or `SMOTE` was fitted on the full dataset (including test rows) prior to splitting.
- [ ] **C.** Whether `OneHotEncoder(sparse_output=False)` returned floats instead of integers.
- [ ] **D.** Whether `ColumnTransformer` was given lowercase transformer names instead of capitalized names.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `.head()` is purely observational and cannot affect model accuracy.
- **Option B (Correct):** The Pre-Read Quick Reference specifically notes that suspiciously good evaluation results are a hallmark symptom of data leakage during preprocessing or resampling.
- **Option C (Incorrect):** Float (`0.0`/`1.0`) vs integer (`0`/`1`) representation in one-hot arrays does not inflate accuracy.
- **Option D (Incorrect):** Transformer names only affect feature name prefixes (`get_feature_names_out()`), not predictive metrics.

</details>

---

### 33. Question

How does `SMOTE` differ from naive random oversampling when handling an imbalanced training set (such as 90 class-0 rows and 10 class-1 rows)?

- [ ] **A.** Naive oversampling copies existing minority rows identically, whereas `SMOTE` generates new synthetic minority examples by interpolating between minority-class neighbors in feature space.
- [ ] **B.** `SMOTE` deletes majority-class rows down to 10 rows instead of increasing the minority class.
- [ ] **C.** `SMOTE` converts a binary target `y` into a multi-class target with 90 classes.
- [ ] **D.** `SMOTE` imputes missing values in `X_test` using majority-class medians.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** As stated in Pre-Read Section G, `SMOTE` generates synthetic examples so the model sees genuine variety in the minority class rather than exact duplicates of the same 10 rows.
- **Option B (Incorrect):** Deleting majority-class rows is random undersampling, whereas `SMOTE` is an oversampling technique.
- **Option C (Incorrect):** `SMOTE` keeps the existing classes (`0` and `1`) and balances their sample counts.
- **Option D (Incorrect):** `SMOTE` does not impute `NaN` values and must never touch `X_test`.

</details>

---

### 34. Question

Why is `SimpleImputer` often described as a "hard requirement" rather than optional polish for most scikit-learn algorithms?

- [ ] **A.** Because scikit-learn models throw errors when encountering `NaN` values in input feature matrices.
- [ ] **B.** Because `SimpleImputer` automatically improves test accuracy to 100% on every dataset.
- [ ] **C.** Because pandas cannot export a CSV file if it contains any `NaN`.
- [ ] **D.** Because `train_test_split` refuses to split a DataFrame containing `NaN`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Most classical ML estimators in scikit-learn (such as linear models, SVMs, and standard k-NN) cannot perform matrix math on `NaN` and raise a `ValueError` unless missing values are imputed first.
- **Option B (Incorrect):** Imputation enables models to run and preserves data rows, but does not guarantee 100% accuracy.
- **Option C (Incorrect):** Pandas reads and writes CSVs containing empty/`NaN` cells routinely.
- **Option D (Incorrect):** `train_test_split` handles `NaN` values in `X` without issue.

</details>

---

### 35. Question

Which statements about `ColumnTransformer` feature naming and ordering are correct? Select every correct statement.

- [ ] **A.** By default (`verbose_feature_names_out=True`), `preprocessor.get_feature_names_out()` prefixes each output column with `<transformer_name>__`.
- [ ] **B.** The output columns of `ColumnTransformer` follow the order in which transformer tuples are listed, not necessarily the original DataFrame column order.
- [ ] **C.** Changing a transformer name from `"cat"` to `"Cat"` changes the prefix emitted by `get_feature_names_out()` from `cat__` to `Cat__`.
- [ ] **D.** `ColumnTransformer` requires numeric transformers to always be listed before categorical transformers, or it raises a `TypeError`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `ColumnTransformer.get_feature_names_out()` formats feature names as `<transformer_name>__<feature_name>` by default.
- **Option B (Correct):** Output columns are concatenated horizontally in the exact order of the `transformers` list.
- **Option C (Correct):** As seen in `data_preparation.ipynb`, naming the transformer `"Cat"` produces `Cat__city_Delhi`, `Cat__plan_type_Basic`, etc.
- **Option D (Incorrect):** Transformers can be listed in any order; numeric before categorical is merely a clean convention.

</details>

---

### 36. Question

A bank customer dataset has a `rating` column with values `["Low", "Medium", "High"]` and a `department` column with values `["Sales", "Engineering", "HR"]`. Which encoding choice best matches the Pre-Read guidelines?

- [ ] **A.** Use `OneHotEncoder` for both `rating` and `department`, because strings can never be represented as integers.
- [ ] **B.** Use an ordered integer mapping (`OrdinalEncoder` / `LabelEncoder` order `Low < Medium < High`) for `rating` to preserve its natural ranking, and `OneHotEncoder` for `department` because departments have no inherent order.
- [ ] **C.** Use `LabelEncoder` on `department` and `MinMaxScaler` directly on `rating` strings.
- [ ] **D.** Drop `department` from `X` and impute `rating` with `strategy="mean"`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** While one-hot encoding `rating` works, it throws away the genuine ordinal progression `"Low" < "Medium" < "High"`.
- **Option B (Correct):** As highlighted in Pre-Read Practice Exercise 1, `rating` has a genuine sequential order (appropriate for single-number ordered encoding), whereas `department` is nominal and requires `OneHotEncoder` to avoid false ranking.
- **Option C (Incorrect):** Applying `LabelEncoder` to nominal `department` introduces false ordering (`Engineering < HR < Sales`), and `MinMaxScaler` fails on raw strings.
- **Option D (Incorrect):** `strategy="mean"` cannot compute an average on strings, and dropping `department` discards valid signal.

</details>

---

### 37. Question

A house-price dataset has a `lot_area` column where 99% of houses are between 1,200 and 3,500 sq ft, and 1% are massive commercial estates of 500,000 sq ft. Several rows have missing `lot_area`. Which imputation strategy should you pick and why?

- [ ] **A.** `SimpleImputer(strategy="mean")`, because the arithmetic mean ignores extreme 500,000 sq ft estates.
- [ ] **B.** `SimpleImputer(strategy="median")`, because the extreme estates pull the mean far upward, whereas the median reflects a typical house size.
- [ ] **C.** `SimpleImputer(strategy="most_frequent")`, because numeric columns cannot use median imputation.
- [ ] **D.** `OneHotEncoder()`, because missing numeric values should become binary indicator columns.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** The mean is heavily pulled upward by extreme right-skewed outliers.
- **Option B (Correct):** Both the Notes and Video Summary emphasize choosing `strategy="median"` over `"mean"` for numeric features with significant outliers or skewness.
- **Option C (Incorrect):** Continuous numeric columns definitely use `"median"` or `"mean"`, not `"most_frequent"`.
- **Option D (Incorrect):** `OneHotEncoder` is for categorical columns and would create hundreds of sparse columns for continuous areas while still failing on `NaN` unless imputed/encoded.

</details>

---

### 38. Question

A data scientist writes the following workflow:

```python
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)
X_train, X_test, y_train, y_test = train_test_split(X_scaled, y, test_size=0.2, random_state=42)
```

What is wrong with this code, even though it executes without raising any Python errors?

- [ ] **A.** `train_test_split` cannot accept NumPy arrays returned by `fit_transform()`.
- [ ] **B.** `StandardScaler` was fitted on the entire dataset `X` before splitting, leaking the test set's mean and standard deviation into `X_train`.
- [ ] **C.** `StandardScaler` requires `y` to be passed into `fit_transform(X, y)` to scale properly.
- [ ] **D.** `test_size=0.2` must be written as `20` instead of `0.2`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `train_test_split` accepts NumPy arrays, pandas DataFrames, and SciPy sparse matrices seamlessly.
- **Option B (Correct):** Fitting the scaler before `train_test_split` leaks `X_test` row values into `scaler.mean_` and `scaler.scale_`, producing silently optimistic evaluation.
- **Option C (Incorrect):** `StandardScaler` is an unsupervised transformer; it ignores `y`.
- **Option D (Incorrect):** `test_size=0.2` correctly specifies 20% as a float proportion (whereas integer `20` would mean exactly 20 rows).

</details>

---

### 39. Question

In a fraud detection project where 95% of transactions are legitimate and 5% are fraudulent, an engineer runs `SMOTE` on the full dataset `(X, y)` and then calls `train_test_split`. Which consequences occur? Select every correct statement.

- [ ] **A.** Synthetic training rows may be generated by interpolating toward fraud cases that end up in `X_test`, causing data leakage.
- [ ] **B.** `y_test` will no longer reflect the true 5% real-world fraud rate because synthetic fraud rows now populate the test set too.
- [ ] **C.** Model evaluation on `X_test` will appear artificially optimistic compared to production performance.
- [ ] **D.** `SMOTE` will raise a `LeakageError` exception and halt execution.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Interpolating across the unsplit dataset lets future test points directly shape synthetic training examples.
- **Option B (Correct):** Oversampling before splitting puts synthetic minority points into `X_test` / `y_test`, distorting the test distribution to 50/50 instead of 95/5.
- **Option C (Correct):** Because the test set contains synthetic points near training points and artificial balance, test metrics overstate real-world accuracy/recall.
- **Option D (Incorrect):** There is no `LeakageError` in Python or `imblearn`; leakage fails silently.

</details>

---

### 40. Question

You want to preprocess a dataset with numeric `income` (contains `NaN`s and outliers), categorical `region` (contains `NaN`s, nominal strings), and a binary target `churn` (only 5% positive class). What is the strictly leakage-free execution order?

- [ ] **A.** Apply `SMOTE` -> Split train/test -> Fit `ColumnTransformer` on `X_train` -> Transform `X_test`
- [ ] **B.** Split `X, y` into train/test (`stratify=y`) -> Fit `ColumnTransformer` (median imputer + scaler for `income`; mode imputer + `OneHotEncoder` for `region`) on `X_train` -> Transform `X_train` and `X_test` -> Apply `SMOTE` only to `(X_train_prepared, y_train)`
- [ ] **C.** Fit `ColumnTransformer` on `X` -> Split train/test -> Apply `SMOTE` to `X_test`
- [ ] **D.** Impute `X` with global medians -> Apply `SMOTE` to `X` -> Fit `OneHotEncoder` on `X_test`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Running `SMOTE` before splitting causes leakage and cannot even run on raw strings/`NaN`s before imputation and encoding.
- **Option B (Correct):** Splitting first (with `stratify=y` to preserve the 5% class ratio in both splits), fitting preprocessing strictly on `X_train`, transforming both splits, and applying `SMOTE` exclusively on the prepared training set prevents all leakage and handles `NaN`/strings before `SMOTE`.
- **Option C (Incorrect):** Fitting on full `X` leaks test statistics, and applying `SMOTE` to `X_test` corrupts the test distribution.
- **Option D (Incorrect):** Imputing and oversampling before splitting causes severe leakage, and fitting an encoder on `X_test` breaks consistency.

</details>

---

### 41. Question

During model deployment on new production customer records, a customer arrives from `"Chennai"`, a city that never appeared in `X_train` (which only had `"Delhi"`, `"Mumbai"`, `"Pune"`). If the categorical pipeline used `OneHotEncoder()` with default parameters, what happens when calling `preprocessor.transform(new_customers)`?

- [ ] **A.** It silently encodes `"Chennai"` as `[0.0, 0.0, 0.0]` by default.
- [ ] **B.** It raises a `ValueError` complaining about an unknown category (`"Chennai"`), unless `handle_unknown="ignore"` was configured.
- [ ] **C.** It automatically adds a fourth column `cat__city_Chennai` to the output matrix.
- [ ] **D.** It replaces `"Chennai"` with the training mode `"Pune"` before encoding.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** All-zeros encoding only happens if `handle_unknown="ignore"` is explicitly passed; the default is `handle_unknown="error"`.
- **Option B (Correct):** By default, `OneHotEncoder(handle_unknown="error")` raises a `ValueError: Found unknown categories ['Chennai']` at `.transform()` time.
- **Option C (Incorrect):** `.transform()` never alters the fitted column schema.
- **Option D (Incorrect):** `SimpleImputer(strategy="most_frequent")` only replaces `NaN`/`None` missing entries, not valid unseen strings like `"Chennai"`.

</details>

---

### 42. Question

A student sets `OneHotEncoder(handle_unknown="ignore", drop="first")` in scikit-learn and sees a warning or unexpected behavior depending on version/configuration, OR asks what happens to an unseen category `"Chennai"` when `drop="first"` is also active. Which statement is true about `handle_unknown="ignore"` combined with `OneHotEncoder`?

- [ ] **A.** When `handle_unknown="ignore"` is used without `drop`, an unseen category encodes to `[0, 0, ..., 0]`, whereas the first category when `drop="first"` is used ALSO encodes to `[0, 0, ..., 0]`, making an unseen category indistinguishable from the dropped reference category.
- [ ] **B.** `handle_unknown="ignore"` causes `OneHotEncoder` to convert all unknown strings into `NaN` so `SimpleImputer` runs backward.
- [ ] **C.** `handle_unknown="ignore"` enables `SMOTE` inside `ColumnTransformer`.
- [ ] **D.** `handle_unknown="ignore"` forces `OneHotEncoder` to use `LabelEncoder` integers instead of binary columns.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Because `drop="first"` already represents the dropped baseline category as all zeros (`[0, 0, ...]`), encoding an unseen category as all zeros via `handle_unknown="ignore"` collides with the dropped category representation (which is why scikit-learn warns or historically disallowed combining `drop` with `handle_unknown="ignore"`).
- **Option B (Incorrect):** `OneHotEncoder` never emits `NaN` for unknown categories under `handle_unknown="ignore"`, nor do pipelines run backward.
- **Option C (Incorrect):** `handle_unknown` has nothing to do with `SMOTE`.
- **Option D (Incorrect):** Output remains binary one-hot indicator columns.

</details>

---

### 43. Question

A teammate argues: "Why bother with `Pipeline` and `ColumnTransformer` when we can just run `df['income'].fillna(df['income'].median())` and `pd.get_dummies(df)` at the top of the notebook?" Which counterarguments are valid? Select every correct statement.

- [ ] **A.** Running `.fillna()` and `pd.get_dummies()` on the full `df` before `train_test_split` leaks test-set medians and test-set categories into training.
- [ ] **B.** If a new production batch or `X_test` is missing one of the categories present in `X_train`, `pd.get_dummies(X_test)` produces fewer columns than `pd.get_dummies(X_train)`, breaking downstream model `.predict()`.
- [ ] **C.** Manual `.fillna()` steps scattered across cells are harder to maintain and prone to ordering inconsistencies between train and test.
- [ ] **D.** `pd.get_dummies()` cannot convert categorical columns into 0/1 indicator columns in pandas.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Full-dataset manual preprocessing before splitting leaks test statistics and unseen category structure.
- **Option B (Correct):** `pd.get_dummies` is stateless—it only creates columns for categories present in the DataFrame passed to it, causing column-count mismatches between train and test/production batches.
- **Option C (Correct):** As emphasized in the Notes and Video Summary, pipelines centralize sequential logic and ensure identical reproducible transformations on train and test.
- **Option D (Incorrect):** `pd.get_dummies()` does create 0/1 dummy columns; its limitation is being stateless rather than unable to dummy-encode.

</details>

---

### 44. Question

An ML engineer notices that calling `preprocessor.transform(X_test)` right after `preprocessor.fit(X_train)` runs cleanly, but later accidentally calls `preprocessor.fit_transform(X_test)` when evaluating a new test batch. What bug did the engineer introduce?

- [ ] **A.** The preprocessor overwrote the training medians, modes, and category mappings with parameters learned exclusively from `X_test`, causing test leakage/inconsistent feature representations.
- [ ] **B.** `fit_transform(X_test)` appended `X_test` rows onto `X_train` in memory.
- [ ] **C.** `fit_transform(X_test)` converted all numeric columns into `object` dtype strings.
- [ ] **D.** `fit_transform(X_test)` deleted the fitted `OneHotEncoder` step from the `ColumnTransformer`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Calling `fit_transform(X_test)` re-fits the `ColumnTransformer` on `X_test`, discarding the training medians/modes/scalers and potentially changing column order or column count if `X_test` lacks a training category!
- **Option B (Incorrect):** `fit_transform` does not concatenate datasets.
- **Option C (Incorrect):** Preprocessors output numeric arrays, never strings.
- **Option D (Incorrect):** The pipeline steps remain intact; only their learned parameters are overwritten.

</details>

---

### 45. Question

Which scikit-learn scaling setup is most appropriate if you are preparing clean, imputed numeric features (`age`, `income`) for a neural network expecting inputs bounded strictly within `[0, 1]`, vs a logistic regression model?

- [ ] **A.** Use `StandardScaler` for the neural network and `MinMaxScaler` for logistic regression.
- [ ] **B.** Use `MinMaxScaler` for the neural network (bounded `[0, 1]`) and `StandardScaler` for logistic regression (mean 0, unit variance).
- [ ] **C.** Use `LabelEncoder` for both models to rescale numeric `income`.
- [ ] **D.** Use `OneHotEncoder` on `income` for the neural network and `SimpleImputer(strategy="constant")` without scaling for logistic regression.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** This swaps the recommended use cases from Pre-Read Section C.
- **Option B (Correct):** Pre-Read Section C specifically pairs `StandardScaler` with linear/logistic regression (roughly normal data centered at 0) and `MinMaxScaler` with neural networks needing fixed `[0, 1]` bounds.
- **Option C (Incorrect):** `LabelEncoder` is for target labels, not continuous feature scaling.
- **Option D (Incorrect):** One-hot encoding continuous `income` explodes dimensionality and loses magnitude ordering.

</details>

---

### 46. Question

In a dataset where `age` has NO missing values in `raw_customers.csv` (`df['age'].isnull().sum() == 0`), a developer still includes `age` inside `numeric_pipeline = Pipeline([("imputer", SimpleImputer(strategy="median")), ("scaler", StandardScaler())])`. What happens during `fit_transform(X_train)` and future `transform(new_data)`?

- [ ] **A.** `SimpleImputer` raises an error if a column contains zero `NaN` values during `fit()`.
- [ ] **B.** During `fit(X_train)`, `SimpleImputer` learns and stores `X_train['age']`'s median anyway; existing non-null values pass through unchanged, and if future production data arrives with a missing `age`, it gets safely imputed with that training median.
- [ ] **C.** `SimpleImputer` forces every row's `age` to equal the median even when it is not `NaN`.
- [ ] **D.** `StandardScaler` skips `age` because `SimpleImputer` was a no-op on `X_train`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `SimpleImputer` handles columns with zero `NaN` values gracefully without error.
- **Option B (Correct):** Including `SimpleImputer` in the numeric pipeline is defensive engineering: non-null training values pass through untouched, while the learned training median protects the pipeline if `X_test` or production rows later contain a missing `age`.
- **Option C (Incorrect):** `SimpleImputer` only replaces `missing_values` (default `np.nan`), never valid observed values.
- **Option D (Incorrect):** `StandardScaler` scales all columns output by `SimpleImputer`.

</details>

---

### 47. Question

What happens if you pass `y` (e.g., `churned`) inside `X` into `preprocessor.fit_transform(df)` instead of separating `X = df.drop(columns="churned")` and `y = df["churned"]` first?

- [ ] **A.** If `churned` is omitted from `ColumnTransformer`'s `transformers` list (and `remainder="drop"`), it is dropped; if `churned` is accidentally included in a transformer, the target leaks into the feature matrix!
- [ ] **B.** `ColumnTransformer` automatically detects any column named `churned` or `Purchased` and splits it into `y_train` and `y_test`.
- [ ] **C.** `SimpleImputer` moves the last column of `df` into `y` automatically.
- [ ] **D.** Scikit-learn forbids calling `fit_transform` on a DataFrame with more than 4 columns.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `ColumnTransformer` has no concept of a target variable—it treats every column in its transformer lists as an input feature and drops unlisted columns when `remainder="drop"`. In `data_preparation.ipynb` Cell 14, passing `df` worked only because `churned` and `customer_id` were not in `numeric_features` or `categorical_features`!
- **Option B (Incorrect):** `ColumnTransformer` never inspects column names to split out `y`.
- **Option C (Incorrect):** `SimpleImputer` does not separate targets from features.
- **Option D (Incorrect):** Transformers handle arbitrarily many columns.

</details>

---

### 48. Question

Which edge cases can break or degrade a naive categorical preprocessing pipeline? Select every correct statement.

- [ ] **A.** Applying `OneHotEncoder()` before `SimpleImputer(strategy="most_frequent")` when a column has `NaN`, causing `NaN` to be treated as its own category (`cat__plan_type_nan`) instead of imputing to the mode.
- [ ] **B.** Using `OneHotEncoder()` with default `handle_unknown="error"` when `X_test` contains a rare category absent from `X_train`.
- [ ] **C.** Using `LabelEncoder` on a high-cardinality nominal `city` feature before linear regression, imposing arbitrary numeric order across cities.
- [ ] **D.** Using `stratify=y` in `train_test_split` when `y` is a balanced binary column (`15` zeros and `15` ones).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** In modern scikit-learn, `OneHotEncoder` encodes `np.nan` as a separate category column if not imputed first—putting `SimpleImputer` before `OneHotEncoder` prevents this.
- **Option B (Correct):** Default `handle_unknown="error"` crashes at `.transform(X_test)` when an unseen category appears.
- **Option C (Correct):** `LabelEncoder` introduces false ordinality on nominal features, misleading linear models.
- **Option D (Incorrect):** `stratify=y` on a balanced binary target works cleanly and ensures `X_train` and `X_test` both preserve the exact 50/50 split.

</details>

---

### 49. Question

When inspecting a new CSV in pandas, which call explicitly reveals whether `NaN` itself exists as a category count inside `df["City"]`?

- [ ] **A.** `df["City"].value_counts()` (with default arguments)
- [ ] **B.** `df["City"].value_counts(dropna=False)`
- [ ] **C.** `df["City"].describe()`
- [ ] **D.** `df.head(1)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** By default, `.value_counts()` has `dropna=True`, which hides missing `NaN` counts.
- **Option B (Correct):** As demonstrated in the Notes (`print(df["City"].value_counts(dropna=False))`), passing `dropna=False` includes `NaN` as its own row in the frequency table.
- **Option C (Incorrect):** `.describe()` on a string column reports `count` (non-null count), `unique`, `top`, and `freq`, without listing `NaN` frequency directly.
- **Option D (Incorrect):** `.head(1)` shows only the first row and cannot summarize missingness across the column.

</details>

---

### 50. Question

In a dataset with `customer_id` (`2001` to `2030`), `age`, `income`, `city`, `plan_type`, and `churned`, why should `customer_id` NOT be passed into `numeric_pipeline` as a model feature?

- [ ] **A.** Because `customer_id` is an arbitrary sequential identifier, not a predictive numeric quantity; including it risks spurious memorization or false numeric trends.
- [ ] **B.** Because `SimpleImputer` raises a `TypeError` on integers larger than `1000`.
- [ ] **C.** Because `customer_id` contains 8 missing values in `raw_customers.csv`.
- [ ] **D.** Because `StandardScaler` cannot scale `int64` columns.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Identifier columns like `customer_id` (`2001..2030`) carry no causal domain signal (unless specifically used to track ordering/leakage) and are excluded when defining `X = df[['age', 'income', 'city', 'plan_type']]` in `data_preparation.ipynb`.
- **Option B (Incorrect):** `SimpleImputer` handles integers of any magnitude (e.g., `income` up to `110000`).
- **Option C (Incorrect):** In `raw_customers.csv`, `customer_id` has `0` missing values (`income` has 8 missing values).
- **Option D (Incorrect):** `StandardScaler` handles both `int64` and `float64` seamlessly.

</details>

---
### 51. Question

In a dataset where `"City"` has two tied most-frequent values (`"Delhi"` appears 10 times, `"Pune"` appears 10 times, `"Mumbai"` appears 5 times, and 2 rows are `NaN`), what does `SimpleImputer(strategy="most_frequent")` choose to fill the missing values?

- [ ] **A.** It raises a `ValueError` complaining about a multimodal tie.
- [ ] **B.** It selects the lexicographically smallest tied mode (`"Delhi"`).
- [ ] **C.** It alternates `"Delhi"` and `"Pune"` row by row.
- [ ] **D.** It leaves both `NaN` values unfilled because there is no unique mode.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `SimpleImputer` resolves mode ties deterministically without raising an error.
- **Option B (Correct):** When multiple values share the highest frequency in `SimpleImputer(strategy="most_frequent")`, scikit-learn selects the smallest value in sorted order (`"Delhi" < "Pune"`).
- **Option C (Incorrect):** `SimpleImputer` stores a single scalar statistic per column in `statistics_` and fills all missing rows in that column with that one value.
- **Option D (Incorrect):** All missing values are replaced cleanly by the chosen tie-broken mode.

</details>

---

### 52. Question

Why is calling `SMOTE` BEFORE encoding categorical features (for example, directly on `["Pune", "Delhi", "Mumbai"]` strings and `NaN` values) invalid?

- [ ] **A.** `SMOTE` computes Euclidean nearest-neighbor distances and linear interpolations in feature space, which requires complete numeric inputs after imputation and encoding.
- [ ] **B.** `SMOTE` only accepts Python dictionaries rather than pandas DataFrames or NumPy arrays.
- [ ] **C.** `SMOTE` requires every column to be converted to strings first.
- [ ] **D.** `SMOTE` automatically runs `OneHotEncoder` internally and drops all numeric columns.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `SMOTE` synthesizes minority examples via nearest-neighbor interpolation (`x_new = x_i + λ × (x_nn - x_i)`), which fails on `NaN` values and raw text strings unless preprocessing (imputation + encoding) happens first (or specialized `SMOTENC` is used).
- **Option B (Incorrect):** `SMOTE.fit_resample(X, y)` accepts NumPy arrays and DataFrames.
- **Option C (Incorrect):** `SMOTE` requires numeric arrays, not strings.
- **Option D (Incorrect):** `SMOTE` performs no one-hot encoding internally.

</details>

---

### 53. Question

In a production pipeline, a team wants to retain `"age"` unchanged while applying median imputation to `"income"` and one-hot encoding to `"city"`. Which `ColumnTransformer` configurations achieve this? Select every correct statement.

- [ ] **A.** Listing `("age_pass", "passthrough", ["age"])` explicitly in `transformers=[...]` alongside `"num"` and `"cat"`.
- [ ] **B.** Setting `remainder="passthrough"` when `"age"` is the only column in `X` not listed in `transformers`.
- [ ] **C.** Omitting `"age"` from `transformers` while keeping the default `remainder="drop"`.
- [ ] **D.** Passing `"age"` into `OneHotEncoder()` inside `"cat"` so its numeric values remain unchanged.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** Passing `"passthrough"` as the transformer for `["age"]` explicitly preserves `"age"` in the output matrix.
- **Option B (Correct):** Changing `remainder="drop"` (the default) to `remainder="passthrough"` keeps any unlisted columns (`"age"`) unchanged at the end of the transformed matrix.
- **Option C (Incorrect):** With default `remainder="drop"`, omitting `"age"` silently deletes it from the output.
- **Option D (Incorrect):** `OneHotEncoder()` turns each unique age integer into a separate binary indicator column rather than keeping raw numeric values.

</details>

---

### 54. Question

Suppose a numeric feature `income` has 25% missing values and extreme high-income outliers. Which combination of strategies can BOTH impute robustly AND preserve a record of which rows originally had missing income?

- [ ] **A.** `SimpleImputer(strategy="median", add_indicator=True)`
- [ ] **B.** `SimpleImputer(strategy="mean", add_indicator=False)`
- [ ] **C.** `LabelEncoder()` followed by `MinMaxScaler()`
- [ ] **D.** `OneHotEncoder(drop="first")` directly on `income`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `strategy="median"` resists the extreme income outliers, and `add_indicator=True` appends a binary `0/1` missingness indicator column (`1` where `income` was originally `NaN`) so a downstream model can learn if missingness itself is predictive.
- **Option B (Incorrect):** `"mean"` is sensitive to extreme outliers, and `add_indicator=False` discards which rows were originally missing.
- **Option C (Incorrect):** Neither `LabelEncoder` nor `MinMaxScaler` handles `NaN` imputation or missingness tracking.
- **Option D (Incorrect):** `OneHotEncoder` is inappropriate for continuous numeric income.

</details>

---

### 55. Question

Why should `StandardScaler` generally be placed AFTER `SimpleImputer` (not before it) inside `numeric_pipeline`?

- [ ] **A.** Imputing first ensures missing values do not stay `NaN` in the scaled output and allows `StandardScaler` to compute `μ` and `σ` on the completed column consistent with the downstream model inputs.
- [ ] **B.** `StandardScaler` converts `NaN` into `"missing_value"` strings that crash `SimpleImputer`.
- [ ] **C.** `SimpleImputer` automatically resets the mean back to `50,000` if run after `StandardScaler`.
- [ ] **D.** `Pipeline` forbids placing any transformer before `SimpleImputer`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** While `StandardScaler` ignores `NaN` during `fit`, it outputs `NaN` wherever input was `NaN`; imputing first removes `NaN`s and ensures `StandardScaler` centers and scales the actual imputed array passed to the model.
- **Option B (Incorrect):** `StandardScaler` preserves `NaN` floats; it never emits strings.
- **Option C (Incorrect):** `SimpleImputer` computes the mean/median of whatever array it receives; if run after `StandardScaler`, it would impute `0` (mean) rather than `50,000`, though still leaving `NaN` unscaled during scaling.
- **Option D (Incorrect):** `Pipeline` enforces no hard rule on class ordering, though logical data-flow dictates imputing before scaling.

</details>

---

### 56. Question

If you fit `OneHotEncoder(sparse_output=True)` inside a `ColumnTransformer` alongside a dense numeric imputer (`["income"]`), what determines whether `ColumnTransformer.transform(X)` returns a dense NumPy array or a SciPy sparse matrix?

- [ ] **A.** It always returns a SciPy sparse matrix whenever any single transformer outputs sparse data.
- [ ] **B.** `ColumnTransformer` checks the overall density against `sparse_threshold` (default `0.3`): if the fraction of non-zero entries is above `0.3`, it converts the stacked output to a dense NumPy `ndarray`.
- [ ] **C.** It always returns a pandas DataFrame with string column names.
- [ ] **D.** It raises a `TypeError` unless every branch outputs the exact same type.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** As observed in `data_preparation.ipynb` Cell 12 (`OneHotEncoder()` without `sparse_output=False`), `X_train_transformed` was still a dense NumPy `array(...)`!
- **Option B (Correct):** `ColumnTransformer` uses `sparse_threshold=0.3` by default; on dense small tables (like `raw_customers.csv` where 3 of 7 columns per row are non-zero, density ≈ 3/7 ≈ 0.43 > 0.3), it automatically converts the combined result to a dense NumPy array.
- **Option C (Incorrect):** `ColumnTransformer` returns a NumPy array or SciPy sparse matrix by default (unless `.set_output(transform="pandas")` is configured).
- **Option D (Incorrect):** `ColumnTransformer` seamlessly stacks sparse and dense sub-outputs.

</details>

---

### 57. Question

Which scenarios illustrate subtle forms of **data leakage** during data preparation? Select every correct statement.

- [ ] **A.** Computing `df["income"].fillna(df["income"].median())` on the full dataset before running `train_test_split`.
- [ ] **B.** Fitting `StandardScaler` on `X_train` combined with `X_test`, then splitting afterward.
- [ ] **C.** Applying `SMOTE` to the full `(X, y)` dataset before `train_test_split`.
- [ ] **D.** Calling `preprocessor.fit(X_train)` followed by `preprocessor.transform(X_train)` and `preprocessor.transform(X_test)`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Computing the median across all rows (including future test rows) before splitting leaks test-set distribution information into `X_train`.
- **Option B (Correct):** Fitting `StandardScaler` before splitting leaks test-set mean and standard deviation into training features.
- **Option C (Correct):** Applying `SMOTE` before splitting interpolates using test rows and corrupts `y_test` proportions.
- **Option D (Incorrect):** Fitting strictly on `X_train` and calling `.transform()` on `X_train` and `X_test` is the gold-standard leakage-free workflow.

</details>

---

### 58. Question

In a dataset with 1,000 rows, a binary target `fraud` has 980 zeros (`0`) and 20 ones (`1`). Why is checking raw accuracy (`98%`) without addressing class imbalance misleading, and how does `SMOTE` help?

- [ ] **A.** A naive classifier predicting `0` for every transaction achieves 98% accuracy while catching 0% of fraud; `SMOTE` synthesizes minority-class (`1`) training rows so the model learns decision boundaries for the rare class.
- [ ] **B.** `SMOTE` guarantees 100% precision on `X_test` by modifying `y_test` labels to `1`.
- [ ] **C.** Raw accuracy is low because 980 zeros cause `OneHotEncoder` to overflow.
- [ ] **D.** `SMOTE` deletes all 20 fraud rows so the dataset becomes 100% clean.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** As explained in Pre-Read Section G, severe imbalance lets a dummy majority-class predictor score near-100% accuracy while failing completely on the rare target class; `SMOTE` generates synthetic minority examples on the training set to counter this bias.
- **Option B (Incorrect):** `SMOTE` never alters `y_test` and does not guarantee 100% precision.
- **Option C (Incorrect):** `OneHotEncoder` encodes categorical features, not numeric targets, and does not overflow on 980 rows.
- **Option D (Incorrect):** `SMOTE` oversamples the minority class (`1`), rather than deleting it.

</details>

---

### 59. Question

If a dataset contains a `signup_date` column (`"2023-01-15"`) and a `reference_date` column (`"2024-06-01"`), why is creating `tenure_days` preferred over passing raw `signup_date` strings into `OneHotEncoder`?

- [ ] **A.** Raw date strings have near-unique cardinality (creating one indicator column per unique date and failing on future dates), whereas `tenure_days` captures continuous duration that generalizes to unseen dates.
- [ ] **B.** `OneHotEncoder` cannot encode strings containing hyphens (`-`).
- [ ] **C.** `tenure_days` automatically removes all missing values from `income`.
- [ ] **D.** `pd.to_datetime()` automatically applies `StandardScaler` to all columns in the DataFrame.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** One-hot encoding high-cardinality dates explodes columns and fails to generalize to new dates in `X_test`, whereas engineered `tenure_days` turns the date into an informative, generalizable numeric feature.
- **Option B (Incorrect):** `OneHotEncoder` handles strings with hyphens without error; the problem is semantic and dimensional, not syntactic.
- **Option C (Incorrect):** Computing `tenure_days` does not affect other columns like `income`.
- **Option D (Incorrect):** `pd.to_datetime()` parses date strings into `datetime64` objects without scaling.

</details>

---

### 60. Question

You have a categorical column `plan_type` in `X_train` with values `["Basic", "Premium", "Standard", np.nan]`. When you run `SimpleImputer(strategy="most_frequent")` followed by `OneHotEncoder(sparse_output=False)`, what happens to a `NaN` entry in `X_test`?

- [ ] **A.** It stays `NaN` in all three output indicator columns.
- [ ] **B.** It is first imputed with the most frequent category learned from `X_train` (e.g., `"Basic"`), and then one-hot encoded as `[1.0, 0.0, 0.0]`.
- [ ] **C.** It is imputed using the mode of `X_test` rather than `X_train`.
- [ ] **D.** `OneHotEncoder` deletes that row from `X_test`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `SimpleImputer` fills the `NaN` before `OneHotEncoder` ever sees it.
- **Option B (Correct):** At `.transform(X_test)`, the pipeline executes sequentially: `SimpleImputer` replaces `NaN` with the training mode (`"Basic"`), and `OneHotEncoder` encodes `"Basic"` as `[1.0, 0.0, 0.0]` (alphabetical order: `Basic`, `Premium`, `Standard`).
- **Option C (Incorrect):** `.transform(X_test)` strictly uses the mode stored during `.fit(X_train)`.
- **Option D (Incorrect):** Scikit-learn transformers never drop rows during `.transform()`.

</details>

---

### 61. Question

Which statements about `SimpleImputer`, `StandardScaler`, and `OneHotEncoder` behavior on unseen test data are correct? Select every correct statement.

- [ ] **A.** `SimpleImputer.transform(X_test)` uses `statistics_` learned from `X_train`, even if `X_test` has a completely different mean or median.
- [ ] **B.** `StandardScaler.transform(X_test)` can produce negative or >1 values, and `X_test_scaled` does NOT necessarily have mean `0` and std `1`.
- [ ] **C.** `MinMaxScaler.transform(X_test)` can produce values `< 0` or `> 1` if `X_test` contains values outside `[min(X_train), max(X_train)]`.
- [ ] **D.** `OneHotEncoder.transform(X_test)` always recalculates category alphabetical ordering using only categories present in `X_test`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `statistics_` is frozen at `fit(X_train)` time and applied identically to `X_test`.
- **Option B (Correct):** Because `X_test` is shifted and scaled using `X_train`'s `μ` and `σ`, `X_test_scaled` usually has a mean slightly different from `0` and std slightly different from `1`.
- **Option C (Correct):** Test points smaller than `min(X_train)` become negative, and points larger than `max(X_train)` exceed `1.0`.
- **Option D (Incorrect):** `categories_` is learned during `fit(X_train)` and stays fixed during `transform(X_test)`.

</details>

---

### 62. Question

Suppose `X_train` has a numeric column `age` with zero missing values (`0` `NaN`s) and `X_test` has 2 missing values in `age`. If `numeric_pipeline` includes `SimpleImputer(strategy="median")`, what happens when `preprocessor.transform(X_test)` runs?

- [ ] **A.** It raises an error because `SimpleImputer` only works if `X_train` also had missing values.
- [ ] **B.** It fills the 2 missing `age` values in `X_test` using the median of `X_train["age"]` learned during `fit(X_train)`.
- [ ] **C.** It computes the median of `X_test["age"]` on the fly to fill those 2 values.
- [ ] **D.** It drops the 2 test rows containing `NaN`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `SimpleImputer` computes and stores the column statistic during `fit(X_train)` even when `X_train` has no missing entries.
- **Option B (Correct):** Having learned `X_train`'s median during `fit()`, `transform(X_test)` seamlessly imputes the unexpected missing entries in `X_test` without leakage.
- **Option C (Incorrect):** `transform()` never learns statistics from `X_test`.
- **Option D (Incorrect):** `SimpleImputer` never drops rows.

</details>

---

### 63. Question

In a team code review, a colleague inspects `df.dtypes` and sees `income: float64`, `age: int64`, `city: object`, `plan_type: object`. Why is `income` stored as `float64` while `age` is `int64` in `raw_customers.csv`?

- [ ] **A.** Because `income` contains `NaN` values, and standard NumPy/pandas integer columns (`int64`) cannot hold `NaN`, automatically upcasting `income` to `float64`.
- [ ] **B.** Because `income` values are larger than `10,000`, which exceeds the `int64` limit.
- [ ] **C.** Because pandas always stores columns starting with the letter `"i"` as `float64`.
- [ ] **D.** Because `pd.read_csv()` ran `StandardScaler` automatically on `income`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In pandas/NumPy, `NaN` is an IEEE floating-point value, so any integer column containing missing entries (`income` has 8 `NaN`s in `raw_customers.csv`) is loaded as `float64`, while complete integer columns (`age`, `customer_id`, `churned`) remain `int64`.
- **Option B (Incorrect):** `int64` stores integers up to `9.22 × 10¹⁸`, easily holding values like `110,000`.
- **Option C (Incorrect):** Column names do not determine dtypes.
- **Option D (Incorrect):** `pd.read_csv()` never scales columns.

</details>

---

### 64. Question

When building a full modeling pipeline, how can you chain `preprocessor` (`ColumnTransformer`) directly with a downstream classifier (such as `LogisticRegression`) in scikit-learn?

- [ ] **A.** Wrap both inside an outer `Pipeline(steps=[("prep", preprocessor), ("model", LogisticRegression())])` and call `.fit(X_train, y_train)`.
- [ ] **B.** Pass `LogisticRegression()` inside `OneHotEncoder(model=...)`.
- [ ] **C.** Pass `y_train` inside `ColumnTransformer` alongside `"num"` and `"cat"`.
- [ ] **D.** Call `preprocessor.fit(X_test)` first, then pass `X_test` into `LogisticRegression().fit()`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Nesting a `ColumnTransformer` as a named step inside a master `Pipeline` followed by an estimator ensures that `.fit(X_train, y_train)` and `.predict(X_test)` execute all preprocessing and modeling steps cleanly without leakage.
- **Option B (Incorrect):** `OneHotEncoder` has no `model` parameter.
- **Option C (Incorrect):** `ColumnTransformer` transforms input features `X`, never the target `y`.
- **Option D (Incorrect):** Fitting on `X_test` causes data leakage and violates train/test separation.

</details>

---

### 65. Question

Which problems arise if you scale one-hot encoded `0`/`1` binary columns using `StandardScaler()` vs leaving them unscaled? Select every correct statement.

- [ ] **A.** Scaling `0`/`1` columns destroys their clean binary indicator interpretation (`0` or `1` becomes shifted fractional z-scores depending on category prevalence).
- [ ] **B.** Sparse one-hot matrices lose sparsity if centered to non-zero values with `with_mean=True` (default), raising a `ValueError` on sparse inputs.
- [ ] **C.** `ColumnTransformer` prevents scaling binary indicators unintentionally by isolating numeric scalers inside the `"num"` pipeline only.
- [ ] **D.** `StandardScaler` refuses to accept `0.0` and `1.0` values even in dense arrays.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Binary indicators turn into non-intuitive negative/positive floats centered at the category proportion rather than clean `0`/`1` flags.
- **Option B (Correct):** `StandardScaler(with_mean=True)` raises a `ValueError: Cannot center sparse matrices` when applied directly to a sparse matrix returned by `OneHotEncoder()`.
- **Option C (Correct):** Keeping `StandardScaler` inside `numeric_pipeline` ensures categorical indicator columns stay clean `0`/`1` values.
- **Option D (Incorrect):** `StandardScaler` runs without error on dense arrays containing `0.0` and `1.0`.

</details>

---

### 66. Question

A colleague notices that `df['income'].mean()` is `61,636.36` while `df['income'].median()` is `69,500.0` in `raw_customers.csv`. Why can the mean and median diverge noticeably on a dataset of 22 non-null values?

- [ ] **A.** Because `mean` sums all 22 values and divides by 22 (being pulled downward by several lower incomes like `15,000`, `18,000`, `20,000`, `21,000`), whereas `median` depends strictly on the middle two sorted values (`67,000` and `72,000`).
- [ ] **B.** Because pandas computes `.mean()` across all 30 rows (treating `NaN` as `0`) while `.median()` ignores `NaN`.
- [ ] **C.** Because `.median()` always rounds up to the nearest `5,000`.
- [ ] **D.** Because `.mean()` includes `age` in its calculation automatically.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Both pandas `.mean()` and `.median()` ignore `NaN` (`skipna=True` by default) over the 22 valid entries, and left-skewed / lower-tail values pull the mean (`61,636.36`) below the median (`(67,000 + 72,000) / 2 = 69,500.0`).
- **Option B (Incorrect):** Pandas `.mean()` skips `NaN` by default; `1,356,000 / 22 = 61,636.36` (not divided by 30).
- **Option C (Incorrect):** Median computes the exact midpoint `(67,000 + 72,000) / 2 = 69,500.0`, with no rounding rule.
- **Option D (Incorrect):** `df['income'].mean()` operates strictly on the `income` Series.

</details>

---

### 67. Question

Which pandas / scikit-learn practices represent good data-preparation hygiene when building a reusable script? Select every correct statement.

- [ ] **A.** Always set `random_state` inside `train_test_split(...)` and `SMOTE(...)` so splits and synthetic samples are reproducible.
- [ ] **B.** Inspect `np.isnan(X_train_prepared).sum()` after preprocessing to verify zero missing values remain before model training.
- [ ] **C.** Check `preprocessor.get_feature_names_out()` to confirm expected columns were retained and properly encoded.
- [ ] **D.** Fit a separate `SimpleImputer` on `X_test` to match test-set distributions independently.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Fixing `random_state` guarantees deterministic, repeatable splits and resampling across runs.
- **Option B (Correct):** As demonstrated in the Notes, checking `np.isnan(...).sum() == 0` verifies the pipeline eliminated all missing values.
- **Option C (Correct):** Inspecting `get_feature_names_out()` catches silent column drops (like omitting `age` when `remainder="drop"`).
- **Option D (Incorrect):** Fitting a separate imputer on `X_test` violates leakage prevention and breaks training/test consistency.

</details>

---

### 68. Question

In `train_test_split(X, y, test_size=0.2, random_state=48, stratify=y)` on a 30-row balanced dataset (`15` zeros, `15` ones), what happens if you omit `stratify=y`?

- [ ] **A.** `X_train` and `X_test` are still split 24/6, but random sampling might put 5 class-1 rows and only 1 class-0 row into `y_test`, skewing evaluation on a tiny test set.
- [ ] **B.** `train_test_split` refuses to run without `stratify=y` and raises a `ValueError`.
- [ ] **C.** `y_test` automatically receives all 15 class-1 rows and `y_train` receives all 15 class-0 rows.
- [ ] **D.** `test_size=0.2` is ignored and defaults to `0.5`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Without `stratify=y`, pure random splitting on small datasets (like 6 test rows) can easily produce imbalanced class counts in `y_test`, whereas `stratify=y` locks `y_test` to `3` ones and `3` zeros.
- **Option B (Incorrect):** `stratify` defaults to `None` and is completely optional.
- **Option C (Incorrect):** Random sampling shuffles rows; it does not partition strictly by class label.
- **Option D (Incorrect):** `test_size=0.2` still allocates 20% (6 rows) to the test set.

</details>

---

### 69. Question

Suppose a dataset has an `income` column where missing values were mistakenly filled with `0` manually before calling `StandardScaler().fit_transform()`, even though valid incomes range from `15,000` to `110,000`. Why is filling missing numeric values with arbitrary `0` dangerous unless `0` is a valid domain value?

- [ ] **A.** Treating missing incomes as `0` drags the sample mean downward, inflates the standard deviation, and conflates "unknown income" with "zero earnings."
- [ ] **B.** `StandardScaler` throws a `ZeroDivisionError` whenever any single entry in a column equals `0`.
- [ ] **C.** `OneHotEncoder` converts `0` into `NaN`.
- [ ] **D.** Pandas automatically deletes rows whose numeric value equals `0`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Replacing missing values with `0` introduces artificial low outliers into a `15,000–110,000` distribution, distorting `μ`, `σ`, and learned model slopes; median imputation (optionally paired with `add_indicator=True`) avoids distorting the distribution.
- **Option B (Incorrect):** `ZeroDivisionError` only occurs if standard deviation is zero (all values identical), never because a single entry is `0`.
- **Option C (Incorrect):** `OneHotEncoder` encodes `0` as a valid category if passed to it, never `NaN`.
- **Option D (Incorrect):** Pandas retains rows with `0`.

</details>

---

### 70. Question

Which statement best summarizes why `Pipeline` and `ColumnTransformer` scale reliably as a dataset grows in rows or new features?

- [ ] **A.** Preprocessing rules are defined once per feature group (`numeric_features`, `categorical_features`), so adding new columns simply means adding column names to the appropriate list rather than duplicating manual transformation code.
- [ ] **B.** `ColumnTransformer` automatically invents new features by multiplying every string column by `2`.
- [ ] **C.** `Pipeline` compresses a 10-million-row CSV file into 10 rows without losing information.
- [ ] **D.** `ColumnTransformer` automatically detects whether a new column is a date, currency, or customer ID without any configuration.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Centralizing feature lists (`numeric_features`, `categorical_features`) lets a single `ColumnTransformer` apply consistent imputation, encoding, and scaling cleanly as datasets expand.
- **Option B (Incorrect):** `ColumnTransformer` does not invent features or multiply strings.
- **Option C (Incorrect):** `Pipeline` transforms features column-wise and preserves row counts.
- **Option D (Incorrect):** Columns must be explicitly assigned to transformers (or matched with `make_column_selector`).

</details>

---

### 71. Question

Consider the following code from `data_preparation.ipynb`:

```python
X = df[['age', 'income', 'city', 'plan_type']]
y = df['churned']
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=48, stratify=y
)
numeric_features = ["income"]
numeric_pipeline = Pipeline(steps=[("imputer", SimpleImputer(strategy="median"))])
categorical_features = ["city", "plan_type"]
categorical_pipeline = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy='most_frequent')),
    ("onehot", OneHotEncoder())
])
preprocessor = ColumnTransformer(transformers=[
    ("num", numeric_pipeline, numeric_features),
    ("Cat", categorical_pipeline, categorical_features)
])
```

Why is `X_train_transformed.shape` equal to `(24, 7)` instead of `(24, 8)` after fitting and transforming `X_train`?

- [ ] **A.** Because `OneHotEncoder` automatically dropped `"Delhi"` as a reference category.
- [ ] **B.** Because `"age"` was included in `X`, but omitted from `numeric_features = ["income"]`, so `ColumnTransformer` silently dropped `"age"` via its default `remainder="drop"`.
- [ ] **C.** Because `SimpleImputer` deleted one row from `"plan_type"`.
- [ ] **D.** Because `train_test_split` removed `"age"` when `stratify=y` was passed.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `OneHotEncoder()` has `drop=None` by default, so all 3 cities (`Delhi`, `Mumbai`, `Pune`) and all 3 plans (`Basic`, `Premium`, `Standard`) are kept (`1 + 3 + 3 = 7`).
- **Option B (Correct):** `X` has 4 columns (`age`, `income`, `city`, `plan_type`), but `numeric_features` only lists `["income"]`. With default `remainder="drop"`, `"age"` is omitted from `X_train_transformed`, yielding 7 columns instead of 8.
- **Option C (Incorrect):** `SimpleImputer` never deletes columns or rows; moreover, `24` is the row count, not `8`.
- **Option D (Incorrect):** `train_test_split` keeps all columns of `X` (`X_train.shape` is `(24, 4)`).

</details>

---

### 72. Question

Refer to the `ColumnTransformer` definition in `data_preparation.ipynb`:

```python
preprocessor = ColumnTransformer(transformers=[
    ("num", numeric_pipeline, ["income"]),
    ("Cat", categorical_pipeline, ["city", "plan_type"])
])
```

What exact list of strings is returned by `preprocessor.get_feature_names_out().tolist()` after fitting on `X_train`?

- [ ] **A.** `['income', 'city_Delhi', 'city_Mumbai', 'city_Pune', 'plan_type_Basic', 'plan_type_Premium', 'plan_type_Standard']`
- [ ] **B.** `['num__income', 'Cat__city_Delhi', 'Cat__city_Mumbai', 'Cat__city_Pune', 'Cat__plan_type_Basic', 'Cat__plan_type_Premium', 'Cat__plan_type_Standard']`
- [ ] **C.** `['num__age', 'num__income', 'cat__city_Delhi', 'cat__city_Mumbai', 'cat__city_Pune', 'cat__plan_type_Basic', 'cat__plan_type_Premium', 'cat__plan_type_Standard']`
- [ ] **D.** `['Cat__city_Pune', 'Cat__city_Delhi', 'Cat__city_Mumbai', 'num__income', 'Cat__plan_type_Basic', 'Cat__plan_type_Standard', 'Cat__plan_type_Premium']`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** By default, `ColumnTransformer` prefixes output names with `<transformer_name>__`.
- **Option B (Correct):** The first transformer is `"num"` (`num__income`) and the second is `"Cat"` with capital C (`Cat__city_Delhi`, `Cat__city_Mumbai`, `Cat__city_Pune`, `Cat__plan_type_Basic`, `Cat__plan_type_Premium`, `Cat__plan_type_Standard`—sorted alphabetically within each feature).
- **Option C (Incorrect):** `"age"` was not in `numeric_features`, and `"Cat"` is capitalized in `data_preparation.ipynb`.
- **Option D (Incorrect):** Transformer order puts `"num"` first, and `OneHotEncoder` orders categories alphabetically (`Delhi, Mumbai, Pune` and `Basic, Premium, Standard`).

</details>

---

### 73. Question

Inspect Cell 14 of `data_preparation.ipynb`:

```python
preprocessor.fit(X_train)
X_train_transformed = preprocessor.transform(X_train)
# ...
result = preprocessor.fit_transform(df)
```

In Cell 12 (`X_train_transformed`), missing `income` values were replaced with `6.7e+04` (`67,000.0`). Yet in Cell 14 (`result_df`), row index `1` (`customer_id` `2002`, whose `income` was `NaN`) shows `num__income = 69500.0`. Why did the imputed value change from `67,000.0` to `69,500.0`?

- [ ] **A.** Because Cell 14 called `preprocessor.fit_transform(df)` on the entire 30-row DataFrame `df` instead of calling `.transform(df)`, overwriting the `X_train` median (`67,000.0`) with the full-dataset median (`69,500.0`).
- [ ] **B.** Because `SimpleImputer` switches from `"median"` to `"mean"` automatically when given `df` instead of `X_train`.
- [ ] **C.** Because `pd.DataFrame(result, columns=columns)` rounds every value up by `2,500`.
- [ ] **D.** Because `df` had `age` included, which shifted `income`'s median by `2,500`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Calling `fit_transform(df)` re-fitted `preprocessor` on all 30 rows (including the 3 non-null `X_test` incomes `32000`, `95000`, `110000`), shifting the median of `income` from `67,000.0` (on `X_train`) to `69,500.0` (on full `df`)—a concrete demonstration of how fitting on full data changes statistics vs fitting only on `X_train`.
- **Option B (Incorrect):** The strategy stayed `"median"`; the full-dataset mean is `61,636.36`, not `69,500.0`.
- **Option C (Incorrect):** Wrapping an array in `pd.DataFrame()` never alters numeric values.
- **Option D (Incorrect):** `age` is ignored by `preprocessor` (`remainder="drop"`).

</details>

---

### 74. Question

Look at the code in `test.ipynb`:

```python
df = pd.DataFrame({
    "age":    [25, np.nan, 30, 35, 40],
    "salary": [40000, 50000, np.nan, 60000, 70000],
    "city":   ["Pune", "Mumbai", "Pune", "Delhi", "Mumbai"]
})

numeric_pipeline = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="mean")),
    ("scaler", StandardScaler())
])

categorical_pipeline = Pipeline(steps=[
    ("encoder", OneHotEncoder(sparse_output=False))
])

preprocessor = ColumnTransformer(transformers=[
    ("num", numeric_pipeline, ["age", "salary"]),
    ("cat", categorical_pipeline, ["city"])
])

result = preprocessor.fit_transform(df)
```

What is the exact output of `result[0]` (the first row, corresponding to `age=25, salary=40000, city="Pune"`)?

- [ ] **A.** `[-1.5, -1.5, 0.0, 0.0, 1.0]`
- [ ] **B.** `[-1.414, -1.414, 1.0, 0.0, 0.0]`
- [ ] **C.** `[0.0, 0.0, 0.0, 1.0, 0.0]`
- [ ] **D.** `[-1.5, -1.5, 1.0, 0.0, 0.0]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Mean imputation fills `age` `NaN` with `(25+30+35+40)/4 = 32.5` (`[25, 32.5, 30, 35, 40]`, `μ=32.5`, `σ=5.0` -> `(25-32.5)/5 = -1.5`) and `salary` `NaN` with `55000.0` (`μ=55000`, `σ=10000` -> `(40000-55000)/10000 = -1.5`). One-hot city columns are ordered `[Delhi, Mumbai, Pune]`, so `"Pune"` is `[0.0, 0.0, 1.0]`.
- **Option B (Incorrect):** `-1.414` would be the z-score for 5 equally spaced values without an imputed midpoint (`[10, 20, 30, 40, 50]`), and `[1.0, 0.0, 0.0]` represents `"Delhi"`, not `"Pune"`.
- **Option C (Incorrect):** `[0.0, 0.0]` would correspond to the mean (`age=32.5, salary=55000`), and `[0.0, 1.0, 0.0]` is `"Mumbai"`.
- **Option D (Incorrect):** `[1.0, 0.0, 0.0]` corresponds to `"Delhi"`, whereas `"Pune"` is the third alphabetically (`[0.0, 0.0, 1.0]`).

</details>

---

### 75. Question

Consider the following Pre-Read snippet:

```python
from sklearn.preprocessing import LabelEncoder, OneHotEncoder
import numpy as np

cities = ["Pune", "Mumbai", "Pune", "Delhi"]

le = LabelEncoder()
a = le.fit_transform(cities)

ohe = OneHotEncoder(sparse_output=False)
b = ohe.fit_transform(np.array(cities).reshape(-1, 1))
```

Which statements about `a`, `b`, and the code are true? Select every correct statement.

- [ ] **A.** `a` equals `array([2, 1, 2, 0])`.
- [ ] **B.** `b.shape` is `(4, 3)` and `b[3]` equals `array([1., 0., 0.])`.
- [ ] **C.** `.reshape(-1, 1)` is needed for `OneHotEncoder` because `OneHotEncoder` expects a 2D array `(n_samples, n_features)`, whereas `LabelEncoder` expects a 1D array `(n_samples,)`.
- [ ] **D.** `b[0]` and `b[2]` differ because `"Pune"` appears twice in `cities`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Alphabetical classes are `Delhi=0, Mumbai=1, Pune=2`, so `["Pune", "Mumbai", "Pune", "Delhi"]` maps to `[2, 1, 2, 0]`.
- **Option B (Correct):** 4 rows × 3 unique cities gives `(4, 3)`, and row 3 (`"Delhi"`) is `[1., 0., 0.]`.
- **Option C (Correct):** `LabelEncoder` encodes a 1D target vector `y`, while `OneHotEncoder` encodes 2D feature arrays `X`.
- **Option D (Incorrect):** Both row 0 and row 2 are `"Pune"`, so both encode identically as `[0., 0., 1.]`.

</details>

---
### 76. Question

Consider Cell 1 through Cell 4 of `data_preparation.ipynb` running on `raw_customers.csv`:

```python
df = pd.read_csv("./raw_customers.csv")
print(df.isnull().sum())
print(df['plan_type'].value_counts())
```

Which statements accurately match the outputs produced on `raw_customers.csv`? Select every correct statement.

- [ ] **A.** `df.isnull().sum()` reports `income: 8` and `plan_type: 2`, with `0` missing values in `customer_id`, `age`, `city`, and `churned`.
- [ ] **B.** `df['plan_type'].value_counts()` reports `Basic: 12`, `Premium: 9`, and `Standard: 7` (summing to `28` non-null rows).
- [ ] **C.** `df['city'].value_counts()` reports `10` rows each for `Pune`, `Delhi`, and `Mumbai`.
- [ ] **D.** `df.isnull().sum()` reports `age: 8` and `city: 2`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Across the 30 rows of `raw_customers.csv`, only `income` (8 missing) and `plan_type` (2 missing) have `NaN` entries.
- **Option B (Correct):** The 28 non-null `plan_type` entries break down as `Basic` (12), `Premium` (9), and `Standard` (7).
- **Option C (Correct):** Each of the 3 cities (`Pune`, `Delhi`, `Mumbai`) appears exactly 10 times across the 30 rows.
- **Option D (Incorrect):** `age` and `city` both have `0` missing values in `raw_customers.csv`.

</details>

---

### 77. Question

Look at the fitted `preprocessor` from `data_preparation.ipynb`:

```python
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=48, stratify=y
)
preprocessor.fit(X_train)
```

What values are stored inside `preprocessor.named_transformers_["Cat"].named_steps["imputer"].statistics_` after `fit(X_train)`?

- [ ] **A.** `['Delhi', 'Premium']`
- [ ] **B.** `['Pune', 'Basic']`
- [ ] **C.** `[67000.0, 'Basic']`
- [ ] **D.** `['Mumbai', 'Standard']`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** In `X_train` (24 rows), `Delhi` appears 7 times and `Premium` appears 6 times—neither is the mode.
- **Option B (Correct):** In `X_train`, `city` counts are `Pune: 9, Mumbai: 8, Delhi: 7` (mode `'Pune'`) and `plan_type` counts are `Basic: 9, Standard: 7, Premium: 6, NaN: 2` (mode `'Basic'`), so `statistics_` holds `['Pune', 'Basic']`.
- **Option C (Incorrect):** `67000.0` is stored inside the `"num"` transformer's imputer, not `"Cat"`.
- **Option D (Incorrect):** Neither `'Mumbai'` (8) nor `'Standard'` (7) is the mode in `X_train`.

</details>

---

### 78. Question

Inspect rows with index `19` (`customer_id=2020`, `age=32, income=36000.0, city='Delhi', plan_type=NaN`) and index `15` (`customer_id=2016`, `age=36, income=43000.0, city='Pune', plan_type=NaN`) in `X_train` of `data_preparation.ipynb`.

What vector does `preprocessor.transform(X_train)` produce for the row with `income=36000.0, city='Delhi', plan_type=NaN`?

- [ ] **A.** `[36000.0, 1.0, 0.0, 0.0, 0.0, 0.0, 0.0]`
- [ ] **B.** `[36000.0, 1.0, 0.0, 0.0, 1.0, 0.0, 0.0]`
- [ ] **C.** `[67000.0, 0.0, 1.0, 0.0, 0.0, 1.0, 0.0]`
- [ ] **D.** `[36000.0, 0.0, 0.0, 1.0, 0.0, 0.0, 1.0]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Because `SimpleImputer(strategy="most_frequent")` runs before `OneHotEncoder()`, `plan_type=NaN` is imputed to `'Basic'` rather than leaving `[0.0, 0.0, 0.0]`.
- **Option B (Correct):** Output columns are `['num__income', 'Cat__city_Delhi', 'Cat__city_Mumbai', 'Cat__city_Pune', 'Cat__plan_type_Basic', 'Cat__plan_type_Premium', 'Cat__plan_type_Standard']`. Thus `income=36000.0`, `city='Delhi'` (`[1, 0, 0]`), and `plan_type=NaN -> 'Basic'` (`[1, 0, 0]`) produce `[36000.0, 1.0, 0.0, 0.0, 1.0, 0.0, 0.0]`.
- **Option C (Incorrect):** `36000.0` is non-null so it is not replaced with `67000.0`, and `[0, 1, 0]` is `'Mumbai'`.
- **Option D (Incorrect):** `[0, 0, 1]` encodes `'Pune'` and `'Standard'`.

</details>

---

### 79. Question

Suppose you remove `("imputer", SimpleImputer(strategy="most_frequent"))` from `categorical_pipeline` in `data_preparation.ipynb` and run `OneHotEncoder(sparse_output=False).fit_transform(X_train[["plan_type"]])` directly on `X_train[["plan_type"]]` (which contains `'Basic'`, `'Premium'`, `'Standard'`, and 2 `NaN`s).

What happens in modern scikit-learn?

- [ ] **A.** `OneHotEncoder` treats `np.nan` as its own category and outputs shape `(24, 4)` instead of `(24, 3)`.
- [ ] **B.** `OneHotEncoder` automatically runs median imputation on `plan_type` before encoding.
- [ ] **C.** `OneHotEncoder` deletes the 2 rows with `NaN` and returns shape `(22, 3)`.
- [ ] **D.** `OneHotEncoder` raises a `KeyError` on `'Basic'`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Modern scikit-learn `OneHotEncoder` includes `np.nan` as a 4th distinct category (`['Basic', 'Premium', 'Standard', nan]`), expanding the output shape to `(24, 4)` unless `SimpleImputer` fills `NaN` first.
- **Option B (Incorrect):** `OneHotEncoder` performs no imputation (`median` is invalid on strings anyway).
- **Option C (Incorrect):** Transformers never drop rows during `fit_transform`.
- **Option D (Incorrect):** `'Basic'` is a valid string category.

</details>

---

### 80. Question

Consider this debugging snippet using `SimpleImputer`:

```python
import pandas as pd, numpy as np
from sklearn.impute import SimpleImputer

df = pd.DataFrame({"age": [25, np.nan, 30, 35, np.nan]})
imp = SimpleImputer(strategy="mean")
out = imp.fit_transform(df["age"])
```

Why does `imp.fit_transform(df["age"])` raise a `ValueError` in scikit-learn, and how do you fix it?

- [ ] **A.** `df["age"]` is a 1D pandas `Series`, whereas `SimpleImputer` expects a 2D array-like input; fix by passing `df[["age"]]` (double brackets) or `.values.reshape(-1, 1)`.
- [ ] **B.** `SimpleImputer` does not support `np.nan`; replace `np.nan` with `"missing"` first.
- [ ] **C.** `strategy="mean"` only works if the column has an even number of rows.
- [ ] **D.** `SimpleImputer` only accepts Python lists of strings.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Scikit-learn feature transformers expect 2D input `(n_samples, n_features)`; `df["age"]` returns a 1D Series `(5,)`, triggering `ValueError: Expected a 2-dimensional container but got <class 'pandas.core.series.Series'>`. Using `df[["age"]]` passes a 2D DataFrame `(5, 1)`.
- **Option B (Incorrect):** `np.nan` is the exact default `missing_values` sentinel expected by `SimpleImputer`.
- **Option C (Incorrect):** Row count parity has no effect on `strategy="mean"`.
- **Option D (Incorrect):** `SimpleImputer` accepts numeric 2D DataFrames and NumPy arrays.

</details>

---

### 81. Question

Examine the `test.ipynb` code:

```python
df = pd.DataFrame({
    "age":    [25, np.nan, 30, 35, 40],
    "salary": [40000, 50000, np.nan, 60000, 70000],
    "city":   ["Pune", "Mumbai", "Pune", "Delhi", "Mumbai"]
})
# numeric_pipeline: SimpleImputer(strategy="mean") -> StandardScaler()
# categorical_pipeline: OneHotEncoder(sparse_output=False)
```

Which statements accurately trace `preprocessor.named_transformers_["num"].named_steps["scaler"]` after `preprocessor.fit_transform(df)`? Select every correct statement.

- [ ] **A.** `scaler.mean_` equals `[32.5, 55000.0]`.
- [ ] **B.** `scaler.scale_` (population standard deviation, `ddof=0`) equals `[5.0, 10000.0]`.
- [ ] **C.** Row `2` (`age=30, salary=np.nan, city="Pune"`) transforms to `[-0.5, 0.0, 0.0, 0.0, 1.0]`.
- [ ] **D.** Row `1` (`age=np.nan, salary=50000, city="Mumbai"`) transforms to `[0.0, -1.0, 0.0, 1.0, 0.0]`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Mean of `[25, 30, 35, 40]` is `32.5`; mean of `[40000, 50000, 60000, 70000]` is `55000.0`.
- **Option B (Correct):** After mean imputation, `age = [25, 32.5, 30, 35, 40]` has deviations `[-7.5, 0, -2.5, 2.5, 7.5]`, variance `(56.25+0+6.25+6.25+56.25)/5 = 25.0`, and `σ = 5.0`. Similarly `salary` has deviations `[-15000, -5000, 0, 5000, 15000]`, variance `500,000,000 / 5 = 100,000,000`, and `σ = 10000.0`.
- **Option C (Correct):** `(30 - 32.5) / 5.0 = -0.5`, `(55000 - 55000) / 10000 = 0.0`, and `"Pune"` is `[0.0, 0.0, 1.0]`.
- **Option D (Incorrect):** For `salary=50000`, `(50000 - 55000) / 10000.0 = -0.5`, not `-1.0`, so row `1` is `[0.0, -0.5, 0.0, 1.0, 0.0]`.

</details>

---

### 82. Question

Examine the Pre-Read Feature Engineering snippet:

```python
df = pd.DataFrame({
    "join_date": pd.to_datetime(["2023-01-15", "2022-06-10", "2024-03-01"]),
    "today": pd.to_datetime("2024-06-01")
})
df["tenure_days"] = (df["today"] - df["join_date"]).dt.days
```

What would go wrong if `pd.to_datetime(...)` were omitted and `join_date` and `today` remained plain Python strings (`"2023-01-15"` and `"2024-06-01"`)?

- [ ] **A.** Subtracting two string Series with `df["today"] - df["join_date"]` raises a `TypeError` (`unsupported operand type(s) for -: 'str' and 'str'`).
- [ ] **B.** Pandas would automatically compute calendar day differences anyway and return integers.
- [ ] **C.** `.dt.days` would convert strings into one-hot encoded vectors.
- [ ] **D.** `df["tenure_days"]` would contain `NaN` for all 3 rows without raising an error.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** String subtraction (`-`) is undefined in Python/pandas and throws a `TypeError`; `pd.to_datetime()` is required to create `datetime64` Series whose difference is a `timedelta64` supporting `.dt.days`.
- **Option B (Incorrect):** Pandas does not implicitly parse date arithmetic on object/string columns.
- **Option C (Incorrect):** `.dt` accessor itself raises `AttributeError: Can only use .dt accessor with datetimelike values` on string columns.
- **Option D (Incorrect):** An exception is raised immediately on subtraction rather than silently yielding `NaN`.

</details>

---

### 83. Question

Inspect the Pre-Read leakage demonstration code:

```python
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
import pandas as pd

data = pd.DataFrame({"value": [10, 20, 30, 40, 50, 60, 70, 80]})

scaler_wrong = StandardScaler()
scaler_wrong.fit_transform(data)

train, test = train_test_split(data, test_size=0.25, random_state=42)
scaler_right = StandardScaler()
scaler_right.fit(train)
```

What values are printed by `scaler_wrong.mean_` and `scaler_right.mean_` (rounded to 3 decimals)?

- [ ] **A.** `scaler_wrong.mean_` is `[45.]` and `scaler_right.mean_` is `[46.667]`.
- [ ] **B.** Both `scaler_wrong.mean_` and `scaler_right.mean_` equal `[45.]`.
- [ ] **C.** `scaler_wrong.mean_` is `[46.667]` and `scaler_right.mean_` is `[40.]`.
- [ ] **D.** `scaler_wrong.mean_` is `[40.]` and `scaler_right.mean_` is `[45.]`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** On all 8 rows `[10..80]`, the mean is `360 / 8 = 45.0`. With `test_size=0.25, random_state=42`, `train` receives 6 rows `[10, 80, 30, 50, 40, 70]` (sum `280`), giving `280 / 6 = 46.667` (`test` holds `[20, 60]`).
- **Option B (Incorrect):** Because `test` (`[20, 60]`, mean `40`) differs from `train` (`46.667`), the two means differ.
- **Option C (Incorrect):** This reverses `wrong` vs `right` and miscalculates `right`.
- **Option D (Incorrect):** `40.0` is the mean of `test` (`(20+60)/2`), not `scaler_wrong`.

</details>

---

### 84. Question

Look closely at `data_preparation.ipynb` Cell 6 and Cell 13:

```python
X = df[['age', 'income', 'city', 'plan_type']]
y = df['churned']
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=48, stratify=y
)
```

Which statements about `X_train`, `X_test`, `y_train`, and `y_test` are true? Select every correct statement.

- [ ] **A.** `X_train.shape` is `(24, 4)` and `X_test.shape` is `(6, 4)`.
- [ ] **B.** `y_train.value_counts()` has `12` zeros and `12` ones, while `y_test.value_counts()` has `3` zeros and `3` ones.
- [ ] **C.** `X_test_transformed = preprocessor.transform(X_test)` has shape `(6, 7)` and zero `NaN` values.
- [ ] **D.** `X_test["income"]` has `0` missing values before preprocessing.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** 80% of 30 rows is `24` rows in `X_train` and 20% is `6` rows in `X_test`, each with 4 selected columns.
- **Option B (Correct):** `y` has 15 ones and 15 zeros; `stratify=y` preserves the 50/50 split (`12/12` in train, `3/3` in test).
- **Option C (Correct):** `preprocessor.transform(X_test)` outputs 6 rows × 7 transformed columns with all 3 missing `income` values in `X_test` imputed to `67000.0`.
- **Option D (Incorrect):** `X_test["income"]` actually has `3` missing (`NaN`) values (`customer_id` 2002, 2014, 2024).

</details>

---

### 85. Question

Consider this code snippet from the Pre-Read's SMOTE section:

```python
from imblearn.over_sampling import SMOTE
from collections import Counter
import numpy as np

X = np.random.RandomState(0).randn(100, 2)
y = np.array([0]*90 + [1]*10)

sm = SMOTE(random_state=0)
X_res, y_res = sm.fit_resample(X, y)
```

What are `X_res.shape` and `Counter(y_res)` after executing `sm.fit_resample(X, y)`?

- [ ] **A.** `X_res.shape == (180, 2)` and `Counter(y_res) == Counter({0: 90, 1: 90})`
- [ ] **B.** `X_res.shape == (100, 2)` and `Counter(y_res) == Counter({0: 90, 1: 10})`
- [ ] **C.** `X_res.shape == (20, 2)` and `Counter(y_res) == Counter({0: 10, 1: 10})`
- [ ] **D.** `X_res.shape == (180, 4)` and `Counter(y_res) == Counter({0: 90, 1: 90})`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** By default (`sampling_strategy="auto"`), `SMOTE` oversamples the minority class (`1`) from `10` up to match the majority class (`90`), producing `90 + 90 = 180` rows while keeping the `2` feature columns unchanged.
- **Option B (Incorrect):** `(100, 2)` is the original shape before resampling.
- **Option C (Incorrect):** `(20, 2)` would result from random undersampling of class `0` down to `10`.
- **Option D (Incorrect):** `SMOTE` adds synthetic rows, not extra feature columns (`2` remains `2`).

</details>

---

### 86. Question

Look at Cell 2 of `test.ipynb`:

```python
result = preprocessor.fit_transform(df)
columns = preprocessor.get_feature_names_out()
result_df = pd.DataFrame(result, columns=columns)
```

What happens if you instead call `pd.DataFrame(result, columns=df.columns)` right after `preprocessor.fit_transform(df)`?

- [ ] **A.** Pandas raises a `ValueError` because `result` has `5` columns (due to one-hot encoding `"city"` into 3 columns), while `df.columns` only has `3` column names (`["age", "salary", "city"]`).
- [ ] **B.** Pandas automatically repeats `"city"` three times to fill the 5 columns.
- [ ] **C.** Pandas drops the last 2 columns of `result` silently.
- [ ] **D.** `preprocessor.fit_transform(df)` returns a 3-column array automatically when assigned to a DataFrame.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `result` has shape `(5, 5)`, whereas `df.columns` has length `3`. Passing mismatched column lengths to `pd.DataFrame(result, columns=...)` raises `ValueError: Shape of passed values is (5, 5), indices imply (5, 3)`. Using `preprocessor.get_feature_names_out()` supplies the exact 5 transformed names.
- **Option B (Incorrect):** Pandas never repeats column labels to match array width.
- **Option C (Incorrect):** Pandas raises a shape mismatch `ValueError` rather than truncating columns.
- **Option D (Incorrect):** `fit_transform(df)` returns shape `(5, 5)` regardless of downstream usage.

</details>

---

### 87. Question

A student writes a `ColumnTransformer` on `raw_customers.csv` (`X = df[['age', 'income', 'city', 'plan_type']]`) and gets this error when calling `preprocessor.fit(X_train)`:

```rust
ValueError: could not convert string to float: 'Pune'
```

Which mistake in the `ColumnTransformer` or `Pipeline` setup most likely caused this exact error?

- [ ] **A.** `"city"` was accidentally included in `numeric_features` (passed to `SimpleImputer(strategy="median")` or `StandardScaler()`), which attempts float conversion on `"Pune"`.
- [ ] **B.** `"income"` was passed into `OneHotEncoder()`.
- [ ] **C.** `train_test_split` was called with `stratify=y`.
- [ ] **D.** `SimpleImputer(strategy="most_frequent")` was placed before `OneHotEncoder()`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Passing a string column like `"city"` (`'Pune'`) into a numeric imputer (`strategy="median"` / `"mean"`) or `StandardScaler()` triggers `ValueError: could not convert string to float: 'Pune'`.
- **Option B (Incorrect):** `OneHotEncoder()` accepts numeric values without trying to parse `'Pune'` as a float.
- **Option C (Incorrect):** `stratify=y` operates on `y` (`churned`) and never converts `'Pune'` to float.
- **Option D (Incorrect):** `SimpleImputer(strategy="most_frequent")` before `OneHotEncoder()` is the valid categorical pipeline pattern.

</details>

---

### 88. Question

Suppose you run `df['income'].describe()` on `raw_customers.csv` (which outputs `count: 22.0, mean: 61636.36, std: 31363.53, min: 15000.0, 25%: 33000.0, 50%: 69500.0, 75%: 90500.0, max: 110000.0`).

Which statements about these summary statistics are accurate? Select every correct statement.

- [ ] **A.** `count` is `22.0` instead of `30.0` because `income` has `8` missing (`NaN`) values and `.describe()` excludes `NaN`.
- [ ] **B.** The `50%` quartile (`69,500.0`) equals `df['income'].median()`.
- [ ] **C.** `std` (`31,363.53`) in pandas `.describe()` uses sample standard deviation (`ddof=1`), whereas `StandardScaler().scale_` uses population standard deviation (`ddof=0`).
- [ ] **D.** The `25%` value (`33,000.0`) is the minimum non-null income in `raw_customers.csv`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** There are 30 rows total and 8 missing `income` entries, leaving `22` non-null entries reported in `count`.
- **Option B (Correct):** The 50th percentile (`50%`) is by definition the median (`69,500.0`).
- **Option C (Correct):** Pandas `.std()` / `.describe()` defaults to `ddof=1` (Bessel's correction), whereas scikit-learn's `StandardScaler` computes `ddof=0`.
- **Option D (Incorrect):** The minimum non-null income is `15,000.0`, while `33,000.0` is the first quartile (`Q1`).

</details>

---

### 89. Question

Consider this code snippet:

```python
from sklearn.preprocessing import OneHotEncoder
import numpy as np

X_tr = np.array([["Pune"], ["Delhi"], ["Mumbai"]])
X_te = np.array([["Chennai"], ["Pune"]])

ohe = OneHotEncoder(sparse_output=False, handle_unknown="ignore")
ohe.fit(X_tr)
out = ohe.transform(X_te)
```

What does `out` equal?

- [ ] **A.** `array([[0., 0., 0.], [0., 0., 1.]])`
- [ ] **B.** `array([[1., 0., 0.], [0., 0., 1.]])`
- [ ] **C.** `array([[0., 0., 0., 1.], [0., 0., 1., 0.]])`
- [ ] **D.** A `ValueError` is raised on `"Chennai"`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `ohe` learns alphabetical categories `['Delhi', 'Mumbai', 'Pune']` (3 columns). With `handle_unknown="ignore"`, unseen `"Chennai"` encodes as `[0., 0., 0.]`, and `"Pune"` encodes as `[0., 0., 1.]`.
- **Option B (Incorrect):** `[1., 0., 0.]` represents `"Delhi"`, not unknown `"Chennai"`.
- **Option C (Incorrect):** `.transform()` does not add a 4th column for `"Chennai"`.
- **Option D (Incorrect):** `handle_unknown="ignore"` suppresses the `ValueError` that default `handle_unknown="error"` would raise.

</details>

---

### 90. Question

Consider the following code testing `SimpleImputer` with `strategy="constant"`:

```python
import numpy as np
from sklearn.impute import SimpleImputer

X_tr = np.array([[10.0], [20.0], [np.nan]])
X_te = np.array([[np.nan], [50.0]])

imp = SimpleImputer(strategy="constant", fill_value=-1)
imp.fit(X_tr)
print(imp.transform(X_te).flatten())
```

What exact output is printed?

- [ ] **A.** `[15. 50.]`
- [ ] **B.** `[-1. 50.]`
- [ ] **C.** `[0. 50.]`
- [ ] **D.** `[10. 50.]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `15.` would result from `strategy="mean"`, not `strategy="constant"`.
- **Option B (Correct):** `strategy="constant"` with `fill_value=-1` replaces every `NaN` in `X_te` with `-1.0`, leaving `50.0` unchanged: `[-1. 50.]`.
- **Option C (Incorrect):** `0.` would be used only if `fill_value` were left as `None` (default).
- **Option D (Incorrect):** `10.` is the minimum of `X_tr`, not `fill_value`.

</details>

---

### 91. Question

Look at the following pipeline snippet:

```python
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
import numpy as np

pipe = Pipeline([
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler())
])

X_train = np.array([[10.0], [20.0], [30.0], [np.nan], [100.0]])
pipe.fit(X_train)
```

Which statements about `pipe` after `pipe.fit(X_train)` are true? Select every correct statement.

- [ ] **A.** `pipe.named_steps["imputer"].statistics_` equals `[25.0]`.
- [ ] **B.** After imputation inside `fit`, `StandardScaler` sees `[10.0, 20.0, 30.0, 25.0, 100.0]`, whose mean (`pipe.named_steps["scaler"].mean_`) is `[37.0]`.
- [ ] **C.** `pipe.transform(np.array([[np.nan]]))` outputs `[(25.0 - 37.0) / σ]`, where `σ` is the population standard deviation of `[10.0, 20.0, 30.0, 25.0, 100.0]`.
- [ ] **D.** `pipe.transform(np.array([[np.nan]]))` outputs `[np.nan]`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Non-null values in `X_train` are `[10, 20, 30, 100]`; the median is `(20 + 30) / 2 = 25.0`.
- **Option B (Correct):** `SimpleImputer` outputs `[10, 20, 30, 25, 100]` (sum `185`), whose mean is `185 / 5 = 37.0`, and `StandardScaler` fits on that imputed array.
- **Option C (Correct):** `np.nan` is first imputed to `25.0`, then scaled using `(25.0 - 37.0) / σ`.
- **Option D (Incorrect):** Because `imputer` precedes `scaler`, `NaN` is eliminated before scaling.

</details>

---

### 92. Question

Inspect what happens if you access `df['city']` vs `df[['city']]` when constructing a `ColumnTransformer`:

```python
preprocessor = ColumnTransformer(transformers=[
    ("num", numeric_pipeline, ["income"]),
    ("cat", categorical_pipeline, "city")
])
preprocessor.fit_transform(df)
```

Why does passing `"city"` (a string) instead of `["city"]` (a list of strings) fail inside `ColumnTransformer` when `SimpleImputer` and `OneHotEncoder` are inside `categorical_pipeline`?

- [ ] **A.** Selecting `"city"` passes a 1D pandas `Series` to `categorical_pipeline`, causing `SimpleImputer` / `OneHotEncoder` to raise a `ValueError` expecting a 2D array.
- [ ] **B.** `ColumnTransformer` forbids single-column transformers regardless of brackets.
- [ ] **C.** `"city"` is treated as a file path instead of a column name.
- [ ] **D.** `SimpleImputer` converts `"city"` into lowercase automatically, breaking `OneHotEncoder`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Passing a scalar column name `"city"` slices `df["city"]` (a 1D Series), whereas passing a list `["city"]` slices `df[["city"]]` (a 2D DataFrame), which `SimpleImputer` and `OneHotEncoder` require.
- **Option B (Incorrect):** Single-column transformers work fine as long as the column is wrapped in a list (`["city"]`).
- **Option C (Incorrect):** String selectors inside `ColumnTransformer` always refer to DataFrame column names, never file paths.
- **Option D (Incorrect):** Case is never altered by `SimpleImputer`.

</details>

---

### 93. Question

Consider `data_preparation.ipynb` Cell 14 again:

```python
result = preprocessor.fit_transform(df)
columns = preprocessor.get_feature_names_out()
result_df = pd.DataFrame(result, columns=columns)
```

How many rows and columns does `result_df` have, and why?

- [ ] **A.** `30` rows and `7` columns: `df` has 30 rows, and `preprocessor` keeps `num__income` (1), `Cat__city_*` (3), and `Cat__plan_type_*` (3) while dropping `customer_id`, `age`, and `churned`.
- [ ] **B.** `30` rows and `10` columns: `customer_id`, `age`, and `churned` are passed through automatically.
- [ ] **C.** `24` rows and `7` columns: `preprocessor` remembers the 24-row train split from Cell 6.
- [ ] **D.** `22` rows and `7` columns: rows with `NaN` in `income` are dropped.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Calling `fit_transform(df)` runs on all `30` rows of `df` and emits the `7` configured output columns (`num__income` + 3 `city` + 3 `plan_type`), dropping unlisted columns `customer_id`, `age`, and `churned` (`remainder="drop"`).
- **Option B (Incorrect):** Unlisted columns are dropped unless `remainder="passthrough"` is set.
- **Option C (Incorrect):** `df` has 30 rows; `X_train` had 24 rows.
- **Option D (Incorrect):** Missing `income` rows are imputed to `69500.0`, not dropped.

</details>

---

### 94. Question

Look at this code attempting to use `LabelEncoder` inside a `ColumnTransformer`:

```python
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import LabelEncoder

ct = ColumnTransformer(transformers=[
    ("le", LabelEncoder(), ["city"])
])
ct.fit_transform(df)
```

Why does this code raise a `TypeError` (`LabelEncoder.fit_transform() takes 2 positional arguments but 3 were given`)?

- [ ] **A.** `LabelEncoder` is designed only for 1D target vectors `y`, so its `fit_transform(y)` accepts only `self` and `y`—not `(X, y)` as required by `ColumnTransformer` feature transformers.
- [ ] **B.** `LabelEncoder` requires `strategy="most_frequent"` as its first argument.
- [ ] **C.** `ColumnTransformer` does not allow a transformer tuple named `"le"`.
- [ ] **D.** `df["city"]` contains `NaN` values, which triggers a `TypeError`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `ColumnTransformer` calls `transformer.fit_transform(X_slice, y)` (3 arguments including `self`). Because `LabelEncoder` is strictly a 1D target encoder (`fit_transform(self, y)`), using it as a feature transformer inside `ColumnTransformer` raises `TypeError` (use `OneHotEncoder` or `OrdinalEncoder` for features instead).
- **Option B (Incorrect):** `LabelEncoder` has no `strategy` parameter.
- **Option C (Incorrect):** `"le"` is a completely valid transformer name.
- **Option D (Incorrect):** Even with zero `NaN`s in `df["city"]`, `LabelEncoder` cannot be placed in `ColumnTransformer`.

</details>

---

### 95. Question

Consider a dataset with `X_train` having `city` values `["Delhi", "Mumbai", "Pune"]` and `X_test` having `["Pune", "Delhi"]` (`"Mumbai"` does not appear in `X_test`).

If you fit `OneHotEncoder(sparse_output=False)` on `X_train[["city"]]` and call `.transform(X_test[["city"]])`, what is the shape of the transformed test output?

- [ ] **A.** `(2, 2)`, because `"Mumbai"` is absent in `X_test`.
- [ ] **B.** `(2, 3)`, because the fitted `OneHotEncoder` preserves all 3 training categories (`Delhi`, `Mumbai`, `Pune`), setting the `Mumbai` column to `0.0` for both test rows.
- [ ] **C.** `(3, 3)`, because `OneHotEncoder` pads a dummy row for `"Mumbai"`.
- [ ] **D.** A `ValueError` is raised whenever a training category is missing from `X_test`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** That behavior (`(2, 2)`) is the pitfall of stateless `pd.get_dummies(X_test)`, not fitted `OneHotEncoder`.
- **Option B (Correct):** `OneHotEncoder` locks its 3 columns (`Delhi`, `Mumbai`, `Pune`) at `fit(X_train)` time, so `.transform(X_test)` outputs `(2, 3)` with `0.0` in the `Mumbai` column (`[[0., 0., 1.], [1., 0., 0.]]`).
- **Option C (Incorrect):** `transform()` never adds rows.
- **Option D (Incorrect):** Unseen categories in `X_test` raise an error by default, whereas missing/unused training categories in `X_test` are completely normal and safe.

</details>

---

### 96. Question

Trace the following Python snippet:

```python
import numpy as np
from sklearn.preprocessing import MinMaxScaler

X_tr = np.array([[20.0], [40.0], [60.0]])
X_te = np.array([[10.0], [50.0], [80.0]])

mm = MinMaxScaler()
mm.fit(X_tr)
print(mm.transform(X_te).flatten())
```

What exact array is printed?

- [ ] **A.** `[0.   0.571 1.  ]`
- [ ] **B.** `[-0.25  0.75  1.5 ]`
- [ ] **C.** `[0.   0.75  1.  ]`
- [ ] **D.** `[0.25  0.75  1.25]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Rescaling using `X_te`'s own `min=10` and `max=80` would give `[0., 40/70, 1.]`, which would only happen if you leaked by fitting on `X_te`.
- **Option B (Correct):** `mm` learns `min = 20.0` and `max = 60.0` (`range = 40.0`) from `X_tr`. Transforming `X_te`: `(10 - 20)/40 = -0.25`, `(50 - 20)/40 = 0.75`, `(80 - 20)/40 = 1.5`.
- **Option C (Incorrect):** Only `clip=True` clamps outputs to `[0, 1]`, and default `clip` is `False`.
- **Option D (Incorrect):** `(10 - 20)/40` is `-0.25`, not `+0.25`.

</details>

---

### 97. Question

Inspect the behavior of `OneHotEncoder` with `drop="first"`:

```python
from sklearn.preprocessing import OneHotEncoder
import numpy as np

X = np.array([["Pune"], ["Mumbai"], ["Delhi"], ["Pune"]])
ohe = OneHotEncoder(drop="first", sparse_output=False)
out = ohe.fit_transform(X)
```

Which statements about `out` and `ohe.get_feature_names_out()` are correct? Select every correct statement.

- [ ] **A.** `out.shape` is `(4, 2)` because `"Delhi"` (the first category alphabetically) is dropped.
- [ ] **B.** `out[2]` (for `"Delhi"`) equals `[0., 0.]`.
- [ ] **C.** `out[0]` (for `"Pune"`) equals `[0., 1.]`.
- [ ] **D.** `ohe.get_feature_names_out()` returns `['x0_Delhi', 'x0_Mumbai']`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Unique sorted categories are `['Delhi', 'Mumbai', 'Pune']`; `drop="first"` drops `'Delhi'`, leaving `2` columns (`x0_Mumbai`, `x0_Pune`), so shape is `(4, 2)`.
- **Option B (Correct):** The dropped reference category `'Delhi'` is encoded as `[0., 0.]`.
- **Option C (Correct):** The remaining columns are `[Mumbai, Pune]`, so `'Pune'` is `[0., 1.]`.
- **Option D (Incorrect):** `'Delhi'` is dropped, so `get_feature_names_out()` returns `['x0_Mumbai', 'x0_Pune']`.

</details>

---

### 98. Question

Look at the following scikit-learn code:

```python
from sklearn.impute import SimpleImputer
import numpy as np

X = np.array([[10, 100], [np.nan, 200], [30, np.nan], [40, 400]])
imp = SimpleImputer(strategy="mean", add_indicator=True)
out = imp.fit_transform(X)
```

What is `out.shape`, and what are the values in row `1` (`[np.nan, 200]`)?

- [ ] **A.** `out.shape == (4, 4)` and `out[1]` is `[26.6667, 200.0, 1.0, 0.0]` (rounded to 4 decimals).
- [ ] **B.** `out.shape == (4, 2)` and `out[1]` is `[26.6667, 200.0]`.
- [ ] **C.** `out.shape == (4, 3)` and `out[1]` is `[25.0, 200.0, 1.0]`.
- [ ] **D.** `out.shape == (4, 4)` and `out[1]` is `[26.6667, 200.0, 0.0, 1.0]`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Column 0 has non-nulls `[10, 30, 40]` (mean `80/3 ≈ 26.6667`) and 1 missing value; column 1 has non-nulls `[100, 200, 400]` (mean `700/3 ≈ 233.3333`) and 1 missing value. Because both columns have missing values in `X`, `add_indicator=True` appends 2 indicator columns (`missingindicator_x0`, `missingindicator_x1`), giving shape `(4, 4)`. In row 1, col 0 was missing (`1.0`) and col 1 was present (`0.0`).
- **Option B (Incorrect):** `add_indicator=True` adds binary indicator columns for features that had missing values during `fit`.
- **Option C (Incorrect):** Both columns had missing values during `fit`, so 2 indicator columns are added (`2 + 2 = 4`), and the mean of `[10, 30, 40]` is `26.6667`, not `25.0`.
- **Option D (Incorrect):** Indicator order matches column order: col 0 was missing (`1.0`), col 1 was observed (`0.0`).

</details>

---

### 99. Question

Inspect what happens in `data_preparation.ipynb` if you add `"age"` into `numeric_features` AND add `StandardScaler()` after `SimpleImputer(strategy="median")` in `numeric_pipeline`:

```python
numeric_features = ["age", "income"]
numeric_pipeline = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler())
])
categorical_features = ["city", "plan_type"]
categorical_pipeline = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("onehot", OneHotEncoder())
])
```

What is the resulting shape of `X_train_transformed` and `X_test_transformed` (using the same 80/20 split of `raw_customers.csv`)?

- [ ] **A.** `X_train_transformed.shape == (24, 8)` and `X_test_transformed.shape == (6, 8)`
- [ ] **B.** `X_train_transformed.shape == (24, 7)` and `X_test_transformed.shape == (6, 7)`
- [ ] **C.** `X_train_transformed.shape == (24, 10)` and `X_test_transformed.shape == (6, 10)`
- [ ] **D.** `X_train_transformed.shape == (30, 8)` and `X_test_transformed.shape == (6, 8)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `2` numeric columns (`age`, `income`, scaled in place without adding columns) + `3` city one-hot columns + `3` plan_type one-hot columns = `8` columns total, across `24` train rows and `6` test rows.
- **Option B (Incorrect):** `7` columns occurred when `age` was omitted from `numeric_features`.
- **Option C (Incorrect):** `StandardScaler` transforms columns in place and never increases column count.
- **Option D (Incorrect):** `X_train` has `24` rows (80% of 30), not `30`.

</details>

---

### 100. Question

Consider a full sklearn `Pipeline` combining preprocessing and modeling:

```python
full_pipeline = Pipeline(steps=[
    ("prep", preprocessor),
    ("clf", LogisticRegression())
])
```

Which statements about `full_pipeline` are true when running `full_pipeline.fit(X_train, y_train)` and `full_pipeline.predict(X_test)`? Select every correct statement.

- [ ] **A.** Calling `full_pipeline.fit(X_train, y_train)` fits `preprocessor` on `X_train`, transforms `X_train`, and trains `LogisticRegression` on `(X_train_transformed, y_train)`.
- [ ] **B.** Calling `full_pipeline.predict(X_test)` automatically calls `preprocessor.transform(X_test)` (never `fit`!) before calling `clf.predict(...)`.
- [ ] **C.** Wrapping `preprocessor` and `clf` in a `Pipeline` prevents preprocessing leakage during cross-validation (`cross_val_score(full_pipeline, X, y, cv=5)`).
- [ ] **D.** `full_pipeline.predict(X_test)` re-fits `SimpleImputer` and `OneHotEncoder` on `X_test` before predicting.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `Pipeline.fit()` sequentially runs `.fit_transform()` on all intermediate steps (`prep`) and `.fit()` on the final estimator (`clf`).
- **Option B (Correct):** `Pipeline.predict()` runs `.transform()` on all intermediate steps and `.predict()` on the final estimator, preserving strict train/test separation.
- **Option C (Correct):** During CV, each fold fits the entire `Pipeline` (`prep` + `clf`) strictly on the `k-1` training folds and calls `.transform()` on the held-out validation fold, preventing fold-to-fold preprocessing leakage.
- **Option D (Incorrect):** `.predict()` never calls `.fit()` on intermediate transformers.

</details>

---
### 101. Question

In `raw_customers.csv` (30 rows), `income` has `8` missing values and `plan_type` has `2` missing values. What percentage of rows are missing `income` (rounded to 2 decimal places)?

- [ ] **A.** `20.00%`
- [ ] **B.** `26.67%`
- [ ] **C.** `36.36%`
- [ ] **D.** `8.00%`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `20.00%` corresponds to `6 / 30` (for example `X_test`'s row share), not `8 / 30`.
- **Option B (Correct):** `8 / 30 × 100% = 26.666...% ≈ 26.67%`.
- **Option C (Incorrect):** `36.36%` comes from dividing `8` by the `22` non-null rows (`8 / 22`), instead of dividing by the total `30` rows.
- **Option D (Incorrect):** `8` is the raw count of missing `income` rows, not the percentage out of 30.

</details>

---

### 102. Question

From `df['income'].describe()` on `raw_customers.csv`:

```rust
count        22.000000
mean      61636.363636
std       31363.529707
min       15000.000000
25%       33000.000000
50%       69500.000000
75%       90500.000000
max      110000.000000
```

What is the Interquartile Range (`IQR = Q3 - Q1`) of `income` in `raw_customers.csv`?

- [ ] **A.** `36,500`
- [ ] **B.** `57,500`
- [ ] **C.** `95,000`
- [ ] **D.** `69,500`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `36,500` is `Q2 - Q1` (`69,500 - 33,000`), not `Q3 - Q1`.
- **Option B (Correct):** `IQR = 75% - 25% = 90,500 - 33,000 = 57,500`.
- **Option C (Incorrect):** `95,000` is the total range (`max - min = 110,000 - 15,000`), not the IQR.
- **Option D (Incorrect):** `69,500` is the median (`50%` quartile), not the IQR.

</details>

---

### 103. Question

`raw_customers.csv` has `30` rows and `6` columns (`180` total cells). Across all columns, `income` has `8` missing values, `plan_type` has `2` missing values, and `customer_id`, `age`, `city`, and `churned` each have `0` missing values.

How many total missing (`NaN`) cells exist across the entire `raw_customers.csv` DataFrame? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `10`

#### Explanations:
Summing `df.isnull().sum()` across all 6 columns gives `0 (customer_id) + 0 (age) + 8 (income) + 0 (city) + 2 (plan_type) + 0 (churned) = 10` missing cells out of `180` total cells (`5.56%`).

</details>

---

### 104. Question

In the Notes, the observed sample income values are:

`[35,000, 42,000, 47,000, 52,000, 58,000, 61,000, 68,000, 90,000]`

How much larger is `SimpleImputer(strategy="mean")` compared to `SimpleImputer(strategy="median")` on this sample (`mean - median`)?

- [ ] **A.** `0`
- [ ] **B.** `1,625`
- [ ] **C.** `3,250`
- [ ] **D.** `55,000`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** The distribution is slightly right-skewed (`90,000` pulls the mean up), so mean and median are not equal.
- **Option B (Correct):** Sum = `35,000 + 42,000 + 47,000 + 52,000 + 58,000 + 61,000 + 68,000 + 90,000 = 453,000`. Mean = `453,000 / 8 = 56,625`. Median = `(52,000 + 58,000) / 2 = 55,000`. Difference = `56,625 - 55,000 = 1,625`.
- **Option C (Incorrect):** `3,250` is double the true difference.
- **Option D (Incorrect):** `55,000` is the median itself, not `mean - median`.

</details>

---

### 105. Question

Suppose a numeric feature has observed values `[20, 25, 30, 35, 390]` plus one `NaN`.

Which statements accurately compare `"mean"` and `"median"` imputation on this column? Select every correct statement.

- [ ] **A.** `SimpleImputer(strategy="mean")` replaces `NaN` with `100.0`.
- [ ] **B.** `SimpleImputer(strategy="median")` replaces `NaN` with `30.0`.
- [ ] **C.** The outlier `390` inflates the imputed mean by `70.0` units above the median.
- [ ] **D.** `SimpleImputer(strategy="median")` replaces `NaN` with `100.0`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `(20 + 25 + 30 + 35 + 390) / 5 = 500 / 5 = 100.0`.
- **Option B (Correct):** The sorted middle value of the 5 observed numbers `[20, 25, 30, 35, 390]` is `30.0`.
- **Option C (Correct):** `100.0 - 30.0 = 70.0`.
- **Option D (Incorrect):** `100.0` is the mean, not the median.

</details>

---

### 106. Question

In `data_preparation.ipynb`, `X_train` has `24` rows, and `preprocessor` transforms `X_train` into `X_train_transformed` with shape `(24, 7)`.

How many total numerical matrix elements (`rows × columns`) are inside `X_train_transformed`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `168`

#### Explanations:
`X_train_transformed` has `24` rows and `7` columns (`1` imputed `income` + `3` one-hot `city` indicators + `3` one-hot `plan_type` indicators). Total elements = `24 × 7 = 168`.

</details>

---

### 107. Question

In the Pre-Read's scaling example, `values = np.array([[10], [20], [30], [40], [50]])` is transformed by `StandardScaler()`.

What are the exact population standard deviation `σ` (`ddof=0`) and the transformed value for `50` (rounded to 3 decimal places)?

- [ ] **A.** `σ = 15.811` and scaled `50` is `1.265`.
- [ ] **B.** `σ = 14.142` and scaled `50` is `1.414`.
- [ ] **C.** `σ = 10.000` and scaled `50` is `2.000`.
- [ ] **D.** `σ = 14.142` and scaled `50` is `1.000`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `15.811` (`√250`) uses sample std (`ddof=1`), whereas `StandardScaler` uses `ddof=0`.
- **Option B (Correct):** `μ = 30`. Squared deviations are `(-20)² + (-10)² + 0² + 10² + 20² = 400 + 100 + 0 + 100 + 400 = 1000`. Population variance = `1000 / 5 = 200`, so `σ = √200 ≈ 14.142`. Scaled `50` = `(50 - 30) / √200 = 20 / 14.1421 ≈ 1.414`.
- **Option C (Incorrect):** `10.0` is neither the population nor sample standard deviation.
- **Option D (Incorrect):** `1.000` is the `MinMaxScaler` output for `50`, not the `StandardScaler` output.

</details>

---

### 108. Question

Suppose `MinMaxScaler()` is fitted on training `income` values ranging from `min = 15,000` to `max = 110,000`.

What scaled value does `MinMaxScaler.transform()` output for a customer with `income = 53,000`?

- [ ] **A.** `0.35`
- [ ] **B.** `0.40`
- [ ] **C.** `0.48`
- [ ] **D.** `0.55`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `0.35` would correspond to `x = 48,250`.
- **Option B (Correct):** `(53,000 - 15,000) / (110,000 - 15,000) = 38,000 / 95,000 = 0.40`.
- **Option C (Incorrect):** `0.48` is `53,000 / 110,000` (forgetting to subtract `min = 15,000` from both numerator and denominator).
- **Option D (Incorrect):** `0.55` would correspond to `x = 67,250`.

</details>

---

### 109. Question

A `ColumnTransformer` processes `3` numeric columns (imputed and scaled) and `3` categorical columns with `4`, `5`, and `3` unique categories respectively, using `OneHotEncoder(drop="first")`. No columns are passed through via `remainder`.

How many total output columns does `ColumnTransformer.fit_transform(X_train)` produce? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `12`

#### Explanations:
- Numeric columns remain `3` after imputation and scaling.
- With `drop="first"`, each categorical feature of `k` unique categories produces `k - 1` columns: `(4 - 1) + (5 - 1) + (3 - 1) = 3 + 4 + 2 = 9` one-hot columns.
- Total output columns = `3 + 9 = 12`.

</details>

---

### 110. Question

A dataset has `1,000` rows: `920` negative (`0`) and `80` positive (`1`). You perform a stratified `80/20` `train_test_split`, then apply `SMOTE()` (default `sampling_strategy="auto"`) strictly to `(X_train, y_train)`.

What are the final row counts of `y_train_resampled` and `y_test`?

- [ ] **A.** `y_train_resampled` has `1,472` rows (`736` of `0`, `736` of `1`); `y_test` has `200` rows (`184` of `0`, `16` of `1`).
- [ ] **B.** `y_train_resampled` has `1,840` rows (`920` of `0`, `920` of `1`); `y_test` has `200` rows.
- [ ] **C.** `y_train_resampled` has `1,472` rows; `y_test` has `368` rows (`184` of `0`, `184` of `1`).
- [ ] **D.** `y_train_resampled` has `800` rows (`400` of `0`, `400` of `1`); `y_test` has `200` rows.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `80%` stratified split puts `0.8 × 920 = 736` majority rows and `0.8 × 80 = 64` minority rows into `train` (`800` rows), and `184` majority + `16` minority into `test` (`200` rows). `SMOTE` on `train` raises class `1` from `64` to `736`, giving `736 + 736 = 1,472` training rows while leaving `y_test` untouched at `200` rows (`184` and `16`).
- **Option B (Incorrect):** `1,840` assumes `SMOTE` ran on the full `920` majority rows before splitting.
- **Option C (Incorrect):** `SMOTE` must never be applied to `y_test` (`y_test` stays `200` rows).
- **Option D (Incorrect):** `SMOTE` oversamples the minority class up to `736`, rather than splitting `800` into `400/400`.

</details>

---

### 111. Question

From the Pre-Read's Feature Engineering example:

```python
join_date = pd.to_datetime("2023-01-15")
today = pd.to_datetime("2024-06-01")
tenure_days = (today - join_date).days
```

Note that `2024` is a leap year (February 2024 has 29 days). What exact integer does `tenure_days` equal?

- [ ] **A.** `502`
- [ ] **B.** `503`
- [ ] **C.** `504`
- [ ] **D.** `498`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `502` forgets the extra leap-day (`Feb 29, 2024`).
- **Option B (Correct):** From `2023-01-15` to `2024-01-15` is `365` days (prior to Feb 29, 2024). Remaining days in Jan 2024 (`16`) + Feb (`29`, leap year) + Mar (`31`) + Apr (`30`) + May (`31`) + Jun 1 (`1`) = `138` days. `365 + 138 = 503` days.
- **Option C (Incorrect):** `504` overcounts by 1 day.
- **Option D (Incorrect):** `498` undercounts by 5 days.

</details>

---

### 112. Question

Using the same Pre-Read Feature Engineering setup (`today = pd.to_datetime("2024-06-01")`), a second customer has `join_date = pd.to_datetime("2022-06-10")`.

How many days are stored in `tenure_days` for `(today - join_date).days`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `722`

#### Explanations:
- From `2022-06-10` to `2023-06-10` = `365` days.
- From `2023-06-10` to `2024-06-10` would be `366` days (crossing leap day `2024-02-29`).
- Since `today` is `2024-06-01` (9 days before `2024-06-10`), `365 + 366 - 9 = 722` days.

</details>

---

### 113. Question

Consider a sequential numeric pipeline:

```python
pipe = Pipeline([
    ("imputer", SimpleImputer(strategy="mean")),
    ("scaler", StandardScaler())
])
X = np.array([[10.0], [np.nan], [20.0], [30.0]])
out = pipe.fit_transform(X)
```

What array does `out.flatten().round(4)` produce?

- [ ] **A.** `[-1.4142, 0.0, 0.0, 1.4142]`
- [ ] **B.** `[-1.2247, 0.0, 0.0, 1.2247]`
- [ ] **C.** `[-1.0, 0.0, 0.0, 1.0]`
- [ ] **D.** `[-1.4142, np.nan, 0.0, 1.4142]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** First, `SimpleImputer(strategy="mean")` computes mean `(10 + 20 + 30) / 3 = 20.0`, producing `[10.0, 20.0, 20.0, 30.0]`. Next, `StandardScaler` computes `μ = 20.0` and population variance `((−10)² + 0² + 0² + 10²) / 4 = 200 / 4 = 50`, so `σ = √50 ≈ 7.07107`. Dividing gives `[-10/√50, 0, 0, 10/√50] = [-1.4142, 0.0, 0.0, 1.4142]`.
- **Option B (Incorrect):** `1.2247` (`√(3/2)`) would result from dividing `200` by `3` (`ddof=1` or ignoring the imputed row), whereas `StandardScaler` divides by all `4` rows (`ddof=0`).
- **Option C (Incorrect):** `σ` is `7.071`, not `10.0`.
- **Option D (Incorrect):** `SimpleImputer` fills `np.nan` with `20.0` before `StandardScaler` runs.

</details>

---

### 114. Question

A dataset of `100` rows has `4` categorical columns containing `5`, `4`, `3`, and `8` unique categories respectively, and is passed through `OneHotEncoder(drop=None, sparse_output=False)` (with no missing values).

Which quantitative statements about the resulting `100 × C` output matrix are true? Select every correct statement.

- [ ] **A.** The output matrix has `20` columns and `2,000` total entries.
- [ ] **B.** Exactly `4` entries in every row equal `1.0`, giving `400` total `1.0` entries across the matrix.
- [ ] **C.** Exactly `1,600` entries (`80%`) in the matrix are `0.0`.
- [ ] **D.** The matrix has `16` columns because one category per feature is automatically dropped by default.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `5 + 4 + 3 + 8 = 20` columns; `100 × 20 = 2,000` total entries.
- **Option B (Correct):** Each of the `4` categorical features activates exactly one `1.0` per row, so `100 × 4 = 400` ones.
- **Option C (Correct):** `2,000 - 400 = 1,600` zeros (`1,600 / 2,000 = 80%` sparse/zeros).
- **Option D (Incorrect):** `drop=None` keeps all `20` categories; only `drop="first"` would yield `16` columns.

</details>

---

### 115. Question

A raw DataFrame `X` has `6` columns: `2` numeric (`age`, `income` — where `age` has `0` missing values and `income` has `5` missing values in `X_train`), `2` categorical (`city` with `3` categories, `region` with `4` categories), and `2` extra numeric flags (`is_vip`, `has_app`).

You build a `ColumnTransformer` with `remainder="passthrough"` containing:
- `"num"` on `["age", "income"]` using `SimpleImputer(strategy="median", add_indicator=True)`
- `"cat"` on `["city", "region"]` using `OneHotEncoder(drop=None)`

How many columns are in `preprocessor.fit_transform(X_train)`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `12`

#### Explanations:
- `"num"` outputs the `2` imputed columns (`age`, `income`) PLUS `1` missingness indicator column for `income` (since only `income` had missing values during `fit(X_train)`, `age` gets no indicator) = `3` columns.
- `"cat"` outputs `3 + 4 = 7` one-hot columns.
- `remainder="passthrough"` appends the `2` unlisted columns (`is_vip`, `has_app`) = `2` columns.
- Total = `3 + 7 + 2 = 12` columns.

</details>

---

### 116. Question

In `data_preparation.ipynb`, the `X_train` income median (`67,000.0`) differs from the full-dataset `df` income median (`69,500.0`). In `X_test` (`6` rows), the observed non-null income values are `[32,000.0, 110,000.0, 95,000.0]` (the other 3 rows are `NaN`).

Which statements accurately quantify the difference between fitting only on `X_train` vs leaking from `X_test`? Select every correct statement.

- [ ] **A.** The `3` non-null incomes in `X_test` have a median of `95,000.0` and a mean of `79,000.0`.
- [ ] **B.** Leaking `X_test` into `fit(df)` raises the learned `SimpleImputer` median from `67,000.0` (`X_train`) to `69,500.0` (`df`), a `+2,500.0` shift.
- [ ] **C.** In `X_train`, there are `19` non-null and `5` null `income` rows (`19 + 3 = 22` total non-nulls, `5 + 3 = 8` total nulls).
- [ ] **D.** The `X_train` mean of `income` (`58,894.74`) is higher than the full-dataset mean (`61,636.36`).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Sorted non-null `X_test` incomes are `[32000, 95000, 110000]`, so the median is `95,000.0` and the mean is `(32,000 + 95,000 + 110,000) / 3 = 237,000 / 3 = 79,000.0`.
- **Option B (Correct):** `69,500.0 - 67,000.0 = +2,500.0`.
- **Option C (Correct):** `24` train rows split into `19` observed + `5` `NaN`; `6` test rows split into `3` observed + `3` `NaN`.
- **Option D (Incorrect):** Because `X_test` contains higher incomes (`mean = 79,000.0`), `X_train`'s mean (`58,894.74`) is lower than the full-dataset mean (`61,636.36`).

</details>

---

### 117. Question

Consider a small numeric feature vector: `[12, 14, 15, 16, 18, 19, 20, 45, 80]`. Using standard quartiles (`Q1 = 25th percentile = 15.0`, `Q3 = 75th percentile = 20.0`) and the Tukey IQR fence rule (`x < Q1 - 1.5 × IQR` or `x > Q3 + 1.5 × IQR`):

What is the upper outlier threshold (`Q3 + 1.5 × IQR`), and how many values are flagged as outliers?

- [ ] **A.** Upper threshold `27.5`; `2` outliers (`45` and `80`).
- [ ] **B.** Upper threshold `25.0`; `2` outliers (`45` and `80`).
- [ ] **C.** Upper threshold `30.0`; `1` outlier (`80`).
- [ ] **D.** Upper threshold `27.5`; `1` outlier (`80`).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `IQR = Q3 - Q1 = 20.0 - 15.0 = 5.0`. Upper threshold = `20.0 + 1.5 × 5.0 = 27.5`. Both `45` and `80` exceed `27.5`, so `2` outliers are flagged (lower fence `15.0 - 7.5 = 7.5` flags none).
- **Option B (Incorrect):** `25.0` adds `1.0 × IQR` instead of `1.5 × IQR`.
- **Option C (Incorrect):** `30.0` adds `2.0 × IQR`.
- **Option D (Incorrect):** `45 > 27.5`, so `45` is also an outlier.

</details>

---

### 118. Question

A `MinMaxScaler()` is fitted on training values `[20, 40, 60, 80]`.

What value does `MinMaxScaler.transform()` return for a test observation equal to `35`? (Round to 2 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `0.25`

#### Explanations:
On training values `[20, 40, 60, 80]`, `min = 20` and `max = 80`, so `max - min = 60`.
Applying `(x - min) / (max - min)` to `35`:
`(35 - 20) / (80 - 20) = 15 / 60 = 0.25`.

</details>

---

### 119. Question

Suppose `StandardScaler()` is fitted ONLY on `X_train = np.array([[20.0], [40.0], [60.0]])`. Then you transform a test value `x_test = 80.0`.

What transformed value does `StandardScaler.transform([[80.0]])` output (rounded to 3 decimal places)?

- [ ] **A.** `1.000`
- [ ] **B.** `2.000`
- [ ] **C.** `2.449`
- [ ] **D.** `1.732`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `1.000` would correspond to `x = 40 + 16.33 ≈ 56.33` or sample range misunderstanding.
- **Option B (Incorrect):** `2.000` uses `20.0` as `σ` instead of `√(800/3) ≈ 16.33`.
- **Option C (Correct):** For `[20, 40, 60]`, `μ = 40.0`, variance (`ddof=0`) = `((-20)² + 0² + 20²) / 3 = 800 / 3`, and `σ = √(800 / 3) ≈ 16.32993`. Thus `(80 - 40) / 16.32993 = 40 / 16.32993 ≈ 2.449`.
- **Option D (Incorrect):** `1.732` (`√3`) is not `(80 - 40) / σ`.

</details>

---

### 120. Question

An imbalanced dataset has `500` rows (`90%` class `0`, `10%` class `1`). You perform a stratified `80/20` `train_test_split`, and then run `SMOTE(sampling_strategy="auto")` on the training set only.

How many NEW synthetic minority-class rows does `SMOTE` generate during `fit_resample(X_train, y_train)`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `320`

#### Explanations:
- `80%` of `500` rows = `400` training rows.
- Because the split is stratified, `X_train` has `90% × 400 = 360` majority (`0`) rows and `10% × 400 = 40` minority (`1`) rows.
- `SMOTE` oversamples class `1` from `40` up to match class `0` (`360`), generating `360 - 40 = 320` synthetic minority rows.

</details>

---

### 121. Question

Consider a full preprocessing + `SMOTE` pipeline on a `200`-row dataset (`180` class `0`, `20` class `1`) with columns `["age", "salary", "city", "plan"]`:
- `age` and `salary` have missing values and are imputed with `SimpleImputer(strategy="median")` then scaled with `StandardScaler()`.
- `city` (`4` categories) and `plan` (`3` categories) are imputed with `SimpleImputer(strategy="most_frequent")` then encoded with `OneHotEncoder(drop="first", sparse_output=False)`.
- `train_test_split` uses `test_size=0.25, stratify=y`, followed by `SMOTE()` on the prepared training set.

Which statements about the final arrays are true? Select every correct statement.

- [ ] **A.** `X_train_prepared` before `SMOTE` has shape `(150, 7)` (`2` numeric + `3` city + `2` plan).
- [ ] **B.** After `SMOTE` on training data, `X_train_resampled` has shape `(270, 7)` (`135` majority + `135` minority).
- [ ] **C.** `X_test_prepared` has shape `(50, 7)` (`45` majority + `5` minority in `y_test`).
- [ ] **D.** `X_test_prepared` has shape `(90, 7)` after balancing.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `75%` of `200` is `150` training rows; column count = `2 + (4 - 1) + (3 - 1) = 7`.
- **Option B (Correct):** `150` stratified training rows have `0.75 × 180 = 135` class-0 and `0.75 × 20 = 15` class-1; `SMOTE` brings class-1 up to `135`, yielding `270` rows × `7` columns.
- **Option C (Correct):** `25%` of `200` is `50` test rows (`45` class-0, `5` class-1) × `7` columns.
- **Option D (Incorrect):** `SMOTE` is never applied to `X_test_prepared`.

</details>

---

### 122. Question

You build a `ColumnTransformer` on `raw_customers.csv` (`X = df[["age", "income", "city", "plan_type"]]`, fit on `X_train`):
- `numeric_pipeline` processes `["age", "income"]` with `SimpleImputer(strategy="median", add_indicator=True)` followed by `StandardScaler()`. Note that in `X_train`, `age` has `0` missing values and `income` has `5` missing values.
- `categorical_pipeline` processes `["city", "plan_type"]` with `SimpleImputer(strategy="most_frequent")` followed by `OneHotEncoder(drop="first")`. (`city` has `3` categories; `plan_type` has `3` categories.)

How many total output columns are in `X_train_transformed`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `7`

#### Explanations:
- Numeric branch: `2` features (`age`, `income`) + `1` missing indicator (`income` only, since `age` had `0` `NaN`s in `X_train`) = `3` columns (scaling preserves column count `3`).
- Categorical branch: `(3 - 1) + (3 - 1) = 2 + 2 = 4` columns with `drop="first"`.
- Total output columns = `3 + 4 = 7`.

</details>

---

### 123. Question

Compare `StandardScaler` and `MinMaxScaler` when applied to `values = np.array([[10], [20], [30], [40], [50]])`:

```rust
StandardScaler -> [-1.414, -0.707, 0.0, 0.707, 1.414]
MinMaxScaler   -> [0.0, 0.25, 0.5, 0.75, 1.0]
```

Which quantitative properties hold across BOTH transformed arrays? Select every correct statement.

- [ ] **A.** Both transformations are strictly linear (affine) transformations, so the midpoint `30` maps to the exact center of the range (`0.0` for `StandardScaler` and `0.5` for `MinMaxScaler`), and adjacent steps remain equally spaced.
- [ ] **B.** `StandardScaler` gives a sample mean of `0.0` and population standard deviation of `1.0`, whereas `MinMaxScaler` gives a mean of `0.5` and range `1.0 - 0.0 = 1.0`.
- [ ] **C.** Both scalers preserve the relative ordering (`10 < 20 < 30 < 40 < 50`) of the values.
- [ ] **D.** Both scalers produce identical standard deviations (`1.0`) on the transformed output.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Subtracting a constant and dividing by a positive constant preserves equal spacing and maps `30` to `0.0` (standard) and `0.5` (min-max).
- **Option B (Correct):** Mean of `[-1.414, -0.707, 0, 0.707, 1.414]` is `0` with `σ = 1`; mean of `[0, 0.25, 0.5, 0.75, 1]` is `0.5` with `max - min = 1`.
- **Option C (Correct):** Positive scaling is monotonically increasing, preserving order.
- **Option D (Incorrect):** The population standard deviation of `[0, 0.25, 0.5, 0.75, 1]` is `√(0.125) ≈ 0.354`, not `1.0`.

</details>

---

### 124. Question

In `test.ipynb`, `age` in `df` is `[25, np.nan, 30, 35, 40]`. The numeric pipeline runs `SimpleImputer(strategy="mean")` followed by `StandardScaler()`.

What exact transformed value does `StandardScaler` output for `age = 40`? (Round to 1 decimal place)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `1.5`

#### Explanations:
1. `SimpleImputer(strategy="mean")` computes the mean of `[25, 30, 35, 40]` = `130 / 4 = 32.5`, producing `[25.0, 32.5, 30.0, 35.0, 40.0]`.
2. `StandardScaler` computes `μ = 32.5` and population variance (`ddof=0`) = `((-7.5)² + 0² + (-2.5)² + 2.5² + 7.5²) / 5 = (56.25 + 0 + 6.25 + 6.25 + 56.25) / 5 = 125 / 5 = 25.0`, so `σ = √25.0 = 5.0`.
3. For `age = 40`: `(40.0 - 32.5) / 5.0 = 7.5 / 5.0 = 1.5`.

</details>

---

### 125. Question

In `data_preparation.ipynb`, the categorical pipeline encodes `["city", "plan_type"]` (`3` cities, `3` plan types) with `OneHotEncoder(drop=None)` on the `24` rows of `X_train` (after `SimpleImputer(strategy="most_frequent")` removes all `NaN`s). Consider ONLY the `6` one-hot encoded columns across all `24` rows (`24 × 6` sub-matrix).

How many `0.0` entries exist in that `24 × 6` one-hot sub-matrix? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `96`

#### Explanations:
- The one-hot sub-matrix has `24 × 6 = 144` total entries.
- Each of the `24` rows has exactly `1` active (`1.0`) city indicator and `1` active (`1.0`) plan_type indicator = `2` ones per row, or `24 × 2 = 48` total `1.0` entries.
- Remaining entries are `0.0`: `144 - 48 = 96`.

</details>

---
