### 1. Question

A retail analytics team at Asian Paints reviews twelve months of historical paint sales and observes recurring spikes during festival months and dips in off-season months. They want to build a system that captures this pattern mathematically to forecast upcoming monthly sales instead of manually writing static rules.

Which statement best defines machine learning in this context?

- [ ] **A.** Machine learning relies on a developer manually hardcoding an explicit `if-else` threshold for every month of the year.
- [ ] **B.** Machine learning is pattern matching grounded in data and mathematics where a model learns recurring patterns from historical records to predict unknown outcomes.
- [ ] **C.** Machine learning guesses future outcomes independently of historical records, similar to astrology or random chance.
- [ ] **D.** Machine learning replaces structured historical datasets with naked-eye visual inspection of raw spreadsheets.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Explicitly programming static rules for every case is traditional rule-based programming, whereas ML learns mathematical patterns directly from historical data.
- **Option B (Correct):** As defined in the session notes and video summary, machine learning trains a model on historical data so it recognizes underlying mathematical patterns and applies them to predict future or unknown outcomes.
- **Option C (Incorrect):** The notes explicitly contrast ML with guesswork or astrology, emphasizing that ML is grounded in structured historical data.
- **Option D (Incorrect):** The materials note that ML cannot rely on naked-eye pattern recognition; patterns must be captured mathematically from sufficient structured data.

</details>

---

### 2. Question

A product manager sends a message to the data science team: *"We want to use machine learning to improve our customer retention."* Before writing any Python code, the team pauses to translate this request using the four foundational building blocks of an ML problem.

Which four building blocks must be defined before modeling begins?

- [ ] **A.** Target variable, data, success metric, and business decision
- [ ] **B.** Neural network depth, learning rate, batch size, and GPU count
- [ ] **C.** SQL join keys, pivot table layout, chart palette, and slide deck title
- [ ] **D.** `random_state`, `max_iter`, `average="weighted"`, and `test_size`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Every ML problem requires four connected building blocks worked out before modeling starts: target variable, historical structured data, success metric, and the business decision the prediction will drive.
- **Option B (Incorrect):** Model hyperparameters and hardware choices come much later and are not part of the four problem-framing building blocks.
- **Option C (Incorrect):** SQL joins, pivot tables, and visualization belong to Module 1 (Foundations of Data), not the four ML problem-framing building blocks.
- **Option D (Incorrect):** Those are specific Scikit-Learn function parameters used later during splitting, training, or metric computation rather than the four problem-framing building blocks.

</details>

---

### 3. Question

An analyst is examining two customer tables to determine whether each project requires supervised or unsupervised learning:

```python
# Dataset 1
X_1 = df_1[["age", "income", "tenure_months"]]
y_1 = df_1["churned"]

# Dataset 2
X_2 = df_2[["age", "income", "tenure_months"]]
# No outcome column is available
```

Which statements accurately distinguish supervised learning from unsupervised learning in this setup? Select every correct statement.

- [ ] **A.** Dataset 1 uses supervised learning because every historical row has a known label (`churned`) acting as the answer key.
- [ ] **B.** Dataset 2 uses unsupervised learning because there is no target label column `y`, so the model looks for structure in `X_2` on its own.
- [ ] **C.** Dataset 2 is still supervised learning as long as `df_2` contains a `customer_id` column to identify each row.
- [ ] **D.** Supervised learning predicts an outcome based on labeled examples, whereas unsupervised clustering finds groupings without knowing in advance what each group represents.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Supervised learning trains a model on data that already contains the correct outcome label (`y_1 = df_1["churned"]`).
- **Option B (Correct):** When there is no label column (`y`), the problem is unsupervised, and the model discovers patterns or groupings directly from features `X_2`.
- **Option C (Incorrect):** Treating a table as supervised merely because it has a `customer_id` or another non-target column is explicitly flagged as a common trap; the label must be the specific outcome you want to forecast.
- **Option D (Correct):** Supervised learning maps features to verified historical labels, while unsupervised clustering discovers shared-pattern groups without predefined labels or verified group names.

</details>

---

### 4. Question

A bank wants to group past credit card transactions into two buckets—fraudulent and legitimate—but the historical table currently has no `is_fraud` label column. A junior engineer suggests running unsupervised clustering with 2 clusters and simply labeling the smaller cluster as "fraud."

Why is unsupervised clustering insufficient here compared to supervised learning?

- [ ] **A.** Clustering algorithms can only create at least 5 clusters and cannot output 2 groups.
- [ ] **B.** Clustering cannot tell whether the two discovered groups actually represent fraud versus non-fraud rather than an unrelated pattern such as transaction city.
- [ ] **C.** Unsupervised learning refuses to run on numeric columns such as transaction amount.
- [ ] **D.** Clustering automatically deletes outlier transactions before grouping can occur.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** The number of clusters in unsupervised learning is not fixed at 5 or more; it can be two, three, four, or more.
- **Option B (Correct):** As warned in the Notes, clustering only reveals that groups with shared patterns exist—it does not assign verified meaning to them, so the split might reflect an unrelated factor like which city transactions came from rather than fraud status.
- **Option C (Incorrect):** Clustering routinely operates on numeric feature columns; the limitation is lack of ground-truth labels, not inability to process numbers.
- **Option D (Incorrect):** Clustering does not automatically delete outliers; the core issue is unverified cluster semantics without labeled ground truth.

</details>

---

### 5. Question

A real estate startup collects identical property features (`sqft`, `bedrooms`, `neighborhood`, `year_built`) to answer two distinct business questions:
1. "How much will this house sell for?" (`sale_price`)
2. "Will this house sell within 30 days?" (`will_sell_in_30_days`: `"Yes"` / `"No"`)

How should these two supervised problems be framed?

- [ ] **A.** Both are regression problems because both use numeric property features as inputs.
- [ ] **B.** Question 1 is classification and Question 2 is regression because `"Yes"` / `"No"` has fewer possible values.
- [ ] **C.** Question 1 is regression because `sale_price` is a continuous numeric value, and Question 2 is classification because `will_sell_in_30_days` has a finite set of discrete categories.
- [ ] **D.** Question 1 is unsupervised clustering and Question 2 is supervised classification.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Regression vs. classification is determined by the target variable `y`, not by whether the input features `X` are numeric.
- **Option B (Incorrect):** This reverses the definitions: fewer finite categories means classification, while a continuous numeric scale means regression.
- **Option C (Correct):** `sale_price` lies on a continuous numeric scale (regression), whereas `will_sell_in_30_days` is a fixed binary category `"Yes"` / `"No"` (classification).
- **Option D (Incorrect):** Both problems have known historical outcome labels, making both supervised learning.

</details>

---

### 6. Question

An e-commerce team has a column `star_rating` containing integers `1, 2, 3, 4, 5` and another column `risk_tier` encoded as `1, 2, 3` (representing Low, Medium, High). A teammate argues that both must be regression targets simply because every value in the column is stored as a number.

What common problem-framing trap is the teammate falling into?

- [ ] **A.** Confusing `random_state` with `stratify` during `train_test_split`.
- [ ] **B.** Assuming any numeric-looking column is automatically a regression target, even when the values represent discrete categories better framed as classification.
- [ ] **C.** Mistaking supervised learning for reinforcement learning when integers are positive.
- [ ] **D.** Treating `DummyRegressor` as a classification model instead of a clustering algorithm.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `random_state` and `stratify` are data-splitting parameters, unrelated to target type framing.
- **Option B (Correct):** The Pre-Read specifically highlights `star_rating` (1–5) and `risk_tier` (Low/Medium/High) as classic cases where numeric-looking values represent discrete categories rather than a continuous scale, making classification often more appropriate.
- **Option C (Incorrect):** Reinforcement learning is a separate paradigm outside this regression-vs-classification trap.
- **Option D (Incorrect):** `DummyRegressor` is a regression baseline, and the teammate's mistake concerns target framing, not baseline selection.

</details>

---

### 7. Question

Before building a predictive model, a lead data scientist walks a junior analyst through the four-question problem-framing checklist from the lecture.

Which items belong to the problem-framing checklist covered in the Notes and Video Summary? Select every correct statement.

- [ ] **A.** What decision will this prediction drive (who acts and what do they do differently)?
- [ ] **B.** What is the exact target variable column name?
- [ ] **C.** Is the target a number, a category, or is there no label?
- [ ] **D.** What does a wrong prediction cost in both false-positive and false-negative directions?

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** Question 1 of the checklist identifies the business decision, stakeholder, and concrete action driven by the prediction.
- **Option B (Correct):** Question 2 requires naming the exact column or quantity that serves as the target variable.
- **Option C (Correct):** Question 3 maps the target to regression (number), classification (category), or clustering (no label).
- **Option D (Correct):** Question 4 explicitly requires identifying both false-positive and false-negative costs because asymmetric error costs shape model and threshold design.

</details>

---

### 8. Question

A healthcare analytics group is building a model to predict 30-day hospital readmission (`Yes` / `No`) for discharged patients. During scoping, a clinician notes that missing a high-risk patient (false negative) can result in an avoidable emergency hospitalization, whereas flagging a low-risk patient (false positive) only triggers a low-cost follow-up phone call.

Why does identifying this asymmetry during problem framing matter?

- [ ] **A.** It converts the problem from classification into unsupervised clustering.
- [ ] **B.** It eliminates the need to split the dataset into training and test sets.
- [ ] **C.** It informs how the success metric and decision threshold should be designed rather than treating both errors equally.
- [ ] **D.** It requires dropping the target variable before running `train_test_split`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Error cost asymmetry does not change the target type; 30-day readmission remains supervised classification.
- **Option B (Incorrect):** A train-test split is still essential to evaluate generalization honestly.
- **Option C (Correct):** As emphasized in the checklist, wrong predictions often carry unequal costs in one direction versus the other, and that asymmetry directly guides success metric selection and decision threshold design.
- **Option D (Incorrect):** You never drop the target variable permanently from the workflow; you separate it into `y` for supervised training and evaluation.

</details>

---

### 9. Question

Consider the following four ML project proposals:
1. Predict next month's unit sales for a retail store.
2. Predict whether a passenger on the Titanic survived (`0` or `1`).
3. Group online shoppers by browsing behavior when no segment labels exist.
4. Predict whether an incoming email is spam or not spam.

Which classification of these four projects is accurate? Select every correct statement.

- [ ] **A.** Project 1 is supervised regression.
- [ ] **B.** Projects 2 and 4 are supervised classification.
- [ ] **C.** Project 3 is unsupervised clustering.
- [ ] **D.** Project 2 is regression because survival is encoded with integers `0` and `1`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Forecasting units sold predicts a continuous numeric quantity, which is regression.
- **Option B (Correct):** Both Titanic survival (`0`/`1` categories) and spam detection (`spam`/`not spam`) predict a finite set of discrete categories, which is classification.
- **Option C (Correct):** Grouping shoppers without predefined segment labels has no target variable, making it unsupervised clustering.
- **Option D (Incorrect):** Encoding binary classes as `0` and `1` does not turn a categorical survival outcome into a continuous regression target.

</details>

---

### 10. Question

A student trains a model on the entire dataset without holding any rows back, evaluates it on that same dataset, and reports 99% accuracy.

Which analogy from the course materials best explains the flaw in this workflow?

- [ ] **A.** Using a bathroom scale to measure someone's height.
- [ ] **B.** Grading a student using the exact same practice questions they studied, which proves memorization rather than genuine understanding.
- [ ] **C.** Timing a runner in five separate races instead of one windy race.
- [ ] **D.** Sorting unlabeled photos of cats, dogs, and lions into piles by visual similarity.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** The bathroom-scale analogy refers to metric mismatch (Section F), not training and testing on the same data.
- **Option B (Correct):** Both the Pre-Read and Notes compare evaluating a model on its training data to reusing a study exam—it cannot distinguish true pattern learning (generalization) from memorization.
- **Option C (Incorrect):** Timing a runner across five races is the analogy for cross-validation (Section E).
- **Option D (Incorrect):** Sorting unlabeled animal photos illustrates unsupervised clustering.

</details>

---

### 11. Question

A data scientist executes the following two-stage split in Scikit-Learn:

```python
from sklearn.model_selection import train_test_split

X_train_full, X_test, y_train_full, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

X_train, X_val, y_train, y_val = train_test_split(
    X_train_full, y_train_full, test_size=0.25, random_state=42
)
```

Which statements accurately describe the roles of `X_train`, `X_val`, and `X_test`? Select every correct statement.

- [ ] **A.** `X_train` (60% of the data) is used by the model to learn patterns.
- [ ] **B.** `X_val` (20% of the data) is used to compare candidate models and tune settings without touching the test set.
- [ ] **C.** `X_test` (20% of the data) should be checked repeatedly after every hyperparameter tweak to confirm progress.
- [ ] **D.** Peeking at `X_test` even once to select a model or setting quietly turns the test set into another validation set.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** `0.80 × 0.75 = 0.60` (60%) remains in `X_train` for fitting the model.
- **Option B (Correct):** `0.80 × 0.25 = 0.20` (20%) goes to `X_val` for model comparison and tuning decisions.
- **Option C (Incorrect):** The test set must be touched only once at the very end to report an honest final generalization estimate.
- **Option D (Correct):** The Pre-Read warns that checking the test set to make any modeling decision compromises its independence and effectively turns it into a validation set.

</details>

---

### 12. Question

A dataset has 1,000 transaction rows: 900 legitimate (`0`) and 100 fraudulent (`1`). An analyst runs `train_test_split(X, y, test_size=0.2, random_state=7)` without specifying `stratify`.

What risk does omitting `stratify=y` introduce on this dataset?

- [ ] **A.** `train_test_split` will raise a `ValueError` whenever class counts are unequal.
- [ ] **B.** The random split may produce a test set with an unrepresentative ratio of fraud cases—or even very few or zero minority examples—making evaluation metrics unreliable.
- [ ] **C.** Omitting `stratify=y` forces `train_test_split` to switch from 80/20 to 50/50 splitting.
- [ ] **D.** `y_test` will be returned as a 2D DataFrame instead of a 1D Series.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `train_test_split` defaults to `stratify=None` and runs without error on imbalanced data.
- **Option B (Correct):** Both Notes and Video Summary highlight that a plain random split on imbalanced data (such as 90/10 non-fraud/fraud) can concentrate or deplete the minority class in the test set by chance, distorting evaluation metrics.
- **Option C (Incorrect):** `test_size=0.2` still controls the 80/20 split size regardless of `stratify`.
- **Option D (Incorrect):** `stratify` does not alter the dimensionality or Pandas type of `y_test`.

</details>

---

### 13. Question

Two engineers run the same `train_test_split(X, y, test_size=0.2, stratify=y)` code on identical data, but Engineer 1 uses `random_state=42` while Engineer 2 uses `random_state=99999999`.

Which statement about `random_state` is true?

- [ ] **A.** `42` produces higher model accuracy than `99999999` because `42` is Scikit-Learn's optimal seed.
- [ ] **B.** Both integers simply freeze the random shuffling so each engineer's respective split is 100% reproducible across repeated runs.
- [ ] **C.** `random_state=99999999` is invalid because Scikit-Learn only accepts integers between `0` and `100`.
- [ ] **D.** Setting `random_state` guarantees that `X_train` and `X_test` will share overlapping rows.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** The Notes explicitly clarify that the specific integer has no special mathematical meaning—it is purely a seed value.
- **Option B (Correct):** Any integer freezes the random number generator (like a NumPy seed), ensuring identical row assignments whenever that code is re-run; the notebook directly demonstrates `random_state=99999999` producing identical `X_train.index` values across runs.
- **Option C (Incorrect):** Large integers such as `99999999` are explicitly used and valid in cell 21 of the notebook.
- **Option D (Incorrect):** `train_test_split` partitions rows into disjoint train and test sets; `random_state` makes that disjoint partition reproducible.

</details>

---

### 14. Question

Before training a `LogisticRegression` model on a customer churn validation set, an analyst fits `DummyClassifier(strategy="most_frequent")` on `(X_train, y_train)` and calls `.score(X_val, y_val)`.

Why is fitting a dummy baseline considered essential before trusting any real model?

- [ ] **A.** It cleans missing values and encodes categorical features automatically.
- [ ] **B.** It establishes the minimum accuracy floor achieved by simply guessing the most common class, proving whether a real model has actually learned anything useful.
- [ ] **C.** It performs 5-fold cross-validation internally and returns the mean F1 score.
- [ ] **D.** It identifies which columns are unique identifiers like `customer_id` so Pandas drops them.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Imputation and encoding (`SimpleImputer`, `OneHotEncoder`) belong to the next session (Data Preparation for ML), not `DummyClassifier`.
- **Option B (Correct):** Section D of the Pre-Read explains that a baseline sets the simplest-guess floor (most frequent class for classification, target mean for regression) that any real model must beat by a meaningful margin.
- **Option C (Incorrect):** `DummyClassifier.score()` evaluates a single accuracy score on the passed `(X_val, y_val)`, not 5-fold CV or F1.
- **Option D (Incorrect):** Dropping ID columns is a manual feature-selection step performed before splitting, not a function of `DummyClassifier`.

</details>

---

### 15. Question

Suppose a trained model fails to beat a `DummyClassifier(strategy="most_frequent")` or `DummyRegressor(strategy="mean")` baseline by a meaningful margin on the validation set.

According to the Pre-Read, what should the practitioner inspect next?

- [ ] **A.** Immediately report the model's score on the test set and deploy it to production.
- [ ] **B.** Re-examine the features, the problem framing, or the data itself before investing more effort into modeling.
- [ ] **C.** Increase `random_state` from `42` to `1000` until the baseline score drops.
- [ ] **D.** Remove `stratify=y` so the validation set contains fewer majority-class rows.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Deploying or reporting a model that fails to clear the baseline wastes effort and ignores a red flag.
- **Option B (Correct):** Section D explicitly states that failing to beat the baseline meaningfully signals that the features, the framing, or the data itself need a second look before further modeling.
- **Option C (Incorrect):** Changing `random_state` only changes the random split; shopping for a favorable seed does not fix underlying feature or framing issues.
- **Option D (Incorrect):** Dropping `stratify=y` distorts evaluation fairness rather than improving model learning.

</details>

---

### 16. Question

An analyst uses 5-fold cross-validation (`cv=5`) on `X_train_full` and `y_train_full`.

Which statements about 5-fold cross-validation are accurate? Select every correct statement.

- [ ] **A.** The data is split into 5 equal (or nearly equal) folds, and the train/evaluate cycle runs 5 times.
- [ ] **B.** In each fold run, 4 folds are used for training and 1 held-out fold is used for validation.
- [ ] **C.** Every row in the input data is used for validation exactly once and for training 4 times.
- [ ] **D.** The final performance estimate is calculated by taking the maximum single fold score and discarding the other 4 scores.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `cv=5` partitions the data into 5 folds and runs 5 iterations, rotating the held-out fold each time.
- **Option B (Correct):** Each iteration trains on `5 - 1 = 4` folds and evaluates on the 1 remaining fold.
- **Option C (Correct):** Because each fold takes exactly one turn as the held-out validation fold, every row is validated once and trained on `5 - 1 = 4` times.
- **Option D (Incorrect):** Cross-validation averages all 5 fold scores (`scores.mean()`) to obtain a stable performance estimate, rather than cherry-picking the maximum.

</details>

---

### 17. Question

A teammate builds two competing classification models and compares them using a single 80/20 `train_test_split`, finding Model A gets 82% and Model B gets 80%. You recommend using `cross_val_score(..., cv=5)` instead.

Why does `cross_val_score` provide a more reliable comparison than a single split?

