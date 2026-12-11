# ML Workflow & Problem Framing

## 1. What You'll Learn in This Section

In this lesson, you'll learn to:

- Explain what machine learning means and how it relates to pattern recognition in data.

- Identify the four building blocks — target variable, data, success metric, and business decision — that every ML problem needs before any modeling begins.

- Distinguish supervised learning (regression and classification) from unsupervised learning (clustering), and classify a scenario into the right category using a simple checklist.

- Apply the data-preparation workflow — train-test split, stratification, and random state — to prepare a dataset before training a model, and understand why cross-validation gives a more reliable performance estimate than a single split.

---

## 2. Detailed Explanation

### What machine learning actually means

**Machine learning** is the process of having a system, called a **model**, learn patterns from historical data and use those patterns to predict a future or unknown outcome. It is pattern matching grounded in data and mathematics — not guesswork or astrology.

A useful way to picture this: imagine a paint retailer, Asian Paints, that keeps a year's worth of sales data broken down by month. Looking at that data reveals patterns — sales are higher in certain months, such as around festival season, and lower in others. Noticing "in January, average sales tend to look like this" is already a simple example of pattern recognition in data. A machine learning model does the same thing, just at a larger and more mathematical scale.

A quick numeric check makes the idea concrete. Given the sequence 2, 4, 6, the next value is 8, because the pattern is "add 2 each time" to a sequence of even numbers. Given 1, 3, 5, 7, the next value is 9, following the same "add 2" pattern applied to odd numbers. Recognizing the underlying rule and extending it to a new value is conceptually what a trained model does with historical data — except the model is trained on data that already contains a pattern, and it learns to recognize that pattern well enough to apply it to new, unseen records.

---

### The four building blocks of every ML problem

Every machine learning problem is built from four connected ideas, and working through them in order is the first stage of framing a problem correctly, before any modeling work begins.

| Building block         | What it means                                                                                                                                                                                                                                                                   | Example                                                                                                                                                   |
| :--------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | :-------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Target variable**    | The exact column or quantity the model is trying to predict. Every problem needs one clearly identified target before anything else is built.                                                                                                                                   | Fraud detection: whether a transaction is fraudulent or not.<br>House price prediction: the price of the house.                                           |
| **Data**               | \|The historical record used to train the model — properly structured records from which patterns can be mathematically extracted. Having enough good-quality, structured data is non-negotiable: a model cannot learn a pattern that isn't represented in the data it's given. | Historical transaction records showing which transactions were later confirmed fraudulent.<br>Historical passenger records with known survival outcomes.  |
| **Success metric**     | A measure of how well the trained model actually predicts the target variable.                                                                                                                                                                                                  | A fraud model that correctly identifies 80 out of 100 actual fraud transactions has a success metric of 80% on that measure.                              |
| **Business decision**  | The real-world action taken as a result of the model's prediction — what the whole exercise ultimately revolves around.                                                                                                                                                         | Deciding how much discount to offer, or which reviews/feedback signals to act on.                                                                         |

Other examples that show how the target variable changes with the problem: for the Titanic dataset (passenger age, income, seating class, height, weight, and other details), the target variable is whether the passenger survived. For salary prediction, features include a person's experience, whether their educational background is in a STEM field, and their home country, while the target variable is salary.

A vague business ask like "make our sales better with ML" is not yet a solvable ML problem. It has to be broken down into a concrete target variable (for example, sales volume), a way to measure success, and a decision the business will actually make from the prediction.

---

### Supervised vs. unsupervised learning

Machine learning splits into three categories, though this lesson focuses on two: **supervised learning** and **unsupervised learning**. Reinforcement learning is the third category, set aside for later in the course.

**Supervised learning** is used when the data has a **label column** — the target variable is already known and present in the historical data (for example, whether a past transaction was fraud, or whether a past passenger survived). Supervised learning splits further into two problem types, based on what kind of value the target variable is:

- **Regression:** the target variable is a numerical, continuous value, ranging in theory across an infinite range of numbers. Salary prediction and house price prediction are regression problems, because the predicted value is a continuous number.
- **Classification:** the target variable is a categorical value with a finite, countable number of possible classes. Predicting whether a transaction is fraud or not, whether a Titanic passenger survived or not, or whether a tumor is malignant or benign are all classification problems, because the outcome falls into a limited set of categories.

An image-labeling analogy makes the difference between supervised and unsupervised learning concrete. If a model is shown images explicitly labeled "this is a cat," "this is a dog," "this is a lion," it learns to associate the visual patterns with the given labels — that labeling is what makes the learning "supervised."

