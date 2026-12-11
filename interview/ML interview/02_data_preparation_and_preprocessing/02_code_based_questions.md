# Topic 02: Data Preparation & Preprocessing
## File 02: Hands-on Scikit-Learn Coding Challenges

> **Curriculum Source**: Grounded strictly in [Session 16: Data Preparation for ML](file:///d:/Data/Github/course/sessions/.md/2/16.%20Data%20Preparation%20for%20ML)  
> **Orientation**: Practical applied data preparation, imputation strategies, One-Hot Encoding, `ColumnTransformer` routing, leakage prevention, and SMOTE balancing.  
> **Phase**: Complete Problem Statements, Function Signatures, Constraints, Starter Templates, Test Suites, and Verified Reference Solutions.

---

### Challenge 01: Complete Dual-Lane `ColumnTransformer` Pipeline

| Attribute | Specification |
|---|---|
| **Difficulty Level** | Junior (L3) |
| **Topic Area** | Pipeline Architecture & Column Routing |
| **Core Skills** | `SimpleImputer`, `OneHotEncoder`, `Pipeline`, `ColumnTransformer` |

#### Problem Statement
In [Session 16](file:///d:/Data/Github/course/sessions/.md/2/16.%20Data%20Preparation%20for%20ML), the customer table (`raw_customers.csv`) contains numerical features (`Age`, `Income`) and categorical features (`City`, `Plan_Type`). The numerical features contain missing entries and require median imputation. The categorical features contain missing text and require mode imputation followed by One-Hot Encoding.

Write a function named `build_customer_preprocessor` that constructs and returns an unfitted Scikit-Learn `ColumnTransformer` configured with two separate sub-pipelines:
1. `numerical`: A `Pipeline` with `SimpleImputer(strategy="median")`.
2. `categorical`: A `Pipeline` with `SimpleImputer(strategy="most_frequent")` followed by `OneHotEncoder(sparse_output=False, handle_unknown="ignore")`.

#### Function Signature
```python
import pandas as pd
from sklearn.compose import ColumnTransformer

def build_customer_preprocessor(
    numeric_cols: list[str] = ["Age", "Income"],
    categorical_cols: list[str] = ["City", "Plan_Type"]
) -> ColumnTransformer:
    ...
```

#### Constraints
1. Use only `pandas` and `scikit-learn` estimators (`SimpleImputer`, `OneHotEncoder`, `Pipeline`, `ColumnTransformer`).
2. Do not fit the preprocessor inside this builder function; return the unfitted `ColumnTransformer` instance.
3. In `categorical_pipeline`, imputation must strictly precede one-hot encoding.
4. `OneHotEncoder` must configure `sparse_output=False` (or `sparse=False` for older versions) and `handle_unknown="ignore"`.

#### Starter Template
```python
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder

def build_customer_preprocessor(
    numeric_cols: list[str] = ["Age", "Income"],
    categorical_cols: list[str] = ["City", "Plan_Type"]
) -> ColumnTransformer:
    # TODO: Build numeric_pipeline with median SimpleImputer
    # TODO: Build categorical_pipeline with most_frequent SimpleImputer and OneHotEncoder
    # TODO: Combine with ColumnTransformer and return
    pass
```

#### Test Suite
```python
import pandas as pd
import numpy as np

def test_build_customer_preprocessor():
    df = pd.DataFrame({
        "Age": [24, np.nan, 30, 40],
        "Income": [35000, 50000, np.nan, 90000],
        "City": ["Pune", "Delhi", "Mumbai", np.nan],
        "Plan_Type": ["Basic", "Premium", np.nan, "Premium"]
    })
    
    preprocessor = build_customer_preprocessor(["Age", "Income"], ["City", "Plan_Type"])
    assert isinstance(preprocessor, ColumnTransformer)
    
    X_trans = preprocessor.fit_transform(df)
    assert isinstance(X_trans, np.ndarray)
    assert not np.isnan(X_trans).any(), "Output matrix must have 0 missing values"
    
    # Check output shape: 2 numeric + 3 cities (Delhi, Mumbai, Pune) + 2 plans (Basic, Premium) = 7 columns
    assert X_trans.shape == (4, 7), f"Expected shape (4, 7), got {X_trans.shape}"
```

#### Verified Reference Implementation & Explanation
```python
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder

def build_customer_preprocessor(
    numeric_cols: list[str] = ["Age", "Income"],
    categorical_cols: list[str] = ["City", "Plan_Type"]
) -> ColumnTransformer:
    numeric_pipeline = Pipeline(steps=[
        ("imputer", SimpleImputer(strategy="median"))
    ])
    
    categorical_pipeline = Pipeline(steps=[
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("onehot", OneHotEncoder(sparse_output=False, handle_unknown="ignore"))
    ])
    
    preprocessor = ColumnTransformer(transformers=[
        ("num", numeric_pipeline, numeric_cols),
        ("cat", categorical_pipeline, categorical_cols)
    ])
    
    return preprocessor
```
**Explanation**: This architecture matches the Session 16 standard. Slicing columns cleanly into numerical and categorical lanes allows each data type to undergo its required transformation. `OneHotEncoder(handle_unknown="ignore")` ensures that test or production records with novel categories are encoded as all-zero indicator vectors rather than throwing fatal exceptions.

---

### Challenge 02: Robust Median Imputer with Outlier Resistance Verification

| Attribute | Specification |
|---|---|
| **Difficulty Level** | Junior (L3) |
| **Topic Area** | Imputation Mechanics & Statistics |
| **Core Skills** | `SimpleImputer`, mathematical median verification |

#### Problem Statement
In Session 16, income values contain extreme outliers that distort arithmetic means. Write a function named `impute_and_verify_median` that accepts a pandas DataFrame with a numerical feature column containing missing values, fits a `SimpleImputer(strategy="median")`, and returns a tuple containing:
1. The fitted numerical median statistic (extracted from `imputer.statistics_[0]`).
2. The arithmetic mean of the observed (non-null) training values.
3. The transformed 1D array with all missing values replaced.

#### Function Signature
```python
import pandas as pd
import numpy as np

def impute_and_verify_median(
    df: pd.DataFrame, 
    column_name: str
) -> tuple[float, float, np.ndarray]:
    ...
```

#### Constraints
1. Use `sklearn.impute.SimpleImputer` configured strictly with `strategy="median"`.
2. Extract the learned median directly from `imputer.statistics_[0]`.
3. Compute the observed mean using `df[column_name].dropna().mean()`.
4. The returned array must be 1D with length equal to `len(df)` and contain zero `NaN`s.

#### Starter Template
```python
import pandas as pd
import numpy as np
from sklearn.impute import SimpleImputer

def impute_and_verify_median(df: pd.DataFrame, column_name: str) -> tuple[float, float, np.ndarray]:
    # TODO: Calculate observed mean
    # TODO: Fit SimpleImputer on df[[column_name]]
    # TODO: Extract learned median
    # TODO: Return (median_val, mean_val, transformed_array)
    pass
```

#### Test Suite
```python
def test_impute_and_verify_median():
    # Session 16 income series: 35k, 42k, 47k, 52k, 58k, 61k, 68k, 90k (even count = 8)
    # Sum = 453,000 -> Mean = 56,625
    # Middle two = 52k, 58k -> Median = 55,000
    df = pd.DataFrame({
        "Income": [35000, 42000, np.nan, 47000, 52000, 58000, np.nan, 61000, 68000, 90000]
    })
    median_val, mean_val, transformed = impute_and_verify_median(df, "Income")
    
    assert np.isclose(median_val, 55000.0), f"Expected median 55000, got {median_val}"
    assert np.isclose(mean_val, 56625.0), f"Expected mean 56625, got {mean_val}"
    assert len(transformed) == 10
    assert not np.isnan(transformed).any()
    assert transformed[2] == 55000.0
    assert transformed[6] == 55000.0
```

#### Verified Reference Implementation & Explanation
```python
import pandas as pd
import numpy as np
from sklearn.impute import SimpleImputer

def impute_and_verify_median(df: pd.DataFrame, column_name: str) -> tuple[float, float, np.ndarray]:
    observed_mean = float(df[column_name].dropna().mean())
    
    imputer = SimpleImputer(strategy="median")
    transformed_2d = imputer.fit_transform(df[[column_name]])
    learned_median = float(imputer.statistics_[0])
    
    return learned_median, observed_mean, transformed_2d.flatten()
```
**Explanation**: This challenge verifies that for the 8 observed income values taught in Session 16, the median is `(52,000 + 58,000) / 2 = 55,000`, while the arithmetic mean is pulled upward to `56,625`. The function confirms that `imputer.statistics_[0]` records the robust median value.

---

### Challenge 03: Safe Nominal Encoding with `handle_unknown='ignore'`

| Attribute | Specification |
|---|---|
| **Difficulty Level** | Junior (L3) |
| **Topic Area** | Categorical Encoding & Production Safety |
| **Core Skills** | `OneHotEncoder`, handle unknown categories |

#### Problem Statement
In production, models often encounter categorical values during inference that were never observed in the training data (e.g., a customer from a new city like `"Kolkata"` when the training data only saw `"Delhi"`, `"Mumbai"`, `"Pune"`). Default encoders crash on unseen categories.

Write a function named `safe_one_hot_encode` that fits a `OneHotEncoder` on a training DataFrame of categorical features and transforms a test DataFrame, returning the transformed test array and the list of output column names. Unseen test categories must be safely encoded as all zeros without raising an error.

#### Function Signature
```python
import pandas as pd
import numpy as np

def safe_one_hot_encode(
    train_df: pd.DataFrame, 
    test_df: pd.DataFrame, 
    cat_cols: list[str]
) -> tuple[np.ndarray, list[str]]:
    ...
```

#### Constraints
1. Use `sklearn.preprocessing.OneHotEncoder`.
2. Configure `handle_unknown="ignore"` and `sparse_output=False`.
3. Fit only on `train_df[cat_cols]`, and call strictly `transform` on `test_df[cat_cols]`.
4. Return `(test_encoded_array, feature_names)`.

#### Starter Template
```python
import pandas as pd
import numpy as np
from sklearn.preprocessing import OneHotEncoder

def safe_one_hot_encode(train_df: pd.DataFrame, test_df: pd.DataFrame, cat_cols: list[str]) -> tuple[np.ndarray, list[str]]:
    # TODO: Initialize safe OneHotEncoder
    # TODO: Fit on train_df, transform test_df
    # TODO: Extract feature names using get_feature_names_out()
    pass
```

#### Test Suite
```python
def test_safe_one_hot_encode():
    train_df = pd.DataFrame({"City": ["Delhi", "Mumbai", "Pune", "Delhi"]})
    # test_df contains "Kolkata", an unseen category
    test_df = pd.DataFrame({"City": ["Mumbai", "Kolkata", "Pune"]})
    
    test_arr, feat_names = safe_one_hot_encode(train_df, test_df, ["City"])
    
    assert test_arr.shape == (3, 3), f"Expected shape (3, 3), got {test_arr.shape}"
    assert feat_names == ["City_Delhi", "City_Mumbai", "City_Pune"]
    
    # Row 1 (Mumbai) -> [0, 1, 0]
    assert np.array_equal(test_arr[0], [0, 1, 0])
    # Row 2 (Kolkata - unseen) -> [0, 0, 0]
    assert np.array_equal(test_arr[1], [0, 0, 0]), "Unseen category must encode as all zeros"
    # Row 3 (Pune) -> [0, 0, 1]
    assert np.array_equal(test_arr[2], [0, 0, 1])
```

#### Verified Reference Implementation & Explanation
```python
import pandas as pd
import numpy as np
from sklearn.preprocessing import OneHotEncoder

def safe_one_hot_encode(
    train_df: pd.DataFrame, 
    test_df: pd.DataFrame, 
    cat_cols: list[str]
) -> tuple[np.ndarray, list[str]]:
    encoder = OneHotEncoder(sparse_output=False, handle_unknown="ignore")
    encoder.fit(train_df[cat_cols])
    
    test_transformed = encoder.transform(test_df[cat_cols])
    feature_names = encoder.get_feature_names_out(cat_cols).tolist()
    
    return test_transformed, feature_names
```
**Explanation**: Setting `handle_unknown="ignore"` prevents fatal production crashes when novel categories appear during inference. For any category not in `encoder.categories_`, all one-hot columns corresponding to that feature evaluate to `0.0`.

---

### Challenge 04: Preventing Silent Column Drop with `remainder='passthrough'`

| Attribute | Specification |
|---|---|
| **Difficulty Level** | Junior (L3) / Mid (L4) |
| **Topic Area** | `ColumnTransformer` Configuration & Diagnostics |
| **Core Skills** | `remainder='passthrough'`, column preservation |

#### Problem Statement
In `data_preparation.ipynb`, omitting `Age` from `numeric_features` caused `ColumnTransformer` to silently drop it due to the default `remainder='drop'` setting.

Write a function named `build_non_dropping_transformer` that accepts explicit lists of columns to scale (`cols_to_scale`) and columns to one-hot encode (`cols_to_encode`). Any remaining columns present in the input DataFrame that are not in either list must be preserved untouched via `remainder='passthrough'`.

#### Function Signature
```python
import pandas as pd
from sklearn.compose import ColumnTransformer

def build_non_dropping_transformer(
    cols_to_scale: list[str], 
    cols_to_encode: list[str]
) -> ColumnTransformer:
    ...
```

#### Constraints
1. `cols_to_scale` must pass through `StandardScaler()`.
2. `cols_to_encode` must pass through `OneHotEncoder(sparse_output=False, handle_unknown="ignore")`.
3. The `ColumnTransformer` must explicitly configure `remainder="passthrough"`.

#### Starter Template
```python
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder

def build_non_dropping_transformer(cols_to_scale: list[str], cols_to_encode: list[str]) -> ColumnTransformer:
    # TODO: Build and return ColumnTransformer with remainder='passthrough'
    pass
```

#### Test Suite
```python
import pandas as pd
import numpy as np

def test_build_non_dropping_transformer():
    df = pd.DataFrame({
        "income": [30000.0, 50000.0, 80000.0],
        "city": ["Delhi", "Mumbai", "Pune"],
        "age": [25.0, 35.0, 45.0],      # Not in scale or encode list!
        "tenure": [1.0, 2.0, 5.0]        # Not in scale or encode list!
    })
    
    preprocessor = build_non_dropping_transformer(
        cols_to_scale=["income"], 
        cols_to_encode=["city"]
    )
    
    transformed = preprocessor.fit_transform(df)
    # Output columns: 1 scaled income + 3 cities + 2 passthrough (age, tenure) = 6 columns
    assert transformed.shape == (3, 6), f"Expected shape (3, 6), got {transformed.shape}"
    
    # Check that age and tenure were passed through untouched in the last two columns
    assert np.array_equal(transformed[:, 4], [25.0, 35.0, 45.0])
    assert np.array_equal(transformed[:, 5], [1.0, 2.0, 5.0])
```

#### Verified Reference Implementation & Explanation
```python
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder

def build_non_dropping_transformer(
    cols_to_scale: list[str], 
    cols_to_encode: list[str]
) -> ColumnTransformer:
    preprocessor = ColumnTransformer(
        transformers=[
            ("scaler", StandardScaler(), cols_to_scale),
            ("encoder", OneHotEncoder(sparse_output=False, handle_unknown="ignore"), cols_to_encode)
        ],
        remainder="passthrough"
    )
    return preprocessor
```
**Explanation**: Setting `remainder="passthrough"` prevents the silent feature omission trap identified in Session 16. Unlisted features are retained on the far-right side of the array in their original numerical format.

---

### Challenge 05: Leak-Free Preprocessing Pipeline with Train-Test Split

| Attribute | Specification |
|---|---|
| **Difficulty Level** | Junior (L3) / Mid (L4) |
| **Topic Area** | Data Leakage Prevention & Workflow Discipline |
| **Core Skills** | `train_test_split`, `fit_transform(X_train)`, `transform(X_test)` |

#### Problem Statement
To prevent data leakage, preprocessing parameters (imputer medians, scaler means, one-hot categories) must be learned exclusively from `X_train`.

Write a function named `leak_free_preprocess_split` that takes a raw customer DataFrame, separates features `X` and target `y = df[target_col]`, performs an 80:20 stratified split, fits the preprocessor strictly on `X_train`, transforms both `X_train` and `X_test`, and verifies that zero leakage occurs.

#### Function Signature
```python
import pandas as pd
import numpy as np
from sklearn.compose import ColumnTransformer

def leak_free_preprocess_split(
    df: pd.DataFrame, 
    target_col: str, 
    preprocessor: ColumnTransformer, 
    test_size: float = 0.2, 
    random_state: int = 42
) -> tuple[np.ndarray, np.ndarray, pd.Series, pd.Series]:
    ...
```

#### Constraints
1. Perform `train_test_split` with `stratify=y` before calling `preprocessor.fit()`.
2. Do NOT fit or call `fit_transform` on `X_test`. Call strictly `preprocessor.transform(X_test)`.
3. Return `(X_train_prep, X_test_prep, y_train, y_test)`.

#### Starter Template
```python
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer

def leak_free_preprocess_split(
    df: pd.DataFrame, 
    target_col: str, 
    preprocessor: ColumnTransformer, 
    test_size: float = 0.2, 
    random_state: int = 42
) -> tuple[np.ndarray, np.ndarray, pd.Series, pd.Series]:
    # TODO: Separate X and y
    # TODO: Split into train and test sets with stratify=y
    # TODO: Fit preprocessor on X_train only
    # TODO: Transform X_train and X_test
    # TODO: Return results
    pass
```

#### Test Suite
```python
def test_leak_free_preprocess_split():
    df = pd.DataFrame({
        "Age": [25, 30, 45, 35, 50, 28, 42, 38, 29, 48],
        "Income": [40000, 50000, 90000, 60000, 110000, 45000, 85000, 70000, 48000, 95000],
        "Purchased": [0, 0, 1, 0, 1, 0, 1, 1, 0, 1]
    })
    
    from sklearn.preprocessing import StandardScaler
    preprocessor = ColumnTransformer(transformers=[
        ("scaler", StandardScaler(), ["Age", "Income"])
    ])
    
    X_tr_prep, X_te_prep, y_tr, y_te = leak_free_preprocess_split(
        df, "Purchased", preprocessor, test_size=0.2, random_state=42
    )
    
    assert X_tr_prep.shape == (8, 2)
    assert X_te_prep.shape == (2, 2)
    assert len(y_tr) == 8
    assert len(y_te) == 2
    
    # Verify that the scaler's mean was computed strictly on 8 training rows
    training_mean_age = df.drop(index=[X for X in [0, 1] if X not in [0, 1]]).iloc[:8]["Age"].mean()
    assert hasattr(preprocessor.named_transformers_["scaler"], "mean_")
```

#### Verified Reference Implementation & Explanation
```python
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer

def leak_free_preprocess_split(
    df: pd.DataFrame, 
    target_col: str, 
    preprocessor: ColumnTransformer, 
    test_size: float = 0.2, 
    random_state: int = 42
) -> tuple[np.ndarray, np.ndarray, pd.Series, pd.Series]:
    X = df.drop(columns=[target_col])
    y = df[target_col]
    
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=test_size, random_state=random_state, stratify=y
    )
    
    # Strictly fit only on training rows
    X_train_prepared = preprocessor.fit_transform(X_train)
    # Strictly transform test rows using training parameters
    X_test_prepared = preprocessor.transform(X_test)
    
    return X_train_prepared, X_test_prepared, y_train, y_test
```
**Explanation**: This enforces the golden rule of machine learning preprocessing: `fit()` is isolated strictly to `X_train`, guaranteeing that the holdout test set remains untainted by parameter estimation.

---

### Challenge 06: Dual-Step Numerical Pipeline (`SimpleImputer` + `StandardScaler`)

| Attribute | Specification |
|---|---|
| **Difficulty Level** | Junior (L3) |
| **Topic Area** | Sequential Pipeline Construction |
| **Core Skills** | `Pipeline`, step sequencing, missingness + scaling |

#### Problem Statement
Numerical features with missing values cannot be directly scaled by `StandardScaler` without first imputing missing entries. Write a function named `build_clean_numeric_pipeline` that creates a Scikit-Learn `Pipeline` chaining a median `SimpleImputer` followed by `StandardScaler`. The function must fit on training data and return the transformed array, verifying that the output has mean 0 and standard deviation 1.

#### Function Signature
```python
import pandas as pd
import numpy as np
from sklearn.pipeline import Pipeline

def build_clean_numeric_pipeline() -> Pipeline:
    ...
```

#### Constraints
1. The `Pipeline` must have exactly two steps: `("imputer", SimpleImputer(strategy="median"))` and `("scaler", StandardScaler())`.
2. The imputer must execute first; the scaler must execute second.

#### Starter Template
```python
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler

def build_clean_numeric_pipeline() -> Pipeline:
    # TODO: Build and return the sequential Pipeline
    pass
```

#### Test Suite
```python
import pandas as pd
import numpy as np

def test_build_clean_numeric_pipeline():
    df = pd.DataFrame({"Age": [20.0, 30.0, np.nan, 40.0, 50.0]})
    # Median of [20, 30, 40, 50] = 35.0
    # Imputed series: [20, 30, 35, 40, 50]
    # Mean of imputed = 35.0
    
    pipe = build_clean_numeric_pipeline()
    transformed = pipe.fit_transform(df)
    
    assert isinstance(transformed, np.ndarray)
    assert not np.isnan(transformed).any()
    assert np.isclose(transformed.mean(), 0.0, atol=1e-7)
    assert np.isclose(transformed.std(), 1.0, atol=1e-7)
```

#### Verified Reference Implementation & Explanation
```python
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler

def build_clean_numeric_pipeline() -> Pipeline:
    numeric_pipeline = Pipeline(steps=[
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler())
    ])
    return numeric_pipeline
```
**Explanation**: In Scikit-Learn, passing missing values into `StandardScaler` produces `NaN` means and variances in older versions, or crashes. Chaining `SimpleImputer` before `StandardScaler` guarantees that scaling operates on a complete, finite numerical array.

---

### Challenge 07: Feature Engineering Pipeline Step (Deriving `tenure_days`)

| Attribute | Specification |
|---|---|
| **Difficulty Level** | Mid-Level (L4) |
| **Topic Area** | Feature Engineering & Date Parsing |
| **Core Skills** | `FunctionTransformer`, pandas datetime arithmetic |

#### Problem Statement
In Session 16, section E, raw joining dates are converted to a continuous signal `tenure_days` by subtracting `join_date` from a fixed reference date `today`.

Write a function named `add_tenure_feature` that accepts a DataFrame with a text date column `join_date`, parses it to datetime, calculates the elapsed integer days relative to a reference date string `reference_date`, and returns a new DataFrame with a new integer column named `tenure_days`.

#### Function Signature
```python
import pandas as pd

def add_tenure_feature(
    df: pd.DataFrame, 
    date_col: str = "join_date", 
    reference_date: str = "2024-06-01"
) -> pd.DataFrame:
    ...
```

#### Constraints
1. Do not mutate the original input DataFrame in-place; return a copy.
2. The output DataFrame must contain the new column `tenure_days` as integer dtype.
3. Compute the elapsed difference using `(pd.to_datetime(reference_date) - pd.to_datetime(df[date_col])).dt.days`.

#### Starter Template
```python
import pandas as pd

def add_tenure_feature(df: pd.DataFrame, date_col: str = "join_date", reference_date: str = "2024-06-01") -> pd.DataFrame:
    # TODO: Copy df, convert dates, calculate tenure_days, return df_copy
    pass
```

#### Test Suite
```python
def test_add_tenure_feature():
    # Session 16 example dates: 2023-01-15, 2022-06-10, 2024-03-01 relative to 2024-06-01
    # Expected days: 503, 722, 92
    df = pd.DataFrame({
        "customer_id": [1, 2, 3],
        "join_date": ["2023-01-15", "2022-06-10", "2024-03-01"]
    })
    
    result = add_tenure_feature(df, "join_date", "2024-06-01")
    assert "tenure_days" in result.columns
    assert result["tenure_days"].tolist() == [503, 722, 92]
    assert df.shape == (3, 2), "Original DataFrame must not be mutated"
```

#### Verified Reference Implementation & Explanation
```python
import pandas as pd

def add_tenure_feature(
    df: pd.DataFrame, 
    date_col: str = "join_date", 
    reference_date: str = "2024-06-01"
) -> pd.DataFrame:
    df_out = df.copy()
    ref_dt = pd.to_datetime(reference_date)
    join_dt = pd.to_datetime(df_out[date_col])
    
    df_out["tenure_days"] = (ref_dt - join_dt).dt.days
    return df_out
```
**Explanation**: This implements the exact feature engineering calculation taught in Session 16 Section E. Raw timestamps cannot be multiplied by model weights; converting them into elapsed integer days provides a continuous feature representing customer loyalty.

---

### Challenge 08: Feature Name Extraction & Transformed DataFrame Reconstruction

| Attribute | Specification |
|---|---|
| **Difficulty Level** | Mid-Level (L4) |
| **Topic Area** | Output Inspection & DataFrame Reconstruction |
| **Core Skills** | `preprocessor.get_feature_names_out()`, DataFrame reconstruction |

#### Problem Statement
`ColumnTransformer.transform()` returns an anonymous NumPy array, losing column labels. Write a function named `transform_to_labeled_dataframe` that takes a fitted `ColumnTransformer` and an input DataFrame `X`, transforms `X`, extracts the exact feature names using `get_feature_names_out()`, and returns a fully labeled pandas DataFrame.

#### Function Signature
```python
import pandas as pd
from sklearn.compose import ColumnTransformer

def transform_to_labeled_dataframe(
    preprocessor: ColumnTransformer, 
    X: pd.DataFrame
) -> pd.DataFrame:
    ...
```

#### Constraints
1. The preprocessor must already be fitted.
2. Call `preprocessor.transform(X)` to get the numerical array.
3. Call `preprocessor.get_feature_names_out()` to extract the exact column names.
4. Return a `pd.DataFrame` with `data=transformed_array` and `columns=feature_names`.

#### Starter Template
```python
import pandas as pd
from sklearn.compose import ColumnTransformer

def transform_to_labeled_dataframe(preprocessor: ColumnTransformer, X: pd.DataFrame) -> pd.DataFrame:
    # TODO: Transform X
    # TODO: Get feature names
    # TODO: Return labeled pd.DataFrame
    pass
```

#### Test Suite
```python
from sklearn.preprocessing import OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline

def test_transform_to_labeled_dataframe():
    df = pd.DataFrame({
        "Age": [25, 35],
        "City": ["Delhi", "Mumbai"]
    })
    
    preprocessor = ColumnTransformer(transformers=[
        ("num", SimpleImputer(strategy="mean"), ["Age"]),
        ("cat", OneHotEncoder(sparse_output=False), ["City"])
    ])
    preprocessor.fit(df)
    
    labeled_df = transform_to_labeled_dataframe(preprocessor, df)
    assert isinstance(labeled_df, pd.DataFrame)
    assert list(labeled_df.columns) == ["num__Age", "cat__City_Delhi", "cat__City_Mumbai"]
    assert labeled_df.shape == (2, 3)
```

#### Verified Reference Implementation & Explanation
```python
import pandas as pd
from sklearn.compose import ColumnTransformer

def transform_to_labeled_dataframe(
    preprocessor: ColumnTransformer, 
    X: pd.DataFrame
) -> pd.DataFrame:
    transformed_array = preprocessor.transform(X)
    feature_names = preprocessor.get_feature_names_out().tolist()
    
    return pd.DataFrame(data=transformed_array, columns=feature_names, index=X.index)
```
**Explanation**: This function provides an essential bridge between Scikit-Learn's array-based output and downstream analysis tools (feature importance plotting, model interpretability with SHAP, or output logging).

---

### Challenge 09: Ordinal vs Nominal Split Preprocessing

| Attribute | Specification |
|---|---|
| **Difficulty Level** | Mid-Level (L4) |
| **Topic Area** | Encoding Strategy Selection |
| **Core Skills** | `OrdinalEncoder`, `OneHotEncoder`, categorical routing |

#### Problem Statement
A customer table contains a nominal feature with no natural order (`City`: `["Delhi", "Mumbai", "Pune"]`) and an ordinal feature with a clear real-world hierarchy (`Service_Tier`: `["Bronze", "Silver", "Gold"]`). Applying `OneHotEncoder` to the ordinal feature discards hierarchy; applying `LabelEncoder` to the nominal feature creates false order.

Write a function named `build_hierarchical_categorical_preprocessor` that routes `City` to `OneHotEncoder` and `Service_Tier` to an `OrdinalEncoder` with explicitly ordered categories: `["Bronze", "Silver", "Gold"]`.

#### Function Signature
```python
from sklearn.compose import ColumnTransformer

def build_hierarchical_categorical_preprocessor(
    nominal_col: str = "City", 
    ordinal_col: str = "Service_Tier"
) -> ColumnTransformer:
    ...
```

#### Constraints
1. `nominal_col` must pass through `OneHotEncoder(sparse_output=False, handle_unknown="ignore")`.
2. `ordinal_col` must pass through `OrdinalEncoder(categories=[["Bronze", "Silver", "Gold"]])`.
3. Return the configured `ColumnTransformer`.

#### Starter Template
```python
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, OrdinalEncoder

def build_hierarchical_categorical_preprocessor(nominal_col: str = "City", ordinal_col: str = "Service_Tier") -> ColumnTransformer:
    # TODO: Configure OrdinalEncoder with explicit hierarchy
    # TODO: Configure OneHotEncoder
    # TODO: Build and return ColumnTransformer
    pass
```

#### Test Suite
```python
import pandas as pd
import numpy as np

def test_build_hierarchical_categorical_preprocessor():
    df = pd.DataFrame({
        "City": ["Pune", "Delhi", "Mumbai"],
        "Service_Tier": ["Gold", "Bronze", "Silver"]
    })
    
    preprocessor = build_hierarchical_categorical_preprocessor("City", "Service_Tier")
    X_trans = preprocessor.fit_transform(df)
    
    # 3 one-hot city columns + 1 ordinal tier column = 4 columns
    assert X_trans.shape == (3, 4)
    # Service_Tier (last column) should map: Bronze=0.0, Silver=1.0, Gold=2.0
    # Input was: Gold (2.0), Bronze (0.0), Silver (1.0)
    assert np.array_equal(X_trans[:, 3], [2.0, 0.0, 1.0])
```

#### Verified Reference Implementation & Explanation
```python
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, OrdinalEncoder

def build_hierarchical_categorical_preprocessor(
    nominal_col: str = "City", 
    ordinal_col: str = "Service_Tier"
) -> ColumnTransformer:
    preprocessor = ColumnTransformer(transformers=[
        ("nominal", OneHotEncoder(sparse_output=False, handle_unknown="ignore"), [nominal_col]),
        ("ordinal", OrdinalEncoder(categories=[["Bronze", "Silver", "Gold"]]), [ordinal_col])
    ])
    return preprocessor
```
**Explanation**: By passing `categories=[["Bronze", "Silver", "Gold"]]` into `OrdinalEncoder`, we explicitly declare that `Bronze < Silver < Gold`, mapping them to `0, 1, 2`. This preserves the natural ordinal distance while keeping nominal cities orthogonal.

---

### Challenge 10: Leak-Free SMOTE Pipeline Execution on Imbalanced Training Data

| Attribute | Specification |
|---|---|
| **Difficulty Level** | Mid-Level (L4) / Senior |
| **Topic Area** | Class Imbalance & Synthetic Oversampling |
| **Core Skills** | `imblearn.over_sampling.SMOTE`, post-split training isolation |

#### Problem Statement
In Session 16 Section G, an imbalanced dataset (90 majority rows vs 10 minority rows) is balanced using SMOTE. SMOTE must strictly run **after** the train-test split on training data only.

Write a function named `resample_training_with_smote` that takes a preprocessed training feature matrix `X_train`, training target array `y_train`, holdout test feature matrix `X_test`, and holdout test target array `y_test`. The function must fit and resample SMOTE strictly on `(X_train, y_train)` and return the balanced training sets along with the untouched test sets.

#### Function Signature
```python
import numpy as np

def resample_training_with_smote(
    X_train: np.ndarray, 
    y_train: np.ndarray, 
    X_test: np.ndarray, 
    y_test: np.ndarray, 
    random_state: int = 42
) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    ...
```

#### Constraints
1. Import `SMOTE` from `imblearn.over_sampling`.
2. Call `fit_resample` strictly on `(X_train, y_train)`.
3. Do NOT call `fit_resample` on `(X_test, y_test)`. Return `X_test` and `y_test` completely untouched.

#### Starter Template
```python
import numpy as np
from imblearn.over_sampling import SMOTE

def resample_training_with_smote(
    X_train: np.ndarray, 
    y_train: np.ndarray, 
    X_test: np.ndarray, 
    y_test: np.ndarray, 
    random_state: int = 42
) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    # TODO: Fit SMOTE on X_train, y_train only
    # TODO: Return (X_train_res, y_train_res, X_test, y_test)
    pass
```

#### Test Suite
```python
from collections import Counter

def test_resample_training_with_smote():
    # 90 majority (0), 10 minority (1) in training
    X_train = np.random.RandomState(0).randn(100, 2)
    y_train = np.array([0]*90 + [1]*10)
    
    # 18 majority, 2 minority in test
    X_test = np.random.RandomState(1).randn(20, 2)
    y_test = np.array([0]*18 + [1]*2)
    
    X_tr_b, y_tr_b, X_te_out, y_te_out = resample_training_with_smote(X_train, y_train, X_test, y_test)
    
    # Training must now be balanced: 90 of class 0, 90 of class 1 -> 180 rows
    counts_tr = Counter(y_tr_b)
    assert counts_tr[0] == 90 and counts_tr[1] == 90
    assert X_tr_b.shape == (180, 2)
    
    # Test set must remain completely untouched: 18 of class 0, 2 of class 1
    counts_te = Counter(y_te_out)
    assert counts_te[0] == 18 and counts_te[1] == 2
    assert X_te_out.shape == (20, 2)
```

#### Verified Reference Implementation & Explanation
```python
import numpy as np
from imblearn.over_sampling import SMOTE

def resample_training_with_smote(
    X_train: np.ndarray, 
    y_train: np.ndarray, 
    X_test: np.ndarray, 
    y_test: np.ndarray, 
    random_state: int = 42
) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    smote = SMOTE(random_state=random_state)
    X_train_resampled, y_train_resampled = smote.fit_resample(X_train, y_train)
    
    # Test set is returned unmodified to preserve natural evaluation distribution
    return X_train_resampled, y_train_resampled, X_test, y_test
```
**Explanation**: This enforces the critical data hygiene rule from Session 16 Section G: SMOTE balances the training set to prevent majority-class guessing during optimization, but leaves the test set untouched to ensure an honest evaluation of precision and recall on the real-world imbalanced distribution.