- [ ] **A.** It automatically tunes every hyperparameter of `LogisticRegression` using gradient descent.
- [ ] **B.** It averages performance across multiple rotated slices of the data, smoothing out the luck of any single split.
- [ ] **C.** It trains the model on the test set so no rows are held out.
- [ ] **D.** It guarantees 100% accuracy on imbalanced datasets.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `cross_val_score` only evaluates an estimator across folds; it does not search or tune hyperparameters.
- **Option B (Correct):** As illustrated by the runner-in-five-races analogy, a single split can make a mediocre model look strong or a good model look weak by pure chance; averaging across folds reduces split variance.
- **Option C (Incorrect):** Cross-validation is run on `X_train_full, y_train_full`, keeping `X_test` untouched for final evaluation.
- **Option D (Incorrect):** Cross-validation improves reliability of estimation, not the upper bound of accuracy.

</details>

---

### 18. Question

An analyst evaluates a regression model predicting `sale_price` (in dollars) and computes both `mean_absolute_error(y_val_reg, y_pred_reg)` and `r2_score(y_val_reg, y_pred_reg)`.

Which descriptions correctly match these two regression metrics? Select every correct statement.

- [ ] **A.** `mean_absolute_error` reports the average size of prediction errors in the same units as the target variable (dollars).
- [ ] **B.** `r2_score` measures how much variance in the target variable the model explains.
- [ ] **C.** `DummyRegressor(strategy="mean").score(X_val_reg, y_val_reg)` computes accuracy by default.
- [ ] **D.** Using `accuracy_score` on a continuous `sale_price` prediction is inappropriate because regression requires error-based or variance-explained metrics.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Section F explicitly notes that MAE measures the average error magnitude in the target's original units.
- **Option B (Correct):** Section F defines `r2_score` (R²) as how much variance in the target the model explains.
- **Option C (Incorrect):** `DummyRegressor.score()` returns R² (the coefficient of determination), whereas `DummyClassifier.score()` returns accuracy.
- **Option D (Correct):** Metric selection must match the problem framing—regression problems require numeric error/fit metrics (MAE, R²), not exact-category accuracy.

</details>

---

### 19. Question

In a loan default prediction problem, only 3% of historical applications defaulted (`1`) and 97% were repaid (`0`). A developer trains a classifier, sees 97% validation accuracy, and declares the model production-ready without checking a baseline or other metrics.

Why is 97% accuracy misleading here, and what should the developer inspect instead? Select every correct statement.

- [ ] **A.** A `DummyClassifier(strategy="most_frequent")` baseline that always predicts `0` ("no default") already achieves 97% accuracy while catching zero defaults.
- [ ] **B.** High accuracy on an imbalanced dataset hides failure on the minority class (`1`).
- [ ] **C.** Checking a metric that balances precision and recall, such as `f1_score`, provides a much clearer view of minority-class performance.
- [ ] **D.** The developer should convert `defaulted` into a continuous regression target so `r2_score` equals `0.97`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Always predicting the majority class (`0`, 97% of rows) yields 97% accuracy with zero real predictive value for defaults.
- **Option B (Correct):** Section F warns that accuracy quietly hides poor performance on imbalanced datasets because the majority class dominates the score.
- **Option C (Correct):** Section F introduces `f1_score` specifically as a classification metric that balances precision and recall.
- **Option D (Incorrect):** Loan default (`Yes`/`No`) is a categorical classification problem, not a regression problem.

</details>

---

### 20. Question

In the `customers.csv` hands-on notebook, the DataFrame contains six columns: `customer_id`, `age`, `monthly_spend`, `support_tickets`, `tenure_months`, and `churned`.

Why is `customer_id` dropped when constructing the feature matrix `X`?

- [ ] **A.** Because `train_test_split` throws an exception if a DataFrame has more than 4 columns.
- [ ] **B.** Because `customer_id` is a unique row identifier that carries no generalizable predictive signal for customer churn.
- [ ] **C.** Because `customer_id` must be moved into `y` alongside `churned` as a second target column.
- [ ] **D.** Because Pandas `drop()` cannot remove `churned` unless `customer_id` is listed too.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `train_test_split` works with any number of feature columns.
- **Option B (Correct):** The Notes explicitly explain that `customer_id` is dropped before building `X` because unique identifiers carry no predictive value and only risk spurious memorization.
- **Option C (Incorrect):** Only `churned` is the target variable `y`.
- **Option D (Incorrect):** `df.drop('churned', axis=1)` works syntactically on a single column, as shown elsewhere in the Notes, though dropping `customer_id` as well is the proper modeling choice.

</details>

---

### 21. Question

Review the curriculum Mental Map in `Pre-Read.md` showing how "ML Workflow & Problem Framing" connects Module 1 to the rest of Module 2.

Which statements accurately reflect where this session sits in the broader course workflow? Select every correct statement.

- [ ] **A.** It marks the first session of Module 2 (Classical ML), shifting from Module 1 data analysis (Python, NumPy, Pandas, EDA, SQL/Sheets) to framing data as a learnable ML problem.
- [ ] **B.** Its immediate next session is Data Preparation for ML (`SimpleImputer`, `OneHotEncoder`, `StandardScaler`, `ColumnTransformer`).
- [ ] **C.** It teaches deep neural network backpropagation and transformer attention mechanisms before covering train/test splitting.
- [ ] **D.** Splitting data with `train_test_split` is strictly a data-preparation step—after running it, no model has been trained and no predictions have been made yet.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** The Mental Map explicitly positions this session as the start of Module 2 after Module 1's Foundations of Data.
- **Option B (Correct):** The Future Path box identifies the next session as Data Preparation for ML (`SimpleImputer`, `OneHotEncoder`, `StandardScaler`, `ColumnTransformer`).
- **Option C (Incorrect):** Neural networks and transformers are not part of this introductory framing session.
- **Option D (Correct):** The Notes explicitly emphasize that after `train_test_split`, no model has been trained and no predictions have been generated yet.

</details>

---

### 22. Question

A data science team has a sequence-recognition illustration from the Notes:
- Sequence 1: `2, 4, 6 -> ?`
- Sequence 2: `1, 3, 5, 7 -> ?`

What conceptual point about machine learning is this illustration designed to teach?

- [ ] **A.** Models must only be trained on integer sequences of length 3 or 4.
- [ ] **B.** A model learns the underlying rule/pattern from historical examples ("add 2" on even or odd numbers) and applies that pattern to predict an unseen next value.
- [ ] **C.** Unsupervised clustering always outputs even numbers while supervised classification outputs odd numbers.
- [ ] **D.** Random state `42` always converts odd sequences into even sequences.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Real ML datasets have many rows and features; the short sequences are purely an intuitive illustration.
- **Option B (Correct):** Section 2 of the Notes uses `2, 4, 6 -> 8` and `1, 3, 5, 7 -> 9` to make concrete how recognizing an underlying mathematical rule from past records lets a model predict a new value.
- **Option C (Incorrect):** Supervised vs. unsupervised learning has nothing to do with odd vs. even integers.
- **Option D (Incorrect):** `random_state` controls reproducible random splitting, not sequence parity.

</details>

---

### 23. Question

In `Notes.md`, the author compares three high-level branches of machine learning and specifies the scope of the current lesson.

Which statement accurately reflects how these branches are categorized in the lesson?

- [ ] **A.** Only supervised learning exists in classical ML; unsupervised and reinforcement learning are purely statistical tests.
- [ ] **B.** Machine learning splits into supervised learning, unsupervised learning, and reinforcement learning, with reinforcement learning set aside for later in the course.
- [ ] **C.** Unsupervised learning includes regression and classification, while supervised learning consists only of clustering.
- [ ] **D.** Reinforcement learning is used whenever `stratify=y` is passed to `train_test_split`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** All three are branches of machine learning.
- **Option B (Correct):** The Notes explicitly state that ML splits into three categories—supervised learning, unsupervised learning, and reinforcement learning—with reinforcement learning set aside for later in the course.
- **Option C (Incorrect):** Regression and classification are the two flavors of supervised learning, while clustering is unsupervised.
- **Option D (Incorrect):** `stratify=y` is for supervised classification data splitting, unrelated to reinforcement learning.

</details>

---

### 24. Question

A project lead receives four stakeholder requests and maps each to a concrete target variable, success metric, and business decision. For one request—an employee salary prediction model—historical records include years of experience, STEM education status, and home country.

Which component is the target variable, and what type of ML problem is this?

- [ ] **A.** Target variable: `home_country`; Problem type: clustering.
- [ ] **B.** Target variable: `salary`; Problem type: supervised regression.
- [ ] **C.** Target variable: `STEM_education`; Problem type: supervised regression.
- [ ] **D.** Target variable: `experience`; Problem type: unsupervised classification.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Home country is an input feature used to predict salary, not the target variable.
- **Option B (Correct):** In the salary prediction example from the Notes, experience, STEM background, and home country are features, while `salary` (a continuous numerical amount) is the target variable—making it supervised regression.
- **Option C (Incorrect):** STEM education status is a feature, and even as a binary variable it would not be regression.
- **Option D (Incorrect):** Experience is a feature, and "unsupervised classification" is a contradiction in terms.

</details>

---

### 25. Question

During a code review, a colleague says: *"We already ran `train_test_split(..., test_size=0.2)` once, so we don't ever need a validation set or cross-validation—we can just tune all our model settings by checking `X_test`."*

Which statements explain why the colleague's plan is flawed? Select every correct statement.

- [ ] **A.** Repeatedly tuning decisions against `X_test` causes test-set leakage into model choices, invalidating the final unbiased performance estimate.
- [ ] **B.** Holding out a dedicated validation set (`X_val`) or running `cross_val_score` on `X_train_full` keeps `X_test` untouched until the very end.
- [ ] **C.** A single `train_test_split` exposes model comparison to the luck of one random partition, whereas cross-validation averages across multiple folds.
- [ ] **D.** Running `cross_val_score` requires `X_test` to be larger than `X_train` so folds have enough rows.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Section C explicitly warns that peeking at the test set to make tuning or selection decisions turns it into a validation set and ruins the final honest score.
- **Option B (Correct):** Using either a separate `X_val` split or `cross_val_score` on `X_train_full` preserves `X_test` for a single final evaluation.
- **Option C (Correct):** Section E emphasizes that a single split can make a model look artificially good or bad by chance, which `cross_val_score` averages out.
- **Option D (Incorrect):** `X_test` is not passed to `cross_val_score`, and `X_train` is always larger (typically 60–80%) than `X_test` (20–30%).

</details>

---
### 26. Question

An analyst is working with the Titanic passenger dataset containing age, income, seating class, height, weight, and whether each passenger survived.

In this problem, which statement correctly identifies the role of the columns?

- [ ] **A.** `survived` is the target variable `y`, and the remaining passenger attributes form the features `X`.
- [ ] **B.** `age` must be the target variable `y` because it is numeric, while `survived` is dropped.
- [ ] **C.** All columns together form `X`, and there is no `y` because survival happened in the past.
- [ ] **D.** `seating_class` is the target variable unless `random_state` is set to `42`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** As stated in the Notes, in the Titanic problem, passenger attributes (age, income, seating class, height, weight, etc.) are features `X`, and whether the passenger survived (`survived`) is the target variable `y`.
- **Option B (Incorrect):** Having a numeric column does not force it to be the target; the target is defined by the outcome we want to predict (`survived`).
- **Option C (Incorrect):** Historical outcomes are precisely what make supervised labels possible—historical known survival outcomes serve as `y`.
- **Option D (Incorrect):** `random_state` affects splitting reproducibility, not which column is the target.

</details>

---

### 27. Question

A data science team compares two ways of thinking about the ML workflow before writing modeling code:
- Side 1: Problem framing (deciding what to predict and why it matters)
- Side 2: Data preparation (splitting and validating the data fairly)

Which practices belong to Side 2 rather than Side 1? Select every correct statement.

- [ ] **A.** Reserving a held-out test set via `train_test_split`
- [ ] **B.** Setting `stratify=y` to preserve class proportions
- [ ] **C.** Freezing split reproducibility with `random_state`
- [ ] **D.** Identifying who acts on the model's prediction in the business

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Holding out a test set with `train_test_split` is part of data preparation/fair validation before modeling.
- **Option B (Correct):** Stratification during splitting belongs to data preparation/splitting.
- **Option C (Correct):** Setting `random_state` for reproducible splits belongs to data preparation.
- **Option D (Incorrect):** Identifying the decision maker and business action belongs to Side 1 (problem framing).

</details>

---

### 28. Question

A practitioner reads the following snippet from `Pre-Read.md` Section F:

```python
from sklearn.metrics import mean_absolute_error, r2_score, accuracy_score, f1_score
```

Why does the Pre-Read emphasize connecting metric choice back to problem framing?

- [ ] **A.** Because `accuracy_score` works identically for both continuous house prices and binary churn labels.
- [ ] **B.** Because the "best" model can change depending on which metric judges it, and the metric must match both the target type (regression vs. classification) and the business goal.
- [ ] **C.** Because `r2_score` and `f1_score` always return the exact same float value on every dataset.
- [ ] **D.** Because Scikit-Learn forbids computing more than one metric per model.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `accuracy_score` is for discrete classification labels, not continuous house prices.
- **Option B (Correct):** Section F explains that metric selection must align with both problem type (regression vs. classification) and business goal, because different metrics can rank models differently.
- **Option C (Incorrect):** `r2_score` measures variance explained in regression, whereas `f1_score` balances precision and recall in classification—they are completely different formulas.
- **Option D (Incorrect):** Computing multiple metrics (e.g., both MAE and R², or accuracy and F1) is standard practice and explicitly demonstrated in the Pre-Read snippet.

</details>

---

### 29. Question

An analyst uses the bathroom-scale analogy from Section F of the Pre-Read (*"Using a bathroom scale to check someone's height would give you a number—just not a meaningful one."*).

What mistake in the ML workflow does this analogy warn against?

- [ ] **A.** Splitting data 80/20 instead of 70/30.
- [ ] **B.** Picking an evaluation metric that does not measure what the business goal or problem type actually requires.
- [ ] **C.** Using `random_state=1` instead of `random_state=42`.
- [ ] **D.** Dropping a unique `customer_id` column before splitting.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Both 70–80% train and 20–30% test are standard conventions and unrelated to the bathroom-scale analogy.
- **Option B (Correct):** Just as a bathroom scale returns a number that does not measure height, choosing a mismatched metric (like raw accuracy on an imbalanced 95/5 dataset or accuracy on a regression problem) produces a misleading number.
- **Option C (Incorrect):** Any integer `random_state` is valid and unrelated to metric choice.
- **Option D (Incorrect):** Dropping `customer_id` is proper feature hygiene, not a metric mismatch.

</details>

---

### 30. Question

Consider a binary classification model predicting whether a credit card transaction is fraudulent (`1`) or legitimate (`0`), where 90% of records are legitimate and 10% are fraud.

Which statements about splitting and evaluating this dataset are true? Select every correct statement.

- [ ] **A.** Passing `stratify=y` to `train_test_split` preserves roughly the 90% legitimate / 10% fraud ratio in both `y_train` and `y_test`.
- [ ] **B.** Without `stratify=y`, a random draw could leave the test set with an unrepresentative proportion of fraud cases.
- [ ] **C.** A `DummyClassifier(strategy="most_frequent")` fit on this training set will predict `0` for every row and achieve roughly 90% accuracy.
- [ ] **D.** `DummyRegressor(strategy="mean")` is the recommended baseline for this binary fraud label.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Both Notes and Video Summary specifically use the 90% non-fraud / 10% fraud example to show how `stratify=y` preserves class proportions in train and test sets.
- **Option B (Correct):** Without stratification, random sampling can skew or starve the minority fraud class in the test split.
- **Option C (Correct):** Since `0` (non-fraud) is the 90% majority class, `strategy="most_frequent"` predicts `0` everywhere and scores ~90% accuracy.
- **Option D (Incorrect):** Fraud detection is a classification problem, so `DummyClassifier`—not `DummyRegressor`—is the appropriate baseline.

</details>

---

### 31. Question

Which distinction accurately separates `DummyClassifier(strategy="most_frequent")` from `DummyRegressor(strategy="mean")`?

- [ ] **A.** `DummyClassifier` predicts the average numerical target from `y_train`, while `DummyRegressor` predicts the most common class label.
- [ ] **B.** `DummyClassifier(strategy="most_frequent")` predicts the most frequent class in `y_train` and scores accuracy via `.score()`, whereas `DummyRegressor(strategy="mean")` predicts the arithmetic mean of `y_train` and scores R² via `.score()`.
- [ ] **C.** `DummyClassifier` requires unlabeled data, while `DummyRegressor` requires `stratify=y`.
- [ ] **D.** Both models run 5-fold cross-validation automatically when `.fit()` is called.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** This swaps the two behaviors.
- **Option B (Correct):** As shown in Pre-Read Section D, `DummyClassifier(strategy="most_frequent")` always guesses the modal training class (scored with accuracy), while `DummyRegressor(strategy="mean")` always guesses the training target mean (scored with R²).
- **Option C (Incorrect):** Both are supervised baselines requiring `y_train`, and `stratify=y` is normally used for classification splits rather than continuous regression.
- **Option D (Incorrect):** `.fit()` simply computes the training mode or mean once; cross-validation requires `cross_val_score`.

</details>

---

### 32. Question

In `Pre-Read.md`, a dataset is split first with `test_size=0.2` and then the remaining training portion is split again with `test_size=0.25`.

Why is `test_size=0.25` passed on the second split instead of `test_size=0.2` when the goal is a 60% train / 20% validation / 20% test breakdown?

- [ ] **A.** Because `sklearn` throws an error if the same `test_size` float is used twice in one script.
- [ ] **B.** Because 25% of the remaining 80% (`0.25 × 0.80`) equals 20% of the original dataset, leaving 60% for training.
- [ ] **C.** Because `test_size=0.25` forces `train_test_split` to perform 4-fold cross-validation simultaneously.
- [ ] **D.** Because Scikit-Learn subtracts `0.05` automatically whenever `random_state=42` is supplied.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Scikit-Learn allows any valid fraction on consecutive splits without error.
- **Option B (Correct):** After holding out 20% for `X_test`, 80% remains in `X_train_full`; taking 25% of that 80% gives `0.25 × 0.80 = 0.20` (20% of the original dataset) for `X_val` and `0.75 × 0.80 = 0.60` (60%) for `X_train`.
- **Option C (Incorrect):** `train_test_split` creates one split, not cross-validation folds.
- **Option D (Incorrect):** `random_state` only controls shuffling reproducibility, not proportions.

</details>

---

### 33. Question

Which statements about the `customers.csv` hands-on workflow in `Notes.md` and `ML Workflow & Problem Framing.ipynb` are true? Select every correct statement.

- [ ] **A.** Checking `df["churned"].value_counts()` reveals a balanced dataset of 15 churned (`1`) and 15 non-churned (`0`) customers.
- [ ] **B.** Separating features and target assigns `y = df['churned']` as a 1D pandas Series.
- [ ] **C.** In `train_test_split`, the four returned objects always arrive in the order: `X_train, X_test, y_train, y_test`.
- [ ] **D.** Calling `train_test_split` immediately fits a logistic regression model and stores predictions in `y_test`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Cell 4 of the notebook and Notes confirm `churned` has 15 rows of `1` and 15 rows of `0`.
- **Option B (Correct):** Cell 13 confirms `type(train_test_split(X, y, test_size=0.2)[2])` is `pandas.core.series.Series`.
- **Option C (Correct):** The Notes explicitly highlight the fixed return order: training features, test features, training labels, test labels.
- **Option D (Incorrect):** `train_test_split` only partitions the data; no model is trained and no predictions are made.

</details>

---

### 34. Question

In `Notes.md`, the author states that machine learning cannot rely on "naked-eye pattern recognition" and requires "enough good-quality, structured data."

What does this requirement imply for framing a real-world ML problem?

- [ ] **A.** Even a brilliant model cannot learn a pattern that is missing or underrepresented in the historical records it is given.
- [ ] **B.** If a human can visually spot a trend in 5 rows of Excel, an ML model never needs historical data.
- [ ] **C.** Unstructured noise with no relationship to the target still produces high R² once `random_state=42` is set.
- [ ] **D.** Only datasets with exactly 30 rows can be used with `train_test_split`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Under the "Data" building block, the Notes explicitly state that having enough good-quality, structured data is non-negotiable because a model cannot learn a pattern that isn't represented in its training data.
- **Option B (Incorrect):** ML requires sufficient structured historical data to extract patterns mathematically, not just 5 rows eyeballed in Excel.
- **Option C (Incorrect):** `random_state` does not create predictive signal out of noise.
- **Option D (Incorrect):** 30 rows is simply the size of the toy `customers.csv` demo dataset, not a requirement of `train_test_split`.

