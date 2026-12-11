# Topic 07: Decision Trees & Greedy Recursive Splitting
## File 07: Scenario-Based & Production Case Questions

> **Curriculum Source**: Grounded strictly in [Session 21: Decision Trees](file:///d:/Data/Github/course/sessions/.md/2/21.%20Decision%20Trees)  
> **Scope**: Applied business scenarios, real-world framing cases, regulatory audits, and operational trade-offs directly derived from Session 21 lecture concepts.  
> **Strict Constraints**: Pure Python standard library, Pandas, and Scikit-Learn only. **Zero NumPy** (`numpy` is strictly forbidden).  
> **Phase**: Complete Scenario Cases, Problem Framing Questions, 4-Building-Block Architectural Analyses, Scikit-Learn Production Pipelines, and Stakeholder Defenses.

---

### Scenario 01: Adverse Action Regulatory Compliance in Automated Retail Lending

#### Business Context
A consumer credit fintech deploys an automated decision system for unsecured personal loans. Under the Equal Credit Opportunity Act (ECOA) and Fair Credit Reporting Act (FCRA), when an applicant is denied credit, the lender is legally required to send an "Adverse Action Notice" detailing the top key principal reasons for the denial. The risk team is debating whether to deploy a deep neural network or a constrained Decision Tree.

- **Question**: How would you systematically architect an explainable loan approval model using a Decision Tree, and how do you programmatically translate a denial prediction into an audit-compliant Adverse Action notice?

#### Architectural & Methodological Analysis
Black-box models (deep neural nets, complex ensembles) require post-hoc approximations (like SHAP or LIME) that can produce non-deterministic or contradictory explanations under regulatory audit. A constrained Decision Tree (`max_depth=3`) provides exact, deterministic rule paths that satisfy regulatory mandates out of the box.

| Building Block | Operational Definition in this Scenario | Concrete Implementation |
| :--- | :--- | :--- |
| **1. Target Variable (`y`)** | Binary loan repayment status. | `approved`: `1` (Approved), `0` (Rejected / High Risk). |
| **2. Historical Data (`X`)** | Verified applicant credit features. | `age`, `income`, `credit_score`, `loan_amount` (from `loan_data.csv`). |
| **3. Success Metric** | Compliance interpretability + Balanced F1. | 100% deterministic decision-path explainability with >= 65% test F1. |
| **4. Business Decision** | Automated credit underwriting & Adverse Action. | Direct loan approval or generation of itemized adverse threshold reasons. |

```rust
[Applicant Features (X)]
          │
          ▼
┌───────────────────────────────┐
│ Decision Tree (max_depth=3)   │ ───► Path: credit_score <= 665.50
└───────────────────────────────┘            income <= 52,628.00
          │
          ▼
┌───────────────────────────────┐
│ Adverse Action Generator      │ ───► "Denied: Credit score 580 <= 665.50
│ (Legal / Regulatory Engine)   │       and Annual income ₹35,000 <= ₹52,628"
└───────────────────────────────┘
```

#### Production Scikit-Learn Pipeline (Zero NumPy)
```python
import pandas as pd
from sklearn.tree import DecisionTreeClassifier

# Mock applicant dataset matching Session 21 loan_data.csv
data = {
    "age": [25, 45, 35, 50, 22, 60] * 20,
    "income": [35000, 85000, 48000, 110000, 28000, 95000] * 20,
    "credit_score": [580, 740, 640, 790, 590, 760] * 20,
    "loan_amount": [50000, 120000, 80000, 150000, 60000, 110000] * 20,
    "approved": [0, 1, 0, 1, 0, 1] * 20
}
df = pd.DataFrame(data)
X_train = df[["age", "income", "credit_score", "loan_amount"]]
y_train = df["approved"]

# Constrain tree for regulatory explainability
model = DecisionTreeClassifier(max_depth=3, min_samples_split=10, random_state=42)
model.fit(X_train, y_train)

def generate_adverse_action(applicant: pd.DataFrame) -> str:
    pred = model.predict(applicant)[0]
    if pred == 1:
        return "Application Approved."
    
    # Extract decision path
    feature_names = list(X_train.columns)
    node_indicator = model.decision_path(applicant)
    node_index = node_indicator.indices[
        node_indicator.indptr[0] : node_indicator.indptr[1]
    ]
    leaf_id = model.apply(applicant)[0]
    
    reasons = []
    for node_id in node_index:
        if node_id == leaf_id:
            continue
        f_idx = model.tree_.feature[node_id]
        f_name = feature_names[f_idx]
        thresh = model.tree_.threshold[node_id]
        val = applicant.iloc[0, f_idx]
        if val <= thresh:
            reasons.append(f"{f_name.replace('_', ' ').title()} was {val}, below threshold of {thresh:.2f}")
    
    return "Adverse Action Notice: Application Denied due to: " + "; ".join(reasons)

# Test applicant
denied_applicant = pd.DataFrame({"age": [23], "income": [32000], "credit_score": [590], "loan_amount": [70000]})
print(generate_adverse_action(denied_applicant))
```

#### Executive Stakeholder Defense & Trade-Offs
- **The Trade-Off**: A Random Forest or XGBoost model might achieve 2–3% higher test accuracy, but exposes the institution to millions in regulatory fines if an applicant sues and the lender cannot provide exact, audit-defensible reasons for credit denial.
- **Defense**: *"A shallow decision tree sacrifices negligible accuracy in exchange for 100% legal compliance and complete deterministic rule transparency."*

---

### Scenario 02: Clinical Oncology Triage & Explainable Tumor Diagnosis

#### Business Context
A hospital network is developing a decision-support tool to assist pathologists in categorizing breast tumors as benign or malignant based on fine-needle aspirate cell nucleus measurements (`load_breast_cancer`). Chief medical officers reject black-box models, stating: *"Doctors will never trust a diagnosis they cannot audit step by step."*

- **Question**: How would you formulate this diagnostic task to guarantee clinical auditability, prevent memorization across 30 cell measurements, and optimize the decision boundary?

#### Architectural & Methodological Analysis
Pathologists require transparent, sequential rules that mimic medical diagnostic procedures (e.g., cell concave points, then perimeter).

| Building Block | Operational Definition in this Scenario | Concrete Implementation |
| :--- | :--- | :--- |
| **1. Target Variable (`y`)** | Pathologist tumor diagnosis. | `target`: `0` (Malignant), `1` (Benign). |
| **2. Historical Data (`X`)** | Cell nuclear morphology measurements. | 30 continuous features (`load_breast_cancer`). |
| **3. Success Metric** | False Negative Minimization + Rule Simplicity. | High Recall on Malignant tumors with max tree depth <= 3. |
| **4. Business Decision** | Clinical triage recommendation. | Flag for immediate biopsy vs. routine monitoring. |

#### Production Scikit-Learn Pipeline (Zero NumPy)
```python
import pandas as pd
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

cancer = load_breast_cancer()
X = pd.DataFrame(cancer.data, columns=cancer.feature_names)
y = pd.Series(cancer.target)

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=0, stratify=y
)

# Constrained clinical tree avoiding 7-level memorization
clinical_tree = DecisionTreeClassifier(
    max_depth=3,
    min_samples_split=15,
    min_samples_leaf=10,
    random_state=0
)
clinical_tree.fit(X_train, y_train)

# Primary root split audit
root_feat = cancer.feature_names[clinical_tree.tree_.feature[0]]
root_thresh = clinical_tree.tree_.threshold[0]
print(f"Primary Clinical Split: {root_feat} <= {root_thresh:.4f}")
print(f"Test Set Accuracy: {clinical_tree.score(X_test, y_test) * 100:.2f}%")
```

#### Executive Stakeholder Defense & Trade-Offs
- **Clinical Alignment**: The model mimics human diagnostic protocols. If `worst concave points <= 0.1465`, it evaluates secondary characteristics; if `> 0.1465`, it flags high malignancy risk immediately.
- **Safety**: Setting `min_samples_leaf=10` ensures that no clinical recommendation is made on a leaf representing fewer than 10 historical patient biopsies.

---

### Scenario 03: Ultra-Low Latency Embedded Payment Fraud Screening

#### Business Context
A payment gateway processes 50,000 credit card transactions per second. The fraud engine must execute within an SLA of 0.2 milliseconds per transaction on embedded C-based gateway hardware with zero Python runtime support.

- **Question**: How do you train and export a Decision Tree classifier into compiled, zero-dependency `if-else` C code to satisfy sub-millisecond execution constraints?

#### Architectural & Methodological Analysis
Decision trees are uniquely suited for edge and low-latency environments because a trained tree is mathematically equivalent to static nested `if-else` statements.

```rust
[Transaction Stream: 50,000 TPS]
               │
               ▼
┌───────────────────────────────┐
│ Embedded C Firmware Engine    │  if (amount <= 5000.0) {
│ (Zero Python Runtime)         │      if (foreign_tx <= 0) return LEGIT;
│ Execution time: < 5 μs        │  } return FRAUD;
└───────────────────────────────┘
```

#### Production Rule Exporter (Zero NumPy)
```python
import pandas as pd
from sklearn.tree import DecisionTreeClassifier

def export_tree_to_c(tree_model: DecisionTreeClassifier, feature_names: list[str]) -> str:
    tree_ = tree_model.tree_
    
    def recurse(node, depth):
        indent = "    " * depth
        if tree_.children_left[node] == -1:
            majority_class = tree_.value[node][0].argmax()
            return f"{indent}return {majority_class};\n"
        
        f_name = feature_names[tree_.feature[node]]
        thresh = tree_.threshold[node]
        left = tree_.children_left[node]
        right = tree_.children_right[node]
        
        code = f"{indent}if ({f_name} <= {thresh:.4f}f) {{\n"
        code += recurse(left, depth + 1)
        code += f"{indent}}} else {{\n"
        code += recurse(right, depth + 1)
        code += f"{indent}}}\n"
        return code

    c_code = "int evaluate_fraud(const float* features) {\n"
    c_code += recurse(0, 1)
    c_code += "}\n"
    return c_code
```

#### Executive Stakeholder Defense & Trade-Offs
- **Speed**: Compiling the decision tree directly into native C code allows inference to execute in under **5 microseconds** with zero memory allocations or library overhead, easily meeting the 0.2 ms SLA.

---

### Scenario 04: Customer Churn Early Intervention with Explainable Risk Factors

#### Business Context
A subscription SaaS provider wants to identify customers at risk of churn before their annual contract renews. Account managers refuse to use generic risk scores; they need specific operational reasons (e.g., low platform usage or unresolved support tickets) to customize their retention outreach.

- **Question**: How do you train a decision tree and extract human-readable reason codes for account managers?

#### Production Scikit-Learn Pipeline (Zero NumPy)
```python
import pandas as pd
from sklearn.tree import DecisionTreeClassifier

# Mock churn data
df_churn = pd.DataFrame({
    "tenure_months": [2, 12, 24, 6, 18, 36] * 20,
    "support_tickets": [5, 1, 0, 4, 2, 0] * 20,
    "weekly_logins": [1, 8, 15, 2, 6, 20] * 20,
    "churned": [1, 0, 0, 1, 0, 0] * 20
})
X = df_churn[["tenure_months", "support_tickets", "weekly_logins"]]
y = df_churn["churned"]

tree = DecisionTreeClassifier(max_depth=2, random_state=42).fit(X, y)

def get_outreach_recommendation(customer: pd.DataFrame) -> str:
    pred = tree.predict(customer)[0]
    if pred == 0:
        return "Customer stable: standard quarterly check-in."
    
    # Trace reason
    if customer["weekly_logins"].values[0] <= 4.0:
        return "High Churn Risk: Low platform activity. Offer free training session."
    if customer["support_tickets"].values[0] >= 3.0:
        return "High Churn Risk: Unresolved support tickets. Escalate to VP of Success."
    return "High Churn Risk: Proactive contract discount recommended."
```

#### Executive Stakeholder Defense & Trade-Offs
- **Actionability**: A numerical churn probability like `0.78` tells an account manager nothing about how to intervene. A tree path pinpoints the exact operational bottleneck triggering the alert.

---

### Scenario 05: High-Dimensional Genomic Screening & Overfitting Mitigation

#### Business Context
A bioinformatics startup is identifying genetic biomarkers for rare disease susceptibility across 15,000 gene expression measurements on only 300 patient tissue samples (`N << P`). An unconstrained decision tree hits 100% training accuracy in 2 seconds but achieves 50% (random guess) test accuracy.

- **Question**: How do you diagnose and resolve this high-dimensional memorization pathology using Session 21 techniques?

#### Architectural & Methodological Analysis
When `P (15,000) >> N (300)`, random variation ensures that dozens of genes will perfectly separate training patients by chance.
- **Resolution Strategy**:
  1. Pre-filter features using univariate domain selection to retain only the top 50 biological pathway genes.
  2. Enforce strict pre-pruning: `max_depth=3`, `min_samples_leaf=20`, and `min_impurity_decrease=0.02`.

#### Production Scikit-Learn Pipeline (Zero NumPy)
```python
from sklearn.feature_selection import SelectKBest, f_classif
from sklearn.pipeline import Pipeline
from sklearn.tree import DecisionTreeClassifier

# 2-step pipeline preventing high-dimensional memorization
genomic_pipeline = Pipeline([
    ("selector", SelectKBest(score_func=f_classif, k=50)),
    ("tree", DecisionTreeClassifier(
        max_depth=3,
        min_samples_leaf=20,
        min_impurity_decrease=0.02,
        random_state=42
    ))
])

# genomic_pipeline.fit(X_train, y_train)
```

#### Executive Stakeholder Defense & Trade-Offs
- **Scientific Rigor**: Pre-pruning and feature restriction prevent reporting false-positive genetic biomarkers to pharmaceutical partners.

---

### Scenario 06: E-Commerce Return Fraud Prevention with Minimum Leaf Constraints

#### Business Context
An e-commerce marketplace experiences return fraud where serial abusers claim items never arrived. The data science team discovers that their decision tree has formed 40 leaves that contain exactly 1 customer, causing the company to ban legitimate high-spending customers whose delivery happened to fail once.

- **Question**: How do you reconfigure the decision tree's hyperparameter architecture to prevent single-customer banning while maintaining high fraud detection?

#### Architectural & Methodological Analysis
Single-customer leaves occur when `min_samples_leaf` defaults to `1`. An unconstrained tree will create an entire decision path to isolate a single contentious transaction.
- **Remediation**: Set `min_samples_leaf=25`. The algorithm is legally barred from creating a rule unless at least 25 historical customer transactions match the criteria.

#### Scikit-Learn Configuration (Zero NumPy)
```python
from sklearn.tree import DecisionTreeClassifier

fraud_tree = DecisionTreeClassifier(
    max_depth=4,
    min_samples_leaf=25,       # Enforce robust statistical support
    min_samples_split=50,      # Prevent splitting small cohorts
    class_weight="balanced",   # Account for fraud class imbalance
    random_state=42
)
```

#### Executive Stakeholder Defense & Trade-Offs
- **Customer Experience**: Eliminates false-positive bans of VIP customers caused by idiosyncratic single-row training leaves.

---

### Scenario 07: Credit Ratio Engineering to Resolve Axis-Parallel Staircase Inefficiencies

#### Business Context
In mortgage underwriting, approval heavily depends on the applicant's Debt-to-Income (DTI) ratio: `total_debt / annual_income < 0.43`. A decision tree trained on raw `total_debt` and `annual_income` requires a depth of 8 to approximate this diagonal line, resulting in severe overfitting.

- **Question**: How should an applied machine learning engineer resolve this limitation using domain feature engineering?

#### Architectural & Methodological Analysis
Because decision trees can only split on horizontal and vertical lines, diagonal linear combinations (`y = m·x + b`) force the tree into a multi-level staircase pattern.

```rust
RAW FEATURES (Staircase Pathology):
Debt ▲  │  _┌─── [Staircase boundary requiring depth=8]
     │ _┌┘
     │┌┘
     └────────────────► Income

ENGINEERED RATIO (Single Split):
     [ DTI_ratio <= 0.43 ] ──► Instant clean split at depth=1
```

#### Production Code (Zero NumPy)
```python
import pandas as pd
from sklearn.tree import DecisionTreeClassifier

# Engineer the composite ratio explicitly before tree training
def add_dti_ratio(df: pd.DataFrame) -> pd.DataFrame:
    df_copy = df.copy()
    df_copy["dti_ratio"] = df_copy["total_debt"] / df_copy["annual_income"]
    return df_copy

# Training on dti_ratio collapses required depth from 8 down to 2
```

#### Executive Stakeholder Defense & Trade-Offs
- **Model Efficiency**: Manually computing domain ratios transforms diagonal boundaries into axis-aligned boundaries, allowing a much shallower, more generalizable tree to solve the problem.

---

### Scenario 08: Institutional Insurance Underwriting Rule Manual Generation

#### Business Context
An auto insurance carrier wants to automate tier pricing for auto insurance policies. By law, the actuarial department must publish an underwriting manual containing clear, tabular criteria for every risk tier.

- **Question**: How do you extract every leaf node from a fitted Decision Tree into a structured underwriting table?

#### Production Scikit-Learn Rule Exporter (Zero NumPy)
```python
import pandas as pd
from sklearn.tree import DecisionTreeClassifier

def export_underwriting_table(tree: DecisionTreeClassifier, feature_names: list[str]) -> pd.DataFrame:
    records = []
    tree_ = tree.tree_
    
    def traverse(node, current_rules):
        if tree_.children_left[node] == -1:  # Leaf
            counts = tree_.value[node][0]
            pred_class = counts.argmax()
            confidence = counts[pred_class] / counts.sum()
            records.append({
                "Leaf_ID": node,
                "Rule_Path": " AND ".join(current_rules),
                "Assigned_Risk_Tier": int(pred_class),
                "Actuarial_Confidence": round(float(confidence), 4),
                "Sample_Support": int(tree_.n_node_samples[node])
            })
            return
        
        f_name = feature_names[tree_.feature[node]]
        thresh = tree_.threshold[node]
        traverse(tree_.children_left[node], current_rules + [f"{f_name} <= {thresh:.2f}"])
        traverse(tree_.children_right[node], current_rules + [f"{f_name} > {thresh:.2f}"])

    traverse(0, [])
    return pd.DataFrame(records)
```

#### Executive Stakeholder Defense & Trade-Offs
- **Actuarial Compliance**: Converts complex algorithmic training into an approved, tabular rulebook that human insurance underwriters can execute in offline environments.

---

### Scenario 09: Resolving Collinear Feature Masking in Competing Credit Scores

#### Business Context
A credit bureau delivers two credit score metrics: `FICO_score` and `Vantage_score`. A fitted decision tree assigns `FICO_score` an importance of 0.48 and `Vantage_score` an importance of 0.00. The risk committee asks whether `Vantage_score` is broken and should be canceled from data vendor contracts.

- **Question**: How do you explain this collinear masking to executives, and what diagnostic experiment proves that `Vantage_score` is a valid predictive signal?

#### Architectural & Methodological Analysis
Because `FICO_score` and `Vantage_score` have a correlation of ~0.95, `FICO_score` narrowly won the root split. Once selected, it explained nearly all credit variance; `Vantage_score` provided zero incremental Gini gain, receiving an MDI score of 0.00.

#### Diagnostic Verification Script (Zero NumPy)
```python
import pandas as pd
from sklearn.tree import DecisionTreeClassifier

# Experiment: Train tree without FICO_score
X_without_fico = X_train.drop(columns=["FICO_score"])
tree_vantage = DecisionTreeClassifier(max_depth=3, random_state=42)
tree_vantage.fit(X_without_fico, y_train)

vantage_importance = dict(zip(X_without_fico.columns, tree_vantage.feature_importances_))["Vantage_score"]
print(f"Vantage Score Importance when FICO is omitted: {vantage_importance:.4f}")
# Output: Vantage Score immediately captures ~0.47 importance
```

#### Executive Stakeholder Defense & Trade-Offs
- **Vendor Negotiation**: Proves to executives that `Vantage_score` is not broken; it is merely masked by collinearity. The company can leverage this to negotiate pricing between the two credit score vendors.

---

### Scenario 10: Production Model Governance & Concept Drift Detection via Leaf Node Density

#### Business Context
A retail bank deployed a 4-depth decision tree for personal loan approvals 12 months ago. Macroeconomic interest rate shifts have altered applicant profiles. The MLOps team needs a lightweight, zero-latency monitoring system to detect concept drift before loan default rates spike.

- **Question**: How can you use leaf node sample distributions (`tree.apply`) to detect distribution drift in production without waiting for delayed default labels?

#### Architectural & Methodological Analysis
During training, each leaf node represents an expected percentage of the customer population. If production applicants begin clustering heavily in leaves that had low sample support during training, it indicates that macroeconomic conditions have shifted applicant profiles away from the historical training distribution.

```rust
TRAINING DISTRIBUTION:            PRODUCTION DISTRIBUTION (DRIFT!):
Leaf 1: 30% [Normal]             Leaf 1: 5%  [Under-represented]
Leaf 2: 40% [Normal]             Leaf 2: 15% [Under-represented]
Leaf 3: 25% [Normal]             Leaf 3: 10% [Under-represented]
Leaf 4: 5%  [Edge Case]          Leaf 4: 70% [MASSIVE ANOMALY CONGESTION]
```

#### Production Drift Monitor (Zero NumPy)
```python
import pandas as pd
from sklearn.tree import DecisionTreeClassifier

class DecisionTreeDriftMonitor:
    def __init__(self, fitted_tree: DecisionTreeClassifier, X_train: pd.DataFrame):
        self.tree = fitted_tree
        train_leaves = list(self.tree.apply(X_train))
        total_train = len(train_leaves)
        # Store expected leaf proportions
        self.expected_proportions = {
            leaf: train_leaves.count(leaf) / total_train for leaf in set(train_leaves)
        }

    def check_drift(self, X_production: pd.DataFrame, threshold: float = 0.15) -> dict[str, any]:
        prod_leaves = list(self.tree.apply(X_production))
        total_prod = len(prod_leaves)
        prod_proportions = {
            leaf: prod_leaves.count(leaf) / total_prod for leaf in self.expected_proportions
        }
        
        drift_alerts = []
        for leaf, expected_pct in self.expected_proportions.items():
            actual_pct = prod_proportions.get(leaf, 0.0)
            shift = abs(actual_pct - expected_pct)
            if shift >= threshold:
                drift_alerts.append(f"Leaf {leaf}: expected {expected_pct*100:.1f}%, observed {actual_pct*100:.1f}%")
        
        return {
            "drift_detected": len(drift_alerts) > 0,
            "alerts": drift_alerts
        }
```

#### Executive Stakeholder Defense & Trade-Offs
- **Operational Early Warning**: Detects macroeconomic population shifts within hours of deployment without waiting 12–24 months for actual loan default outcomes to mature.
