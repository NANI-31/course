# Topic 01: Machine Learning Workflow & Problem Framing
## File 01: Core Technical Interview Questions Catalog

> **Target Audience**: Junior (L3) & Mid-Level (L4) Applied Machine Learning Engineers  
> **Curriculum Alignment**: Grounded in [Session 15: ML Workflow & Problem Framing](file:///d:/Data/Github/course/sessions/.md/2/15.%20ML%20Workflow%20%26%20Problem%20Framing)  
> **Master Specification**: Derived from [ML interview/prompt.md](file:///d:/Data/Github/course/ML%20interview/prompt.md)  
> **Volume Standard**: 50 Primary Questions across 5 Archetypes + 2 Dedicated Follow-ups each (150 Total Questions)  
> **Phase**: Phase 1 (Question Catalog Only — Verified Answer Keys generated in Phase 2 upon review)

---

### Navigation Index
- **Batch 1: Archetype 1 — Conceptual Intuition [Junior] (Questions 01–10)** *(Completed)*
- **Batch 2: Archetype 2 — Scenario & Diagnostic Debugging [Junior / Mid-Level] (Questions 11–20)** *(Completed)*
- **Batch 3: Archetype 3 — Trade-off & Model Selection [Mid-Level] (Questions 21–30)** *(Completed)*
- **Batch 4: Archetype 4 — Scikit-Learn Implementation & Practical Hygiene [Junior / Mid-Level] (Questions 31–40)** *(Completed)*
- **Batch 5: Archetype 5 — Practical Problem Solving & Communication [Junior / Mid-Level] (Questions 41–50)** *(Completed)*

---

## Batch 1: Archetype 1 — Conceptual Intuition [Junior]

---

### Question 01: Heuristic Rule vs. Machine Learning Justification

| Attribute | Specification |
|---|---|
| **Target Level** | Junior |
| **Archetype** | Conceptual Intuition |
| **Taxonomy Category** | Problem Feasibility & Paradigm Selection |

#### Primary Question
When a company has a new business problem (for example, categorizing customer support tickets into 5 departments), how do you decide whether to write a rule-based script (using regular expressions and keyword matching) versus training a machine learning model?

#### Follow-Up Questions
- **Follow-Up 1 (Conceptual Check)**: What are the hidden development, maintenance, and technical debt costs of maintaining an ML model in production compared to a simple deterministic script?
- **Follow-Up 2 (Practical Application)**: If the business currently has only 40 labeled support tickets, why would you strongly recommend starting with a rule-based heuristic rather than immediately training a classifier?

---

### Question 02: Supervised vs. Unsupervised vs. Semi-Supervised Problem Framing

| Attribute | Specification |
|---|---|
| **Target Level** | Junior |
| **Archetype** | Conceptual Intuition |
| **Taxonomy Category** | Learning Paradigm Identification |

#### Primary Question
How do you distinguish between supervised, unsupervised, and semi-supervised machine learning problems in an applied business setting, and how do you determine which paradigm matches a given dataset?

#### Follow-Up Questions
- **Follow-Up 1 (Conceptual Check)**: An e-commerce platform has 2 million user clickstream logs, but none of the sessions are labeled as "fraudulent" or "legitimate". What learning paradigm must you use first, and what are its limitations?
- **Follow-Up 2 (Practical Application)**: If you have 500,000 customer profiles but only 1,000 have been manually labeled with customer lifetime segments, how can you combine unsupervised clustering with supervised learning (semi-supervised workflow) to solve this?

---

### Question 03: Regression vs. Classification Problem Formulation

| Attribute | Specification |
|---|---|
| **Target Level** | Junior |
| **Archetype** | Conceptual Intuition |
| **Taxonomy Category** | Problem Formulation & Output Space |

#### Primary Question
Explain the fundamental difference between formulating an applied business problem as a regression task versus a classification task. What questions about the target variable determine your choice?

#### Follow-Up Questions
- **Follow-Up 1 (Conceptual Check)**: In a food delivery app predicting delivery duration, when would you frame the target as continuous minutes (regression) versus delivery time brackets like "Under 30 mins", "30–45 mins", "Over 45 mins" (classification)? What are the pros and cons of each?
- **Follow-Up 2 (Practical Application)**: If a user satisfaction rating is given on a discrete integer scale of 1 to 5 stars, what problems arise if you treat it naively as standard continuous regression versus multi-class classification?

---

### Question 04: Choosing Evaluation Metrics for Business Goals

| Attribute | Specification |
|---|---|
| **Target Level** | Junior / Mid-Level |
| **Archetype** | Conceptual Intuition |
| **Taxonomy Category** | Metric Selection & Business Alignment |

#### Primary Question
Why is raw classification accuracy often a misleading metric in real-world applications, and how do you choose between Precision, Recall, and F1-Score based on business consequences?

#### Follow-Up Questions
- **Follow-Up 1 (Conceptual Check)**: In an email spam filter versus a medical screening test for an aggressive disease, which error is more dangerous: a False Positive or a False Negative? Which metric (Precision or Recall) does each use-case prioritize?
- **Follow-Up 2 (Practical Application)**: If a bank transaction dataset has 99.5% legitimate transactions and 0.5% fraudulent transactions, what accuracy score would a dummy model achieve by predicting "Legitimate" for every single transaction, and why does that render accuracy useless?

---

### Question 05: Target Leakage and Data Leakage at the Framing Stage

| Attribute | Specification |
|---|---|
| **Target Level** | Junior / Mid-Level |
| **Archetype** | Conceptual Intuition |
| **Taxonomy Category** | Feature Hygiene & Leakage Prevention |

#### Primary Question
What is data leakage (specifically target leakage), and why can it cause a model that scored 99% accuracy during offline training to fail completely when deployed in production?

#### Follow-Up Questions
- **Follow-Up 1 (Conceptual Check)**: Give a concrete example of a feature in a hospital patient readmission dataset that appears highly predictive during training but constitutes target leakage because it would not exist at prediction time.
- **Follow-Up 2 (Practical Application)**: How does verifying the exact timestamp of when a feature is created in the database prevent temporal data leakage when training on historical logs?

---

### Question 06: The Necessity and Role of Baseline Models

| Attribute | Specification |
|---|---|
| **Target Level** | Junior |
| **Archetype** | Conceptual Intuition |
| **Taxonomy Category** | Benchmark Discipline |

#### Primary Question
What is a baseline model in applied machine learning, and why should an engineer always build and evaluate a simple baseline before training complex models like Random Forests or Gradient Boosting?

#### Follow-Up Questions
- **Follow-Up 1 (Conceptual Check)**: What are the standard non-ML baseline heuristics for a tabular regression problem and a binary classification problem in Scikit-Learn (e.g., `DummyRegressor` and `DummyClassifier`)?
- **Follow-Up 2 (Practical Application)**: If a complex machine learning model achieves an RMSE of 14.2 on house price prediction, but a simple heuristic that always predicts the median neighborhood price achieves an RMSE of 14.5, is the complex model justified for production? What factors must you consider?

---

### Question 07: Train, Validation, and Test Split Strategy

| Attribute | Specification |
|---|---|
| **Target Level** | Junior / Mid-Level |
| **Archetype** | Conceptual Intuition |
| **Taxonomy Category** | Data Partitioning & Validation Hygiene |

#### Primary Question
Explain the distinct purpose of the Training set, the Validation set, and the Test set. Why is it considered a critical methodological error to tune hyperparameters directly on the test set?

#### Follow-Up Questions
- **Follow-Up 1 (Conceptual Check)**: What is the risk of "data snooping" or information leakage if an engineer repeatedly evaluates different model configurations on the test set?
- **Follow-Up 2 (Practical Application)**: When predicting future daily retail sales, why is a standard random 80/20 train-test split invalid, and why must you use a time-based (chronological) split instead?

---

### Question 08: Intuition of Underfitting vs. Overfitting (Bias-Variance Tradeoff)

| Attribute | Specification |
|---|---|
| **Target Level** | Junior / Mid-Level |
| **Archetype** | Conceptual Intuition |
| **Taxonomy Category** | Model Diagnostics & Generalization |

#### Primary Question
In intuitive terms without using advanced calculus, what are underfitting and overfitting, and how do you diagnose them by comparing training error against validation error?

#### Follow-Up Questions
- **Follow-Up 1 (Conceptual Check)**: If your training error is 2% and your validation error is 28%, is the model suffering from high bias or high variance? What does this tell you about the model's complexity?
- **Follow-Up 2 (Practical Application)**: If a junior colleague encounters high variance (overfitting) in their model, what are three practical steps they can take with the data or model parameters to reduce the gap?

---

### Question 09: Offline Model Metrics vs. Online Business KPIs

| Attribute | Specification |
|---|---|
| **Target Level** | Junior / Mid-Level |
| **Archetype** | Conceptual Intuition |
| **Taxonomy Category** | Workflow Alignment & Evaluation |

#### Primary Question
Why does an improvement in an offline mathematical metric (such as a higher ROC-AUC or a lower Mean Squared Error) not always guarantee an improvement in actual business outcomes after deployment?

#### Follow-Up Questions
- **Follow-Up 1 (Conceptual Check)**: Explain what an A/B test is in the context of machine learning deployment, and why it is necessary even after obtaining excellent cross-validation scores.
- **Follow-Up 2 (Practical Application)**: If an e-commerce product recommendation model increases offline click prediction accuracy by 5%, but user purchase revenue remains flat in production, what factors could explain this divergence?

---

### Question 10: Handling Class Imbalance at the Workflow Level

| Attribute | Specification |
|---|---|
| **Target Level** | Junior / Mid-Level |
| **Archetype** | Conceptual Intuition |
| **Taxonomy Category** | Data Distribution & Workflow Design |

#### Primary Question
When dealing with an imbalanced dataset (such as 95% non-churn vs. 5% churn), what are the two main strategies to address the imbalance (data-level resampling vs. algorithm-level cost weighting), and how do they work conceptually?

#### Follow-Up Questions
- **Follow-Up 1 (Conceptual Check)**: What is the conceptual difference between Random Undersampling (majority class) and Random Oversampling (minority class), and what is the primary risk of each?
- **Follow-Up 2 (Practical Application)**: Why is it a fatal data leakage error to apply an oversampling technique (like SMOTE or duplicate oversampling) to the entire dataset before performing the train-test split?


---

## Batch 2: Archetype 2 — Scenario & Diagnostic Debugging [Junior / Mid-Level]

---

### Question 11: Debugging a Suspiciously High Metric (The 99% Accuracy Trap)

| Attribute | Specification |
|---|---|
| **Target Level** | Junior / Mid-Level |
| **Archetype** | Scenario & Diagnostic Debugging |
| **Taxonomy Category** | Target Leakage & Diagnostic Forensics |

#### Scenario
A junior engineer trains a customer churn classifier and proudly reports 99.8% test accuracy on their very first attempt using a basic Decision Tree.

#### Primary Question
When a classification or regression model achieves suspiciously high accuracy (>99%) on tabular real-world data on the first iteration, what is your step-by-step diagnostic checklist to investigate whether this performance is genuine or an artifact of a data leakage bug?

#### Follow-Up Questions
- **Follow-Up 1 (Debugging Investigation)**: What specific checks on the feature importance scores, correlation matrix, or decision tree split nodes will reveal if an ID column (e.g., `account_id`) or a post-event feature (e.g., `cancellation_reason_code` or `account_closure_date`) leaked into the training predictors?
- **Follow-Up 2 (Corrective Action)**: If you discover that a proxy of the target variable was accidentally included among the predictors with a slightly different column name (e.g., `is_churned` vs. `churn_label`), what systematic automated audit steps should you add to your data preparation pipeline to catch this before model training?

---

### Question 12: Diagnosing Train-Validation Performance Divergence

| Attribute | Specification |
|---|---|
| **Target Level** | Mid-Level |
| **Archetype** | Scenario & Diagnostic Debugging |
| **Taxonomy Category** | Generalization Failure & Covariate Shift |

#### Scenario
A house price prediction model achieves an R² score of 0.91 on the training set, but its R² collapses to 0.48 on the holdout validation set.

#### Primary Question
How do you systematically distinguish whether this performance collapse is caused by classic algorithmic overfitting (high variance) versus a genuine covariate shift / distribution shift between the training data and validation data?

#### Follow-Up Questions
- **Follow-Up 1 (Debugging Investigation)**: How can you use an "adversarial validation" check (training a simple logistic regression or decision tree classifier to distinguish training samples from validation samples) to diagnose whether distribution shift is present?
- **Follow-Up 2 (Corrective Action)**: If your investigation confirms that the performance drop is due to model overfitting on a small dataset (e.g., 350 rows and 50 features), what are the top three parameter adjustments or preprocessing actions you would test first to reduce variance?

---

### Question 13: Debugging Silent Data Leakage in Preprocessing Pipelines

| Attribute | Specification |
|---|---|
| **Target Level** | Junior / Mid-Level |
| **Archetype** | Scenario & Diagnostic Debugging |
| **Taxonomy Category** | Pipeline Architecture & Preprocessing Leakage |

#### Scenario
An engineer writes a Python script where they compute the global mean and standard deviation of `annual_income` across the entire dataframe and impute missing values across all rows before calling `train_test_split()`.

#### Primary Question
Explain precisely why computing summary statistics across the whole dataset before splitting is a form of data leakage, what subtle consequences it has on the test set evaluation, and how you diagnose if test metrics were artificially optimistic.

#### Follow-Up Questions
- **Follow-Up 1 (Debugging Investigation)**: Why is this form of leakage (fitting scalers or imputers on the entire dataset) substantially more dangerous when the dataset contains extreme outliers or when the target variable is used in categorical target encoding?
- **Follow-Up 2 (Corrective Action)**: How does encapsulating the imputer and scaler inside a Scikit-Learn `Pipeline` object alongside `ColumnTransformer` structurally prevent this bug from ever occurring?

---

### Question 14: Diagnosing Learning Rate & Gradient Descent Convergence Failures

| Attribute | Specification |
|---|---|
| **Target Level** | Junior / Mid-Level |
| **Archetype** | Scenario & Diagnostic Debugging |
| **Taxonomy Category** | Optimization Stability & Numerical Diagnostics |

#### Scenario
While training an iterative linear model using `SGDClassifier` or `SGDRegressor`, the training loss either oscillates erratically between massive numbers and returns `NaN`, or plateaus at a very high loss value without improving across 100 epochs.

#### Primary Question
What are the two most common root causes of numerical instability and non-convergence in gradient-based optimization algorithms, and how do you diagnose each root cause directly from the training loss curve?

#### Follow-Up Questions
- **Follow-Up 1 (Debugging Investigation)**: How do you verify whether missing feature scaling (e.g., one feature ranging from 0 to 1 and another ranging from 10,000 to 1,000,000) is causing the loss surface to become an elongated elliptical ravine, leading to gradient oscillations?
- **Follow-Up 2 (Corrective Action)**: If the training loss immediately returns `NaN` on the very first epoch, what step-by-step diagnostic checks on missing values, infinite values, and learning rate magnitudes (`eta0`) should you perform?

---

### Question 15: Debugging "Model Performs Worse Than Majority Baseline"

| Attribute | Specification |
|---|---|
| **Target Level** | Junior |
| **Archetype** | Scenario & Diagnostic Debugging |
| **Taxonomy Category** | Class Imbalance & Baseline Comparison |

#### Scenario
An engineer trains a binary classification model on an imbalanced fraud dataset (98% legitimate, 2% fraud). The trained model achieves 95% accuracy, which is worse than a naive dummy model that simply predicts "Legitimate" for every transaction (98% accuracy).

#### Primary Question
Why did the trained model achieve a lower accuracy score than the naive baseline, and what diagnostic steps should you take to inspect what the model is actually predicting under the hood?

#### Follow-Up Questions
- **Follow-Up 1 (Debugging Investigation)**: When you inspect the confusion matrix, you discover that the model predicted "Fraud" for 15% of all transactions. What metric trade-off (Precision vs. Recall) was impacted, and what caused the model to aggressively over-predict the minority class?
- **Follow-Up 2 (Corrective Action)**: How do you adjust the classification decision threshold or tune class weights (`class_weight='balanced'`) in Scikit-Learn to calibrate the balance between false alarms and missed fraudulent transactions?

---

### Question 16: Diagnosing Temporal Degradation & Concept Drift

| Attribute | Specification |
|---|---|
| **Target Level** | Mid-Level |
| **Archetype** | Scenario & Diagnostic Debugging |
| **Taxonomy Category** | Model Monitoring & Distribution Drift |

#### Scenario
A retail sales forecasting model deployed six months ago had a Mean Absolute Error (MAE) of 12.0 units upon launch. Monthly production monitoring shows that the MAE has steadily deteriorated: Month 1 = 12.5, Month 3 = 19.0, Month 6 = 32.5, even though the inference pipeline code and input schemas have not changed.

#### Primary Question
What is the fundamental difference between *covariate shift* (data drift) and *concept drift*, and what diagnostic steps do you take to pinpoint which one is responsible for degrading model performance?

#### Follow-Up Questions
- **Follow-Up 1 (Debugging Investigation)**: How do you inspect individual feature distributions over time (e.g., using summary statistics like mean, standard deviation, and missingness rates across monthly data cohorts) to detect drifting features?
- **Follow-Up 2 (Corrective Action)**: If your analysis reveals that the relationship between product pricing and customer demand fundamentally changed due to inflation (concept drift), what model retraining strategy (e.g., sliding window retraining vs. recency-weighted samples) would you implement?

---

### Question 17: Debugging Multicollinearity & Flipped Coefficient Signs

| Attribute | Specification |
|---|---|
| **Target Level** | Junior / Mid-Level |
| **Archetype** | Scenario & Diagnostic Debugging |
| **Taxonomy Category** | Feature Correlation & Interpretability Forensics |

#### Scenario
In an applied linear regression model predicting employee salary, the feature `years_of_experience` has a large negative coefficient (-$11,500), even though raw correlation analysis shows that salary is strongly positively correlated (+0.78) with experience.

#### Primary Question
What underlying data condition causes a linear regression coefficient to flip its expected sign or exhibit wildly erratic values, and how do you diagnose this condition using pairwise correlations and Variance Inflation Factor (VIF)?

#### Follow-Up Questions
- **Follow-Up 1 (Debugging Investigation)**: If the dataset includes both `years_of_experience` and `age` (which are correlated at r = 0.95), why does Ordinary Least Squares (OLS) struggle to assign reliable individual weights to each predictor?
- **Follow-Up 2 (Corrective Action)**: What are three concrete solutions a junior engineer can apply to resolve this issue (e.g., dropping one redundant predictor, engineering an interaction/ratio feature, or applying Ridge regularization)?

---

### Question 18: Diagnosing High Bias (Underfitting) in a Complex Problem

| Attribute | Specification |
|---|---|
| **Target Level** | Junior / Mid-Level |
| **Archetype** | Scenario & Diagnostic Debugging |
| **Taxonomy Category** | Model Capacity & Residual Diagnostics |

#### Scenario
An engineer is predicting daily warehouse delivery times using a simple linear model. Both the training RMSE and validation RMSE are unacceptably high: Training RMSE = 48 minutes, Validation RMSE = 50 minutes, whereas the business requirement demands an error under 15 minutes.

#### Primary Question
What does this narrow gap between a poor training error and a poor validation error diagnose, and why will collecting 100,000 additional training records fail to resolve the problem?

#### Follow-Up Questions
- **Follow-Up 1 (Debugging Investigation)**: How can you inspect a residual plot (plotting predicted values vs. prediction residuals) to diagnose non-linear patterns or heteroscedasticity that the linear model is failing to capture?
- **Follow-Up 2 (Corrective Action)**: What are the two primary paths to fix high bias: feature engineering (adding polynomial terms, domain-specific interactions) or increasing model capacity (switching to a non-linear model like a Decision Tree or Random Forest)?

---

### Question 19: Debugging Information Leakage across Time-Series Folds

| Attribute | Specification |
|---|---|
| **Target Level** | Mid-Level |
| **Archetype** | Scenario & Diagnostic Debugging |
| **Taxonomy Category** | Time-Series Validation & Look-Ahead Bias |

#### Scenario
A team applies standard 5-fold cross-validation with random shuffling (`KFold(shuffle=True)`) to train a daily product demand forecasting model. The cross-validation score is near-perfect (R² = 0.95), but when deployed to predict the upcoming week's live demand, the R² drops sharply to 0.08.

#### Primary Question
Why does random shuffling in cross-validation create catastrophic "look-ahead" data leakage in time-series problems, and how do you diagnose this failure?

#### Follow-Up Questions
- **Follow-Up 1 (Debugging Investigation)**: If an engineered feature is constructed as a rolling 7-day average of historical sales (`sales_last_7_days`), what exact information leaks from the validation fold into the training fold when rows are randomly shuffled?
- **Follow-Up 2 (Corrective Action)**: How does replacing `KFold` with Scikit-Learn's `TimeSeriesSplit` (or expanding walk-forward cross-validation) structurally enforce chronological isolation between training and validation sets?

---

### Question 20: Debugging Pipeline Failures from Unseen Categories at Inference

| Attribute | Specification |
|---|---|
| **Target Level** | Junior / Mid-Level |
| **Archetype** | Scenario & Diagnostic Debugging |
| **Taxonomy Category** | Production Preprocessing & Input Schema Robustness |

#### Scenario
A model trained successfully in a Jupyter notebook throws a runtime exception when tested on a new batch of production data: `ValueError: Found unknown categories ['TX', 'FL'] in column 2 during transform`.

#### Primary Question
Why does standard One-Hot Encoding fail when encountering previously unseen categorical levels at inference time, and how do you configure Scikit-Learn's `OneHotEncoder` to handle novel categories gracefully without crashing?

#### Follow-Up Questions
- **Follow-Up 1 (Debugging Investigation)**: When you configure `OneHotEncoder(handle_unknown='ignore')`, what exact numerical vector does it output for an unseen category, and how does a downstream linear model or decision tree interpret a row where all encoded category flags are zero?
- **Follow-Up 2 (Corrective Action)**: What are the practical trade-offs between grouping rare or low-frequency categories into an `"Other"` category during preprocessing versus relying solely on `handle_unknown='ignore'`?


---

## Batch 3: Archetype 3 — Trade-off & Model Selection [Mid-Level]

---

### Question 21: Linear Models vs. Tree-Based Ensembles on Tabular Data

| Attribute | Specification |
|---|---|
| **Target Level** | Mid-Level |
| **Archetype** | Trade-off & Model Selection |
| **Taxonomy Category** | Model Family Selection & Inductive Biases |

#### Primary Question
When approaching a structured tabular business prediction problem, what specific data characteristics (such as feature interactions, monotonic relationships, dataset scale, and feature types) guide your decision to choose a linear model over a tree-based ensemble (like Random Forest), or vice versa?

#### Follow-Up Questions
- **Follow-Up 1 (Trade-off Analysis)**: How do data preprocessing and feature engineering requirements (e.g., feature scaling, handling skewed distributions, one-hot encoding vs. integer encoding, and outlier clipping) differ fundamentally between linear models and tree-based models?
- **Follow-Up 2 (Practical Application)**: If business stakeholders demand a strict explanation of the exact financial impact of a 1-unit increase in each feature for regulatory compliance, why might you select a linear model even if an ensemble model achieves a slightly higher accuracy score?

---

### Question 22: High-Dimensional Sparse Data vs. Low-Dimensional Dense Data

| Attribute | Specification |
|---|---|
| **Target Level** | Mid-Level |
| **Archetype** | Trade-off & Model Selection |
| **Taxonomy Category** | Data Dimensionality & Computational Efficiency |

#### Primary Question
How does feature dimensionality and sparsity impact algorithm selection? Specifically, why do linear models (such as Logistic Regression with L1/L2 penalties) perform exceptionally well on high-dimensional sparse data (like bag-of-words or one-hot encoded categories), whereas decision trees and ensembles often struggle?

#### Follow-Up Questions
- **Follow-Up 1 (Trade-off Analysis)**: What computational and memory bottlenecks occur when attempting to train a deep decision tree or Random Forest on a sparse matrix with 50,000 columns created by high-cardinality one-hot encoding?
- **Follow-Up 2 (Practical Application)**: When working with a categorical column containing 10,000 distinct values (e.g., postal codes), what are the operational trade-offs between one-hot encoding, target encoding, and frequency encoding?

---

### Question 23: Interpretability vs. Predictive Power Trade-off

| Attribute | Specification |
|---|---|
| **Target Level** | Mid-Level |
| **Archetype** | Trade-off & Model Selection |
| **Taxonomy Category** | Model Governance & Stakeholder Trade-offs |

#### Primary Question
In regulated domains such as healthcare diagnostics or consumer credit underwriting, how do you evaluate the trade-off between an inherently interpretable "glass-box" model (such as Logistic Regression) and a high-capacity "black-box" model (such as an ensemble) when the ensemble yields a modest 2–3% improvement in ROC-AUC?

#### Follow-Up Questions
- **Follow-Up 1 (Trade-off Analysis)**: What are the risks and limitations of relying on post-hoc model explainability techniques (such as permutation importance or partial dependence plots) compared to utilizing an inherently transparent, monotonic model?
- **Follow-Up 2 (Practical Application)**: How would you communicate this trade-off to a product manager who wants to deploy the black-box model based purely on leaderboard metrics without accounting for compliance audits or adverse action notices?

---

### Question 24: Real-Time Streaming Inference vs. Batch Offline Scoring

| Attribute | Specification |
|---|---|
| **Target Level** | Mid-Level |
| **Archetype** | Trade-off & Model Selection |
| **Taxonomy Category** | Deployment Architecture & Serving Constraints |

#### Primary Question
What architectural and operational trade-offs dictate whether a machine learning workflow should be deployed as a synchronous real-time REST API endpoint versus an asynchronous scheduled batch scoring pipeline?

#### Follow-Up Questions
- **Follow-Up 1 (Trade-off Analysis)**: How does the choice between real-time inference and batch scoring dictate feature availability (e.g., pre-aggregated historical features computed in a data warehouse vs. dynamic features computed on-the-fly from incoming request payloads)?
- **Follow-Up 2 (Practical Application)**: If an e-commerce fraud detection system requires transactions to be evaluated within a 50-millisecond SLA at checkout, why might an engineering team deliberately reject a large ensemble model in favor of a compact linear model or a shallow decision tree?

---

### Question 25: Simple Single Model vs. Complex Stacking Ensemble

| Attribute | Specification |
|---|---|
| **Target Level** | Mid-Level |
| **Archetype** | Trade-off & Model Selection |
| **Taxonomy Category** | System Complexity & Technical Debt |

#### Primary Question
In applied production systems, why is a single, well-tuned algorithm (such as a single Random Forest or tuned Logistic Regression) almost universally preferred over a multi-layer stacking or blending ensemble, even when the ensemble achieves a slightly higher cross-validation score?

#### Follow-Up Questions
- **Follow-Up 1 (Trade-off Analysis)**: What compounding failure modes, retraining latencies, and maintenance dependencies are introduced when deploying a stacked ensemble that combines predictions from five distinct model families?
- **Follow-Up 2 (Practical Application)**: Under what specific business conditions (e.g., high-stakes financial trading or high-value algorithmic competitions) would a marginal +0.3% metric lift from an ensemble justify the 5x increase in operational compute and maintenance costs?

---

### Question 26: Training Speed vs. Inference Latency Trade-offs

| Attribute | Specification |
|---|---|
| **Target Level** | Mid-Level |
| **Archetype** | Trade-off & Model Selection |
| **Taxonomy Category** | Computational Complexity & Runtime Economics |

#### Primary Question
Why are "lazy learning" instance-based algorithms like k-Nearest Neighbors (k-NN) rarely chosen for low-latency production applications, and how does the computational complexity of training versus inference compare across k-NN, Linear Regression, and Decision Trees?

#### Follow-Up Questions
- **Follow-Up 1 (Trade-off Analysis)**: For a dataset with 5 million training rows and 100 features, what is the memory footprint and lookup latency challenge when generating predictions using a standard k-NN model without specialized indexing structures?
- **Follow-Up 2 (Practical Application)**: When deploying a model to a resource-constrained edge device (such as a mobile phone or IoT sensor with limited RAM and battery), which model families offer the lightest inference memory footprint and fastest CPU cycle execution?

---

### Question 27: Parametric vs. Non-Parametric Model Selection

| Attribute | Specification |
|---|---|
| **Target Level** | Mid-Level |
| **Archetype** | Trade-off & Model Selection |
| **Taxonomy Category** | Statistical Assumptions & Sample Efficiency |

#### Primary Question
What is the fundamental theoretical difference between parametric models (e.g., Linear/Logistic Regression) and non-parametric models (e.g., k-NN, Decision Trees), and under what dataset size conditions would you choose one over the other?

#### Follow-Up Questions
- **Follow-Up 1 (Trade-off Analysis)**: When historical training data is severely limited (e.g., only 200 samples with 10 features), why do parametric models typically generalize better and exhibit lower risk of overfitting than flexible non-parametric models?
- **Follow-Up 2 (Practical Application)**: When training data scales to millions of observations, how do non-parametric models exploit the vast data volume to capture intricate, non-linear patterns that parametric models are mathematically incapable of representing?

---

### Question 28: Generative vs. Discriminative Classifiers

| Attribute | Specification |
|---|---|
| **Target Level** | Mid-Level |
| **Archetype** | Trade-off & Model Selection |
| **Taxonomy Category** | Probabilistic Modeling & Calibration Trade-offs |

#### Primary Question
Explain the fundamental difference between a discriminative classifier (such as Logistic Regression, which models `P(Y | X)`) and a generative classifier (such as Naive Bayes, which models `P(X, Y)`). In what real-world scenarios is Naive Bayes still an optimal practical choice?

#### Follow-Up Questions
- **Follow-Up 1 (Trade-off Analysis)**: How does Naive Bayes perform relative to Logistic Regression when training data is extremely scarce or when features arrive as an incremental streaming feed requiring instantaneous parameter updates?
- **Follow-Up 2 (Practical Application)**: Why does the conditional feature independence assumption of Naive Bayes cause its predicted class probabilities to be severely overconfident (pushed toward 0.0 or 1.0), even when its rank-ordering accuracy remains acceptable?

---

### Question 29: Feature Selection Methods: Filter vs. Wrapper vs. Embedded

| Attribute | Specification |
|---|---|
| **Target Level** | Mid-Level |
| **Archetype** | Trade-off & Model Selection |
| **Taxonomy Category** | Feature Pruning & Algorithmic Efficiency |

#### Primary Question
Compare the three primary strategies for feature selection: Filter methods (e.g., variance threshold, correlation), Wrapper methods (e.g., Recursive Feature Elimination), and Embedded methods (e.g., Lasso L1 regularization). What are the computational cost, model dependence, and performance trade-offs of each?

#### Follow-Up Questions
- **Follow-Up 1 (Trade-off Analysis)**: Why can simple univariate filter methods (such as Pearson correlation with the target) accidentally discard features that have strong non-linear or interactive relationships with the target variable?
- **Follow-Up 2 (Practical Application)**: On a tabular dataset with 400 features and 10,000 rows, why is Recursive Feature Elimination (RFE) using a Random Forest estimator computationally prohibitive, and how does Lasso (L1) regularization provide a faster embedded alternative?

---

### Question 30: Cost-Sensitive Learning vs. Post-Hoc Threshold Tuning

| Attribute | Specification |
|---|---|
| **Target Level** | Mid-Level |
| **Archetype** | Trade-off & Model Selection |
| **Taxonomy Category** | Decision Policy & Utility Optimization |

#### Primary Question
When a business problem has asymmetric misclassification costs (e.g., a false negative costs 20 times more than a false positive), what are the operational trade-offs between adjusting the decision threshold on predicted probabilities versus retraining the model using algorithm-level class weights (`class_weight='balanced'`)?

#### Follow-Up Questions
- **Follow-Up 1 (Trade-off Analysis)**: Why does post-hoc decision threshold tuning rely heavily on the model producing well-calibrated predicted probabilities, and how can poorly calibrated models (e.g., uncalibrated SVMs or deep trees) mislead threshold selection?
- **Follow-Up 2 (Practical Application)**: In a dynamic operational environment where business costs fluctuate frequently (such as seasonal staffing constraints for fraud investigation teams), why is threshold tuning vastly more agile than retraining models with fixed cost weights?


---

## Batch 4: Archetype 4 — Scikit-Learn Implementation & Practical Hygiene [Junior / Mid-Level]

---

### Question 31: The Difference Between `fit()`, `transform()`, and `fit_transform()`

| Attribute | Specification |
|---|---|
| **Target Level** | Junior |
| **Archetype** | Scikit-Learn Hygiene |
| **Taxonomy Category** | API Mechanics & State Encapsulation |

#### Primary Question
Explain the fundamental difference between `.fit()`, `.transform()`, and `.fit_transform()` in Scikit-Learn transformers. Why must `.fit()` or `.fit_transform()` strictly be called on the training data and never on the test or validation data?

#### Follow-Up Questions
- **Follow-Up 1 (Implementation Check)**: What happens mathematically under the hood if a junior engineer accidentally calls `.fit_transform()` on both the training set and the test set using a `StandardScaler`?
- **Follow-Up 2 (Practical Application)**: How does this distinction apply to estimators that implement `.fit()` and `.predict()`? Why is there no such method as `.predict_transform()`?

---

### Question 32: Composing Heterogeneous Preprocessing with `ColumnTransformer`

| Attribute | Specification |
|---|---|
| **Target Level** | Junior / Mid-Level |
| **Archetype** | Scikit-Learn Hygiene |
| **Taxonomy Category** | Preprocessing Pipelines & Feature Routing |

#### Primary Question
When preparing a tabular dataset containing both continuous numerical features and categorical text features, how do you construct a leakage-free Scikit-Learn `ColumnTransformer` that routes imputation and scaling to numeric columns, while routing imputation and one-hot encoding to categorical columns?

#### Follow-Up Questions
- **Follow-Up 1 (Implementation Check)**: What is the behavior of the `remainder='passthrough'` parameter versus `remainder='drop'` in `ColumnTransformer`, and how can omitting this parameter cause silent feature dropping or unexpected output array shapes?
- **Follow-Up 2 (Practical Application)**: When production data schemas evolve, how does selecting columns via explicit string lists compare to using dynamic utility functions like `make_column_selector(dtype_include=...)` in terms of pipeline robustness?

---

### Question 33: Encapsulating Preprocessing and Modeling in a Scikit-Learn `Pipeline`

| Attribute | Specification |
|---|---|
| **Target Level** | Junior / Mid-Level |
| **Archetype** | Scikit-Learn Hygiene |
| **Taxonomy Category** | Pipeline Encapsulation & Cross-Validation Integrity |

#### Primary Question
Why is wrapping all feature preprocessing steps and the final estimator into a unified Scikit-Learn `Pipeline` considered the industry-standard defense against data leakage during cross-validation?

#### Follow-Up Questions
- **Follow-Up 1 (Implementation Check)**: When a fitted `Pipeline` is passed into `cross_val_score(pipeline, X, y, cv=5)`, describe the exact sequence of `.fit()` and `.transform()` executions across each of the 5 cross-validation folds.
- **Follow-Up 2 (Practical Application)**: How do you extract, inspect, and verify individual step parameters (such as the learned feature means from `StandardScaler` or feature weights from `LogisticRegression`) from a fitted pipeline using `named_steps`?

---

### Question 34: Writing a Custom Transformer with `BaseEstimator` and `TransformerMixin`

| Attribute | Specification |
|---|---|
| **Target Level** | Mid-Level |
| **Archetype** | Scikit-Learn Hygiene |
| **Taxonomy Category** | Custom Component Engineering & Scikit-Learn API Compliance |

#### Primary Question
How do you implement a custom feature engineering transformer in Scikit-Learn (such as calculating a financial ratio or log-transforming skewed features) by inheriting from `BaseEstimator` and `TransformerMixin`?

#### Follow-Up Questions
- **Follow-Up 1 (Implementation Check)**: Why is inheriting from `TransformerMixin` beneficial (what method does it automatically generate), and what capabilities does `BaseEstimator` provide for hyperparameter inspection via `get_params()` and `set_params()`?
- **Follow-Up 2 (Practical Application)**: Why should the `__init__()` method of a custom Scikit-Learn transformer never accept `*args` or `**kwargs` and never perform calculations on input training data?

---

### Question 35: Hyperparameter Tuning without Leakage using `GridSearchCV`

| Attribute | Specification |
|---|---|
| **Target Level** | Mid-Level |
| **Archetype** | Scikit-Learn Hygiene |
| **Taxonomy Category** | Hyperparameter Optimization & Pipeline Nesting |

#### Primary Question
How do you use `GridSearchCV` or `RandomizedSearchCV` to optimize both a preprocessing parameter (e.g., `imputer__strategy`) and an estimator hyperparameter (e.g., `classifier__max_depth`) simultaneously within a single `Pipeline` without inducing data leakage?

#### Follow-Up Questions
- **Follow-Up 1 (Implementation Check)**: Explain the double-underscore (`__`) parameter naming convention required when defining parameter grids for nested pipeline steps in Scikit-Learn.
- **Follow-Up 2 (Practical Application)**: If `GridSearchCV` evaluates 6 hyperparameter combinations using 5-fold cross-validation, how many total model fits are executed, and what does calling `.predict()` on the fitted grid search object actually execute under the hood?

---

### Question 36: Preventing Leakage in Feature Selection within Pipelines

| Attribute | Specification |
|---|---|
| **Target Level** | Mid-Level |
| **Archetype** | Scikit-Learn Hygiene |
| **Taxonomy Category** | Feature Selection & Validation Isolation |

#### Primary Question
If you utilize an automated feature selection method (such as `SelectKBest` or `RFE`), why must it strictly reside inside the cross-validation `Pipeline` rather than being executed on the entire dataset prior to running cross-validation?

#### Follow-Up Questions
- **Follow-Up 1 (Implementation Check)**: What catastrophic score inflation occurs if `SelectKBest` selects the top 20 features correlated with the target label across the entire dataset before splitting into training and validation folds?
- **Follow-Up 2 (Practical Application)**: How do you access and inspect the boolean mask or feature names of the selected features from a fitted `SelectKBest` step inside a pipeline using `.get_support()`?

---

### Question 37: Proper Use of Cross-Validation Strategies: `KFold` vs. `StratifiedKFold`

| Attribute | Specification |
|---|---|
| **Target Level** | Junior / Mid-Level |
| **Archetype** | Scikit-Learn Hygiene |
| **Taxonomy Category** | Resampling Strategy & Partitioning Hygiene |

#### Primary Question
What is the fundamental operational difference between standard `KFold` and `StratifiedKFold` in Scikit-Learn, and under what specific dataset conditions is `StratifiedKFold` mandatory?

#### Follow-Up Questions
- **Follow-Up 1 (Implementation Check)**: What happens to minority class representation in individual validation folds if an engineer uses standard `KFold` with `shuffle=False` on an imbalanced dataset sorted by the target label?
- **Follow-Up 2 (Practical Application)**: When should an engineer use `GroupKFold` instead of `StratifiedKFold` (for example, in medical datasets with multiple diagnostic records per individual patient)?

---

### Question 38: Handling Imbalanced Data in Pipelines with `imbalanced-learn`

| Attribute | Specification |
|---|---|
| **Target Level** | Mid-Level |
| **Archetype** | Scikit-Learn Hygiene |
| **Taxonomy Category** | Resampling Integration & Pipeline Compatibility |

#### Primary Question
Why does the standard Scikit-Learn `Pipeline` fail to support data resampling transformers (like SMOTE or Random Undersampling), and how does `imblearn.pipeline.Pipeline` solve this architectural limitation by distinguishing training fits from prediction transforms?

#### Follow-Up Questions
- **Follow-Up 1 (Implementation Check)**: What logical error would occur if an oversampler applied synthetic minority sampling during the `.predict()` or `.transform()` inference step on incoming test data?
- **Follow-Up 2 (Practical Application)**: If external libraries cannot be added to an enterprise environment, how do you handle class imbalance cleanly within standard Scikit-Learn using estimator parameters like `class_weight='balanced'`?

---

### Question 39: Model Persistence and Artifact Serialization Hygiene

| Attribute | Specification |
|---|---|
| **Target Level** | Junior / Mid-Level |
| **Archetype** | Scikit-Learn Hygiene |
| **Taxonomy Category** | Model Serialization & Serving Portability |

#### Primary Question
How do you properly serialize and deserialize a fitted Scikit-Learn pipeline to disk using `joblib.dump()` and `joblib.load()`, and why should an engineer always save the entire `Pipeline` rather than just the final trained estimator?

#### Follow-Up Questions
- **Follow-Up 1 (Implementation Check)**: What runtime exceptions or silent feature misalignments occur if an engineering team saves only the trained estimator (`estimator.joblib`) and feeds raw, un-transformed JSON payloads directly into it in production?
- **Follow-Up 2 (Practical Application)**: What security, dependency, and Python version compatibility hazards should an engineering team consider when loading pickled or joblib-serialized model artifacts across different production servers?

---

### Question 40: Evaluation Metric Hygiene: Choosing and Implementing Custom Scorers

| Attribute | Specification |
|---|---|
| **Target Level** | Mid-Level |
| **Archetype** | Scikit-Learn Hygiene |
| **Taxonomy Category** | Scoring Functions & Custom Business Metrics |

#### Primary Question
When evaluating a classifier using `cross_val_score()` or `GridSearchCV`, how do you specify evaluation metrics using built-in scoring strings, and how do you construct a custom business utility scorer using Scikit-Learn's `make_scorer()`?

#### Follow-Up Questions
- **Follow-Up 1 (Implementation Check)**: In binary classification, why does `scoring='roc_auc'` require probability outputs (`response_method='predict_proba'`), while `scoring='f1'` operates on discrete thresholded predictions?
- **Follow-Up 2 (Practical Application)**: If a business loss function assigns a $15 cost to False Positives and a $120 cost to False Negatives, how do you write a custom scoring function that Scikit-Learn's `GridSearchCV` can minimize using `greater_is_better=False`?


---

## Batch 5: Archetype 5 — Practical Problem Solving & Communication [Junior / Mid-Level]

---

### Question 41: Explaining Precision vs. Recall to a Non-Technical Product Manager

| Attribute | Specification |
|---|---|
| **Target Level** | Junior |
| **Archetype** | Practical Problem Solving & Communication |
| **Taxonomy Category** | Stakeholder Translation & Metric Trade-offs |

#### Primary Question
How do you explain the fundamental trade-off between Precision and Recall to a non-technical product manager in plain English without using mathematical formulas, confusion matrices, or technical jargon?

#### Follow-Up Questions
- **Follow-Up 1 (Communication Check)**: Use an intuitive real-world analogy (such as airport security screening or a courtroom trial) to illustrate why configuring a model to catch 100% of bad events inevitably results in more false alarms for good users.
- **Follow-Up 2 (Practical Application)**: How do you manage stakeholder expectations when a product manager demands that your classification model achieve "99% Precision AND 99% Recall" on an inherently noisy, overlapping real-world problem?

---

### Question 42: Translating an Ambiguous Business Goal into an ML Objective

| Attribute | Specification |
|---|---|
| **Target Level** | Junior / Mid-Level |
| **Archetype** | Practical Problem Solving & Communication |
| **Taxonomy Category** | Business Scoping & Target Definition |

#### Primary Question
A marketing team approaches you saying: *"We want an AI model to identify our best customers so we can send them promotional discounts."* How do you translate this ambiguous business request into a well-defined, measurable, and optimizable machine learning task?

#### Follow-Up Questions
- **Follow-Up 1 (Scoping Check)**: What specific probing questions must you ask about the business definition of "best customer" (e.g., historical revenue versus predicted future customer lifetime value versus discount sensitivity)?
- **Follow-Up 2 (Practical Application)**: Why might offering discounts to customers who were already highly likely to purchase actually destroy company profit margin, and how do you explain this pitfall to marketing stakeholders?

---

### Question 43: Communicating Model Uncertainty and Error to End Users

| Attribute | Specification |
|---|---|
| **Target Level** | Junior / Mid-Level |
| **Archetype** | Practical Problem Solving & Communication |
| **Taxonomy Category** | UX Integration & Trust Calibration |

#### Primary Question
When a machine learning model powers a user-facing product feature (such as estimated package delivery duration or an automated credit line recommendation), how should model predictions and uncertainty be communicated in the user interface to maintain customer trust?

#### Follow-Up Questions
- **Follow-Up 1 (Communication Check)**: Why is presenting a prediction interval (e.g., *"Arriving between 25 and 35 minutes"*) significantly better for user satisfaction than displaying a single pseudo-precise point estimate (e.g., *"Arriving in exactly 29.4 minutes"*)?
- **Follow-Up 2 (Practical Application)**: How do you handle low-confidence model predictions in production (e.g., a predicted probability near 0.50), and when should the software system gracefully fall back to a human review queue or a default rule?

---

### Question 44: Handling Small Datasets with Stakeholder Expectations

| Attribute | Specification |
|---|---|
| **Target Level** | Junior |
| **Archetype** | Practical Problem Solving & Communication |
| **Taxonomy Category** | Feasibility Assessment & Data Scarcity |

#### Primary Question
A startup business lead asks you to build a machine learning model to predict B2B enterprise contract renewal, but the company has only closed 120 total client contracts in its history. How do you assess feasibility and communicate the limitations of statistical learning on small datasets to leadership?

#### Follow-Up Questions
- **Follow-Up 1 (Communication Check)**: How do you explain sample variance and statistical confidence to show why a model trained on only 100 observations cannot reliably generalize to future clients?
- **Follow-Up 2 (Practical Application)**: What alternative analytical or rule-based solutions (e.g., a simple weighted scoring rubric or regularized linear model with strict cross-validation) would you recommend as a pragmatic first milestone?

---

### Question 45: Presenting Model Evaluation Results to Executives

| Attribute | Specification |
|---|---|
| **Target Level** | Mid-Level |
| **Archetype** | Practical Problem Solving & Communication |
| **Taxonomy Category** | Executive Reporting & ROI Articulation |

#### Primary Question
When presenting the evaluation results of a newly developed machine learning model to business executives, what key information should be emphasized, and why should technical metrics like Log-Loss or ROC-AUC be translated into financial or operational impact metrics?

#### Follow-Up Questions
- **Follow-Up 1 (Communication Check)**: How do you translate a confusion matrix into an expected financial value projection table (e.g., estimated dollars saved from prevented fraud minus dollars lost to customer friction)?
- **Follow-Up 2 (Practical Application)**: What visual presentation formats (such as cumulative gains charts or simplified comparative bar charts) are most effective for non-technical executives compared to ROC curves or loss progression graphs?

---

### Question 46: Collaborating with Backend Engineers on API Contracts and Schemas

| Attribute | Specification |
|---|---|
| **Target Level** | Junior / Mid-Level |
| **Archetype** | Practical Problem Solving & Communication |
| **Taxonomy Category** | Engineering Handoff & Service Contracts |

#### Primary Question
When handing off a trained machine learning pipeline to backend software engineers for API integration, what technical specifications, input/output data schemas, and edge-case handling rules must you define in the service contract?

#### Follow-Up Questions
- **Follow-Up 1 (Engineering Check)**: How do you document expected data types, acceptable numerical ranges, null value representations, and required default fallback values for each feature in the incoming JSON request payload?
- **Follow-Up 2 (Practical Application)**: If the backend service receives an inference request missing two non-critical features, how should the model pipeline handle it without crashing or throwing an unhandled 500 error?

---

### Question 47: Defining When a Model is "Good Enough" for Production Launch

| Attribute | Specification |
|---|---|
| **Target Level** | Junior / Mid-Level |
| **Archetype** | Practical Problem Solving & Communication |
| **Taxonomy Category** | Go/No-Go Decision Frameworks |

#### Primary Question
How do you establish clear, objective criteria to decide when a machine learning model is ready for its initial production deployment versus when it requires further experimentation and tuning?

#### Follow-Up Questions
- **Follow-Up 1 (Decision Check)**: Why should the launch benchmark be measured against the current operational baseline (e.g., existing human review performance or a simple heuristic rule) rather than an arbitrary theoretical metric like 90% accuracy?
- **Follow-Up 2 (Practical Application)**: What non-functional criteria (such as inference latency, memory footprint, retraining repeatability, and monitoring hooks) must be satisfied before signing off on a production release?

---

### Question 48: Explaining Individual Model Predictions to Auditing Teams

| Attribute | Specification |
|---|---|
| **Target Level** | Junior / Mid-Level |
| **Archetype** | Practical Problem Solving & Communication |
| **Taxonomy Category** | Local Interpretability & Audit Compliance |

#### Primary Question
If a compliance team or customer service representative asks why a specific individual user was denied a loan or flagged for fraud by your model, how do you extract and articulate the top contributing factors behind that single decision?

#### Follow-Up Questions
- **Follow-Up 1 (Communication Check)**: For a linear or logistic regression model, how do you use the individual's feature values multiplied by their learned coefficients to explain which attributes pushed the prediction score above or below the decision threshold?
- **Follow-Up 2 (Practical Application)**: What is the fundamental difference between *global feature importance* (which features matter most across the entire population) and *local feature attribution* (why one specific individual received a negative outcome)?

---

### Question 49: Post-Deployment Monitoring and Alerting for Junior Engineers

| Attribute | Specification |
|---|---|
| **Target Level** | Junior |
| **Archetype** | Practical Problem Solving & Communication |
| **Taxonomy Category** | Operational Monitoring & Alert Hygiene |

#### Primary Question
Once a machine learning pipeline is deployed into production, what basic metrics, input distributions, and operational signals should a junior engineer monitor on a daily or weekly basis to verify that the model continues running reliably?

#### Follow-Up Questions
- **Follow-Up 1 (Monitoring Check)**: If ground-truth business labels take 60 days to arrive (e.g., loan defaults or long-term customer churn), how can you monitor the health of the model in real time without having immediate access to accuracy or F1-scores?
- **Follow-Up 2 (Practical Application)**: What basic statistical checks (such as tracking the percentage of missing values or monitoring the mean and standard deviation of input features over time) provide early warning of upstream data pipeline corruption?

---

### Question 50: Conducting a Post-Mortem on a Model Failure

| Attribute | Specification |
|---|---|
| **Target Level** | Mid-Level |
| **Archetype** | Practical Problem Solving & Communication |
| **Taxonomy Category** | Incident Analysis & Continuous Improvement |

#### Primary Question
Suppose a newly deployed customer churn model performed poorly in production during its first month, leading to customer complaints and executive frustration. How do you conduct a structured, blameless post-mortem to diagnose the failure, communicate findings, and prevent recurrence?

#### Follow-Up Questions
- **Follow-Up 1 (Process Check)**: How do you structure the root cause analysis across data pipeline issues, training-serving skew, metric misalignments, and stakeholder communication gaps?
- **Follow-Up 2 (Practical Application)**: What actionable safeguards (e.g., automated shadow deployments, canary rollouts, or assertion checks on incoming inference distributions) would you recommend implementing based on the post-mortem findings?