</details>

---

### 35. Question

A developer compares common fold counts for cross-validation mentioned in `Notes.md` and `video_summary.md`.

Which fold counts are cited as standard practice in the course materials, and why are multiple folds preferred over a single split? Select every correct statement.

- [ ] **A.** `3`, `5`, and `10` folds are commonly used standard choices.
- [ ] **B.** Cross-validation ensures no data row is wasted because every row serves in validation once and in training multiple times.
- [ ] **C.** Cross-validation reduces bias/luck introduced by relying on a single random train-test split.
- [ ] **D.** Using `cv=5` guarantees that `X_test` no longer needs to be kept separate from training.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Both `Notes.md` and `video_summary.md` explicitly cite 3, 5, or 10 folds as common standard practice.
- **Option B (Correct):** Both emphasize that every row is validated once and trained on `k - 1` times, wasting no data.
- **Option C (Correct):** Averaging across folds reduces dependence on the luck/bias of a single split.
- **Option D (Incorrect):** Cross-validation is performed on the training/development pool (`X_train_full`), while the held-out test set remains untouched until final evaluation.

</details>

---

### 36. Question

A marketing director asks the data team: *"Can you build an ML model to make our holiday promotions better?"*

Applying the four-question problem-framing checklist, what must the data team clarify before selecting any algorithm? Select every correct statement.

- [ ] **A.** What exact business decision the prediction will drive (e.g., how much discount to offer each customer segment) and who acts on it.
- [ ] **B.** The exact name of the target variable column (e.g., `next_month_spend` or `redeemed_coupon`).
- [ ] **C.** Whether that target is a continuous number (regression), a discrete category (classification), or missing entirely (clustering).
- [ ] **D.** What wrong predictions cost in both false-positive and false-negative directions.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** Turning a vague ask ("make promotions better") into a solvable ML problem starts with defining the real-world decision and decision maker.
- **Option B (Correct):** Every supervised ML problem requires naming the exact target column before modeling begins.
- **Option C (Correct):** Determining number vs. category vs. no label locks in regression vs. classification vs. clustering.
- **Option D (Correct):** Assessing both false-positive and false-negative costs ensures the metric and threshold reflect real business asymmetry.

</details>

---

### 37. Question

A telecom retention team wants to predict whether a subscriber will cancel their plan next month (`churned`: `0` or `1`). Sending a retention discount voucher to a loyal customer who wouldn't have churned (false positive) costs $15. Failing to identify a customer who actually churns (false negative) loses $240 in annual margin.

How should this scenario be framed using the course checklist?

- [ ] **A.** Unsupervised clustering, because customer behavior varies widely.
- [ ] **B.** Supervised classification with asymmetric error costs, where missing a true churner (FN) is 16× costlier than sending an unnecessary voucher (FP).
- [ ] **C.** Supervised regression predicting the integer `0` or `1`, where false positives and false negatives always have equal weight.
- [ ] **D.** Supervised classification where accuracy alone is guaranteed to optimize business profit.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** There is a clear binary target label (`churned`), so it is supervised classification, not unsupervised clustering.
- **Option B (Correct):** The target is a discrete binary category (`0`/`1`), and the error costs are strongly asymmetric ($240 FN vs. $15 FP, a 16:1 ratio), which directly informs success metric and threshold decisions.
- **Option C (Incorrect):** Binary churn is classification, and error costs here are unequal.
- **Option D (Incorrect):** Raw accuracy treats false positives and false negatives identically, ignoring the 16:1 cost asymmetry.

</details>

---

### 38. Question

An online retailer has a table of 50,000 past customer accounts with columns `account_id`, `region`, `avg_order_value`, `returns_count`, and `days_since_last_order`. There is no column indicating customer segment or churn. The retailer wants to discover natural shopper personas to tailor email campaigns.

Which problem framing is correct, and why?

- [ ] **A.** Supervised classification using `account_id` as the label column.
- [ ] **B.** Supervised classification using `region` as the label column because `region` is a category.
- [ ] **C.** Unsupervised clustering, because there is no target outcome column representing shopper personas; `account_id` and `region` are not the outcome being predicted.
- [ ] **D.** Supervised regression predicting `avg_order_value` instead, because every ML problem must have a numeric target.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `account_id` is a unique identifier, not a target outcome.
- **Option B (Incorrect):** The Pre-Read specifically warns against treating a problem as supervised merely because a category column like `region` exists in the table when that column is not the outcome you want to forecast.
- **Option C (Correct):** There is no predefined persona label column, so the retailer must use unsupervised clustering to discover natural behavioral groupings.
- **Option D (Incorrect):** Unsupervised clustering does not require a target variable at all.

</details>

---

### 39. Question

A hospital builds a supervised model to flag malignant vs. benign tumors from historical biopsy records. After splitting the data 80/20, the engineer checks `y_test.value_counts()` and discovers 195 benign cases and 0 malignant cases because `stratify=y` was omitted.

What goes wrong if the engineer evaluates the model on this test set?

- [ ] **A.** The model could predict `"benign"` for every single patient and still score 100% accuracy on `y_test`, completely hiding its inability to detect cancer.
- [ ] **B.** `DummyClassifier(strategy="most_frequent")` will achieve 0% accuracy on `y_test`.
- [ ] **C.** Scikit-Learn automatically adds synthetic malignant rows to `y_test` before scoring.
- [ ] **D.** The error occurs because `test_size=0.2` is too small for classification; only `test_size=0.5` works for medical data.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** As warned in `Notes.md` and `video_summary.md`, omitting `stratify=y` on an imbalanced dataset can leave the test set with zero minority-class examples, making evaluation metrics completely meaningless (a trivial all-benign predictor would score 100% accuracy).
- **Option B (Incorrect):** `DummyClassifier` predicting `"benign"` would score 100% accuracy on an all-benign test set, not 0%.
- **Option C (Incorrect):** Scikit-Learn never alters `y_test` automatically during evaluation.
- **Option D (Incorrect):** 80/20 (`test_size=0.2`) works well when combined with `stratify=y` to preserve the minority class ratio.

</details>

---

### 40. Question

A ride-sharing company wants to build two models using trip logs:
- Model X: Predict the exact trip fare in dollars (`14.50`, `28.75`, `9.20`).
- Model Y: Predict the rider's discrete post-trip satisfaction rating (`1`, `2`, `3`, `4`, or `5` stars).

Which framing insight from the Pre-Read applies directly to Model X and Model Y?

- [ ] **A.** Both Model X and Model Y must be framed as regression because both targets are stored as numbers.
- [ ] **B.** Model X is regression (continuous dollar scale), whereas Model Y (`star_rating` 1–5) is often better framed as classification because the values represent discrete categories rather than a continuous scale.
- [ ] **C.** Model X is clustering and Model Y is regression.
- [ ] **D.** Model Y cannot be evaluated with any metric in `sklearn.metrics`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Pre-Read Section B explicitly warns against treating discrete numeric codes like `star_rating` (1–5) as automatically regression.
- **Option B (Correct):** Trip fare is truly continuous (regression), whereas a 1–5 `star_rating` is a fixed set of discrete categories (often better framed as classification).
- **Option C (Incorrect):** Both problems have labeled outcomes, so neither is clustering.
- **Option D (Incorrect):** Classification metrics such as `accuracy_score` or `f1_score(average="weighted")` evaluate discrete categories directly.

</details>

---

### 41. Question

A fintech analyst trains a fraud detection model on an imbalanced dataset (95% legitimate, 5% fraud). Before looking at the model's `94%` validation accuracy, the analyst runs `DummyClassifier(strategy="most_frequent")`.

What does comparing the trained model (`94%`) against the dummy baseline (`95%`) immediately reveal?

- [ ] **A.** The trained model is performing worse than blindly predicting "legitimate" for every transaction, meaning the model has not outperformed even the simplest baseline.
- [ ] **B.** The trained model is 94% better than random guessing and ready for production.
- [ ] **C.** `DummyClassifier` cheated by reading `X_val` features during `.fit()`.
- [ ] **D.** The analyst should switch the target metric to `mean_absolute_error`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Since always predicting the majority class (`0`, 95%) scores 95% accuracy, a real model scoring 94% actually underperforms the trivial baseline—a textbook example from Section D of why baselines prevent false confidence.
- **Option B (Incorrect):** Scoring 94% when the baseline gets 95% is worse than doing nothing clever at all.
- **Option C (Incorrect):** `DummyClassifier(strategy="most_frequent")` ignores `X` completely and only checks the most frequent label in `y_train`.
- **Option D (Incorrect):** `mean_absolute_error` is for regression, not binary fraud classification.

</details>

---

### 42. Question

A student creates a split `X_train_full, X_test, y_train_full, y_test = train_test_split(X, y, test_size=0.2, random_state=42)`. Then, to pick between three candidate models, the student evaluates all three on `X_test, y_test`, selects the highest scorer (`87%`), and publishes `87%` in an executive report as the model's expected accuracy on truly unseen future customers.

What went wrong, and how should the student fix the workflow? Select every correct statement.

- [ ] **A.** Checking `X_test` repeatedly to choose among models turned `X_test` into a validation set, making `87%` an overly optimistic estimate.
- [ ] **B.** The student should have compared the three models using either a separate validation split (`X_val, y_val`) carved from `X_train_full` or `cross_val_score` on `X_train_full, y_train_full`.
- [ ] **C.** `X_test, y_test` should be evaluated only once at the very end on the already-chosen final model.
- [ ] **D.** The student should have trained all three models on `X_test` first so `X_train_full` stayed unseen.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Pre-Read Section C explains that peeking at the test set to pick a model destroys its status as an untouched final benchmark.
- **Option B (Correct):** Model selection belongs on `X_val` or via `cross_val_score` on `X_train_full`.
- **Option C (Correct):** The test set is touched strictly once at the end to report an honest generalization metric.
- **Option D (Incorrect):** Training on `X_test` violates the entire purpose of holding out the test set.

</details>

---

### 43. Question

An insurance company is predicting annual claim amount in dollars (`claim_amount`) for policyholders. Two models are evaluated on the validation set alongside a `DummyRegressor(strategy="mean")` baseline:
- `DummyRegressor`: `MAE = $1,200`, `R² = 0.00`
- Model A: `MAE = $1,180`, `R² = 0.02`
- Model B: `MAE = $420`, `R² = 0.74`

Which conclusions are justified from these results? Select every correct statement.

- [ ] **A.** Model A barely clears the `DummyRegressor` baseline (`$1,180` vs `$1,200` MAE, `0.02` vs `0.00` R²), indicating it has learned almost no useful signal beyond predicting the average claim.
- [ ] **B.** Model B strongly beats the baseline, cutting average absolute error from `$1,200` to `$420` and explaining 74% of target variance.
- [ ] **C.** Model A should be deployed because its R² is positive (`0.02 > 0`).
- [ ] **D.** `MAE` is directly interpretable in dollars, matching the units of `claim_amount`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Pre-Read Section D emphasizes beating the baseline by a *meaningful margin*; a 2% R² and $20 MAE improvement is negligible.
- **Option B (Correct):** Model B delivers a large reduction in error and explains 74% of variance (`R² = 0.74`).
- **Option C (Incorrect):** Barely exceeding `0.00` R² is not a meaningful margin over the baseline; Section D says to re-examine features, framing, or data in such cases—and here Model B is clearly far stronger.
- **Option D (Correct):** Section F specifies that MAE is measured in the target variable's original units (here, dollars).

</details>

---

### 44. Question

A data engineer runs `cross_val_score(LogisticRegression(max_iter=1000), X_train_full, y_train_full, cv=5)` on a classification dataset and gets `[0.81, 0.79, 0.83, 0.80, 0.82]`. Later, a colleague runs a single `train_test_split` on the same dataset and gets `0.86` for a different model, claiming their model is clearly superior.

Why should the team be cautious about concluding the `0.86` single-split model is better?

- [ ] **A.** A single `train_test_split` reflects only one lucky or unlucky random slice of rows, whereas `cross_val_score` averages across 5 rotated folds (`0.81` mean) to smooth out split luck.
- [ ] **B.** `cross_val_score` always underreports accuracy by exactly `0.05` as a penalty.
- [ ] **C.** `LogisticRegression(max_iter=1000)` only trains on 1 fold and discards the other 4 folds.
- [ ] **D.** `0.86` is impossible unless `stratify=y` was omitted and `X_test` was empty.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Pre-Read Section E explicitly warns against comparing models using a single `train_test_split` versus `cross_val_score`, because a single split can flatter a mediocre model by chance. The colleague's model should also be evaluated via `cross_val_score` on `X_train_full` for a fair apples-to-apples comparison.
- **Option B (Incorrect):** `cross_val_score` applies no artificial `0.05` penalty; it simply averages fold metrics.
- **Option C (Incorrect):** In 5-fold CV, each iteration trains on 4 folds and validates on 1 fold, using every fold once for validation.
- **Option D (Incorrect):** A single favorable random split can easily produce `0.86` on a non-empty test set simply due to sampling variance.

</details>

---

### 45. Question

A streaming service collects user viewing logs (`hours_watched`, `genres_clicked`, `device_type`, `account_age_days`) and asks: *"Can we group our viewers by watching habits without any predefined labels?"*

How does this request compare with predicting *"Will this user renew their monthly subscription?"* on the same logs?

- [ ] **A.** Both are unsupervised clustering because both start from the same user viewing logs.
- [ ] **B.** Grouping viewers without predefined labels is unsupervised clustering (no `y`), whereas predicting subscription renewal is supervised classification (`y` = renewed Yes/No).
- [ ] **C.** Grouping viewers is supervised regression, whereas predicting renewal is unsupervised clustering.
- [ ] **D.** Both are supervised classification because `device_type` is a categorical column in the table.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** The same input features `X` can support supervised or unsupervised tasks depending on whether a labeled target outcome `y` exists for the question asked.
- **Option B (Correct):** Grouping without predefined labels has no `y` (unsupervised clustering), while predicting a binary renewal label has a known historical outcome `y` (supervised classification).
- **Option C (Incorrect):** This reverses supervised and unsupervised learning and mislabels clustering as regression.
- **Option D (Incorrect):** Presence of a categorical feature column (`device_type`) does not turn an unlabeled segmentation problem into supervised classification.

</details>

---

### 46. Question

An analyst is loading `customers.csv` (`customer_id`, `age`, `monthly_spend`, `support_tickets`, `tenure_months`, `churned`) and writes two different snippets in two separate notebooks:

```python
# Notebook A
X_A = df.drop(columns=["customer_id", "churned"])

# Notebook B
X_B = df.drop("churned", axis=1)
```

What practical consequence occurs in Notebook B that Notebook A avoids?

- [ ] **A.** Notebook B raises a `KeyError` because `df.drop("churned", axis=1)` is invalid syntax in Pandas.
- [ ] **B.** Notebook B retains `customer_id` as a feature column inside `X_B`, exposing the model to a unique identifier that carries no predictive signal.
- [ ] **C.** Notebook B drops all numeric columns (`age`, `monthly_spend`, `tenure_months`) automatically.
- [ ] **D.** Notebook B reverses the order of `X_train` and `y_train` returned by `train_test_split`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `df.drop("churned", axis=1)` is valid Pandas syntax (and appears in `Notes.md` and `video_summary.md`).
- **Option B (Correct):** Dropping only `"churned"` leaves `customer_id` inside `X_B` (5 columns instead of 4), whereas `Notes.md` explicitly warns to drop `customer_id` because unique identifiers carry no predictive value.
- **Option C (Incorrect):** `df.drop("churned", axis=1)` removes only the `"churned"` column.
- **Option D (Incorrect):** Column selection in `X` does not change `train_test_split`'s return order.

</details>

---

### 47. Question

A team has a small balanced dataset of 30 customer rows (15 churned, 15 retained). In their Jupyter notebook, they run `train_test_split(X, y, test_size=0.2)` without `stratify=y`, and notice `y_train.value_counts()` outputs `1: 13, 0: 11`.

What does this observation demonstrate about even *balanced* small datasets?

- [ ] **A.** Even when the full dataset is 50/50 balanced, omitting `stratify=y` can still produce an uneven class ratio in train and test sets purely by chance—especially on small datasets.
- [ ] **B.** Balanced datasets never benefit from `stratify=y`; only 90/10 imbalanced datasets can become skewed.
- [ ] **C.** `13` and `11` means `y_test` has `2` rows of class `1` and `4` rows of class `0`, which proves `test_size=0.2` failed to hold out 6 rows.
- [ ] **D.** Adding `random_state=1` without `stratify=y` guarantees a 12/12 split on every seed.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Both `Notes.md` (Watch out for / live experiments) and cells 27–30 of the notebook demonstrate this exact point: on the 30-row 15/15 balanced dataset, omitting `stratify=y` yielded `13` vs. `11` in `y_train` (and `2` vs. `4` in `y_test`), whereas adding `stratify=y` restored the exact 12/12 (`y_train`) and 3/3 (`y_test`) 1:1 ratio.
- **Option B (Incorrect):** Small balanced datasets can still suffer chance imbalances without `stratify=y`, as explicitly noted in `Notes.md` line 105.
- **Option C (Incorrect):** `2 + 4 = 6` rows in `y_test`, which is indeed 20% of 30 rows—`test_size=0.2` worked as requested, while the class balance drifted.
- **Option D (Incorrect):** `random_state` freezes a random split, but without `stratify=y` a given seed can still draw an imbalanced split.

</details>

---

### 48. Question

A logistics startup wants to reduce late deliveries. Before touching Scikit-Learn, the team writes down:
- Target variable: `delivery_delay_minutes` (continuous minutes early or late)
- Data: 18 months of historical dispatch logs (`distance_km`, `traffic_index`, `weather`, `driver_tenure`)
- Success metric: `mean_absolute_error` (MAE) in minutes
- Business decision: Adjust promised delivery windows shown to customers at checkout

Which statements accurately evaluate this problem framing? Select every correct statement.

- [ ] **A.** All four building blocks (target variable, data, success metric, business decision) are clearly specified before modeling begins.
- [ ] **B.** Because `delivery_delay_minutes` is a continuous numeric value, framing this as supervised regression is appropriate.
- [ ] **C.** `mean_absolute_error` matches the regression framing and measures average error in minutes, directly interpretable for adjusting checkout windows.
- [ ] **D.** The model should instead use `DummyClassifier(strategy="most_frequent")` as its baseline because delivery windows are business decisions.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** All four foundational building blocks from `Notes.md` are explicitly defined.
- **Option B (Correct):** Continuous numeric target (`delivery_delay_minutes`) corresponds to supervised regression.
- **Option C (Correct):** MAE evaluates regression error in the target's units (minutes), aligning directly with adjusting delivery window buffers.
- **Option D (Incorrect):** A continuous regression problem requires `DummyRegressor(strategy="mean")` as its baseline, not `DummyClassifier`.

</details>

---

### 49. Question

An energy company has a historical dataset of daily power demand (`megawatts`). A junior analyst proposes evaluating a forecasting model using `accuracy_score(y_val, y_pred)` and `f1_score(y_val, y_pred, average="weighted")`.

Why will this evaluation approach fail or mislead?

