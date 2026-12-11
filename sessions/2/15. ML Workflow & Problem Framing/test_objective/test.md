### 1. Question

A store manager reviews a year of monthly paint sales and notices that sales climb sharply every year in the weeks around festival season and drop off in other months. A new analyst on the team wants to understand what "machine learning" means, as the first step of the broader machine learning workflow, using this same sales pattern as an example.

Which statement best describes what machine learning is, based on this scenario?

### Options

- [ ] A system randomly guesses future sales figures without checking any past records, similar to reading a horoscope.
- [x] **A system learns recurring patterns from historical data and uses them to predict a future outcome, such as anticipating festival-season sales.** _(Correct Answer)_
- [ ] A system needs a person to manually write an if-else rule for every possible sales figure before it can output anything.
- [ ] A system works only by sorting historical sales records alphabetically so a human can read them more quickly.

### Answer Explanation

- **A:** Wrong — machine learning is explicitly the opposite of unfounded guesswork; it depends on structured historical evidence, not chance, so "randomly guesses" misdescribes it entirely.
- **B (Correct):** Correct — machine learning is pattern matching grounded in data and mathematics: a model is trained on historical records that already contain a pattern (like higher sales near festival season) and learns to recognize that pattern well enough to apply it to new, unseen periods.
- **C:** Wrong — a model does not require a human to hand-write every possible outcome as an explicit rule; it learns the pattern directly from the data instead.
- **D:** Wrong — alphabetical sorting has nothing to do with pattern recognition or prediction; it is not what a trained model does with historical data.

---

### 2. Question

An analytics team has two datasets. Dataset 1 contains past loan applications with a column marking whether each loan later defaulted (yes/no). Dataset 2 contains customer purchase histories with no column indicating any predefined category or outcome — the team simply wants to see whether natural groupings emerge among customers.

Which type of learning should the team use for Dataset 2?

### Options

- [x] **Unsupervised learning, specifically clustering, because Dataset 2 has no label column for the model to learn from.** _(Correct Answer)_
- [ ] Supervised learning, because the "defaulted" column from Dataset 1 can be reused to label Dataset 2.
- [ ] Supervised classification, because purchase histories always contain a hidden numeric target column.
- [ ] Supervised regression, because grouping customers by purchase pattern is equivalent to predicting a continuous number.

### Answer Explanation

- **A (Correct):** Correct — unsupervised learning is used when there is no label column, and clustering is the technique that groups data points based on patterns the model detects on its own, without being told in advance what the groups represent, which matches Dataset 2 exactly.
- **B:** Wrong — a label column from a completely different dataset (loan defaults) cannot be borrowed to label an unrelated dataset (purchase histories); supervised learning requires the target to already be known and present in that same historical data.
- **C:** Wrong — classification requires a labeled, finite set of categories to learn from, which Dataset 2 does not have.
- **D:** Wrong — regression requires a known continuous target variable to predict, and grouping customers with no predefined labels is a clustering task, not a numeric prediction task. Even though clustering can group Dataset 2's customers on its own, it only reveals that groups with shared patterns exist — it does not confirm what those groups mean (for example, whether a group actually represents high-value customers rather than customers from the same region). Supervised learning is still needed whenever the team wants a verified category rather than an unverified grouping.

---

### 3. Question

A logistics company is building two separate models. Model 1 predicts the exact number of hours a delivery truck will take to complete its route (a continuous value such as 3.5, 4.2, or 6.8 hours). Model 2 predicts whether a package will arrive "on time" or "delayed" — only two possible outcomes.

Which pairing of problem types is correct for Model 1 and Model 2?

### Options

- [ ] Model 1 is classification and Model 2 is regression, since predicting hours involves more categories than delay status.
- [ ] Both Model 1 and Model 2 are regression models, since both are trained on the same historical delivery data source.
- [x] **Model 1 is regression and Model 2 is classification, since Model 1's target is a continuous number of hours taken.** _(Correct Answer)_
- [ ] Both Model 1 and Model 2 are clustering models, because neither dataset has been explicitly labeled by any person.

