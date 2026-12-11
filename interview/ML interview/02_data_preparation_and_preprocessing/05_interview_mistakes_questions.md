# Topic 02: Data Preparation & Preprocessing
## File 05: Interview Mistakes & Anti-Pattern Questions

> **Curriculum Source**: Grounded strictly in [Session 16: Data Preparation for ML](file:///d:/Data/Github/course/sessions/.md/2/16.%20Data%20Preparation%20for%20ML)  
> **Orientation**: Analyzing flawed candidate interview statements, identifying common junior misconceptions in preprocessing, and articulating the rigorous, production-grade correction.  
> **Phase**: Candidate Flawed Statements, Interviewer Critique Prompts, Core Flaw Diagnoses, and Model Corrective Responses.

---

### Mistake 01: "We Should Fit StandardScaler on the Full Dataset Before Splitting"

#### Candidate Statement
> *"To ensure our scaling is as accurate as possible, we should fit StandardScaler on the entire dataset before calling train_test_split. That way, the scaler learns the true mean and standard deviation across all available data."*

#### Interviewer Critique Prompts
1. What fundamental evaluation principle does fitting on the entire dataset violate?
2. Using the Session 16 example (mean 45.0 vs 46.667), explain how information from the test set leaks into training.
3. How should an applied ML engineer structure the split and transformation sequence?

#### Interviewer Critique & Core Flaw
- **The Core Flaw**: The candidate fails to recognize distributional data leakage. The test set simulates unseen future production data; computing statistics across the entire dataset contaminates the training set with test set distribution properties.
- **The Reality**: In Session 16, the full dataset mean was `45.0`, while the true training mean was `46.667`. The model is trained on data scaled using knowledge of the test set, creating overly optimistic test scores that collapse in production.
- **Model Corrective Response**: *"Fitting a scaler on the entire dataset before splitting causes data leakage. The test set must remain completely unseen. We must split first, call `scaler.fit_transform(X_train)`, and then call strictly `scaler.transform(X_test)` using the frozen training parameters."*

---

### Mistake 02: "LabelEncoder is Interchangeable with OneHotEncoder and Saves Memory on Features"

#### Candidate Statement
> *"OneHotEncoder creates too many columns and bloats the memory footprint. I always use LabelEncoder on categorical features like City or Department because it neatly encodes them into a single column of integers (0, 1, 2)."*

#### Interviewer Critique Prompts
1. What false mathematical assumption does `LabelEncoder` introduce when applied to a nominal feature column?
2. Why does a linear model or logistic regression misinterpret integer-encoded cities (`Delhi=0, Mumbai=1, Pune=2`)?
3. For what specific variable is `LabelEncoder` intended in Scikit-Learn?

#### Interviewer Critique & Core Flaw
- **The Core Flaw**: The candidate ignores the distinction between nominal categories (no natural order) and ordinal categories (real hierarchy).
- **The Reality**: `LabelEncoder` assigns sequential integers that impose an artificial distance and ordering (`Pune > Mumbai > Delhi`). Linear models multiply weights by these integers, falsely assuming Pune has twice the impact of Mumbai. Scikit-learn documentation explicitly states `LabelEncoder` is intended only for the target vector `y`.
- **Model Corrective Response**: *"LabelEncoder imposes an artificial ordinal hierarchy on nominal features. In linear models, encoding Delhi as 0 and Pune as 2 forces the model to treat Pune as mathematically larger than Delhi. Features with no natural order must be one-hot encoded; LabelEncoder is strictly reserved for the target variable `y`."*

---

### Mistake 03: "Mean Imputation is Always Better Than Median Because It Uses All the Data"

#### Candidate Statement
> *"Mean imputation is statistically superior to median imputation because the arithmetic mean incorporates every single observation in the column into its calculation, whereas the median just throws away all values except the middle one."*

#### Interviewer Critique Prompts
1. Why is incorporating every single observation a major liability when the feature distribution contains extreme outliers?
2. Explain with the Session 16 Income sample why the mean ($56,625) is distorted compared to the median ($55,000).
3. When is mean imputation acceptable, and when is median mandatory?

#### Interviewer Critique & Core Flaw
- **The Core Flaw**: The candidate confuses sample inclusion with statistical robustness. The mean minimizes squared errors and has a breakdown point of 0%, meaning a single extreme outlier can pull the mean arbitrarily far from the true center.
- **The Reality**: In Session 16, an income outlier of $90,000 pulls the mean up to $56,625, while the median remains robustly centered at $55,000. Imputing with the mean injects an inflated value into typical applicant profiles.
- **Model Corrective Response**: *"The fact that the mean uses every observation is precisely why it is vulnerable to outliers. A single multi-millionaire outlier will drastically pull the mean upward, imputing unrealistically high incomes into missing entries. For skewed distributions with outliers, median imputation is far more robust."*

---

### Mistake 04: "Pandas `get_dummies()` and `fillna()` are Production-Ready Machine Learning Preprocessors"

#### Candidate Statement
> *"I don't bother with Scikit-Learn Pipelines or ColumnTransformer. It's much easier to clean data directly in Pandas using `df.fillna(df.median())` and `pd.get_dummies(df)`."*

#### Interviewer Critique Prompts
1. What fatal production failure occurs when `pd.get_dummies()` encounters test or inference data missing one of the training categories?
2. Why does calling `df.fillna(df.median())` globally cause data leakage?
3. How does Scikit-Learn's `Pipeline` solve both reproducibility and serialization?

#### Interviewer Critique & Core Flaw
- **The Core Flaw**: The candidate conflates ad-hoc script exploration with stateful production engineering. `pd.get_dummies()` does not store state or freeze category definitions.
- **The Reality**: If `pd.get_dummies()` is called on test data that lacks a rare category, it generates fewer columns than the training matrix, causing an immediate crash when passed to the model. Furthermore, `df.fillna()` cannot be serialized into an atomic deployment artifact.
- **Model Corrective Response**: *"Pandas operations do not store state. If a test batch lacks a category, `pd.get_dummies()` generates fewer columns, crashing the model. Scikit-Learn's `OneHotEncoder` and `Pipeline` freeze learned training categories and medians, serialize cleanly via `joblib`, and guarantee identical matrix dimensions during inference."*

---

### Mistake 05: "Tree-Based Models Require Feature Standardization to Converge"

#### Candidate Statement
> *"Before training my Random Forest classifier, I always pass all continuous features through StandardScaler so that the tree can split the features fairly without large features dominating small ones."*

#### Interviewer Critique Prompts
1. How does a Decision Tree evaluate splits on continuous features?
2. Is the Gini impurity reduction or threshold selection affected when a feature is multiplied by a positive constant or shifted by a mean?
3. Why does feature scaling matter for Logistic Regression but not for Random Forests?

#### Interviewer Critique & Core Flaw
- **The Core Flaw**: The candidate does not understand the mathematical split mechanics of decision trees.
- **The Reality**: Decision trees evaluate split thresholds by sorting values along single feature axes independently. Monotonic linear transformations (scaling by standard deviation and shifting by mean) preserve the exact rank order of all samples. The optimal split point simply shifts by the same factor, leaving node purity, sample partitions, and predictions identical.
- **Model Corrective Response**: *"Decision trees are split-invariant under monotonic feature transformations. A tree only asks whether a feature is above or below a threshold; multiplying a column by 1,000 doesn't change a single split decision. Feature scaling is necessary for gradient-based and distance-based models (like Logistic Regression and SVMs), but completely redundant for Random Forests."*

---

### Mistake 06: "OneHotEncoder Drops Columns When It Encounters Unseen Categories in Production"

#### Candidate Statement
> *"If an unseen city appears in production, OneHotEncoder will automatically drop that column and adjust the model weights accordingly."*

#### Interviewer Critique Prompts
1. What actually happens by default when `OneHotEncoder.transform()` encounters an unseen category?
2. Can a trained machine learning model dynamically "drop columns and adjust weights" at runtime?
3. How must `OneHotEncoder` be configured to handle novel categories safely in production?

#### Interviewer Critique & Core Flaw
- **The Core Flaw**: The candidate misunderstands the static nature of linear algebra matrices and Scikit-Learn's default exception handling.
- **The Reality**: By default, `OneHotEncoder(handle_unknown='error')` raises a fatal `ValueError`. Furthermore, a fitted model's weight vector `W` has fixed dimension `D`; dropping a column at runtime would cause an immediate shape mismatch crash. Setting `handle_unknown='ignore'` represents novel categories as an all-zero vector across existing indicator columns.
- **Model Corrective Response**: *"By default, OneHotEncoder crashes with a ValueError when encountering an unseen category. A model cannot dynamically drop columns at runtime because matrix dimensions are fixed. To handle novel categories safely, we must configure `handle_unknown='ignore'`, which encodes unseen categories as all-zeros across that feature's indicator columns."*

---

### Mistake 07: "SMOTE Can Be Run on the Entire Dataset Before Splitting Train and Test Sets"

#### Candidate Statement
> *"Our dataset is heavily imbalanced with only 2% fraud cases. To ensure our test evaluation is balanced and reliable, we should apply SMOTE to balance the classes across the entire dataset before calling train_test_split."*

#### Interviewer Critique Prompts
1. What severe data leakage occurs when SMOTE is applied prior to partitioning?
2. What happens to the validity of the test set when synthetic samples are included in evaluation?
3. Where in the workflow must SMOTE be executed?

#### Interviewer Critique & Core Flaw
- **The Core Flaw**: The candidate introduces synthetic contamination and test leakage.
- **The Reality**: Applying SMOTE globally synthesizes points along vectors connecting test rows to training rows. When partitioned, clones of test data end up in training. Furthermore, evaluating on synthetic test data distorts real-world precision and recall.
- **Model Corrective Response**: *"Applying SMOTE before splitting is catastrophic data leakage. Synthetic points created from test rows leak directly into the training set. Furthermore, the test set must reflect the real-world imbalanced distribution. SMOTE must strictly run only on training data after the train-test split."*

---

### Mistake 08: "Binary One-Hot Encoded Columns Must Be Standardized with StandardScaler"

#### Candidate Statement
> *"To ensure every column has mean 0 and standard deviation 1, I always pass the entire output of ColumnTransformer (including one-hot encoded binary columns) through StandardScaler."*

#### Interviewer Critique Prompts
1. What happens to the binary interpretability of 0/1 indicator columns when standardized?
2. What happens to memory consumption when a sparse matrix containing mostly zeros is standardized?
3. Which columns should enter the `StandardScaler` pipeline?

#### Interviewer Critique & Core Flaw
- **The Core Flaw**: The candidate standardizes categorical coordinates without understanding the destruction of sparsity and interpretability.
- **The Reality**: Standardizing a 0/1 column converts `0` into a negative float (e.g. `-0.45`) and `1` into a positive float (e.g. `+2.10`). This converts memory-efficient sparse matrices into dense matrices, exploding RAM usage while obscuring binary presence/absence semantics.
- **Model Corrective Response**: *"One-hot encoded columns are already bounded binary indicators. Standardizing them converts zeros into negative floats, destroying matrix sparsity and inflating memory usage. `StandardScaler` should be isolated strictly to the numerical feature pipeline."*

---

### Mistake 09: "ColumnTransformer Keeps All Original Columns by Default"

#### Candidate Statement
> *"In ColumnTransformer, you only need to specify the columns you want to transform. All other columns in the DataFrame are automatically kept and passed through to the final matrix."*

#### Interviewer Critique Prompts
1. What is the default value of the `remainder` parameter in `ColumnTransformer`?
2. Explain the silent bug in Session 16's Colab notebook where `age` was omitted from `numeric_features`.
3. How do you explicitly preserve unmentioned columns?

#### Interviewer Critique & Core Flaw
- **The Core Flaw**: The candidate assumes Scikit-Learn preserves unmentioned columns by default.
- **The Reality**: In Scikit-Learn, `ColumnTransformer` defaults to `remainder='drop'`. Any column not listed in `transformers` is silently discarded. In `data_preparation.ipynb`, omitting `age` from `numeric_features` dropped it completely, reducing output features from 8 to 7 without an error.
- **Model Corrective Response**: *"By default, ColumnTransformer silently drops any column not explicitly declared in its transformers list (`remainder='drop'`). To preserve unlisted columns, you must explicitly pass `remainder='passthrough'`."*

---

### Mistake 10: "Imputing Missing Values After One-Hot Encoding is the Same as Imputing Before"

#### Candidate Statement
> *"In our categorical pipeline, the order of steps doesn't matter. Whether we impute missing values first and then One-Hot Encode, or One-Hot Encode first and then impute, the output matrix is identical."*

#### Interviewer Critique Prompts
1. What does `OneHotEncoder` do when it encounters `NaN` strings if missingness is not imputed first?
2. Once a column is expanded into multiple binary columns, can an imputer compute the 'most frequent category'?
3. What is the correct sequence of steps in a categorical pipeline?

#### Interviewer Critique & Core Flaw
- **The Core Flaw**: The candidate does not understand sequential dependency in Scikit-Learn pipelines.
- **The Reality**: In a categorical pipeline, `OneHotEncoder` needs complete categories to construct its binary basis vectors. If it runs first on data with `NaN`, it either crashes or creates a separate `City_nan` indicator column. Furthermore, once one-hot encoded into binary columns, the original categorical column no longer exists, making mode imputation impossible.
- **Model Corrective Response**: *"The sequence in a categorical pipeline is strictly ordered: we must impute missing categories first using mode imputation (`SimpleImputer(strategy='most_frequent')`), and then One-Hot Encode the completed categories. Reversing the order either crashes the encoder or creates unwanted missingness indicator columns."*