- [ ] **A.** Continuous numeric power demand values are regression targets; exact-match classification metrics like `accuracy_score` and `f1_score` do not measure continuous numeric error (and Scikit-Learn rejects continuous targets in classification metrics).
- [ ] **B.** `accuracy_score` only works when `cv=10` is passed as an argument.
- [ ] **C.** `f1_score` works only on datasets with fewer than 30 rows.
- [ ] **D.** Energy demand should be framed as unsupervised clustering because electricity cannot be labeled.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Matching the metric to the problem type (Pre-Read Section F) requires error/variance metrics like `mean_absolute_error` and `r2_score` for continuous regression targets (`megawatts`), not classification metrics (`accuracy_score`, `f1_score`).
- **Option B (Incorrect):** `accuracy_score` takes `(y_true, y_pred)` and does not take a `cv` parameter.
- **Option C (Incorrect):** `f1_score` scales to datasets of any size as long as targets are discrete classes.
- **Option D (Incorrect):** Historical `megawatts` readings provide a concrete numeric label, making it supervised regression.

</details>

---

### 50. Question

A credit union builds a model to approve or flag suspicious loan applications (`flagged`: `1` or `0`), where only 2% of applications are fraudulent. After training, they compute both `accuracy_score` and `f1_score`.

Which combination of practices aligns with Sections C, D, E, and F of `Pre-Read.md` for this imbalanced classification task? Select every correct statement.

- [ ] **A.** Use `stratify=y` when holding out `X_test` so the 2% minority class is represented proportionally in both splits.
- [ ] **B.** Compare against `DummyClassifier(strategy="most_frequent")` (98% accuracy floor) rather than celebrating high raw accuracy blindly.
- [ ] **C.** Use `cross_val_score` on `X_train_full, y_train_full` when comparing candidate models instead of relying on a single split.
- [ ] **D.** Inspect `f1_score` (and consider asymmetric FP vs. FN costs) rather than relying solely on `accuracy_score`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** Stratification preserves the 98/2 class balance across splits, preventing minority-class starvation.
- **Option B (Correct):** A trivial baseline gets 98% accuracy here, proving why raw accuracy alone is misleading without a baseline comparison.
- **Option C (Correct):** Cross-validation on `X_train_full` gives a stable estimate across folds without touching `X_test`.
- **Option D (Correct):** Pre-Read Section F and the framing checklist emphasize pairing F1 (balancing precision and recall) with awareness of FP vs. FN costs on imbalanced classification problems.

</details>

---
### 51. Question

A computer vision team has a folder of 10,000 unlabeled animal photos containing cats, dogs, and lions. They run an unsupervised clustering algorithm and observe that cats and lions frequently land in the same cluster while dogs land in another.

Based on the image-labeling analogy in `Notes.md`, what does this outcome illustrate?

- [ ] **A.** Clustering failed because unsupervised learning can never group visually similar images together.
- [ ] **B.** Unsupervised clustering discovers visual similarity groupings on its own (cats and lions share features), but it does not know or assign verified species names like "cat" or "lion" to the clusters.
- [ ] **C.** Clustering automatically converts the task into supervised classification by naming Cluster 1 "lion."
- [ ] **D.** Clustering requires every photo to already have a `"species"` label column before grouping can run.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Grouping visually similar images (like cats and lions) is precisely what clustering does well.
- **Option B (Correct):** `Notes.md` uses the exact cats, dogs, and lions example to explain that clustering groups similar items without knowing or assigning what each group represents.
- **Option C (Incorrect):** Clustering never generates verified semantic labels on its own.
- **Option D (Incorrect):** Unsupervised clustering operates specifically on unlabeled data with no target column.

</details>

---

### 52. Question

A retail store chain wants to use historical monthly sales data across 50 outlets to plan inventory before major festivals. A stakeholder asks: *"Can we just inspect last year's spreadsheet with our eyes and guess next month's numbers instead of framing an ML model?"*

Why does `video_summary.md` explain that ML goes beyond naked-eye inspection here?

- [ ] **A.** ML captures mathematical patterns across sufficient structured historical records (such as recurring seasonal and festival trends) that are too large or subtle to quantify reliably by naked-eye inspection alone.
- [ ] **B.** Naked-eye inspection is identical to `DummyClassifier(strategy="most_frequent")`.
- [ ] **C.** ML models do not require historical data at all, whereas naked-eye inspection does.
- [ ] **D.** Spreadsheets cannot store numeric columns like monthly sales.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Both `Notes.md` and `video_summary.md` state that ML requires structured historical data where patterns are mathematically capturable rather than relying on naked-eye pattern recognition.
- **Option B (Incorrect):** `DummyClassifier` computes the modal class mathematically on `y_train`, not human eyeballing.
- **Option C (Incorrect):** ML fundamentally depends on sufficient historical data.
- **Option D (Incorrect):** Spreadsheets routinely store numeric monthly sales data.

</details>

---

### 53. Question

An analyst is framing four distinct business problems for an insurance company. Which of the following scenarios are **supervised classification** problems? Select every correct statement.

- [ ] **A.** Predicting whether an auto claim is fraudulent (`"Fraud"` vs. `"Legitimate"`).
- [ ] **B.** Predicting the exact medical reimbursement payout in dollars (`payout_amount`).
- [ ] **C.** Predicting a policyholder's renewal decision (`"Renew"`, `"Cancel"`, `"Downgrade"`).
- [ ] **D.** Discovering natural customer lifestyle segments from policy demographics with no predefined segment labels.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C**

#### Explanations:
- **Option A (Correct):** Fraud vs. Legitimate is a finite two-class categorical target (supervised classification).
- **Option B (Incorrect):** Dollar payout is a continuous numerical quantity (supervised regression).
- **Option C (Correct):** Three discrete renewal categories (`"Renew"`, `"Cancel"`, `"Downgrade"`) constitute supervised classification.
- **Option D (Incorrect):** Discovering segments with no predefined labels is unsupervised clustering.

</details>

---

### 54. Question

A project team wants to build a churn classifier on a dataset of 1,000 customers where 850 stayed (`0`) and 150 churned (`1`). They run `train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)`.

Which statement best describes what `stratify=y` guarantees in this split?

- [ ] **A.** Both `y_train` and `y_test` will contain equal numbers of `0`s and `1`s (50/50 balanced).
- [ ] **B.** Both `y_train` and `y_test` will preserve the original 85% non-churn / 15% churn class ratio.
- [ ] **C.** `y_test` will contain only the 150 churned customers so the model is tested strictly on churners.
- [ ] **D.** Every feature column in `X_train` will have the same mean as in `X_test`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Stratification preserves the *original* class proportions (85/15); it does not oversample or downsample to create a 50/50 split.
- **Option B (Correct):** `stratify=y` maintains the source target distribution (~85% class `0`, ~15% class `1`) inside both `y_train` and `y_test`.
- **Option C (Incorrect):** Putting only churners in `y_test` would destroy class representation; stratification mirrors the dataset's true class balance.
- **Option D (Incorrect):** `stratify=y` stratifies based on target `y` labels, not feature column means.

</details>

---

### 55. Question

An HR analytics team wants to predict whether job applicants will accept an offer (`accepted`: `1` or `0`). During data preparation, an analyst passes `stratify=X["years_experience"]` instead of `stratify=y` to `train_test_split`.

Why is passing a continuous feature column to `stratify` problematic compared to passing `stratify=y`?

- [ ] **A.** Continuous numerical values often have unique or single-occurrence values, causing `train_test_split` to fail because a class with only 1 member cannot be split across train and test, and `stratify=y` is meant to preserve target class proportions.
- [ ] **B.** `train_test_split` only accepts `stratify` when `test_size=0.5`.
- [ ] **C.** `stratify` must always be set to the string `"customer_id"`.
- [ ] **D.** Passing `stratify=y` turns `train_test_split` into unsupervised clustering.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In classification splitting, `stratify=y` uses the discrete target variable `y` to keep class ratios aligned across train and test; passing a continuous feature with unique/rare values breaks stratification (Scikit-Learn raises a `ValueError` when any stratum has fewer than 2 samples).
- **Option B (Incorrect):** `stratify=y` works with standard splits like `test_size=0.2` or `0.3`.
- **Option C (Incorrect):** `stratify` expects an array-like target vector `y`, never a unique ID string.
- **Option D (Incorrect):** `stratify=y` explicitly relies on the supervised label vector `y`.

</details>

---

### 56. Question

A team has 200 historical house sales records and uses `cross_val_score(..., cv=5)` on `X_train_full, y_train_full` after holding out 20% in `X_test`.

Which statements about how cross-validation uses `X_train_full` and `X_test` are correct? Select every correct statement.

- [ ] **A.** `X_test` remains untouched during `cross_val_score` so the final test evaluation stays unbiased.
- [ ] **B.** Within `X_train_full`, each of the 5 folds acts as the validation fold once and as part of the training folds 4 times.
- [ ] **C.** `scores` returned by `cross_val_score` contains 5 evaluation numbers—one from each fold run.
- [ ] **D.** After running `cross_val_score`, the model automatically discards `X_train_full` and trains only on `X_test`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Keeping `X_test` out of `cross_val_score` ensures the final holdout test set stays unseen until final reporting.
- **Option B (Correct):** Each of the 5 folds serves once for validation and `5 - 1 = 4` times for training.
- **Option C (Correct):** `cross_val_score(..., cv=5)` returns an array of 5 scores, which are averaged via `scores.mean()`.
- **Option D (Incorrect):** You never train the final model on `X_test`; `X_test` is strictly for final evaluation.

</details>

---

### 57. Question

A bank runs a credit-scoring workflow using `Pre-Read.md`'s 60/20/20 split (`X_train`, `X_val`, `X_test`). An engineer wants to test whether `LogisticRegression(max_iter=1000)` outperforms `DummyClassifier(strategy="most_frequent")`.

Which sequence of actions follows the proper ML workflow?

- [ ] **A.** Fit both `DummyClassifier` and `LogisticRegression` on `(X_train, y_train)`, compare their scores on `(X_val, y_val)`, and evaluate only the chosen final model once on `(X_test, y_test)`.
- [ ] **B.** Fit `DummyClassifier` on `(X_test, y_test)` and fit `LogisticRegression` on `(X_val, y_val)`.
- [ ] **C.** Tune `LogisticRegression` directly on `(X_test, y_test)` first, then fit `DummyClassifier` on `(X_train, y_train)`.
- [ ] **D.** Run `DummyRegressor(strategy="mean")` on `y_test` and compare its R² against `LogisticRegression` accuracy on `X_train`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Models and baselines are fit on `X_train, y_train`, compared and selected using `X_val, y_val`, and `X_test, y_test` is used once at the end for final evaluation.
- **Option B (Incorrect):** Nothing should ever be fit on `X_test, y_test`.
- **Option C (Incorrect):** Tuning on `X_test` leaks test information into model selection.
- **Option D (Incorrect):** Mixing `DummyRegressor` (R²) with classification (`accuracy`) on different splits violates both metric matching and split hygiene.

</details>

---

### 58. Question

An ed-tech company wants to predict student final exam scores (`0` to `100` continuous points) and decides to set a baseline with `DummyRegressor(strategy="mean")`. On the validation set `y_val`, `baseline_reg.score(X_val, y_val)` prints `-0.02`.

How should the team interpret an R² score of `-0.02` from `DummyRegressor(strategy="mean")`?

- [ ] **A.** A bug occurred because R² can never be negative under any circumstances.
- [ ] **B.** Predicting the training set mean (`y_train.mean()`) is slightly worse than predicting the validation set's own mean (`y_val.mean()`), which naturally yields R² near `0` (and slightly negative when `y_train.mean() != y_val.mean()`).
- [ ] **C.** `DummyRegressor` actually ran classification accuracy instead of R².
- [ ] **D.** The model explained 98% of variance in `y_val`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** On a held-out validation or test set, R² can be negative whenever a model's squared errors exceed those of predicting `y_val.mean()`.
- **Option B (Correct):** `DummyRegressor(strategy="mean")` always predicts `y_train.mean()`. When evaluated on `y_val`, if `y_train.mean()` differs slightly from `y_val.mean()`, the validation R² is slightly below `0` (near `0`, e.g., `-0.02`).
- **Option C (Incorrect):** `DummyRegressor.score()` computes R², not accuracy.
- **Option D (Incorrect):** `R² = -0.02` indicates zero variance explained (worse than `y_val.mean()`), not 98%.

</details>

---

### 59. Question

A retail analyst has two datasets for a customer loyalty study:
- Scenario 1: Predict `annual_spend_usd` (continuous dollar value)
- Scenario 2: Predict `loyalty_tier` (`"Bronze"`, `"Silver"`, `"Gold"`)

Which combinations of baseline and evaluation metrics match each scenario according to `Pre-Read.md`? Select every correct statement.

- [ ] **A.** Scenario 1 uses `DummyRegressor(strategy="mean")` as its baseline and can be evaluated with `mean_absolute_error` and `r2_score`.
- [ ] **B.** Scenario 2 uses `DummyClassifier(strategy="most_frequent")` as its baseline and can be evaluated with `accuracy_score` and `f1_score(average="weighted")`.
- [ ] **C.** Scenario 1 should be evaluated using `f1_score(average="weighted")` because dollar spend has many unique values.
- [ ] **D.** Scenario 2 should use `DummyRegressor(strategy="mean")` because `"Bronze"`, `"Silver"`, and `"Gold"` represent ordered tiers.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** Continuous dollar spend is regression -> `DummyRegressor(strategy="mean")`, `mean_absolute_error`, and `r2_score`.
- **Option B (Correct):** Three discrete loyalty tiers are classification -> `DummyClassifier(strategy="most_frequent")`, `accuracy_score`, and `f1_score(average="weighted")`.
- **Option C (Incorrect):** `f1_score` is a classification metric and does not apply to continuous regression targets.
- **Option D (Incorrect):** Discrete category labels (`"Bronze"`, `"Silver"`, `"Gold"`) cannot even have a numeric mean computed directly; they are classification targets.

</details>

---

### 60. Question

A cybersecurity team builds a malware detector (`is_malware`: `1` or `0`) where 98% of files are benign (`0`) and 2% are malware (`1`). Missing a malware file (false negative) risks a full network breach, while flagging a benign file (false positive) pauses execution for a 10-second automated scan.

Which statements accurately guide problem framing and metric selection here? Select every correct statement.

- [ ] **A.** False negatives carry a vastly higher business cost than false positives, so error asymmetry must guide the threshold and evaluation metric.
- [ ] **B.** Relying on raw `accuracy_score` is dangerous because a `DummyClassifier(strategy="most_frequent")` predicting `0` for every file already scores 98% accuracy while catching 0% of malware.
- [ ] **C.** Using `stratify=y` during `train_test_split` ensures the 2% malware ratio is preserved in both train and test sets.
- [ ] **D.** The task should be reframed as unsupervised clustering so false negatives no longer exist.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Question 4 of the framing checklist focuses on asymmetric FP vs. FN costs, which here heavily penalizes false negatives.
- **Option B (Correct):** With 98% benign files, always predicting `0` achieves 98% accuracy while completely failing the security objective.
- **Option C (Correct):** `stratify=y` keeps the 2% minority class proportionally represented across splits.
- **Option D (Incorrect):** Unsupervised clustering does not eliminate missed malware or provide verified labels to block malicious files.

</details>

---

### 61. Question

A student notices that `Pre-Read.md` uses a 3-way split (`train` / `val` / `test`, 60% / 20% / 20%) while `Notes.md` and the notebook initially demonstrate a 2-way split (`train` / `test`, 80% / 20%) and also introduce cross-validation (`cv=5`).

How do these three approaches fit together conceptually in the ML workflow?

- [ ] **A.** Both `X_val` and cross-validation exist to support model comparison and tuning *without touching the held-out `X_test` set*, which is reserved strictly for the final evaluation.
- [ ] **B.** A 3-way split and cross-validation are mutually incompatible; you may never run `cross_val_score` after holding out `X_test`.
- [ ] **C.** `Notes.md` recommends testing directly on `X_train` whenever a 2-way split is used.
- [ ] **D.** `test_size=0.2` always creates three splits (`X_train`, `X_val`, `X_test`) automatically in a single call.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Whether you carve out `X_val` from `X_train_full` or run `cross_val_score` across folds of `X_train_full`, the core principle is identical: keep `X_test` completely unseen during model selection and tuning.
- **Option B (Incorrect):** `Pre-Read.md` Section E explicitly calls `cross_val_score(model, X_train_full, y_train_full, cv=5)` right after holding out `X_test`!
- **Option C (Incorrect):** Testing on `X_train` checks memorization, never generalization.
- **Option D (Incorrect):** One `train_test_split` call produces a 2-way split (4 returned objects), not 3 sets.

</details>

---

### 62. Question

A junior analyst inspects the `customers.csv` dataset and asks why `df.head()` is executed right after `pd.read_csv(...)` before calling `train_test_split`.

What practical role does inspecting `df.head()` and `df["churned"].value_counts()` play before splitting?

- [ ] **A.** Inspecting columns and `value_counts()` lets you confirm the exact target column (`churned`), spot non-predictive ID columns (`customer_id`) to drop from `X`, and verify class balance (15 vs. 15) before deciding on `stratify=y`.
- [ ] **B.** Calling `df.head()` automatically removes `customer_id` from `df` in place.
- [ ] **C.** `train_test_split` refuses to execute unless `df.head()` was printed in the preceding cell.
- [ ] **D.** `df["churned"].value_counts()` converts the dataset from regression to classification.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In both `Notes.md` and the notebook, `df.head()` and `df["churned"].value_counts()` reveal column names, identifier columns (`customer_id`), and class distribution (`15` vs `15`) prior to constructing `X`, `y`, and splitting.
- **Option B (Incorrect):** `df.head()` is strictly read-only and returns the first 5 rows without modifying `df`.
- **Option C (Incorrect):** `train_test_split` has no dependency on `df.head()`.
- **Option D (Incorrect):** `.value_counts()` only inspects existing label counts; it does not change problem type.

</details>

---

### 63. Question

An airline wants to estimate two metrics for upcoming flights:
- Task 1: Predict the exact fuel burn in kilograms for each flight.
- Task 2: Predict whether a flight will be `"On Time"`, `"Minor Delay"`, or `"Major Delay"`.

Which statement accurately pairs each task with its ML framing and evaluation metrics?

- [ ] **A.** Task 1 is classification (`accuracy_score`); Task 2 is regression (`mean_absolute_error`).
- [ ] **B.** Task 1 is regression (`mean_absolute_error`, `r2_score`); Task 2 is multi-class classification (`accuracy_score`, `f1_score(average="weighted")`).
- [ ] **C.** Both Task 1 and Task 2 are unsupervised clustering because flight logs are historical.
- [ ] **D.** Task 1 is regression (`f1_score`); Task 2 is classification (`r2_score`).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** This swaps regression and classification along with their metrics.
- **Option B (Correct):** Continuous numeric fuel burn in kg is supervised regression (`MAE`, `R²`), while three discrete delay classes (`"On Time"`, `"Minor Delay"`, `"Major Delay"`) are supervised classification (`accuracy_score`, `f1_score`).
- **Option C (Incorrect):** Both have historical labeled targets, making them supervised.
- **Option D (Incorrect):** `f1_score` does not apply to regression, and `r2_score` does not apply to categorical classification.

</details>

---

### 64. Question

A team compares two cross-validation runs on the same `X_train_full, y_train_full` dataset:
- Run 1 (`cv=3`): `[0.78, 0.84, 0.81]` -> mean = `0.81`
- Run 2 (`cv=5`): `[0.81, 0.79, 0.83, 0.80, 0.82]` -> mean = `0.81`

Which statements accurately describe what differs between `cv=3` and `cv=5`? Select every correct statement.

- [ ] **A.** `cv=3` trains the model 3 times (each time on 2/3 of the rows and validating on 1/3), whereas `cv=5` trains 5 times (each time on 4/5 of the rows and validating on 1/5).
- [ ] **B.** In both `cv=3` and `cv=5`, every row in `X_train_full` is used for validation exactly once.
- [ ] **C.** In `cv=5`, each row is used for training 4 times, compared to 2 times in `cv=3`.
- [ ] **D.** `cv=5` wastes 20% of `X_train_full` permanently and never evaluates those rows.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** With `k` folds, the model fits `k` times using `(k-1)/k` of the data for training and `1/k` for validation.
- **Option B (Correct):** Across `k` rotations, every fold serves once as the validation fold, so every row is validated once.
- **Option C (Correct):** Each row appears in the training partition `k - 1` times (`4` times for `cv=5`, `2` times for `cv=3`).
- **Option D (Incorrect):** Cross-validation specifically ensures *no* row in `X_train_full` is wasted—every fold is evaluated once.