### Answer Explanation

- **A:** Wrong — this reverses the correct mapping and is wrong on its stated reasoning too: "more categories" is not how regression versus classification is decided; continuity of the target is.
- **B:** Wrong — Model 2's target is categorical, not continuous, so it cannot be regression.
- **C (Correct):** Correct — regression applies when the target variable is a numerical, continuous value (Model 1's delivery hours, which can take any value across a range), while classification applies when the target is categorical with a finite number of possible classes (Model 2's on-time/delayed outcome, which has exactly two categories).
- **D:** Wrong — both models have a known target column drawn from historical outcomes (hours taken, on-time/delayed), which makes them supervised problems, not unsupervised clustering.

---

### 4. Question

A product analytics team is scoping four modeling projects:

- Project 1: Predict a customer's exact monthly electricity bill in dollars.
- Project 2: Predict whether an uploaded image contains a defect or is defect-free.
- Project 3: Predict whether a job applicant will be "hired," "rejected," or "waitlisted."
- Project 4: Group website visitors into behavioral segments with no predefined categories.

Which projects are classification problems?

### Options

- [x] **Project 2** _(Correct Answer)_
- [ ] Project 1
- [x] **Project 3** _(Correct Answer)_
- [ ] Project 4

### Answer Explanation

- **A (Correct):** Correct — Project 2's target (defect or defect-free) is a categorical value with a finite, countable set of outcomes, which is the defining trait of classification.
- **B:** Wrong — Project 1's target is an exact dollar amount, a continuous, theoretically infinite-range value, which makes it a regression problem, not classification.
- **C (Correct):** Correct — Project 3's target ("hired," "rejected," "waitlisted") is still a finite, countable set of categories, so it is classification even though there are more than two classes.
- **D:** Wrong — Project 4 groups visitors with no predefined categories, meaning there is no label column at all, which makes it a clustering (unsupervised) problem rather than classification.

---

### 5. Question

A product manager at a subscription streaming company wants to predict which subscribers will cancel next month. She has historical records showing each subscriber's login frequency, plan type, and whether they cancelled last month (recorded in a column called "cancelled," yes/no). If a subscriber is flagged as likely to cancel, the company plans to offer them a retention discount.

Which of these is the target variable in this problem?

### Options

- [ ] The subscriber's login frequency, one behavioral signal used as an input feature for this prediction.
- [ ] The subscriber's plan type, another input feature describing which subscription tier the person is on.
- [ ] The discount amount the company offers to subscribers flagged as likely to cancel, decided after a prediction is made.
- [x] **The "cancelled" column, recording whether each subscriber cancelled last month, which is what the model must predict.** _(Correct Answer)_

### Answer Explanation

- **A:** Wrong — login frequency is a feature (an input used to make the prediction), not the quantity being predicted.
- **B:** Wrong — plan type is likewise an input feature describing the subscriber, not the target the model outputs.
- **C:** Wrong — the discount amount is the business decision taken after a prediction is made; it is the resulting action, not the target variable the model learns to predict.
- **D (Correct):** Correct — the target variable is the exact column or quantity the model is trying to predict, and here that is the "cancelled" column, since whether a subscriber cancels is exactly what the model must output. The target variable is one of four connected building blocks every ML problem needs, alongside the data itself, a success metric that measures how well predictions match reality, and the business decision the prediction is meant to drive (here, whether to offer a retention discount).

---

### 6. Question

While working through the data-preparation stage of the machine learning workflow, a junior ML engineer writes a `train_test_split` call without a `random_state` argument and runs the same notebook cell three separate times. Each time, the rows assigned to the training set and the test set come out slightly different, and a teammate's model results are impossible to reproduce.

What should the engineer change to fix this reproducibility problem?

### Options

