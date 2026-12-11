### Exploratory Data Analysis (EDA) and Matplotlib Visualization

## Overview

This lecture covered foundational concepts of Exploratory Data Analysis (EDA) using Python libraries including Pandas, Matplotlib, NumPy, and Seaborn. The instructor demonstrated how to load, explore, and visualize real-world datasets to understand data characteristics and answer analytical questions.

## Key Topics Covered

### **Matplotlib Fundamentals**

**Chart Types and Commands:**

- **Line plots**: `plt.plot()`
- **Scatter plots**: `plt.scatter()`
- **Bar charts**: `plt.bar()` for vertical bars, `plt.barh()` for horizontal bars
- **Histograms**: `plt.hist()` - used to show distribution of continuous data with bins
- **Box plots**: `plt.boxplot()` - used to display quartile ranges and detect anomalies
- **Pie charts**: `plt.pie()`

**Plot Customization:**

- **Title**: `plt.title()`
- **X-axis label**: `plt.xlabel()`
- **Y-axis label**: `plt.ylabel()`
- **Alpha parameter**: Controls transparency on a scale of 0 (transparent) to 1 (opaque)
- **Line width**: Controls thickness of lines in plots
- **Figure size**: `plt.figure(figsize=(width, height))` where dimensions are in inches

**Advanced Features:**

- **Subplots**: `plt.subplots(rows, columns)` - allows multiple plots in one figure
- **Colorbar**: `plt.colorbar()` - displays color scale for data values
- **Reference lines**: `plt.axhline()` for horizontal lines, `plt.axvline()` for vertical lines

---

### **Data Loading and Initial Exploration**

**Reading Data:**

- Use `pd.read_csv()` to load CSV files into a DataFrame
- Handle encoding issues (e.g., UTF-8 vs Latin-1) using the `encoding` parameter
- Example: `df = pd.read_csv('file.csv', encoding='latin-1')`

**DataFrame Inspection Commands:**

- `df.shape` - returns number of rows and columns
- `df.dtypes` - displays data types of each column
- `df.info()` - provides detailed information about the DataFrame
- `df.isnull().sum()` - identifies missing values per column
- `df.head()` - displays first few rows
- `df.columns` - lists all column names

---

### **Data Understanding and Unique Value Analysis**

**Key Exploratory Methods:**

- `df[column].unique()` - returns all distinct values in a column
- `df[column].value_counts()` - shows frequency distribution of categorical data
- Filtering data using boolean conditions (e.g., `df[df['profit'] < 0]`)

**Example Dataset Insights:**

- Identified that Order IDs are not unique; multiple products can belong to the same order
- Found 4 shipping modes: same day, first class, standard class, and second class
- Discovered 3 product categories: furniture, office supplies, and technology
- Confirmed data contains only United States records

---

### **Statistical Analysis**

**Descriptive Statistics:**

- `df.describe()` - provides count, mean, standard deviation, min, max, and quartiles
- Reveals distribution characteristics and potential outliers

**Key Findings from Sample Dataset:**

- Average sales: $229.86
- Average quantity: 3.79 units
- Average discount: 16%
- Average profit: $28-29
- Maximum profit: $8,399.98
- Minimum profit: -$6,599.99 (significant losses in some transactions)

---

### **Distribution Analysis**

**Right-Skewed Distribution:**

- When data is concentrated on the left with a tail extending to the right
- Indicates presence of outliers on the higher end
- Mean is typically greater than the median
- Observed in sales, quantity, and profit columns

**Box Plot Interpretation:**

- Displays median, quartiles, and outliers
- Useful for comparing distributions across categories
- Shows spread and variability of data

---

### **Correlation Analysis**

**Pearson Correlation Coefficient:**

- Measures linear relationship between two numerical variables
- Ranges from -1 to +1
  - **+1**: Perfect positive correlation
  - **0**: No linear relationship
  - **-1**: Perfect negative correlation
- Values closer to ±0.8 or higher indicate strong correlation

**Key Finding:**

- Discount rate and profit showed a correlation of approximately -0.80
- This strong negative correlation indicates that higher discounts are associated with lower profits
- Visualized using scatter plots with color intensity representing a third variable (e.g., sales)

---

### **Visualization Techniques**

**Subplots for Multiple Visualizations:**

- Create multiple plots in a grid layout
- Example: `fig, axes = plt.subplots(2, 2)` creates a 2x2 grid
- Allows comparative analysis across different visualizations

**Categorical Data Visualization:**

- Bar charts for discrete categories with numerical values
- Suitable for comparing totals or averages across groups
- Example: Total sales by region, average profit by category

**Heat Maps and Color Coding:**

- Use color intensity to represent data magnitude
- Colorbar shows the scale for interpretation

---

### **Practical Homework and Analysis Questions**

**Assigned Tasks:**

1. Create bar chart showing total sales by region
2. Create bar chart showing average profit by category and subcategory
3. Investigate relationship between discount rate and profit using scatter plots
4. Determine if higher discounts always result in lower profits

**Analysis Approach:**

- Use multiple visualization types to answer different questions
- Combine statistical measures with visual representations
- Consider both discrete (categories) and continuous (numerical) variables when choosing chart types

---

### **Important Notes**

- **Data Quality**: Always check for encoding issues and null values before analysis
- **Library Imports**: Standard practice is to import all libraries at the beginning:
  - `import pandas as pd`
  - `import matplotlib.pyplot as plt`
  - `import numpy as np`
  - `import seaborn as sns`
- **EDA Process**: Begin with basic exploration, then form hypotheses and test them with visualizations
- **Code Organization**: Place all imports in the first cell and build analysis incrementally
- **Visualization Best Practices**: Always include titles, axis labels, and legends for clarity