**Unsupervised learning** is used when there is **no label column** — the data has no known target variable to learn from. The only technique covered here is **clustering**: grouping data points based on patterns the model detects on its own, without being told in advance what the groups represent. Using the same image analogy: given unlabeled images of cats, dogs, and lions, a model can group similar images together (cats and lions might end up in a visually similar group), but it does not know or assign a name to what each group represents — it only observes that images within a group share patterns. The number of resulting clusters isn't fixed; it could be two, three, four, or more, depending on the patterns found.

**Watch out for:** a common question is why supervised learning is needed at all if clustering can already find categories on its own. With clustering, you can split fraud and non-fraud transactions into two groups, but you don't actually know which group means "fraud" and which means "non-fraud" — or even whether the split reflects fraud at all. The split might instead reflect something unrelated, such as transactions grouped by which city they came from, rather than by fraud status. Clustering only tells you that groups with shared patterns exist; it doesn't tell you what those groups mean. Because supervised learning is trained on labeled data, it lets the model learn the actual, verified category rather than an unverified grouping.

---

### The problem-framing checklist

Turning a vague stakeholder request into a well-framed ML problem calls for a repeatable, four-question checklist — something to use every time a stakeholder hands over a vague ask, much like checking a recipe before cooking. Framing the problem this way, before touching any data or code, is what turns a vague ask into something the rest of the workflow can act on:

1. **What decision will this prediction drive?** Who acts, and what do they do differently because of it?
2. **What is the target variable?** Name the exact column.
3. **Is the target a number, a category, or is there no label?** A number points to regression; a category points to classification; no label points to clustering.
4. **What does a wrong prediction cost?** Name both the cost of a false positive and the cost of a false negative — a wrong prediction can be more costly in one direction than the other, and that asymmetry matters for how the model and its threshold are designed.

Applying question 3 to a few scenarios shows how the checklist works in practice:

```mermaid
flowchart TD
    A["Is the target a number, a category, or no label?"] -->|Number| B["Regression"]
    A -->|Category| C["Classification"]
    A -->|No label| D["Clustering"]
    B --> E["Forecast next month's units sold"]
    C --> F["Predict 30-day hospital readmission"]
    C --> G["Determine whether an email is spam"]
    D --> H["Segment customers with no predefined labels"]
```

#### Checklist in Practice:

- Predicting whether a patient will be readmitted to the hospital within 30 days is classification, because the outcome is a category: readmitted or not.
- Forecasting the number of units sold next month for a retail business is regression, because the output is a continuous number.
- Determining whether an email is spam or not is classification, because the outcome is a category.
- Segmenting customers into groups, such as high-paying versus low-paying, without predefined labels, is clustering, because there's no label column.

---

### Train-test split, stratification, and random state

With the problem framed, the next stage of the workflow prepares the data itself. Before a model is trained, the available data is split into two parts: a **training set** used to teach the model the pattern, and a **test set** held back to check whether the model actually learned a useful, generalizable pattern rather than simply memorizing the training examples. Testing a model on the same data it was trained on is like reusing a study exam — it can't tell you whether the model truly learned the underlying pattern or just memorized the answers it already saw.

A commonly used split is roughly 70–80% of the data for training and 20–30% for testing — a research-backed convention, not just a casual suggestion. In code, this is controlled with a `test_size` parameter; for example, `test_size=0.2` reserves 20% of the data for the test set and uses the remaining 80% for training.

Two extra parameters make the split reliable:

- **Stratification.** In classification problems, especially with imbalanced classes (say, 90% normal transactions and only 10% fraud), a plain random split can leave the test set with very few or even zero examples of the minority class, making any resulting evaluation metric unreliable. **Stratification** fixes this by preserving the same class ratio in both the training set and the test set. If the full dataset is 90% one class and 10% another, a stratified split keeps that same 90/10 ratio in both sets rather than letting the random split concentrate one class into just one of them. In code, this is controlled with the `stratify=y` parameter, where `y` is the target variable column.
- **Random state.** The `random_state` parameter freezes the randomness used when splitting data, so the same split is produced every time the code runs. Any integer works (for example, 42) — the specific number has no special meaning; it functions purely as a seed value, the same idea as a seed in NumPy. Without a fixed `random_state`, re-running the same split code produces a different random division of rows into training and test sets each time.

**Watch out for:** skipping `stratify=y` on an imbalanced or even a small balanced dataset can quietly produce a lopsided test set purely by chance, which then makes the success metric misleading.

---

# Cross-validation

