# EDA & Business Thinking

## 1. What You'll Learn in This Section

In this lesson, you'll learn to:

- Recall the core Matplotlib chart functions and formatting parameters used to build plots.
- Apply a repeatable Exploratory Data Analysis (EDA) workflow to a new, unfamiliar dataset.
- Read distributions, box plots, and scatter plots to spot skew, outliers, and relationships.
- Turn observations from a dataset into concrete business questions that the data can answer.

## 2. Detailed Explanation

### Matplotlib refresher: sizing, transparency, and line styles

Before diving into a real dataset, it helps to refresh a few Matplotlib formatting basics.

**`figsize`** sets the size of a chart, and its units are **inches**, not pixels or centimeters. `figsize=(4, 3)` produces a plot 4 inches wide and 3 inches tall:

```python
plt.figure(figsize=(4, 3))
```

**`alpha`** controls how transparent a plotted element is, on a scale from 0 to 1:

- `alpha=0` — fully transparent (invisible)
- `alpha=1` — fully opaque (solid)

Two other parameters look similar but control different things. **Line width** controls how thick a line is, while **line style** (sometimes called line spacing) controls its dash pattern — for example, solid versus dashed. They are separate settings, and it's easy to mix them up if you're skimming documentation quickly.

**Watch out for:** don't confuse line width (thickness) with line style (dash pattern) — they sound related but adjust completely different visual properties.

### Chart-type functions and labeling

Each chart type in Matplotlib is called as a **function** (not a method) through the `plt` interface:

| Chart type           | Function        | Notes                                                                |
| -------------------- | --------------- | -------------------------------------------------------------------- |
| Scatter plot         | `plt.scatter()` | Plots individual points on two axes.                                 |
| Vertical bar chart   | `plt.bar()`     |                                                                      |
| Horizontal bar chart | `plt.barh()`    |                                                                      |
| Histogram            | `plt.hist()`    | Shows the distribution of a single numeric column.                   |
| Pie chart            | `plt.pie()`     |                                                                      |
| Box plot             | `plt.boxplot()` | Used for outlier/anomaly detection and to visualize quartile ranges. |

Three more functions label a chart once it's built: `plt.title()` sets the chart title, `plt.xlabel()` sets the horizontal-axis label, and `plt.ylabel()` sets the vertical-axis label.

Histograms rely on **bins** — the intervals continuous data gets grouped into before counting frequency. If a column has 10 data points, those points get grouped into a number of bins along the value range, and the histogram shows how many points fall into each bin. Official Matplotlib documentation and cheat-sheet handouts are useful references for looking up chart types and customization options whenever you forget a function name.

### What is Exploratory Data Analysis (EDA)?

**Exploratory Data Analysis (EDA)** is the process of taking a dataset and figuring out what insights it holds, using summary statistics and plots to understand what the data is telling you before drawing conclusions or making decisions from it.

The core skill behind EDA is curiosity: looking at a dataset and asking natural, driving questions about what each column means, what patterns exist, and what real-world story the numbers tell. The code written during EDA exists to answer a question the analyst has already formed — **the question comes before the code**, not the other way around. Every column in a dataset can be treated as having a story to tell.

### Getting the data ready: imports and the encoding error

The dataset for this walkthrough is the **Sample Superstore** dataset, downloaded from Kaggle. It contains retail order records with columns covering order details, customer and geography information, product information, and sales/financial figures.