- [ ] Increase `test_size` to 0.9 so nearly all rows are held out, which makes the split trivially consistent every time.
- [ ] Remove the `stratify` parameter, since stratification is what causes row assignment to change between runs.
- [ ] Re-import pandas before every run so the DataFrame resets back to its original row order each time it runs.
- [x] **Add a fixed `random_state` value, such as `random_state=42`, so the same rows go to train and test each run.** _(Correct Answer)_

### Answer Explanation

- **A:** Wrong — a larger `test_size` does not fix reproducibility; the specific rows chosen would still vary randomly across runs, just among a smaller training set.
- **B:** Wrong — `stratify` controls class-ratio preservation, not run-to-run randomness; removing it would not make the split reproducible and could reintroduce the class-imbalance problem instead.
- **C:** Wrong — re-importing pandas has no effect on the random row assignment performed by `train_test_split`; the DataFrame's row order does not control which rows are randomly selected for each set.
- **D (Correct):** Correct — `random_state` fixes ("freezes") the randomness used when splitting data, so the exact same split is produced every time the code runs; without it, which specific rows land in train versus test is chosen at random on every run.

---

### 7. Question

As part of the data-preparation stage of the machine learning workflow, a data scientist is preparing to split a historical dataset of 1,000 insurance claims for a fraud-classification model. Only 40 of the 1,000 claims are fraudulent (4%) and the remaining 960 are legitimate (96%). The scientist is worried that a plain random 80/20 split could produce a test set with very few or even zero fraud examples, making the evaluation unreliable.

Which train_test_split configuration should the scientist use to avoid this problem?

### Options

- [ ] Set `test_size=0.5` so the test set is as large as possible, which fixes the class imbalance automatically.
- [x] **Set `stratify=y`, where `y` is the fraud/legitimate label column, so both sets preserve the 4%/96% class ratio.** _(Correct Answer)_
- [ ] Set `random_state=None` so the split changes on every run, which averages out the imbalance over time.
- [ ] Drop the fraud column entirely before splitting so the class imbalance no longer affects the split at all.

### Answer Explanation

- **A:** Wrong — simply enlarging the test set does not guarantee proportional representation of the minority class; a plain random split can still be skewed regardless of size.
- **B (Correct):** Correct — stratification preserves the same class ratio in both the training set and the test set, which directly solves the described problem of a random split accidentally producing a test set with almost no fraud examples.
- **C:** Wrong — leaving `random_state` unset only changes which specific rows land in each set on every run; it does nothing to preserve class proportions and does not "average out" anything across a single run.
- **D:** Wrong — dropping the fraud column would remove the target variable entirely, making the classification problem impossible to solve; it does not fix imbalance, it eliminates the task.

---

### 8. Question

A data science team is evaluating a classification model using 5-fold cross-validation on a 25-row dataset. The table below shows which fold was used for testing on each run, and the accuracy obtained on that run's held-out fold:

| Run | Fold used for testing | Rows in test fold | Accuracy on that fold |
| :-- | :-------------------- | :---------------- | :-------------------- |
| 1   | Fold 1                | 5                 | 0.80                  |
| 2   | Fold 2                | 5                 | 0.60                  |
| 3   | Fold 3                | 5                 | 0.90                  |
| 4   | Fold 4                | 5                 | 0.70                  |
| 5   | Fold 5                | 5                 | 0.75                  |

Which of the following statements are correct based on this 5-fold cross-validation setup?

### Options

- [x] **Each row in the 25-row dataset is used for testing exactly once across the five runs of this evaluation.** _(Correct Answer)_
- [ ] In Run 1, Fold 1 is used to train the model while Folds 2, 3, 4, and 5 are held out as the test set for that run.
- [x] **The final cross-validation accuracy reported is the average of the five run accuracies shown, which is 0.75.** _(Correct Answer)_
- [ ] Each row is used for training in all five runs, since every row belongs to some fold used for training at some point.

### Answer Explanation

