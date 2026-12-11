# Topic 05: Logistic Regression & Decision Boundaries
## File 07: Real-World Scenario & Architectural System Challenges

> **Curriculum Source**: Grounded strictly in [Session 19: Logistic Regression](file:///d:/Data/Github/course/sessions/.md/2/19.%20Logistic%20Regression)  
> **Orientation**: End-to-end production architecture, business trade-off modeling, regulatory compliance, low-latency microservices, and live monitoring.  
> **Strict Constraints**: Pure Python standard library (`math`, `random`, `json`), Pandas, and Scikit-Learn only. **Zero NumPy** (`numpy` is strictly forbidden).  
> **Phase**: Complete Scenario Profiles, Business Contexts, Technical Architecture Designs, Production Code Implementations, and Operational Trade-Off Analyses.

---

### Scenario 01: Retail Bank Automated Loan Underwriting Engine (Asymmetric Cost Optimization)

#### Production Context & Business Constraints
A retail bank processes 50,000 personal loan applications per month. Approving an applicant who defaults (FN on risk) costs the bank the full loan loss (\10,000). Rejecting an applicant who would have repaid (FPon risk) costs the bank the lost interest margin (\600). The default 0.5 threshold causes excessive default losses.

#### System Requirements
1. Design an automated decision pipeline using `LogisticRegression` that estimates default probability.
2. Formulate the cost function and compute the mathematically optimal decision threshold τ^*.
3. Build a three-tier triage system: Auto-Approve, Manual Human Underwriter Review, and Auto-Reject.

#### Technical Architecture & Production Solution
From Bayesian decision theory:
τ^* = (Cost(FP)) / (Cost(FP) + Cost(FN)) = (600) / (600 + 10000) = (600) / (10600) ≈ 0.0566
The bank should flag an applicant as high default risk if their default probability exceeds **5.66%**, not 50%.

```python
import pandas as pd
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

class LoanUnderwritingEngine:
    def __init__(self, low_threshold=0.03, high_threshold=0.08):
        self.low_thresh = low_threshold    # Below 3%: Auto-Approve
        self.high_thresh = high_threshold  # Above 8%: Auto-Reject
        self.pipeline = Pipeline([
            ("scaler", StandardScaler()),
            ("classifier", LogisticRegression(class_weight="balanced", random_state=42))
        ])

    def fit(self, X_train: pd.DataFrame, y_train: pd.Series):
        self.pipeline.fit(X_train, y_train)
        return self

    def decide(self, X_new: pd.DataFrame) -> pd.DataFrame:
        raw_probs = self.pipeline.predict_proba(X_new)
        default_probs = [float(row[1]) for row in raw_probs]
        
        decisions = []
        for p in default_probs:
            if p < self.low_thresh:
                decisions.append("AUTO_APPROVE")
            elif p > self.high_thresh:
                decisions.append("AUTO_REJECT")
            else:
                decisions.append("MANUAL_UNDERWRITER_REVIEW")
                
        return pd.DataFrame({
            "default_risk_prob": default_probs,
            "decision": decisions
        }, index=X_new.index)
```

---

### Scenario 02: High-Traffic E-Commerce Visitor Conversion Triage System

#### Production Context & Business Constraints
An e-commerce platform receives 200,000 active sessions during a Black Friday sale. The marketing team has a fixed budget to issue 10,000 instant 20% discount vouchers. Giving vouchers to visitors who would buy anyway wastes margin; giving vouchers to visitors with 0% interest wastes vouchers.

#### System Requirements
1. Ingest real-time session features (`time_on_site_min`, `pages_viewed`, `discount_pct`, `is_returning`).
2. Rank visitors by conversion lift propensity using calibrated Logistic Regression probabilities.
3. Isolate the target "persuadable" visitor band (P ∈ [0.40, 0.70]) for dynamic coupon dispatching.

#### Technical Architecture & Production Solution
```python
import pandas as pd
from sklearn.pipeline import Pipeline

def dispatch_targeted_vouchers(model: Pipeline, live_sessions: pd.DataFrame, max_vouchers: int = 10000) -> list:
    # 1. Predict conversion probability
    raw_probs = model.predict_proba(live_sessions)
    live_sessions["conv_prob"] = [float(row[1]) for row in raw_probs]
    
    # 2. Filter persuadable visitors: exclude guaranteed buyers (>0.75) and disinterested (<0.35)
    persuadable = live_sessions[
        (live_sessions["conv_prob"] >= 0.35) & (live_sessions["conv_prob"] <= 0.75)
    ].copy()
    
    # 3. Sort by priority score and select top N
    persuadable = persuadable.sort_values(by="conv_prob", ascending=False)
    targeted_users = persuadable.head(max_vouchers)
    return targeted_users.index.tolist()
```

---

### Scenario 03: Real-Time Credit Card Fraud Alert Screening (Severe Imbalance & Latency)

#### Production Context & Business Constraints
A payment gateway processes 5,000 transactions per second. Fraud occurs in only 0.1% of transactions (1 in 1,000). The inference latency SLA is under 5 milliseconds. Missing a fraudulent transaction (FN) incurs chargeback fees and merchant penalties.

#### System Requirements
1. Design a lightweight Logistic Regression serving pipeline meeting the 5ms SLA without heavy array dependencies.
2. Mitigate the 99.9:0.1 class imbalance during training without distorting inference latency.
3. Ensure numerical stability against large dollar amounts.

#### Technical Architecture & Production Solution
- **Latency Strategy**: Tree ensembles and deep nets introduce multi-millisecond tree traversals. Logistic Regression requires only a single vector dot-product: z = wᵀ x + b, which executes in sub-millisecond pure Python `math.exp()`.
- **Imbalance Strategy**: Use `class_weight='balanced'` during training to penalize minority misclassifications, and lower decision threshold to τ = 0.05.

```python
import math
from sklearn.linear_model import LogisticRegression

class FastInferenceFraudService:
    def __init__(self, weights: list[float], intercept: float, scaler_mean: list[float], scaler_scale: list[float], threshold: float = 0.05):
        # Pre-cache raw Python float lists for ultra-fast dot product
        self.w = [float(x) for x in weights]
        self.b = float(intercept)
        self.mean = [float(x) for x in scaler_mean]
        self.scale = [float(x) for x in scaler_scale]
        self.tau = float(threshold)

    def predict_transaction(self, raw_features: list[float]) -> tuple[float, int]:
        # Manual standardized dot product using pure Python math
        scaled_x = [(x - m) / s for x, m, s in zip(raw_features, self.mean, self.scale)]
        z = sum(w * x for w, x in zip(self.w, scaled_x)) + self.b
        
        # Fast sigmoid
        if z < -40.0:
            prob_fraud = 0.0
        elif z > 40.0:
            prob_fraud = 1.0
        else:
            prob_fraud = 1.0 / (1.0 + math.exp(-z))
            
        is_fraud = 1 if prob_fraud >= self.tau else 0
        return prob_fraud, is_fraud
```

---

### Scenario 04: Subscription SaaS Churn Early Warning System (Odds Ratio Explainability)

#### Production Context & Business Constraints
A B2B SaaS platform wants to predict which enterprise customers are likely to cancel their subscriptions in the next 60 days. Customer Success Managers (CSMs) refuse to use "black-box" models; they demand exact feature contributions explaining *why* a customer is flagged so they can tailor intervention calls.

#### System Requirements
1. Build an interpretable `LogisticRegression` pipeline using standardized engagement features.
2. Extract the Odds Ratios to quantify how support tickets, tenure, and login drops impact churn.
3. Generate automated human-readable explanation statements for each at-risk customer.

#### Technical Architecture & Production Solution
```python
import pandas as pd
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

class ExplainableChurnModel:
    def __init__(self, feature_names: list[str]):
        self.features = feature_names
        self.model = Pipeline([
            ("scaler", StandardScaler()),
            ("logreg", LogisticRegression(random_state=42))
        ])

    def fit(self, X_train: pd.DataFrame, y_train: pd.Series):
        self.model.fit(X_train, y_train)
        self.coefs = [float(w) for w in self.model.named_steps["logreg"].coef_[0]]
        self.intercept = float(self.model.named_steps["logreg"].intercept_[0])
        return self

    def explain_customer(self, customer_row: pd.Series) -> dict:
        scaled_df = self.model.named_steps["scaler"].transform(customer_row.to_frame().T)
        scaled_values = [float(x) for x in scaled_df[0]]
        
        contributions = [x * w for x, w in zip(scaled_values, self.coefs)]
        max_idx = contributions.index(max(contributions))
        top_factor = self.features[max_idx]
        
        prob = float(self.model.predict_proba(customer_row.to_frame().T)[0, 1])
        return {
            "churn_probability": round(prob, 4),
            "primary_churn_driver": top_factor,
            "driver_impact_score": round(contributions[max_idx], 4)
        }
```

---

### Scenario 05: Hospital Patient Readmission Risk Scoring (Clinical Interpretability & Strict Scaling)

#### Production Context & Business Constraints
Under federal healthcare guidelines, hospitals are penalized if congestive heart failure patients are readmitted within 30 days. Medical doctors will only adopt clinical risk scores that are transparent, monotonic, and verifiable against established medical baselines.

#### System Requirements
1. Train a Logistic Regression model on patient clinical attributes (`age`, `prior_admissions`, `systolic_bp`, `creatinine`).
2. Verify that all clinical coefficients have medically logical signs (e.g., prior admissions must increase readmission probability).
3. Ensure zero data leakage across historical patient folds.

#### Technical Architecture & Production Solution
```python
import pandas as pd
from sklearn.model_selection import StratifiedKFold, cross_validate
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

def train_verified_clinical_model(X: pd.DataFrame, y: pd.Series):
    pipeline = Pipeline([
        ("scaler", StandardScaler()),
        ("classifier", LogisticRegression(C=0.5, penalty="l2", random_state=42))
    ])
    
    # 5-fold Stratified Cross Validation
    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
    cv_results = cross_validate(pipeline, X, y, cv=cv, scoring=["accuracy", "roc_auc"])
    
    # Fit final pipeline
    pipeline.fit(X, y)
    coefs = list(pipeline.named_steps["classifier"].coef_[0])
    
    # Clinical Sanity Check: Prior admissions must have positive coefficient
    admissions_idx = list(X.columns).index("prior_admissions")
    if coefs[admissions_idx] <= 0:
        raise ValueError("Clinical validation failed: prior_admissions weight must be strictly positive!")
        
    return pipeline, cv_results
```

---

### Scenario 06: Multi-Tier Customer Spending Classification (`budget`, `mid`, `premium`)

#### Production Context & Business Constraints
A retail analytics firm segments shoppers into three distinct spending tiers: `budget`, `mid`, and `premium`. The optimization engine must allocate ad spend across all three segments dynamically based on class probability distributions.

#### System Requirements
1. Implement a multiclass Logistic Regression model using the Softmax link function.
2. Address solver convergence issues by configuring `max_iter=1000` and `StandardScaler`.
3. Safely map probability predictions using `model.classes_` to eliminate label ordering confusion.

#### Technical Architecture & Production Solution
```python
import pandas as pd
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

def build_multiclass_segmenter(X_train: pd.DataFrame, y_train: pd.Series) -> Pipeline:
    pipeline = Pipeline([
        ("scaler", StandardScaler()),
        ("softmax_classifier", LogisticRegression(
            multi_class="multinomial",
            solver="lbfgs",
            max_iter=1000,
            random_state=42
        ))
    ])
    pipeline.fit(X_train, y_train)
    return pipeline

def predict_segments_with_labels(pipeline: Pipeline, X_new: pd.DataFrame) -> pd.DataFrame:
    model = pipeline.named_steps["softmax_classifier"]
    raw_probs = pipeline.predict_proba(X_new)
    
    classes = list(model.classes_)
    rows = []
    preds = []
    
    for row in raw_probs:
        prob_list = [float(p) for p in row]
        rows.append(prob_list)
        preds.append(classes[prob_list.index(max(prob_list))])
        
    df_probs = pd.DataFrame(rows, columns=[f"prob_{c}" for c in classes], index=X_new.index)
    df_probs["predicted_segment"] = preds
    return df_probs
```

---

### Scenario 07: Handling Extreme Wealth & Income Outliers for Mortgage Underwriting

#### Production Context & Business Constraints
A mortgage lender evaluates applicants where 99% earn between \40k and \150k, but ultra-high-net-worth applicants earn over \$10,000,000. Fitting an OLS regression model causes the regression line to distort severely, misclassifying middle-income borrowers near the approval cutoff.

#### System Requirements
1. Demonstrate why Logistic Regression handles high-income leverage points without tilting the decision boundary.
2. Apply `RobustScaler` to prevent extreme outliers from compressing median feature scales during standardization.
3. Compare decision boundary stability against OLS.

#### Technical Architecture & Production Solution
```python
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import RobustScaler
from sklearn.linear_model import LogisticRegression

def build_outlier_robust_mortgage_model() -> Pipeline:
    # RobustScaler uses median and Interquartile Range (IQR), immune to extreme billionaires
    # LogisticRegression squashes confident applicants to probability 1.0, generating zero loss gradient
    pipeline = Pipeline([
        ("robust_scaler", RobustScaler()),
        ("classifier", LogisticRegression(C=1.0, random_state=42))
    ])
    return pipeline
```

---

### Scenario 08: Regulatory Compliance & Adverse Action Notices (ECOA / FCRA)

#### Production Context & Business Constraints
Under the Equal Credit Opportunity Act (ECOA) and Fair Credit Reporting Act (FCRA), when a bank denies a credit application based on an automated algorithm, it is legally required to provide the applicant with the **top 4 specific reasons** (key principal factors) that adversely affected their credit decision.

#### System Requirements
1. Design an explainability engine that extracts applicant-level adverse factors from a fitted `LogisticRegression`.
2. Compute the negative contribution of each feature to the linear score z.
3. Return the top 4 adverse factors translated into regulatory-compliant explanations.

#### Technical Architecture & Production Solution
```python
import pandas as pd

def generate_adverse_action_reasons(model_pipeline, applicant_features: pd.Series, top_n: int = 4) -> list[str]:
    scaler = model_pipeline.named_steps["scaler"]
    classifier = model_pipeline.named_steps["classifier"]
    
    # 1. Transform features to standard scale
    feature_names = list(applicant_features.index)
    x_scaled = [float(v) for v in scaler.transform(applicant_features.to_frame().T)[0]]
    weights = [float(w) for w in classifier.coef_[0]]
    
    # 2. Linear feature contribution: w_j * x_scaled_j
    # For approval model: negative contribution pulls z down, causing rejection
    contributions = [w * x for w, x in zip(weights, x_scaled)]
    
    factor_pairs = list(zip(feature_names, contributions))
    # Sort ascending: lowest negative scores contributed most to rejection
    factor_pairs.sort(key=lambda item: item[1])
    
    adverse_reasons = [item[0] for item in factor_pairs[:top_n]]
    return adverse_reasons
```

---

### Scenario 09: Ultra-Low-Latency Edge Deployment (< 1 Millisecond SLA)

#### Production Context & Business Constraints
An ad exchange server must bid on display ads within 1 millisecond. Loading full Scikit-Learn or Pandas environments in the C++ or Rust edge service introduces excessive overhead and runtime bloat.

#### System Requirements
1. Export fitted `LogisticRegression` weights (w) and intercept (b) as a lightweight JSON configuration.
2. Implement a zero-dependency Python / C++ evaluation function that computes the linear dot product and sigmoid.
3. Verify output equivalence to Scikit-Learn within 10^{-8} tolerance.

#### Technical Architecture & Production Solution
```python
import json
import math
from sklearn.linear_model import LogisticRegression

def export_model_to_json(model: LogisticRegression, feature_names: list[str], filepath: str):
    config = {
        "model_type": "LogisticRegression",
        "intercept": float(model.intercept_[0]),
        "weights": {name: float(w) for name, w in zip(feature_names, model.coef_[0])}
    }
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(config, f, indent=2)

# Lightweight Edge Inference Function (Pure Python standard math only)
def edge_inference(feature_vector: dict[str, float], config: dict) -> float:
    z = config["intercept"]
    for feat, val in feature_vector.items():
        z += config["weights"].get(feat, 0.0) * val
        
    # Fast sigmoid
    if z < -40.0:
        return 0.0
    if z > 40.0:
        return 1.0
    return 1.0 / (1.0 + math.exp(-z))
```

---

### Scenario 10: Post-Deployment Concept Drift & Threshold Recalibration

#### Production Context & Business Constraints
A lending model deployed in 2024 was calibrated on a 5% baseline default rate. During an economic downturn in 2026, applicant debt ratios rise, and overall defaults increase to 12%. Because the market distribution shifted, the static 0.5 decision threshold results in massive credit losses.

#### System Requirements
1. Design a monitoring service that tracks predicted probability drift versus actual observed defaults over monthly rolling windows.
2. Implement automated threshold recalibration without importing `numpy`.
3. Trigger automated retraining alerts when the Population Stability Index (PSI) exceeds $0.25.

#### Technical Architecture & Production Solution
```python
import math

def compute_population_stability_index(expected_probs: list[float], actual_probs: list[float], num_bins: int = 10) -> float:
    # 1. Define 10 uniform probability bins: [0.0, 0.1), [0.1, 0.2), ..., [0.9, 1.0]
    bin_edges = [i / float(num_bins) for i in range(num_bins + 1)]
    
    expected_counts = [0] * num_bins
    actual_counts = [0] * num_bins
    
    for p in expected_probs:
        idx = min(int(p * num_bins), num_bins - 1)
        expected_counts[idx] += 1
        
    for p in actual_probs:
        idx = min(int(p * num_bins), num_bins - 1)
        actual_counts[idx] += 1
        
    n_exp = len(expected_probs)
    n_act = len(actual_probs)
    
    # 2. Compute PSI with smoothing epsilon
    psi = 0.0
    eps = 1e-4
    for e_cnt, a_cnt in zip(expected_counts, actual_counts):
        e_pct = max(e_cnt / n_exp, eps)
        a_pct = max(a_cnt / n_act, eps)
        psi += (a_pct - e_pct) * math.log(a_pct / e_pct)
        
    return float(psi)
```
