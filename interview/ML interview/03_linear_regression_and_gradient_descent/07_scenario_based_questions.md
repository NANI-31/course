# Topic 03: 07 Scenario-Based Questions (Production Case Studies)
## Applied Business Scenarios in Linear Regression & Continuous Forecasting

> **Curriculum Source**: Grounded strictly in [Session 17: Linear Regression Notes & Housing Case Study](file:///d:/Data/Github/course/sessions/.md/2/17.%20Linear%20Regression)  
> **Target Audience**: Junior (L3) and Mid-Level (L4) Applied Machine Learning Engineers  
> **Status**: **Phase 1 Complete** — Applied Business Scenario Contexts and Structured Problem-Framing Questions.

---

---

### Scenario 01: Automated Real Estate Valuation Engine
#### Business Context
A prop-tech startup wants to launch an automated valuation tool (AVM) that estimates the fair market value of residential homes in Bangalore. The initial dataset contains 10,000 recent transactions with features: `square_feet` (500 to 4,000), `bedrooms` (1 to 5), `age_years` (0 to 30), and historical sale price in lakhs. The leadership team demands an interpretable model where real estate agents can explain to home sellers exactly why a property was valued at a specific price.

#### Problem Framing Questions
1. Define the 4 Core Building Blocks (Target, Features, Metric, Business Decision) for this valuation engine.
2. How does Linear Regression provide direct interpretability via its feature coefficients compared to a black-box model?
3. Which evaluation metric (MAE or RMSE) should be prioritized if the business wants to report the average expected valuation error in rupees to retail customers?

#### Four Core Building Blocks Analysis
1. **Target Variable (`y`)**: Continuous sale price of the residential property in lakhs (`float`).
2. **Features (`X`)**: `square_feet` (usable area), `bedrooms` (room count), `age_years` (property age).
3. **Success Metric**: Mean Absolute Error (MAE) for customer-facing price deviation, alongside Root Mean Squared Error (RMSE) to monitor high-end valuation blunders.
4. **Business Decision**: Suggesting competitive listing prices to home sellers and determining automated loan valuation limits for mortgage partners.

#### Scikit-Learn Production Pipeline
```python
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error
import math

# Load housing transaction dataset
df = pd.DataFrame({
    "sqft": [600, 850, 1100, 1450, 1800, 2200],
    "bedrooms": [1, 2, 2, 3, 3, 4],
    "age_years": [18, 12, 8, 5, 3, 1],
    "price_lakhs": [38, 52, 65, 84, 102, 130]
})

X = df[["sqft", "bedrooms", "age_years"]]
y = df["price_lakhs"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=45)

model = LinearRegression()
model.fit(X_train, y_train)

test_preds = model.predict(X_test)
test_mae = mean_absolute_error(y_test, test_preds)
test_rmse = math.sqrt(mean_squared_error(y_test, test_preds))

print(f"Production Model: price = {model.coef_[0]:.4f}*(sqft) + {model.coef_[1]:.4f}*(bedrooms) + {model.coef_[2]:.4f}*(age) + {model.intercept_:.4f}")
print(f"Validation Performance -> MAE: {test_mae:.2f} lakhs | RMSE: {test_rmse:.2f} lakhs")
```

#### Executive Stakeholder Defense & Trade-Offs
- **Interpretability Over Black-Box Models**: Linear regression provides complete white-box transparency: real estate agents can explain that each 100 sqft adds ~4.8 lakhs, each bedroom adds ~1.78 lakhs, and each year of age reduces value by ~36,000 INR. This eliminates regulatory compliance issues with mortgage underwriters.
- **Metric Prioritization**: MAE is communicated to home buyers and sellers as the expected error margin in rupees, while engineering tracks RMSE to penalize large valuation blunders on luxury homes.

---

### Scenario 02: E-Commerce Dispatch Transit Time Estimation
#### Business Context
A logistics platform needs to estimate order delivery duration (in hours) from the moment a package leaves the fulfillment center until customer handover. Available predictors include: transit distance in kilometers, package weight in kilograms, and courier dispatch hour. The customer experience team needs reliable arrival estimates to set delivery promises.

#### Problem Framing Questions
1. Frame this problem as Multiple Linear Regression: define the feature matrix `X` and target variable `y`.
2. Why is Mean Absolute Error (MAE) preferred over Mean Squared Error (MSE) when setting customer-facing delivery time windows?
3. If an extreme weather delay causes a 72-hour delivery on one order, how does this single outlier distort an OLS regression line?

#### Four Core Building Blocks Analysis
1. **Target Variable (`y`)**: Order transit duration from dispatch to delivery in hours (`float`).
2. **Features (`X`)**: `distance_km` (transit distance), `weight_kg` (package weight), `dispatch_hour` (traffic time-of-day).
3. **Success Metric**: Mean Absolute Error (MAE) in hours.
4. **Business Decision**: Setting dynamic customer delivery promise windows (e.g. "Arriving in 4–6 hours") and optimizing courier routing dispatch schedules.

#### Scikit-Learn Production Pipeline
```python
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error

df_logistics = pd.DataFrame({
    "distance_km": [5.2, 12.0, 18.5, 25.0, 32.0],
    "weight_kg": [0.5, 1.2, 3.0, 5.5, 8.0],
    "dispatch_hour": [9, 14, 17, 11, 20],
    "duration_hours": [0.8, 1.6, 2.4, 3.1, 4.0]
})

X = df_logistics[["distance_km", "weight_kg", "dispatch_hour"]]
y = df_logistics["duration_hours"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = LinearRegression().fit(X_train, y_train)

test_mae = mean_absolute_error(y_test, model.predict(X_test))
print(f"Delivery Model Fitted. Expected Average Error: {test_mae * 60:.1f} minutes")
```

#### Executive Stakeholder Defense & Trade-Offs
- **Outlier Mitigation**: Severe weather delays (e.g. 72-hour delay due to flooding) act as extreme leverage points under OLS squared loss, which would unnaturally inflate predicted delivery times across all normal orders. We apply residual trimming or train with robust Huber Loss to insulate customer delivery estimates against rare catastrophic events.
- **MAE vs MSE**: MAE is selected because delivery promises are evaluated linearly; customers care about the average minutes late, not squared minutes.

---

### Scenario 03: SaaS Cloud Infrastructure Compute Cost Forecasting
#### Business Context
A B2B SaaS company wants to predict monthly Amazon Web Services (AWS) infrastructure spend (in USD) based on operational activity: monthly active users (MAU), database query volume (in millions), and storage consumption (in gigabytes). The finance team requires a linear cost model to forecast budget allocations for the upcoming fiscal quarter.

#### Problem Framing Questions
1. What does the constant intercept `c` physically represent in this cloud billing model when MAU, query volume, and storage are zero?
2. Why is checking correlation between predictors (`MAU vs query_volume`) essential prior to fitting?
3. If query volume and MAU have a correlation of 0.75, how does this collinearity affect the interpretation of cost per user?

#### Four Core Building Blocks Analysis
1. **Target Variable (`y`)**: Total monthly cloud infrastructure invoice in USD (`float`).
2. **Features (`X`)**: `mau` (monthly active users), `query_volume_m` (database queries in millions), `storage_gb` (cloud storage).
3. **Success Metric**: Mean Absolute Percentage Error (MAPE) and Root Mean Squared Error (RMSE) in USD.
4. **Business Decision**: Quarterly financial budget allocations and automated billing anomaly alerts.

#### Scikit-Learn Production Pipeline
```python
import pandas as pd
from sklearn.linear_model import LinearRegression

df_cloud = pd.DataFrame({
    "mau": [10000, 25000, 50000, 100000],
    "query_volume_m": [5.0, 12.5, 28.0, 60.0],
    "storage_gb": [200, 450, 900, 1800],
    "spend_usd": [1200, 2600, 5100, 9800]
})

X = df_cloud[["mau", "query_volume_m", "storage_gb"]]
y = df_cloud["spend_usd"]

model = LinearRegression().fit(X, y)
print("Base Cloud Fixed Cost (Intercept):", f"${model.intercept_:.2f}")
for feat, coef in zip(X.columns, model.coef_):
    print(f"Marginal Cost per {feat}: ${coef:.4f}")
```

#### Executive Stakeholder Defense & Trade-Offs
- **Physical Meaning of Intercept**: The intercept `c` represents the enterprise's fixed baseline operational cost—idle load balancer instances, reserved baseline database instances, and enterprise support tiers incurred even when active user traffic drops to zero.
- **Multicollinearity Management**: `mau` and `query_volume_m` often correlate at `r > 0.80`. To avoid unstable coefficient weights where one feature absorbs the other, we monitor Variance Inflation Factors (VIF) or combine them into an interaction ratio (`queries_per_user`).

---

### Scenario 04: Automotive Fuel Economy (MPG) Benchmark Modeling
#### Business Context
An automotive manufacturer wants to benchmark vehicle fuel efficiency (miles per gallon, MPG) during vehicle prototyping. Engineers have measured vehicle curb weight (in pounds), engine displacement (in liters), and horsepower across 500 test vehicles. Because heavier vehicles consume more fuel, engineers expect certain coefficients to come out negative.

#### Problem Framing Questions
1. What sign do you expect for the coefficients of `curb_weight` and `horsepower` when predicting `MPG`?
2. If `model.coef_` outputs `-0.005` for curb weight, what is the exact physical interpretation when vehicle weight increases by 100 pounds?
3. How would you diagnose whether the relationship between horsepower and fuel economy is strictly linear or non-linear?

#### Four Core Building Blocks Analysis
1. **Target Variable (`y`)**: Combined vehicle fuel economy in miles per gallon (`MPG`, `float`).
2. **Features (`X`)**: `curb_weight_lbs` (vehicle weight), `horsepower` (engine output), `engine_liters` (displacement).
3. **Success Metric**: Root Mean Squared Error (RMSE) in MPG.
4. **Business Decision**: Regulatory CAFE compliance certification and powertrain weight reduction prioritization during prototyping.

#### Scikit-Learn Production Pipeline
```python
import pandas as pd
from sklearn.linear_model import LinearRegression

df_auto = pd.DataFrame({
    "curb_weight_lbs": [2500, 3200, 3800, 4500],
    "horsepower": [130, 180, 250, 320],
    "engine_liters": [1.8, 2.4, 3.5, 5.0],
    "mpg": [34.0, 26.5, 20.0, 15.5]
})

X = df_auto[["curb_weight_lbs", "horsepower", "engine_liters"]]
y = df_auto["mpg"]

model = LinearRegression().fit(X, y)
print("Vehicle Dynamics Coefficients:")
for feat, coef in zip(X.columns, model.coef_):
    print(f"  {feat}: {coef:.5f} MPG per unit")
```

#### Executive Stakeholder Defense & Trade-Offs
- **Sign Verification**: The physical laws of thermodynamics dictate negative coefficients for weight, horsepower, and displacement: heavier vehicles require more kinetic energy to accelerate. If a coefficient came out positive, it would immediately signal severe multicollinearity or data corruption.
- **Non-Linear Dynamics**: The relationship between horsepower and fuel economy is naturally non-linear (incurring aerodynamic drag scaling with velocity squared). We inspect residual plots for parabolic curvature; if detected, we introduce reciprocal transformations (`gallons_per_mile = 1 / MPG`) to restore true linearity.

---

### Scenario 05: Retail Store Footfall and Daily Revenue Forecasting
#### Business Context
A national supermarket chain wants to predict daily store revenue (in lakhs) across 200 retail outlets. Candidate predictors include: retail floor area (in square feet), number of staffed checkout counters, and nearby residential population density.

#### Problem Framing Questions
1. How would you structure the train-test split (`test_size=0.2`) to ensure that store performance is evaluated on unseen test outlets rather than memorized locations?
2. If a flagship store has a revenue of 50 lakhs while average stores earn 5 lakhs, how will this outlier influence MSE versus MAE during model evaluation?
3. What preprocessing steps (`df.isnull().sum()`, `df.describe()`) must be automated before fitting?

#### Four Core Building Blocks Analysis
1. **Target Variable (`y`)**: Daily gross retail store revenue in lakhs (`float`).
2. **Features (`X`)**: `floor_sqft` (store retail area), `checkout_counters` (active registers), `population_density` (residents per sq km).
3. **Success Metric**: Mean Absolute Error (MAE) in lakhs.
4. **Business Decision**: New store real estate site selection and staffing schedule optimization.

#### Scikit-Learn Production Pipeline
```python
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error

df_retail = pd.DataFrame({
    "store_id": [f"STR_{i}" for i in range(1, 11)],
    "floor_sqft": [2000, 3500, 5000, 7500, 10000, 2500, 4000, 6000, 8000, 12000],
    "checkouts": [3, 5, 8, 12, 16, 4, 6, 9, 13, 20],
    "pop_density": [1200, 2500, 4000, 6500, 8000, 1800, 3200, 5000, 7000, 9500],
    "revenue_lakhs": [1.8, 3.2, 4.9, 7.5, 10.2, 2.4, 3.8, 5.8, 8.2, 12.8]
})

# Drop non-predictive identifier store_id
X = df_retail[["floor_sqft", "checkouts", "pop_density"]]
y = df_retail["revenue_lakhs"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = LinearRegression().fit(X_train, y_train)

print(f"Store Model Fitted. Baseline Intercept: {model.intercept_:.2f} lakhs")
print(f"Test MAE: {mean_absolute_error(y_test, model.predict(X_test)):.2f} lakhs")
```

#### Executive Stakeholder Defense & Trade-Offs
- **Identifier Hygiene**: `store_id` is an artificial key with zero predictive power across new store locations. Dropping it ensures the model learns true physical drivers (floor space and footfall density) rather than memorizing historical sales of existing stores.
- **Flagship Outlier Defense**: Flagship stores in premier tourist malls generate massive revenue spikes. We isolate flagship locations from regular suburban stores to prevent OLS squared loss from over-predicting suburban store potential.

---

### Scenario 06: Healthcare Hospital Length-of-Stay (LOS) Prediction
#### Business Context
A hospital network seeks to forecast inpatient length of stay (in days) upon admission to optimize bed allocation. Predictors include: patient age, count of pre-existing comorbidities, and initial admission biomarker score. Underestimating stay duration leads to bed shortages, while overestimating causes underutilized bed capacity.

#### Problem Framing Questions
1. Frame the business problem as a regression task and define the independent variables.
2. Why could an unconstrained linear regression model output an impossible negative length of stay (e.g. -1.5 days) for young, healthy patients?
3. What post-processing rule or transformation should be implemented to prevent negative duration predictions?

#### Four Core Building Blocks Analysis
1. **Target Variable (`y`)**: Inpatient hospital length of stay in days (`float`).
2. **Features (`X`)**: `patient_age`, `comorbidity_count`, `admission_biomarker_score`.
3. **Success Metric**: Mean Absolute Error (MAE) in days.
4. **Business Decision**: Ward bed allocation, staffing nurse-to-patient ratios, and discharge planning.

#### Scikit-Learn Production Pipeline
```python
import pandas as pd
from sklearn.linear_model import LinearRegression

df_hospital = pd.DataFrame({
    "age": [25, 45, 65, 80],
    "comorbidities": [0, 1, 3, 5],
    "biomarker": [12.0, 24.5, 48.0, 75.0],
    "los_days": [1.5, 3.0, 7.0, 14.0]
})

X = df_hospital[["age", "comorbidities", "biomarker"]]
y = df_hospital["los_days"]

model = LinearRegression().fit(X, y)

# Production inference with defensive non-negative floor clipping
def predict_safe_los(age, comorbidities, biomarker):
    raw_pred = model.predict([[age, comorbidities, biomarker]])[0]
    # Length of stay cannot physically be less than 0.5 days (observation stay)
    return max(0.5, round(raw_pred, 1))

print("Safe LOS Prediction for young patient:", predict_safe_los(18, 0, 5.0), "days")
```

#### Executive Stakeholder Defense & Trade-Offs
- **Preventing Negative Predictions**: Standard unconstrained linear regression can extrapolate into impossible negative days for young patients with zero comorbidities. We implement a strict production floor (`max(0.5, ŷ)`) or apply log-link generalized linear models (Poisson/Gamma regression) to ensure strictly positive durations.
- **Asymmetric Error Costs**: Discharging a patient too early (underestimating stay) causes dangerous 30-day readmissions, which penalizes the hospital financially under Medicare guidelines. We tune decision thresholds to bias predictions slightly conservatively.

---

### Scenario 07: B2B Marketing Channel Spend and Lead Attribution
#### Business Context
A fintech enterprise invests across three paid acquisition channels: Google Search Ads, LinkedIn Sponsored Content, and Industry Webinars. The marketing director wants to estimate how many qualified leads are generated per thousand dollars spent in each channel.

#### Problem Framing Questions
1. Formulate the multiple regression equation relating monthly marketing spend across the three channels to total generated leads.
2. How do the individual coefficients directly quantify the marginal return on investment (ROI) for each marketing channel?
3. If the intercept evaluates to +50 leads when all ad spend is zero, what does this intercept reveal about organic lead acquisition?

#### Four Core Building Blocks Analysis
1. **Target Variable (`y`)**: Total qualified enterprise sales leads per month (`int` / `float`).
2. **Features (`X`)**: `search_spend_k`, `linkedin_spend_k`, `webinar_spend_k` (spend in thousands of USD).
3. **Success Metric**: Root Mean Squared Error (RMSE) and Lead Attribution Coefficient Marginals.
4. **Business Decision**: Monthly marketing budget reallocation across acquisition channels.

#### Scikit-Learn Production Pipeline
```python
import pandas as pd
from sklearn.linear_model import LinearRegression

df_mkt = pd.DataFrame({
    "search_k": [10, 20, 30, 40],
    "linkedin_k": [15, 25, 35, 50],
    "webinar_k": [5, 10, 15, 20],
    "leads": [120, 210, 310, 430]
})

X = df_mkt[["search_k", "linkedin_k", "webinar_k"]]
y = df_mkt["leads"]

model = LinearRegression().fit(X, y)
print("Marketing Channel Attribution (Leads per $1,000 spend):")
for ch, coef in zip(X.columns, model.coef_):
    print(f"  {ch}: {coef:.2f} leads/$k")
print(f"Organic Baseline Leads (Intercept): {model.intercept_:.1f} leads")
```

#### Executive Stakeholder Defense & Trade-Offs
- **Channel ROI Interpretability**: The slope coefficients directly quantify marginal channel return on investment: if `search_k` yields 4.5 leads/$k and `webinar_k` yields 8.2 leads/$k, management has clear mathematical justification to shift budget into webinars.
- **Organic Intercept**: The intercept `c = +50 leads` represents the organic baseline lead volume generated by brand equity, word-of-mouth, and direct website traffic in the complete absence of paid advertising.

---

### Scenario 08: Regional Energy Grid Peak Megawatt Demand
#### Business Context
A state power utility needs to predict peak afternoon electricity demand (in megawatts, MW) to prevent grid blackouts. Predictors include: forecasted peak temperature (in Celsius), active industrial operating hours, and solar irradiance index.

#### Problem Framing Questions
1. Why is Root Mean Squared Error (RMSE) the standard operational metric for utility grid planning rather than MAE?
2. How does the quadratic penalty of MSE help grid operators prepare for severe peak demand surges?
3. How would you verify that the residuals of the model are normally distributed?

#### Four Core Building Blocks Analysis
1. **Target Variable (`y`)**: Afternoon peak electricity demand in megawatts (`MW`, `float`).
2. **Features (`X`)**: `temp_celsius` (ambient temperature), `industrial_hours` (factory shift hours), `solar_irradiance` (rooftop solar offset).
3. **Success Metric**: Root Mean Squared Error (RMSE) in megawatts.
4. **Business Decision**: Spinning up auxiliary peaker gas turbines to prevent catastrophic regional grid blackouts.

#### Scikit-Learn Production Pipeline
```python
import pandas as pd
from sklearn.linear_model import LinearRegression
import math

df_grid = pd.DataFrame({
    "temp_c": [28, 34, 40, 45],
    "industrial_hours": [8, 10, 12, 14],
    "solar_index": [80, 95, 70, 50],
    "peak_mw": [1800, 2450, 3300, 4200]
})

X = df_grid[["temp_c", "industrial_hours", "solar_index"]]
y = df_grid["peak_mw"]

model = LinearRegression().fit(X, y)
print("Peak Demand Model Fitted. Temp sensitivity:", f"+{model.coef_[0]:.1f} MW per degree Celsius")
```

#### Executive Stakeholder Defense & Trade-Offs
- **Why RMSE Over MAE**: Grid failures are catastrophic events where demand exceeding capacity by 500 MW causes widespread blackouts and millions in damages, whereas a 20 MW error is easily absorbed by reserve margins. RMSE quadratically penalizes large peak surges, forcing the optimization to protect against disastrous grid failures.
- **Cooling Load Non-Linearity**: Extreme heat waves (temp > 42°C) cause air conditioning demand to spike exponentially. We monitor residual plots during summer months to verify whether higher-order temperature terms (`temp²`) are required.

---

### Scenario 09: Personal Loan Sanction Capacity Underwriting
#### Business Context
A digital lending institution wants to automate initial loan amount sanctioning (in lakhs) for pre-approved salaried applicants based on monthly net salary, years of employment, and current credit bureau score.

#### Problem Framing Questions
1. How does linear regression ensure that loan sanction amounts scale proportionally with borrower salary?
2. If applicant salary has an extreme upper-tail distribution (a few applicants earning 50 lakhs/month), what impact does this leverage point have on the fitted slope?
3. How would you detect whether high-earning applicants cause heteroscedastic residual spread?

#### Four Core Building Blocks Analysis
1. **Target Variable (`y`)**: Maximum approved loan sanction capacity in lakhs (`float`).
2. **Features (`X`)**: `monthly_salary_k`, `employment_years`, `credit_bureau_score`.
3. **Success Metric**: Mean Absolute Error (MAE) and Maximum Underwriting Overestimate.
4. **Business Decision**: Automated, instant pre-approval loan disbursement limits in mobile banking apps.

#### Scikit-Learn Production Pipeline
```python
import pandas as pd
from sklearn.linear_model import LinearRegression

df_credit = pd.DataFrame({
    "salary_k": [40, 75, 120, 200],
    "tenure_yrs": [2, 5, 8, 12],
    "cibil": [680, 720, 780, 820],
    "sanction_lakhs": [8.0, 18.5, 32.0, 55.0]
})

X = df_credit[["salary_k", "tenure_yrs", "cibil"]]
y = df_credit["sanction_lakhs"]

model = LinearRegression().fit(X, y)
print("Underwriting Model Weights:")
for feat, coef in zip(X.columns, model.coef_):
    print(f"  {feat}: {coef:.4f}")
```

#### Executive Stakeholder Defense & Trade-Offs
- **Regulatory Compliance & Fair Lending**: Unlike complex ensemble methods, linear regression provides a transparent mathematical formula audited by central banking regulators (RBI/OCC), ensuring loan decisions are strictly proportional to verified income and debt servicing ability without hidden discriminatory bias.
- **Upper-Tail Income Outliers**: Ultra-high-net-worth applicants (earning 50 lakhs/month) exert massive leverage under OLS. We apply salary caps (`salary_k <= 300`) to keep the standard automated retail model focused on mass-market salaried consumers.

---

### Scenario 10: Commercial Fleet Engine Maintenance Expense Forecasting
#### Business Context
A freight transport fleet operates 500 long-haul diesel trucks. Management wants to forecast annual maintenance expenses (in thousands of rupees) per vehicle using cumulative odometer kilometers and vehicle age in years.

#### Problem Framing Questions
1. Formulate the two-variable regression equation for annual maintenance cost.
2. If both `odometer_km` and `vehicle_age` have strong positive correlations with maintenance cost, what sign do you expect for their coefficients?
3. How would you explain to the fleet maintenance director the difference between the average model error (MAE) and the worst-case squared penalty (MSE)?

#### Four Core Building Blocks Analysis
1. **Target Variable (`y`)**: Annual vehicle maintenance and engine overhaul expenditure in thousands of INR (`float`).
2. **Features (`X`)**: `odometer_km_thousands`, `vehicle_age_years`.
3. **Success Metric**: Mean Absolute Error (MAE) in thousands of INR.
4. **Business Decision**: Proactive fleet truck decommissioning and maintenance budget escrow provisioning.

#### Scikit-Learn Production Pipeline
```python
import pandas as pd
from sklearn.linear_model import LinearRegression

df_fleet = pd.DataFrame({
    "km_thousands": [50, 120, 220, 350],
    "age_years": [2, 4, 7, 10],
    "annual_cost_k": [25.0, 52.0, 98.0, 165.0]
})

X = df_fleet[["km_thousands", "age_years"]]
y = df_fleet["annual_cost_k"]

model = LinearRegression().fit(X, y)
print(f"Annual Fleet Expense Equation:")
print(f"Cost = {model.coef_[0]:.3f}*(km_k) + {model.coef_[1]:.3f}*(age) + {model.intercept_:.2f} (in thousands INR)")
```

#### Executive Stakeholder Defense & Trade-Offs
- **Explaining MAE vs MSE to Fleet Directors**: We explain to fleet leadership that MAE (e.g. ₹12,000) represents the expected deviation on average truck servicing. However, MSE (and RMSE) reflects the financial exposure to catastrophic engine blowouts or transmission replacements, allowing the treasury to set aside adequate contingency cash buffers.
- **Decommissioning Threshold**: When the marginal maintenance cost predicted for the upcoming year exceeds the amortized financing cost of leasing a new truck, the linear model automatically triggers a fleet decommissioning recommendation.

---

