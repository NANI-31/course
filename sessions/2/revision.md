# Revision session

## [](https://students.masaischool.com/resources/168276?tab=notes#1-what-youll-learn-in-this-section)1. What You'll Learn in This Section

In this lesson, you'll learn to:

- Distinguish supervised learning from unsupervised learning, and regression from classification.
- Prepare a raw dataset for modeling by handling missing values, duplicates, and categorical columns.
- Build, train, and evaluate a linear regression model using an end-to-end scikit-learn workflow.
- Interpret the R-squared score and identify other regression evaluation metrics.

## [](https://students.masaischool.com/resources/168276?tab=notes#2-detailed-explanation)2. Detailed Explanation

### [](https://students.masaischool.com/resources/168276?tab=notes#what-machine-learning-does-and-how-it-learns)What machine learning does and how it learns

**Machine learning** is a method where machines learn from past data and observations to make predictions about new data. A system trained on historical records identifies patterns in that data and applies them when new inputs arrive — similar to how a person who has lived in a city for years develops a sense of whether it will rain next week, based on years of past climate patterns, without consulting any formal model.

### [](https://students.masaischool.com/resources/168276?tab=notes#types-of-machine-learning-supervised-unsupervised-and-reinforcement)Types of machine learning: supervised, unsupervised, and reinforcement

- **Supervised learning** uses labeled data: there's a clear distinction between input features and a target (output) column. House price prediction is a classic example — features such as area and location predict the target, price. Car price prediction is a similar example, using brand, city-or-rural usage, seating capacity, mileage, and transmission type (automatic or manual) to predict price.
- **Unsupervised learning** uses unlabeled data — there's no predefined target column, so the system groups records by their features alone. For example, grouping flowers or roses by color and other characteristics without any predefined category: visually similar pink roses form one group, and white roses form a separate group, with nothing telling the system which grouping is "correct."
- **Reinforcement learning** is a third category, not covered in detail in this session — it's planned for a future session.

### [](https://students.masaischool.com/resources/168276?tab=notes#regression-versus-classification)Regression versus classification

| Type               | Target is...        | Examples                                                                                                |
| ------------------ | ------------------- | ------------------------------------------------------------------------------------------------------- |
| **Regression**     | A continuous number | House price, car price, phone price, insurance charges                                                  |
| **Classification** | A category          | Student in class A or B, email spam or ham, yes/no decisions like whether someone will attend a meeting |

**Logistic regression** is the standard algorithm used for classification problems, despite the word "regression" in its name.

### [](https://students.masaischool.com/resources/168276?tab=notes#case-study-setup-predicting-insurance-charges)Case study setup: predicting insurance charges

The hands-on project for this session uses an insurance dataset (`Insurance.csv`) to predict how much a person will be charged for insurance, based on personal and health attributes. The dataset contains these columns for each person: age, sex (gender), BMI (body mass index), number of children, smoker status, claim amount, number of past hospital visits, annual salary, region, and charges.

The **charges** column is the target. Because it holds a continuous numeric value, this is a **regression problem** — and because the data has explicit input columns plus a target column, it also qualifies as **supervised learning**.

Insurance companies weigh factors such as age and health history when setting a premium. An older person, or someone with health issues and more frequent hospital visits, is more likely to need care, so they tend to be charged more than a younger, healthier person. This illustrates how multiple features combine to determine one target value.

### [](https://students.masaischool.com/resources/168276?tab=notes#the-end-to-end-workflow-at-a-glance)The end-to-end workflow, at a glance

1. Load the data and confirm the problem statement (regression or classification, supervised or unsupervised).
2. Perform exploratory data analysis (EDA) and pre-processing: check for missing values and duplicates.
3. Encode categorical (object-type) columns into numeric form.
4. Split the data into features (`X`) and target (`y`), then into training and testing sets.
5. Train a model on the training set.
6. Evaluate the model on the testing set.

```mermaid
flowchart TD
    A[Load data and confirm problem statement] --> B[EDA: check missing values and duplicates]
    B --> C[Encode categorical columns to numbers]
    C --> D[Split into training and testing sets]
    D --> E[Train the model on training data]
    E --> F[Evaluate the model on testing data]

```

The workflow starts by importing the core libraries, then loading the dataset into a DataFrame:

```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("Insurance.csv")
```

### [](https://students.masaischool.com/resources/168276?tab=notes#cleaning-the-data-missing-values-and-duplicates)Cleaning the data: missing values and duplicates

Checking the dataset's shape shows 1,338 total rows. Running `df.isnull().sum()` reveals 52 missing values across the dataset — under 4% of the total rows, a threshold used as the cutoff for this decision. Because the proportion of missing data is small, the rows with missing values are dropped rather than imputed:

```python
df.dropna(inplace=True)
```

The `inplace=True` argument makes the change permanent on the DataFrame. Whether to drop or impute missing values in general depends on the business requirement and the specific problem statement — there's no single fixed rule.

Next, the dataset is checked for duplicate rows with `df.duplicated().sum()`. The result is zero, so no duplicate rows need to be removed here.

### [](https://students.masaischool.com/resources/168276?tab=notes#encoding-categorical-columns)Encoding categorical columns

Calling `df.info()` shows that `sex`, `smoker`, and `region` are object (text/categorical) columns. Machine learning models require numeric input, so these must be converted to numbers before training.

Three encoding approaches exist: **label encoding**, **ordinal encoding**, and **one-hot encoding**. This session uses label encoding.

