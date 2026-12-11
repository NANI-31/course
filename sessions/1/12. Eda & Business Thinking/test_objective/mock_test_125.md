# Mock Test — EDA & Business Thinking (125 Questions)

### 1. Question

An analyst receives a new retail CSV file and immediately builds a scatter plot of two numeric columns without inspecting `df.shape`, `df.dtypes`, or `df.describe()` first.

Why is skipping the initial EDA checklist considered a risky practice?

- [ ] **A.** Matplotlib refuses to render scatter plots if `df.describe()` has not been called beforehand.
- [ ] **B.** A chart can appear visually valid while concealing data type errors, unexpected row counts, or missing columns.
- [ ] **C.** Calling `df.shape` automatically drops duplicate rows that would otherwise distort scatter plots.
- [ ] **D.** `df.dtypes` converts `object` columns into `float64` so that plotting functions do not fail.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Matplotlib plots DataFrame columns regardless of whether `df.describe()` was executed earlier.
- **Option B (Correct):** As highlighted in the EDA checklist, skipping straight to charts without checking `shape`, `dtypes`, and `describe()` can hide data type errors, truncated loads, or entirely missing columns behind a seemingly normal plot.
- **Option C (Incorrect):** `df.shape` is a read-only tuple attribute returning `(rows, columns)` and never modifies or drops rows.
- **Option D (Incorrect):** `df.dtypes` only inspects and reports column data types; it does not perform type conversion.

</details>

---

### 2. Question

Consider the repeatable six-step EDA checklist for examining an unfamiliar dataset before modeling or reporting.

Which of the following statements accurately describe steps in the standard EDA checklist?

- [ ] **A.** Checking shape and types answers how large the dataset is and what kind of data each column holds.
- [ ] **B.** Checking missing values determines what is absent and whether that absence matters for analysis.
- [ ] **C.** Checking distribution shape reveals whether values are symmetric, skewed, or clustered unevenly.
- [ ] **D.** Checking relationships proves which column directly causes changes in another column.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Shape and types verify dataset dimensions `(rows, columns)` and column representations (`int`, `float`, `object`).
- **Option B (Correct):** Missing-value checks identify absent entries (`isnull().sum()`) and prompt evaluation of their impact.
- **Option C (Correct):** Distribution analysis examines spread, symmetry, skewness, and clustering rather than relying solely on averages.
- **Option D (Incorrect):** Checking relationships (such as correlation) measures how columns move together, which does not prove causation.

</details>

---

### 3. Question

During an initial check on an order amounts column (`amount`), an analyst obtains:

```rust
mean:   721.25
median: 500.00
```

What does this gap between the mean and the median most strongly indicate about the `amount` column?

- [ ] **A.** The distribution is roughly symmetric around 500.
- [ ] **B.** Extreme high value(s) are pulling the mean upward, creating right-skewness.
- [ ] **C.** Most values are clustered above 721.25, with a long tail of low values pulling the median down.
- [ ] **D.** The column contains an equal number of positive and negative values.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** In a roughly symmetric distribution, the mean and median are close together, not separated by more than 220 units.
- **Option B (Correct):** When the mean (`721.25`) is substantially higher than the median (`500.00`), extreme high values (a right tail) are pulling the average upward while the middle value remains anchored at 500.
- **Option C (Incorrect):** A long tail of low values pulls the mean *below* the median (left-skewed), not above it.
- **Option D (Incorrect):** Order amounts are positive and right-skewed; symmetric positive/negative values would yield a mean near zero.

</details>

---

### 4. Question

An e-commerce dataset shows a column where 95% of transactions range between ₹450 and ₹530, while one bulk order is recorded at ₹5,000.

Which actions represent sound EDA practice when handling this ₹5,000 outlier?

- [ ] **A.** Automatically delete any point outside `[Q1 - 1.5 × IQR, Q3 + 1.5 × IQR]` before inspecting it.
- [ ] **B.** Investigate whether the value is a data-entry error, a broken process, or a rare but real bulk order.
- [ ] **C.** Keep the outlier if it represents a genuine bulk sale, while noting or analyzing it separately from typical orders.
- [ ] **D.** Report the median alongside or instead of the mean when summarizing typical order size.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B, C, D**

#### Explanations:
- **Option A (Incorrect):** Blindly deleting every statistical outlier can silently erase real, high-value business events like a major sale.
- **Option B (Correct):** Always inspect *why* an outlier exists—error, broken process, or valid rare event—before deciding how to treat it.
- **Option C (Correct):** Real rare events (such as a legitimate bulk order) should be preserved and noted separately rather than discarded.
- **Option D (Correct):** Because a single extreme high value inflates the mean, reporting the median gives an accurate picture of the typical order.

</details>

---

### 5. Question

Consider three real-world variables:
1. Household income in a city
2. Exam scores where most students score 85–98 out of 100 and a few score 20
3. Adult human heights in a large homogeneous sample

How do the mean and median typically compare across these three distributions?

- [ ] **A.** Household income: Mean > Median; Exam scores: Mean < Median; Heights: Mean ≈ Median
- [ ] **B.** Household income: Mean < Median; Exam scores: Mean > Median; Heights: Mean ≈ Median
- [ ] **C.** Household income: Mean ≈ Median; Exam scores: Mean > Median; Heights: Mean < Median
- [ ] **D.** Household income: Mean > Median; Exam scores: Mean > Median; Heights: Mean < Median

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Income has a long tail of very high earners (right-skewed: Mean > Median); ceiling-clustered exam scores have a long tail of low scores (left-skewed: Mean < Median); adult heights are roughly symmetric (Mean ≈ Median).
- **Option B (Incorrect):** The directions for income (right-skew) and ceiling exam scores (left-skew) are reversed.
- **Option C (Incorrect):** Income is strongly right-skewed rather than symmetric, and heights are roughly symmetric.
- **Option D (Incorrect):** Ceiling exam scores with low outliers are left-skewed (`Mean < Median`), not right-skewed.

</details>

---

### 6. Question

A retail analytics dashboard reports a Pearson correlation of `0.91` between monthly ice cream sales and monthly sunburn cases.

Which statements correctly interpret this finding?

- [ ] **A.** Eating ice cream causes sunburn, because the correlation is above `0.90`.
- [ ] **B.** Ice cream sales and sunburn cases rise and fall together strongly in a linear pattern.
- [ ] **C.** A third confounding factor, such as warm sunny weather or summer season, likely drives both variables.
- [ ] **D.** The correlation confirms a positive monotonic linear relationship, which serves as a hypothesis worth investigating rather than proof of causation.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B, C, D**

#### Explanations:
- **Option A (Incorrect):** Correlation does not imply causation, regardless of how close `r` is to `1.0`.
- **Option B (Correct):** A Pearson correlation of `0.91` indicates a strong positive linear association where both variables increase together.
- **Option C (Correct):** Seasonality/hot weather is a classic lurking variable driving both higher ice cream demand and greater sun exposure.
- **Option D (Correct):** In business EDA, strong correlation identifies an association or hypothesis to test, not causal proof.

</details>

---

### 7. Question

A marketing team observes that `Discount` and `Profit` in a retail dataset have a Pearson correlation close to `0` (or weak negative `-0.219`), while a scatter plot shows complex non-uniform patterns across discount tiers.

What limitation of Pearson correlation must the analyst keep in mind?

- [ ] **A.** Pearson correlation can only be computed on integer columns, not floating-point columns.
- [ ] **B.** Pearson correlation only measures the strength and direction of linear relationships, so it can miss non-linear patterns.
- [ ] **C.** Pearson correlation always returns values between `0` and `+1`, hiding negative relationships.
- [ ] **D.** Pearson correlation automatically removes outliers before computing covariance.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Pearson correlation works on any numeric variables (`int64` or `float64`).
- **Option B (Correct):** Pearson `r` strictly quantifies linear association; variables with strong curved or threshold-based non-linear patterns may still show weak linear correlation.
- **Option C (Incorrect):** Pearson correlation ranges from `-1` (perfect negative linear) to `+1` (perfect positive linear).
- **Option D (Incorrect):** Pearson correlation uses all non-null observations and is actually sensitive to outliers; it does not remove them.

</details>

---

### 8. Question

An e-commerce product manager tracks a four-stage user journey: `Visited site` → `Added to cart` → `Started checkout` → `Completed purchase`.

Which statements correctly describe funnel analysis and conversion rates?

- [ ] **A.** Step-to-step conversion rate measures the percentage of users advancing from one stage directly to the next stage.
- [ ] **B.** Top-of-funnel conversion rate measures the percentage of initial visitors who reach a given downstream stage.
- [ ] **C.** A massive drop between `Started checkout` and `Completed purchase` points toward friction in payment, shipping cost reveal, or checkout length.
- [ ] **D.** A funnel automatically groups users by the calendar month in which they first signed up.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Stage-over-stage conversion (`users[i] / users[i-1] * 100`) pinpoints where the sharpest step drop-off occurs.
- **Option B (Correct):** Conversion from top (`users[i] / users[0] * 100`) shows overall end-to-end yield (e.g., 12% of visitors purchasing).
- **Option C (Correct):** Checkout drop-offs raise targeted business questions about payment failures, surprise fees, or overly long checkout flows.
- **Option D (Incorrect):** Grouping users by join date is **cohort analysis**, not funnel analysis.

</details>

---

### 9. Question

A subscription fitness app celebrates signing up 100 new members every month, yet total active paying users stops growing after two months. Leadership tracks only a single company-wide average retention metric across all historical signups.

Why is cohort retention analysis superior to a single company-wide retention number here?

- [ ] **A.** Cohort analysis groups users by when they joined, allowing fair comparison across different starting months.
- [ ] **B.** A single overall retention average blurs whether newer cohorts are retaining better or worse than older cohorts.
- [ ] **C.** Cohort tables allow tracking each join group at identical lifecycle ages (Month 0, Month 1, Month 2).
- [ ] **D.** Cohort tables guarantee that Month 2 retention will always exceed Month 1 retention.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Cohort thinking groups users by join period (e.g., Jan cohort vs Feb cohort) so each group's stickiness is compared fairly.
- **Option B (Correct):** Averaging across all signups hides improving or deteriorating retention trends over time.
- **Option C (Correct):** Aligning cohorts on `month_number` (0, 1, 2, ...) compares users at equivalent tenure since signup.
- **Option D (Incorrect):** Retention normally stays flat or declines over time (Month 2 ≤ Month 1) unless churned users reactivate.

</details>

---

### 10. Question

In the mental model of Exploratory Data Analysis presented in the lecture notes, how do business curiosity and Python code relate to each other?

Which statement best captures the core EDA workflow philosophy?

- [ ] **A.** Write every standard Matplotlib chart first, then invent business questions to match whichever plot looks prettiest.
- [ ] **B.** Form a specific curiosity-driven question about the data or business first, then write the Pandas/Matplotlib code needed to answer it.
- [ ] **C.** Focus exclusively on numeric columns and ignore categorical columns because categories cannot inform business decisions.
- [ ] **D.** Avoid filtering rows to inspect extreme values because individual transactions never reveal useful insights.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Writing plots blindly before asking questions leads to unfocused exploration; the question must drive the code.
- **Option B (Correct):** As emphasized in the notes, **the question comes before the code**—EDA treats every column as a witness with a story and uses code/plots to answer concrete questions.
- **Option C (Incorrect):** Categorical columns (such as `Ship Mode`, `Segment`, `Category`) frequently uncover critical business structure like shipping tiers and segment mix.
- **Option D (Incorrect):** Inspecting extremes (such as max profit or max loss rows) immediately reveals specific products, segments, or discount failures behind anomalies.

</details>

---

### 11. Question

A business dashboard displays a single KPI card reading: `"Conversion Rate: 12%"`.

Why is this metric insufficient by itself for making a business decision?

- [ ] **A.** A 12% conversion rate is mathematically impossible in any e-commerce funnel.
- [ ] **B.** A metric without context (historical trend, target benchmark, or competitor baseline) cannot tell you whether 12% is good, bad, or changing.
- [ ] **C.** Conversion rate is only valid when multiplied by skewness.
- [ ] **D.** Conversion rate cannot be interpreted unless `Country` has at least two unique values.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** A 12% top-to-bottom conversion rate (e.g., 1,200 purchases out of 10,000 site visits) is completely normal and realistic.
- **Option B (Correct):** As noted in Section H of the Pre-Notes, a metric without context is just a number; 12% only becomes actionable when compared against last month, a goal, or an industry benchmark.
- **Option C (Incorrect):** Skewness describes distribution asymmetry and is never multiplied into conversion rate.
- **Option D (Incorrect):** Conversion rate depends on funnel user counts, not the cardinality of `Country`.

</details>

---

### 12. Question

When configuring Matplotlib figures, a junior analyst writes:

```python
plt.figure(figsize=(8, 5))
```

What do the numbers `8` and `5` in `figsize=(8, 5)` specify?

- [ ] **A.** 8 pixels wide by 5 pixels tall
- [ ] **B.** 8 centimeters wide by 5 centimeters tall
- [ ] **C.** 8 inches wide by 5 inches tall
- [ ] **D.** 8 columns wide by 5 rows tall in a subplot grid

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Matplotlib `figsize` is not specified in pixels (pixel size equals `figsize * dpi`, e.g., 800×500 at 100 dpi).
- **Option B (Incorrect):** Matplotlib uses inches, not centimeters, for `figsize`.
- **Option C (Correct):** `figsize=(width, height)` specifies the figure dimensions in **inches** (8 inches wide, 5 inches tall).
- **Option D (Incorrect):** Subplot grid dimensions are passed to `plt.subplots(nrows, ncols)`, not `figsize`.

</details>

---

### 13. Question

Which statements accurately describe Matplotlib formatting parameters and chart functions?

- [ ] **A.** `alpha=0` makes a plotted element completely transparent (invisible), while `alpha=1` makes it fully opaque.
- [ ] **B.** `linewidth` controls the thickness of a line, whereas `linestyle` controls its dash pattern (such as solid vs dashed).
- [ ] **C.** `plt.hist()` displays the distribution of a single continuous numeric column by grouping values into intervals called bins.
- [ ] **D.** `plt.boxplot()` is primarily used to measure linear correlation between two continuous variables.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `alpha` spans `[0, 1]`, controlling opacity from invisible (`0`) to solid (`1`).
- **Option B (Correct):** `linewidth` (`lw`) sets stroke thickness, while `linestyle` sets solid, dashed, or dotted patterns.
- **Option C (Correct):** Histograms partition a continuous numeric variable into bins and plot frequency counts per bin.
- **Option D (Incorrect):** Box plots visualize quartiles, median, spread, and outliers (often across categories); scatter plots and Pearson `r` examine relationships between two continuous variables.

</details>

---

### 14. Question

An analyst wants to choose the right Matplotlib chart type for three different questions:
1. Comparing total Sales (continuous) across 4 Regions (discrete categories)
2. Inspecting the distribution shape of Order Sales (continuous)
3. Checking the relationship between Discount Rate (continuous) and Profit (continuous)

Which chart mapping best matches variable types to Matplotlib functions?

- [ ] **A.** (1) `plt.bar()` or `plt.barh()`, (2) `plt.hist()`, (3) `plt.scatter()`
- [ ] **B.** (1) `plt.hist()`, (2) `plt.scatter()`, (3) `plt.pie()`
- [ ] **C.** (1) `plt.scatter()`, (2) `plt.bar()`, (3) `plt.boxplot()`
- [ ] **D.** (1) `plt.pie()`, (2) `plt.boxplot()`, (3) `plt.hist()`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Discrete category vs continuous aggregate uses bar charts (`plt.bar` / `plt.barh`); single continuous distribution uses `plt.hist()`; two continuous variables use `plt.scatter()`.
- **Option B (Incorrect):** A histogram is for one continuous variable, not discrete categories; a pie chart does not show continuous bivariate relationships.
- **Option C (Incorrect):** Scatter plots pair two continuous axes, whereas discrete categories suit bar or box charts.
- **Option D (Incorrect):** Histograms show a single continuous column's distribution, not a bivariate continuous relationship.

</details>

---

### 15. Question

In Python/Pandas, when attempting to load `SampleSuperstore.csv` with default settings:

```python
df = pd.read_csv("SampleSuperstore.csv")
# UnicodeDecodeError: 'utf-8' codec can't decode byte 0xa0 in position 2944: invalid start byte
```

What caused this error, and what is the standard fix?

- [ ] **A.** The CSV file is permanently corrupted and must be manually retyped in Excel.
- [ ] **B.** Pandas assumed UTF-8 encoding by default, but the file was saved with another encoding such as Latin-1; pass `encoding="latin1"` (or `encoding="latin-1"`).
- [ ] **C.** `pd.read_csv()` fails whenever a CSV contains more than 2,944 rows unless `nrows=2944` is set.
- [ ] **D.** NumPy must be imported *after* `pd.read_csv()` to decode special characters.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** A `UnicodeDecodeError` almost always indicates an encoding mismatch, not file corruption.
- **Option B (Correct):** `pd.read_csv()` defaults to `utf-8`; when a file contains Latin-1 bytes like `0xa0`, passing `encoding="latin1"` resolves the decode error.
- **Option C (Incorrect):** Position 2944 refers to the byte offset in the file where the invalid UTF-8 byte appeared, not a row limit.
- **Option D (Incorrect):** Import order of NumPy has no effect on CSV character decoding.

</details>

---

### 16. Question