</details>

---

### 65. Question

A fitness app collects workout records (`duration_min`, `avg_heart_rate`, `calories_burned`, `user_id`) and wants to discover natural workout intensity groups without any pre-existing intensity labels. A new intern suggests running `train_test_split(X, y, stratify=y)` first.

What conceptual mistake is the intern making?

- [ ] **A.** Because this is an unsupervised clustering problem with no label column `y`, there is no `y` to pass to `stratify=y`.
- [ ] **B.** `train_test_split` only works on `customers.csv` and fails on fitness data.
- [ ] **C.** `user_id` must be passed as `y` when no target column exists.
- [ ] **D.** Workout duration cannot be used in unsupervised learning.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Unsupervised clustering has no ground-truth label column `y`, so target-based stratification (`stratify=y`) does not exist in this framing (and `user_id` should also be dropped as a non-predictive identifier).
- **Option B (Incorrect):** `train_test_split` works on any dataset, though `stratify=y` requires a discrete target `y`.
- **Option C (Incorrect):** `user_id` is a unique identifier, never a target variable.
- **Option D (Incorrect):** Numeric features like `duration_min` are standard inputs for clustering.

</details>

---

### 66. Question

A product manager asks: *"Our dataset has 12,000 rows, and 95% of users didn't click the ad (`0`) while 5% clicked (`1`). Should we tune our model to maximize `accuracy_score` on `X_val`?"*

What is the strongest reason to advise against optimizing solely for `accuracy_score`?

- [ ] **A.** A trivial model predicting `0` ("no click") for every user gets 95% accuracy while achieving 0% recall on actual ad clickers.
- [ ] **B.** `accuracy_score` cannot handle binary `0`/`1` targets in Scikit-Learn.
- [ ] **C.** `accuracy_score` returns negative numbers whenever classes are imbalanced.
- [ ] **D.** Clicking an ad is a continuous regression problem, not classification.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Pre-Read Section F explicitly uses a 95% / 5% imbalanced scenario to show why defaulting to accuracy hides complete failure on the minority class.
- **Option B (Incorrect):** `accuracy_score` handles binary `0`/`1` labels directly.
- **Option C (Incorrect):** Accuracy always lies in `[0.0, 1.0]`.
- **Option D (Incorrect):** Click vs. no-click is binary classification.

</details>

---

### 67. Question

A data science team has a small dataset of 30 rows and notices that different choices of `random_state` in `train_test_split` produce noticeable swings in validation accuracy (`0.67` vs. `0.83`).

Which statements accurately diagnose this behavior and propose the right remedy? Select every correct statement.

- [ ] **A.** On a small dataset, a single `train_test_split` leaves only a handful of rows in the validation/test set, so random split luck causes large score swings.
- [ ] **B.** Using `cross_val_score` (e.g., `cv=5`) evaluates every row across rotated folds and averages the scores, giving a far more stable performance estimate.
- [ ] **C.** Keeping `random_state` fixed ensures reproducibility of a given split, though it does not eliminate the variance of relying on a single split.
- [ ] **D.** The team should search through integers `random_state=1` to `random_state=1000` and publish whichever seed gives the highest `X_test` score.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** With only 6 rows in a 20% split of 30 rows, flipping 1 prediction shifts accuracy by `1/6 ≈ 16.7%`, making single-split scores noisy.
- **Option B (Correct):** Cross-validation averages across multiple folds so every row is tested once, reducing single-split luck.
- **Option C (Correct):** `random_state` guarantees repeatability, not low split variance across different seeds.
- **Option D (Incorrect):** Seed-shopping on `X_test` is a form of overfitting to the test set and breaks unbiased evaluation.

</details>

---

### 68. Question

An analyst is deciding whether to use `test_size=0.2` or `test_size=0.3` for a new tabular dataset of 10,000 labeled rows.

According to `Notes.md`, what is true about this range?

- [ ] **A.** Using roughly 70–80% of data for training and 20–30% for testing is a research-backed convention, so both `test_size=0.2` and `test_size=0.3` fall within standard practice.
- [ ] **B.** `test_size=0.3` is forbidden in Scikit-Learn because `train_test_split` hard-codes `0.2`.
- [ ] **C.** Setting `test_size=0.2` trains on 20% and tests on 80%.
- [ ] **D.** `test_size` represents the number of cross-validation folds.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `Notes.md` states that roughly 70–80% training and 20–30% testing is a research-backed convention, with `test_size=0.2` as a common default example.
- **Option B (Incorrect):** `test_size` accepts any float strictly between `0.0` and `1.0` (or an integer row count).
- **Option C (Incorrect):** `test_size=0.2` puts 20% in the test set and 80% in the training set.
- **Option D (Incorrect):** Fold count is controlled by `cv` in `cross_val_score`, not `test_size`.

</details>

---

### 69. Question

A business stakeholder reviews a model's output and asks: *"How does this ML workflow connect to what we'll do next week in Data Preparation for ML?"*

Based on the `Pre-Read.md` Mental Map, which tasks belong to the *next* session rather than the current framing session?

- [ ] **A.** Imputing missing values with `SimpleImputer`, encoding categories with `OneHotEncoder`, scaling numeric features with `StandardScaler`, and combining steps with `ColumnTransformer`.
- [ ] **B.** Distinguishing supervised from unsupervised learning and regression from classification.
- [ ] **C.** Splitting data into train/validation/test sets with `train_test_split`.
- [ ] **D.** Checking a `DummyClassifier` or `DummyRegressor` baseline and running `cross_val_score`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** The Future Path box in `Pre-Read.md` explicitly lists `SimpleImputer`, `OneHotEncoder`, `StandardScaler`, and `ColumnTransformer` under the next session: "Data Preparation for ML."
- **Option B (Incorrect):** Problem framing (supervised/unsupervised, regression/classification) is covered in the current session.
- **Option C (Incorrect):** `train_test_split` is covered directly in the current session.
- **Option D (Incorrect):** Baselines and `cross_val_score` are covered in Sections D and E of the current session.

</details>

---

### 70. Question

A healthcare startup builds a diagnostic classifier where `1` indicates disease present and `0` indicates healthy. After framing the problem, the team wants to confirm they haven't forgotten any of the four building blocks from `Notes.md`.

Which item is NOT one of the four foundational building blocks of an ML problem in `Notes.md`?

- [ ] **A.** Target variable
- [ ] **B.** Historical structured data
- [ ] **C.** Success metric
- [ ] **D.** Hyperparameter grid search range

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **D**

#### Explanations:
- **Option A (Incorrect):** Target variable is Building Block 1 in `Notes.md`.
- **Option B (Incorrect):** Historical structured data is Building Block 2 in `Notes.md`.
- **Option C (Incorrect):** Success metric is Building Block 3 in `Notes.md`.
- **Option D (Correct):** The four building blocks in `Notes.md` are target variable, data, success metric, and business decision—hyperparameter grid ranges are a modeling/tuning detail, not one of the four problem-framing building blocks.

</details>

---

### 71. Question

Inspect the following code cells from `ML Workflow & Problem Framing.ipynb` (cells 2–10), run on `customers.csv` (30 rows × 6 columns: `customer_id`, `age`, `monthly_spend`, `support_tickets`, `tenure_months`, `churned`):

```python
X = df.drop(columns=['customer_id', "churned"])
y = df['churned']
result = train_test_split(X, y, test_size=0.2)
print(type(result))
print(len(result))
```

What does this code print?

- [ ] **A.** `<class 'tuple'>` and `2`
- [ ] **B.** `<class 'list'>` and `4`
- [ ] **C.** `<class 'dict'>` and `4`
- [ ] **D.** `<class 'pandas.core.frame.DataFrame'>` and `24`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `train_test_split` returns a Python `list` of length `4`, not a 2-tuple.
- **Option B (Correct):** Notebook cells 9 and 10 directly confirm `len(train_test_split(X, y, test_size=0.2))` is `4` and `type(...)` is `list` (`[X_train, X_test, y_train, y_test]`).
- **Option C (Incorrect):** It returns a `list`, not a `dict`.
- **Option D (Incorrect):** Each element inside the returned list is a DataFrame or Series, while the outer container itself is a 4-element `list`.

</details>

---

### 72. Question

Inspect cells 11–16 of `ML Workflow & Problem Framing.ipynb`, where `X` has shape `(30, 4)` and `y` has shape `(30,)`:

```python
res = train_test_split(X, y, test_size=0.2)
print(res[0].shape)
print(res[1].shape)
print(type(res[2]))
print(res[2].shape)
print(res[3].shape)
```

Which statements accurately match the outputs printed by this snippet? Select every correct statement.

- [ ] **A.** `res[0].shape` prints `(24, 4)` (training features `X_train`).
- [ ] **B.** `res[1].shape` prints `(6, 4)` (test features `X_test`).
- [ ] **C.** `type(res[2])` is `pandas.core.series.Series` and `res[2].shape` prints `(24,)` (`y_train`).
- [ ] **D.** `res[3].shape` prints `(6, 1)` because `y_test` is automatically converted to a 2D DataFrame.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Cell 11 confirms `train_test_split(X, y, test_size=0.2)[0].shape` is `(24, 4)`.
- **Option B (Correct):** Cell 12 confirms `train_test_split(X, y, test_size=0.2)[1].shape` is `(6, 4)`.
- **Option C (Correct):** Cells 13 and 14 confirm index `[2]` (`y_train`) is a `pandas.core.series.Series` with shape `(24,)`.
- **Option D (Incorrect):** Cell 16 confirms `res[3].shape` (`y_test`) is `(6,)`—a 1D Series, not `(6, 1)`.

</details>

---

### 73. Question

Look at the following sequence of cells executed in `ML Workflow & Problem Framing.ipynb` (cells 17–24):

```python
# Block 1
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)
print(X_train.index[:3])
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)
print(X_train.index[:3])

# Block 2
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=99999999)
print(X_train.index[:3])
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=99999999)
print(X_train.index[:3])
```

What behavior do Block 1 and Block 2 demonstrate?

- [ ] **A.** Block 1 prints two identical index slices, whereas Block 2 prints two different slices.
- [ ] **B.** Block 1 prints different random row indices on each run, whereas Block 2 prints the exact same `Index([25, 19, 18], ...)` on both runs because `random_state=99999999` locks the random split.
- [ ] **C.** Block 2 raises an `OverflowError` because `99999999` exceeds 32-bit integer limits.
- [ ] **D.** Block 1 always selects rows `[0, 1, 2]` because `shuffle=False` is the default in Scikit-Learn.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** This reverses Block 1 and Block 2.
- **Option B (Correct):** Cells 18–20 show different `X_train.index` outputs without `random_state`, while cells 22–24 show identical `Index([25, 19, 18, ...])` across repeated runs with `random_state=99999999`.
- **Option C (Incorrect):** `99999999` runs cleanly and is well within 32-bit integer bounds (`2,147,483,647`).
- **Option D (Incorrect):** `shuffle=True` is the default in `train_test_split`.

</details>

---

### 74. Question

Inspect the following code adapted from `ML Workflow & Problem Framing.ipynb` (cells 29–30), where `df['churned']` has 15 ones and 15 zeros:

```python
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=1, stratify=y
)
print(y_train.value_counts().to_dict())
print(y_test.value_counts().to_dict())
```

What exact dictionaries does this code print?

- [ ] **A.** `{1: 13, 0: 11}` and `{1: 2, 0: 4}`
- [ ] **B.** `{1: 12, 0: 12}` and `{1: 3, 0: 3}`
- [ ] **C.** `{1: 15, 0: 9}` and `{1: 0, 0: 6}`
- [ ] **D.** `{1: 10, 0: 14}` and `{1: 5, 0: 1}`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `13/11` occurred in cell 28 when `stratify=y` was omitted.
- **Option B (Correct):** With `stratify=y`, the 1:1 ratio (50% class `1`, 50% class `0`) is preserved across the 24 training rows (`12` and `12`) and 6 test rows (`3` and `3`), matching cell 30 (`12` and `12`) and cell 26 (`3` and `3`).
- **Option C (Incorrect):** Stratification prevents concentrating all `1`s into train and `0`s into test.
- **Option D (Incorrect):** That would break the 1:1 stratification ratio.

</details>

---

### 75. Question

Look closely at the two `df.drop(...)` calls appearing across `Notes.md` and `ML Workflow & Problem Framing.ipynb` on `customers.csv` (which has 30 rows and 6 columns: `customer_id`, `age`, `monthly_spend`, `support_tickets`, `tenure_months`, `churned`):

```python
# Snippet 1
X1 = df.drop(columns=['customer_id', 'churned'])

# Snippet 2
X2 = df.drop('churned', axis=1)
```

What are the shapes of `X1` and `X2` respectively?

- [ ] **A.** `X1.shape == (30, 4)` and `X2.shape == (30, 5)`
- [ ] **B.** `X1.shape == (30, 5)` and `X2.shape == (30, 4)`
- [ ] **C.** Both `X1` and `X2` have shape `(30, 4)` because `df.drop` always detects ID columns automatically.
- [ ] **D.** `X2` raises a `TypeError` because `axis=1` cannot be combined with a string column name.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Snippet 1 drops 2 columns (`customer_id` and `churned`) from 6, leaving `(30, 4)`. Snippet 2 drops only 1 column (`churned`), leaving `(30, 5)`.
- **Option B (Incorrect):** This swaps `X1` and `X2`.
- **Option C (Incorrect):** Pandas never auto-drops `customer_id`; you must specify it explicitly.
- **Option D (Incorrect):** `df.drop('churned', axis=1)` is completely valid Pandas syntax.

</details>

---
### 76. Question

An analyst writes the following unpacking statement after calling `train_test_split`:

```python
X_train, y_train, X_test, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)
```

What bug has the analyst introduced, and what happens when `DummyClassifier().fit(X_train, y_train)` runs next?

- [ ] **A.** Nothing goes wrong; `train_test_split` infers variable names dynamically from the left-hand side.
- [ ] **B.** `train_test_split` actually returns `[X_train, X_test, y_train, y_test]`, so `y_train` receives `X_test` (a 2D DataFrame of 6 rows) while `X_train` has 24 rows—causing a sample-count mismatch error in `.fit(X_train, y_train)`.
- [ ] **C.** `X_test` receives `y_train`, which converts `X_test` into a Python `list`.
- [ ] **D.** `train_test_split` raises a `SyntaxError` unless variables are named `a, b, c, d`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Python positional unpacking depends strictly on order, never on variable names.
- **Option B (Correct):** As emphasized in `Notes.md` and notebook cells 11–16, the fixed return order is `[X_train, X_test, y_train, y_test]`. Putting `y_train` second binds it to `X_test` (shape `(6, 4)`), which mismatches `X_train` (shape `(24, 4)`) when passed to `.fit(X_train, y_train)`.
- **Option C (Incorrect):** `X_test` (3rd position) receives `y_train`, which is a Pandas `Series`, not a `list`.
- **Option D (Incorrect):** Variable names do not trigger a `SyntaxError`.

</details>

---

### 77. Question

Inspect the following code from `Pre-Read.md` Section C & D:

```python
X_train_full, X_test, y_train_full, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)
X_train, X_val, y_train, y_val = train_test_split(
    X_train_full, y_train_full, test_size=0.25, random_state=42
)

baseline_clf = DummyClassifier(strategy="most_frequent")
baseline_clf.fit(X_train, y_train)
val_acc = baseline_clf.score(X_val, y_val)
```

Which statements about this pipeline are true? Select every correct statement.

- [ ] **A.** `baseline_clf` determines the most frequent class strictly from `y_train`, never looking at `y_val` or `y_test`.
- [ ] **B.** `baseline_clf.score(X_val, y_val)` returns the classification accuracy on the validation split.
- [ ] **C.** `X_test` and `y_test` remain completely unused throughout all shown lines.
- [ ] **D.** Calling `baseline_clf.fit(X_train, y_train)` uses `X_train` feature values to compute logistic regression weights.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `DummyClassifier(strategy="most_frequent")` learns the majority label solely from `y_train`.
- **Option B (Correct):** `.score(X_val, y_val)` on `DummyClassifier` computes accuracy on `(X_val, y_val)`.
- **Option C (Correct):** Neither `X_test` nor `y_test` is passed to `.fit()` or `.score()`.
- **Option D (Incorrect):** `DummyClassifier` ignores feature patterns in `X_train` and fits no regression weights.

</details>

---

### 78. Question

A developer runs the following code from `Pre-Read.md` Section E:

```python
from sklearn.model_selection import cross_val_score
from sklearn.linear_model import LogisticRegression

model = LogisticRegression(max_iter=1000)
scores = cross_val_score(model, X_train_full, y_train_full, cv=5)
print(len(scores))
print(scores.mean())
```

What does `len(scores)` equal, and what does `scores` contain?

- [ ] **A.** `len(scores)` equals `1`, containing only the overall mean accuracy.
- [ ] **B.** `len(scores)` equals `5`, containing a NumPy array of 5 validation scores (one per fold).
- [ ] **C.** `len(scores)` equals `len(X_train_full)`, containing one prediction per row.
- [ ] **D.** `len(scores)` equals `4`, because one fold is dropped permanently.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `scores` returns all individual fold scores; `scores.mean()` computes the scalar average.
- **Option B (Correct):** As shown in Section E (`scores` e.g. `[0.81, 0.79, 0.83, 0.80, 0.82]`), `cross_val_score(..., cv=5)` returns 5 scores—one per held-out fold.
- **Option C (Incorrect):** `cross_val_score` returns fold-level evaluation scores, not per-row predictions.
- **Option D (Incorrect):** All 5 folds are evaluated once each, yielding 5 scores.

</details>

---

### 79. Question

Consider this debugging scenario where a developer compares `DummyRegressor` and `mean_absolute_error` on a house price dataset (`sale_price`):

```python
from sklearn.dummy import DummyRegressor
from sklearn.metrics import mean_absolute_error, r2_score

baseline_reg = DummyRegressor(strategy="mean")
baseline_reg.fit(X_train_reg, y_train_reg)

y_pred_reg = baseline_reg.predict(X_val_reg)
print(baseline_reg.score(X_val_reg, y_val_reg))
print(r2_score(y_val_reg, y_pred_reg))
print(mean_absolute_error(y_val_reg, y_pred_reg))
```

Which statements about the three printed lines are correct? Select every correct statement.

- [ ] **A.** Line 1 (`baseline_reg.score(...)`) and Line 2 (`r2_score(...)`) print the exact same R² value.
- [ ] **B.** Every element in `y_pred_reg` equals the arithmetic mean of `y_train_reg`.
- [ ] **C.** Line 3 prints the average absolute difference between `y_val_reg` and the constant prediction `y_train_reg.mean()`, in the units of `sale_price`.
- [ ] **D.** Line 1 prints `mean_absolute_error` by default because `DummyRegressor` is a baseline.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `DummyRegressor.score(X, y)` computes R², matching `r2_score(y_val_reg, y_pred_reg)` identically.
- **Option B (Correct):** With `strategy="mean"`, `.predict()` outputs the constant training target mean for every row of `X_val_reg`.
- **Option C (Correct):** `mean_absolute_error(y_val_reg, y_pred_reg)` computes `(1/n) ∑ |y_true - y_pred|` in `sale_price` units.
- **Option D (Incorrect):** Scikit-Learn regressors' `.score()` method always returns R², not MAE.

</details>

---

### 80. Question

Look at the notebook's first 5 rows of `customers.csv` displayed by `df.head()` in cell 3:

```rust
   customer_id  age  monthly_spend  support_tickets  tenure_months  churned
0         1001   25           20.5                5              3        1
1         1002   45           80.0                0             28        0
2         1003   35           40.2                3             11        1
3         1004   50           95.5                0             36        0
4         1005   23           15.0                6              2        1
```