**Label encoding** assigns a numeric value to each category based on alphabetical order. For the `sex` column, "F" comes before "M" alphabetically, so female is encoded as 0 and male as 1:

```python
from sklearn.preprocessing import LabelEncoder

le = LabelEncoder()
for column in df.columns:
    if df[column].dtype == "object":
        df[column] = le.fit_transform(df[column])
```

`fit` learns the category-to-number mapping from the column's unique values, and `transform` applies that mapping to convert the column into numbers; `fit_transform` performs both steps in one call. After this step, `df.head()` confirms that `sex`, `smoker`, and `region` now hold integer values instead of text.

### [](https://students.masaischool.com/resources/168276?tab=notes#splitting-features-from-the-target-and-splitting-train-from-test)Splitting features from the target, and splitting train from test

The target column, `charges`, is separated from the rest of the dataset. All other columns become the feature set:

```python
X = df.drop(columns="charges")
y = df["charges"]
```

Splitting data into training and testing sets can be pictured with a classroom exam analogy: imagine a teacher with 10 questions total for a class. Eight questions are given to students in advance, along with their answers, for preparation — this mirrors the **training set** (`X_train`, `y_train`), where the model sees both the inputs and the correct outputs. The remaining two questions are given only as questions during the actual exam, without answers — this mirrors the **testing set** (`X_test`), where the model only receives inputs. The teacher then compares the students' submitted answers against the original answer key to grade them; this mirrors comparing the model's predictions (`y_pred`) against the true values (`y_test`).

```python
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X, y, train_size=0.8, random_state=287
)
```

`train_size=0.8` allocates 80% of the data for training and the remaining 20% for testing. The `random_state` parameter is set to a fixed integer so the split is reproducible — the exact number doesn't matter as long as it stays constant across runs. Picture three parallel classroom sections, 8A, 8B, and 8C, all using the same question paper: a different `random_state` value shuffles which specific questions land in the training versus testing portion for each section.

### [](https://students.masaischool.com/resources/168276?tab=notes#training-predicting-and-evaluating-the-model)Training, predicting, and evaluating the model

A `LinearRegression` model is instantiated and trained only on the training data, matching the analogy of the teacher relying only on the eight practice questions and their answers:

```python
model = LinearRegression()
model.fit(X_train, y_train)
```

The trained model then predicts outcomes for the unseen testing inputs (`X_test`) — equivalent to a student answering exam questions without having seen the answer key:

```python
y_pred = model.predict(X_test)
```

The predicted values (`y_pred`) are compared against the actual values (`y_test`) using the **R-squared (R²) score**:

```python
from sklearn.metrics import r2_score

score = r2_score(y_test, y_pred)
print(score)
```

The resulting R² score is 0.99, meaning the model explains about 99% of the variance in insurance charges — a strong result. R² ranges from 0 to 1 (equivalently, 0% to 100%): a score near 0 indicates a weak model that performs poorly, and a score near 1 indicates a model that fits the data very well.

A best-fit line plot using seaborn's regression plot visually confirms the model's performance by comparing actual and predicted values:

```python
sns.regplot(x=y_test, y=y_pred)
plt.show()
```

The plotted points cluster closely along the line, confirming the model performs well — and that line follows the familiar linear equation form, y = mx + c.

R² is one regression evaluation metric among several. Two additional error metrics measure how far off a model's predictions are from the actual values: **Mean Absolute Error (MAE)** and **Mean Squared Error (MSE)**, both importable from `sklearn.metrics`. As a shortcut, all of `sklearn.metrics` can be imported at once with a wildcard import instead of importing each metric individually:

```python
from sklearn.metrics import *
```

Model **coefficients** and the **intercept** are the underlying mathematics behind linear regression — this session doesn't go into that math, leaving it for a future revision session.

### [](https://students.masaischool.com/resources/168276?tab=notes#related-topics-for-future-revision-sessions)Related topics for future revision sessions

A few concepts build directly on this end-to-end regression workflow: **regularization**, **multi-linearity** (also called multicollinearity), **overfitting**, and **underfitting**. A deeper look at **logistic regression** for classification problems is also planned. Deploying a trained model — an MLOps concern — was also raised as a topic to explore in a future session.

## [](https://students.masaischool.com/resources/168276?tab=notes#3-key-takeaways)3. Key Takeaways

- Supervised learning needs a labeled target column; unsupervised learning groups data by features alone, with no target column. Reinforcement learning is a third category, planned for a future session.
- Regression predicts a continuous number (like insurance charges); classification predicts a category (like spam or not spam). Linear regression handles regression; logistic regression handles classification.
- A typical modeling workflow is: load data, clean it (missing values and duplicates), encode categorical columns to numbers, split into training and testing sets, train the model, and evaluate it.
- `train_test_split` with `train_size=0.8` and a fixed `random_state` creates a reproducible 80/20 training-testing split; the model only trains on `X_train`/`y_train` and is judged on its predictions for `X_test` against `y_test`.
- R² measures how well a regression model's predictions match the actual values, ranging from 0 (poor fit) to 1 (excellent fit); MAE and MSE are alternative error metrics.

**Mental model:** Think of the whole workflow as a teacher preparing students for an exam. You study from labeled practice questions (training), then convert everything into a form the model can compute with (encoding). You split off a fair unseen test (train-test split), and then grade the results against the answer key (R²) to see how well the "student" learned the pattern.