In an introductory data science notebook, the first cell typically imports libraries in the following order:

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
```

Which statements about this standard import block are correct?

- [ ] **A.** Placing all library imports in the first cell keeps dependencies organized and prevents `NameError` later in the notebook.
- [ ] **B.** Pandas is built on top of NumPy, which is why NumPy (`np`) is commonly imported alongside or before Pandas (`pd`).
- [ ] **C.** `plt` is the standard alias for `matplotlib.pyplot`, through which chart functions like `plt.scatter()` and `plt.hist()` are called.
- [ ] **D.** Importing `seaborn` automatically converts every Pandas DataFrame into a Matplotlib subplot grid.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Centralizing imports in Cell 1 is a standard notebook best practice for clean organization and incremental analysis.
- **Option B (Correct):** Pandas relies on NumPy arrays and dtypes under the hood.
- **Option C (Correct):** `matplotlib.pyplot` is imported as `plt` to call plotting and labeling functions.
- **Option D (Incorrect):** Seaborn is a visualization library built on Matplotlib; importing it does not alter DataFrames or auto-generate subplots.

</details>

---

### 17. Question

In the Sample Superstore dataset (`9,994` rows), an analyst checks:

```python
df["Customer ID"].nunique()  # 793
df["Order ID"].nunique()     # 5009
df["Product ID"].nunique()   # 1862
```

What does comparing these unique counts against `9,994` total rows reveal about the grain (granularity) of the table?

- [ ] **A.** Each row represents one unique customer, and no customer ever placed a second order.
- [ ] **B.** Each row represents one unique order, and every order contains exactly one product.
- [ ] **C.** Customers place repeat orders (`5,009` orders from `793` customers), and a single order can contain multiple product line items (`9,994` rows across `5,009` orders).
- [ ] **D.** The dataset has `9,994 - 5,009 = 4,985` missing values in `Order ID`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** With 793 unique customers and 5,009 unique orders, customers clearly place multiple orders on average.
- **Option B (Incorrect):** With 5,009 unique Order IDs and 9,994 rows, multiple rows share the same Order ID.
- **Option C (Correct):** Inspecting `nunique()` alongside `df.head()` shows that each row is an order line item—multiple products can belong to one Order ID (averaging ~2 line items per order), and customers place repeat orders.
- **Option D (Incorrect):** `df.isnull().sum()` returned `0` for all columns; repeated `Order ID` values reflect multi-item orders, not nulls.

</details>

---

### 18. Question

In the Sample Superstore dataset, `df["Country"].value_counts()` outputs:

```rust
Country
United States    9994
Name: count, dtype: int64
```

What analytical conclusion follows directly from this result?

- [ ] **A.** `Country` is a constant column with zero variance across all 9,994 rows, so it provides no discriminating information for comparing segments or regions within this dataset.
- [ ] **B.** `Country` is a continuous numeric variable that should be plotted with `plt.hist()`.
- [ ] **C.** All 9,994 rows are duplicates and must be dropped with `df.drop_duplicates()`.
- [ ] **D.** `Country` should be correlated with `Profit` using `df["Country"].corr(df["Profit"])`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Since every record belongs to the United States, `Country` cannot differentiate customers, orders, or profitability inside this dataset (though it establishes geographic scope).
- **Option B (Incorrect):** `Country` is a categorical (`object`) column with a single label.
- **Option C (Incorrect):** Sharing a single country does not make order line items duplicates.
- **Option D (Incorrect):** Pearson correlation requires numeric variables and is undefined for string categories with zero variance.

</details>

---

### 19. Question

An analyst sees four values in `Ship Mode`: `Standard Class`, `Second Class`, `First Class`, and `Same Day`. Rather than guessing what they mean, the analyst filters rows for each mode and compares `Order Date` against `Ship Date`.

Which statements accurately reflect what this check reveals in the Sample Superstore dataset?

- [ ] **A.** `Same Day` orders show 0 days between `Order Date` and `Ship Date`.
- [ ] **B.** `First Class` ships faster than `Second Class` (~3 days vs ~5 days), while `Standard Class` takes up to roughly a week (~4–7 days).
- [ ] **C.** All four shipping modes appear with identical counts (~2,498 rows each).
- [ ] **D.** Comparing date gaps verifies the real-world meaning of categorical labels directly from data rather than relying on assumptions.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Inspecting `df[df["Ship Mode"] == "Same Day"]` shows `Order Date` equals `Ship Date` (0-day lag).
- **Option B (Correct):** Comparing `Order Date` and `Ship Date` across modes confirms `Ship Mode` encodes shipping speed tiers (`Same Day` < `First Class` < `Second Class` < `Standard Class`).
- **Option C (Incorrect):** `value_counts()` shows a heavily uneven distribution: `Standard Class` (5,968) dominates, while `Same Day` (543) is rarest.
- **Option D (Correct):** Verifying category semantics with data filtering exemplifies question-first, evidence-based EDA.

</details>

---

### 20. Question

Which of the following pairs of Matplotlib methods are used to draw horizontal and vertical reference lines (such as marking a break-even line at `Profit = 0` or marking the mean/median on a histogram)?

- [ ] **A.** `plt.hbar()` and `plt.vbar()`
- [ ] **B.** `plt.axhline()` and `plt.axvline()`
- [ ] **C.** `plt.hplot()` and `plt.vplot()`
- [ ] **D.** `plt.xline()` and `plt.yline()`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Matplotlib uses `plt.barh()` for horizontal bar charts, and `hbar`/`vbar` are not reference line functions.
- **Option B (Correct):** `axhline(y)` draws a horizontal line across the axes (e.g., `Profit = 0` break-even), and `axvline(x)` draws a vertical line (e.g., mean and median on a histogram).
- **Option C (Incorrect):** `hplot` and `vplot` do not exist in `matplotlib.pyplot`.
- **Option D (Incorrect):** `xline` and `yline` are not standard `matplotlib.pyplot` functions.

</details>

---

### 21. Question

How does the IQR (Interquartile Range) method mathematically define outlier boundaries for a numeric column?

- [ ] **A.** Lower bound = `Mean - 1.5 × Std`, Upper bound = `Mean + 1.5 × Std`
- [ ] **B.** Lower bound = `Q1 - 1.5 × IQR`, Upper bound = `Q3 + 1.5 × IQR`, where `IQR = Q3 - Q1`
- [ ] **C.** Lower bound = `Min + 1.5 × IQR`, Upper bound = `Max - 1.5 × IQR`
- [ ] **D.** Lower bound = `Q2 - 1.5 × (Q3 - Q1)`, Upper bound = `Q2 + 1.5 × (Q3 - Q1)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Standard-deviation bounds use Z-scores (typically `±2` or `±3` std), not `1.5 × Std`, and are not the IQR method.
- **Option B (Correct):** `IQR = Q3 - Q1`, and values below `Q1 - 1.5 × IQR` or above `Q3 + 1.5 × IQR` are flagged as IQR outliers.
- **Option C (Incorrect):** `Min` and `Max` are sample extremes, not quartile anchors for IQR fences.
- **Option D (Incorrect):** Fences extend outward from `Q1` (25th percentile) and `Q3` (75th percentile), not from the median `Q2`.

</details>

---

### 22. Question

When examining a box plot created with `plt.boxplot()`, which statistical features and insights can be read directly from the diagram?