And cell 5 executes:
```python
X = df.drop(columns=['customer_id', "churned"])
y = df['churned']
```

Which statement accurately describes `X.iloc[2]` and `y.iloc[2]`?

- [ ] **A.** `X.iloc[2]` contains `[35, 40.2, 3, 11]` (for `age`, `monthly_spend`, `support_tickets`, `tenure_months`), and `y.iloc[2]` is `1`.
- [ ] **B.** `X.iloc[2]` contains `[1003, 35, 40.2, 3, 11]`, and `y.iloc[2]` is `1`.
- [ ] **C.** `X.iloc[2]` contains `[45, 80.0, 0, 28]`, and `y.iloc[2]` is `0`.
- [ ] **D.** `X.iloc[2]` contains `[35, 40.2, 3, 11, 1]`, and `y.iloc[2]` is `1003`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Row index `2` corresponds to `customer_id=1003`. After dropping `customer_id` and `churned`, `X` retains `[age, monthly_spend, support_tickets, tenure_months]` = `[35, 40.2, 3, 11]`, and `y` (`churned`) at index `2` is `1`.
- **Option B (Incorrect):** `customer_id` (`1003`) was dropped from `X`.
- **Option C (Incorrect):** Those are row index `1` values (`iloc[1]`), not `iloc[2]` (0-indexed).
- **Option D (Incorrect):** `churned` was dropped from `X`, and `y` is `df['churned']`, not `customer_id`.

</details>

---

### 81. Question

Examine the following snippet intended to compute `f1_score` on a multi-class classification validation set (`loyalty_tier` with classes `"Bronze"`, `"Silver"`, `"Gold"`):

```python
from sklearn.metrics import accuracy_score, f1_score

y_pred_clf = model.predict(X_val)
acc = accuracy_score(y_val, y_pred_clf)
f1 = f1_score(y_val, y_pred_clf)
```

What issue arises on the last line when `y_val` has 3 classes (`"Bronze"`, `"Silver"`, `"Gold"`) instead of 2?

- [ ] **A.** `f1_score` defaults to `average="binary"` and raises a `ValueError` on multi-class targets unless an averaging scheme such as `average="weighted"` (used in `Pre-Read.md`) is passed.
- [ ] **B.** `accuracy_score` cannot handle string labels like `"Bronze"`, so the previous line crashes first.
- [ ] **C.** `f1_score` switches automatically to `r2_score` when more than 2 classes exist.
- [ ] **D.** `f1_score` drops `"Gold"` rows silently and scores only `"Bronze"` vs. `"Silver"`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In Scikit-Learn, `f1_score` defaults to `average="binary"`. For targets with 3+ classes, you must specify a multi-class averaging strategy such as `average="weighted"`, which is why `Pre-Read.md` Section F writes `f1_score(y_val, y_pred_clf, average="weighted")`.
- **Option B (Incorrect):** `accuracy_score` handles multi-class string labels directly without error.
- **Option C (Incorrect):** `f1_score` never switches to `r2_score`.
- **Option D (Incorrect):** Scikit-Learn raises a `ValueError` rather than silently dropping a class.

</details>

---

### 82. Question

Look at cell 15 of `ML Workflow & Problem Framing.ipynb`:

```python
train_test_split(X, y, test_size=0.2)[2]
```
Output:
```rust
25    1
4     1
14    0
...
11    1
19    1
Name: churned, dtype: int64
```

Why are the left-hand indices (`25, 4, 14, ..., 11, 19`) non-sequential instead of `0, 1, 2, ..., 23`?

- [ ] **A.** Because `train_test_split` shuffles rows randomly by default before splitting and preserves each row's original DataFrame/Series index.
- [ ] **B.** Because `customers.csv` only had 24 valid rows and deleted indices `1, 2, 3`.
- [ ] **C.** Because `stratify=y` sorted all `1`s before all `0`s.
- [ ] **D.** Because Pandas resets all indices to prime numbers during `read_csv`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `train_test_split` shuffles rows randomly (`shuffle=True` by default) and keeps the original Pandas index labels on the resulting slices (`y_train` here), which is also why `X_train.index` in cells 18–24 reflects the shuffled row IDs.
- **Option B (Incorrect):** `customers.csv` has 30 rows indexed `0` through `29`.
- **Option C (Incorrect):** Cell 15 did not pass `stratify=y`, and the output shows `1`s and `0`s mixed (`1, 1, 0, 0, ...`).
- **Option D (Incorrect):** `read_csv` assigns sequential `0..29` indices.

</details>

---

### 83. Question

Inspect the following code block, where an engineer attempts to evaluate cross-validation:

```python
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.linear_model import LogisticRegression

X_train_full, X_test, y_train_full, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

model = LogisticRegression(max_iter=1000)
scores = cross_val_score(model, X, y, cv=5)
```

What subtle data-hygiene bug exists in the last line?

- [ ] **A.** `cross_val_score` was passed the full `(X, y)` instead of `(X_train_full, y_train_full)`, meaning `X_test` rows leaked into model evaluation/selection during cross-validation.
- [ ] **B.** `LogisticRegression` must be fit via `model.fit(X_test, y_test)` before passing `model` to `cross_val_score`.
- [ ] **C.** `cv=5` cannot be combined with `stratify=y` earlier in the script.
- [ ] **D.** `max_iter=1000` forces `cross_val_score` to run 1,000 folds instead of 5.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Notice `Pre-Read.md` Section E passes `(X_train_full, y_train_full)` to `cross_val_score`—never the full `(X, y)`—so that `X_test, y_test` stay completely untouched until final evaluation.
- **Option B (Incorrect):** `cross_val_score` clones and fits the estimator internally on each fold; you should never fit on `X_test`.
- **Option C (Incorrect):** Stratified splitting before CV on `X_train_full` is standard and compatible.
- **Option D (Incorrect):** `max_iter=1000` limits solver iterations inside `LogisticRegression`, not the number of CV folds.

</details>

---

### 84. Question

Consider this code snippet written by a student for a regression task:

```python
from sklearn.dummy import DummyRegressor
from sklearn.metrics import mean_absolute_error

baseline_reg = DummyRegressor(strategy="mean")
baseline_reg.fit(X_train_reg, y_train_reg)

y_pred = baseline_reg.predict(X_val_reg)
print(mean_absolute_error(y_pred, y_val_reg))
```

Which statements accurately describe what happens when this snippet executes? Select every correct statement.

- [ ] **A.** `baseline_reg` predicts the mean of `y_train_reg` for every sample in `X_val_reg`.
- [ ] **B.** Because MAE (`|a - b|`) is symmetric in its two arguments, `mean_absolute_error(y_pred, y_val_reg)` returns the exact same number as `mean_absolute_error(y_val_reg, y_pred)` (though `(y_true, y_pred)` is the standard convention).
- [ ] **C.** `baseline_reg.fit` will crash if `X_train_reg` has 4 columns instead of 1.
- [ ] **D.** If `y_train_reg = [100, 200, 300]` and `y_val_reg = [150, 250]`, `y_pred` will be `[200.0, 200.0]` and MAE will be `50.0`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** `DummyRegressor(strategy="mean")` learns `mean(y_train_reg)` during `.fit()` and predicts that constant for all rows of `X_val_reg`.
- **Option B (Correct):** Absolute error `|y_true - y_pred|` equals `|y_pred - y_true|`, so the numeric MAE is identical (while `r2_score`, by contrast, is NOT symmetric).
- **Option C (Incorrect):** `DummyRegressor` accepts any number of feature columns in `X_train_reg`.
- **Option D (Correct):** Mean of `[100, 200, 300]` is `200.0`. On `[150, 250]`, errors are `|150 - 200| = 50` and `|250 - 200| = 50`, giving MAE = `(50 + 50) / 2 = 50.0`.

</details>

---

### 85. Question

Suppose a developer changes the `DummyClassifier` call from `Pre-Read.md` Section D as follows:

```python
baseline_clf = DummyClassifier(strategy="most_frequent")
baseline_clf.fit(X_train, y_train)
preds = baseline_clf.predict(X_val)
```

If `y_train` contains 72 zeros (`0`) and 48 ones (`1`), while `y_val` contains 20 zeros (`0`) and 20 ones (`1`):

What will `preds` contain, and what will `baseline_clf.score(X_val, y_val)` return?

- [ ] **A.** `preds` will contain forty `0`s, and `.score(X_val, y_val)` will return `0.50`.
- [ ] **B.** `preds` will contain twenty-four `0`s and sixteen `1`s, and `.score(X_val, y_val)` will return `0.60`.
- [ ] **C.** `preds` will contain forty `1`s, and `.score(X_val, y_val)` will return `0.50`.
- [ ] **D.** `preds` will contain forty `0`s, and `.score(X_val, y_val)` will return `0.60`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In `y_train`, `0` (72 count) is more frequent than `1` (48 count), so `DummyClassifier(strategy="most_frequent")` predicts `0` for all 40 rows of `X_val`. On `y_val` (20 zeros, 20 ones), predicting `0` gets `20 / 40 = 0.50` accuracy.
- **Option B (Incorrect):** `strategy="most_frequent"` always outputs a single constant class, never a 60/40 mix.
- **Option C (Incorrect):** `0` is the majority class in `y_train`, not `1`.
- **Option D (Incorrect):** `0.60` is the training majority proportion (`72 / 120`), whereas `.score(X_val, y_val)` evaluates on `y_val` (`20 / 40 = 0.50`).

</details>

---

### 86. Question

Look closely at notebook cell 9 vs. cell 11 in `ML Workflow & Problem Framing.ipynb`:

```python
# Cell 9
len((train_test_split(X, y, test_size=0.2)))

# Cell 11
train_test_split(X, y, test_size=0.2)[0].shape
```

Why does indexing `[0]`, `[1]`, `[2]`, `[3]` on `train_test_split(X, y, test_size=0.2)` work directly, and why could calling `train_test_split` four separate times without `random_state` cause a subtle mismatch if used to build a model?

- [ ] **A.** Because `train_test_split` returns a 4-element `list`, indexing works directly; however, calling `train_test_split` separately four times without `random_state` reshuffles the data differently each time, so `res_a[0]` (`X_train`) and `res_b[2]` (`y_train`) would come from different random row subsets!
- [ ] **B.** Indexing `[0]` raises an `IndexError` because `train_test_split` only returns 2 elements when `stratify` is omitted.
- [ ] **C.** Calling `train_test_split` without `random_state` always returns the exact same split across cells in one notebook.
- [ ] **D.** Index `[0]` is `y_train` and index `[2]` is `X_train`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In the notebook, cells 11–16 inspect shapes on separate calls purely for demonstration, whereas cell 17 unpacks a *single* call (`X_train, X_test, y_train, y_test = train_test_split(...)`). Without `random_state`, separate calls draw different random rows (proven in cells 18–20), so pairing `[0]` from one call with `[2]` from another would misalign features and labels!
- **Option B (Incorrect):** `train_test_split` always returns 4 elements (`[X_train, X_test, y_train, y_test]`).
- **Option C (Incorrect):** Cells 18–20 explicitly prove that repeated calls without `random_state` produce different splits.
- **Option D (Incorrect):** `[0]` is `X_train` (shape `(24, 4)`) and `[2]` is `y_train` (shape `(24,)`).

</details>

---

### 87. Question

Inspect the following code trying to frame a 3-way split on `customers.csv` (30 rows: 15 class `1`, 15 class `0`):

```python
X_train_full, X_test, y_train_full, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)
X_train, X_val, y_train, y_val = train_test_split(
    X_train_full, y_train_full, test_size=0.25, random_state=42, stratify=y
)
```

Why does the second `train_test_split` call raise a `ValueError`?

- [ ] **A.** Because `stratify=y` passes the original 30-row `y` Series instead of `y_train_full` (which has 24 rows), causing a length mismatch between `X_train_full` (24 rows) and `stratify` (30 rows).
- [ ] **B.** Because `test_size=0.25` cannot divide 24 rows cleanly.
- [ ] **C.** Because `random_state=42` cannot be reused in two consecutive `train_test_split` calls.
- [ ] **D.** Because `train_test_split` can only be called once per Python session.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** On the second split, the arrays being split are `(X_train_full, y_train_full)` of length `24`, so `stratify` must be `stratify=y_train_full`—passing `stratify=y` (length `30`) triggers a shape/length mismatch `ValueError`.
- **Option B (Incorrect):** `0.25 × 24 = 6` divides cleanly!
- **Option C (Incorrect):** Reusing `random_state=42` across splits is completely valid (and done in `Pre-Read.md` Section C).
- **Option D (Incorrect):** `train_test_split` can be called as many times as needed.

</details>

---

### 88. Question

An analyst runs `ML Workflow & Problem Framing.ipynb` cells 25–28:
- In cells 25–26 (using `stratify=y`), `y_train.value_counts()` shows `1: 12, 0: 12` and `y_test.value_counts()` shows `1: 3, 0: 3`.
- In cells 27–28 (`X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)`), `y_train.value_counts()` shows `1: 13, 0: 11`.

What must `y_test.value_counts()` have been immediately after cell 27?

- [ ] **A.** `1: 3, 0: 3`
- [ ] **B.** `1: 2, 0: 4`
- [ ] **C.** `1: 4, 0: 2`
- [ ] **D.** `1: 1, 0: 5`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Total `1`s would be `13 + 3 = 16`, exceeding the 15 `1`s in `df['churned']`.
- **Option B (Correct):** The full dataset has 15 class `1` and 15 class `0`. Since `y_train` received `13` ones and `11` zeros, `y_test` must hold the remaining `15 - 13 = 2` ones and `15 - 11 = 4` zeros.
- **Option C (Incorrect):** `13 + 4 = 17` ones, impossible when the dataset only has 15 ones.
- **Option D (Incorrect):** `13 + 1 = 14` ones, missing one class-`1` row.

</details>

---

### 89. Question

Inspect the following code block attempting to evaluate a regression model and a classification model:

```python
from sklearn.metrics import mean_absolute_error, r2_score, accuracy_score, f1_score

# Suppose y_true = [100.0, 200.0, 300.0] and y_pred = [110.0, 190.0, 310.0]
print(mean_absolute_error(y_true, y_pred))
print(r2_score(y_true, y_pred))
```

Which statements about the outputs are correct? Select every correct statement.

- [ ] **A.** `mean_absolute_error(y_true, y_pred)` prints `10.0`.
- [ ] **B.** Each individual residual has absolute error `|100 - 110| = 10`, `|200 - 190| = 10`, `|300 - 310| = 10`.
- [ ] **C.** `r2_score(y_true, y_pred)` is close to `1.0` (`0.985`), showing nearly all variance is explained.
- [ ] **D.** `accuracy_score(y_true, y_pred)` would return `1.0` here because every prediction is within `10.0` of the true value.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `(10 + 10 + 10) / 3 = 10.0`.
- **Option B (Correct):** Every prediction differs from its true value by exactly `10.0`.
- **Option C (Correct):** Mean of `y_true` is `200`, TSS = `(-100)² + 0² + 100² = 20,000`, RSS = `10² + 10² + 10² = 300`, so `R² = 1 - 300/20,000 = 0.985`.
- **Option D (Incorrect):** `accuracy_score` checks exact equality (and rejects continuous floats in Scikit-Learn); zero predictions exactly equal `y_true`, and continuous values cannot be scored with `accuracy_score`.

</details>

---

### 90. Question

An analyst runs `df = pd.read_csv("/content/customers (1).csv")` in Google Colab (notebook cell 2) and wants to verify the dataset shape and class distribution before splitting.

Which Pandas commands from the session materials inspect the first rows and target class counts? Select every correct statement.

- [ ] **A.** `df.head()` displays the first 5 rows of `df`.
- [ ] **B.** `df["churned"].value_counts()` displays the count of each unique label in `churned` (`1: 15`, `0: 15`).
- [ ] **C.** `df.drop(columns=['customer_id', 'churned'])` removes both `customer_id` and `churned` when forming `X`.
- [ ] **D.** `df.train_test_split(test_size=0.2)` is a built-in Pandas DataFrame method that splits `df` directly.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Notebook cell 3 calls `df.head()` and shows indices `0`–`4`.
- **Option B (Correct):** Notebook cell 4 calls `df["churned"].value_counts()` and prints `1: 15, 0: 15`.
- **Option C (Correct):** Notebook cell 5 uses `df.drop(columns=['customer_id', "churned"])` to create `X`.
- **Option D (Incorrect):** `train_test_split` is a function imported from `sklearn.model_selection`, not a method on a Pandas DataFrame.

</details>

---

### 91. Question

A student writes:

```python
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score

model = LogisticRegression(max_iter=1000)
scores = cross_val_score(model, X_train_full, y_train_full, cv=5)
```

Suppose `scores` evaluates to `array([0.80, 0.85, 0.75, 0.80, 0.90])`.

What does `scores.mean()` evaluate to, and has `model` been fitted on `X_train_full` after `cross_val_score` finishes?

- [ ] **A.** `scores.mean()` is `0.82`, and `model` itself remains unfitted because `cross_val_score` clones `model` internally for each fold.
- [ ] **B.** `scores.mean()` is `0.82`, and `model` is automatically fitted on 100% of `X_train_full` and `X_test`.
- [ ] **C.** `scores.mean()` is `0.80`, and `model` is fitted only on fold 5.
- [ ] **D.** `scores.mean()` raises an `AttributeError` because `scores` is a Python `list`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `(0.80 + 0.85 + 0.75 + 0.80 + 0.90) / 5 = 4.10 / 5 = 0.82`. Moreover, `cross_val_score` clones the passed estimator for each fold so the original `model` variable remains unfitted until you explicitly call `model.fit(X_train_full, y_train_full)`.
- **Option B (Incorrect):** `cross_val_score` never fits the passed `model` object in-place, nor does it touch `X_test`.
- **Option C (Incorrect):** The mean is `0.82` (median is `0.80`), and `model` is not left fitted on fold 5.
- **Option D (Incorrect):** `cross_val_score` returns a NumPy `ndarray`, which supports `.mean()`.

</details>

---

### 92. Question

Examine the following code where a developer sets up a baseline and a real classifier:

```python
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression

baseline_clf = DummyClassifier(strategy="most_frequent")
baseline_clf.fit(X_train, y_train)

real_clf = LogisticRegression(max_iter=1000)
real_clf.fit(X_train, y_train)

print("Baseline:", baseline_clf.score(X_val, y_val))
print("Real:", real_clf.score(X_val, y_val))
```

Which statements accurately interpret possible outcomes of these two print statements? Select every correct statement.

- [ ] **A.** Both `.score(X_val, y_val)` calls evaluate accuracy on the exact same held-out validation split `(X_val, y_val)`.
- [ ] **B.** If `Baseline` prints `0.85` and `Real` prints `0.86`, the real model barely cleared the baseline, signaling that features, framing, or data need a closer look.
- [ ] **C.** If `Baseline` prints `0.50` and `Real` prints `0.88`, the real model beats the dummy floor by a meaningful margin (+38 percentage points).
- [ ] **D.** `DummyClassifier` cannot use the same `(X_train, y_train)` split as `LogisticRegression`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Both baselines and real models should be evaluated on the exact same validation set for a fair comparison.
- **Option B (Correct):** Pre-Read Section D explicitly cites 85% accuracy as an example where skipping a baseline hides whether the model barely beat guessing.
- **Option C (Correct):** A jump from `0.50` to `0.88` demonstrates substantial signal learned beyond the majority class.
- **Option D (Incorrect):** Both estimators must be trained on the same `(X_train, y_train)` split to compare them fairly.

</details>

---

### 93. Question

Look at the following snippet for separating features and target on a housing DataFrame `df` with columns `['listing_id', 'sqft', 'bedrooms', 'neighborhood_score', 'sale_price']`:

```python
X = df.drop(columns=['listing_id', 'sale_price'])
y = df['sale_price']
```

If `df` has 500 rows, what are the types and shapes of `X` and `y`?