A single train-test split is still just one random sample of how the data could have been divided, which introduces an element of chance into the evaluation. **Cross-validation** addresses this by splitting the data into multiple equal parts, called **folds**, and repeating the train/evaluate cycle multiple times — each time using a different fold as the test set and the remaining folds as training — then averaging the results across all runs.

The example used is 5-fold cross-validation: the data is divided into 5 folds. On the first run, fold 1 is used for testing and folds 2–5 for training; on the second run, fold 2 is used for testing and the rest for training; and so on through all 5 folds. Every row in the dataset is used for validation exactly once and for training exactly four times, so no row is wasted. The final result is the average of the evaluation scores from all the individual fold runs, which gives a more reliable estimate of model performance than depending on the luck of a single split. Commonly used fold counts are 3, 5, or 10, chosen based on how many repeated evaluations are desired.

```mermaid
flowchart LR
    F1["Fold 1: test / Folds 2-5: train"] --> AVG["Average the 5 scores"]
    F2["Fold 2: test / Folds 1,3-5: train"] --> AVG
    F3["Fold 3: test / Folds 1-2,4-5: train"] --> AVG
    F4["Fold 4: test / Folds 1-3,5: train"] --> AVG
    F5["Fold 5: test / Folds 1-4: train"] --> AVG

```

---

### Hands-on: splitting data with scikit-learn

The workflow can be applied directly in Google Colab using a shared "customers" CSV dataset. Its columns are: customer ID, age, monthly spend, support tickets, tenure, and churned (the label/target column, showing whether the customer churned). Checking `df['churned'].value_counts()` shows a balanced dataset: 15 customers with `churned = 1` and 15 with `churned = 0`.

```python
import pandas as pd
from sklearn.model_selection import train_test_split

# Load and inspect dataset
df = pd.read_csv('customers.csv')
df.head()
df['churned'].value_counts()

# Separate features (X) and target (y)
# Drop customer_id as unique identifiers carry no predictive value
X = df.drop(['customer_id', 'churned'], axis=1)
y = df['churned']

# Perform stratified train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=1,
    stratify=y
)
```

`train_test_split` is imported from the `model_selection` module inside the scikit-learn (sklearn) library. `customer_id` is dropped before building the feature set, because it's just a unique identifier and carries no predictive information. `churned` is the target variable, separated into its own variable `y`; the remaining columns (age, monthly spend, support tickets, tenure) become the feature variables `X`.

```python
X = df.drop('churned', axis=1)
y = df['churned']

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=1, stratify=y
)

```

`train_test_split` returns four elements in a fixed order: training features, test features, training labels, test labels — unpacked here into `X_train`, `X_test`, `y_train`, and `y_test`. With the full dataset at 30 rows and 4 feature columns, an 80/20 split produces `X_train` with 24 rows × 4 columns and `X_test` with 6 rows × 4 columns; `y_train` and `y_test`, being single columns, come back as one-dimensional pandas Series. `X_train.index` (and similarly `X_test.index`) shows which original row indices ended up in each set.

Two live experiments made the parameters concrete:

- Running `train_test_split` repeatedly without setting `random_state` produced a different row assignment into train/test each time; fixing `random_state` to a specific number made the split identical on every re-run.
- Running the split repeatedly without `stratify=y` on the balanced 15/15 churn dataset sometimes produced an uneven class split in `y_test`, depending on the random draw. Adding `stratify=y` consistently preserved the original 1:1 class ratio in both `y_train` and `y_test` across repeated runs.

It's worth being clear about what this step does and doesn't do: after the split, no model has been trained and no predictions have been made yet. Splitting the data is strictly a data-preparation step that comes before model training and prediction.

---

## 3. Key Takeaways

- Machine learning is pattern matching grounded in data and mathematics: a model learns patterns from historical data and applies them to predict unknown outcomes.

- Every ML problem needs four building blocks worked out before modeling starts: the target variable, the data, the success metric, and the business decision.

- Supervised learning needs a label column and splits into regression (numeric target) and classification (categorical target). Unsupervised learning has no label and uses clustering, which finds groups but can't name what they mean.

- The four-question framing checklist — decision, target variable, number/category/no label, and cost of a wrong prediction — turns a vague business ask into a solvable ML problem.

- Before training, data is split into training and test sets using `test_size`, kept reproducible with `random_state`, and kept balanced across classes with `stratify=y`. Cross-validation repeats this split multiple times and averages the results for a more reliable performance estimate.

**Mental model:** think of the ML workflow as two halves of a bridge from a vague business ask to a trainable model — problem framing (deciding what to predict and why it matters) on one side, and data preparation (splitting and validating the data fairly) on the other.