The standard convention is to place all imports in the first cell of a notebook:

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
```

Pandas depends on NumPy, so NumPy is imported first. Matplotlib and Seaborn are imported for plotting.

The first attempt to load the file used the default reader and failed:

```python
df = pd.read_csv("SampleSuperstore.csv")
# UnicodeDecodeError: 'utf-8' codec can't decode byte 0xa0 in position 2944:
# invalid start byte
```

This error means Pandas tried to read the file assuming UTF-8 encoding, but hit a byte at position 2944 that isn't valid in UTF-8. This happens when a file was actually saved using a different character encoding than the one assumed at read time. The fix is to specify the correct encoding explicitly:

```python
df = pd.read_csv("SampleSuperstore.csv", encoding="latin1")
```

Specifying `encoding="latin1"` (Latin-1) resolved the error, and the file loaded successfully into a DataFrame.

**Watch out for:** a `UnicodeDecodeError` on `read_csv` almost always means the file's actual encoding doesn't match the default assumption — try `encoding="latin1"` rather than assuming the file is corrupted.

### First look at a new dataset

Once a dataset loads, a standard set of checks reveals its size, structure, and data quality:

```python
df.shape        # (9994, 21) — 9,994 rows, 21 columns
df.dtypes       # per-column data type: object, int, float, etc.
df.info()       # non-null counts alongside dtypes
df.isnull().sum()   # missing-value count per column — every column returned 0
```

The Sample Superstore dataset has 9,994 rows and 21 columns. Every column returned a non-null count equal to the total row count, meaning there are no missing values anywhere. These checks are always the first move in an Exploratory Data Analysis pass over any new dataset. Listing `df.columns` shows the full set: Row ID, Order ID, Order Date, Ship Date, Ship Mode, Customer ID, Customer Name, Segment, Country, City, State, Postal Code, Region, Product ID, Category, Sub-Category, Product Name, Sales, Quantity, Discount, and Profit.

### Understanding the grain of the data: customers, products, and orders

`nunique()` counts the number of unique values in a column, which helps reveal how the rows relate to real-world entities like customers and orders:

```python
df["Customer ID"].nunique()   # 793 — unique customers
df["Product ID"].nunique()    # roughly 1,862 — unique products
df["Order ID"].nunique()      # roughly 5,000 — unique orders
```

There are 793 unique customers across roughly 9,994 rows in the Sample Superstore dataset, meaning customers place repeat orders. There are roughly 1,862 unique products. Using `df.head()` to inspect the first rows showed that some rows share the same Order ID but differ in Product ID, Product Name, Sales, and Quantity — meaning a single order can contain multiple line items (multiple products). With roughly 5,000 unique Order IDs against roughly 9,994 total rows, each order contains on average about two products.

### Ship Mode: uncovering hidden shipping tiers

```python
df["Ship Mode"].nunique()
df["Ship Mode"].value_counts()
```

`Ship Mode` has four categories: **Same Day**, **First Class**, **Second Class**, and **Standard Class**. By count, Standard Class is the most common and Same Day is the least common — the distribution across the four modes is uneven, or "disproportionate."

To understand what actually distinguishes these categories, the gap between Order Date and Ship Date was inspected for rows filtered to each mode:

- **Same Day** — 0 days between order date and ship date.
- **First Class** — roughly 3 days.
- **Second Class** — roughly 5 days.
- **Standard Class** — roughly 1 week (about 7 days).

This confirmed that the Ship Mode categories correspond to shipping speed tiers, discovered by filtering the data and comparing dates rather than by assuming what the labels meant.

### Segment and Country: reading categorical columns

```python
df["Segment"].value_counts()
```

`Segment` has three categories: **Consumer**, **Corporate**, and **Home Office**. Consumer has the highest count, followed by Corporate, with Home Office the smallest segment.

```python
df["Country"].value_counts()
```

Every row has the same value for `Country` — all orders are from the United States, so this column carries no discriminating information for this dataset. Other categorical/location columns present but not deeply explored include City, State, Postal Code, Region, Category, and Sub-Category.

### Numeric columns and descriptive statistics

The continuous numeric columns in this dataset are **Sales**, **Quantity**, **Discount**, and **Profit**. Calling `df.describe()` produces summary statistics for all of them at once:

- **Sales** — mean around **$229**.
- **Quantity** — mean around **3.7** (roughly 4 units per line item).
- **Discount** — mean around **16%**.
- **Profit** — mean around **$28**.
- **Profit (maximum)** — the single highest profit value was about **$8,399.98**.
- **Profit (minimum)** — the single highest loss was about **-$6,599.99**.

Filtering the DataFrame lets you inspect the specific transactions behind these extremes:

```python
df[df["Profit"] >= 8399.98]
df[df["Profit"] <= -6599.99]
```

The highest-profit row was a **Technology** category product, shipped **Standard Class**, in the **Corporate** segment, in the United States. The largest-loss row was in the **Consumer** segment, in the United States, for a 3D-printer product (a double-head-print model). Filtering for extremes like these is a routine move once you know your way around the Sample Superstore dataset's columns.

### Skewness: reading the shape of a distribution

Before plotting, it's worth recapping how the mean and median relate to each other in a skewed distribution:

- **Right-skewed distribution** — the bulk of values sit toward the lower end with a long tail stretching to the right; the mean gets pulled higher than the median because of the tail.
- **Left-skewed distribution** — the tail stretches to the left; the median sits higher than the mean.

The Sales column turned out to be right-skewed: most sales values are low, but a small number of very high-value sales pull the mean above the median, producing a long right tail.

### Visualizing distributions: subplots and histograms

A 2×2 grid of subplots holds multiple charts at once:

```python
fig, axis = plt.subplots(2, 2, figsize=(12, 9))
```

The Sales distribution was plotted in the top-left cell of the grid:

```python
axis[0, 0].hist(df["Sales"], bins=150)
axis[0, 0].set_title("Sales Distribution")
axis[0, 0].set_xlabel("Sales")
axis[0, 0].set_ylabel("Frequency")
axis[0, 0].axvline(df["Sales"].mean(), color="red", label="Mean")
axis[0, 0].axvline(df["Sales"].median(), color="green", label="Median")
```

`axvline` draws a vertical reference line at a given value — here used to mark the mean (in red) and the median (in green) directly on the histogram. The result confirmed Sales is right-skewed: the mean line sits to the right of the median line, and the bulk of the bars cluster at the low end of the range with a long tail toward higher sales values.

### Comparing categories: box plots

The profit-by-category chart went in the top-right cell of the same grid:

```python
categories = df["Category"].unique()   # Furniture, Office Supplies, Technology
profit_data = [df[df["Category"] == cat]["Profit"].values for cat in categories]