- [ ] **A.** The median (50th percentile) inside the box
- [ ] **B.** The interquartile range (`Q1` to `Q3`) represented by the box height/span
- [ ] **C.** Potential outlier points plotted individually beyond the whiskers
- [ ] **D.** The exact sample size (`n`) and Pearson correlation coefficient (`r`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** A line inside the box marks the median (`Q2`).
- **Option B (Correct):** The box edges correspond to `Q1` (25th percentile) and `Q3` (75th percentile), showing the middle 50% spread (`IQR`).
- **Option C (Correct):** Points beyond the `1.5 × IQR` whiskers appear as individual outlier markers.
- **Option D (Incorrect):** Standard box plots do not display sample count `n` or correlation `r`.

</details>

---

### 23. Question

An analyst wants to visualize **three variables simultaneously** on a 2D plot: `Discount` on the x-axis, `Profit` on the y-axis, and `Sales` volume on the same chart.

Which Matplotlib approach accomplishes this cleanly without building a 3D chart?

- [ ] **A.** `plt.hist(df["Discount"], df["Profit"], bins=df["Sales"])`
- [ ] **B.** `plt.scatter(df["Discount"], df["Profit"], c=df["Sales"])` paired with `plt.colorbar()`
- [ ] **C.** `plt.pie(df["Discount"], labels=df["Profit"], explode=df["Sales"])`
- [ ] **D.** `plt.boxplot([df["Discount"], df["Profit"], df["Sales"]])`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `plt.hist()` takes a single 1D data array, not x, y, and bin weights from separate variables like a scatter plot.
- **Option B (Correct):** Passing `c=df["Sales"]` maps the third continuous variable (`Sales`) to point color, and `plt.colorbar()` displays the numeric color scale.
- **Option C (Incorrect):** Pie charts show parts of a single positive total, not relationships across three continuous columns.
- **Option D (Incorrect):** Putting three columns into `boxplot()` shows three separate univariate boxes, hiding row-level pairwise relationships.

</details>

---

### 24. Question

Consider the difference between `df.dtypes` and `df.info()` during the first pass of EDA.

Which statement accurately distinguishes `df.info()` from `df.dtypes`?

- [ ] **A.** `df.dtypes` displays only the data types of each column, whereas `df.info()` also reports non-null counts per column, total index range, and approximate memory usage.
- [ ] **B.** `df.info()` computes mean, standard deviation, and quartiles, whereas `df.dtypes` counts unique values.
- [ ] **C.** `df.dtypes` works only on numeric columns, whereas `df.info()` works only on `object` columns.
- [ ] **D.** `df.info()` modifies the DataFrame in place by filling missing values with `0`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `df.dtypes` returns a Series of column types; `df.info()` prints row count, column count, non-null counts per column, dtypes, and memory footprint.
- **Option B (Incorrect):** Summary statistics (`mean`, `std`, quartiles) come from `df.describe()`, and unique counts come from `nunique()`.
- **Option C (Incorrect):** Both `df.dtypes` and `df.info()` inspect all columns regardless of data type.
- **Option D (Incorrect):** Neither method modifies data; filling missing values requires methods like `fillna()`.

</details>

---

### 25. Question

Suppose an EDA finding reveals a strong **right-skewed** distribution in customer order revenue, where a few enterprise orders are 50× larger than typical consumer orders.

How should this EDA finding translate into a business performance metric or reporting practice?

- [ ] **A.** Report only the arithmetic mean order value so leadership sees the highest possible typical figure.
- [ ] **B.** Report the median order value for the typical transaction, and investigate/track the high-value outliers separately rather than letting them distort the typical baseline.
- [ ] **C.** Multiply the mean by the skewness coefficient to obtain an adjusted retention rate.
- [ ] **D.** Replace every high-value enterprise order with zero before calculating total revenue.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Reporting only the mean on right-skewed revenue misleads decision-makers about what a typical customer actually spends.
- **Option B (Correct):** As summarized in Section H of the Pre-Notes, skewed distributions call for reporting the median (typical order) alongside separate tracking/investigation of extreme high-value orders.
- **Option C (Incorrect):** Skewness is not used to compute retention rates.
- **Option D (Incorrect):** Zeroing out legitimate enterprise orders would corrupt total revenue reporting.

</details>

---
### 26. Question

An analyst runs `df.describe()` on a dataset of 9 employees earning ₹30,000 and 1 executive earning ₹10,00,000.

Which statements accurately characterize the resulting summary statistics?

- [ ] **A.** The median salary is ₹30,000, reflecting what 90% of the group earns.
- [ ] **B.** The mean salary is ₹1,27,000, which is pulled far above the typical employee salary by the single extreme value.
- [ ] **C.** The skewness of this salary distribution is negative (left-skewed).
- [ ] **D.** Reporting only the mean without checking the median or distribution shape creates the illusion of a typical salary that nobody actually earns.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** With 9 values of ₹30,000 and 1 value of ₹10,00,000, the 5th and 6th sorted values are both ₹30,000, so the median is ₹30,000.
- **Option B (Correct):** `(9 × 30,000 + 10,00,000) / 10 = 12,70,000 / 10 = ₹1,27,000`, which is more than 4× the median.
- **Option C (Incorrect):** Because the single extreme outlier sits on the high (right) end and `Mean > Median`, the distribution has strong **positive (right)** skewness.
- **Option D (Correct):** This illustrates the classic "mean lies on skewed data" pitfall highlighted in the Pre-Notes.

</details>

---

### 27. Question

Which Matplotlib function pair should be used when comparing a **vertical** bar chart versus a **horizontal** bar chart?

- [ ] **A.** `plt.bar()` for vertical bars and `plt.barh()` for horizontal bars
- [ ] **B.** `plt.vbar()` for vertical bars and `plt.hbar()` for horizontal bars
- [ ] **C.** `plt.bar(orientation="v")` and `plt.bar(orientation="h")`
- [ ] **D.** `plt.hist()` for vertical bars and `plt.boxplot()` for horizontal bars

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In Matplotlib, `plt.bar()` creates vertical bar charts and `plt.barh()` creates horizontal bar charts (often preferred when category labels are long).
- **Option B (Incorrect):** `vbar()` and `hbar()` are not `matplotlib.pyplot` chart functions.
- **Option C (Incorrect):** `plt.bar()` does not switch to horizontal via an `orientation="h"` parameter like `hist`; `plt.barh()` is the dedicated function.
- **Option D (Incorrect):** `plt.hist()` plots binned distributions and `plt.boxplot()` plots quartiles/outliers, not categorical bar charts.

</details>

---

### 28. Question

In Matplotlib, what is the primary purpose of setting `bins` inside `plt.hist(df["Sales"], bins=50)`?

- [ ] **A.** It limits the plot to the first 50 rows of `df["Sales"]`.
- [ ] **B.** It specifies the number of equal-width intervals across the data range into which continuous `Sales` values are grouped to count frequencies.
- [ ] **C.** It sets the figure width to 50 inches.
- [ ] **D.** It removes the top 50 extreme outliers automatically.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `bins` does not slice or truncate DataFrame rows; all non-null observations are binned.
- **Option B (Correct):** Histograms divide the continuous value range into `bins` intervals and display how many data points fall inside each interval.
- **Option C (Incorrect):** Figure width is set via `figsize=(width, height)`, not `bins`.
- **Option D (Incorrect):** `bins` changes bar granularity, not outlier filtering.

</details>

---

### 29. Question

An analyst creates a 2×2 grid of subplots using:

```python
fig, axes = plt.subplots(2, 2, figsize=(12, 9))
```

Which statements about `fig` and `axes` are accurate?

- [ ] **A.** The entire canvas is 12 inches wide and 9 inches tall, containing 4 subplot axes.
- [ ] **B.** `axes[0, 0]` targets the top-left subplot, and `axes[0, 1]` targets the top-right subplot.
- [ ] **C.** On an individual `Axes` object like `axes[0, 0]`, title and axis labels are set using `.set_title()`, `.set_xlabel()`, and `.set_ylabel()`.
- [ ] **D.** Calling `plt.subplots(2, 2)` automatically populates all 4 panels with histograms of numeric columns.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** A `(2, 2)` grid has 2 rows × 2 columns = 4 axes on a 12×9 inch figure (`1200×900` pixels at 100 dpi).
- **Option B (Correct):** 2D indexing `[row, col]` accesses top-left at `[0, 0]` and top-right at `[0, 1]`.
- **Option C (Correct):** Matplotlib `Axes` objects use setter methods (`set_title`, `set_xlabel`, `set_ylabel`), unlike the `plt.title()` state-machine API.
- **Option D (Incorrect):** `plt.subplots(2, 2)` initializes empty axes; the analyst must explicitly plot into each panel.

</details>

---

### 30. Question

Consider the difference between **discrete/categorical** variables and **continuous/numeric** variables in EDA visualization.

Which pairings correctly classify columns from the Sample Superstore dataset?

- [ ] **A.** `Category` and `Ship Mode` are discrete/categorical; `Sales` and `Profit` are continuous numeric variables.
- [ ] **B.** `Sales` and `Discount` are discrete categories; `Segment` and `Region` are continuous variables.
- [ ] **C.** Comparing `Category` against `Profit` pairs a discrete variable with a continuous variable, making box plots or bar charts appropriate.
- [ ] **D.** Comparing `Discount` against `Profit` pairs two numeric variables, making a scatter plot appropriate.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C, D**

#### Explanations:
- **Option A (Correct):** `Category` (3 labels) and `Ship Mode` (4 labels) are finite discrete categories, whereas `Sales` and `Profit` are continuous dollar quantities.
- **Option B (Incorrect):** The variable types are inverted.
- **Option C (Correct):** Discrete categories on one axis + continuous measurement on the other are naturally visualized via box plots (spread/outliers) or bar charts (totals/averages).
- **Option D (Correct):** Two continuous numeric variables are paired cleanly on a scatter plot to inspect bivariate patterns.

</details>

---

### 31. Question

A student checks `df.isnull().sum()` on a brand-new dataset and gets `0` for every column.

What does this tell the analyst, and what should still be checked?

- [ ] **A.** There are no `NaN`/`None` missing values recognized by Pandas, though placeholder strings or impossible values (like `-999` or empty strings `" "`) could still exist and warrant `describe()` / `unique()` checks.
- [ ] **B.** Every numeric column is guaranteed to be normally distributed with zero outliers.
- [ ] **C.** All categorical columns automatically have equal category counts.
- [ ] **D.** The file is guaranteed to use UTF-8 encoding without needing an encoding argument.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `isnull().sum() == 0` confirms no standard nulls exist, which is a vital first quality check, while `describe()` and `unique()` remain necessary to spot anomalies or placeholders.
- **Option B (Incorrect):** Zero nulls says nothing about skewness or outliers.
- **Option C (Incorrect):** Category counts can be highly disproportionate even with zero missing values (e.g., `Ship Mode`).
- **Option D (Incorrect):** You can only call `df.isnull()` *after* successfully decoding and loading the CSV.

</details>

---

### 32. Question

Look at the following EDA summary mapping from raw observation to business action:

| EDA Observation | Recommended Business / Analytical Action |
|---|---|
| 1. Large drop between `Visited site` and `Added to cart` | ? |
| 2. One order of ₹5,000 among orders of ₹450–₹530 | ? |
| 3. Positive correlation of `0.996` between `ad_spend` and `sales` | ? |

Which set correctly fills the three rows?

- [ ] **A.** (1) Investigate landing/product page UX or speed; (2) Flag and inspect whether it is a bulk order or error rather than averaging it blindly; (3) Form a hypothesis to test while checking for confounders like seasonality.
- [ ] **B.** (1) Delete `Visited site` rows; (2) Delete the ₹5,000 order immediately; (3) Double ad spend assuming guaranteed causation.
- [ ] **C.** (1) Compute cohort retention by payment method; (2) Switch from median to mean; (3) Change `bins=50` to `bins=10`.
- [ ] **D.** (1) Check `df.dtypes`; (2) Plot a pie chart; (3) Ignore seasonality because `r > 0.99`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Early funnel drop-off raises landing/product-discovery questions; extreme outliers must be investigated before removal/aggregation; high correlation generates a testable hypothesis rather than proving causation.
- **Option B (Incorrect):** Deleting funnel stages or outliers blindly and assuming correlation equals causation are classic EDA traps.
- **Option C (Incorrect):** Cohort retention does not diagnose top-of-funnel landing drops, and switching to mean worsens outlier distortion.
- **Option D (Incorrect):** Ignoring confounders even when `r = 0.996` violates core causal reasoning in business analytics.

</details>

---

### 33. Question

Which Pandas methods are specifically designed to inspect **categorical** columns during initial exploration?

- [ ] **A.** `df["Segment"].unique()` to list all distinct category labels
- [ ] **B.** `df["Segment"].nunique()` to count how many distinct categories exist
- [ ] **C.** `df["Segment"].value_counts()` to show frequency counts for each category
- [ ] **D.** `df["Segment"].skew()` to measure symmetry of text labels

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `.unique()` returns the array of distinct values present in the column.
- **Option B (Correct):** `.nunique()` returns the integer count of distinct non-null values.
- **Option C (Correct):** `.value_counts()` displays the frequency distribution sorted descending by count.
- **Option D (Incorrect):** `.skew()` applies only to numeric distributions, not string/categorical columns.

</details>

---

### 34. Question

When analyzing a correlation matrix produced by `df[numeric_cols].corr()`, what value always appears along the main diagonal (top-left to bottom-right), and why?

- [ ] **A.** `0.0`, because a column cannot be correlated with itself.
- [ ] **B.** `1.0`, because every variable has a perfect positive linear correlation with itself.
- [ ] **C.** `-1.0`, because self-correlation cancels out.
- [ ] **D.** `NaN`, because Pandas skips identical column pairs.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Self-correlation is maximal (`+1.0`), not zero.
- **Option B (Correct):** Every column moves identically with itself (`x = 1·x + 0`), yielding a Pearson correlation of `1.0` on every diagonal entry.
- **Option C (Incorrect):** `-1.0` represents perfect inverse linear movement, which cannot occur between a variable and itself.
- **Option D (Incorrect):** Pandas computes `1.0` for diagonal entries of non-constant numeric columns.

</details>

---

### 35. Question

In `df.describe()`, which percentiles are reported by default alongside `count`, `mean`, `std`, `min`, and `max`?

- [ ] **A.** `10%`, `50%`, `90%`
- [ ] **B.** `25%`, `50%`, `75%`
- [ ] **C.** `5%`, `25%`, `95%`
- [ ] **D.** `33%`, `66%`, `99%`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Deciles (`10%`, `90%`) are only included if passed explicitly via `percentiles=[0.1, 0.9]`.
- **Option B (Correct):** By default, `df.describe()` outputs the three quartiles: `25%` (`Q1`), `50%` (median / `Q2`), and `75%` (`Q3`).
- **Option C (Incorrect):** `5%` and `95%` are not default percentiles in `df.describe()`.
- **Option D (Incorrect):** `33%`, `66%`, and `99%` are not defaults.

</details>

---

### 36. Question

A retail operations manager examines the `Sample Superstore` descriptive summary:

```rust
          Sales  Quantity  Discount   Profit
mean     229.86      3.79      0.16    28.66
50%       54.49      3.00      0.20     8.67
min        0.44      1.00      0.00 -6599.98
max    22638.48     14.00      0.80  8399.98
```

Which business insights can be drawn directly from this table?

- [ ] **A.** Both `Sales` and `Profit` are strongly right-skewed, because their means (`$229.86` and `$28.66`) are more than 3× their medians (`$54.49` and `$8.67`).
- [ ] **B.** The business suffers severe loss-making line items, reaching as low as `-$6,599.98` on a single transaction row.
- [ ] **C.** Every single transaction in the dataset is profitable because the mean profit is positive (`$28.66`).
- [ ] **D.** Discounts range from `0%` up to `80%` (`0.80`), while the median line item receives a `20%` discount.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Mean substantially exceeding median (`229.86 > 54.49` and `28.66 > 8.67`) reveals pronounced right-skewness driven by large transactions.
- **Option B (Correct):** `min` Profit of `-6599.98` confirms substantial negative-profit transactions exist despite the positive average.
- **Option C (Incorrect):** A positive mean profit masks heavy losses (`min = -$6,599.98`) in individual rows.
- **Option D (Correct):** `Discount` runs from `0.00` (0%) to `0.80` (80%) with `50%` (median) equal to `0.20` (20%).

</details>

---

### 37. Question

When inspecting the largest-loss row in Sample Superstore (`df[df['Profit'] <= -6599]`), the analyst finds:

```rust
Category:     Technology
Sub-Category: Machines
Product Name: Cubify CubeX 3D Printer Double Head Print
Sales:        4499.985
Quantity:     5
Discount:     0.7
Profit:       -6599.978
```

Which business hypotheses immediately emerge from filtering to this extreme record?

- [ ] **A.** Selling high-ticket `Machines` at a `70%` discount (`0.7`) appears to drive massive negative profit (`-$6,599.98`).
- [ ] **B.** Filtering extreme rows turns an abstract `min` statistic into a concrete, actionable product-and-pricing investigation.
- [ ] **C.** Because this product is in `Technology`, every `Technology` item in the store must be losing money.
- [ ] **D.** High `Sales` (`$4,499.99`) does not guarantee positive `Profit` when heavy discounting is applied.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** A 70% discount on an expensive 3D printer coincides with the worst single-row loss in the dataset.
- **Option B (Correct):** Drilling down with boolean filtering reveals *which* product, category, and discount tier caused the extreme anomaly.
- **Option C (Incorrect):** In fact, the highest-profit row (`+$8,399.98`) is also in `Technology` (`Copiers`), so a single loss does not condemn the entire category.
- **Option D (Correct):** Nearly `$4,500` in revenue still yielded a `-$6,600` loss because margin was wiped out by the `0.7` discount.

</details>

---

### 38. Question

An analyst plots `Profit` across `Furniture`, `Office Supplies`, and `Technology` using a box plot with a horizontal red dashed line at `y = 0` (`Break-even`). The analyst notices Furniture's box sits very close to `0`, with both positive and negative values and relatively fewer extreme high outliers than Technology.

What business interpretation best fits this visual pattern?

- [ ] **A.** Furniture consistently generates the highest profit margins of all three categories.
- [ ] **B.** Furniture transactions cluster near break-even with mixed small gains and losses, warranting a deeper drill-down by `Sub-Category` (e.g., Tables vs Chairs) and `Discount`.
- [ ] **C.** Furniture must have zero rows in the dataset because its box is near zero.
- [ ] **D.** Negative profits in Furniture are impossible because `Sales` is always positive.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Clustering near `y = 0` indicates tight/low profitability around break-even, not top margins.
- **Option B (Correct):** Seeing a category sit near break-even with negative tails triggers the natural next EDA question: which sub-categories or discount levels within Furniture are dragging profit below zero?
- **Option C (Incorrect):** A box centered near zero means median/quartiles of profit are near zero, not that the category is empty.
- **Option D (Incorrect):** Sales can be positive while cost exceeds discounted revenue, resulting in negative profit.

</details>

---

### 39. Question

A business stakeholder asks: *"Does giving a higher discount ALWAYS cause lower profit?"*

Using the Sample Superstore scatter plot (`Discount` on x-axis, `Profit` on y-axis, colored by `Sales`) and `df['Discount'].corr(df['Profit'])` (`-0.219`), what is the most accurate answer?

- [ ] **A.** Yes — a negative correlation guarantees that every single discounted order has lower profit than every non-discounted order.
- [ ] **B.** No — while the overall linear correlation is negative (`-0.219`), it is weak-to-moderate rather than `-1.0`, and individual transactions at high discounts or moderate discounts show substantial variation depending on `Sales` volume and product margin.
- [ ] **C.** Yes — because `Discount` and `Profit` have a correlation of `+1.0`.
- [ ] **D.** Cannot be tested because `Discount` is a string column.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Even a negative correlation does not mean *every* pair of observations obeys a strict deterministic rule.
- **Option B (Correct):** As demonstrated in `Notes.md` and `EDA (1).ipynb`, `r = -0.219` shows a negative tendency (higher discounts tend to coincide with losses above certain thresholds), but not an absolute "always" rule across all orders.
- **Option C (Incorrect):** The correlation is negative (`-0.219`), not `+1.0`.
- **Option D (Incorrect):** `Discount` is `float64`.

</details>

---

### 40. Question

In a scatter plot of `Discount` vs `Profit` colored by `Sales` (`c=df['Sales']`), an analyst observes a few bright yellow points (representing high `Sales` around `$15,000–$22,638`) sitting high on the `Profit` axis at `Discount = 0.0`, while another bright yellow point around `$4,500` sits deep in negative `Profit` at `Discount = 0.7`.

Why is encoding `Sales` via color (`c=df['Sales']` + `plt.colorbar()`) analytically valuable here?

- [ ] **A.** It allows inspecting whether large-revenue orders behave differently at low vs high discounts without adding a noisy 3D axis.
- [ ] **B.** It forces Matplotlib to drop all orders with `Sales < 1000`.
- [ ] **C.** It automatically computes the exact Pearson `r` between `Sales` and `Discount`.
- [ ] **D.** It turns the scatter plot into a stacked bar chart.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Color encoding adds a third continuous dimension (`Sales`) to a 2D scatter plot, revealing how big-ticket orders perform across discount levels.
- **Option B (Incorrect):** Color mapping renders all points; it does not filter rows.
- **Option C (Incorrect):** `plt.colorbar()` displays the color scale legend; it does not compute Pearson `r`.
- **Option D (Incorrect):** `plt.scatter()` always produces a scatter plot.

</details>

---

### 41. Question

A product manager reviews two consecutive months of user funnel data for an online checkout redesign:

```rust
Stage               | Month 1 Users | Month 2 Users
--------------------+---------------+--------------
Visited site        | 10,000        | 10,000
Added to cart       | 3,500         | 3,600
Started checkout    | 2,000         | 2,100
Completed purchase  | 1,200         | 840
```

Which diagnostic conclusion is best supported by this funnel comparison?

- [ ] **A.** Top-of-funnel traffic and add-to-cart engagement remained healthy or improved slightly, so the checkout redesign broke something between `Started checkout` and `Completed purchase` (conversion dropped from 60% to 40%).
- [ ] **B.** The landing page became much worse in Month 2 because fewer users added items to their cart.
- [ ] **C.** Overall top-to-bottom conversion improved in Month 2 from 12.0% to 14.0%.
- [ ] **D.** Funnel analysis cannot compare two different months because sample sizes must differ.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `Added to cart` rose (`35.0%` → `36.0%`) and `Started checkout` rose (`2,000` → `2,100`), yet `Completed purchase` plunged from `1,200/2,000 = 60%` to `840/2,100 = 40%`, isolating friction at the final checkout/payment step.
- **Option B (Incorrect):** `Added to cart` actually increased from 3,500 to 3,600.
- **Option C (Incorrect):** Overall conversion fell from `12.0%` (`1,200/10,000`) to `8.4%` (`840/10,000`).
- **Option D (Incorrect):** Comparing funnels across time periods on identical or differing traffic volumes is a primary use case.

</details>

---

### 42. Question

A subscription SaaS team reports: *"Our overall average customer retention at Month 2 is 47.5%."* However, when broken down by join cohort:

```rust
Cohort | Month 0 | Month 1 | Month 2
-------+---------+---------+--------
Jan    | 100.0%  | 60.0%   | 45.0%
Feb    | 100.0%  | 65.0%   | 50.0%
```

Which statements explain why the cohort table gives a more actionable picture than the `47.5%` single average?

- [ ] **A.** It reveals a positive trend: the February cohort retained 5 percentage points better than the January cohort at both Month 1 and Month 2.
- [ ] **B.** It lets the team investigate what product or onboarding improvement occurred in February to replicate it.
- [ ] **C.** If a product regression later caused March Month-2 retention to drop to 20%, a blended multi-month average would delay noticing the drop.
- [ ] **D.** Cohort tables eliminate the need to ever track Month 0 user counts.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Comparing Feb (`65%`, `50%`) to Jan (`60%`, `45%`) shows retention improving across cohorts.
- **Option B (Correct):** Cohort differences point directly to changes in onboarding, acquisition channel, or product quality around the join month.
- **Option C (Correct):** Older large cohorts dilute newer cohort regressions in a single blended average.
- **Option D (Incorrect):** Month 0 user counts serve as the denominator (`100.0%` baseline) for computing every subsequent retention percentage.

</details>

---

### 43. Question

An analyst is exploring `Order Date` and `Ship Date` in the Sample Superstore dataset and notices from `df.dtypes` that both columns have dtype `object` (strings like `"11/8/2016"`).

Why does checking `df.dtypes` early matter before trying to calculate shipping duration (`Ship Date - Order Date`)?

- [ ] **A.** Subtracting two `object` (string) columns directly raises a `TypeError`; inspecting `dtypes` alerts the analyst to parse them with `pd.to_datetime()` first.
- [ ] **B.** Pandas automatically converts any column containing the word `"Date"` into `int64` when `df.info()` is called.
- [ ] **C.** `object` columns cannot be filtered with `df[df["Ship Mode"] == "Same Day"]`.
- [ ] **D.** Matplotlib refuses to render histograms of `Sales` if any date column is `object`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In Cell 6 of `EDA (1).ipynb`, `Order Date` and `Ship Date` load as `object` strings; catching that via `df.dtypes` prevents `TypeError` during date arithmetic and signals `pd.to_datetime()` conversion is needed.
- **Option B (Incorrect):** `df.info()` inspects metadata without mutating column types.
- **Option C (Incorrect):** Equality filtering on strings (`== "Same Day"`) works natively on `object` columns.
- **Option D (Incorrect):** Plotting `Sales` does not depend on the dtype of `Order Date`.

</details>

---

### 44. Question

Look at the Sample Superstore `df.dtypes` output:

```rust
Postal Code    int64
Row ID         int64
Sales          float64
Quantity       int64
Discount       float64
Profit         float64
```

Why should an analyst treat `Postal Code` and `Row ID` differently from `Sales`, `Quantity`, `Discount`, and `Profit` even though all six have numeric dtypes?

- [ ] **A.** `Postal Code` and `Row ID` are identifiers/codes, so computing their mean, standard deviation, or correlation with `Profit` has no business meaning.
- [ ] **B.** `Postal Code` should be treated as a geographic category/identifier rather than a continuous quantity where `90210 > 10001` means "more postal."
- [ ] **C.** `Sales`, `Quantity`, `Discount`, and `Profit` are genuine quantitative measurements suitable for `describe()`, histograms, and correlation matrices.
- [ ] **D.** `Postal Code` is stored as `int64` only because it contains missing values.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Just because a column is `int64` does not make its mean or correlation meaningful—`Row ID` and `Postal Code` are identifiers, which is why Cell 22 explicitly restricts `describe()` and Cell 34 restricts `corr()` to `['Sales', 'Quantity', 'Discount', 'Profit']`.
- **Option B (Correct):** Postal codes are nominal labels; numeric ordering has no quantitative magnitude.
- **Option C (Correct):** Those four columns represent true numeric business metrics.
- **Option D (Incorrect):** `Postal Code` has 0 missing values (`int64` cannot even hold `NaN` in older Pandas without float conversion).

</details>

---

### 45. Question

In `Sample Superstore`, an analyst discovers `df["Ship Mode"].value_counts()` is:

```rust
Standard Class    5968
Second Class      1945
First Class       1538
Same Day           543
```

Which business questions naturally follow from this finding?

- [ ] **A.** Why does `Standard Class` account for roughly 60% of all line items — is it the cheapest default shipping option?
- [ ] **B.** Do `Same Day` orders have higher average `Sales` or different `Profit` margins to justify urgent shipping?
- [ ] **C.** Are certain `Region`s or `Segment`s (e.g., `Corporate` vs `Consumer`) disproportionately using `First Class` or `Same Day`?
- [ ] **D.** Should we delete `Same Day` rows because 543 is smaller than 5,968?

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Disproportionate distribution raises pricing/default-option questions.
- **Option B (Correct):** Connecting `Ship Mode` to `Sales` and `Profit` tests business trade-offs of expedited shipping.
- **Option C (Correct):** Cross-tabulating shipping tiers by `Segment` or `Region` uncovers customer behavior differences.
- **Option D (Incorrect):** Uneven category counts represent real operational demand, not data errors to delete.

</details>

---

### 46. Question

An analyst runs `df['Sales'].corr(df['Profit'])` and gets `0.479`, while `df['Quantity'].corr(df['Profit'])` gives `0.066` and `df['Discount'].corr(df['Profit'])` gives `-0.219`.

Which interpretation of this correlation matrix row is most accurate?

- [ ] **A.** Higher `Sales` shows a moderate positive linear association with higher `Profit` (`+0.479`), though discounting and cost variations prevent a perfect `+1.0` relationship.
- [ ] **B.** `Quantity` alone has almost no linear correlation with `Profit` (`0.066`), because selling 10 low-price/discounted items may earn less profit than selling 1 high-margin copier.
- [ ] **C.** `Discount` has a negative linear association with `Profit` (`-0.219`), meaning deeper discounts tend to coincide with lower profit.
- [ ] **D.** `Quantity` is the single strongest linear predictor of `Profit` among the three variables.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `0.479` indicates a moderate positive linear link between `Sales` and `Profit`, tempered by product mix and discounts.
- **Option B (Correct):** `0.066` is very close to `0`, showing unit count alone barely correlates linearly with dollar profit.
- **Option C (Correct):** `-0.219` reflects a weak-to-moderate negative linear relationship between discount rate and profit.
- **Option D (Incorrect):** `Sales` (`0.479`) has a much stronger linear correlation with `Profit` than `Quantity` (`0.066`).

</details>

---

### 47. Question

In Cell 26 of `EDA (1).ipynb`, the analyst leaves two placeholder comments inside the 2×2 subplot setup:

```python
#Bar chart .....Total sales by region
#Avg profit by category by subcategory
```

Which combination of Pandas aggregation + Matplotlib chart would best fulfill the first task ("Total sales by region")?

- [ ] **A.** Group by `Region`, sum `Sales` (`df.groupby("Region")["Sales"].sum()`), and plot with `ax.bar(...)` or `ax.barh(...)`.
- [ ] **B.** Pass raw `df["Region"]` directly into `ax.hist(bins=50)`.
- [ ] **C.** Plot `ax.scatter(df["Region"], df["Sales"])` and add a `colorbar` for `Region`.
- [ ] **D.** Call `df["Region"].corr(df["Sales"])` and plot a single vertical line.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Aggregating continuous `Sales` by discrete `Region` via `.groupby("Region")["Sales"].sum()` and plotting with a bar chart directly compares total sales across regions.
- **Option B (Incorrect):** Histograms bin a single continuous variable, not discrete region strings.
- **Option C (Incorrect):** Scatter plots are meant for two continuous variables; a bar chart is the standard choice for discrete category totals.
- **Option D (Incorrect):** `.corr()` fails on string `Region` labels and wouldn't show regional totals.

</details>

---

### 48. Question

An analyst plots a histogram of `Sales` with `bins=50` and adds vertical lines for the mean (`$229.86`, red) and median (`$54.49`, green). Most bars cluster tightly near the far left (`$0–$500`), while a thin flat tail stretches past `$20,000`.

If the analyst wants to inspect the bulk of orders near `$0–$1,000` more clearly without deleting extreme sales from the dataset, what visualization adjustment helps?

- [ ] **A.** Zoom in on the x-axis (e.g., `set_xlim(0, 1000)`) or plot a filtered view alongside the full histogram, while noting the excluded tail count.
- [ ] **B.** Change `figsize=(12, 9)` to `figsize=(1, 1)` so the tail disappears.
- [ ] **C.** Replace `plt.hist()` with `plt.pie()` of all 9,994 rows.
- [ ] **D.** Set `alpha=0` so the histogram bars become invisible.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Zooming the axis limits or creating a companion zoomed/log-scale histogram lets you inspect the dense low-value region without erasing real high-value orders from the data.
- **Option B (Incorrect):** Shrinking `figsize` just makes the entire plot tiny and unreadable.
- **Option C (Incorrect):** A pie chart with 9,994 slices is completely unreadable and inappropriate for continuous distributions.
- **Option D (Incorrect):** `alpha=0` makes bars completely transparent (invisible).

</details>

---

### 49. Question

A data team discovers that in their Superstore-like dataset, `Customer ID` has 793 unique values, `Order ID` has 5,009 unique values, and the table has 9,994 rows. Now a stakeholder asks: *"What is our Average Order Value (AOV)?"*

What mistake would occur if the analyst simply ran `df["Sales"].mean()` (`$229.86`) and reported it as Average Order Value?

- [ ] **A.** `$229.86` is the average **line-item** sale, not the average **order** value, because orders contain an average of nearly 2 line-item rows (`9,994 / 5,009 ≈ 2.0`).
- [ ] **B.** True AOV requires first summing `Sales` by `Order ID` (`df.groupby("Order ID")["Sales"].sum().mean()`), which gives roughly `$458.61` instead of `$229.86`.
- [ ] **C.** `df["Sales"].mean()` includes negative `Profit` values in the `Sales` column.
- [ ] **D.** Nothing is wrong; line-item mean and order-level mean are always mathematically identical.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** Understanding the **grain** of the dataset (one row = one product line item inside an order) prevents confusing line-item averages with order-level KPIs.
- **Option B (Correct):** Grouping by `Order ID` sums all line items per order (`total_sales / 5009`), yielding roughly double the line-item mean (`229.86 × 9994 / 5009 ≈ 458.61`).
- **Option C (Incorrect):** `Sales` (`min = 0.44`) contains only positive revenue figures; `Profit` has negatives.
- **Option D (Incorrect):** Whenever multiple rows share an `Order ID`, order-level totals exceed single-row line items.

</details>

---

### 50. Question

Look at the two statements below about exploratory data analysis and business thinking:
- Statement 1: *"In EDA, a weak correlation (`r ≈ 0` or `-0.22`) is useless and means our analysis failed."*
- Statement 2: *"A weak correlation can directly refute a wrong business assumption (such as 'higher discounts always destroy profit across every transaction') and point us toward segmented or non-linear analysis."*

Which evaluation is correct?

- [ ] **A.** Statement 1 is correct; Statement 2 is incorrect.
- [ ] **B.** Statement 1 is incorrect; Statement 2 is correct.
- [ ] **C.** Both statements are correct.
- [ ] **D.** Both statements are incorrect.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Weak correlations are valuable empirical findings, not analysis failures.
- **Option B (Correct):** As emphasized in `Notes.md` Key Takeaways, a weak or absent correlation is itself a meaningful business finding that challenges naive assumptions and motivates deeper segmentation or non-linear checks.
- **Option C (Incorrect):** Statement 1 directly contradicts EDA best practices.
- **Option D (Incorrect):** Statement 2 accurately describes how weak correlation guides business thinking.

</details>

---
### 51. Question

An analyst is exploring `Sample Superstore` by segment and discovers:

```rust
Segment
Consumer       5191
Corporate      3020
Home Office    1783
```

Before concluding that `Consumer` is the most profitable segment, what additional check must the analyst run?

- [ ] **A.** Compare total and average `Profit` and `Sales` per `Segment` (e.g., via `groupby("Segment")[["Sales", "Profit"]].agg(["sum", "mean"])`), because row count only measures line-item volume, not profitability.
- [ ] **B.** Check `df["Segment"].skew()`, because the largest segment always has negative skewness.
- [ ] **C.** Check `df["Country"].nunique()`, because segment profit depends on having multiple countries.
- [ ] **D.** Replace `Consumer` with `Standard Class` to equalize the three counts.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `value_counts()` only counts transaction line items; a smaller segment like `Home Office` or `Corporate` could have higher average order value or higher profit margin per order than `Consumer`.
- **Option B (Incorrect):** `.skew()` does not apply to categorical strings.
- **Option C (Incorrect):** All rows are from the United States (`nunique() == 1`), regardless of segment profit.
- **Option D (Incorrect):** `Standard Class` belongs to `Ship Mode`, not `Segment`.

</details>

---

### 52. Question

A data science intern inspects a scatter plot of `Discount` vs `Profit` and sees that at `Discount = 0.0`, almost all points lie at or above `Profit = 0`, whereas at `Discount = 0.5`, `0.6`, `0.7`, and `0.8`, almost every point lies well below `Profit = 0`. Yet `df["Discount"].corr(df["Profit"])` is only `-0.219`.

Which factors explain why Pearson `r` is `-0.219` instead of `-0.95` despite heavy losses at high discounts?

- [ ] **A.** At `Discount = 0.0` and `0.2`, profits vary widely from large positive gains (`+$8,400`) to modest losses, creating huge vertical spread around the line.
- [ ] **B.** High-discount rows (`>= 0.5`) make up a smaller fraction of the 9,994 rows compared to `0.0` and `0.2` discounts, and the relationship is threshold-like/non-linear rather than a tight straight line.
- [ ] **C.** Pearson correlation multiplies `Discount` by `100` before dividing by `Quantity`.
- [ ] **D.** Matplotlib's `plt.scatter()` reverses the sign of negative profits when `colorbar()` is enabled.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** Massive vertical scatter in `Profit` at `0%` and `20%` discount reduces the linear correlation magnitude substantially.
- **Option B (Correct):** When a pattern behaves like a threshold cliff (profitability collapses sharply above ~30–40% discount) rather than a uniform straight line across dense points, Pearson `r` appears modest (`-0.219`).
- **Option C (Incorrect):** Pearson `r` is scale-invariant and never multiplies by `100` or divides by `Quantity`.
- **Option D (Incorrect):** `plt.colorbar()` only renders the color legend and does not alter data coordinates.

</details>

---

### 53. Question

During an e-commerce cohort review, two analysts debate two metrics for the same product:
- **Funnel Conversion Rate** (Visited → Purchased) = `12%`
- **Month-1 Cohort Retention Rate** = `65%`

Which statement correctly distinguishes what these two business metrics measure?

- [ ] **A.** Funnel conversion tracks how effectively new or visiting users complete a multi-step flow (e.g., purchase), whereas cohort retention tracks what percentage of acquired users return and stay active in subsequent time periods.
- [ ] **B.** Funnel conversion is always larger than retention rate.
- [ ] **C.** Retention rate measures single-session page load speed, whereas funnel conversion measures employee turnover.
- [ ] **D.** Both metrics measure the exact same formula (`active_users / total_visitors`).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Funnels diagnose step-by-step drop-off within a journey (acquisition/purchase flow), whereas cohort retention measures repeat engagement over time (`Month 1`, `Month 2`, etc.) segmented by join period.
- **Option B (Incorrect):** Here `12% < 65%`; there is no mathematical rule making funnel conversion larger than retention.
- **Option C (Incorrect):** Both are user-behavior metrics, not page-speed or HR metrics.
- **Option D (Incorrect):** Funnel conversion uses `stage_users / prev_stage_users` or `stage_users / top_users`, while cohort retention uses `active_users_in_month_t / cohort_size_in_month_0`.

</details>

---

### 54. Question

An analyst uses a box plot to detect outliers in a `Delivery_Days` column (`[2, 3, 2, 4, 3, 2, 3, 18]`), and simultaneously checks `mean` vs `median`.

What edge-case issue can occur if the analyst removes `18` blindly without checking `Order Date` and `Ship Date`?

- [ ] **A.** If `18` was caused by a real carrier strike or backordered machine, deleting it removes real operational risk from SLA reporting; if it was a year typo (`2017` instead of `2016`), keeping it corrupts average SLA.
- [ ] **B.** Removing `18` will make `Q1` larger than `Q3`.
- [ ] **C.** Removing `18` will convert the distribution from right-skewed to having `mean > 18`.
- [ ] **D.** Box plots cannot display a single outlier if `n = 8`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Every outlier requires domain investigation (error vs real operational anomaly vs broken process) before deciding whether to fix, keep/flag, or exclude.
- **Option B (Incorrect):** By definition of percentiles, `Q1 <= Q2 <= Q3` always holds.
- **Option C (Incorrect):** Removing the high outlier `18` pulls the mean *down* toward the median (~2.7), nowhere near `18`.
- **Option D (Incorrect):** `plt.boxplot()` flags points beyond `1.5 × IQR` regardless of `n = 8`.

</details>

---

### 55. Question

In `Notes.md`, the analyst configures custom x-axis ticks on a subplot using:

```python
ticks = np.arange(0, 5000, 1000)
axis[0, 1].set_xticks(ticks)
```

Why would an analyst customize tick spacing on a wide-ranging monetary axis (such as `Sales` or `Profit`), and what bug happens if `set_xticks(ticks)` is applied to a categorical box plot?

- [ ] **A.** Custom ticks improve numeric readability across dense ranges, but calling `set_xticks([0, 1000, 2000, ...])` on a categorical box plot (whose boxes live at x-positions `1, 2, 3`) will misplace ticks far outside the 3 category boxes!
- [ ] **B.** `np.arange(0, 5000, 1000)` includes `5000` as the last tick mark.
- [ ] **C.** `set_xticks` automatically converts a box plot into a histogram.
- [ ] **D.** `np.arange` only works if `seaborn` is imported after `matplotlib`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Notice in `EDA (1).ipynb` Cell 24–26: `boxplot` places 3 category boxes at x = `1, 2, 3` (labeled `Furniture`, `Office Supplies`, `Technology`), while `Profit` is on the y-axis! Setting `set_xticks(np.arange(0, 5000, 1000))` instead of `set_yticks` (or applying it to a `Sales` x-axis) pushes the x-axis out to `4000` and squashes the 3 boxes onto the left edge.
- **Option B (Incorrect):** `np.arange(0, 5000, 1000)` stops before `5000`, producing `[0, 1000, 2000, 3000, 4000]`.
- **Option C (Incorrect):** `set_xticks` only adjusts tick locations on the x-axis.
- **Option D (Incorrect):** `np.arange` belongs to NumPy and is unrelated to Seaborn.

</details>

---

### 56. Question

A business analyst plots a **pie chart** of `Sub-Category` (17 distinct subcategories) with `plt.pie()`, and a **bar chart** of `Sub-Category` average profit with `plt.barh()`.

Why is the horizontal bar chart (`plt.barh()`) strongly preferred over the pie chart for comparing 17 subcategories' profit?

- [ ] **A.** Pie charts cannot represent negative values (such as loss-making subcategories like Tables), whereas bar charts naturally show positive and negative bars around zero.
- [ ] **B.** With 17 categories, pie slices become crowded and hard to compare visually by angle, whereas horizontal bars cleanly align readable category labels on the y-axis.
- [ ] **C.** `plt.barh()` automatically sorts bars by Pearson correlation.
- [ ] **D.** `plt.pie()` only accepts up to 3 categories in Matplotlib.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** `plt.pie()` requires non-negative sizes (part-of-whole shares); negative profits break or raise errors in pie charts, while `barh()` displays negative losses extending left of `0`.
- **Option B (Correct):** 17 labels fit clearly on the vertical axis of `plt.barh()`, and human perception compares bar lengths far more accurately than 17 pie angles.
- **Option C (Incorrect):** `plt.barh()` plots data in the order given unless sorted in Pandas first.
- **Option D (Incorrect):** `plt.pie()` can technically plot more than 3 slices, though readability degrades rapidly.

</details>

---

### 57. Question

A stakeholder sees `Profit` in `Sample Superstore` has:
- `mean = $28.66`
- `std = $234.26`
- `25% = $1.73`, `50% = $8.67`, `75% = $29.36`

Why is the standard deviation (`$234.26`) more than 8× larger than the mean (`$28.66`), and what does that tell us?

- [ ] **A.** Extreme profit gains (up to `+$8,399.98`) and severe losses (down to `-$6,599.98`) create massive squared deviations from the mean, inflating `std` far beyond the typical IQR (`$27.63`).
- [ ] **B.** At least 50% of all transactions must have `Profit > $234.26`.
- [ ] **C.** Standard deviation is always smaller than `Q3 - Q1`.
- [ ] **D.** Pandas encountered missing values and replaced them with `234.26`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** While the middle 50% of orders earn between `$1.73` and `$29.36` (`IQR = $27.63`), extreme outliers in both directions (`-$6,599.98` to `+$8,399.98`) dramatically inflate the standard deviation (`$234.26`).
- **Option B (Incorrect):** `75%` of transactions earn `<= $29.36`, so far fewer than 25% exceed `$234.26`.
- **Option C (Incorrect):** Here `std` (`234.26`) is nearly 8.5× larger than `IQR` (`27.63`).
- **Option D (Incorrect):** There are zero missing values in `Sample Superstore`.

</details>

---

### 58. Question

An analyst is checking a daily active users (DAU) table across two cohorts before building a retention pivot table:

```python
cohort = pd.DataFrame({
    "cohort_month": ["Jan", "Jan", "Jan", "Feb", "Feb", "Feb"],
    "month_number": [0, 1, 2, 0, 1, 2],
    "active_users": [1000, 600, 450, 1200, 780, 600]
})
```

Suppose the February row for `month_number = 0` were accidentally placed *after* `month_number = 1` in the raw table before running `.transform(lambda x: x / x.iloc[0] * 100)`.

What subtle bug would occur?

- [ ] **A.** `x.iloc[0]` would divide by `Feb` Month-1 users (`780`) instead of Month-0 users (`1200`), inflating Month-0 retention above `100%` unless the DataFrame is sorted by `month_number` first!
- [ ] **B.** `groupby("cohort_month")` would crash with a `KeyError`.
- [ ] **C.** `pivot()` would sum `active_users` instead of plotting `retention_pct`.
- [ ] **D.** Pandas always sorts `month_number` ascending automatically inside `.groupby().transform()`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `x.iloc[0]` grabs the first row in current DataFrame order within each group, not necessarily `month_number == 0`; sorting by `["cohort_month", "month_number"]` (or using `x.max()` / explicit lookup of `month_number == 0`) prevents this subtle pipeline bug.
- **Option B (Incorrect):** `groupby("cohort_month")` succeeds regardless of row order.
- **Option C (Incorrect):** `pivot()` reshapes `values="retention_pct"` directly without aggregation.
- **Option D (Incorrect):** `.groupby()` preserves original within-group row order rather than sorting by other columns.

</details>

---

### 59. Question

An e-commerce company notices in its funnel table:
- `Visited site`: 25,000
- `Viewed product`: 15,000
- `Added to cart`: 3,000
- `Completed purchase`: 1,800

Where is the single sharpest relative drop-off in this funnel, and which business team should investigate first?

- [ ] **A.** Between `Viewed product` and `Added to cart` (only 20% convert, an 80% drop-off) — Product/Merchandising/Pricing teams should examine product page clarity, pricing, stock availability, or CTA visibility.
- [ ] **B.** Between `Added to cart` and `Completed purchase` (only 60% convert, a 40% drop-off) — this is the largest relative drop.
- [ ] **C.** Between `Visited site` and `Viewed product` (60% convert, a 40% drop-off) — this is the largest relative drop.
- [ ] **D.** At `Completed purchase`, because 1,800 is the smallest number.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Step conversions are `15,000/25,000 = 60%` (40% drop), `3,000/15,000 = 20%` (80% drop), and `1,800/3,000 = 60%` (40% drop). The 80% loss from product view to cart add is by far the sharpest bottleneck.
- **Option B (Incorrect):** A 40% drop (60% conversion) is half as severe as the 80% drop at cart add.
- **Option C (Incorrect):** `Visited -> Viewed` also retains 60% (40% drop).
- **Option D (Incorrect):** Funnel bottlenecks are diagnosed by step-to-step conversion drops, not simply picking the final stage count.

</details>

---

### 60. Question

While plotting `axes[0, 0].hist(df['Sales'], bins=50)` in `EDA (1).ipynb`, the analyst passes `color='red'` and `color='green'` to two `axvline` calls with `label='Mean'` and `label='Median'`, followed by `axes[0, 0].legend()`.

What happens if `label=...` is omitted from `axvline(...)` before calling `axes[0, 0].legend()`?

- [ ] **A.** Matplotlib raises a warning or produces an empty legend because no artists on `axes[0, 0]` have labels registered for the legend.
- [ ] **B.** Matplotlib automatically guesses the labels `"Mean"` and `"Median"` from the `df['Sales'].mean()` expression.
- [ ] **C.** `axvline` refuses to draw vertical lines without a `label` argument.
- [ ] **D.** The histogram bars automatically turn red and green.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `legend()` only displays artists that have a `label` string assigned (and not starting with `_`); omitting `label` leaves those lines out of the legend.
- **Option B (Incorrect):** Matplotlib cannot inspect Python expressions like `df['Sales'].mean()` to auto-name legend entries.
- **Option C (Incorrect):** `label` is optional for drawing reference lines; it is only required to show them in `.legend()`.
- **Option D (Incorrect):** Histogram bar colors stay default blue unless explicitly passed `color=...` to `.hist()`.

</details>

---

### 61. Question

A data team is preparing an EDA report for executives on `Sample Superstore` (`9,994` rows). Which practices align with both the Pre-Notes and Lecture Notes?

- [ ] **A.** Always label charts with a clear title, x-axis label, y-axis label, and legend/colorbar where applicable.
- [ ] **B.** Check encoding (`latin1` vs `utf-8`) and null counts (`isnull().sum()`) before trusting summary numbers.
- [ ] **C.** Translate statistical observations (skewness, outlier rows, category gaps) into concrete business questions and testable hypotheses.
- [ ] **D.** Hide negative `Profit` values when plotting category box plots so executives see cleaner charts.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Clear titles, axis labels, and legends/colorbars are mandatory visualization best practices in `video_summary.md` and `Notes.md`.
- **Option B (Correct):** Loading integrity and missing-value verification come first in the EDA workflow.
- **Option C (Correct):** Business thinking connects EDA observations directly to actionable business questions and hypotheses.
- **Option D (Incorrect):** Cell 26 explicitly titles the box plot `'Profit by Category (note: negatives exist)'` and adds a red break-even line at `0` so losses are visible, never hidden.

</details>

---

### 62. Question

Suppose an analyst creates a scatter plot with many overlapping data points (`n = 9,994`) and notices the dense region near `(Discount=0.2, Profit=10)` looks like a solid ink blob where point density cannot be seen.

Which Matplotlib parameter directly helps reveal point density in overlapping scatter regions?

- [ ] **A.** Lowering `alpha` (for example, `alpha=0.3` instead of default `1.0`) so overlapping points accumulate darker shading.
- [ ] **B.** Setting `alpha=0` so every point disappears.
- [ ] **C.** Setting `figsize=(1, 1)` to compress all 9,994 points tighter.
- [ ] **D.** Replacing `plt.scatter()` with `plt.pie()`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Reducing `alpha` (transparency between `0` and `1`) makes sparse outliers faint and dense overlapping clusters visibly darker/richer.
- **Option B (Incorrect):** `alpha=0` makes points completely invisible.
- **Option C (Incorrect):** Smaller `figsize` worsens overplotting.
- **Option D (Incorrect):** Pie charts cannot display bivariate scatter density.

</details>

---

### 63. Question

An analyst checks `df.shape` on a newly loaded CSV and gets `(9994, 21)`. After running `df.isnull().sum()`, the analyst gets `0` for all 21 columns. Next, the analyst wants to know whether the 21 columns include string categories, integers, and floats, plus approximate memory usage in one call.

Which single DataFrame method provides all of that together?

- [ ] **A.** `df.info()`
- [ ] **B.** `df.describe()`
- [ ] **C.** `df.columns`
- [ ] **D.** `df.nunique()`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `df.info()` prints total entries (`9994`), column index, column names, `Non-Null Count`, `Dtype` (`int64`, `float64`, `object`), dtype summary counts, and `memory usage`.
- **Option B (Incorrect):** `df.describe()` summarizes numeric statistics by default and omits `object` columns and memory usage.
- **Option C (Incorrect):** `df.columns` returns only the `Index` of column names.
- **Option D (Incorrect):** `df.nunique()` counts unique values per column without dtypes or memory usage.

</details>

---

### 64. Question

Consider a dataset of retail transactions where `Sales` has `Q1 = 17.28`, `Median = 54.49`, `Q3 = 209.94`, and `Max = 22638.48`.

Which statements about the IQR outlier test on `Sales` are true?

- [ ] **A.** `IQR = Q3 - Q1 = 192.66`.
- [ ] **B.** Any sale above `Q3 + 1.5 × IQR = 498.93` is flagged as an upper statistical outlier by the IQR rule.
- [ ] **C.** The lower bound `Q1 - 1.5 × IQR = -271.71` cannot flag any real sale because `Sales` has a minimum of `0.44` (non-negative).
- [ ] **D.** Every transaction above `$498.93` must be a data-entry error and should be deleted immediately.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `209.94 - 17.28 = 192.66`.
- **Option B (Correct):** `209.94 + 1.5 × 192.66 = 209.94 + 288.99 = 498.93`.
- **Option C (Correct):** `17.28 - 288.99 = -271.71`, and since `min(Sales) = 0.44 > -271.71`, zero rows fall below the lower fence.
- **Option D (Incorrect):** In right-skewed retail sales, legitimate bulk/enterprise purchases frequently exceed `$498.93` (up to `$22,638.48`); they are real high-value orders, not errors to delete.

</details>

---

### 65. Question

During a review of `Sample Superstore`, an analyst filters:

```python
df[df["Profit"] < 0]
```

Why is creating this filtered subset a key step in business-focused EDA?

- [ ] **A.** It isolates all loss-making line items so the analyst can quantify total dollars lost, find which `Sub-Category` or `State` generates most losses, and check whether high `Discount` rates concentrate in this subset.
- [ ] **B.** It permanently deletes negative-profit rows from `df` in memory.
- [ ] **C.** It sorts `df` alphabetically by `Customer Name`.
- [ ] **D.** It computes the Pearson correlation of all 21 columns automatically.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Boolean filtering (`df[df["Profit"] < 0]`) lets an analyst directly inspect the unprofitable segment of the business to discover root causes (e.g., Machines/Tables or steep discounts).
- **Option B (Incorrect):** Boolean indexing returns a new view/DataFrame without mutating `df` unless reassigned.
- **Option C (Incorrect):** Filtering preserves row order and does not sort.
- **Option D (Incorrect):** Boolean filtering returns rows, not a correlation matrix.

</details>

---

### 66. Question

An analyst runs `df['Sales'].skew()` and gets `+12.97`, while `df['Discount'].corr(df['Sales'])` is `-0.028`.

What do these two numbers indicate about the `Sales` column?

- [ ] **A.** `Sales` is heavily right-skewed (a strong positive tail of very large sales), and `Sales` has virtually zero linear correlation with `Discount` (`-0.028`).
- [ ] **B.** `Sales` is left-skewed because `-0.028` is negative.
- [ ] **C.** `Sales` and `Discount` move together in a strong inverse linear pattern.
- [ ] **D.** Skewness cannot exceed `1.0`, so `+12.97` indicates a syntax error.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Skewness `+12.97 >> 0` confirms severe right-skewness, and `r = -0.028` (very close to `0`) indicates almost no linear relationship between order `Sales` and `Discount`.
- **Option B (Incorrect):** Skewness direction is determined by `.skew()` (`+12.97`, right-skewed), not by correlation with another column.
- **Option C (Incorrect):** `-0.028` is essentially zero correlation, not a strong inverse relationship.
- **Option D (Incorrect):** Unlike correlation (bounded in `[-1, +1]`), skewness is unbounded and can easily exceed `1.0` when heavy tails exist.

</details>

---

### 67. Question

A startup tracks its user retention by cohort and notices that Month-1 retention jumped from `42%` in January to `68%` in February, while **Month-0 active users** fell from `5,000` in January to `800` in February.

What business nuance must the analyst mention when presenting this finding?

- [ ] **A.** Retention rate improved sharply (`42%` → `68%`), possibly because February attracted higher-intent users or changed onboarding, *while* acquisition volume fell (`5,000` → `800`) — both acquisition size and retention percentage matter together.
- [ ] **B.** Month-0 retention for February must be `16%` (`800 / 5000`).
- [ ] **C.** Retention percentages can never be compared across cohorts of different starting sizes.
- [ ] **D.** The February cohort automatically generated more total retained users in Month 1 than January.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Comparing percentages alongside absolute cohort sizes reveals the full business story: February users retained better (`68%` of `800 = 544` users) even though top-of-funnel acquisition shrank compared to January (`42%` of `5,000 = 2,100` users).
- **Option B (Incorrect):** Month-0 retention for every cohort is defined against itself (`800 / 800 = 100%`).
- **Option C (Incorrect):** Normalizing each cohort to its own Month-0 baseline (`100%`) is specifically designed to compare cohorts of differing sizes, though absolute volume also provides vital business context.
- **Option D (Incorrect):** January retained `2,100` users at Month 1, whereas February retained `544` users.

</details>

---

### 68. Question

Which of the following are valid ways to avoid misinterpreting an average (`mean`) during EDA?

- [ ] **A.** Always inspect `median` (`50%`) alongside `mean` in `df.describe()`.
- [ ] **B.** Plot a histogram with vertical lines (`axvline`) for both `mean` and `median` to visually verify skew.
- [ ] **C.** Plot a box plot (`plt.boxplot()`) to inspect quartile spread (`Q1` to `Q3`) and extreme outliers.
- [ ] **D.** Drop the smallest 50% of values so the mean matches the maximum.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Comparing `mean` vs `50%` (median) immediately signals skewness.
- **Option B (Correct):** Overlaying `mean` and `median` reference lines on a histogram makes distribution tilt unmistakable.
- **Option C (Correct):** Box plots summarize quartiles and highlight extreme points driving mean distortion.
- **Option D (Incorrect):** Dropping half the dataset destroys data integrity.

</details>

---

### 69. Question

An analyst runs `df['Region'].value_counts()` and `df['Category'].value_counts()` on a retail dataset and wants to visualize **average profit by Category and Sub-Category** (the second exercise left in `EDA (1).ipynb` Cell 26).

Which Pandas expression prepares the exact summary needed for that chart?

- [ ] **A.** `df.groupby(["Category", "Sub-Category"])["Profit"].mean()`
- [ ] **B.** `df[["Category", "Sub-Category"]].corr()`
- [ ] **C.** `df["Profit"].quantile(0.25)`
- [ ] **D.** `df["Category"].nunique() + df["Sub-Category"].nunique()`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Grouping by both `Category` and `Sub-Category` and taking `.mean()` of `Profit` computes average profit for every Category–Sub-Category combination, ready for a bar chart.
- **Option B (Incorrect):** `.corr()` requires numeric columns, not string categories.
- **Option C (Incorrect):** `quantile(0.25)` computes a single overall `Q1` across all rows without grouping.
- **Option D (Incorrect):** Summing unique counts returns an integer (`3 + 17 = 20`), not average profits.

</details>

---

### 70. Question

In `Sample Superstore`, an analyst notices the maximum `Profit` row (`+$8,399.98`) occurred in `Technology` (`Corporate` segment, `Standard Class`), while the minimum `Profit` row (`-$6,599.98`) also occurred in `Technology` (`Consumer` segment, `Standard Class`, `Machines`, `70%` discount).

What key EDA lesson does this pair of extreme transactions teach?

- [ ] **A.** Category-level averages hide massive within-category variance; slicing further by `Sub-Category`, `Segment`, and `Discount` explains why one `Technology` item made `$8.4k` while another lost `$6.6k`.
- [ ] **B.** `Standard Class` shipping always causes either huge profits or huge losses and should be discontinued.
- [ ] **C.** `Technology` is the worst-performing category overall.
- [ ] **D.** Extreme profit and extreme loss cancel each other out, meaning no investigation is needed.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Both extremes live in `Technology` and `Standard Class`, proving that broad category aggregates mask huge sub-category (`Copiers` vs `Machines`) and pricing/discount effects.
- **Option B (Incorrect):** `Standard Class` simply accounts for ~60% of all orders, so extremes are statistically likely to appear in it without shipping mode causing the margin swing.
- **Option C (Incorrect):** `Technology` actually contains the single highest profit record and strong positive profits overall.
- **Option D (Incorrect):** Ignoring massive losses because other products earn profit leaves margin leakage unfixed.

</details>

---

### 71. Question

Look closely at Cells 2–3 of `EDA (1).ipynb`:

```python
# Cell 2:
df = pd.read_csv('/content/Sample - Superstore.csv')

# Cell 3:
df = pd.read_csv('/content/Sample - Superstore.csv', encoding='latin1')
```

Why did Cell 2 fail while Cell 3 succeeded?

- [ ] **A.** Cell 2 used Pandas' default `utf-8` decoder, which threw `UnicodeDecodeError` on byte `0xa0`, whereas Cell 3 explicitly set `encoding='latin1'`, which maps single bytes `0x00–0xFF` validly.
- [ ] **B.** Cell 2 failed because `/content/` paths require `latin1` in Google Colab.
- [ ] **C.** Cell 3 automatically compressed the file from 21 columns to 4 columns.
- [ ] **D.** Cell 2 failed because `seaborn` had not been called yet.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Byte `0xa0` (non-breaking space in Latin-1 / Windows-1252) is not a valid standalone UTF-8 start byte, causing `pd.read_csv()`'s default `utf-8` reader to raise `UnicodeDecodeError` until `encoding='latin1'` is specified.
- **Option B (Incorrect):** Directory paths do not determine character encoding; the file's byte encoding does.
- **Option C (Incorrect):** `encoding='latin1'` preserves all 21 columns and 9,994 rows.
- **Option D (Incorrect):** `seaborn` is a plotting library and has no role in CSV decoding.

</details>

---

### 72. Question

Examine the exact output of Cell 7 (`df.info()`) in `EDA (1).ipynb`:

```rust
<class 'pandas.core.frame.DataFrame'>
RangeIndex: 9994 entries, 0 to 9993
Data columns (total 21 columns):
...
dtypes: float64(3), int64(3), object(15)
memory usage: 1.6+ MB
```

Which columns make up the `float64(3)` and `int64(3)` counts in this DataFrame?

- [ ] **A.** `float64(3)`: `Sales`, `Discount`, `Profit`; `int64(3)`: `Row ID`, `Postal Code`, `Quantity`
- [ ] **B.** `float64(3)`: `Order Date`, `Ship Date`, `Sales`; `int64(3)`: `Row ID`, `Quantity`, `Discount`
- [ ] **C.** `float64(3)`: `Sales`, `Quantity`, `Profit`; `int64(3)`: `Row ID`, `Postal Code`, `Discount`
- [ ] **D.** `float64(3)`: `Postal Code`, `Sales`, `Profit`; `int64(3)`: `Row ID`, `Customer ID`, `Quantity`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** From Cell 6 (`df.dtypes`), the 3 `float64` columns are `Sales`, `Discount`, and `Profit`; the 3 `int64` columns are `Row ID`, `Postal Code`, and `Quantity`; the remaining 15 columns are `object`.
- **Option B (Incorrect):** `Order Date` and `Ship Date` are `object`, while `Discount` is `float64`.
- **Option C (Incorrect):** `Quantity` is `int64` and `Discount` is `float64`, not vice versa.
- **Option D (Incorrect):** `Postal Code` is `int64` and `Customer ID` is `object`.

</details>

---

### 73. Question

Inspect Cells 14–16 of `EDA (1).ipynb`:

```python
df['Ship Mode'].nunique()      # Output: 4
df['Ship Mode'].unique()       # Output: array(['Second Class', 'Standard Class', 'First Class', 'Same Day'], dtype=object)
df['Ship Mode'].value_counts()
```

Output of `value_counts()`:

```rust
Ship Mode
Standard Class    5968
Second Class      1945
First Class       1538
Same Day           543
Name: count, dtype: int64
```

Why does `df['Ship Mode'].unique()` return `'Second Class'` first, whereas `value_counts()` lists `'Standard Class'` first?

- [ ] **A.** `.unique()` returns distinct values in order of **first appearance** in the DataFrame (row 0 is `'Second Class'`), whereas `.value_counts()` sorts results in **descending order of frequency** by default.
- [ ] **B.** `.unique()` sorts alphabetically descending, while `.value_counts()` sorts alphabetically ascending.
- [ ] **C.** `.unique()` skips `'Standard Class'` unless `.dropna()` is called first.
- [ ] **D.** `.value_counts()` always sorts categories by shipping speed from slowest to fastest.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In Cell 12 (`df.head()`), row 0 has `'Second Class'`, so `.unique()` emits `'Second Class'` first (appearance order), while `.value_counts()` defaults to `sort=True, ascending=False` (count order: 5968, 1945, 1538, 543).
- **Option B (Incorrect):** Neither order is alphabetical (`S`econd, `S`tandard, `F`irst, `S`ame).
- **Option C (Incorrect):** `'Standard Class'` appears in both outputs.
- **Option D (Incorrect):** `'First Class'` (1,538) is faster than `'Second Class'` (1,945), yet `'Second Class'` appears above `'First Class'` because its row count is higher.

</details>

---

### 74. Question

Look at Cell 24 and Cell 25 of `EDA (1).ipynb`:

```python
# Cell 24:
np.arange(0, 6000, 1000)

# Cell 25:
xticks = np.arange(0, 5000, 1000)
```

What exact arrays are produced by Cell 24 and Cell 25, respectively?

- [ ] **A.** Cell 24: `array([0, 1000, 2000, 3000, 4000, 5000])`; Cell 25: `array([0, 1000, 2000, 3000, 4000])`
- [ ] **B.** Cell 24: `array([0, 1000, 2000, 3000, 4000, 5000, 6000])`; Cell 25: `array([0, 1000, 2000, 3000, 4000, 5000])`
- [ ] **C.** Cell 24: `array([1000, 2000, 3000, 4000, 5000, 6000])`; Cell 25: `array([1000, 2000, 3000, 4000, 5000])`
- [ ] **D.** Cell 24: `array([0, 6000])`; Cell 25: `array([0, 5000])`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `np.arange(start, stop, step)` includes `start` and excludes `stop`, so `np.arange(0, 6000, 1000)` produces 6 elements (`0` through `5000`), and `np.arange(0, 5000, 1000)` produces 5 elements (`0` through `4000`).
- **Option B (Incorrect):** The `stop` boundary (`6000`, `5000`) is exclusive in `np.arange`.
- **Option C (Incorrect):** `start=0` is always included as the first element.
- **Option D (Incorrect):** The third argument (`1000`) is step size, not count.

</details>

---

### 75. Question

Look closely at Cell 26 of `EDA (1).ipynb`:

```python
categories = df['Category'].unique()
profit_data = [df[df['Category'] == cat]['Profit'].values for cat in categories]
axes[0, 1].boxplot(profit_data, tick_labels=categories, patch_artist=True,
                   boxprops=dict(facecolor='lightblue'))
```

What does `patch_artist=True` do in `axes[0, 1].boxplot(...)`, and why is it paired with `boxprops=dict(facecolor='lightblue')`?

- [ ] **A.** By default, Matplotlib box plots draw unfilled wireframes (`Line2D` boxes); setting `patch_artist=True` renders boxes as filled `Patch` polygons so `facecolor='lightblue'` can color the box interiors.
- [ ] **B.** `patch_artist=True` automatically removes all outlier dots outside the whiskers.
- [ ] **C.** `patch_artist=True` converts the box plot into a filled area chart over time.
- [ ] **D.** `patch_artist=True` computes `Q1`, `Q2`, and `Q3` using the mean instead of the median.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In Matplotlib, `boxplot()` requires `patch_artist=True` before `boxprops` `facecolor` will fill the rectangular IQR boxes; without it, passing `facecolor` fails or has no fill effect.
- **Option B (Incorrect):** Outlier fliers remain visible (controlled separately by `showfliers`).
- **Option C (Incorrect):** It still renders a box-and-whisker plot.
- **Option D (Incorrect):** Quartile definitions are unchanged by styling parameters.

</details>

---
### 76. Question

Examine the code and output from Cell 23 of `EDA (1).ipynb`:

```python
df[df['Profit'] <= -6599]
```

Output summary:
```rust
Row ID: 7773 | Index: 7772 | Order ID: CA-2016-108196 | Discount: 0.7 | Profit: -6599.978
[1 rows x 21 columns]
```

Why is the DataFrame index label `7772` while `Row ID` is `7773`?

- [ ] **A.** Pandas' default `RangeIndex` is 0-based (`0` to `9993`), whereas the CSV's `Row ID` column is 1-based (`1` to `9994`).
- [ ] **B.** Row `7772` was deleted earlier in Cell 12, shifting `Row ID` by one.
- [ ] **C.** `df[df['Profit'] <= -6599]` resets the index and adds 1 to `Row ID`.
- [ ] **D.** `Row ID` counts only unique `Order ID`s.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Cell 7 (`df.info()`) shows `RangeIndex: 9994 entries, 0 to 9993`, while Cell 4 (`df`) shows row `0` has `Row ID = 1` and row `9993` has `Row ID = 9994`, so `Row ID = index + 1`.
- **Option B (Incorrect):** No rows were deleted (`9994` rows remain).
- **Option C (Incorrect):** Boolean filtering preserves the original DataFrame index labels (`7772`) and does not mutate `Row ID`.
- **Option D (Incorrect):** There are `5,009` unique `Order ID`s, whereas `Row ID` runs up to `9,994`.

</details>

---

### 77. Question

Inspect Cell 28 and Cell 29 of `EDA (1).ipynb`:

```python
categories = df['Category'].unique()
Profit_data = [df[df['Category'] == cat]['Profit'].values for cat in categories]
```

Which statements accurately describe the Python object `Profit_data`?

- [ ] **A.** `Profit_data` is a Python `list` of length `3`, because `df['Category'].unique()` contains 3 categories (`'Furniture'`, `'Office Supplies'`, `'Technology'`).
- [ ] **B.** Each element inside `Profit_data` is a 1D NumPy `ndarray` containing all `Profit` values for that respective category.
- [ ] **C.** All three NumPy arrays inside `Profit_data` must have the exact same length (`3,331` elements each).
- [ ] **D.** Calling `.values` extracts a NumPy array without Pandas Series index overhead, making it clean input for `axes[0, 1].boxplot(...)`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** `categories` has 3 elements (`array(['Furniture', 'Office Supplies', 'Technology'])`), so the list comprehension creates a 3-element list.
- **Option B (Correct):** Accessing `['Profit'].values` yields a 1D NumPy array of floats for each category.
- **Option C (Incorrect):** Categories in `Sample Superstore` do not have equal row counts (`Office Supplies` is much larger than `Furniture` and `Technology`), and `boxplot()` accepts arrays of unequal lengths.
- **Option D (Correct):** Passing a list of 1D NumPy arrays directly into `axes[0, 1].boxplot(profit_data, ...)` plots one box per category.

</details>

---

### 78. Question

In Cell 26 of `EDA (1).ipynb`, the analyst writes:

```python
fig, axes = plt.subplots(2, 2, figsize=(12, 9))
axes[0, 0].hist(df['Sales'], bins=50)
...
axes[0, 1].boxplot(profit_data, tick_labels=categories, patch_artist=True,
                   boxprops=dict(facecolor='lightblue'))
```

Output plain-text summary:
```rust
<Figure size 1200x900 with 4 Axes>
```

Why does `<Figure size 1200x900 with 4 Axes>` report `1200x900` when `figsize=(12, 9)` was passed, and why are 2 of the 4 Axes blank?

- [ ] **A.** Matplotlib's default DPI is `100` pixels per inch (`12 × 100 = 1200`, `9 × 100 = 900`), and only `axes[0, 0]` and `axes[0, 1]` were plotted while `axes[1, 0]` and `axes[1, 1]` remained unused placeholders.
- [ ] **B.** `figsize=(12, 9)` multiplies values by `100` centimeters and creates 4 histograms automatically.
- [ ] **C.** Matplotlib hides `axes[1, 0]` and `axes[1, 1]` because only 2 categories exist.
- [ ] **D.** `bins=50` resizes the figure from `(12, 9)` to `(1200, 900)` inches.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `figsize=(12, 9)` in inches at Matplotlib's default `dpi=100` renders a `1200×900` pixel canvas; `(2, 2)` creates 4 axes (`[0,0]`, `[0,1]`, `[1,0]`, `[1,1]`), and the bottom two were left as `#Bar chart` comments.
- **Option B (Incorrect):** Units are inches × dpi, not centimeters, and empty axes are not auto-populated.
- **Option C (Incorrect):** Three categories exist, and all three were drawn inside the single axis `axes[0, 1]`.
- **Option D (Incorrect):** `bins=50` affects only the histogram bar count, not figure pixel size.

</details>

---

### 79. Question

Inspect Cell 31 of `EDA (1).ipynb`:

```python
plt.figure(figsize=(8, 5))
scatter = plt.scatter(df['Discount'], df['Profit'], c=df['Sales'])
plt.colorbar(scatter, label='Order Sales ($)')
plt.axhline(0, color='red', lw=1, linestyle='--')
plt.xlabel('Discount Rate')
plt.ylabel('Profit ($)')
plt.title('Discount vs Profit — Coloured by Sales Volume\nHigher discount = more losses')
print("Correlation (Discount vs Profit):", df['Discount'].corr(df['Profit']).round(3))
plt.show()
```

Output stdout:
```rust
Correlation (Discount vs Profit): -0.219
```

Why does `plt.colorbar(scatter, label='Order Sales ($)')` receive the `scatter` return object?

- [ ] **A.** `plt.scatter(...)` returns a `PathCollection` (a `ScalarMappable`) that holds the numeric-to-color mapping (`vmin` to `vmax` of `df['Sales']`), which `plt.colorbar()` needs to draw the matching color scale and label.
- [ ] **B.** `scatter` contains the rounded correlation coefficient `-0.219`.
- [ ] **C.** Passing `scatter` forces `plt.axhline(0)` to change from red to yellow.
- [ ] **D.** Without assigning `scatter = ...`, `plt.scatter()` does not plot any points.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `PathCollection` returned by `plt.scatter(..., c=df['Sales'])` stores the colormap and normalization range, allowing `plt.colorbar(scatter, ...)` to attach the calibrated legend explicitly.
- **Option B (Incorrect):** `-0.219` comes from `df['Discount'].corr(df['Profit']).round(3)`.
- **Option C (Incorrect):** `plt.axhline(0, color='red', ...)` remains red regardless of `scatter`.
- **Option D (Incorrect):** `plt.scatter()` plots points even if its return value is not assigned, and `plt.colorbar()` without args uses the most recent mappable.

</details>

---

### 80. Question

Compare Cell 33 and Cell 34 of `EDA (1).ipynb`:

```python
# Cell 33:
df['Discount'].corr(df['Profit']).round(3)
# Output: np.float64(-0.219)

# Cell 34:
df[['Sales', 'Quantity', 'Discount', 'Profit']].corr()
```

Output of Cell 34:
```rust
             Sales  Quantity  Discount    Profit
Sales     1.000000  0.200795 -0.028190  0.479064
Quantity  0.200795  1.000000  0.008623  0.066253
Discount -0.028190  0.008623  1.000000 -0.219487
Profit    0.479064  0.066253 -0.219487  1.000000
```

Which statements about these two cells are true?

- [ ] **A.** Cell 33 returns a scalar `np.float64` rounded to 3 decimal places (`-0.219`), whereas Cell 34 returns a `4 × 4` symmetric DataFrame correlation matrix.
- [ ] **B.** In Cell 34, the strongest non-diagonal correlation is between `Sales` and `Profit` (`0.479064`).
- [ ] **C.** In Cell 34, the weakest correlation magnitude (closest to `0`) is between `Quantity` and `Discount` (`0.008623`).
- [ ] **D.** The matrix in Cell 34 is asymmetric because `corr(Sales, Profit)` differs from `corr(Profit, Sales)`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Series `.corr(other)` returns one float; DataFrame `.corr()` returns the pairwise matrix across all selected numeric columns.
- **Option B (Correct):** Off-diagonal magnitudes are `0.479064` (`Sales`–`Profit`), `-0.219487` (`Discount`–`Profit`), `0.200795` (`Sales`–`Quantity`), `0.066253` (`Quantity`–`Profit`), `-0.028190` (`Sales`–`Discount`), and `0.008623` (`Quantity`–`Discount`).
- **Option C (Correct):** `|0.008623|` is practically zero, closest to `0` among all pairs.
- **Option D (Incorrect):** Pearson correlation is symmetric: `corr(X, Y) == corr(Y, X)` (both are `0.479064`).

</details>

---

### 81. Question

Look at the funnel code from `Pre-Notes.md`:

```python
funnel = pd.DataFrame({
    "stage": ["Visited site", "Added to cart", "Started checkout", "Completed purchase"],
    "users": [10000, 3500, 2000, 1200]
})

funnel["conversion_from_prev"] = (funnel["users"] / funnel["users"].shift(1) * 100).round(1)
funnel["conversion_from_top"] = (funnel["users"] / funnel["users"].iloc[0] * 100).round(1)
```

Why does `funnel.loc[0, "conversion_from_prev"]` evaluate to `NaN`, while `funnel.loc[0, "conversion_from_top"]` evaluates to `100.0`?

- [ ] **A.** `.shift(1)` shifts values down by one row, placing `NaN` at index `0` (since there is no previous stage before `"Visited site"`), whereas `.iloc[0]` divides `10000 / 10000 * 100 = 100.0`.
- [ ] **B.** Pandas automatically replaces any result equal to `100.0` with `NaN` when `.shift(1)` is used.
- [ ] **C.** `.iloc[0]` ignores row `0` and divides by row `1` (`3500`).
- [ ] **D.** `round(1)` converts integers to `NaN` on the first row.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `funnel["users"].shift(1)` yields `[NaN, 10000, 3500, 2000]`, so dividing index `0` by `NaN` yields `NaN`; `funnel["users"].iloc[0]` is `10000`, so index `0` gives `100.0`.
- **Option B (Incorrect):** `NaN` occurs because there is no prior element at index `0` after shifting.
- **Option C (Incorrect):** `.iloc[0]` selects the first element (`10000`).
- **Option D (Incorrect):** `.round(1)` rounds floats normally; it never introduces `NaN`.

</details>

---

### 82. Question

Look at the cohort retention code from `Pre-Notes.md`:

```python
cohort = pd.DataFrame({
    "cohort_month": ["Jan", "Jan", "Jan", "Feb", "Feb", "Feb"],
    "month_number": [0, 1, 2, 0, 1, 2],
    "active_users": [1000, 600, 450, 1200, 780, 600]
})

cohort["retention_pct"] = cohort.groupby("cohort_month")["active_users"] \
    .transform(lambda x: (x / x.iloc[0] * 100).round(1))

pivot = cohort.pivot(index="cohort_month", columns="month_number", values="retention_pct")
```

Why does the output of `print(pivot)` display `"Feb"` on the first row and `"Jan"` on the second row, even though `"Jan"` appeared first in `cohort`?

- [ ] **A.** `df.pivot()` sorts the resulting index (`cohort_month`) alphabetically by default (`"Feb"` comes before `"Jan"`).
- [ ] **B.** `groupby("cohort_month")` deleted `"Jan"` and recreated it at the bottom.
- [ ] **C.** `"Feb"` had more active users (`1200 > 1000`), so `pivot()` sorted descending by `active_users`.
- [ ] **D.** `month_number` forced alphabetical sorting on `active_users`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `DataFrame.pivot` aligns unique index labels in sorted lexicographical order (`"F"` before `"J"`), which is why `"Feb"` appears above `"Jan"` in the `Pre-Notes.md` output.
- **Option B (Incorrect):** `groupby().transform()` preserves the original index order; `pivot()` is what sorts the index labels.
- **Option C (Incorrect):** Sorting is alphabetical on the `cohort_month` string (`"Feb" < "Jan"`), not by `active_users`.
- **Option D (Incorrect):** Columns (`0, 1, 2`) are sorted independently of row index alphabetical order.

</details>

---

### 83. Question

What happens if an analyst calls `.agg(...)` instead of `.transform(...)` in the cohort retention line:

```python
cohort["retention_pct"] = cohort.groupby("cohort_month")["active_users"] \
    .agg(lambda x: (x / x.iloc[0] * 100).round(1))
```

What error or behavioral difference occurs?

- [ ] **A.** `.agg()` reduces each group to one aggregated output or mismatches the 6-row DataFrame index (raising a `ValueError` / `TypeError` when assigning back to a 6-row column), whereas `.transform()` returns a Series aligned to all 6 original rows.
- [ ] **B.** `.agg()` automatically builds the pivot table without needing `cohort.pivot(...)`.
- [ ] **C.** `.agg()` multiplies retention by `-1`.
- [ ] **D.** `.agg()` and `.transform()` behave identically when assigning a new column back onto `cohort`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `groupby().transform()` enforces a same-length, same-index result (`len == 6`) so `cohort["retention_pct"] = ...` aligns row-for-row; `.agg()` expects scalar reduction per group and fails when returning a Series/array per group.
- **Option B (Incorrect):** `.agg()` does not pivot columns.
- **Option C (Incorrect):** It does not negate values.
- **Option D (Incorrect):** `transform` preserves row shape (`N` inputs -> `N` outputs), whereas `agg` collapses each group (`G` groups -> `G` rows).

</details>

---

### 84. Question

Inspect the IQR outlier snippet from `Pre-Notes.md`:

```python
Q1 = df["amount"].quantile(0.25)
Q3 = df["amount"].quantile(0.75)
IQR = Q3 - Q1
lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR
outliers = df[(df["amount"] < lower_bound) | (df["amount"] > upper_bound)]
```

What happens if a student mistakenly uses `and` (or `&`) instead of `|` in the boolean filter:
`df[(df["amount"] < lower_bound) & (df["amount"] > upper_bound)]`?

- [ ] **A.** It always returns an empty DataFrame (`0` rows), because no single number can simultaneously be less than `lower_bound` and greater than `upper_bound` (when `IQR >= 0`).
- [ ] **B.** It returns all normal non-outlier rows inside `[lower_bound, upper_bound]`.
- [ ] **C.** It raises a `ZeroDivisionError`.
- [ ] **D.** It returns only the median row.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Since `IQR = Q3 - Q1 >= 0`, `lower_bound <= Q1 <= Q3 <= upper_bound`. No number can be both `< lower_bound` and `> upper_bound` at the same time, so `&` yields 0 rows!
- **Option B (Incorrect):** Non-outliers require `(>= lower_bound) & (<= upper_bound)`, with reversed inequality signs.
- **Option C (Incorrect):** No division occurs in boolean comparison.
- **Option D (Incorrect):** The median lies between `lower_bound` and `upper_bound` and satisfies neither inequality.

</details>

---

### 85. Question

In `EDA (1).ipynb` Cell 12, `df.head()` prints only the first few columns and last few columns separated by `...` in the middle (e.g., `City  ...  Profit`).

Why does Pandas truncate columns with `...` when printing `df.head()`, and how can an analyst still view every column name reliably?

- [ ] **A.** Pandas collapses wide tables for terminal display width; calling `df.columns` or `df.info()` lists all 21 column names without horizontal truncation.
- [ ] **B.** Pandas permanently drops the middle columns from `df` whenever `df.head()` runs.
- [ ] **C.** `...` means those middle columns contain `100%` missing values.
- [ ] **D.** `df.head()` only reads the first 5 columns from the CSV file.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `display.max_columns` truncates wide tables visually with `...`; `df.columns` (Cell 9/19/32) and `df.info()` (Cell 7) display every column name.
- **Option B (Incorrect):** `df.head()` never modifies `df`.
- **Option C (Incorrect):** Cell 8 showed 0 missing values across all 21 columns.
- **Option D (Incorrect):** `df` already holds all 21 columns in memory.

</details>

---

### 86. Question

Look at Cell 22 of `EDA (1).ipynb`:

```python
df[['Sales', 'Quantity', 'Discount', 'Profit']].describe().round(2)
```

What is the exact shape `(rows, columns)` of the DataFrame returned by `df[['Sales', 'Quantity', 'Discount', 'Profit']].describe().round(2)`?

- [ ] **A.** `(8, 4)`
- [ ] **B.** `(4, 8)`
- [ ] **C.** `(9994, 4)`
- [ ] **D.** `(5, 4)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `.describe()` on 4 numeric columns produces 8 summary rows (`count`, `mean`, `std`, `min`, `25%`, `50%`, `75%`, `max`) and 4 columns (`Sales`, `Quantity`, `Discount`, `Profit`), giving shape `(8, 4)`.
- **Option B (Incorrect):** Statistics are rows and columns are variables, unless `.T` (transpose) is called.
- **Option C (Incorrect):** `(9994, 4)` is the shape of `df[['Sales', 'Quantity', 'Discount', 'Profit']]` *before* `.describe()`.
- **Option D (Incorrect):** Standard numeric `.describe()` outputs 8 rows, not 5.

</details>

---

### 87. Question

Suppose an analyst writes:

```python
df.corr()
```

directly on the full `Sample Superstore` DataFrame (`9994 × 21`) instead of `df[['Sales', 'Quantity', 'Discount', 'Profit']].corr()` (Cell 34).

What happens in modern Pandas (Pandas 2.x, used in Colab here where `Name: count, dtype: int64` appears)?

- [ ] **A.** Pandas 2.x raises a `ValueError` (`could not convert string to float: 'CA-2016-152156'`) because `numeric_only` defaults to `False` and `df` contains 15 `object` columns.
- [ ] **B.** Pandas automatically converts `City` and `Category` into Pearson correlations between `-1` and `+1`.
- [ ] **C.** `df.corr()` returns `(9994, 9994)` row correlations.
- [ ] **D.** `df.corr()` silently sets `encoding='latin1'`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In Pandas 2.0+, `DataFrame.corr()` defaults to `numeric_only=False`, so calling `df.corr()` with string `object` columns raises `ValueError`; selecting numeric columns explicitly (`df[['Sales', 'Quantity', 'Discount', 'Profit']].corr()`) avoids the crash and excludes useless ID columns (`Row ID`, `Postal Code`).
- **Option B (Incorrect):** Pandas does not encode text labels into numeric correlations automatically.
- **Option C (Incorrect):** `.corr()` correlates columns (`C × C`), not rows.
- **Option D (Incorrect):** `encoding` applies only to file I/O like `read_csv`.

</details>

---

### 88. Question

Examine the difference between these two Matplotlib calls from `Notes.md` and `EDA (1).ipynb`:

```python
# Snippet 1 (plt interface):
plt.figure(figsize=(8, 5))
plt.xlabel('Discount Rate')
plt.ylabel('Profit ($)')
plt.title('Discount vs Profit')

# Snippet 2 (Axes object interface):
fig, axes = plt.subplots(2, 2, figsize=(12, 9))
axes[0, 0].set_xlabel('Sales')
axes[0, 0].set_ylabel('Frequency')
axes[0, 0].set_title('Sales Distribution')
```

Why does Snippet 2 use `.set_title()` and `.set_xlabel()`, whereas Snippet 1 uses `plt.title()` and `plt.xlabel()`?

- [ ] **A.** `plt.*` functions belong to the `pyplot` state-machine interface operating on the current active axes, whereas `axes[0, 0]` is an explicit `Axes` object whose setter methods are `.set_title()`, `.set_xlabel()`, and `.set_ylabel()`.
- [ ] **B.** `plt.title()` only works for scatter plots, while `.set_title()` only works for histograms.
- [ ] **C.** Calling `axes[0, 0].title('Sales Distribution')` works identically to `.set_title('Sales Distribution')`.
- [ ] **D.** Snippet 1 creates 4 subplots while Snippet 2 creates 1 subplot.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Matplotlib provides both a `pyplot` stateful API (`plt.title`, `plt.xlabel`) and an object-oriented `Axes` API (`ax.set_title`, `ax.set_xlabel`).
- **Option B (Incorrect):** Both APIs work across all chart types.
- **Option C (Incorrect):** On an `Axes` object, `.title` is a Text attribute/object, not a callable setter function; calling `axes[0, 0].title('...')` raises `TypeError: 'Text' object is not callable`.
- **Option D (Incorrect):** Snippet 1 has 1 axes (`plt.figure`), whereas Snippet 2 creates a 2×2 grid of 4 axes.

</details>

---

### 89. Question

Look at Cell 26 of `EDA (1).ipynb` again:

```python
categories = df['Category'].unique()
profit_data = [df[df['Category'] == cat]['Profit'].values for cat in categories]
axes[0, 1].boxplot(profit_data, tick_labels=categories, patch_artist=True,
                   boxprops=dict(facecolor='lightblue'))
axes[0, 1].axhline(0, color='red', lw=1, linestyle='--', label='Break-even')
axes[0, 1].set_title('Profit by Category (note: negatives exist)', fontsize=12)
axes[0, 1].set_ylabel('Profit ($)')
axes[0, 1].legend()
```

Which statements accurately trace what this code renders on `axes[0, 1]`?

- [ ] **A.** Three light-blue boxes appear on the x-axis labeled `'Furniture'`, `'Office Supplies'`, and `'Technology'`.
- [ ] **B.** A red dashed horizontal line (`lw=1`) is drawn across `y = 0` and appears in the legend as `'Break-even'`.
- [ ] **C.** The y-axis is labeled `'Profit ($)'` and the subplot title has font size `12`.
- [ ] **D.** The parameter `tick_labels=categories` throws an error in Matplotlib `3.9+` because `tick_labels` was removed.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `categories` has those 3 strings in that exact order (Cell 27), and `patch_artist=True` + `boxprops` fills the 3 boxes light blue.
- **Option B (Correct):** `axhline(0, color='red', lw=1, linestyle='--', label='Break-even')` draws the break-even reference line and registers it for `.legend()`.
- **Option C (Correct):** `.set_ylabel('Profit ($)')` and `.set_title(..., fontsize=12)` apply directly to `axes[0, 1]`.
- **Option D (Incorrect):** Actually, `tick_labels` was *introduced* in Matplotlib `3.9` to replace the deprecated `labels` parameter in `boxplot()`, which is why Cell 26 ran cleanly in Colab!

</details>

---

### 90. Question

Consider a quick debugging scenario in `EDA (1).ipynb`:
Suppose an analyst writes:

```python
df[df['Ship Mode'] == 'Same Day' & df['Profit'] < 0]
```

without parentheses around each boolean condition.

What happens when Python executes this line?

- [ ] **A.** Python raises a `TypeError` because the bitwise `&` operator has higher precedence than `==` and `<`, attempting `'Same Day' & df['Profit']` first.
- [ ] **B.** Pandas filters rows that are both `'Same Day'` and negative profit without error.
- [ ] **C.** Pandas returns all 9,994 rows unchanged.
- [ ] **D.** Python evaluates `==` before `&`, returning a single boolean scalar `False`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In Python, `&` binds tighter than comparison operators (`==`, `<`), so parentheses are mandatory: `df[(df['Ship Mode'] == 'Same Day') & (df['Profit'] < 0)]`.
- **Option B (Incorrect):** Without parentheses, Python tries `'Same Day' & df['Profit']` and fails with `TypeError`.
- **Option C (Incorrect):** Execution aborts with `TypeError`.
- **Option D (Incorrect):** Operator precedence evaluates `&` *before* `==` and `<`.

</details>

---

### 91. Question

Look at the Pre-Notes dataset snippet:

```python
df = pd.DataFrame({
    "order_id": range(1, 21),
    "amount": [450, 520, 480, 510, 495, 505, 470, 530, 500, 490,
               515, 460, 525, 485, 505, 495, 510, 480, 5000, 500],
    "city": ["Pune"]*10 + ["Mumbai"]*10
})
```

What is the exact integer `order_id` and `city` of the single outlier row returned by `df[(df["amount"] < lower_bound) | (df["amount"] > upper_bound)]`?

- [ ] **A.** `order_id = 19`, `city = "Mumbai"` (at DataFrame index `18`)
- [ ] **B.** `order_id = 18`, `city = "Mumbai"` (at DataFrame index `18`)
- [ ] **C.** `order_id = 19`, `city = "Pune"` (at DataFrame index `19`)
- [ ] **D.** `order_id = 20`, `city = "Mumbai"` (at DataFrame index `19`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `5000` is the 19th element (0-based index `18`). Since `order_id` starts at `1` (`range(1, 21)`), index `18` has `order_id = 19`. Since indices `0–9` are `"Pune"` and `10–19` are `"Mumbai"`, index `18` is `"Mumbai"`.
- **Option B (Incorrect):** `18` is the 0-based row index, whereas `order_id` is `19`.
- **Option C (Incorrect):** Index `18` falls in the second half (`"Mumbai"`), not `"Pune"`.
- **Option D (Incorrect):** Index `19` (`order_id = 20`) has `amount = 500`, which is inside normal bounds.

</details>

---

### 92. Question

What is the exact total number of rows in `df` across all four `Ship Mode` categories in `EDA (1).ipynb` Cell 16?
Let's check the `value_counts()` output:
- `Standard Class`: `5968`
- `Second Class`: `1945`
- `First Class`: `1538`
- `Same Day`: `543`

If a student checks whether `Ship Mode` has any missing values by summing these four counts, **what exact sum should they obtain? (Enter a whole number)**

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `9994`

#### Explanations:
- **Step 1:** Add the four category counts: `5968 + 1945 = 7913`.
- **Step 2:** `7913 + 1538 = 9451`.
- **Step 3:** `9451 + 543 = 9994`.
- **Step 4:** This matches `df.shape[0] = 9994`, confirming `Ship Mode` has zero `NaN` values (`value_counts()` excludes `NaN` by default).

</details>

---

### 93. Question

Examine the difference between these two Pandas expressions on `Sample Superstore`:

```python
# Expression 1:
df["Category"].value_counts()

# Expression 2:
df["Category"].value_counts(normalize=True)
```

What does `normalize=True` change in the output?

- [ ] **A.** Instead of raw integer row counts, it returns relative proportions (fractions summing to `1.0`) for each category.
- [ ] **B.** It converts `Category` strings to lowercase.
- [ ] **C.** It standardizes counts into Z-scores with mean `0` and standard deviation `1`.
- [ ] **D.** It drops the largest category so the remaining categories sum to `100`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `value_counts(normalize=True)` divides each category's count by the total non-null count, returning segment/category shares (e.g., `Consumer ≈ 0.5194` or `51.94%`).
- **Option B (Incorrect):** String casing is unaffected.
- **Option C (Incorrect):** Normalization here means proportion of total (`count / N`), not Z-score standardization.
- **Option D (Incorrect):** All categories are retained and their shares sum to `1.0`.

</details>

---

### 94. Question

An analyst runs `df['Discount'].corr(df['Profit']).round(3)` in Cell 33 and gets `np.float64(-0.219)`. Next, the analyst mistakenly runs:

```python
df['Discount'].corr(df['Profit']).round(3)
```

after forgetting to import `pandas` or after loading a copy where `Profit` was read as string `object` (e.g., `"$28.66"` with dollar signs).

What happens when `.corr()` is called on a string `object` Series?

- [ ] **A.** Pandas raises a `ValueError` (unable to convert string like `"$28.66"` to `float`), alerting the analyst during EDA to clean currency symbols and cast the column to `float`.
- [ ] **B.** Pandas strips `$` signs automatically and computes Pearson `r`.
- [ ] **C.** Pandas returns `0.0` silently.
- [ ] **D.** `.round(3)` removes the `$` sign before `.corr()` executes.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `.corr()` requires numeric values; currency strings like `"$28.66"` are stored as `object` dtype and fail numeric conversion until stripped and cast (`str.replace('$', '').astype(float)`).
- **Option B (Incorrect):** Pandas never strips currency formatting characters automatically during `.corr()`.
- **Option C (Incorrect):** An exception is raised rather than returning `0.0`.
- **Option D (Incorrect):** Method chaining evaluates left-to-right, so `.corr()` executes before `.round(3)` and crashes first.

</details>

---

### 95. Question

Look closely at the `Pre-Notes.md` correlation example:

```python
ad_spend = [10, 20, 30, 40, 50, 60, 70, 80]
sales = [15, 28, 45, 52, 68, 75, 92, 98]
df_corr = pd.DataFrame({"ad_spend": ad_spend, "sales": sales})
print(round(df_corr["ad_spend"].corr(df_corr["sales"]), 3))  # 0.996
```

Suppose you multiply every value in `ad_spend` by `100` (converting units from ₹thousands to ₹tens) and add `500` to every value in `sales`.

How does `df_corr["ad_spend"].corr(df_corr["sales"])` change?

- [ ] **A.** It stays identical (`0.996`), because Pearson correlation is invariant to positive linear scaling and constant shifts.
- [ ] **B.** It multiplies by `100` to become `99.6`.
- [ ] **C.** It becomes negative because `500` was added only to `sales`.
- [ ] **D.** It drops to `0.0` because the scales no longer match.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Pearson correlation standardizes both variables using their Z-scores (`(x - mean) / std`), so multiplying by a positive constant (`100`) or shifting by a constant (`+500`) leaves `r = 0.996` completely unchanged.
- **Option B (Incorrect):** Correlation is strictly bounded in `[-1, +1]`.
- **Option C (Incorrect):** Adding a constant only shifts the mean and leaves `(y - mean_y)` unchanged.
- **Option D (Incorrect):** Differing units/scales are precisely why Pearson correlation divides by `std_x * std_y`.

</details>

---

### 96. Question

In `EDA (1).ipynb`, Cell 26 includes:

```python
axes[0, 1].boxplot(profit_data, tick_labels=categories, patch_artist=True,
                   boxprops=dict(facecolor='lightblue'))
```

Suppose instead a student accidentally passes:

```python
axes[0, 1].boxplot(profit_data, tick_labels=['Furniture', 'Office Supplies'])
```

(providing only 2 labels for 3 arrays in `profit_data`).

What happens when Matplotlib runs this line?

- [ ] **A.** Matplotlib raises a `ValueError` because the number of `tick_labels` (`2`) does not match the number of boxes (`3`).
- [ ] **B.** Matplotlib silently drops the `Technology` box from the chart.
- [ ] **C.** Matplotlib repeats `'Furniture'` as the third label automatically.
- [ ] **D.** Matplotlib merges `Office Supplies` and `Technology` into one box.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Matplotlib's `boxplot()` checks `len(tick_labels) == len(x)` and raises `ValueError: Dimensions of tick_labels and x must be compatible` on mismatch.
- **Option B (Incorrect):** It raises an error rather than dropping data.
- **Option C (Incorrect):** Matplotlib does not cycle or repeat tick labels.
- **Option D (Incorrect):** Box arrays are never merged automatically.

</details>

---

### 97. Question

Inspect how `df['Discount'].corr(df['Profit']).round(3)` behaves when chaining `.round(3)`:
- In Cell 33: `df['Discount'].corr(df['Profit']).round(3)` returns `np.float64(-0.219)`
- In `Pre-Notes.md`: `round(df_corr["ad_spend"].corr(df_corr["sales"]), 3)` uses Python's built-in `round(...)`.

Which statements about `.corr()` and rounding in Pandas/NumPy are accurate?

- [ ] **A.** Pandas `Series.corr()` returns a `np.float64` (NumPy scalar), which supports the `.round(3)` method as well as Python's built-in `round(..., 3)`.
- [ ] **B.** Calling `.corr()` on a constant column (like `df["Zero_Var"] = 5` for every row) produces `NaN` because its standard deviation in the denominator is `0`.
- [ ] **C.** Calling `df['Discount'].corr(df['Profit'])` automatically drops rows where *either* `Discount` or `Profit` is `NaN` (pairwise deletion).
- [ ] **D.** `Series.corr()` throws an error if the two Series have `NaN` values anywhere.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** NumPy `np.float64` exposes `.round(decimals)` and also works with Python `round(val, decimals)`.
- **Option B (Correct):** Zero variance gives `std = 0`, causing `0 / 0` -> `NaN`.
- **Option C (Correct):** Pandas `.corr()` ignores pairwise `NaN` entries automatically rather than crashing.
- **Option D (Incorrect):** `.corr()` handles missing values via pairwise deletion instead of failing.

</details>

---

### 98. Question

An analyst wants to answer the homework task from `EDA (1).ipynb` Cell 26 / `video_summary.md`:
*"Create a bar chart showing total sales by region."*

Suppose the analyst writes:
```python
region_sales = df.groupby("Region")["Sales"].sum().sort_values(ascending=False)
plt.figure(figsize=(7, 4))
plt.bar(region_sales.index, region_sales.values)
plt.title("Total Sales by Region")
plt.xlabel("Region")
plt.ylabel("Total Sales ($)")
plt.show()
```

Which statements accurately trace what this code produces?

- [ ] **A.** `region_sales` is a Pandas `Series` with 4 indices (`West`, `East`, `Central`, `South` in descending sales order) and float values.
- [ ] **B.** `plt.bar(region_sales.index, region_sales.values)` plots 4 vertical bars ordered from highest total sales on the left to lowest on the right.
- [ ] **C.** Calling `.sort_values(ascending=False)` before plotting makes comparing regional rankings much faster visually than unsorted bars.
- [ ] **D.** Passing `region_sales.index` to `plt.bar()` raises an error because bar charts require numeric x-values only.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `Sample Superstore` has 4 regions (`West`, `East`, `Central`, `South`), so `.groupby("Region")["Sales"].sum()` yields a 4-element Series sorted descending.
- **Option B (Correct):** `plt.bar(x_categories, y_heights)` draws vertical bars in the exact order of the passed sequence.
- **Option C (Correct):** Sorting bars descending immediately highlights top and bottom regions.
- **Option D (Incorrect):** Matplotlib `plt.bar()` natively accepts string category sequences for the x-axis.

</details>

---

### 99. Question

Look at the `df.columns` output from Cell 9 of `EDA (1).ipynb`:

```rust
Index(['Row ID', 'Order ID', 'Order Date', 'Ship Date', 'Ship Mode',
       'Customer ID', 'Customer Name', 'Segment', 'Country', 'City', 'State',
       'Postal Code', 'Region', 'Product ID', 'Category', 'Sub-Category',
       'Product Name', 'Sales', 'Quantity', 'Discount', 'Profit'],
      dtype='object')
```

If an analyst tries to compute `df["Profit_Margin"] = df["Profit"] / df["Sales"]` and accidentally types `df["profit"] / df["sales"]` (lowercase), **what error occurs and why?**

- [ ] **A.** `KeyError: 'profit'` because Pandas DataFrame column names are case-sensitive (`'Profit'` and `'Sales'` are capitalized).
- [ ] **B.** Pandas converts `'profit'` to `'Profit'` automatically using fuzzy matching.
- [ ] **C.** Pandas creates a new column filled with `0.0`.
- [ ] **D.** `SyntaxError` because `/` cannot divide two Pandas Series.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Column lookups in Pandas are strictly case-sensitive (`'Profit'` != `'profit'`). Notably, `video_summary.md` wrote `df['profit'] < 0` in prose, whereas the actual notebook (`df.columns`) uses `'Profit'` and `'Sales'` in Title Case.
- **Option B (Incorrect):** Pandas never fuzzy-matches column names.
- **Option C (Incorrect):** Accessing a missing column key raises `KeyError`.
- **Option D (Incorrect):** `/` performs element-wise vectorized division on numeric Series once spelled correctly.

</details>

---

### 100. Question

In Cell 26 of `EDA (1).ipynb`, the analyst calls:

```python
axes[0, 0].axvline(df['Sales'].mean(), color='red', linestyle='dashed', linewidth=2, label='Mean')
axes[0, 0].axvline(df['Sales'].median(), color='green', linestyle='dashed', linewidth=2, label='Median')
```

Which statements about `linestyle='dashed'` and `linewidth=2` are true?

- [ ] **A.** `linestyle='dashed'` can equivalently be written as `linestyle='--'`, while `linewidth=2` can be abbreviated `lw=2`.
- [ ] **B.** Because `Sales` has mean `229.86` and median `54.49`, the red dashed line sits to the right of the green dashed line on the histogram.
- [ ] **C.** Both lines extend vertically across the full height of `axes[0, 0]` from bottom to top.
- [ ] **D.** `linewidth=2` controls the width of the histogram bins rather than the thickness of the vertical lines.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Both `'dashed'` / `'--'` and `linewidth` / `lw` are valid Matplotlib aliases (as used in Cells 26 and 31).
- **Option B (Correct):** `229.86 > 54.49`, so the red Mean line sits substantially right of the green Median line.
- **Option C (Correct):** `axvline(x)` spans the full vertical y-range of the axes by default (`ymin=0, ymax=1` in axes coordinates).
- **Option D (Incorrect):** `linewidth=2` controls the stroke thickness of the vertical reference lines, not histogram bin width.

</details>

---
### 101. Question

Using the `Pre-Notes.md` dataset of 20 orders:

```python
amount = [450, 520, 480, 510, 495, 505, 470, 530, 500, 490,
          515, 460, 525, 485, 505, 495, 510, 480, 5000, 500]
```

Given `mean = 721.25` and `median = 500.0`, suppose the single `5000` outlier is removed, leaving `19` orders. **What is the new mean of the remaining 19 orders? (Round to 2 decimal places)**

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `496.05`

#### Explanations:
- **Step 1:** Original sum of all 20 orders = `20 × 721.25 = 14,425`.
- **Step 2:** Remove the `5000` order: `14,425 - 5000 = 9,425`.
- **Step 3:** Divide by the remaining `19` orders: `9,425 / 19 = 496.0526...`, which rounds to `496.05` — now very close to the median (`500.0`).

</details>

---

### 102. Question

From Cell 22 of `EDA (1).ipynb`, the `Profit` column in `Sample Superstore` has:
- `25%` (`Q1`) = `1.73`
- `50%` (`Median`) = `8.67`
- `75%` (`Q3`) = `29.36`

Using the standard `1.5 × IQR` rule, what are the lower and upper outlier bounds for `Profit`? (Round to 2 decimal places)

- [ ] **A.** Lower = `-39.72`, Upper = `70.81`
- [ ] **B.** Lower = `-27.63`, Upper = `56.99`
- [ ] **C.** Lower = `-32.78`, Upper = `50.12`
- [ ] **D.** Lower = `1.73`, Upper = `29.36`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `IQR = Q3 - Q1 = 29.36 - 1.73 = 27.63`. Then `1.5 × IQR = 41.445`. Lower bound = `1.73 - 41.445 = -39.715` (`-39.72`); Upper bound = `29.36 + 41.445 = 70.805` (`70.81`).
- **Option B (Incorrect):** Uses `1.0 × IQR` (`27.63`) instead of `1.5 × IQR`.
- **Option C (Incorrect):** Incorrectly anchors around the median (`8.67 ± 41.445`).
- **Option D (Incorrect):** Those are `Q1` and `Q3` themselves, not the `1.5 × IQR` fences.

</details>

---

### 103. Question

An e-commerce website records the following sequential funnel counts for a week:

| Stage | Users |
|---|---|
| Visited site | 12,000 |
| Viewed product | 7,200 |
| Added to cart | 2,160 |
| Started checkout | 1,296 |
| Completed purchase | 648 |

What is the overall top-of-funnel conversion rate (Visited site → Completed purchase) as a percentage? (Round to 1 decimal place)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `5.4`

#### Explanations:
- **Step 1:** Top-of-funnel conversion = `(Users at final stage / Users at initial stage) × 100`.
- **Step 2:** `(648 / 12,000) × 100 = 0.054 × 100 = 5.4%`.
- **Check via step conversions:** `60% × 30% × 60% × 50% = 0.6 × 0.3 × 0.6 × 0.5 = 0.054 = 5.4%`.

</details>

---

### 104. Question

From Cell 16 of `EDA (1).ipynb`, `Sample Superstore` (`9,994` total rows) has these `Ship Mode` counts:
- `Standard Class`: `5,968`
- `Second Class`: `1,945`
- `First Class`: `1,538`
- `Same Day`: `543`

Which statements accurately reflect the percentage shares of `Ship Mode`?

- [ ] **A.** `Standard Class` accounts for `59.72%` of all line-item rows.
- [ ] **B.** `Same Day` accounts for `5.43%` of all line-item rows.
- [ ] **C.** `First Class` and `Second Class` combined account for `34.85%` of all rows.
- [ ] **D.** `Standard Class` accounts for less than `50%` of all rows.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `5,968 / 9,994 × 100 = 59.7158% ≈ 59.72%`.
- **Option B (Correct):** `543 / 9,994 × 100 = 5.4333% ≈ 5.43%`.
- **Option C (Correct):** `(1,945 + 1,538) / 9,994 × 100 = 3,483 / 9,994 × 100 = 34.8509% ≈ 34.85%`.
- **Option D (Incorrect):** `59.72%` is well above `50%`.

</details>

---

### 105. Question

In Cell 20 of `EDA (1).ipynb`, `df['Segment'].value_counts()` gives:
- `Consumer`: `5,191`
- `Corporate`: `3,020`
- `Home Office`: `1,783`

What percentage of all `9,994` rows belong to the `Consumer` segment? (Round to 2 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `51.94`

#### Explanations:
- **Step 1:** Verify total rows: `5,191 + 3,020 + 1,783 = 9,994`.
- **Step 2:** Compute `Consumer` share: `(5,191 / 9,994) × 100 = 51.94116...%`.
- **Step 3:** Rounded to 2 decimal places, this equals `51.94`.

</details>

---

### 106. Question

Using the `df.describe()` table from Cell 22 of `EDA (1).ipynb`:
- `count = 9994`
- `Sales mean = 229.86`
- `Profit mean = 28.66`

Approximately what is the overall net profit margin (`Total Profit / Total Sales × 100`) across the entire `Sample Superstore` dataset?

- [ ] **A.** `12.47%`
- [ ] **B.** `8.02%`
- [ ] **C.** `28.66%`
- [ ] **D.** `22.99%`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Since `count = 9,994` is identical for both columns, `(Total Profit / Total Sales) × 100 = (mean Profit / mean Sales) × 100 = (28.66 / 229.86) × 100 = 12.4685% ≈ 12.47%`.
- **Option B (Incorrect):** `229.86 / 28.66 ≈ 8.02` is the Sales-to-Profit ratio, not the profit margin percentage.
- **Option C (Incorrect):** `$28.66` is the dollar mean profit per line item, not the percentage margin.
- **Option D (Incorrect):** `22.99` is `mean Sales / 10`.

</details>

---

### 107. Question

In `Sample Superstore`, `Sales` has `mean = 229.86` and sample `std = 623.25`. Suppose an order line item has `Sales = 1476.36`.

What is the exact Z-score of this transaction (`(x - mean) / std`)? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `2`

#### Explanations:
- **Step 1:** Subtract the mean: `1476.36 - 229.86 = 1246.50`.
- **Step 2:** Divide by the standard deviation: `1246.50 / 623.25 = 2.0`.
- **Step 3:** The transaction lies exactly `2` standard deviations above the mean.

</details>

---

### 108. Question

Given two small paired lists:
- `x = [2, 4, 6, 8]`
- `y = [3, 7, 11, 15]`

What is the exact Pearson correlation coefficient `r` between `x` and `y`?

- [ ] **A.** `1.0`
- [ ] **B.** `0.95`
- [ ] **C.** `0.5`
- [ ] **D.** `-1.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Notice every `y` obeys the exact positive linear equation `y = 2x - 1` (`2×2-1=3`, `2×4-1=7`, `2×6-1=11`, `2×8-1=15`). Since all points lie strictly on a line with positive slope, `r = +1.0`.
- **Option B (Incorrect):** There is zero scatter off the line, so `r` cannot be `0.95`.
- **Option C (Incorrect):** Slope `2` does not mean `r = 0.5`; correlation is `1.0`.
- **Option D (Incorrect):** The slope is positive (`+2`), not negative.

</details>

---

### 109. Question

Two acquisition cohorts report the following active user counts:

| Cohort | Month 0 | Month 1 | Month 2 |
|---|---|---|---|
| Jan | 800 | 520 | 360 |
| Feb | 1,000 | 700 | 550 |

Which statements about retention and churn across these cohorts are correct?

- [ ] **A.** Jan Month-1 retention is `65.0%` (`35.0%` churned from Month 0).
- [ ] **B.** Jan Month-2 retention is `45.0%`, while Feb Month-2 retention is `55.0%`.
- [ ] **C.** Combined Month-2 retention across both cohorts weighted by starting size is `50.56%` (`910 / 1,800`).
- [ ] **D.** Jan retained more absolute users at Month 2 (`360`) than Feb (`550`).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `520 / 800 = 65.0%` active, meaning `280 / 800 = 35.0%` churned by Month 1.
- **Option B (Correct):** `360 / 800 = 45.0%` (Jan M2) and `550 / 1000 = 55.0%` (Feb M2).
- **Option C (Correct):** Total active at M2 = `360 + 550 = 910`; total M0 = `800 + 1000 = 1800`; `910 / 1800 × 100 = 50.555...% ≈ 50.56%`.
- **Option D (Incorrect):** `360 < 550`, so Feb retained more users in both percentage and absolute terms.

</details>

---

### 110. Question

In `Sample Superstore`:
- Total line-item rows = `9,994`
- Unique `Order ID`s = `5,009`
- Unique `Customer ID`s = `793`

On average, how many orders did each unique customer place? (Round to 2 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `6.32`

#### Explanations:
- **Step 1:** Divide unique orders by unique customers: `5,009 / 793`.
- **Step 2:** `5,009 / 793 = 6.316519...`.
- **Step 3:** Rounded to 2 decimal places, each customer placed an average of `6.32` orders (each averaging `9,994 / 5,009 ≈ 2.00` line items).

</details>

---

### 111. Question

Using the `df.describe()` figures from Cell 22 (`Sales`: `mean = 229.86`, `std = 623.25`; `Quantity`: `mean = 3.79`, `std = 2.23`; `Profit`: `mean = 28.66`, `std = 234.26`):

Which column exhibits the highest relative dispersion as measured by the Coefficient of Variation (`CV = std / mean × 100%`), and why?

- [ ] **A.** `Profit` (`CV ≈ 817.38%`), because severe positive and negative profit outliers inflate `std` to more than 8× its mean.
- [ ] **B.** `Sales` (`CV ≈ 271.14%`), because `Sales` has the largest dollar standard deviation (`623.25`).
- [ ] **C.** `Quantity` (`CV ≈ 58.84%`), because `Quantity` is an integer column.
- [ ] **D.** All three columns have identical CV of `100%`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `CV(Profit) = 234.26 / 28.66 × 100 = 817.38%`, dwarfing `CV(Sales) = 623.25 / 229.86 × 100 = 271.14%` and `CV(Quantity) = 2.23 / 3.79 × 100 = 58.84%`.
- **Option B (Incorrect):** `Sales` has the largest *raw* standard deviation (`623.25`), not the largest *relative* `std / mean` ratio.
- **Option C (Incorrect):** `Quantity` has the *lowest* CV (`58.84%`) because unit counts are tightly bounded (`1` to `14`).
- **Option D (Incorrect):** The three CVs differ by more than an order of magnitude.

</details>

---

### 112. Question

A newly received dataset has `8,000` rows and `5` columns. Running `df.isnull().sum()` returns:

```rust
order_id       0
amount       600
discount    2400
city           0
profit       160
```

Which statements accurately reflect the missing-value percentages per column?

- [ ] **A.** `amount` is missing `7.5%` of its values (`600 / 8000`).
- [ ] **B.** `discount` is missing `30.0%` of its values (`2400 / 8000`).
- [ ] **C.** `profit` is missing `2.0%` of its values (`160 / 8000`).
- [ ] **D.** Across the entire `8,000 × 5 = 40,000` cells, `15.8%` of cells are missing.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `600 / 8,000 × 100 = 7.5%`.
- **Option B (Correct):** `2,400 / 8,000 × 100 = 30.0%`.
- **Option C (Correct):** `160 / 8,000 × 100 = 2.0%`.
- **Option D (Incorrect):** Total missing cells = `600 + 2400 + 160 = 3,160`. Out of `40,000` total cells, `3,160 / 40,000 × 100 = 7.9%`, not `15.8%`.

</details>

---

### 113. Question

Consider the sorted list of 8 order processing times (in hours):

```python
times = [12, 18, 22, 25, 31, 40, 44, 150]
```

What is the exact difference (`Mean - Median`) for this dataset? (Round to 2 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `14.75`

#### Explanations:
- **Step 1:** Sum of values = `12 + 18 + 22 + 25 + 31 + 40 + 44 + 150 = 342`.
- **Step 2:** Mean = `342 / 8 = 42.75`.
- **Step 3:** Median (average of 4th and 5th sorted elements `25` and `31`) = `(25 + 31) / 2 = 28.0`.
- **Step 4:** Difference = `42.75 - 28.0 = 14.75`, confirming right-skew caused by `150`.

</details>

---

### 114. Question

Compute the sample variance (`ddof=1`, matching Pandas `df.var()`) of the 5 unit quantities `q = pd.Series([10, 14, 18, 22, 26])`: (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `40`

#### Explanations:
- **Step 1:** Mean = `(10 + 14 + 18 + 22 + 26) / 5 = 90 / 5 = 18`.
- **Step 2:** Deviations from `18`: `[-8, -4, 0, +4, +8]`.
- **Step 3:** Squared deviations: `[64, 16, 0, 16, 64]`, summing to `160`.
- **Step 4:** Sample variance (`ddof=1`, dividing by `n - 1 = 4`) = `160 / 4 = 40`.

</details>

---

### 115. Question

In Cell 23 of `EDA (1).ipynb`, the maximum-loss row shows:
- `Sales = 4499.985`
- `Quantity = 5`
- `Discount = 0.7` (`70%` discount off list price)
- `Profit = -6599.978`

Before the 70% discount was applied (`List Price = Sales / (1 - Discount)`), what was the approximate original total list price and implied total cost (`Sales - Profit`) for those 5 machines?

- [ ] **A.** Original list price = `$14,999.95` (`$2,999.99` per unit); Implied cost = `$11,099.96`
- [ ] **B.** Original list price = `$6,428.55`; Implied cost = `$2,100.00`
- [ ] **C.** Original list price = `$4,499.99`; Implied cost = `$6,599.98`
- [ ] **D.** Original list price = `$31,499.90`; Implied cost = `-$2,099.99`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** If `Sales = List_Price × (1 - 0.70) = 0.30 × List_Price`, then `List_Price = 4499.985 / 0.30 = $14,999.95` (`$2,999.99` each × `5`). Since `Profit = Sales - Cost`, `Cost = Sales - Profit = 4499.985 - (-6599.978) = $11,099.96` (`$2,219.99` cost per unit), explaining why selling at 30% of list price (`$900` per unit) caused a huge loss!
- **Option B (Incorrect):** Divides by `0.70` instead of `1 - 0.70 = 0.30`.
- **Option C (Incorrect):** Confuses discounted `Sales` with `List Price` and `|Profit|` with `Cost`.
- **Option D (Incorrect):** Cost cannot be negative and list price is not `7 × Sales`.

</details>

---

### 116. Question

Look at Cell 24 of `EDA (1).ipynb`:

```python
arr = np.arange(0, 6000, 1000)
```

What is the exact sum of all elements inside `arr`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `15000`

#### Explanations:
- **Step 1:** `np.arange(0, 6000, 1000)` produces `array([0, 1000, 2000, 3000, 4000, 5000])`.
- **Step 2:** Sum = `0 + 1000 + 2000 + 3000 + 4000 + 5000 = 15000`.

</details>

---

### 117. Question

Suppose a Matplotlib figure is created with:

```python
fig, axes = plt.subplots(2, 2, figsize=(12, 9))
```

At Matplotlib's standard default resolution (`100` DPI), **what is the total pixel area (`width_px × height_px`) of the rendered canvas, and how many `Axes` objects are stored inside `axes`?**

- [ ] **A.** `1,080,000` pixels (`1200 × 900`) and `4` `Axes` objects
- [ ] **B.** `108` pixels (`12 × 9`) and `2` `Axes` objects
- [ ] **C.** `1,440,000` pixels (`1200 × 1200`) and `4` `Axes` objects
- [ ] **D.** `900,000` pixels (`1000 × 900`) and `1` `Axes` object

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `12 in × 100 dpi = 1200 px`, `9 in × 100 dpi = 900 px` (matching `<Figure size 1200x900 with 4 Axes>` in Cell 26), giving `1200 × 900 = 1,080,000` pixels and `2 × 2 = 4` Axes.
- **Option B (Incorrect):** Multiplies inches directly without DPI and undercounts axes.
- **Option C (Incorrect):** Height is `900`, not `1200`.
- **Option D (Incorrect):** Width is `1200`, not `1000`, and `(2, 2)` creates 4 axes.

</details>

---

### 118. Question

An analyst calculates quartiles for `amount` in `Pre-Notes.md` (`n = 20`):

```python
amount = [450, 520, 480, 510, 495, 505, 470, 530, 500, 490,
          515, 460, 525, 485, 505, 495, 510, 480, 5000, 500]
```

Using Pandas `.quantile(0.25)` (`483.75`) and `.quantile(0.75)` (`511.25`):

Which statements about the IQR outlier fences for `amount` are true?

- [ ] **A.** `IQR = 27.5`.
- [ ] **B.** `lower_bound = 442.5` and `upper_bound = 552.5`.
- [ ] **C.** Only `1` row (`amount = 5000`) falls outside `[442.5, 552.5]`.
- [ ] **D.** `amount = 450` and `amount = 530` are also flagged as outliers.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `511.25 - 483.75 = 27.5`.
- **Option B (Correct):** `1.5 × 27.5 = 41.25`. Thus `483.75 - 41.25 = 442.5` and `511.25 + 41.25 = 552.5`.
- **Option C (Correct):** The minimum non-outlier value is `450 > 442.5` and the second-highest value is `530 < 552.5`, so only `5000` is flagged.
- **Option D (Incorrect):** Both `450` and `530` lie cleanly inside `[442.5, 552.5]`.

</details>

---

### 119. Question

An online subscription service has `2,000` users starting in Month 0. Retention rates relative to Month 0 are:
- Month 1: `70%`
- Month 2: `55%`
- Month 3: `44%`

How many users dropped off specifically between Month 2 and Month 3? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `220`

#### Explanations:
- **Step 1:** Active users at Month 2 = `0.55 × 2,000 = 1,100`.
- **Step 2:** Active users at Month 3 = `0.44 × 2,000 = 880`.
- **Step 3:** Users lost between Month 2 and Month 3 = `1,100 - 880 = 220` (equivalent to `11%` of the initial `2,000` cohort, or a `20%` sequential churn from Month 2's `1,100`).

</details>

---

### 120. Question

From Cell 34 of `EDA (1).ipynb`, the pairwise correlation matrix of `['Sales', 'Quantity', 'Discount', 'Profit']` has `4 × 4 = 16` entries:

```rust
             Sales  Quantity  Discount    Profit
Sales     1.000000  0.200795 -0.028190  0.479064
Quantity  0.200795  1.000000  0.008623  0.066253
Discount -0.028190  0.008623  1.000000 -0.219487
Profit    0.479064  0.066253 -0.219487  1.000000
```

How many unique pairs of *distinct* columns exist in this matrix, and how many of those distinct pairs have a negative correlation?

- [ ] **A.** `6` distinct pairs total; `2` pairs have negative correlation (`Sales–Discount` and `Discount–Profit`)
- [ ] **B.** `12` distinct pairs total; `4` pairs have negative correlation
- [ ] **C.** `16` distinct pairs total; `2` pairs have negative correlation
- [ ] **D.** `6` distinct pairs total; `1` pair has negative correlation

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** With `4` columns, the number of unordered distinct pairs is `4 × 3 / 2 = 6`. Of those 6 (`Sales–Quantity = +0.201`, `Sales–Discount = -0.028`, `Sales–Profit = +0.479`, `Quantity–Discount = +0.009`, `Quantity–Profit = +0.066`, `Discount–Profit = -0.219`), exactly `2` are negative (`Sales–Discount` and `Discount–Profit`).
- **Option B (Incorrect):** `12` counts ordered pairs `(X, Y)` and `(Y, X)` separately.
- **Option C (Incorrect):** `16` includes the 4 diagonal self-correlations and double-counts off-diagonals.
- **Option D (Incorrect):** Both `Sales–Discount` (`-0.028190`) and `Discount–Profit` (`-0.219487`) are negative.

</details>

---

### 121. Question

A cohort DataFrame tracks `4` starting cohorts (`Jan`, `Feb`, `Mar`, `Apr`) across `6` time periods (`month_number` `0` through `5`) with one row per `(cohort_month, month_number)` pair.

After running `.pivot(index="cohort_month", columns="month_number", values="retention_pct")`, what are the exact dimensions `(rows, columns)` of the pivoted table?

- [ ] **A.** `(4, 6)`
- [ ] **B.** `(6, 4)`
- [ ] **C.** `(24, 3)`
- [ ] **D.** `(4, 5)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `4` unique `cohort_month` values become `4` rows, and `6` unique `month_number` values (`0, 1, 2, 3, 4, 5`) become `6` columns, yielding shape `(4, 6)`.
- **Option B (Incorrect):** Rows and columns are transposed.
- **Option C (Incorrect):** `(24, 3)` is the shape of the long unpivoted DataFrame before `.pivot()`.
- **Option D (Incorrect):** `0` through `5` inclusive is `6` columns, not `5`.

</details>

---

### 122. Question

A business tracks two customer segments over one quarter:
- **Corporate**: `400` customers, average order value = `$600`, average orders per customer = `2.5`
- **Consumer**: `1,000` customers, average order value = `$220`, average orders per customer = `3.0`

Which statements accurately compare revenue and segment shares across these two segments?

- [ ] **A.** Total Corporate revenue = `$600,000`; Total Consumer revenue = `$660,000`.
- [ ] **B.** Combined revenue across both segments = `$1,260,000`.
- [ ] **C.** Consumer contributes `52.38%` of total revenue (`660,000 / 1,260,000`), while Corporate contributes `47.62%`.
- [ ] **D.** Corporate has higher total revenue than Consumer because `$600 > $220`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Corporate = `400 × 2.5 × $600 = 1,000 × $600 = $600,000`; Consumer = `1,000 × 3.0 × $220 = 3,000 × $220 = $660,000`.
- **Option B (Correct):** `$600,000 + $660,000 = $1,260,000`.
- **Option C (Correct):** `660,000 / 1,260,000 × 100 = 52.38%`, leaving `47.62%` for Corporate.
- **Option D (Incorrect):** Higher AOV (`$600` vs `$220`) is outweighed by Consumer's larger customer base and higher order frequency (`3,000` orders vs `1,000` orders).

</details>

---

### 123. Question

Suppose an analyst computes the `Sample Superstore` Customer Lifetime Value (LTV) under a simple historical formula:
`Historical LTV = (Average Order Value) × (Average Orders per Customer) × (Gross Profit Margin)`.

Using realistic figures from our analysis (`AOV = $458.61`, `Avg Orders per Customer = 6.32`, `Profit Margin = 12.47%`):

What is the estimated Historical Profit LTV per customer (in dollars)? (Round to 2 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `361.43`

#### Explanations:
- **Step 1:** Total revenue per customer = `458.61 × 6.32 = 2898.4152`.
- **Step 2:** Multiply by profit margin `0.1247`: `2898.4152 × 0.1247 = 361.43237...`.
- **Step 3:** Rounded to 2 decimal places, Historical Profit LTV ≈ `$361.43` (note how close this is to `Total Profit / 793 customers ≈ (9994 × 28.66) / 793 ≈ $361.19`, differing slightly due to intermediate rounding).

</details>

---

### 124. Question

In `Sample Superstore` (`9,994` rows, `21` columns), look at the memory usage and dtype breakdown in Cell 7 (`df.info()`):
- `float64`: `3` columns (`8` bytes per value)
- `int64`: `3` columns (`8` bytes per value)
- `object`: `15` columns (`8` bytes per pointer in the DataFrame block, excluding Python string object overhead)

Which statements accurately compute the DataFrame's numeric column array footprint (`6` numeric columns × `9,994` rows × `8` bytes)?

- [ ] **A.** Each single `int64` or `float64` column occupies `9,994 × 8 = 79,952` bytes (~`78.08` KiB).
- [ ] **B.** All `6` numeric columns combined occupy `6 × 79,952 = 479,712` bytes (~`468.47` KiB).
- [ ] **C.** All `21` columns × `9,994` rows × `8` bytes = `1,678,992` bytes (~`1.60` MB), matching `df.info()`'s reported `memory usage: 1.6+ MB`.
- [ ] **D.** `object` columns take `0` bytes in `df.info()` because strings are not numbers.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `64 bits = 8 bytes`, so `9,994 × 8 = 79,952` bytes (`79,952 / 1024 = 78.08 KiB`).
- **Option B (Correct):** `6 × 79,952 = 479,712` bytes (`~468.47 KiB`).
- **Option C (Correct):** `21 × 9,994 × 8 = 1,678,992` bytes (`1,678,992 / 1,048,576 = 1.601 MB`), which is why `df.info()` prints `1.6+ MB` (the `+` notes uncounted string payloads referenced by `object` pointers).
- **Option D (Incorrect):** `object` columns store 8-byte pointers in the DataFrame plus string heap memory (counted when `memory_usage='deep'` is passed).

</details>

---

### 125. Question

Suppose a funnel has `4` stages (`Stage 1` → `Stage 2` → `Stage 3` → `Stage 4`) where:
- Stage 1 starts with `20,000` users
- Step conversion from Stage 1 → Stage 2 is `40%`
- Step conversion from Stage 2 → Stage 3 is `50%`
- Step conversion from Stage 3 → Stage 4 is `25%`

How many users reach Stage 4 (Completed Purchase)? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `1000`

#### Explanations:
- **Step 1:** Stage 2 users = `20,000 × 0.40 = 8,000`.
- **Step 2:** Stage 3 users = `8,000 × 0.50 = 4,000`.
- **Step 3:** Stage 4 users = `4,000 × 0.25 = 1,000` (overall conversion = `0.40 × 0.50 × 0.25 = 5.0%`, and `5.0%` of `20,000 = 1,000`).

</details>