- **A (Correct):** Correct — in k-fold cross-validation, each fold takes a turn as the test set exactly once across all runs, so every row is used for validation/testing exactly once over the five runs, matching the notes' own 5-fold example where every row is validated exactly once.
- **B:** Wrong — this reverses the roles shown in the table: Fold 1 is the test fold in Run 1, meaning Folds 2–5 are used for training in that run, not the other way around.
- **C (Correct):** Correct — by direct calculation: (0.80 + 0.60 + 0.90 + 0.70 + 0.75) / 5 = 3.75 / 5 = 0.75, and cross-validation's final reported score is exactly this average across all fold runs, giving a more reliable estimate than a single split.
- **D:** Wrong — because each row is held out for testing in exactly one of the five runs, it is used for training in only the other four runs (matching the notes' statement that every row is trained on exactly four times in 5-fold CV), not in all five.

---

### 9. Question

A backend engineer is preparing a 40-row gym-membership dataset for a classification model that predicts whether a member will cancel their membership (cancelled = 1) or not (cancelled = 0). The dataset contains 8 rows with cancelled = 1 and 32 rows with cancelled = 0 — a 20%/80% split. The engineer runs:

```python
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=7, stratify=y
)
```

Which of the following statements about this split are correct?

### Options

- [ ] Re-running this exact code again will produce a different `X_test`, because `random_state=7` fixes predictions, not the split.
- [x] **The test set will contain 10 rows (25% of 40), and the training set will contain the remaining 30 rows.** _(Correct Answer)_
- [ ] Because `stratify=y` is set, the training set will contain exactly 15 rows with `cancelled = 1`, doubling the original count.
- [x] **Because `stratify=y` is set, the test set will contain about 2 rows with `cancelled = 1` and 8 rows with `cancelled = 0`.** _(Correct Answer)_

### Answer Explanation

- **A:** Wrong — this misstates what `random_state` controls: no model is even being trained here, and `random_state` fixes which rows are assigned to train versus test, not any prediction; re-running the exact same code with the same `random_state` reproduces the identical split every time.
- **B (Correct):** Correct — by arithmetic: `test_size=0.25` on 40 rows means the test set holds 25% × 40 = 10 rows, and the remaining 30 rows form the training set.
- **C:** Wrong — the training set holds 30 rows, and preserving the 20%/80% ratio gives roughly 20% × 30 = 6 rows with cancelled = 1, not 15; stratification preserves the original ratio, it never doubles the count of positive cases.
- **D (Correct):** Correct — `stratify=y` preserves the original 20%/80% class ratio in both resulting sets, so the 10-row test set should contain roughly 20% × 10 = 2 rows with cancelled = 1 and 80% × 10 = 8 rows with cancelled = 0.

---

### 10. Question

A VP of Marketing tells a data science team: "Use ML to make our email campaigns better." Before writing any code, the team applies a problem-framing checklist — the first stage of the machine learning workflow — to turn this vague ask into a well-framed, solvable ML problem.

Which of the following are questions the team should ask at this framing stage?

### Options

- [ ] Which cloud provider hosts the production database that stores past campaign performance records?
- [x] **What decision will this prediction drive, and who will act differently as a direct result of it?** _(Correct Answer)_
- [ ] What color scheme should the campaign's marketing emails use to look visually consistent?
- [x] **What is the target variable for this prediction, named as one exact column in the data?** _(Correct Answer)_

### Answer Explanation

- **A:** Wrong — which cloud provider hosts a database is an infrastructure detail with no bearing on framing a vague business ask into an ML problem.
- **B (Correct):** Correct — the first framing question is exactly what decision the prediction will drive and who acts differently as a result; a vague ask like "make campaigns better" only becomes solvable once it is tied to a concrete downstream action.
- **C:** Wrong — email color scheme is a creative/design decision, not part of identifying a target variable, a success metric, or a business decision; it plays no role in the framing checklist.
- **D (Correct):** Correct — naming the exact target-variable column is the second framing question, and every ML problem must have one clearly identified target variable before anything else is built.