axis[0, 1].boxplot(profit_data, labels=categories)
```

`categories` holds the three unique category values, and `profit_data` is built with a list comprehension that, for each category, pulls out the array of Profit values belonging to it. Feeding this list of arrays into `boxplot()` with `labels=categories` produces one box per category on the same axes. Box plots are specifically useful for spotting outliers and seeing the spread of values by quartile range — Furniture profit values clustered close to break-even, with a mix of small positive and small negative values and comparatively few extreme outliers relative to the other categories.

Because profit values span a wide range (up to the tens of thousands) while most values cluster much lower, custom tick spacing made the lower range more readable:

```python
ticks = np.arange(0, 5000, 1000)
axis[0, 1].set_xticks(ticks)
```

Two further charts were left as exercises: a **total sales by region** bar chart (to answer "which region generates the most sales") and a **profit by sub-category** chart, where picking a bar chart is itself part of choosing the right plot type for the data.

### Correlation: measuring relationships between numbers

**Correlation** measures the strength and direction of the linear relationship between two numeric variables. The Pearson correlation coefficient ranges from **-1 to +1**:

- **0** — no linear relationship.
- Closer to **+1** — a strong positive linear relationship (as one variable increases, so does the other).
- Closer to **-1** — a strong negative linear relationship (as one variable increases, the other decreases).

Correlation only captures **linear** relationships — it does not capture non-linear patterns between variables.

A recurring business question was: **does a higher discount always mean lower profit?** A direct correlation calculation between the two columns helped answer it:

```python
df["Discount"].corr(df["Profit"])
```

The result showed no strong, consistent correlation between Discount and Profit. Some extreme discount values did not map cleanly to extreme profit losses, so the answer was: **no, a higher discount does not always mean lower profit.**

A correlation matrix extends the same idea across every numeric column at once:

```python
numeric_cols = ["Sales", "Quantity", "Discount", "Profit"]
df[numeric_cols].corr()
```

This produces a full pairwise correlation table. Sales and Quantity showed a weak correlation with each other, while Sales and Profit showed a positive correlation — as sales increase, profit tends to increase as well.

### Scatter plots with a third dimension of color

A scatter plot of Discount against Profit can be enriched with a third variable by mapping it to point color:

```python
plt.figure(figsize=(8, 5))
plt.scatter(df["Discount"], df["Profit"], c=df["Sales"])
plt.colorbar()
plt.xlabel("Discount Rate")
plt.ylabel("Profit")
plt.title("Discount vs Profit, colored by Sales")
```

Passing `c=df["Sales"]` colors each point according to its Sales value, and `plt.colorbar()` adds a color legend showing which color corresponds to which Sales magnitude. Points colored toward yellow indicated Sales values near the top of the range (around $20,000). This lets the discount/profit relationship be inspected alongside a third variable simultaneously, without needing a fourth axis.

### Discrete vs continuous variables

When comparing categories (Furniture, Office Supplies, Technology) against Profit on a plot, the category axis is **discrete/categorical** — a fixed, finite set of labels. The Profit axis is **continuous**, meaning it can take any numeric value across a range. This distinction determines which plot type suits a given pair of columns: a box plot or bar chart pairs a discrete axis with a continuous axis, while a scatter plot pairs two continuous variables.

### Putting it all together: the EDA workflow

Reinforcing that EDA is a repeatable pattern, the full sequence of steps performed looked like this:

```mermaid
flowchart TD
    A["Import NumPy, Pandas, Matplotlib, Seaborn"]
    B["Load the data, handle encoding errors"]
    C["Check shape, dtypes, info, isnull sum"]
    D["Explore columns one at a time"]
    E["Separate categorical columns from continuous numeric columns"]
    F["Use describe and filters for typical values and extremes"]
    G["Visualize: histograms, box plots, scatter plots, correlation"]
    H["Translate observations into business questions"]

    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
    F --> G
    G --> H
    H --> D
```

Working through the Sample Superstore dataset this way shows why every column and every plot is an opportunity to extract a "story" from the data — a skewed distribution, a shipping-speed tier hidden inside a categorical column, or the lack of a relationship between discount and profit. Business thinking anchors the whole workflow: a business question comes first, the code comes second, and each question gets answered directly from the data rather than assumed.

## 3. Key Takeaways

- Matplotlib chart functions (`scatter`, `bar`, `barh`, `hist`, `pie`, `boxplot`) are called through `plt`, with `figsize` (in inches), `alpha` (0 to 1), and line width/style as the key formatting knobs.
- Exploratory Data Analysis is question-first: an analyst forms a curiosity-driven question about a column, then writes the code needed to answer it — never the reverse.
- Checking `shape`, `dtypes`, `info()`, `isnull().sum()`, `nunique()`, and `describe()` early reveals a dataset's size, quality, grain, and typical values before any plotting starts.
- Histograms, box plots, and scatter plots each answer different questions: distribution shape and skew, category-by-category spread and outliers, and relationships between two (or three, via color) continuous variables.
- Correlation captures only linear relationships on a -1 to +1 scale; a weak or absent correlation (like Discount vs. Profit here) is itself a meaningful business finding.

**Mental model:** Think of EDA as a detective interviewing a dataset — every column is a witness with a story, and each plot or statistic is a question you ask it before deciding what really happened.
