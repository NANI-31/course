### Data Visualization with Matplotlib and Pandas

## Overview

The lecture covered fundamental data visualization techniques using Python's Matplotlib and Pandas libraries, including line plots, bar charts, scatter plots, and histograms. The session emphasized proper chart construction, labeling, customization, and the importance of avoiding misleading visualizations.

---

## Line Plots

**Basic Line Plot Creation:**

- Use `plt.plot()` to create line plots from data
- Set x-axis and y-axis using appropriate data columns
- `plt.figure()` allows specification of figure size (e.g., `figsize=(9, 4)`)

**Chart Customization:**

- `plt.title()` - Add chart title with optional font size parameter
- `plt.xlabel()` and `plt.ylabel()` - Label axes
- `plt.legend()` - Display legend with location parameter (e.g., `location='upper left'`)
- `plt.xticks()` and `plt.yticks()` - Customize tick marks and values
- `plt.grid()` - Add grid lines with alpha parameter for transparency
- `plt.tight_layout()` - Automatically adjust layout to prevent label cutoff

**Line Customization:**

- `color` - Specify line color using names or hex codes
- `marker` - Add point markers (e.g., 'o', '\*', 's')
- `linewidth` - Control line thickness (typically 2-3 is optimal)
- `label` - Identify data series for legend

**Display and Save:**

- `plt.show()` - Display the chart
- `plt.savefig()` - Save figure to file with options for DPI and bounding box

---

## Bar Charts

**Data Preparation:**

- Use `groupby()` to aggregate data by categories
- Use `agg()` to calculate totals for multiple columns simultaneously

**Multiple Series Bar Charts:**

- Position bars side-by-side by offsetting x-coordinates
- Calculate positions using: `i - width/2` for first series and `i + width/2` for second series
- Example: For width=0.35, first bar center at 0 is -0.175, second bar center is 0.825

**Alternative Approach:**

- Use pandas `.plot()` method directly: `dataframe.plot(kind='bar')`
- Automatically handles multiple series positioning
- More straightforward than manual positioning

**Customization:**

- Same options as line plots (title, labels, legend, grid)
- `plt.xticks()` - Map x-axis positions to category names

---

## Scatter Plots

**Basic Scatter Plot:**

- Use `plt.scatter()` to create scatter plots showing relationships between variables
- Suitable for examining correlations between two continuous variables

**Grouped Scatter Plots:**

- Use `groupby()` to create separate plots for each category
- Apply different colors automatically for each group
- Loop through groups and plot each separately: `for subject, group in dataframe.groupby('column'):`
- Include `label` parameter to identify each group in legend

---

## Histograms

**Purpose:**

- Display distribution of continuous data
- Show frequency of values within specified ranges (bins)

**Creation:**

- Use `plt.hist()` to create histograms
- `bins` parameter controls number of buckets (e.g., 10, 30, 100)
- More bins provide finer detail but can appear cluttered

**Data Generation:**

- `np.random.seed()` - Freeze random state for reproducibility
- `np.random.lognormal()` - Generate log-normal (right-skewed) distribution
- Parameters: `mean`, `sigma` (standard deviation), `size` (number of samples)

**Distribution Types:**

- Right-skewed - Long tail on right side
- Left-skewed - Long tail on left side
- Normal - Symmetrical bell curve

---

## Subplots

**Purpose:**

- Display multiple plots in a single figure for comparison

**Creation:**

- `plt.subplots(rows, columns, figsize=(width, height))` returns figure and axes array
- Access individual subplot axes: `axes[0, 0]`, `axes[0, 1]`, etc.
- Plot on specific axes: `axes[0].plot()`, `axes[1].bar()`, etc.

**Usage Example:**

- For 2 rows, 1 column layout, access as `axes[0]` (first plot), `axes[1]` (second plot)
- Each subplot can have independent customization

---

## Common Customization Options

**Applicable to Most Chart Types:**

- `title` - Chart heading with font size control
- `xlabel` and `ylabel` - Axis labels
- `legend` - Series identification with location options
- `grid` - Reference lines for easier value reading
- `figsize` - Figure dimensions as tuple (width, height)

---

## Misleading Visualizations

**Key Concern:**

- Y-axis scaling can distort visual representation of data
- Truncating y-axis (e.g., starting at 90 instead of 0) exaggerates small differences
- Small changes appear dramatic when baseline is not zero

**Best Practice:**

- Start y-axis at zero or use full scale representation
- Ensure visualization accurately reflects data magnitude
- Reference: "How to Lie with Statistics" book for detailed examples

---

## Key Takeaways

- **Always label charts** clearly with titles, axis labels, and legends
- **Choose appropriate chart types** for your data (line for trends, bar for comparisons, scatter for relationships, histogram for distributions)
- **Customize responsibly** to enhance clarity, not mislead
- **Use tight_layout()** to prevent label cutoff
- **Practice with real datasets** to build proficiency with different visualization scenarios