- [ ] **A.** `X` is a DataFrame of shape `(500, 3)` and `y` is a Series of shape `(500,)`.
- [ ] **B.** `X` is a DataFrame of shape `(500, 4)` and `y` is a DataFrame of shape `(500, 1)`.
- [ ] **C.** `X` is a Series of shape `(500,)` and `y` is a DataFrame of shape `(500, 3)`.
- [ ] **D.** `X` is a list of shape `(500, 3)` and `y` is a NumPy scalar.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Dropping 2 columns (`listing_id` and `sale_price`) from 5 columns leaves 3 feature columns in DataFrame `X` -> `(500, 3)`, while selecting single column `df['sale_price']` returns a 1D Pandas Series `y` -> `(500,)`.
- **Option B (Incorrect):** `X` has 3 columns (not 4), and `df['sale_price']` returns a 1D Series `(500,)`, not `(500, 1)`.
- **Option C (Incorrect):** This reverses `X` and `y`.
- **Option D (Incorrect):** `df.drop(...)` returns a DataFrame and `df['...']` returns a Series.

</details>

---

### 94. Question

A developer inspects the output of `train_test_split` in two scenarios:
- Scenario 1: `X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=1, stratify=y)`
- Scenario 2: `X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=1)`

Which statement accurately describes the difference between Scenario 1 and Scenario 2?

- [ ] **A.** Both scenarios are reproducible across repeated runs because `random_state=1` is set, but only Scenario 1 guarantees preserving `y`'s class ratio in both train and test splits.
- [ ] **B.** Scenario 1 is non-reproducible because `stratify=y` overrides `random_state=1`.
- [ ] **C.** Scenario 2 guarantees exact class ratios because `random_state=1` performs stratification automatically.
- [ ] **D.** Scenario 1 drops `y` from the returned tuple and only returns `[X_train, X_test]`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `random_state=1` makes both splits deterministic across runs, while `stratify=y` specifically enforces proportional class representation across `y_train` and `y_test`.
- **Option B (Incorrect):** `stratify=y` and `random_state=1` work together cleanly, as shown in notebook cell 29.
- **Option C (Incorrect):** `random_state` freezes randomness; it does not stratify class proportions.
- **Option D (Incorrect):** `train_test_split` always returns 4 elements `[X_train, X_test, y_train, y_test]`.

</details>

---

### 95. Question

An analyst checks `Pre-Read.md` Section D & F and runs:

```python
from sklearn.dummy import DummyRegressor
from sklearn.metrics import mean_absolute_error, r2_score

baseline_reg = DummyRegressor(strategy="mean")
baseline_reg.fit(X_train_reg, y_train_reg)
y_pred_reg = baseline_reg.predict(X_val_reg)
```

Suppose `y_train_reg` has mean `250000.0` and `y_val_reg` happens to have the exact same mean `250000.0`, with values `[200000.0, 250000.0, 300000.0]`.

What do `r2_score(y_val_reg, y_pred_reg)` and `mean_absolute_error(y_val_reg, y_pred_reg)` return?

- [ ] **A.** `r2_score = 0.0` and `mean_absolute_error = 33333.33` (approx.)
- [ ] **B.** `r2_score = 1.0` and `mean_absolute_error = 0.0`
- [ ] **C.** `r2_score = 0.5` and `mean_absolute_error = 50000.0`
- [ ] **D.** `r2_score = -1.0` and `mean_absolute_error = 100000.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Predicting the exact validation mean (`250000.0`) yields `RSS = TSS`, so `R² = 1 - TSS/TSS = 0.0`. The absolute errors are `|200000-250000| = 50000`, `|250000-250000| = 0`, `|300000-250000| = 50000`, so `MAE = 100000 / 3 ≈ 33333.33`.
- **Option B (Incorrect):** `R² = 1.0` and `MAE = 0.0` only occur if predictions match every true value perfectly.
- **Option C (Incorrect):** Predicting a constant equal to the validation mean always yields `R² = 0.0`, not `0.5`.
- **Option D (Incorrect):** `R²` would only be negative if `y_pred` differed from `y_val_reg.mean()`.

</details>

---

### 96. Question

Look at the imports used across `Pre-Read.md` and `ML Workflow & Problem Framing.ipynb`.

Which import statements match the exact Scikit-Learn submodules taught in this session? Select every correct statement.

- [ ] **A.** `from sklearn.model_selection import train_test_split, cross_val_score`
- [ ] **B.** `from sklearn.dummy import DummyClassifier, DummyRegressor`
- [ ] **C.** `from sklearn.metrics import mean_absolute_error, r2_score, accuracy_score, f1_score`
- [ ] **D.** `from sklearn.metrics import train_test_split`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Both `train_test_split` and `cross_val_score` live in `sklearn.model_selection`.
- **Option B (Correct):** Both `DummyClassifier` and `DummyRegressor` live in `sklearn.dummy`.
- **Option C (Correct):** All four evaluation functions live in `sklearn.metrics`.
- **Option D (Incorrect):** `train_test_split` is in `sklearn.model_selection`, not `sklearn.metrics`.

</details>

---

### 97. Question

A developer runs `train_test_split` on `X` (30 rows, 4 columns) and `y` (30 rows) using `test_size=6` (passing an integer instead of a float `0.2`).

In Scikit-Learn, how does `test_size=6` behave compared to `test_size=0.2` on a 30-row dataset?

- [ ] **A.** Both assign 6 rows to `X_test` and 24 rows to `X_train` (`0.2 × 30 = 6`).
- [ ] **B.** `test_size=6` raises an error because `test_size` cannot exceed `1.0`.
- [ ] **C.** `test_size=6` assigns 6% (2 rows) to `X_test`.
- [ ] **D.** `test_size=6` creates 6 cross-validation folds instead of a train-test split.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In Scikit-Learn's `train_test_split`, a float in `(0.0, 1.0)` specifies the *proportion* of the dataset, whereas an `int` specifies the *exact number of rows* in the test split—on 30 rows, `0.2 × 30 = 6`, so both produce 6 test rows and 24 training rows.
- **Option B (Incorrect):** Integers represent absolute sample counts and are valid whenever `1 <= test_size < n_samples`.
- **Option C (Incorrect):** An integer `6` means 6 rows, not 6%.
- **Option D (Incorrect):** `train_test_split` always creates one train-test partition, never CV folds.

</details>

---

### 98. Question

An analyst runs the following code on a balanced 30-row `customers.csv` dataset:

```python
X = df.drop(columns=['customer_id', 'churned'])
y = df['churned']
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)
```

Then the analyst accidentally drops `y` and tries to check `X_train.shape` vs `X_test.shape` and `y_train.ndim` vs `X_train.ndim`.

What exact values do `X_train.ndim`, `y_train.ndim`, `X_train.shape[1]`, and `len(X_train) + len(X_test)` evaluate to?

- [ ] **A.** `2`, `1`, `4`, and `30`
- [ ] **B.** `2`, `2`, `6`, and `24`
- [ ] **C.** `1`, `1`, `4`, and `30`
- [ ] **D.** `2`, `1`, `5`, and `30`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `X_train` is a 2D DataFrame (`ndim == 2`) with 4 feature columns (`shape == (24, 4)`), `y_train` is a 1D Series (`ndim == 1`, `shape == (24,)`), and `len(X_train) + len(X_test) = 24 + 6 = 30`.
- **Option B (Incorrect):** `y_train` is 1D, `X_train` has 4 columns (not 6), and the combined row count is 30.
- **Option C (Incorrect):** `X_train` is 2D (`ndim == 2`), not 1D.
- **Option D (Incorrect):** Both `customer_id` and `churned` were dropped from the 6 original columns, leaving 4 columns, not 5.

</details>

---

### 99. Question

A student tries to run `cross_val_score` on `customers.csv` using `cv=5` on the training set `(X_train, y_train)` (24 rows: 12 class `1`, 12 class `0`), and then separately on the test set `(X_test, y_test)` (6 rows: 3 class `1`, 3 class `0`) with `cv=5`.

What happens when `cross_val_score(..., X_test, y_test, cv=5)` is called on `(X_test, y_test)` with only 3 samples per class?

- [ ] **A.** First, running CV on `X_test` defeats the holdout purpose of `X_test`; second, for classifiers `cross_val_score(..., cv=5)` uses stratified k-fold by default and raises a `ValueError` because `n_splits=5` exceeds the 3 samples in each class!
- [ ] **B.** `cross_val_score` automatically doubles the size of `X_test` from 6 to 12 rows so 5 folds succeed.
- [ ] **C.** `cross_val_score` converts `LogisticRegression` into `DummyRegressor` when fewer than 5 samples per class exist.
- [ ] **D.** `cross_val_score` succeeds cleanly by leaving two folds completely empty.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Two issues occur: conceptually, CV must be run on `X_train_full` (never on `X_test`), and technically, Scikit-Learn uses `StratifiedKFold` for classifiers under `cv=5`, which requires at least 5 samples in the smallest class (`3 < 5` raises `ValueError: n_splits=5 cannot be greater than the number of members in each class`).
- **Option B (Incorrect):** Scikit-Learn never fabricates rows to satisfy `cv=5`.
- **Option C (Incorrect):** `cross_val_score` never swaps estimators.
- **Option D (Incorrect):** Empty folds are not permitted in stratified CV.

</details>

---

### 100. Question

Review this complete workflow script modeled on `Pre-Read.md` Sections C–F:

```python
X_train_full, X_test, y_train_full, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)
baseline = DummyClassifier(strategy="most_frequent")
baseline_scores = cross_val_score(baseline, X_train_full, y_train_full, cv=5)

model = LogisticRegression(max_iter=1000)
model_scores = cross_val_score(model, X_train_full, y_train_full, cv=5)

if model_scores.mean() > baseline_scores.mean():
    model.fit(X_train_full, y_train_full)
    final_preds = model.predict(X_test)
    print("Final Test Accuracy:", accuracy_score(y_test, final_preds))
    print("Final Test F1:", f1_score(y_test, final_preds, average="weighted"))
```

Which statements accurately explain why this script represents sound ML workflow practice? Select every correct statement.

- [ ] **A.** `X_test` and `y_test` are held out upfront and touched only once at the very end after model comparison finishes.
- [ ] **B.** Both the dummy baseline and the candidate model are evaluated using 5-fold CV on the exact same `X_train_full, y_train_full` data.
- [ ] **C.** Because `cross_val_score` leaves `model` unfitted, `model.fit(X_train_full, y_train_full)` is called explicitly before predicting on `X_test`.
- [ ] **D.** Both accuracy and weighted F1 are computed on `(y_test, final_preds)` to match classification framing.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** Strict holdout discipline is preserved: `X_test` is never touched during `cross_val_score`.
- **Option B (Correct):** Comparing `model_scores.mean()` against `baseline_scores.mean()` on the same folds ensures a fair baseline check.
- **Option C (Correct):** `cross_val_score` clones estimators internally, so fitting on `X_train_full, y_train_full` is required before calling `model.predict(X_test)`.
- **Option D (Correct):** Computing both `accuracy_score` and `f1_score(..., average="weighted")` follows Section F's classification metric guidance.

</details>

---
### 101. Question

A customer analytics dataset has `800` rows and `7` columns: `customer_id`, `age`, `income`, `tenure_months`, `support_tickets`, `monthly_spend`, and `churned`. An analyst drops `customer_id` and `churned` to construct `X`, assigns `y = df["churned"]`, and calls `train_test_split(X, y, test_size=0.25, random_state=42)`.

What are the exact shapes of `X_train`, `X_test`, `y_train`, and `y_test`?

- [ ] **A.** `(600, 5)`, `(200, 5)`, `(600,)`, `(200,)`
- [ ] **B.** `(600, 6)`, `(200, 6)`, `(600,)`, `(200,)`
- [ ] **C.** `(640, 5)`, `(160, 5)`, `(640, 1)`, `(160, 1)`
- [ ] **D.** `(200, 5)`, `(600, 5)`, `(200,)`, `(600,)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Dropping 2 columns (`customer_id`, `churned`) from 7 columns leaves `5` feature columns in `X`. With `test_size=0.25`, `0.25 × 800 = 200` test rows and `800 - 200 = 600` training rows, while `y_train` and `y_test` are 1D Series: `(600,)` and `(200,)`.
- **Option B (Incorrect):** Leaving `6` columns would mean `customer_id` (or `churned`) was not dropped.
- **Option C (Incorrect):** `640`/`160` corresponds to `test_size=0.2`, not `0.25`, and `y` is 1D, not 2D.
- **Option D (Incorrect):** This swaps training and test row counts.

</details>

---

### 102. Question

A dataset contains `500` rows with `400` rows labeled `0` and `100` rows labeled `1`. You perform a two-stage stratified split:
1. `X_train_full, X_test, y_train_full, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)`
2. `X_train, X_val, y_train, y_val = train_test_split(X_train_full, y_train_full, test_size=0.25, random_state=42, stratify=y_train_full)`

Which statements accurately report the exact class counts across the three resulting splits? Select every correct statement.

- [ ] **A.** `y_test` has `100` total rows: `80` of class `0` and `20` of class `1`.
- [ ] **B.** `y_val` has `100` total rows: `80` of class `0` and `20` of class `1`.
- [ ] **C.** `y_train` has `300` total rows: `240` of class `0` and `60` of class `1`.
- [ ] **D.** Every split maintains a `4:1` (`80%` / `20%`) ratio of class `0` to class `1`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** `20%` of `500` is `100` rows (`80%` of `100` = `80` zeros; `20%` of `100` = `20` ones).
- **Option B (Correct):** `y_train_full` has `400` rows (`320` zeros, `80` ones). Taking `test_size=0.25` gives `100` rows (`80` zeros, `20` ones).
- **Option C (Correct):** The remaining `75%` of `400` leaves `300` rows in `y_train` (`240` zeros, `60` ones).
- **Option D (Correct):** `240/60 = 80/20 = 4/1`, preserving the original `400/100` ratio across all three subsets.

</details>

---

### 103. Question

A supervised dataset has `1,500` labeled rows. An analyst runs the two-stage `train_test_split` from `Pre-Read.md` Section C: first `test_size=0.2`, then `test_size=0.25` on `X_train_full`.

How many rows end up in the final `X_train` split? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `900`

#### Explanations:
1. First split (`test_size=0.2`): `X_test` receives `0.20 × 1,500 = 300` rows, leaving `1,500 - 300 = 1,200` rows in `X_train_full`.
2. Second split (`test_size=0.25` on `X_train_full`): `X_val` receives `0.25 × 1,200 = 300` rows, leaving `1,200 - 300 = 900` rows in `X_train` (`60%` of `1,500`).

</details>

---

### 104. Question

Consider a binary classifier evaluated on `200` validation samples (`180` negative `0`, `20` positive `1`). A `DummyClassifier(strategy="most_frequent")` predicts `0` for every row, while a candidate `LogisticRegression` model predicts `175` negatives correctly, mislabels `5` negatives as positive, predicts `15` positives correctly, and misses `5` positives.

Which quantitative comparisons between the baseline and `LogisticRegression` are correct? Select every correct statement.

- [ ] **A.** `DummyClassifier` achieves `90%` (`0.90`) validation accuracy (`180 / 200`).
- [ ] **B.** `LogisticRegression` achieves `95%` (`0.95`) validation accuracy (`(175 + 15) / 200`).
- [ ] **C.** `DummyClassifier` detects `0` out of `20` positive cases (`0%` positive detection), whereas `LogisticRegression` detects `15` out of `20` (`75%`).
- [ ] **D.** `LogisticRegression` achieves only `85%` accuracy because it made `5` false positive errors.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Predicting `0` everywhere gets all `180` negatives right and all `20` positives wrong: `180 / 200 = 0.90`.
- **Option B (Correct):** Total correct predictions = `175 + 15 = 190` out of `200` -> `190 / 200 = 0.95`.
- **Option C (Correct):** `DummyClassifier` never predicts `1` (`0/20`), whereas `LogisticRegression` catches `15/20 = 75%` of positives.
- **Option D (Incorrect):** Total errors = `5 + 5 = 10` out of `200`, so error rate is `5%` and accuracy is `95%`, not `85%`.

</details>

---

### 105. Question

A fraud dataset contains `2,500` transactions where `88%` are legitimate (`0`) and `12%` are fraudulent (`1`). You split the data using `train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)`.

How many fraudulent (`1`) transactions will be present in `y_test`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `60`

#### Explanations:
1. Total fraudulent transactions in the full dataset: `0.12 × 2,500 = 300`.
2. `test_size=0.2` puts `20%` of the dataset into `y_test` (`0.20 × 2,500 = 500` rows total).
3. With `stratify=y`, `12%` of the `500` test rows are fraudulent: `0.12 × 500 = 60` (equivalently, `20%` of `300 = 60`).

</details>

---

### 106. Question

An analyst runs `cross_val_score(model, X_train_full, y_train_full, cv=5)` on `X_train_full` containing `1,000` rows.

Which counts accurately describe how `X_train_full` is partitioned across the 5 cross-validation runs? Select every correct statement.

- [ ] **A.** Each fold contains `200` rows (`1,000 / 5`).
- [ ] **B.** In each of the 5 iterations, the model is trained on `800` rows and evaluated on `200` rows.
- [ ] **C.** Across all 5 iterations combined, each individual row is evaluated in a validation fold once and included in a training fold `4` times.
- [ ] **D.** The total number of training row-evaluations across all 5 folds is `1,000`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `1,000 / 5 = 200` rows per fold.
- **Option B (Correct):** Each run trains on 4 folds (`4 × 200 = 800` rows) and validates on 1 fold (`200` rows).
- **Option C (Correct):** Every row is validated `1` time and trained on `5 - 1 = 4` times.
- **Option D (Incorrect):** `1,000` is the total number of *validation* row-evaluations (`5 × 200`), whereas training row-evaluations total `5 × 800 = 4,000`.

</details>

---

### 107. Question

A dataset of `4,000` rows is first split with `test_size=0.2` to hold out `X_test`, leaving `X_train_full`. Next, `cross_val_score(model, X_train_full, y_train_full, cv=5)` is executed on `X_train_full`.

During each of the 5 cross-validation iterations, how many rows are used to train the model? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `2560`

#### Explanations:
1. Holding out `20%` (`0.2 × 4,000 = 800` rows) leaves `X_train_full` with `4,000 - 800 = 3,200` rows.
2. Splitting `3,200` rows into `5` folds puts `3,200 / 5 = 640` rows per fold.
3. In each iteration of 5-fold CV, `4` folds are used for training: `4 × 640 = 2,560` rows.

</details>

---

### 108. Question

An insurance analytics team predicts annual repair cost in dollars on `4` validation homes with true values `y_val = [1000, 1500, 2000, 3500]`.
- `DummyRegressor(strategy="mean")` was fit on `y_train` whose mean is `$2,000`.
- Candidate Model M predicts `[1100, 1400, 2200, 3300]`.

Which statements accurately compare the MAE of `DummyRegressor` vs. Candidate Model M on `y_val`? Select every correct statement.

- [ ] **A.** `DummyRegressor` incurs absolute errors `[1000, 500, 0, 1500]`, giving `MAE = $750`.
- [ ] **B.** Candidate Model M incurs absolute errors `[100, 100, 200, 200]`, giving `MAE = $150`.
- [ ] **C.** Candidate Model M reduces MAE by `$600` (an `80%` error reduction relative to the baseline).
- [ ] **D.** `DummyRegressor` achieves `MAE = $0` because `$2,000` equals the mean of `[1000, 1500, 2000, 3500]`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `|1000-2000|=1000`, `|1500-2000|=500`, `|2000-2000|=0`, `|3500-2000|=1500`; sum = `3,000`, `3,000 / 4 = 750`.
- **Option B (Correct):** `|1000-1100|=100`, `|1500-1400|=100`, `|2000-2200|=200`, `|3500-3300|=200`; sum = `600`, `600 / 4 = 150`.
- **Option C (Correct):** `$750 - $150 = $600` reduction; `600 / 750 = 0.80` (`80%` lower MAE).
- **Option D (Incorrect):** Predicting the mean makes *signed* errors sum to zero, not *absolute* errors; `MAE = $750`.

