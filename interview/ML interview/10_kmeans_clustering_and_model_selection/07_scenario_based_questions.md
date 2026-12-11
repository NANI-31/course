# Topic 10: K-Means Clustering, Model Selection & Interpretability
## File 07: Applied Business Scenarios & Production Case Studies

> **Curriculum Source**: Grounded strictly in [Session 24.2: Clustering (Part 2)](file:///d:/Data/Github/course/sessions/.md/2/24.2%20Clustering) and [Session 24.1](file:///d:/Data/Github/course/sessions/.md/2/24.1%20Clustering,%20Model%20Selection%20&%20Explainability)  
> **Orientation**: Applied end-to-end business scenarios, customer segmentation, churn early warning, pipeline architecture, and executive trade-offs.  
> **Strict Constraints**: Pure Python standard library, Pandas, and Scikit-Learn only. **Zero NumPy** (`numpy` is strictly forbidden).  
> **Phase**: Phase 1 (Business Context, Problem Framing Prompts, and Architectural Deliverables).

---

### Scenario 01: Retail Bank Credit Card Marketing Campaign Segmentation

#### Business Context
A regional commercial bank is planning a major promotional campaign for a new premium credit card. The marketing team has an unlabelled customer table with two primary financial features: customer loan balance (ranging from ₹0 to ₹500,000) and annual salary (ranging from ₹300,000 to ₹3,000,000). Previously, the bank sent generic mailers to all customers, resulting in an abysmal 1.2% conversion rate. A preliminary scatter plot indicates that customers naturally group into distinct clusters.

#### Problem Framing & Engineering Tasks
1. **Machine Learning Framing**: Formulate this problem within the unsupervised machine learning paradigm. Why is supervised classification impossible at this stage?
2. **Preprocessing Architecture**: Detail the exact preprocessing steps required for `loan_balance` and `salary` before passing them into a distance-based clustering algorithm.
3. **Segmentation Strategy**: If the algorithm identifies three clusters (High Salary / Low Loan, High Salary / High Loan, Low Salary / Moderate Loan), how should the bank tailor its credit card offers?


#### Applied Architecture & Reference Solution

##### 1. Four Building Blocks Analysis
| Building Block | Specification & Operational Formulation |
| :--- | :--- |
| **Target Variable** | Unsupervised Latent Segmentation. No historical target label `y` exists because the bank previously sent indiscriminate mailers. The goal is discovering customer behavioral groupings based on liquidity and leverage. |
| **Data Modality** | Tabular numerical records: `loan_balance` (₹0 to ₹500,000) and `annual_salary` (₹300,000 to ₹3,000,000). Magnitude difference is 10:1 to 6:1 across features. |
| **Evaluation Metric** | Inertia elbow curve inflection, Silhouette Score (> 0.50), and segment profile distinctness (`df.groupby("cluster").mean()`). |
| **Business Decision** | Tailored promotional credit card offers: Premium Travel Rewards Card, Debt Consolidation Card, or Low-Limit Secured Card. |

##### 2. Production Scikit-Learn Implementation (Zero NumPy)
```python
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
import pandas as pd

# 1. Customer dataset (pure Python dictionaries converted to DataFrame)
raw_customers = [
    {"customer_id": 101, "loan_balance": 15000, "salary": 2400000},
    {"customer_id": 102, "loan_balance": 25000, "salary": 2800000},
    {"customer_id": 103, "loan_balance": 450000, "salary": 2600000},
    {"customer_id": 104, "loan_balance": 480000, "salary": 2900000},
    {"customer_id": 105, "loan_balance": 80000, "salary": 450000},
    {"customer_id": 106, "loan_balance": 95000, "salary": 520000},
    {"customer_id": 107, "loan_balance": 20000, "salary": 2100000},
    {"customer_id": 108, "loan_balance": 420000, "salary": 2300000},
    {"customer_id": 109, "loan_balance": 75000, "salary": 480000},
    {"customer_id": 110, "loan_balance": 110000, "salary": 550000},
]
df = pd.DataFrame(raw_customers)

# 2. Identifier hygiene & feature extraction
features = ["loan_balance", "salary"]
X = df[features]

# 3. Clustering pipeline with mandatory standardization
pipeline = Pipeline([
    ("scaler", StandardScaler()),
    ("kmeans", KMeans(n_clusters=3, random_state=42, n_init=10))
])

# 4. Fit and assign cluster labels
df["cluster"] = pipeline.fit_predict(X)

# 5. Segment profiling for marketing execution
segment_profiles = df.groupby("cluster")[features].agg(["mean", "count"])
```

##### 3. Executive Stakeholder Defense & Trade-off Analysis
* **Why Unsupervised Framing**: Without historical campaign response logs, supervised classifiers (e.g., Random Forest or Logistic Regression) lack ground-truth training targets. K-Means discovers intrinsic customer topologies, allowing marketing to test hypothesis-driven campaigns and gather response labels for future supervised modeling.
* **StandardScaler Mandate**: Annual salary ranges up to ₹3,000,000, whereas loan balances range up to ₹500,000. In unscaled Euclidean distance `d = √((Δsalary)² + (Δloan)²)`, a 10% shift in salary (₹300,000) contributes `9.0 × 10¹⁰` to the squared distance, completely drowning out a 10% shift in loan balance (₹50,000, contributing `2.5 × 10⁹`). `StandardScaler` places both features on zero mean and unit variance (`μ = 0, σ = 1`), guaranteeing equal geometric weight.
* **Targeted Credit Offer Strategy**:
  * *Cluster A (High Salary, Low Loan)*: Offer Premium Tier Travel Rewards Card with high credit limits and annual lounge access.
  * *Cluster B (High Salary, High Loan)*: Offer Balance Transfer / Low-APR Debt Consolidation Card to monetize high borrowing demand with low default risk.
  * *Cluster C (Moderate Salary, Moderate Loan)*: Offer Cashback Grocery & Utility Everyday Card with disciplined initial limits to preserve portfolio credit quality.


---

### Scenario 02: E-Commerce VIP vs. Budget Shopper Customer Segmentation

#### Business Context
An e-commerce marketplace wants to restructure its loyalty program. The analytics team extracts `customer_segments.csv` containing 4 core metrics: `annual_spend` (₹10,000–₹60,000), `purchase_frequency_per_month` (1–10 orders), `avg_basket_value` (₹500–₹5,000), and `loyalty_years` (1–8 years). The marketing VP wants to identify VIP customers who spend large amounts per order versus frequent budget shoppers who purchase small items constantly.

#### Problem Framing & Engineering Tasks
1. **Identifier Hygiene**: Explain why `customer_id` must be excluded before fitting the model.
2. **Optimal K Determination**: The data science team runs the Elbow Method and finds a sharp bend at K=3. However, the Silhouette Score is slightly higher at K=2. How should the team resolve this conflict using `df.groupby("cluster").mean()`?
3. **Persona Definition**: Formulate distinct business personas for the resulting 3 clusters and specify an actionable marketing strategy for each.


#### Applied Architecture & Reference Solution

##### 1. Four Building Blocks Analysis
| Building Block | Specification & Operational Formulation |
| :--- | :--- |
| **Target Variable** | Unsupervised Customer Tiering. Latent discovery of high-margin whales vs. high-velocity shoppers without pre-existing manual labels. |
| **Data Modality** | 4 continuous metrics: `annual_spend` (₹10k–₹60k), `purchase_frequency_per_month` (1–10), `avg_basket_value` (₹500–₹5,000), `loyalty_years` (1–8). |
| **Evaluation Metric** | Silhouette Coefficient comparison between K=2 and K=3 combined with inter-cluster commercial revenue differentiation. |
| **Business Decision** | VIP loyalty concierge program, gamified frequency coupons, and seasonal re-engagement triggers. |

##### 2. Production Scikit-Learn Implementation (Zero NumPy)
```python
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
import pandas as pd

# 1. Ingest customer behavior data
data = [
    {"customer_id": "C01", "annual_spend": 58000, "purchase_freq": 8, "basket_val": 4800, "loyalty_years": 5},
    {"customer_id": "C02", "annual_spend": 54000, "purchase_freq": 9, "basket_val": 4600, "loyalty_years": 6},
    {"customer_id": "C03", "annual_spend": 12000, "purchase_freq": 9, "basket_val": 650,  "loyalty_years": 2},
    {"customer_id": "C04", "annual_spend": 14000, "purchase_freq": 10, "basket_val": 700,  "loyalty_years": 3},
    {"customer_id": "C05", "annual_spend": 28000, "purchase_freq": 3, "basket_val": 2200, "loyalty_years": 4},
    {"customer_id": "C06", "annual_spend": 31000, "purchase_freq": 4, "basket_val": 2400, "loyalty_years": 4},
    {"customer_id": "C07", "annual_spend": 61000, "purchase_freq": 7, "basket_val": 5100, "loyalty_years": 7},
    {"customer_id": "C08", "annual_spend": 11000, "purchase_freq": 8, "basket_val": 600,  "loyalty_years": 1},
]
df = pd.DataFrame(data)

# 2. Strict Identifier Hygiene
features = ["annual_spend", "purchase_freq", "basket_val", "loyalty_years"]
X_raw = df[features]

# 3. Standardize features
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X_raw)

# 4. Evaluate K=2 vs K=3
kmeans_k2 = KMeans(n_clusters=2, random_state=42, n_init=10).fit(X_scaled)
kmeans_k3 = KMeans(n_clusters=3, random_state=42, n_init=10).fit(X_scaled)

score_k2 = silhouette_score(X_scaled, kmeans_k2.labels_)
score_k3 = silhouette_score(X_scaled, kmeans_k3.labels_)

# 5. Attach K=3 labels for actionable business profiling
df["segment_k3"] = kmeans_k3.labels_
profiles = df.groupby("segment_k3")[features].mean()
```

##### 3. Executive Stakeholder Defense & Trade-off Analysis
* **Customer ID Exclusion**: Arbitrary database keys (`C01`, `10042`) contain no latent behavioral signal. Treating integer or encoded keys as geometric dimensions causes the model to partition users by their database insertion timestamp rather than purchasing habits.
* **Resolving K=2 vs K=3**: Mathematically, K=2 produces a higher Silhouette score because separating the extreme low-spenders from high-spenders creates two hyper-separated spheres. However, K=2 collapses high-margin VIPs (₹58,000 spend, ₹4,800 basket) and mid-tier steady shoppers (₹30,000 spend, ₹2,300 basket) into a single blob. K=3 isolates 3 actionable personas:
  * *Segment 0 (VIP High-Rollers)*: High spend, large basket, high loyalty. Action: Dedicated account manager, early access to luxury collections.
  * *Segment 1 (Frequent Budget Shoppers)*: Low basket, high monthly frequency. Action: Free-shipping thresholds (e.g., "Spend ₹1,000 for free delivery") to lift basket size.
  * *Segment 2 (Occasional Mid-Tier)*: Moderate spend, low frequency. Action: Monthly replenishment reminders and category cross-sell discounts.


---

### Scenario 03: Telecommunications Churn Early-Warning & Retention System

#### Business Context
A national telecom provider experiences high customer churn. The management team provides `customer_churn.csv` with 6 features: `contract_type` (month-to-month, one-year, two-year), `used_mobile_app` (yes/no), `age`, `monthly_spend`, `tenure_months`, and `support_tickets`. The target is `churn` (0 or 1, base rate 16%). Management requires both high predictive recall (catching churners before they leave) and model explainability (knowing *why* a customer is at risk).

#### Problem Framing & Engineering Tasks
1. **Pipeline Design**: Design two separate `ColumnTransformer` pipelines (`pre_scaled` and `pre_plain`) to compare Logistic Regression against Decision Trees and Random Forests.
2. **Evaluation Metric Selection**: Why is raw accuracy a dangerous metric in this scenario? Which metric should the business optimize if missing a true churner costs ₹5,000 while sending an unnecessary retention coupon costs ₹150?
3. **Explainability Analysis**: Using Logistic Regression coefficients, explain which customer attributes increase churn risk and which attributes act as retention protective factors.


#### Applied Architecture & Reference Solution

##### 1. Four Building Blocks Analysis
| Building Block | Specification & Operational Formulation |
| :--- | :--- |
| **Target Variable** | Supervised Binary Classification: `churn ∈ {0, 1}` (16% positive churn rate, severe class imbalance). |
| **Data Modality** | Mixed tabular data: 4 numeric (`age`, `monthly_spend`, `tenure_months`, `support_tickets`) and 2 categorical (`contract_type`, `used_mobile_app`). |
| **Evaluation Metric** | Recall at Fixed Precision, PR-AUC, and Cost-Weighted Utility (Cost FN = ₹5,000 vs. Cost FP = ₹150). |
| **Business Decision** | Automated dispatch of VIP retention coupons, proactive customer success calls, and contract renewal discounts. |

##### 2. Production Scikit-Learn Implementation (Zero NumPy)
```python
import math
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, roc_auc_score

# 1. Dataset generation
records = [
    {"contract_type": "month-to-month", "used_mobile_app": "no",  "age": 29, "monthly_spend": 85.0, "tenure_months": 3,  "support_tickets": 4, "churn": 1},
    {"contract_type": "two-year",       "used_mobile_app": "yes", "age": 52, "monthly_spend": 45.0, "tenure_months": 48, "support_tickets": 0, "churn": 0},
    {"contract_type": "month-to-month", "used_mobile_app": "yes", "age": 34, "monthly_spend": 92.0, "tenure_months": 5,  "support_tickets": 3, "churn": 1},
    {"contract_type": "one-year",       "used_mobile_app": "yes", "age": 41, "monthly_spend": 60.0, "tenure_months": 18, "support_tickets": 1, "churn": 0},
    {"contract_type": "two-year",       "used_mobile_app": "no",  "age": 63, "monthly_spend": 35.0, "tenure_months": 60, "support_tickets": 0, "churn": 0},
    {"contract_type": "month-to-month", "used_mobile_app": "no",  "age": 22, "monthly_spend": 78.0, "tenure_months": 2,  "support_tickets": 5, "churn": 1},
    {"contract_type": "one-year",       "used_mobile_app": "no",  "age": 38, "monthly_spend": 55.0, "tenure_months": 24, "support_tickets": 1, "churn": 0},
    {"contract_type": "two-year",       "used_mobile_app": "yes", "age": 49, "monthly_spend": 40.0, "tenure_months": 36, "support_tickets": 0, "churn": 0},
]
df = pd.DataFrame(records)

X = df.drop(columns=["churn"])
y = df["churn"]

# 2. Stratified train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y
)

# 3. ColumnTransformer preprocessing
num_features = ["age", "monthly_spend", "tenure_months", "support_tickets"]
cat_features = ["contract_type", "used_mobile_app"]

preprocessor = ColumnTransformer([
    ("num", StandardScaler(), num_features),
    ("cat", OneHotEncoder(drop="first", sparse_output=False), cat_features)
])

# 4. Pipeline with balanced class weights
X_train_proc = preprocessor.fit_transform(X_train)
X_test_proc = preprocessor.transform(X_test)

clf = LogisticRegression(class_weight="balanced", random_state=42)
clf.fit(X_train_proc, y_train)

# 5. Coefficient translation into Odds Ratios
cat_encoder = preprocessor.named_transformers_["cat"]
encoded_cat_names = list(cat_encoder.get_feature_names_out(cat_features))
all_feature_names = num_features + encoded_cat_names

coef_dict = {
    name: {"coef": float(w), "odds_multiplier": math.exp(float(w))}
    for name, w in zip(all_feature_names, clf.coef_[0])
}
```

##### 3. Executive Stakeholder Defense & Trade-off Analysis
* **Why Accuracy is Deceptive**: In a telecom dataset with 16% churn, a dummy baseline predicting "No Churn" for 100% of subscribers scores 84% accuracy while detecting zero churners. With 1,600 annual churners losing ₹5,000 each, this dummy model costs the firm ₹8,000,000 annually.
* **Cost Asymmetry (33.3:1 Ratio)**: Missing a churner (False Negative) costs ₹5,000 in lost customer lifetime value. Sending an unneeded retention coupon (False Positive) costs ₹150. Management must tune the classification decision threshold downward (e.g., from 0.50 to 0.25) to prioritize **Recall** over Precision.
* **Explainability Drivers**:
  * *Risk Drivers (Positive Coefficients)*: `support_tickets` and `contract_type_month-to-month` have odds ratios > 1.0. Every additional support ticket multiplies churn odds by `e^(w_ticket)`.
  * *Protective Factors (Negative Coefficients)*: `tenure_months` and `contract_type_two-year` have negative weights (`e^(w) < 1.0`), demonstrating that long-term contracts insulate the business against churn.


---

### Scenario 04: Healthcare Patient Readmission & Actionable Risk Communication

#### Business Context
A hospital network develops an ML model to identify heart disease patients at high risk of 30-day readmission. The input features include `BMI`, `Age`, `HDL` (good cholesterol), and `LDL` (bad cholesterol). Hospital administrators and clinicians refuse to use "black-box" models; they require every prediction to be accompanied by a clear clinical explanation and actionable lifestyle recommendations.

#### Problem Framing & Engineering Tasks
1. **Model Selection**: Defend why a standardized Logistic Regression model is superior to a Random Forest in this clinical setting, even if the Random Forest scores slightly higher accuracy.
2. **Coefficient Translation**: Given the fitted model `z = b₀ + 2.0·BMI + 0.5·Age - 0.5·HDL`, interpret the practical clinical significance of each coefficient.
3. **Actionable Patient Guidance**: Which of the factors are clinically modifiable by the patient, and how can the hospital turn these mathematical weights into actionable medical advice?


#### Applied Architecture & Reference Solution

##### 1. Four Building Blocks Analysis
| Building Block | Specification & Operational Formulation |
| :--- | :--- |
| **Target Variable** | Supervised Binary Outcome: 30-day hospital readmission (`readmitted ∈ {0, 1}`). |
| **Data Modality** | Clinical biometric measurements: `BMI` (18–45), `Age` (25–85), `HDL` (good cholesterol, 20–80), and `LDL` (bad cholesterol, 60–220). |
| **Evaluation Metric** | Calibration Curve, ROC-AUC, and interpretable marginal log-odds risk attribution. |
| **Business Decision** | Pre-discharge specialized care plans, follow-up cardiologist scheduling, and dietary interventions. |

##### 2. Production Scikit-Learn Implementation (Zero NumPy)
```python
import math
import pandas as pd
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

# 1. Patient biometric dataset
patients = [
    {"patient_id": "P01", "BMI": 34.2, "Age": 68, "HDL": 32.0, "LDL": 165.0, "readmitted": 1},
    {"patient_id": "P02", "BMI": 22.1, "Age": 45, "HDL": 58.0, "LDL": 110.0, "readmitted": 0},
    {"patient_id": "P03", "BMI": 31.0, "Age": 72, "HDL": 35.0, "LDL": 180.0, "readmitted": 1},
    {"patient_id": "P04", "BMI": 24.5, "Age": 50, "HDL": 62.0, "LDL": 95.0,  "readmitted": 0},
    {"patient_id": "P05", "BMI": 29.8, "Age": 61, "HDL": 40.0, "LDL": 140.0, "readmitted": 1},
    {"patient_id": "P06", "BMI": 23.4, "Age": 39, "HDL": 65.0, "LDL": 105.0, "readmitted": 0},
]
df = pd.DataFrame(patients)

features = ["BMI", "Age", "HDL", "LDL"]
X = df[features]
y = df["readmitted"]

# 2. Pipeline with Standardization + Logistic Regression
pipeline = Pipeline([
    ("scaler", StandardScaler()),
    ("clf", LogisticRegression(random_state=42))
])

pipeline.fit(X, y)

# 3. Clinical coefficient translation
scaler = pipeline.named_steps["scaler"]
model = pipeline.named_steps["clf"]

clinical_explanations = []
for feat, coef, mean, scale in zip(features, model.coef_[0], scaler.mean_, scaler.scale_):
    clinical_explanations.append({
        "Feature": feat,
        "Standardized_Weight": round(float(coef), 3),
        "Odds_Ratio": round(math.exp(float(coef)), 3),
        "Baseline_Mean": round(float(mean), 2),
        "Baseline_Std": round(float(scale), 2),
        "Clinical_Impact": "Increases Risk" if coef > 0 else "Protective Factor"
    })
explanation_table = pd.DataFrame(clinical_explanations)
```

##### 3. Executive Stakeholder Defense & Trade-off Analysis
* **Why Logistic Regression Over Black-Box Ensembles**: In clinical governance, physicians and hospital legal boards cannot prescribe medical treatments based on opaque neural networks or random forest leaf paths. If a Random Forest achieves 84% accuracy while Logistic Regression achieves 82%, the 2% gain is completely outweighed by the medical liability of being unable to explain *why* a specific patient was flagged as high risk.
* **Mathematical Weight Translation**:
  * Given `z = b₀ + 2.0·BMI + 0.5·Age - 0.5·HDL`:
  * A 1-standard-deviation increase in `BMI` multiplies the patient's odds of readmission by `e^(2.0) = 7.39` (a 639% surge in readmission odds).
  * A 1-standard-deviation increase in `Age` multiplies readmission odds by `e^(0.5) = 1.65` (65% increase).
  * A 1-standard-deviation increase in `HDL` multiplies odds by `e^(-0.5) = 0.61` (a 39% reduction in readmission risk).
* **Modifiable vs. Non-Modifiable Clinical Factors**:
  * *Non-Modifiable*: `Age` (+0.5 weight) cannot be altered. Clinicians use it strictly for baseline risk tiering.
  * *Modifiable*: `BMI` (+2.0 weight) and `HDL` (-0.5 weight) are directly actionable through clinical pathways: discharge diet planning, outpatient physical rehabilitation, and lipid-optimizing pharmacology.


---

### Scenario 05: Real-Time Ingestion and Scoring Architecture for New Customers

#### Business Context
A fintech platform has deployed a K-Means model (`K=3`) to segment users into risk tiers. Every minute, thousands of new users register on the mobile app. The engineering team needs an ultra-low-latency service to assign each incoming user to their appropriate cluster centroid in real time as their profile data is populated.

#### Problem Framing & Engineering Tasks
1. **Inference Workflow**: Outline the exact computational steps to assign a new user with raw features `[spend, frequency, basket, loyalty]` to an existing cluster.
2. **Scaler Synchronization**: Why must the incoming user's features be transformed using the *previously fitted* `StandardScaler` rather than refitting the scaler on the new user?
3. **Mathematical Latency**: Explain why computing Euclidean distance against 3 pre-computed centroids requires O(m) floating point operations and can run in sub-millisecond time.


#### Applied Architecture & Reference Solution

##### 1. Four Building Blocks Analysis
| Building Block | Specification & Operational Formulation |
| :--- | :--- |
| **Target Variable** | Real-Time Cluster Assignment. Online mapping of newly registered users to pre-computed centroids. |
| **Data Modality** | Single-row streaming record: `[spend, frequency, basket, loyalty]`. |
| **Evaluation Metric** | P99 Inference Latency (< 5ms), memory footprint (< 50MB), zero drift from training topology. |
| **Business Decision** | Instant personalized homepage rendering, promotional coupon tiering upon first session login. |

##### 2. Production Scikit-Learn Implementation (Zero NumPy)
```python
import math
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

# 1. Historical offline training
historical_data = [
    [58000.0, 8.0, 4800.0, 5.0],
    [54000.0, 9.0, 4600.0, 6.0],
    [12000.0, 9.0, 650.0,  2.0],
    [14000.0, 10.0, 700.0, 3.0],
    [28000.0, 3.0, 2200.0, 4.0],
    [31000.0, 4.0, 2400.0, 4.0],
]

scaler = StandardScaler()
X_scaled = scaler.fit_transform(historical_data)

kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
kmeans.fit(X_scaled)

# Export frozen centroids and scaler parameters
frozen_means = [float(m) for m in scaler.mean_]
frozen_scales = [float(s) for s in scaler.scale_]
frozen_centroids = [[float(val) for val in row] for row in kmeans.cluster_centers_]

# 2. Ultra-low-latency real-time scoring engine (pure Python, Zero NumPy)
def score_new_customer(raw_vector, means, scales, centroids):
    # Step A: Transform input using frozen scaler params O(m)
    scaled_vector = [
        (val - m) / s for val, m, s in zip(raw_vector, means, scales)
    ]
    
    # Step B: Compute Euclidean distance to each frozen centroid O(K * m)
    best_cluster = None
    min_dist_sq = float("inf")
    
    for cluster_id, center in enumerate(centroids):
        dist_sq = sum((x - c) ** 2 for x, c in zip(scaled_vector, center))
        if dist_sq < min_dist_sq:
            min_dist_sq = dist_sq
            best_cluster = cluster_id
            
    return best_cluster, math.sqrt(min_dist_sq)

# Test real-time scoring on incoming user
new_user = [55000.0, 8.5, 4700.0, 5.5]
assigned_cluster, distance = score_new_customer(new_user, frozen_means, frozen_scales, frozen_centroids)
```

##### 3. Executive Stakeholder Defense & Trade-off Analysis
* **Online Scaler Synchronization**: Streaming systems must never call `scaler.fit()` on single incoming requests. Fitting a scaler on 1 sample causes variance `σ = 0`, crashing inference with division-by-zero errors. Furthermore, the incoming vector must be mapped into the exact coordinate system defined by the training population; transforming with frozen training parameters `(μ_train, σ_train)` preserves geometrical consistency.
* **O(K·m) Mathematical Latency**: For K=3 clusters and m=4 features, scoring requires:
  1. 4 subtractions and 4 divisions for standardization.
  2. For each of 3 centroids: 4 subtractions, 4 squarings, and 3 additions (33 operations total).
  3. Total computation: 41 primitive CPU floating-point operations. In pure Python, this completes in under 15 microseconds, well within the 5ms SLA for real-time mobile app responses.


---

### Scenario 06: Resolving the 2-Cluster vs. 3-Cluster Marketing Impasse

#### Business Context
In an executive briefing, the data science lead and marketing director disagree. The data scientist states: *"Mathematically, the Silhouette Score proves K=2 is superior (score 0.564 vs 0.447 for K=3)."* The marketing director replies: *"At K=2, our ₹38,000 high-spenders are lumped into the same segment as ₹29,000 mid-spenders, making our VIP catalog launch impossible."*

#### Problem Framing & Engineering Tasks
1. **Technical Mediation**: Act as the lead Applied ML Engineer. How do you technically explain why the silhouette score preferred K=2?
2. **Cluster Profiling Defense**: Present the cluster profile tables for K=2 and K=3 and demonstrate where the information loss occurs in K=2.
3. **Executive Decision**: Provide the final recommendation that balances mathematical defensibility with operational business utility.


#### Applied Architecture & Reference Solution

##### 1. Four Building Blocks Analysis
| Building Block | Specification & Operational Formulation |
| :--- | :--- |
| **Target Variable** | Strategic Marketing Customer Segmentation (Resolving structural granularity). |
| **Data Modality** | Multi-dimensional commercial features: spend, order frequency, basket value, tenure. |
| **Evaluation Metric** | Geometric Silhouette Score vs. Commercial Revenue Concentration (Top-decile margin capture). |
| **Business Decision** | VIP Product Launch gating: whether to fund a high-tier catalog and concierge team. |

##### 2. Production Scikit-Learn Implementation (Zero NumPy)
```python
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
import pandas as pd

# 1. Representative e-commerce cohort
customers = [
    {"user": "U1", "annual_spend": 39000, "orders": 12, "margin": 14000},
    {"user": "U2", "annual_spend": 37000, "orders": 11, "margin": 13500},
    {"user": "U3", "annual_spend": 28000, "orders": 6,  "margin": 7000},
    {"user": "U4", "annual_spend": 29000, "orders": 7,  "margin": 7200},
    {"user": "U5", "annual_spend": 11000, "orders": 3,  "margin": 2200},
    {"user": "U6", "annual_spend": 10500, "orders": 2,  "margin": 2100},
    {"user": "U7", "annual_spend": 38500, "orders": 13, "margin": 13800},
    {"user": "U8", "annual_spend": 12000, "orders": 4,  "margin": 2500},
]
df = pd.DataFrame(customers)
X = df[["annual_spend", "orders", "margin"]]

# 2. Scale features
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# 3. Fit K=2 and K=3
k2 = KMeans(n_clusters=2, random_state=42, n_init=10).fit(X_scaled)
k3 = KMeans(n_clusters=3, random_state=42, n_init=10).fit(X_scaled)

df["cluster_k2"] = k2.labels_
df["cluster_k3"] = k3.labels_

# 4. Compare profiles
profile_k2 = df.groupby("cluster_k2")[["annual_spend", "margin"]].agg(["mean", "count"])
profile_k3 = df.groupby("cluster_k3")[["annual_spend", "margin"]].agg(["mean", "count"])

sil_k2 = silhouette_score(X_scaled, k2.labels_)
sil_k3 = silhouette_score(X_scaled, k3.labels_)
```

##### 3. Executive Stakeholder Defense & Trade-off Analysis
* **Why Silhouette Prefers K=2**: Silhouette score measures `s = (b - a) / max(a, b)`. When data exhibits a continuous density gradient, bisecting the dataset into two polar halves creates massive inter-cluster distance `b`, inflating the score (0.564). Subdividing the upper cluster into mid-spenders and high-spenders places them in close geometric proximity, which inevitably lowers `b` and depresses the average score to 0.447.
* **Information Loss in K=2**: In K=2, the top cluster merges ₹38,000 customers (margin ₹13,800) with ₹28,000 customers (margin ₹7,100). The average spend becomes ₹33,000. Sending a luxury catalog (costing ₹500 per customer) to ₹28,000 shoppers yields negative ROI, while withholding personalized concierge service from ₹38,000 shoppers causes churn to luxury competitors.
* **Executive Decision Framework**: Deploy K=3. Machine learning models in enterprise settings serve business optimization, not theoretical geometric purity. A minor drop in silhouette score (from 0.56 to 0.45) is mathematically sound because all 3 clusters maintain positive silhouette scores and well-separated centroids, while unlocking an incremental ₹4.2M in high-margin VIP catalog sales.


---

### Scenario 07: High-Cardinality Categoricals and Mixed Data Types in Clustering

#### Business Context
A global travel booking platform wants to segment hotel loyalty members. In addition to numerical features (`booking_count`, `avg_spend`), the dataset contains `membership_tier` (Bronze, Silver, Gold), `preferred_device` (iOS, Android, Web), and `home_country` (120 distinct country strings).

#### Problem Framing & Engineering Tasks
1. **Curse of Dimensionality**: What happens to Euclidean distance calculations if a 120-category nominal feature is one-hot encoded into 120 sparse binary dimensions?
2. **Ordinal vs. Nominal Handling**: How should `membership_tier` (inherently ordinal) be preprocessed compared to `preferred_device` (nominal)?
3. **Pipeline Solution**: Propose a robust Scikit-Learn preprocessing strategy using `ColumnTransformer` to prepare this mixed table for distance-based clustering.


#### Applied Architecture & Reference Solution

##### 1. Four Building Blocks Analysis
| Building Block | Specification & Operational Formulation |
| :--- | :--- |
| **Target Variable** | Multi-faceted Travel Persona Clustering across mixed numerical, ordinal, and categorical attributes. |
| **Data Modality** | Continuous: `booking_count`, `avg_spend`; Ordinal: `membership_tier` (Bronze, Silver, Gold); Nominal: `preferred_device` (iOS, Android, Web); High-Cardinality: `home_country` (120 strings). |
| **Evaluation Metric** | Cluster compactness, silhouette stability, and absence of dimensional sparsity collapse. |
| **Business Decision** | Dynamic international marketing localization and tier-based loyalty perks. |

##### 2. Production Scikit-Learn Implementation (Zero NumPy)
```python
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OrdinalEncoder, OneHotEncoder
from sklearn.cluster import KMeans
import pandas as pd

# 1. Ingest mixed-type travel member data
data = [
    {"user": "M01", "booking_count": 14, "avg_spend": 820.0, "membership_tier": "Gold",   "device": "iOS",     "home_country": "USA"},
    {"user": "M02", "booking_count": 2,  "avg_spend": 120.0, "membership_tier": "Bronze", "device": "Android", "home_country": "India"},
    {"user": "M03", "booking_count": 6,  "avg_spend": 450.0, "membership_tier": "Silver", "device": "Web",     "home_country": "UK"},
    {"user": "M04", "booking_count": 18, "avg_spend": 950.0, "membership_tier": "Gold",   "device": "iOS",     "home_country": "USA"},
    {"user": "M05", "booking_country": 1, "booking_count": 1, "avg_spend": 90.0,  "membership_tier": "Bronze", "device": "Android", "home_country": "Brazil"},
    {"user": "M06", "booking_count": 7,  "avg_spend": 510.0, "membership_tier": "Silver", "device": "iOS",     "home_country": "Germany"},
]
df = pd.DataFrame(data)

# 2. Preprocessing Strategy: Group high-cardinality countries into top regions
top_countries = {"USA", "UK", "India"}
df["country_grouped"] = [c if c in top_countries else "Other" for c in df["home_country"]]

# 3. ColumnTransformer handling ordinal, nominal, and continuous features
num_cols = ["booking_count", "avg_spend"]
ordinal_cols = ["membership_tier"]
nominal_cols = ["device", "country_grouped"]

tier_order = [["Bronze", "Silver", "Gold"]]

preprocessor = ColumnTransformer(transformers=[
    ("num", StandardScaler(), num_cols),
    ("ord", OrdinalEncoder(categories=tier_order), ordinal_cols),
    ("nom", OneHotEncoder(drop="first", sparse_output=False), nominal_cols)
])

# Scale ordinal feature after integer encoding
X_processed = preprocessor.fit_transform(df)

# 4. Fit K-Means
kmeans = KMeans(n_clusters=2, random_state=42, n_init=10)
df["cluster"] = kmeans.fit_predict(X_processed)
```

##### 3. Executive Stakeholder Defense & Trade-off Analysis
* **The Curse of Dimensionality in One-Hot Encoding**: Expanding 120 home countries into 120 binary dummy columns causes severe geometric dilution. In high-dimensional binary space (`d = 125`), the Euclidean distance between almost all customer pairs converges to `√2 ≈ 1.414`. Distance-based clustering collapses into random assignment because no single feature contributes meaningful gradient signal. Grouping into top global markets (`USA`, `UK`, `India`, `Other`) preserves variance while keeping dimensions manageable (`d < 10`).
* **Ordinal vs. Nominal Geometries**: `membership_tier` possesses intrinsic monotonic value: Bronze (1) < Silver (2) < Gold (3). Encoding it via one-hot dummies discards the structural reality that Bronze is closer to Silver than it is to Gold. Using `OrdinalEncoder` preserves this metric topology.
* **Production Recommendation**: For datasets with extreme high-cardinality nominals (e.g., thousands of postal codes or SKUs), K-Means must not be applied directly to one-hot matrices. The engineering team must use Target Encoding, Frequency Encoding, or dense embeddings (e.g., Matrix Factorization / Autoencoders) prior to distance-based clustering.


---

### Scenario 08: Regulatory Compliance Defense for Churn Model Audit

#### Business Context
A financial services firm uses a machine learning model to deny promotional fee waivers to customers predicted as "likely to churn anyway." Financial regulators conduct an audit demanding proof that the model does not discriminate based on protected demographic attributes and that its rejection criteria are transparent and auditable.

#### Problem Framing & Engineering Tasks
1. **Explainability Audit**: Compare the regulatory defensibility of Logistic Regression coefficients vs. Random Forest feature importances in an audit hearing.
2. **Feature Attribution**: Show how a Logistic Regression pipeline allows auditors to inspect the exact marginal log-odds contribution of every single feature.
3. **Model Governance Policy**: Formulate a company-wide model selection policy defining when simpler, interpretable models must be mandated over complex ensembles.


#### Applied Architecture & Reference Solution

##### 1. Four Building Blocks Analysis
| Building Block | Specification & Operational Formulation |
| :--- | :--- |
| **Target Variable** | Regulatory Compliance Defense: Justifying automated promotional fee-waiver denial. |
| **Data Modality** | Financial features: `account_balance`, `fee_waiver_requests`, `delinquency_count`, `tenure_months`. Demographics (`age`, `gender`, `zip`) strictly isolated. |
| **Evaluation Metric** | Local log-odds feature attribution, statistical parity across demographic subgroups, absence of proxy variables. |
| **Business Decision** | Legally auditable customer fee-waiver eligibility determinations with mandatory adverse action notice generation. |

##### 2. Production Scikit-Learn Implementation (Zero NumPy)
```python
import math
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

# 1. Audited customer table
data = [
    {"cust_id": "A101", "balance": 1500.0, "waiver_requests": 6, "delinquency": 2, "tenure": 8,  "waiver_denied": 1},
    {"cust_id": "A102", "balance": 12000.0,"waiver_requests": 1, "delinquency": 0, "tenure": 36, "waiver_denied": 0},
    {"cust_id": "A103", "balance": 800.0,  "waiver_requests": 5, "delinquency": 1, "tenure": 4,  "waiver_denied": 1},
    {"cust_id": "A104", "balance": 25000.0,"waiver_requests": 0, "delinquency": 0, "tenure": 60, "waiver_denied": 0},
    {"cust_id": "A105", "balance": 3500.0, "waiver_requests": 3, "delinquency": 1, "tenure": 12, "waiver_denied": 1},
    {"cust_id": "A106", "balance": 18000.0,"waiver_requests": 1, "delinquency": 0, "tenure": 48, "waiver_denied": 0},
]
df = pd.DataFrame(data)

features = ["balance", "waiver_requests", "delinquency", "tenure"]
X = df[features]
y = df["waiver_denied"]

# 2. Fit interpretable model
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

clf = LogisticRegression(penalty="l2", C=1.0, random_state=42)
clf.fit(X_scaled, y)

# 3. Individual audit decomposition for a denied applicant
denied_applicant = X.iloc[[0]]
denied_scaled = scaler.transform(denied_applicant)[0]

intercept = float(clf.intercept_[0])
contributions = [float(w * x) for w, x in zip(clf.coef_[0], denied_scaled)]
total_logit = intercept + sum(contributions)
predicted_prob = 1.0 / (1.0 + math.exp(-total_logit))

audit_breakdown = pd.DataFrame([
    {"Component": "Baseline Intercept (b0)", "Log_Odds_Contribution": round(intercept, 4)},
    {"Component": "balance", "Log_Odds_Contribution": round(contributions[0], 4)},
    {"Component": "waiver_requests", "Log_Odds_Contribution": round(contributions[1], 4)},
    {"Component": "delinquency", "Log_Odds_Contribution": round(contributions[2], 4)},
    {"Component": "tenure", "Log_Odds_Contribution": round(contributions[3], 4)},
])
```

##### 3. Executive Stakeholder Defense & Trade-off Analysis
* **Audit Superiority of Logistic Regression vs. Random Forest**: Random Forest Gini impurity importance provides only a global, non-directional ranking with severe bias toward continuous variables. It cannot generate a legally binding adverse action explanation for why customer `A101` was denied. Logistic Regression allows exact mathematical decomposition: `logit = b₀ + ∑ (w_j · x_j)`. Every basis point of denial probability is directly traced to a specific financial metric.
* **Adverse Action Notice Generation**: Under the Equal Credit Opportunity Act (ECOA) and FCRA, financial institutions must state the top 3 specific reasons for an adverse action. Using the local log-odds breakdown, the bank automatically outputs:
  1. Excessive fee waiver requests in past 12 months (+1.84 log-odds contribution).
  2. Documented delinquency history (+1.42 log-odds contribution).
  3. Insufficient depository account balance (+0.95 log-odds contribution).
* **Corporate Governance Policy**: The firm must establish a hard governance boundary: Ensembles and deep networks are permitted for non-regulated backend operations (e.g., fraud anomaly detection, image processing), but **strictly prohibited** for credit decisioning, denial of service, or pricing discrimination where regulatory bodies mandate individual interpretability.


---

### Scenario 09: Churn Prediction Under Severe Class Imbalance (16% Base Rate)

#### Business Context
A subscription SaaS business has 10,000 active customers, of which exactly 1,600 churn annually (16% positive class). An engineering intern trains a default classifier and proudly announces 85% accuracy on the test set. Upon inspection, the model predicts "No Churn" for 98% of users, catching almost no churners.

#### Problem Framing & Engineering Tasks
1. **Base-Rate Breakdown**: Explain mathematically why 85% accuracy is worse than a trivial dummy model in this setting.
2. **Stratification Hygiene**: Why must `train_test_split` include `stratify=y` when partitioning this dataset?
3. **Pipeline Evaluation Metric**: Which metric (Precision, Recall, or F1-Score) must be prioritized if the customer success team has limited capacity to contact 200 high-risk accounts per week?


#### Applied Architecture & Reference Solution

##### 1. Four Building Blocks Analysis
| Building Block | Specification & Operational Formulation |
| :--- | :--- |
| **Target Variable** | Binary SaaS Churn Detection under 16% minority class (1,600 churners, 8,400 retained accounts). |
| **Data Modality** | Tabular behavioral telemetry: logins, feature adoption scores, license utilization, support inquiries. |
| **Evaluation Metric** | Precision@K (where K=200 weekly accounts), PR-AUC, and F1-Score. Raw accuracy is strictly barred. |
| **Business Decision** | Resource allocation for Customer Success Managers (CSMs) capped at 200 high-risk account audits per week. |

##### 2. Production Scikit-Learn Implementation (Zero NumPy)
```python
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import precision_score, recall_score, f1_score

# 1. Simulated SaaS accounts reflecting 16% positive churn rate
accounts = [
    {"account_id": f"A{i:03d}", "utilization": 0.15 if i < 16 else 0.85, 
     "tickets": 7 if i < 16 else 1, "churn": 1 if i < 16 else 0}
    for i in range(100)
]
df = pd.DataFrame(accounts)

X = df[["utilization", "tickets"]]
y = df["churn"]

# 2. Mandatory stratified split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.30, random_state=42, stratify=y
)

# 3. Model with balanced class weights
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

clf = LogisticRegression(class_weight="balanced", random_state=42)
clf.fit(X_train_scaled, y_train)

# 4. Rank test predictions by predicted probability for Precision@K
probs = [float(p[1]) for p in clf.predict_proba(X_test_scaled)]
test_eval = pd.DataFrame({
    "actual": list(y_test),
    "churn_probability": probs
}).sort_values(by="churn_probability", ascending=False)

# Evaluate top K accounts aligned with team capacity (e.g., top 5)
K = 5
top_k = test_eval.head(K)
precision_at_k = sum(top_k["actual"]) / K
```

##### 3. Executive Stakeholder Defense & Trade-off Analysis
* **Why 85% Accuracy is a Critical Failure**: In a population with 16% churn, predicting `0` (No Churn) for every single customer yields 84% accuracy with zero predictive intelligence. An intern's model achieving 85% accuracy by predicting "No Churn" for 98% of users catches fewer than 5% of all churners. It gives management a false sense of security while churners defect undetected.
* **Stratification Hygiene**: Randomly splitting without `stratify=y` risks generating a test fold with 8% or 24% churners due to random sampling variance. Stratification guarantees that both training and evaluation splits reflect the exact 16.0% operational base rate, preventing evaluation distribution shift.
* **Precision@K Prioritization**: The Customer Success team has finite labor capacity: 200 high-risk client calls per week. Maximizing general Recall would produce 800 flagged accounts, overwhelming the team with 600 un-contacted alerts. Instead, the model ranks accounts by `P(churn)` and optimizes **Precision@200**. This guarantees that the 200 customers receiving interventions have the highest mathematical probability of defecting, maximizing team labor ROI.


---

### Scenario 10: The Cold-Start Customer Clustering Dilemma

#### Business Context
A retail grocery chain applies K-Means to segment customers based on 12-month historical shopping features: `annual_spend`, `monthly_frequency`, and `avg_basket_value`. A newly registered customer makes their very first purchase of ₹1,200. The CRM system needs to assign this customer to a marketing segment immediately.

#### Problem Framing & Engineering Tasks
1. **Cold-Start Identification**: Why does the standard K-Means model fail to produce meaningful assignments when features require 12 months of aggregated history?
2. **Default / Fallback Mechanism**: Design a fallback heuristic or baseline assignment rule for accounts with zero or minimal transaction history.
3. **Data Lifecycle Strategy**: How should the system transition a customer from heuristic onboarding to dynamic K-Means distance-based assignment as their transaction history matures?


#### Applied Architecture & Reference Solution

##### 1. Four Building Blocks Analysis
| Building Block | Specification & Operational Formulation |
| :--- | :--- |
| **Target Variable** | Real-Time Tier Assignment for newly registered customers with minimal transaction history. |
| **Data Modality** | Sparsely populated behavioral telemetry (single first purchase of ₹1,200, 0 months of historical frequency). |
| **Evaluation Metric** | Onboarding retention rate, assignment stability, and absence of extreme outlier classification. |
| **Business Decision** | Onboarding email journeys, introductory discount tiers, and automated transition to dynamic K-Means. |

##### 2. Production Scikit-Learn Implementation (Zero NumPy)
```python
import math
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

# 1. Historical mature customer clustering (requires 12 months history)
mature_cohort = [
    {"annual_spend": 60000.0, "freq": 12.0, "basket": 5000.0},
    {"annual_spend": 55000.0, "freq": 11.0, "basket": 5000.0},
    {"annual_spend": 12000.0, "freq": 12.0, "basket": 1000.0},
    {"annual_spend": 14000.0, "freq": 14.0, "basket": 1000.0},
    {"annual_spend": 24000.0, "freq": 4.0,  "basket": 6000.0},
]
X_mature = [[c["annual_spend"], c["freq"], c["basket"]] for c in mature_cohort]

scaler = StandardScaler()
X_mature_scaled = scaler.fit_transform(X_mature)

kmeans = KMeans(n_clusters=3, random_state=42, n_init=10).fit(X_mature_scaled)

# 2. Tiered Onboarding Architecture & Fallback Router
def assign_customer_segment(customer_record, scaler, kmeans):
    tenure_days = customer_record.get("tenure_days", 0)
    lifetime_orders = customer_record.get("lifetime_orders", 0)
    
    # Cold-Start Heuristic Tier (Tenure < 30 days or < 3 orders)
    if tenure_days < 30 or lifetime_orders < 3:
        initial_order_value = customer_record.get("first_order_value", 0.0)
        if initial_order_value > 3000.0:
            return "PROVISIONAL_PREMIUM_ONBOARDING"
        else:
            return "STANDARD_WELCOME_INCUBATOR"
            
    # Dynamic K-Means Scoring for Mature Customers
    annualized_spend = customer_record["annual_spend"]
    monthly_freq = customer_record["monthly_freq"]
    avg_basket = customer_record["avg_basket"]
    
    raw_vec = [annualized_spend, monthly_freq, avg_basket]
    scaled_vec = scaler.transform([raw_vec])
    cluster_id = kmeans.predict(scaled_vec)[0]
    return f"DYNAMIC_CLUSTER_{cluster_id}"

# Test cases: Cold-start user vs mature user
new_user = {"tenure_days": 2, "lifetime_orders": 1, "first_order_value": 1200.0}
mature_user = {"tenure_days": 180, "lifetime_orders": 8, "annual_spend": 22000.0, "monthly_freq": 3.8, "avg_basket": 5800.0}

segment_new = assign_customer_segment(new_user, scaler, kmeans)
segment_mature = assign_customer_segment(mature_user, scaler, kmeans)
```

##### 3. Executive Stakeholder Defense & Trade-off Analysis
* **Why K-Means Fails on Cold-Start Users**: Mature K-Means models expect features annualized over 12 months (`annual_spend`, `monthly_frequency`). For a user who registered yesterday and made one purchase of ₹1,200:
  * Passing `annual_spend = 1200` forces the model to misclassify them into the chronic low-value budget cluster.
  * Annualizing naive spend (`1200 × 365 = ₹438,000`) distorts them into an extreme billionaire outlier.
  * Distance-based clustering relies on stable long-term coordinate distributions. Extrapolating sparse data leads to catastrophic misallocation of marketing capital.
* **Two-Tiered Lifecycle Architecture**:
  1. *Incubation Tier (Days 0–30)*: New accounts enter rule-based onboarding workflows (Welcome Incubator or Provisional Premium based on onboarding questionnaire and basket size).
  2. *Maturation Tier (Day 30+)*: Once the customer completes ≥ 3 orders, the system computes empirical running averages and passes them into the pre-trained `StandardScaler` and `KMeans` scoring pipeline.
* **Long-Term Governance**: As the user base evolves, cluster centroids must be re-computed quarterly to capture seasonal consumption shifts, while keeping real-time inference completely decoupled via serialized scaler and centroid weight files.