</details>

---

### 109. Question

A subscription business evaluates a churn classifier using asymmetric error costs from the problem-framing checklist:
- Cost of a False Positive (sending an unnecessary retention discount to a non-churner): `$20`
- Cost of a False Negative (missing a true churner who then cancels): `$180`

On a `500`-customer validation set, two decision thresholds yield:
- Threshold A: `30 FP`, `10 FN`
- Threshold B: `50 FP`, `5 FN`

Which threshold produces the lower total business error cost, and by how much?

- [ ] **A.** Threshold B is cheaper by `$500` (`$1,900` vs. `$2,400`).
- [ ] **B.** Threshold A is cheaper by `$500` (`$2,400` vs. `$1,900`).
- [ ] **C.** Both thresholds have the exact same cost (`$2,400`) because both make `40`–`55` total errors.
- [ ] **D.** Threshold A is cheaper because `30 + 10 = 40` total errors is smaller than `50 + 5 = 55` total errors.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):**
  - Threshold A cost: `(30 × $20) + (10 × $180) = $600 + $1,800 = $2,400`.
  - Threshold B cost: `(50 × $20) + (5 × $180) = $1,000 + $900 = $1,900`.
  - Threshold B saves `$2,400 - $1,900 = $500` despite making more total raw errors (`55` vs. `40`).
- **Option B (Incorrect):** Threshold B (`$1,900`) is cheaper than Threshold A (`$2,400`), not more expensive.
- **Option C (Incorrect):** Cost depends on weighted FP and FN costs, not unweighted error counts.
- **Option D (Incorrect):** Counting raw errors ignores the `9:1` (`$180` vs `$20`) cost asymmetry highlighted in the framing checklist.

</details>

---

### 110. Question

A `DummyRegressor(strategy="mean")` is fit on `y_train = [100, 140, 180, 220]` and then evaluated on `y_val = [130, 160, 210, 220]`.

What is the `mean_absolute_error` of `DummyRegressor` on `y_val`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `35`

#### Explanations:
1. Training mean learned by `DummyRegressor`: `(100 + 140 + 180 + 220) / 4 = 640 / 4 = 160`.
2. Predicted vector on `y_val`: `[160, 160, 160, 160]`.
3. Absolute errors on `y_val`: `|130 - 160| = 30`, `|160 - 160| = 0`, `|210 - 160| = 50`, `|220 - 160| = 60`.
4. `MAE = (30 + 0 + 50 + 60) / 4 = 140 / 4 = 35`.

</details>

---

### 111. Question

A dataset has `60` rows in `customers.csv` (`30` churned `1`, `30` non-churned `0`), with `6` columns (`customer_id`, `age`, `monthly_spend`, `support_tickets`, `tenure_months`, `churned`). After dropping `customer_id` and `churned` into `X`, you split with `test_size=0.2` and `stratify=y`, then run `cross_val_score(model, X_train, y_train, cv=3)`.

Which numbers accurately describe this pipeline? Select every correct statement.

- [ ] **A.** `X_train` has shape `(48, 4)` and `X_test` has shape `(12, 4)`.
- [ ] **B.** `y_train` has `24` ones and `24` zeros; `y_test` has `6` ones and `6` zeros.
- [ ] **C.** During `cross_val_score(..., cv=3)` on `(X_train, y_train)`, each fold contains `16` rows (`8` ones and `8` zeros), and each iteration trains on `32` rows.
- [ ] **D.** `cross_val_score` returns an array of `12` scores.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `0.8 × 60 = 48` train rows, `0.2 × 60 = 12` test rows, and `6 - 2 = 4` feature columns.
- **Option B (Correct):** Stratification preserves the 50/50 split: `24/24` in `y_train` and `6/6` in `y_test`.
- **Option C (Correct):** `48 / 3 = 16` rows per fold (`8` ones, `8` zeros via stratified CV), training on `2` folds (`32` rows) and validating on `1` fold (`16` rows).
- **Option D (Incorrect):** `cv=3` returns `3` scores (one per fold), not `12`.

</details>

---

### 112. Question

A payment processor evaluates a fraud classifier on `500` validation transactions. The model produces `12` false positives (each manual review costs `$15`) and `4` false negatives (each missed fraud transaction loses `$250`).

What is the total dollar error cost across these validation predictions? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `1180`

#### Explanations:
1. False-positive cost: `12 × $15 = $180`.
2. False-negative cost: `4 × $250 = $1,000`.
3. Total error cost: `$180 + $1,000 = $1,180`.

</details>

---

### 113. Question

An analyst compares two models on the same validation set of `100` imbalanced records (`92` class `0`, `8` class `1`):
- Model 1 (`DummyClassifier(strategy="most_frequent")`): predicts `0` for all `100` records.
- Model 2: predicts `0` for `95` records (including `4` actual `1`s) and predicts `1` for `5` records (of which `4` are actual `1`s and `1` is actually `0`).

Which accuracy scores correspond to Model 1 and Model 2?

- [ ] **A.** Model 1 accuracy = `0.92`; Model 2 accuracy = `0.95`
- [ ] **B.** Model 1 accuracy = `0.92`; Model 2 accuracy = `0.92`
- [ ] **C.** Model 1 accuracy = `0.50`; Model 2 accuracy = `0.95`
- [ ] **D.** Model 1 accuracy = `0.92`; Model 2 accuracy = `0.96`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Model 1 gets all `92` zeros right and `0` ones right (`92 / 100 = 0.92`). Model 2 makes `4` false negatives and `1` false positive (`5` total errors), getting `100 - 5 = 95` right (`95 / 100 = 0.95`).
- **Option B (Incorrect):** Model 2 correctly flags `4` out of `8` positives while only making `1` false positive, improving total correct predictions from `92` to `95`.
- **Option C (Incorrect):** Model 1 predicts `0` on a `92/8` split, scoring `0.92`, not `0.50`.
- **Option D (Incorrect):** Total errors for Model 2 are `4 + 1 = 5`, so accuracy is `0.95`, not `0.96`.

</details>

---

### 114. Question

A data science team has `3` datasets:
- Dataset P: `600` rows, `10` columns (1 `record_id`, 8 features, 1 regression target `price`), split `80/20`.
- Dataset Q: `900` rows, `6` columns (1 `user_id`, 4 features, 1 binary target `churned`), split `60/20/20`.
- Dataset R: `450` rows, `5` columns (all 5 are behavioral features, no label column), used for clustering.

Which statements about feature shapes and workflows are correct? Select every correct statement.

- [ ] **A.** For Dataset P, `X_train` has shape `(480, 8)` and `X_test` has shape `(120, 8)`.
- [ ] **B.** For Dataset Q, `X_train` has shape `(540, 4)`, `X_val` has shape `(180, 4)`, and `X_test` has shape `(180, 4)`.
- [ ] **C.** For Dataset R, there is no `y` target variable, so `DummyClassifier` and `stratify=y` do not apply.
- [ ] **D.** For Dataset P, `DummyClassifier(strategy="most_frequent")` should be used as the baseline.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Dropping `record_id` and `price` leaves `8` features; `0.8 × 600 = 480` train, `0.2 × 600 = 120` test.
- **Option B (Correct):** Dropping `user_id` and `churned` leaves `4` features; `60/20/20` of `900` is `540 / 180 / 180`.
- **Option C (Correct):** Dataset R is unsupervised clustering with no `y` label.
- **Option D (Incorrect):** Dataset P has a continuous regression target `price`, so `DummyRegressor(strategy="mean")` is the baseline.

</details>

---

### 115. Question

On `X_train_full, y_train_full`, a team evaluates `4` candidate classifiers plus `1` `DummyClassifier` baseline, running `cross_val_score(..., cv=10)` for each of the `5` estimators.

How many total model fits are executed across all `cross_val_score` calls combined? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `50`

#### Explanations:
1. Each `cross_val_score(..., cv=10)` call fits and evaluates the estimator `10` times (once per fold).
2. With `4 + 1 = 5` estimators evaluated using `cv=10`, total model fits = `5 × 10 = 50`.

</details>

---

### 116. Question

An analyst runs `cross_val_score(LogisticRegression(max_iter=1000), X_train_full, y_train_full, cv=5)` and gets fold accuracies `[0.78, 0.84, 0.80, 0.82, 0.86]`, while `DummyClassifier` on the same folds averages `0.62`. After checking CV, the analyst fits `LogisticRegression(max_iter=1000)` on `(X_train_full, y_train_full)` and evaluates on `(X_test, y_test)`.

Which statements about these numbers and steps are accurate? Select every correct statement.

- [ ] **A.** The mean 5-fold CV accuracy of `LogisticRegression` is `0.82`.
- [ ] **B.** `LogisticRegression` beats the `0.62` dummy baseline by `+0.20` (`20` percentage points), confirming genuine pattern learning.
- [ ] **C.** Because `X_test` was never inspected during CV, evaluating `model.score(X_test, y_test)` once at the end provides an honest final estimate.
- [ ] **D.** The analyst must average `scores` together with `model.score(X_test, y_test)` to produce `X_train` accuracy.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `(0.78 + 0.84 + 0.80 + 0.82 + 0.86) / 5 = 4.10 / 5 = 0.82`.
- **Option B (Correct):** `0.82 - 0.62 = 0.20`, a meaningful improvement over the baseline.
- **Option C (Correct):** Keeping `X_test` untouched until the single final check preserves test-set integrity.
- **Option D (Incorrect):** You never average CV validation scores with the final holdout test score.

</details>

---

### 117. Question

For a regression validation set with `y_val = [10, 20, 30, 40]`, a model produces predictions `y_pred = [12, 18, 32, 38]`. Recall that `R² = 1 - ∑(y_i - ŷ_i)² / ∑(y_i - ȳ)²`.

What is the exact `r2_score(y_val, y_pred)`? (Enter a number rounded to 3 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `0.968`

#### Explanations:
1. Mean of `y_val`: `ȳ = (10 + 20 + 30 + 40) / 4 = 25`.
2. Total Sum of Squares (`TSS`): `(10 - 25)² + (20 - 25)² + (30 - 25)² + (40 - 25)² = 225 + 25 + 25 + 225 = 500`.
3. Residual Sum of Squares (`RSS`): `(10 - 12)² + (20 - 18)² + (30 - 32)² + (40 - 38)² = 4 + 4 + 4 + 4 = 16`.
4. `R² = 1 - (16 / 500) = 1 - 0.032 = 0.968`.

</details>

---

### 118. Question

A bank has `10,000` mortgage records (`9,500` repaid `0`, `500` defaulted `1`). The team runs a stratified 80/20 split into `X_train_full` and `X_test`, and then evaluates `cross_val_score(..., cv=5)` on `X_train_full, y_train_full`.

How many defaulted (`1`) loans are in `X_test`, and how many defaulted (`1`) loans are in each validation fold during 5-fold CV on `X_train_full`?

- [ ] **A.** `100` defaults in `X_test`, and `80` defaults in each validation fold of `X_train_full`
- [ ] **B.** `500` defaults in `X_test`, and `100` defaults in each validation fold of `X_train_full`
- [ ] **C.** `100` defaults in `X_test`, and `100` defaults in each validation fold of `X_train_full`
- [ ] **D.** `200` defaults in `X_test`, and `60` defaults in each validation fold of `X_train_full`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `20%` of `500` defaults go to `X_test` (`0.20 × 500 = 100`), leaving `400` defaults in `X_train_full`. Stratified 5-fold CV on `X_train_full` places `400 / 5 = 80` defaults into each of the 5 folds.
- **Option B (Incorrect):** `X_test` cannot receive all `500` defaults under `stratify=y`.
- **Option C (Incorrect):** Each CV fold gets `400 / 5 = 80` defaults, not `100`.
- **Option D (Incorrect):** `0.20 × 500 = 100`, not `200`.

</details>

---

### 119. Question

Two teammates frame a delivery-time prediction problem (`delivery_minutes`) on `200` validation orders. Suppose `DummyRegressor(strategy="mean")` achieves `MAE = 12.0` minutes and `R² = 0.00`.
- Model Alpha achieves `MAE = 11.8` minutes and `R² = 0.01`.
- Model Beta achieves `MAE = 4.5` minutes and `R² = 0.81`.

Which conclusions align with `Pre-Read.md` Sections D and F? Select every correct statement.

- [ ] **A.** Model Alpha barely improves over `DummyRegressor` (`0.2` min MAE difference, `0.01` R²), so it has not cleared the baseline meaningfully.
- [ ] **B.** Model Beta reduces average prediction error from `12.0` minutes to `4.5` minutes and explains `81%` of variance in `delivery_minutes`.
- [ ] **C.** MAE (`12.0`, `11.8`, `4.5`) is expressed in minutes, matching the target variable's units.
- [ ] **D.** Model Alpha has higher accuracy than Model Beta because `11.8 > 4.5`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `11.8` vs. `12.0` MAE (`0.01` vs. `0.00` R²) is negligible, failing Section D's requirement to beat the baseline by a meaningful margin.
- **Option B (Correct):** Lower MAE (`4.5` vs `12.0`) and high R² (`0.81`) show strong predictive learning.
- **Option C (Correct):** Section F confirms MAE is measured in the target's units (minutes).
- **Option D (Incorrect):** Lower MAE means smaller error (better), not worse!

</details>

---

### 120. Question

From `Pre-Read.md` Practice Exercise 5: a loan default dataset has `1,000` applications where only `3%` (`30` applications) defaulted (`1`) and `97%` (`970` applications) did not default (`0`). Suppose a `DummyClassifier(strategy="most_frequent")` predicts `0` for every application.

What accuracy percentage (`0` to `100`) does `DummyClassifier` achieve on this dataset? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `97`

#### Explanations:
1. The most frequent class is `0` ("no default"), accounting for `970` of `1,000` rows.
2. Predicting `0` for all `1,000` applications gives `970` correct predictions and `30` incorrect predictions.
3. Accuracy = `970 / 1,000 = 0.97` = `97%`.

</details>

---

### 121. Question

Review this pipeline applied to a `customers` table of `120` rows (`60` churned, `60` retained) with `6` columns (`customer_id`, `age`, `monthly_spend`, `support_tickets`, `tenure_months`, `churned`):

```python
X = df.drop(columns=['customer_id', 'churned'])
y = df['churned']
X_train_full, X_test, y_train_full, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y
)
X_train, X_val, y_train, y_val = train_test_split(
    X_train_full, y_train_full, test_size=1/3, random_state=42, stratify=y_train_full
)
```

What are the exact row counts and class splits of `X_train`, `X_val`, and `X_test`?

- [ ] **A.** `X_train`: `60` rows (`30`/`30`), `X_val`: `30` rows (`15`/`15`), `X_test`: `30` rows (`15`/`15`)
- [ ] **B.** `X_train`: `80` rows (`40`/`40`), `X_val`: `20` rows (`10`/`10`), `X_test`: `20` rows (`10`/`10`)
- [ ] **C.** `X_train`: `60` rows (`30`/`30`), `X_val`: `20` rows (`10`/`10`), `X_test`: `40` rows (`20`/`20`)
- [ ] **D.** `X_train`: `45` rows (`23`/`22`), `X_val`: `45` rows (`22`/`23`), `X_test`: `30` rows (`15`/`15`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** First split holds out `0.25 × 120 = 30` rows in `X_test` (`15` ones, `15` zeros), leaving `90` rows in `X_train_full` (`45` ones, `45` zeros). Second split takes `(1/3) × 90 = 30` rows for `X_val` (`15` ones, `15` zeros), leaving `60` rows in `X_train` (`30` ones, `30` zeros). Notice this creates a `50% / 25% / 25%` overall split.
- **Option B (Incorrect):** `test_size=0.25` gives `30` test rows, not `20`.
- **Option C (Incorrect):** `0.25 × 120 = 30`, not `40`.
- **Option D (Incorrect):** `(1/3) × 90 = 30`, not `45`.

</details>

---

### 122. Question

A dataset has `1,200` rows and `9` columns (`record_id`, `7` predictive features, and `1` target column `target`). You drop `record_id` and `target` to build `X`, then run `train_test_split(X, y, test_size=0.25, random_state=42)`.

How many total scalar cells (rows × columns) are in the resulting `X_train` DataFrame? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `6300`

#### Explanations:
1. Feature columns in `X`: `9 - 2 = 7` columns.
2. Training rows with `test_size=0.25`: `0.75 × 1,200 = 900` rows.
3. Total cells in `X_train`: `900 × 7 = 6,300`.

</details>

---

### 123. Question

An analytics team reviews a complete end-to-end project checklist combining `Pre-Read.md`, `Notes.md`, and `ML Workflow & Problem Framing.ipynb`.

Which statements accurately synthesize the order and invariants of the ML workflow taught in this session? Select every correct statement.

- [ ] **A.** Problem framing (decision, target variable, problem type, error cost asymmetry) comes *before* splitting or training any model.
- [ ] **B.** Identifier columns such as `customer_id` are dropped from `X`, while the target column is separated into `y`.
- [ ] **C.** `train_test_split` with `random_state` and (for classification) `stratify=y` is performed before fitting any baseline or candidate model, keeping `X_test` strictly untouched until final evaluation.
- [ ] **D.** Evaluating a `DummyClassifier` / `DummyRegressor` baseline and comparing candidates via `cross_val_score` on `X_train_full` precedes reporting the final problem-matched metric (`MAE`/`R²` or `accuracy`/`F1`) on `X_test`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** All three documents stress completing problem framing before touching data splits or models.
- **Option B (Correct):** Dropping `customer_id` and separating `y` is demonstrated in both `Notes.md` and the notebook.
- **Option C (Correct):** Reproducible, stratified splitting before modeling keeps `X_test` clean for final evaluation.
- **Option D (Correct):** Baseline check -> `cross_val_score` model comparison -> single final test evaluation with problem-matched metrics is the exact Section C–F workflow.

</details>

---

### 124. Question

Executing `scores = cross_val_score(model, X_train_full, y_train_full, cv=5)` yields fold scores `[0.76, 0.80, 0.82, 0.78, 0.84]`.

What is `scores.mean()` expressed as a percentage (`0` to `100`)? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `80`

#### Explanations:
1. Sum of the 5 fold scores: `0.76 + 0.80 + 0.82 + 0.78 + 0.84 = 4.00`.
2. Mean score: `4.00 / 5 = 0.80`.
3. Expressed as a percentage: `0.80 × 100 = 80%` (`80`).

</details>

---

### 125. Question

Suppose a student applies the workflow incorrectly in four different ways across four mini-projects:
1. Uses `X_test` repeatedly to choose between `LogisticRegression` and a baseline.
2. Uses `accuracy_score` as the sole success metric on a dataset with `99%` class `0` and `1%` class `1`.
3. Passes `X` including `customer_id` into a classifier.
4. Attempts unsupervised clustering to detect fraud when no `is_fraud` label exists, assuming the smaller cluster automatically means "fraud."

Which diagnoses correctly identify the flaws in these four mini-projects? Select every correct statement.

- [ ] **A.** Project 1 invalidates the test set by turning `X_test` into a de facto validation set.
- [ ] **B.** Project 2 hides failure on the `1%` minority class behind a trivial `99%` majority-class accuracy floor.
- [ ] **C.** Project 3 leaks a non-predictive unique identifier into the feature matrix.
- [ ] **D.** Project 4 ignores that clustering cannot verify what discovered groups mean—the smaller cluster might group transactions by city or another unrelated factor rather than fraud.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** Section C warns that touching `X_test` for model selection destroys its independence.
- **Option B (Correct):** Section F warns that raw accuracy on a 99/1 split hides total failure on the minority class.
- **Option C (Correct):** `Notes.md` warns to drop unique identifiers like `customer_id` because they carry no generalizable signal.
- **Option D (Correct):** `Notes.md` explicitly warns that unsupervised clustering cannot guarantee a group reflects fraud rather than an unrelated pattern like transaction city.

</details>

---
