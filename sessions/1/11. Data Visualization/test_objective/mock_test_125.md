# Data Visualization — Comprehensive Mock Test (125 Questions)

---

### 1. Question

According to the data visualization guidelines, what is the primary goal of a good chart compared to a bad chart?

- [ ] **A.** A good chart maximizes the number of colors and 3D effects to keep stakeholders engaged
- [ ] **B.** A good chart answers a specific question clearly, whereas a bad chart displays data with no question in mind
- [ ] **C.** A good chart always displays all raw spreadsheet rows in a graphical table format
- [ ] **D.** A good chart replaces the need for titles and axis labels by letting shapes speak for themselves

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Adding excessive colors and 3D effects is considered decoration and actually distorts visual comparisons rather than clarifying insight.
- **Option B (Correct):** Good charts are designed to answer a specific question first, turning numbers into actionable insight rather than serving as mere decoration.
- **Option C (Incorrect):** Charts abstract numbers into visual patterns (trends, comparisons, relationships, distributions) precisely because scanning raw spreadsheet rows is inefficient.
- **Option D (Incorrect):** Titles, axis labels, and legends are essential signposts; a chart without labels is like a map without street names.

</details>

---

### 2. Question

Which visual pattern is best revealed by a scatter plot when analyzing numeric variables?

- [ ] **A.** A continuous trend of a single metric across 365 consecutive calendar days
- [ ] **B.** A comparison of discrete product categories by total units sold
- [ ] **C.** The relationship or correlation between two numeric variables
- [ ] **D.** The frequency distribution of one continuous variable divided into value ranges

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Tracking a single metric over time (dates or months) is the primary use case for a line chart.
- **Option B (Incorrect):** Comparing discrete categories by a numeric value is best handled by a bar chart.
- **Option C (Correct):** A scatter plot places numeric variable A on the X-axis and numeric variable B on the Y-axis to reveal links or correlations between them.
- **Option D (Incorrect):** Showing the spread or frequency distribution of a single continuous variable across bins is the purpose of a histogram.

</details>

---

### 3. Question

Which of the following combinations of chart type and mistake are explicitly identified as poor visualization choices? Select all that apply.

- [ ] **A.** Using a bar chart for a 365-day time series because too many bars make it unreadable
- [ ] **B.** Using a line chart for 5 unrelated product categories because lines imply continuity
- [ ] **C.** Using a pie chart with 12 slices because humans compare angles poorly
- [ ] **D.** Using a histogram to inspect the distribution of exam scores for 200 students

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** A 365-day bar chart produces too many thin bars and becomes unreadable; a line chart is the better choice.
- **Option B (Correct):** Connecting discrete product categories with a line falsely implies continuity between unrelated labels; a bar chart should be used instead.
- **Option C (Correct):** Human perception struggles to compare slice angles accurately, especially with 12 slices; a horizontal bar chart is preferred.
- **Option D (Incorrect):** A histogram is the ideal chart for inspecting the frequency distribution of a single numeric variable like 200 exam scores.

</details>

---

### 4. Question

In Matplotlib's basic workflow, what happens if you execute two `plt.plot()` calls consecutively without calling `plt.figure()` in between?

- [ ] **A.** Matplotlib raises a `ValueError` because only one series can exist per figure
- [ ] **B.** The second `plt.plot()` call overwrites and erases the first line completely
- [ ] **C.** Both lines are drawn on the same set of axes within the same figure
- [ ] **D.** Matplotlib automatically opens two separate output windows side by side

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Matplotlib explicitly supports plotting multiple series on a single axes object without raising an error.
- **Option B (Incorrect):** Subsequent `plt.plot()` calls add new lines to the current axes rather than erasing existing ones.
- **Option C (Correct):** Calling `plt.plot()` multiple times without an intervening `plt.figure()` or `plt.show()` plots all lines onto the same set of axes.
- **Option D (Incorrect):** A new figure is only created when `plt.figure()` (or a new subplot command or post-`show()` plot) starts a fresh canvas.

</details>

---

### 5. Question

What rule should govern the chart selection process before writing any plotting code?

- [ ] **A.** Pick the chart with the most visual appeal first, then find data columns that fit it
- [ ] **B.** Write the question you want to answer first, then pick the chart type that matches it
- [ ] **C.** Always start with a pie chart and switch to a bar chart only if categories exceed 20
- [ ] **D.** Plot every column in a single line chart before deciding which metric matters

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Choosing a visual before defining the question leads to misleading or decorative charts.
- **Option B (Correct):** The core rule of data visualization is: write the question first, then pick the chart — never the reverse.
- **Option C (Incorrect):** Pie charts are discouraged when comparing many categories or exact values; bar charts are preferred even for small category counts.
- **Option D (Incorrect):** Plotting unrelated variables together violates variable-type matching and creates unreadable charts.

</details>

---

### 6. Question

Which statements accurately describe `plt.figure(figsize=(width, height))` in Matplotlib? Select all that apply.

- [ ] **A.** The first value in the tuple specifies width and the second specifies height in inches
- [ ] **B.** It should be called before plotting commands so the new canvas has the specified dimensions
- [ ] **C.** Calling `plt.figure()` starts a brand-new figure rather than reusing the previous figure
- [ ] **D.** Calling `plt.figure(figsize=(9, 4))` automatically saves the chart as a 900×400 PNG file on disk

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `figsize=(w, h)` takes width first and height second, measured in inches.
- **Option B (Correct):** Placing `plt.figure(figsize=...)` before `plt.plot()` or `plt.bar()` configures the active figure's size prior to drawing.
- **Option C (Correct):** Each `plt.figure()` call initializes a fresh, independent figure canvas.
- **Option D (Incorrect):** `plt.figure()` creates an in-memory figure object; saving to disk requires `plt.savefig()`.

</details>

---

### 7. Question

Which combination of variable types is best matched with a box plot or bar chart according to the variable-type chart guide?

- [ ] **A.** Datetime + Datetime
- [ ] **B.** Categorical + Numeric
- [ ] **C.** Numeric + Numeric continuous correlation
- [ ] **D.** Single continuous variable frequency bins

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Comparing two datetime variables is not a standard bar or box plot pairing.
- **Option B (Correct):** When pairing a categorical variable (such as region) with a numeric variable (such as sales), bar charts and box plots are the recommended choices.
- **Option C (Incorrect):** Two continuous numeric variables (like price vs. quantity) are best visualized with a scatter plot.
- **Option D (Incorrect):** A single continuous variable's frequency across bins is visualized with a histogram.

</details>

---

### 8. Question

What happens when two series are plotted sequentially in Matplotlib without specifying explicit `color` arguments?

- [ ] **A.** Both lines default to black and are distinguished only by dashed line styles
- [ ] **B.** Matplotlib raises a `ColorWarning` and refuses to render the second line
- [ ] **C.** The first series receives Matplotlib's first default color (blue) and the second receives the second default color (orange); swapping plotting order swaps their colors
- [ ] **D.** Colors are assigned alphabetically based on each series' `label` string

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Matplotlib cycles through a default color palette (blue first, orange second) rather than drawing all lines in black.
- **Option B (Incorrect):** Matplotlib automatically assigns cycle colors without issuing warnings.
- **Option C (Correct):** Matplotlib's default color cycle assigns blue to the first plotted series and orange to the second, regardless of variable names, so reversing the `plt.plot()` order swaps the colors.
- **Option D (Incorrect):** Color assignment depends on plotting call order, not alphabetical sorting of labels.

</details>

---

### 9. Question

Which statements correctly describe the `plt.grid()` and `plt.tight_layout()` functions in Matplotlib? Select all that apply.

- [ ] **A.** `plt.grid(axis='y')` draws only horizontal grid lines across the plot
- [ ] **B.** In `plt.grid(alpha=...)`, `alpha=0` makes grid lines invisible while values near `1` make them darker and solid
- [ ] **C.** `plt.tight_layout()` automatically adjusts spacing so titles, axis labels, and legends do not clip at figure edges
- [ ] **D.** `plt.tight_layout()` must always be called before `plt.title()` or `plt.xlabel()`, otherwise those labels are ignored

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Restricting `axis='y'` displays horizontal reference lines aligned with y-axis ticks.
- **Option B (Correct):** `alpha` controls transparency from 0 (fully transparent/invisible) to 1 (fully opaque).
- **Option C (Correct):** `plt.tight_layout()` recalculates subplot and margin padding to prevent text clipping.
- **Option D (Incorrect):** `plt.tight_layout()` is called *after* titles and labels have been added and right before `plt.show()` or `plt.savefig()`.

</details>

---

### 10. Question

Which parameter controls the thickness of a line in `plt.plot()`, and what is its typical default and practical range?

- [ ] **A.** `stroke`, defaulting to `1` with a practical range of `5` to `10`
- [ ] **B.** `linewidth`, defaulting to `2` with most practical charts using `2` or `3`
- [ ] **C.** `thickness`, defaulting to `0.5` with a practical range of `0.1` to `0.5`
- [ ] **D.** `markersize`, defaulting to `4` with most practical charts using `10` to `20`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `stroke` is not the Matplotlib parameter name for line width.
- **Option B (Correct):** `linewidth` controls line thickness; Matplotlib's practical default is around `2` (and `2`–`3` is optimal for clarity, whereas near `0` is barely visible and `10` looks like a thick marker pen).
- **Option C (Incorrect):** `thickness` is not a valid `plt.plot()` parameter.
- **Option D (Incorrect):** `markersize` scales point markers rather than the connecting line width.

</details>

---

### 11. Question

When should a chart include a legend according to standard readability rules? Select all that apply.

- [ ] **A.** When two or more lines are plotted on the same line chart
- [ ] **B.** When multiple bar series (e.g., online vs. store) appear grouped on one bar chart
- [ ] **C.** When scatter plot points are colored by category (e.g., subject)
- [ ] **D.** Whenever a single bar series is plotted with only one color and clear x-axis category names

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Multiple lines require a legend so viewers know which line corresponds to which series.
- **Option B (Correct):** Grouped bar charts encode different series by color, requiring a legend to identify them.
- **Option C (Correct):** Category-colored scatter plots need a legend to map colors back to category labels.
- **Option D (Incorrect):** A single-series bar chart with labeled x-axis categories and a descriptive title/y-label does not need a redundant legend.

</details>

---

### 12. Question

In a grouped bar chart built manually with Matplotlib, why are x-coordinates shifted by `i - width/2` and `i + width/2`?

- [ ] **A.** To center both bars directly on top of tick `i` so they stack vertically
- [ ] **B.** To place the two bars side by side around category center `i` without overlapping
- [ ] **C.** To convert categorical text strings into floating-point timestamps
- [ ] **D.** To force Matplotlib's y-axis to start at zero automatically

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Placing both bars at `i` causes them to overlap (one hides the other), not stack cleanly.
- **Option B (Correct):** Offsetting by `-width/2` and `+width/2` shifts each bar half a bar-width left and right of the category center `i`, leaving the pair adjacent with zero overlap and centered on tick `i`.
- **Option C (Incorrect):** `range(len(index))` creates integer positions, not timestamps.
- **Option D (Incorrect):** X-coordinate offsets have no effect on y-axis limits.

</details>

---

### 13. Question

Which Pandas method automatically draws grouped bars for all numeric columns of an aggregated DataFrame without manual x-offset arithmetic?

- [ ] **A.** `df.hist(grouped=True)`
- [ ] **B.** `df.plot(kind='bar')`
- [ ] **C.** `df.scatter(by='index')`
- [ ] **D.** `df.subplots(bar=True)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `.hist()` creates histograms, not grouped bar charts.
- **Option B (Correct):** Calling `.plot(kind='bar')` on an aggregated DataFrame like `region_totals` automatically positions grouped bars side by side for each column and labels the index categories.
- **Option C (Incorrect):** `.scatter()` is not a DataFrame grouped-bar shortcut.
- **Option D (Incorrect):** `.subplots()` is not a Pandas DataFrame method for grouped bars.

</details>

---

### 14. Question

Why is truncating the y-axis of a bar chart (for example, setting `ylim(90, 110)` for values `[100, 102, 105]`) considered a misleading visualization practice?

- [ ] **A.** It hides the x-axis category names from the viewer
- [ ] **B.** It visually exaggerates small differences because bar heights no longer represent true proportional magnitudes from zero
- [ ] **C.** It causes Matplotlib to drop data points that fall above 100
- [ ] **D.** It reverses the chronological order of the months on the x-axis

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Changing `ylim` alters the vertical range, not the x-axis category labels.
- **Option B (Correct):** Readers judge bar charts by comparing bar lengths from the baseline; starting at 90 makes a 5% difference (100 vs 105) appear like a multi-fold jump.
- **Option C (Incorrect):** All values `[100, 102, 105]` remain inside `[90, 110]` and are still plotted.
- **Option D (Incorrect):** `ylim` affects only the vertical axis scale, never horizontal category order.

</details>

---

### 15. Question

Which practices belong to ethical and honest chart design? Select all that apply.

- [ ] **A.** Starting bar chart y-axes at zero so bar lengths match true proportions
- [ ] **B.** Adding sample size (`n=`) in a subtitle so averages from 3 vs. 3,000 observations are transparent
- [ ] **C.** Including clear titles, axis labels, and measurement units
- [ ] **D.** Cherry-picking a narrow date range to hide an unfavorable drop prior to the selected window

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Starting bar charts at zero prevents visual exaggeration of minor fluctuations.
- **Option B (Correct):** Reporting sample size (`n=`) prevents misleading comparisons between tiny and large sample averages.
- **Option C (Correct):** Titles, axis labels, and units ensure the audience does not have to guess what metrics are shown.
- **Option D (Incorrect):** Cherry-picking date ranges hides context and is explicitly listed as a misleading practice.

</details>

---

### 16. Question

What two objects are returned as a tuple when calling `plt.subplots(nrows, ncols)`?

- [ ] **A.** A Pandas DataFrame and a legend handle list
- [ ] **B.** A `Figure` object and an `Axes` object (or NumPy array of `Axes` objects)
- [ ] **C.** A PNG file path and a DPI integer
- [ ] **D.** A list of x-ticks and a list of y-ticks

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `plt.subplots()` is a Matplotlib layout constructor and does not return DataFrames or legend lists.
- **Option B (Correct):** Unpacking `fig, axes = plt.subplots(...)` assigns the overall `Figure` to `fig` and the subplot axis (or array of axes) to `axes`.
- **Option C (Incorrect):** File paths and DPI belong to `plt.savefig()`, not `plt.subplots()`.
- **Option D (Incorrect):** Tick locations are controlled via `plt.xticks()` / `plt.yticks()` or axis tick methods.

</details>

---

### 17. Question

Which statements about saving figures with `plt.savefig()` and `plt.close()` are accurate? Select all that apply.

- [ ] **A.** `plt.savefig("chart.png", dpi=150, bbox_inches='tight')` writes the active figure to disk with higher resolution and trimmed outer whitespace
- [ ] **B.** Calling `plt.savefig()` *after* `plt.show()` in scripts or notebooks can save a blank figure if `plt.show()` clears the active figure
- [ ] **C.** Calling `plt.close()` after saving frees figure memory, which is especially important when generating charts inside loops
- [ ] **D.** `plt.savefig()` automatically converts a static Matplotlib figure into an interactive Plotly HTML widget

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `dpi` controls output pixel resolution and `bbox_inches='tight'` prevents labels at the edges from being clipped.
- **Option B (Correct):** In standard workflows, `plt.savefig()` is called before `plt.show()` (or `plt.close()`) because `plt.show()` resets the current figure state.
- **Option C (Correct):** Closing figures with `plt.close()` prevents memory accumulation across loop iterations.
- **Option D (Incorrect):** `plt.savefig()` exports static files (such as PNG or PDF), not interactive Plotly widgets.

</details>

---

### 18. Question

When generating synthetic order size data with `np.random.lognormal(mean=3.5, sigma=0.8, size=500)`, why does `order_sizes.mean()` differ significantly from `3.5`?

- [ ] **A.** Because `size=500` is too small for NumPy to apply the `mean` parameter
- [ ] **B.** Because `mean=3.5` and `sigma=0.8` describe the underlying normal distribution before exponentiation, not the mean of the resulting log-normal values
- [ ] **C.** Because `np.random.lognormal()` ignores `mean` unless `np.random.seed(0)` is set
- [ ] **D.** Because Matplotlib's `plt.hist()` rescales the array before `.mean()` is computed

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Sample size 500 is large enough for sample statistics to stabilize; the difference is mathematical, not sample-size failure.
- **Option B (Correct):** In a log-normal distribution `exp(X)` where `X ~ Normal(μ=3.5, σ=0.8)`, `mean=3.5` is the mean of `ln(order_sizes)`, so the actual values average around `exp(3.5 + 0.8²/2) ≈ 45.6`—much higher than 3.5.
- **Option C (Incorrect):** `np.random.seed()` only makes the random draw reproducible; any integer seed works and does not alter parameter meaning.
- **Option D (Incorrect):** `plt.hist()` only reads `order_sizes` to plot bars and never mutates the NumPy array.

</details>

---

### 19. Question

How does changing the `bins` parameter in `plt.hist(data, bins=...)` affect how a distribution is perceived?

- [ ] **A.** Using very few bins (e.g., 10 or fewer for skewed data) collapses values into one or two bars and hides the distribution's true shape
- [ ] **B.** Increasing `bins` reduces the number of bars drawn on the x-axis
- [ ] **C.** `bins` sets the y-axis height of the tallest bar in pixels
- [ ] **D.** Setting `bins=30` converts a right-skewed log-normal distribution into a perfectly symmetric normal curve

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Too few bins over-aggregates distinct values, masking skewness, gaps, or multimodal peaks.
- **Option B (Incorrect):** Larger `bins` values create *more* (narrower) bars, showing finer detail.
- **Option C (Incorrect):** `bins` specifies the number of horizontal value intervals (buckets), not pixel height.
- **Option D (Incorrect):** Choosing 30 bins reveals the right-skewed shape clearly rather than transforming the underlying distribution.

</details>

---

### 20. Question

Which distribution shape describes data where most values cluster at the lower end and a long tail extends toward higher values?

- [ ] **A.** Left-skewed distribution
- [ ] **B.** Symmetric normal distribution
- [ ] **C.** Right-skewed distribution
- [ ] **D.** Uniform flat distribution

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** A left-skewed distribution has its long tail extending toward lower (left-side) values.
- **Option B (Incorrect):** A normal distribution forms a symmetric bell curve around its center.
- **Option C (Correct):** Right-skewed (positively skewed) distributions—such as log-normal order sizes—concentrate most observations on the left with a long tail stretching right toward higher values.
- **Option D (Incorrect):** A uniform distribution has roughly equal counts across all intervals without a long tail.

</details>

---

### 21. Question

Which advantages distinguish Plotly (`plotly.express`) from static Matplotlib charts? Select all that apply.

- [ ] **A.** Built-in interactivity including hover tooltips, zooming, and panning without extra callback code
- [ ] **B.** Interactive legend toggling that lets viewers show or hide specific categories (e.g., North vs. South)
- [ ] **C.** Output as embeddable HTML suitable for dashboards and web exploration
- [ ] **D.** Plotly works directly with NumPy arrays and cannot accept Pandas DataFrames as input

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Plotly Express generates interactive HTML charts with hover, zoom, and pan enabled by default.
- **Option B (Correct):** Clicking legend items in a Plotly chart toggles individual series on or off interactively.
- **Option C (Correct):** Plotly renders web-native HTML visuals well suited for dashboards, demos, and shared notebooks.
- **Option D (Incorrect):** Plotly Express is specifically designed to work seamlessly with Pandas DataFrames using column-name arguments like `x="month"`, `y="sales"`, `color="region"`.

</details>

---

### 22. Question

Which Plotly Express code pattern adds a built-in linear regression trendline to a scatter plot?

- [ ] **A.** `px.scatter(df, x="hours", y="score", trendline="ols")`
- [ ] **B.** `px.line(df, x="hours", y="score", regression=True)`
- [ ] **C.** `plt.scatter(x, y, trendline="linear")`
- [ ] **D.** `px.bar(df, x="hours", y="score", fit="ols")`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `px.scatter(..., trendline="ols")` adds an Ordinary Least Squares trendline directly onto the interactive Plotly scatter plot.
- **Option B (Incorrect):** `px.line()` connects points sequentially and does not take a `regression=True` argument.
- **Option C (Incorrect):** Matplotlib's `plt.scatter()` has no built-in `trendline` keyword argument.
- **Option D (Incorrect):** `px.bar()` draws categorical bars and does not accept `fit="ols"`.

</details>

---

### 23. Question

In Matplotlib subplots, which function adds a single master title centered above the entire grid of panels rather than above only one subplot?

- [ ] **A.** `axes[0, 0].set_title(...)`
- [ ] **B.** `plt.suptitle(...)`
- [ ] **C.** `plt.xlabel(...)`
- [ ] **D.** `fig.legend(...)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `axes[0, 0].set_title(...)` sets the title only for the top-left subplot panel.
- **Option B (Correct):** `plt.suptitle(...)` places a figure-level super-title spanning across the top of all subplot panels.
- **Option C (Incorrect):** `plt.xlabel(...)` labels the horizontal axis of the currently active axes.
- **Option D (Incorrect):** `fig.legend(...)` creates a figure-level legend, not a master title.

</details>

---

### 24. Question

In `plt.subplots()`, why is `axes[0].bar(...)` used instead of `plt.bar(...)` when working with a 1×2 subplot grid?

- [ ] **A.** Because `plt.bar()` is deprecated whenever `plt.subplots()` is imported
- [ ] **B.** Because indexing into `axes` targets a specific subplot panel independently without overwriting the other panel
- [ ] **C.** Because `axes[0].bar()` automatically uses Plotly's interactive backend
- [ ] **D.** Because `plt.bar()` can only plot horizontal bars inside subplots

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `plt.bar()` is not deprecated; it operates on the single active axes via the pyplot state-machine API.
- **Option B (Correct):** When `plt.subplots()` creates multiple axes objects, indexing (`axes[0]`, `axes[1]`, or `axes[r, c]`) directs plotting and axis-customization methods (`set_ylim`, `set_title`) to the intended panel.
- **Option C (Incorrect):** `axes[0].bar()` uses Matplotlib's object-oriented axes API, not Plotly.
- **Option D (Incorrect):** `plt.bar()` draws vertical bars; horizontal bars use `barh()`.

</details>

---

### 25. Question

Which items belong on the 5-step pre-plotting decision checklist? Select all that apply.

- [ ] **A.** State the question in one sentence
- [ ] **B.** Identify the variable type (categorical, numeric, or datetime) of each column involved
- [ ] **C.** Check how many categories or data points exist
- [ ] **D.** Choose whether interactivity (Plotly) or a static image (Matplotlib) fits the audience and delivery format

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** Defining a one-sentence question ensures the chart answers a real analytical need.
- **Option B (Correct):** Variable types determine which chart types are valid (e.g., line for datetime, bar for categorical).
- **Option C (Correct):** Category/point counts prevent mistakes like 12-slice pies or 3-point scatter plots.
- **Option D (Correct):** Audience and output medium determine whether static Matplotlib images or interactive Plotly HTML charts are appropriate.

</details>

---
### 26. Question

What is the role of `plt.xticks(x, region_totals.index)` when building a manual grouped bar chart in Matplotlib?

- [ ] **A.** It converts text region names into numerical x-coordinates before plotting bars
- [ ] **B.** It maps the numeric tick positions `x` (such as `0, 1`) back to human-readable category labels (such as `North`, `South`)
- [ ] **C.** It sorts the bars in descending order by total units sold
- [ ] **D.** It shifts each bar by half of `width` to avoid bar overlap

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Numeric positions `x = range(len(region_totals.index))` are constructed first; `plt.xticks()` does not convert strings for plotting.
- **Option B (Correct):** Because grouped bars are plotted at numeric offsets around integers `0, 1, ...`, `plt.xticks(x, region_totals.index)` places tick marks at the group centers and labels them with the actual region names.
- **Option C (Incorrect):** `plt.xticks()` only sets tick locations and labels; it does not sort underlying data.
- **Option D (Incorrect):** Shifting bar positions is done inside `plt.bar([i - width/2 for i in x], ...)`, not by `plt.xticks()`.

</details>

---

### 27. Question

Which statements describe `plt.scatter()` and grouped scatter plotting in Matplotlib? Select all that apply.

- [ ] **A.** `plt.scatter(x, y)` is suited for examining relationships or correlations between two continuous numeric variables
- [ ] **B.** Looping over `for subject, group in study_df.groupby("subject"):` and calling `plt.scatter(..., label=subject)` gives each group its own automatic color and legend entry
- [ ] **C.** Calling `plt.legend()` after the groupby scatter loop displays each `subject` name in the legend
- [ ] **D.** `plt.scatter()` connects consecutive points with straight line segments by default

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Scatter plots display pairs of numeric values as individual markers to reveal correlation, clusters, and outliers.
- **Option B (Correct):** Calling `plt.scatter()` once per group on the same axes cycles Matplotlib's default colors per group and registers each `label=subject`.
- **Option C (Correct):** `plt.legend()` reads the `label` attached to each scatter call in the loop.
- **Option D (Incorrect):** `plt.plot()` connects points with lines by default; `plt.scatter()` plots unconnected point markers.

</details>

---

### 28. Question

In Plotly Express, what does `fig.update_layout(hovermode="x unified")` accomplish on a multi-series chart?

- [ ] **A.** It merges all lines into a single averaged line on the canvas
- [ ] **B.** It displays a single unified hover tooltip showing values for all series at the hovered x-position simultaneously
- [ ] **C.** It disables zooming and panning along the x-axis
- [ ] **D.** It exports the chart as a static 150 DPI PNG file

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `hovermode` changes tooltip interaction only and never alters plotted series geometry.
- **Option B (Correct):** `hovermode="x unified"` groups hover readouts across every trace sharing that x-value (e.g., showing both North and South values for a month in one box).
- **Option C (Incorrect):** Zoom and pan remain active unless explicitly disabled via axis `fixedrange`.
- **Option D (Incorrect):** `update_layout` configures interactive layout behavior; static export uses `write_image()`.

</details>

---

### 29. Question

What is the key conceptual difference between `plt.legend(["online", "store"])` and passing `label="online"` inside each `plt.plot()` call followed by `plt.legend()`?

- [ ] **A.** Passing `label=...` directly inside each `plt.plot()` ties each label to its specific plotted series and is less error-prone if line order changes
- [ ] **B.** Passing a list to `plt.legend([...])` prevents `loc='upper left'` from working
- [ ] **C.** Calling `plt.legend()` with no arguments raises a `TypeError` even when `label=...` is set on `plt.plot()`
- [ ] **D.** `label=...` only works with `plt.bar()` and is ignored by `plt.plot()`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Attaching `label=...` directly to each `plt.plot()` call binds the legend text to that specific artist, whereas positional lists in `plt.legend(["online", "store"])` silently mislabel series if plot order changes.
- **Option B (Incorrect):** `loc='upper left'` works with both `plt.legend(["a", "b"], loc='upper left')` and `plt.legend(loc='upper left')`.
- **Option C (Incorrect):** `plt.legend()` with no positional list automatically collects all artists that have a `label` attribute.
- **Option D (Incorrect):** `label=...` works across `plt.plot()`, `plt.bar()`, `plt.scatter()`, and `plt.hist()`.

</details>

---

### 30. Question

Why does `Pre-Notes.md` describe a two-stage mental model for building Matplotlib charts?

- [ ] **A.** Stage 1 installs Plotly; Stage 2 converts Matplotlib PNGs into HTML
- [ ] **B.** Stage 1 selects and calls the core plot function (`plot`, `bar`, `scatter`, `hist`), and Stage 2 layers readability and honesty customizations (`title`, `xlabel`, `ylabel`, `legend`, `grid`, `tight_layout`, honest y-axis)
- [ ] **C.** Stage 1 deletes outliers from the DataFrame; Stage 2 hides the y-axis ticks
- [ ] **D.** Stage 1 writes the chart to disk; Stage 2 sets `figsize` afterward

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Matplotlib and Plotly are separate libraries; Matplotlib does not convert PNGs to Plotly HTML.
- **Option B (Correct):** As summarized in `Notes.md`, a Matplotlib chart is built by first choosing and calling the appropriate plot type and then layering customization and honest axis bounds to make it decision-ready.
- **Option C (Incorrect):** Hiding y-axis ticks or silently deleting outliers violates honest charting practices.
- **Option D (Incorrect):** `figsize` must be set before plotting and saving, not after writing to disk.

</details>

---

### 31. Question

Which parameter in `plt.plot()` customizes the shape of individual data points (such as `'o'`, `'*'`, or `'s'`)?

- [ ] **A.** `pointstyle`
- [ ] **B.** `marker`
- [ ] **C.** `symbol`
- [ ] **D.** `shape`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `pointstyle` is not a valid Matplotlib `plt.plot()` keyword.
- **Option B (Correct):** `marker` sets point markers along the line (`'o'` for circle, `'*'` for star, `'s'` for square).
- **Option C (Incorrect):** `symbol` is not the Matplotlib parameter name for line markers.
- **Option D (Incorrect):** `shape` is not a `plt.plot()` keyword parameter.

</details>

---

### 32. Question

Why is a 3D pie chart with 12 slices discouraged in favor of a horizontal bar chart?

- [ ] **A.** Matplotlib cannot draw 3D charts without installing Plotly first
- [ ] **B.** Human eyes judge angles poorly, 3D perspective distorts slice areas, and 12 slices cause clutter — whereas horizontal bars align lengths on a common baseline
- [ ] **C.** Horizontal bar charts automatically sort values alphabetically by category
- [ ] **D.** Pie charts require at least 100 numeric observations per slice

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** The flaw is perceptual and analytical, not an installation dependency.
- **Option B (Correct):** Both `Pre-Notes.md` and `Notes.md` highlight that humans compare angles poorly, 3D tilt distorts perceived proportions, and 12 slices clutter labels; a horizontal bar chart gives clear length comparison and readable labels.
- **Option C (Incorrect):** Horizontal bar charts do not automatically sort values unless explicitly sorted beforehand.
- **Option D (Incorrect):** Pie charts have no 100-observation minimum requirement; their weakness is perceptual distortion.

</details>

---

### 33. Question

In `plt.subplots(nrows, ncols, figsize=(w, h))`, what does the `axes` object structure look like when `nrows = 2` and `ncols = 2` versus when `nrows = 1` and `ncols = 2`?

- [ ] **A.** Both return a 1D list of length 4 and length 2 respectively
- [ ] **B.** A `2 × 2` grid returns a 2D array indexed as `axes[r, c]`, whereas a `1 × 2` grid returns a 1D array indexed as `axes[0]` and `axes[1]`
- [ ] **C.** A `2 × 2` grid returns a single `Axes` object, whereas a `1 × 2` grid returns a dictionary
- [ ] **D.** Both require indexing as `axes[r, c]` with two indices even when `nrows = 1`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** A `2 × 2` grid returns a 2D NumPy array of shape `(2, 2)`, not a flat 1D list.
- **Option B (Correct):** With `squeeze=True` (the default), `plt.subplots(2, 2)` produces a 2D `axes` array indexed `axes[row, col]`, while `plt.subplots(1, 2)` squeezes out the unit dimension to produce a 1D array indexed `axes[0]`, `axes[1]`.
- **Option C (Incorrect):** Only `plt.subplots(1, 1)` returns a single `Axes` object; `plt.subplots(1, 2)` returns a 1D NumPy `ndarray` of `Axes`.
- **Option D (Incorrect):** Passing two indices `axes[0, 1]` to a 1D `axes` array from `plt.subplots(1, 2)` raises an `IndexError: too many indices for array`.

</details>

---

### 34. Question

Which Plotly module provides the `make_subplots()` helper for creating multi-panel interactive figures?

- [ ] **A.** `plotly.express`
- [ ] **B.** `plotly.subplots`
- [ ] **C.** `plotly.matplotlib`
- [ ] **D.** `plotly.grid`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `plotly.express` handles quick single-call DataFrame plots (`px.bar`, `px.line`, `px.scatter`, `facet_col`/`facet_row`), not `make_subplots()`.
- **Option B (Correct):** `Pre-Notes.md` notes that `make_subplots()` is imported from `plotly.subplots` to assemble interactive multi-panel dashboards.
- **Option C (Incorrect):** `plotly.matplotlib` is not the module providing `make_subplots()`.
- **Option D (Incorrect):** `plotly.grid` is not a standard Plotly subplot module.

</details>

---

### 35. Question

Before presenting a finished business chart to stakeholders, what four items should you prepare according to the presentation checklist in `Pre-Notes.md`? Select all that apply.

- [ ] **A.** State the question the chart answers
- [ ] **B.** Name the chart type chosen and why it fits the question
- [ ] **C.** Include measurement units on axes or titles
- [ ] **D.** Write one actionable insight sentence a manager can act on

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** Framing the chart around the exact question anchors the audience's attention.
- **Option B (Correct):** Explaining why the chart type matches the variable types builds analytical trust.
- **Option C (Correct):** Explicit units (e.g., `₹`, `Units Sold`, `%`) prevent misinterpretation of scale.
- **Option D (Correct):** Translating the visual pattern into one clear takeaway makes the visualization a decision tool rather than decoration.

</details>

---

### 36. Question

A marketing analyst has daily website visit counts for 30 consecutive days and wants to see whether traffic is trending upward or downward. Which chart choice and axis mapping is most appropriate?

- [ ] **A.** Scatter plot with Day on X-axis and Visits on Y-axis, unconnected points
- [ ] **B.** Line chart with Day (time) on X-axis and Visits (numeric metric) on Y-axis
- [ ] **C.** Pie chart with 30 slices, one per day
- [ ] **D.** Histogram with Days as categories and Visits as bin edges

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Unconnected scatter points hide the sequential day-to-day trajectory of a time series.
- **Option B (Correct):** Tracking a numeric metric across consecutive time periods (30 days) is the textbook use case for a line chart with time on X and the metric on Y.
- **Option C (Incorrect):** A 30-slice pie chart is unreadable and does not show temporal order or trend.
- **Option D (Incorrect):** A histogram groups numeric values into frequency bins rather than plotting values chronologically by day.

</details>

---

### 37. Question

A junior analyst plots the exam scores of 200 students using `plt.bar(student_ids, scores)`, producing 200 separate vertical bars on the x-axis. What is the primary flaw, and what chart should replace it?

- [ ] **A.** The bars are too narrow and cluttered to reveal overall score spread; replace with a histogram (`plt.hist`) to show the distribution across score bins
- [ ] **B.** `plt.bar()` cannot accept 200 elements and truncates after 50; replace with a 200-slice pie chart
- [ ] **C.** Exam scores are categorical strings; replace with a line chart connecting student IDs
- [ ] **D.** Bar charts require two continuous variables; replace with a grouped bar chart of 200 groups

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Plotting 200 individual student bars obscures the overall distribution (center, spread, skewness); binning the scores into a histogram immediately reveals where students cluster.
- **Option B (Incorrect):** `plt.bar()` does not truncate at 50, and a 200-slice pie chart would be far worse.
- **Option C (Incorrect):** Exam scores are continuous/numeric, and connecting arbitrary student IDs with a line falsely implies temporal continuity.
- **Option D (Incorrect):** Bar charts compare categorical + numeric variables; the goal here is seeing the distribution of one numeric variable.

</details>

---

### 38. Question

A manager asks: "Which region had the highest total revenue in Q1?" You have a CSV with columns `date`, `product`, `region`, `units_sold`, and `revenue`. Which chart workflow best answers this question?

- [ ] **A.** Plot raw `revenue` vs `date` in a histogram without grouping
- [ ] **B.** Aggregate `df.groupby("region")["revenue"].sum()` and plot a bar chart with `region` on the X-axis, `Total Revenue` (with currency units) on the Y-axis, and a descriptive title
- [ ] **C.** Plot a scatter plot with `product` on X and `region` on Y
- [ ] **D.** Plot a line chart connecting `North`, `South`, `East`, and `West` on the X-axis

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** A histogram of ungrouped rows shows order-level revenue spread, not regional totals.
- **Option B (Correct):** Grouping by `region` and summing `revenue` directly produces regional totals, which are categorical + numeric and best compared via a labeled bar chart starting at zero.
- **Option C (Incorrect):** Both `product` and `region` are categorical, not two continuous numeric variables suitable for a scatter plot.
- **Option D (Incorrect):** Using a line chart across discrete region names falsely implies continuity between categories.

</details>

---

### 39. Question

You run `plt.bar(["Mon", "Tue", "Wed"], [120, 135, 150])` followed immediately by `plt.show()` for an executive slide deck. Which essential elements are missing from this chart? Select all that apply.

- [ ] **A.** A descriptive chart title stating the topic or insight (`plt.title(...)`)
- [ ] **B.** An x-axis label explaining the categories (`plt.xlabel(...)`)
- [ ] **C.** A y-axis label specifying the metric and units (`plt.ylabel(...)`)
- [ ] **D.** A `trendline="ols"` argument inside `plt.bar()`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Without `plt.title()`, executives do not know what metric, period, or takeaway the chart represents.
- **Option B (Correct):** `plt.xlabel("Day")` clarifies what the horizontal categories represent.
- **Option C (Correct):** `plt.ylabel(...)` states what is measured and in what units (e.g., Units Sold or Revenue).
- **Option D (Incorrect):** `trendline="ols"` is a Plotly `px.scatter()` parameter, not a Matplotlib `plt.bar()` requirement.

</details>

---

### 40. Question

An analyst notices that a chart showing daily sales from `100` to `105` units uses `axes[0].set_ylim(90, 110)` in a slide deck claiming "Massive Q1 Surge!". Why is this deceptive, and what fix restores honesty?

- [ ] **A.** Truncating the y-axis at 90 exaggerates a 5% increase into an apparent threefold bar-height jump; setting `set_ylim(0, 120)` restores true visual proportions
- [ ] **B.** Setting `set_ylim(90, 110)` flips the bars upside down; setting `set_ylim(110, 90)` fixes it
- [ ] **C.** Bar charts must always use a logarithmic y-axis starting at 10
- [ ] **D.** Setting `plt.grid(alpha=0)` automatically corrects truncated y-axis distortion

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** On a bar chart starting at 90, `100` has height `10` above baseline and `105` has height `15` (appearing 50% taller, and `100` vs `102` vs `105` look dramatically stepped). Starting at 0 (`set_ylim(0, 120)`) shows the true ~5% change honestly.
- **Option B (Incorrect):** `set_ylim(90, 110)` does not invert bars; passing `(110, 90)` would invert the axis.
- **Option C (Incorrect):** Bar charts require a linear zero baseline, not a log scale starting at 10.
- **Option D (Incorrect):** `alpha=0` simply hides gridlines and does not change the axis range.

</details>

---

### 41. Question

You are generating 500 regional sales charts in a Python `for` loop and saving each one with `plt.savefig(f"{region}.png")`. Midway through the loop, memory usage spikes and Matplotlib emits a `RuntimeWarning` about more than 20 open figures. What single line is missing after `plt.savefig(...)`?

- [ ] **A.** `plt.tight_layout()`
- [ ] **B.** `plt.close()`
- [ ] **C.** `plt.legend()`
- [ ] **D.** `plt.xticks([])`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `plt.tight_layout()` adjusts spacing inside the current figure; it does not release figure memory.
- **Option B (Correct):** Calling `plt.close()` after `plt.savefig()` closes the active figure and frees its memory, preventing resource leaks inside loops.
- **Option C (Incorrect):** `plt.legend()` draws a legend and has no effect on figure memory cleanup.
- **Option D (Incorrect):** `plt.xticks([])` removes x-tick marks, not figures from memory.

</details>

---

### 42. Question

In a notebook, an analyst writes `plt.figure(figsize=(9, 4))`, plots `online`, calls `plt.show()`, and then calls `plt.plot(months, store)` *without* calling `plt.figure(figsize=(9, 4))` again. What is the visual consequence?

- [ ] **A.** `store` is drawn on the exact same `9 × 4` figure as `online`
- [ ] **B.** `store` opens in a brand-new figure with Matplotlib's default `(6.4, 4.8)` size (`640x480`), not `(9, 4)`
- [ ] **C.** Matplotlib raises an `AttributeError` because `plt.show()` destroys the `plt` module
- [ ] **D.** `store` is silently ignored and nothing is rendered

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Because `plt.show()` already rendered and closed the first figure, the subsequent `plt.plot()` cannot draw onto it.
- **Option B (Correct):** As demonstrated directly in `data_vis.ipynb` Cell 7 and Cell 9, calling `plt.plot()` after `plt.show()` initializes a fresh default-sized figure (`640x480` = `6.4 × 4.8` inches) rather than inheriting the earlier `figsize=(9, 4)`.
- **Option C (Incorrect):** `plt.show()` displays and clears the active figure; `plt` remains fully usable afterward.
- **Option D (Incorrect):** A second separate figure is created and displayed.

</details>

---

### 43. Question

An analyst creates a histogram of 500 skewed customer order values using `plt.hist(order_sizes, bins=5)` and concludes that "almost all orders fall into a single uniform bucket with no tail." What mistake caused this misinterpretation?

- [ ] **A.** Using too few bins (`bins=5`) collapsed the bulk of skewed orders into one giant bar, hiding the distribution's right-skewed shape
- [ ] **B.** `plt.hist()` ignores `np.random.lognormal` data unless `density=True` is set
- [ ] **C.** `bins=5` plots only the first 5 orders out of 500
- [ ] **D.** `plt.hist()` requires sorted input data to detect skewness

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** When a right-skewed dataset spans a wide range (due to a long right tail), very few bins create huge bin widths where 95%+ of values sit in the first bar, masking the true shape. Increasing bins (e.g., to `bins=30`) reveals the curve clearly.
- **Option B (Incorrect):** `plt.hist()` counts all values regardless of `density=True`.
- **Option C (Incorrect):** `bins=5` divides the value range into 5 intervals across all 500 points, not 5 data points.
- **Option D (Incorrect):** `plt.hist()` bins unsorted arrays accurately.

</details>

---

### 44. Question

You have only 3 data points `(x, y) = [(1, 10), (2, 12), (3, 11)]` and want to present them to a leadership team. Why does `Pre-Notes.md` advise against using a scatter plot here?

- [ ] **A.** `plt.scatter()` throws a `ValueError` when fewer than 5 points are passed
- [ ] **B.** With only 3 points, there is not enough data to reliably see a relationship or pattern — a simple table or bar chart is clearer
- [ ] **C.** Scatter plots require categorical x-values when sample size is under 10
- [ ] **D.** Matplotlib automatically converts 3-point scatter plots into pie charts

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `plt.scatter()` technically executes with 3 points without raising an error.
- **Option B (Correct):** `Pre-Notes.md` explicitly lists "Scatter with only 3 points" as a common mistake because 3 points cannot establish a meaningful statistical trend; a table or bar chart communicates those 3 values more clearly.
- **Option C (Incorrect):** Scatter plots are always for numeric variables, regardless of sample size.
- **Option D (Incorrect):** Matplotlib never auto-converts chart types.

</details>

---

### 45. Question

Which scenarios justify choosing Plotly over Matplotlib? Select all that apply.

- [ ] **A.** Building an interactive sales exploration notebook where stakeholders want to hover over bars to inspect exact numbers
- [ ] **B.** Embedding a chart in a web dashboard where users need to zoom into specific months and toggle North vs. South series on/off
- [ ] **C.** Producing a print-ready static PDF report where zero web interactivity is possible
- [ ] **D.** Exploring a scatter plot with an interactive OLS trendline and tooltip readouts

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Plotly's hover tooltips provide exact numeric readouts interactively without cluttering bars with text annotations.
- **Option B (Correct):** HTML embeddability, zooming, and legend toggling are core Plotly strengths for dashboards.
- **Option C (Incorrect):** Static reports, slides, and print publications are explicitly listed as Matplotlib's primary strength.
- **Option D (Correct):** `px.scatter(..., trendline="ols")` enables interactive exploration of relationships and exact point details.

</details>

---

### 46. Question

An analyst runs `plt.hist(order_sizes, bins=30)` and then calls `plt.legend()` without passing `label=...` inside `plt.hist()`. What happens when the cell executes?

- [ ] **A.** Matplotlib prints a `UserWarning: No artists with labels found to put in legend` and renders the histogram without legend entries
- [ ] **B.** Matplotlib crashes with a `KeyError: 'label'` and refuses to display the histogram
- [ ] **C.** Matplotlib automatically names the legend entry `"order_sizes"`
- [ ] **D.** Matplotlib deletes the histogram bars and draws an empty box

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** As observed directly in `data_vis.ipynb` Cell 46, calling `plt.legend()` with no labeled artists triggers `UserWarning: No artists with labels found to put in legend` while still displaying the histogram figure.
- **Option B (Incorrect):** It emits a non-fatal `UserWarning`, not a `KeyError` crash.
- **Option C (Incorrect):** Matplotlib cannot infer Python variable names as legend labels automatically.
- **Option D (Incorrect):** The histogram bars still render normally.

</details>

---

### 47. Question

A student wants to compare `online` and `store` sales across `North` and `South` regions. They write `region_totals.plot(kind='bar', figsize=(7, 4))` instead of manual `i - width/2` offsets. What extra care must they take if they want horizontal gridlines, axis labels, and no clipped labels?

- [ ] **A.** They cannot customize a Pandas `.plot()` chart with Matplotlib functions and must switch back to manual `plt.bar()`
- [ ] **B.** They can immediately call `plt.xlabel(...)`, `plt.ylabel(...)`, `plt.legend()`, `plt.grid(axis='y', alpha=1)`, `plt.tight_layout()`, and `plt.show()` right after `region_totals.plot(...)`
- [ ] **C.** They must pass `tight_layout=True` inside `pd.DataFrame()` before grouping
- [ ] **D.** They must wrap `region_totals.plot()` inside `px.bar()`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Pandas `.plot()` uses Matplotlib under the hood, so all `plt.*` customization calls work seamlessly afterward.
- **Option B (Correct):** As shown in `Notes.md` and `data_vis.ipynb` Cell 26, calling `plt.xlabel()`, `plt.ylabel()`, `plt.legend()`, `plt.grid()`, `plt.tight_layout()`, and `plt.show()` after `.plot(kind='bar')` customizes the active Matplotlib figure directly.
- **Option C (Incorrect):** `pd.DataFrame()` constructs tabular data and has no `tight_layout` parameter.
- **Option D (Incorrect):** `px.bar()` is Plotly Express and does not wrap a Matplotlib Pandas plot call.

</details>

---

### 48. Question

Why does a chart with long x-axis labels or a large `plt.suptitle()` sometimes look fine when `plt.tight_layout()` is commented out in one notebook cell, yet clip badly in another chart?

- [ ] **A.** `plt.tight_layout()` only runs on Tuesdays unless `dpi=150` is passed
- [ ] **B.** Default figure margins happen to fit simple single-panel charts, whereas multi-subplot grids, rotated ticks, or long titles exceed default margins and clip without `plt.tight_layout()`
- [ ] **C.** `plt.tight_layout()` deletes long axis labels so they never overlap
- [ ] **D.** `plt.show()` disables clipping in Colab but causes clipping in Jupyter

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Layout computation is purely geometric based on figure elements, not environment or date conditions.
- **Option B (Correct):** `Notes.md` specifically warns not to assume `tight_layout()` is optional just because a simple chart looked fine without it; complex figures with subplots or long labels will clip without it.
- **Option C (Incorrect):** `plt.tight_layout()` adjusts subplot padding and margins rather than deleting text.
- **Option D (Incorrect):** Clipping depends on figure geometry and text dimensions, not Colab vs. Jupyter differences.

</details>

---

### 49. Question

You want to compare `online` and `store` monthly sales in a report where the maximum value is `175`, but someone sets `plt.yticks([0, 5000, 10000, 15000, 20000])` on a `(4, 4)` figure. What misleading visual effect does this produce?

- [ ] **A.** It makes the growing sales lines look completely flat along the very bottom of the chart, hiding real growth
- [ ] **B.** It stretches the lines vertically so a 10-unit change looks like a 10,000-unit spike
- [ ] **C.** It causes Matplotlib to multiply all values in `sales_df` by 1,000
- [ ] **D.** It changes the chart from a line plot into a scatter plot

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Setting y-ticks up to `20000` when actual values lie between `80` and `175` forces the y-axis scale to span 0–20,000, squashing the lines flat near zero and concealing growth (the opposite exaggeration trick shown in `data_vis.ipynb` Cell 28).
- **Option B (Incorrect):** Expanding the y-scale to `20000` compresses rather than stretches small fluctuations.
- **Option C (Incorrect):** `plt.yticks()` changes axis ticks and limits only; underlying DataFrame values remain unchanged.
- **Option D (Incorrect):** Tick settings never alter plot geometry type.

</details>

---

### 50. Question

Which design choice fixes the readability problem of a chart containing 10 colored line series where viewers cannot tell which series matters?

- [ ] **A.** Make all 10 lines `linewidth=10` and add 10 different star markers
- [ ] **B.** Highlight the one key focus series in a bold color and mute the remaining series in grey
- [ ] **C.** Remove the legend and all axis labels so only the colored lines remain
- [ ] **D.** Convert the 10-line chart into a 3D pie chart

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Thick lines and noisy markers worsen visual clutter when many series overlap.
- **Option B (Correct):** `Pre-Notes.md` explicitly recommends fixing "Too many colours" by highlighting one focal series and greying out the rest so the eye immediately tracks the insight.
- **Option C (Incorrect):** Removing legends and labels destroys chart interpretability.
- **Option D (Incorrect):** A 3D pie chart loses time-series structure and distorts angle perception.

</details>

---
### 51. Question

In `data_vis.ipynb`, an analyst first writes `np.random.seed(999999999)` before calling `np.random.lognormal(mean=3.5, sigma=0.8, size=500)`. Why is setting a seed helpful in data visualization workflows?

- [ ] **A.** It forces the log-normal distribution to become symmetric around zero
- [ ] **B.** It freezes the pseudo-random number generator so the exact same 500 synthetic values and histogram are reproduced on every re-run
- [ ] **C.** It increases the rendering resolution of `plt.hist()` from 72 DPI to 300 DPI
- [ ] **D.** It prevents `plt.hist()` from emitting legend warnings

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Setting a random seed affects reproducibility only, never the mathematical skewness of a log-normal draw.
- **Option B (Correct):** As explained in `Notes.md` and `video_summary.md`, `np.random.seed(...)` makes random sample generation deterministic so examples, charts, and debugging produce identical numbers each run.
- **Option C (Incorrect):** DPI is controlled by `plt.savefig(..., dpi=...)` or `plt.figure(dpi=...)`, not NumPy's random seed.
- **Option D (Incorrect):** Legend warnings depend on `label=` arguments passed to artists, not on random seeds.

</details>

---

### 52. Question

When reading a grouped scatter plot of `study_df` (`hours_studied` vs. `exam_score` grouped by `subject`), which conclusions match the notebook's data and `Notes.md`? Select all that apply.

- [ ] **A.** Higher `hours_studied` generally corresponds with higher `exam_score` across all three subjects
- [ ] **B.** Grouping by `subject` and plotting each group in a loop gives `Chemistry`, `Math`, and `Physics` distinct colors automatically
- [ ] **C.** Plotting all 15 points in a single `plt.scatter(study_df["hours_studied"], study_df["exam_score"])` call without grouping or `c=` would display all points in the same color without subject labels
- [ ] **D.** Math scores sit strictly higher than Chemistry scores in `study_df`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Across `study_df`, hours range from `1–3` (`Math`, scores `42–58`), `4–6` (`Physics`, scores `60–72`), and `7–10` (`Chemistry`, scores `78–95`), showing a strong positive relationship.
- **Option B (Correct):** Iterating `for subject, group in study_df.groupby("subject"):` calls `plt.scatter()` three times, advancing Matplotlib's color cycle once per subject.
- **Option C (Correct):** A single `plt.scatter()` call without grouping or color mapping draws one uniform-colored collection with no per-subject legend entries.
- **Option D (Incorrect):** In `study_df`, `Math` scores (`42–58`) are the lowest, `Physics` (`60–72`) are in the middle, and `Chemistry` (`78–95`) are the highest.

</details>

---

### 53. Question

An analyst wants to compare monthly `online` sales across `North` and `South` interactively in Plotly Express, with custom readable axis labels `"Units Sold"` and `"Month"`. Which `px.bar()` parameter accomplishes the label renaming?

- [ ] **A.** `axis_names={"online": "Units Sold", "month": "Month"}`
- [ ] **B.** `labels={"online": "Units Sold", "month": "Month"}`
- [ ] **C.** `xlabel="Month", ylabel="Units Sold"`
- [ ] **D.** `xticks={"online": "Units Sold"}`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `axis_names` is not a valid `plotly.express.bar()` keyword argument.
- **Option B (Correct):** As used in both `Pre-Notes.md` and `data_vis.ipynb` Cell 49, `px.bar(..., labels={"online": "Units Sold", "month": "Month"})` maps raw column names to clean display labels on axes and hover tooltips.
- **Option C (Incorrect):** `xlabel` and `ylabel` are Matplotlib pyplot functions, not `px.bar()` keyword arguments.
- **Option D (Incorrect):** `xticks` is Matplotlib syntax and does not rename Plotly column labels.

</details>

---

### 54. Question

In `Pre-Notes.md`, a colleague uses `plt.bar(["Mon", "Tue", "Wed"], [120, 135, 150])` and compares the average of 3 days against an industry benchmark computed over 3,000 days without mentioning sample size. Which honest-chart fix addresses this gap?

- [ ] **A.** Start the y-axis at 100 instead of 0
- [ ] **B.** Add the sample size (`n=3` vs `n=3,000`) in the chart subtitle or annotation
- [ ] **C.** Convert the bar chart into a 3D pie chart
- [ ] **D.** Increase `linewidth` from 2 to 10

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Truncating the y-axis introduces another distortion rather than clarifying sample size.
- **Option B (Correct):** `Pre-Notes.md` explicitly recommends adding `n=` in the subtitle whenever comparing averages computed from vastly different sample sizes (`3` vs. `3,000`).
- **Option C (Incorrect):** A 3D pie chart introduces angle distortion and fails to convey sample size.
- **Option D (Incorrect):** `linewidth` applies to line plots and does not communicate sample size.

</details>

---

### 55. Question

Which mistakes occur when applying `plt.savefig("online_sales.png", dpi=150, bbox_inches='tight')` in a notebook or script? Select all that apply.

- [ ] **A.** Calling `plt.show()` *before* `plt.savefig(...)` often writes an empty white image because `plt.show()` clears the current figure
- [ ] **B.** Omitting `bbox_inches='tight'` when long axis labels extend near the margin can clip text in the saved PNG
- [ ] **C.** Omitting `plt.close()` across hundreds of loop iterations leaves figures open in memory
- [ ] **D.** Passing `dpi=150` prevents Matplotlib from saving `.png` files unless `format='jpg'` is also specified

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `plt.savefig()` must run before `plt.show()` (as in `data_vis.ipynb` Cell 35) so the rendered figure is still active when written to disk.
- **Option B (Correct):** `bbox_inches='tight'` expands or trims the bounding box to keep all labels and titles intact.
- **Option C (Correct):** `plt.close()` releases figure memory after saving.
- **Option D (Incorrect):** Matplotlib infers PNG format directly from the `.png` filename extension and supports `dpi=150` natively.

</details>

---

### 56. Question

A data team wants to visualize four distinct views on a single screen: (1) monthly trend, (2) category comparison, (3) price-vs-units relationship, and (4) score distribution. Which subplot grid configuration and `axes` indexing pattern fits `Pre-Notes.md`?

- [ ] **A.** `fig, axes = plt.subplots(2, 2, figsize=(12, 9))` accessed via `axes[0, 0]`, `axes[0, 1]`, `axes[1, 0]`, `axes[1, 1]`
- [ ] **B.** `fig, axes = plt.subplots(4, 1)` accessed via `axes[0, 0]` through `axes[3, 0]`
- [ ] **C.** `fig, axes = plt.subplots(2, 2)` accessed via `axes[0]` through `axes[3]` directly without flattening
- [ ] **D.** Calling `plt.figure()` four times without `plt.subplots()`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** As implemented in `Pre-Notes.md` Section G, `plt.subplots(2, 2, figsize=(12, 9))` creates a `2 × 2` 2D grid indexed `[row, col]`.
- **Option B (Incorrect):** A `(4, 1)` grid returns a 1D `axes` array of length 4, so 2D indexing `axes[0, 0]` raises an `IndexError`.
- **Option C (Incorrect):** On a `2 × 2` array, `axes[0]` returns the first *row* array of 2 axes, not a single `Axes` object, so `axes[0].plot()` raises an `AttributeError`.
- **Option D (Incorrect):** Calling `plt.figure()` four times produces four separate figures instead of one unified multi-panel dashboard figure.

</details>

---

### 57. Question

What happens in `data_vis.ipynb` Cell 36 compared to Cell 35?

```python
# Cell 35
plt.figure(figsize=(8, 4))
plt.bar(sales_df["month"], sales_df["online"], color='#2E86AB')
plt.title("Online Sales — H1 2026")
plt.ylabel("Units Sold")
plt.tight_layout()
plt.savefig("online_sales.png", dpi=150, bbox_inches='tight')
plt.close()
print("Saved online_sales.png")

# Cell 36
plt.figure(figsize=(8, 4))
plt.bar(sales_df["month"], sales_df["online"], color='#2E86AB')
plt.title("Online Sales — H1 2026")
plt.ylabel("Units Sold")
plt.tight_layout()
print("Saved online_sales.png")
plt.show()
```

- [ ] **A.** Cell 35 saves the PNG to disk and closes the figure without displaying an inline chart; Cell 36 prints the message and displays the chart inline without calling `plt.savefig()`
- [ ] **B.** Both cells save `online_sales.png` to disk and display the chart inline
- [ ] **C.** Cell 35 crashes because `plt.close()` is called before `plt.show()`
- [ ] **D.** Cell 36 saves a higher-resolution PNG because `plt.show()` defaults to 300 DPI

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In Cell 35, `plt.savefig()` writes the file and `plt.close()` suppresses inline rendering (only `Saved online_sales.png` prints). In Cell 36, `plt.savefig()` is omitted, so it prints the text and renders `<Figure size 800x400 with 1 Axes>` inline via `plt.show()`.
- **Option B (Incorrect):** Cell 36 never calls `plt.savefig()`, and Cell 35 never calls `plt.show()`.
- **Option C (Incorrect):** `plt.close()` after `plt.savefig()` is valid and intentional for headless file export.
- **Option D (Incorrect):** `plt.show()` displays the figure in the notebook output; it does not save a file to disk.

</details>

---

### 58. Question

A stakeholder asks why a Plotly chart in `data_vis.ipynb` (`px.bar(sales_df, x="month", y="online", color="region", ...)`) uses `color_discrete_sequence=px.colors.qualitative.Set2`. What does that parameter do?

- [ ] **A.** It limits the bar chart to only 2 months (`Jan` and `Feb`)
- [ ] **B.** It applies a predefined qualitative color palette (`Set2`) to distinguish the discrete `region` categories (`North` and `South`)
- [ ] **C.** It draws a continuous color gradient bar next to the chart
- [ ] **D.** It sets the background fill color of the notebook cell to grey

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `Set2` is the name of a ColorBrewer qualitative palette, not a row limit of 2.
- **Option B (Correct):** `color_discrete_sequence` overrides Plotly's default discrete category colors with the chosen palette (`px.colors.qualitative.Set2`).
- **Option C (Incorrect):** Continuous color bars apply to `color_continuous_scale` on numeric color columns, whereas `region` is categorical.
- **Option D (Incorrect):** Background colors are controlled by `template` or `plot_bgcolor`/`paper_bgcolor`, not `color_discrete_sequence`.

</details>

---

### 59. Question

Which edge cases require care when plotting a line chart versus a bar chart? Select all that apply.

- [ ] **A.** Using a line chart for discrete categories (`North`, `South`, `East`) falsely implies interpolation between unrelated labels
- [ ] **B.** Using a bar chart for 365 daily timestamps creates unreadable slivers; a line chart is preferred
- [ ] **C.** Using `plt.xticks(x, labels)` is necessary after plotting grouped bars at numeric offsets so integer positions `0, 1, ...` display category names
- [ ] **D.** Bar charts should always start at the minimum data value (`min(y)`) rather than `0` so differences look larger

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Connecting unordered categories with lines suggests continuous progression where none exists.
- **Option B (Correct):** High-frequency time series (365 points) are best shown as continuous lines, not 365 adjacent bars.
- **Option C (Correct):** Manual grouped bars rely on numeric x-coordinates, so `plt.xticks(x, labels)` restores readable category labels.
- **Option D (Incorrect):** Starting bars at `min(y)` instead of `0` is a classic misleading truncation practice.

</details>

---

### 60. Question

In `Notes.md`, a student runs `plt.plot(months, online, color="#265...")` vs `plt.plot(months, online, color="steelblue")`. Which statements about Matplotlib color specification are true? Select all that apply.

- [ ] **A.** Named CSS/Matplotlib color strings like `'steelblue'` and `'coral'` are valid
- [ ] **B.** Hex color strings like `'#2E86AB'` and `'#E84855'` are valid when passed as strings
- [ ] **C.** Passing an invalid 3-character truncated hex string like `'#265...'` with literal dots raises a `ValueError`
- [ ] **D.** Hex color codes only work in `plt.bar()` and fail in `plt.plot()`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Matplotlib supports standard named color strings such as `'steelblue'` and `'coral'`.
- **Option B (Correct):** Standard 6-digit hex strings (`'#RRGGBB'`) are valid across Matplotlib plotting functions (`data_vis.ipynb` Cell 18 uses `'#2E86AB'` and `'#E84855'`).
- **Option C (Correct):** Matplotlib requires valid color formats (`#RGB`, `#RRGGBB`, `#RRGGBBAA`); literal ellipsis dots `'#265...'` are invalid and raise a `ValueError`.
- **Option D (Incorrect):** Hex codes work identically in `plt.plot()`, `plt.bar()`, `plt.scatter()`, and `plt.hist()`.

</details>

---

### 61. Question

When building a histogram of `order_sizes` (`size=500`), an analyst notices the sample mean is around `47.42` while `mean=3.5` was passed to `np.random.lognormal(mean=3.5, sigma=0.8, size=500)`. Which visualization insight should they expect on the histogram?

- [ ] **A.** A tall narrow spike centered at `3.5` with zero values above `10`
- [ ] **B.** A dense cluster of smaller orders on the left and a long right tail stretching toward several hundred rupees
- [ ] **C.** A perfectly symmetric bell curve centered at `47.42` extending equally into negative order values
- [ ] **D.** Exactly 30 equal-height bars because `bins=30` forces uniform counts

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Because `3.5` is the log-space mean, `exp(3.5) ≈ 33.1` is the median order value, and values extend far above `10`.
- **Option B (Correct):** A log-normal distribution with `σ = 0.8` is strictly positive and strongly right-skewed: most orders cluster at lower values while the right tail stretches into the hundreds.
- **Option C (Incorrect):** Log-normal values are strictly positive (`> 0`) and asymmetric (right-skewed), never symmetric into negative territory.
- **Option D (Incorrect):** `bins=30` sets 30 equal-*width* intervals, not equal *counts* per bar.

</details>

---

### 62. Question

Which scenario best calls for `plt.subplots(2, 1, figsize=(8, 8))` instead of calling `plt.plot()` twice on the same axes?

- [ ] **A.** Comparing `online` and `store` sales in the exact same units (`Units Sold`) across the same 6 months to see which channel leads
- [ ] **B.** Showing two charts with completely different chart types or vastly different y-axis scales (e.g., daily website visits vs. histogram of order values) stacked vertically in one figure
- [ ] **C.** Changing the color of a single line from blue to `#2E86AB`
- [ ] **D.** Saving one line chart at `dpi=150`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Two series sharing the same x-axis and y-units (`Units Sold`) are usually easier to compare directly on one shared set of axes with a legend.
- **Option B (Correct):** Subplots excel at placing distinct panels (different metrics, scales, or chart types) together in one unified figure without forcing incompatible scales onto one axis.
- **Option C (Incorrect):** Changing line color requires only `color='#2E86AB'` inside `plt.plot()`.
- **Option D (Incorrect):** Resolution is set via `plt.savefig(..., dpi=150)`, not by adding subplots.

</details>

---

### 63. Question

In `Pre-Notes.md`, what happens if you create a `1 × 2` subplot layout comparing an honest bar chart and a misleading bar chart of `[100, 102, 105]`?

```python
fig, axes = plt.subplots(1, 2, figsize=(10, 4))
values = [100, 102, 105]
axes[0].bar(["Jan", "Feb", "Mar"], values)
axes[0].set_ylim(90, 110)
axes[1].bar(["Jan", "Feb", "Mar"], values)
axes[1].set_ylim(0, 120)
```

What visual contrast is immediately apparent when viewing both panels side by side?

- [ ] **A.** `axes[0]` shows steep stair-step growth where `Mar` looks 50% taller than `Jan` above the baseline, whereas `axes[1]` shows all three bars nearly level at around 100
- [ ] **B.** `axes[0]` hides the `Jan` bar completely because `100` is below `90`
- [ ] **C.** `axes[1]` exaggerates the `5`-unit difference more than `axes[0]` because `120` is larger than `110`
- [ ] **D.** Both panels appear visually identical because Matplotlib ignores `set_ylim` on bar charts

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** On `axes[0]` (`ylim(90, 110)`), bar heights above baseline are `10`, `12`, and `15` (so `Mar` is 1.5× the visible height of `Jan`), whereas on `axes[1]` (`ylim(0, 120)`), heights are `100`, `102`, `105` — visibly almost flat.
- **Option B (Incorrect):** `100 > 90`, so `Jan` still renders with height `10` units above the `90` baseline.
- **Option C (Incorrect):** A larger y-range starting at `0` shows true proportions and reduces visual exaggeration, not increases it.
- **Option D (Incorrect):** `axes[k].set_ylim(...)` directly controls the vertical axis limits on bar charts.

</details>

---

### 64. Question

An analyst runs `for subject, group in study_df.groupby("subject"):` in Python. In what order does Pandas iterate over the groups in `data_vis.ipynb` Cell 40?

- [ ] **A.** `Math`, `Physics`, `Chemistry` (order of first appearance in `study_df`)
- [ ] **B.** `Chemistry`, `Math`, `Physics` (alphabetical order of the group keys)
- [ ] **C.** `Physics`, `Chemistry`, `Math` (reverse order of mean score)
- [ ] **D.** Random order on every execution

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** By default, `groupby(..., sort=True)` sorts group keys alphabetically rather than preserving first-appearance order.
- **Option B (Correct):** As seen in the exact stream output of `data_vis.ipynb` Cell 40, `groupby("subject")` prints `Chemistry` first, `Math` second, and `Physics` third.
- **Option C (Incorrect):** Groups are sorted alphabetically by key string (`C`, `M`, `P`), not by numeric mean score.
- **Option D (Incorrect):** Group iteration order is deterministic (`sort=True` by default).

</details>

---

### 65. Question

In `Notes.md`, the grouped scatter plot of `study_df` assigns default colors automatically in the loop. Because `groupby("subject")` yields `Chemistry`, then `Math`, then `Physics`, which color does `Math` receive in Matplotlib's default cycle (blue, orange, green)?

- [ ] **A.** Blue (1st cycle color)
- [ ] **B.** Orange (2nd cycle color)
- [ ] **C.** Green (3rd cycle color)
- [ ] **D.** Red (4th cycle color)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `Chemistry` is yielded first alphabetically, so `Chemistry` receives blue.
- **Option B (Correct):** As confirmed in `Notes.md` ("math scores (plotted in orange in the example)"), `Math` is the second group iterated (`Chemistry` -> `Math` -> `Physics`), so it receives Matplotlib's second default cycle color (orange).
- **Option C (Incorrect):** `Physics` is yielded third, so `Physics` receives green.
- **Option D (Incorrect):** Only three groups exist, so the fourth color (red) is not reached.

</details>

---

### 66. Question

Which statements accurately reflect `Plotly` installation and usage in a Colab or Jupyter notebook as shown in `data_vis.ipynb` and `Pre-Notes.md`? Select all that apply.

- [ ] **A.** `!pip install plotly` installs Plotly from inside a notebook code cell if it is not already installed
- [ ] **B.** `import plotly.express as px` is the standard alias for Plotly Express
- [ ] **C.** `px.line(df, x="month", y="sales", color="region", markers=True)` displays point markers on an interactive multi-region line chart
- [ ] **D.** Plotly charts require calling `plt.tight_layout()` before `fig.show()`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Cell 49 of `data_vis.ipynb` runs `!pip install plotly` before importing `plotly.express`.
- **Option B (Correct):** `import plotly.express as px` is the universal convention used in `Pre-Notes.md`, `Notes.md`, and `data_vis.ipynb`.
- **Option C (Correct):** `markers=True` enables vertex markers on `px.line()` traces (`Pre-Notes.md` Section E).
- **Option D (Incorrect):** `plt.tight_layout()` belongs to Matplotlib's `pyplot` state machine and has no effect on Plotly `go.Figure` objects.

</details>

---

### 67. Question

An analyst wants to visualize `sales_df` (6 months: `Jan` through `Jun`) with a figure size of `9` inches wide by `4` inches tall. At Matplotlib's default notebook resolution of `100` DPI, what pixel dimensions does `<Figure size ...>` report in the cell output?

- [ ] **A.** `90x40`
- [ ] **B.** `900x400`
- [ ] **C.** `400x900`
- [ ] **D.** `1350x600`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `9 × 10 = 90` assumes 10 DPI rather than Matplotlib's default 100 DPI.
- **Option B (Correct):** At Matplotlib's default `100` DPI, `figsize=(9, 4)` produces `9 × 100 = 900` pixels wide by `4 × 100 = 400` pixels tall (`<Figure size 900x400 with 1 Axes>` in `data_vis.ipynb` Cell 6).
- **Option C (Incorrect):** `400x900` swaps width and height.
- **Option D (Incorrect):** `1350x600` corresponds to `150` DPI (`9×150` by `4×150`), whereas inline `<Figure size ...>` uses default 100 DPI.

</details>

---

### 68. Question

You run `fig, axes = plt.subplots(2, 5, figsize=(12, 4))` as in `data_vis.ipynb` Cell 29. How many total `Axes` subplot panels are created inside `fig`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `10`

#### Explanations:
A `2 × 5` grid has `2` rows and `5` columns, creating `2 × 5 = 10` individual `Axes` panels (`<Figure size 1200x400 with 10 Axes>`).

</details>

---

### 69. Question

When building a grouped bar chart in `data_vis.ipynb` Cell 24 with `width = 0.5` and `x = range(len(region_totals.index))` (2 regions: `North` at `0`, `South` at `1`), what is the exact x-coordinate center of the `store` bar for `South` (`i = 1`)? (Enter a number rounded to 2 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `1.25`

#### Explanations:
In Cell 24, `store` bars are placed at `i + width / 2`. For `South` (`i = 1`) and `width = 0.5`, the center is `1 + 0.5 / 2 = 1 + 0.25 = 1.25`.

</details>

---

### 70. Question

In `video_summary.md`, a manual grouped bar example uses `width = 0.35` with `i - width/2` for the first series and `i + width/2` for the second series. What is the exact distance between the center of the first bar and the center of the second bar at the same category `i`?

- [ ] **A.** `0.175`
- [ ] **B.** `0.35`
- [ ] **C.** `0.70`
- [ ] **D.** `1.00`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `0.175` is half of the bar width (`width/2`), which is the offset of each bar from center `i`, not the distance between the two bar centers.
- **Option B (Correct):** `(i + width/2) - (i - width/2) = width = 0.35`, meaning the two bars touch edge-to-edge without overlapping or leaving a gap between them.
- **Option C (Incorrect):** `0.70` is `2 × width`, which would leave an entire bar-width gap between the two bars.
- **Option D (Incorrect):** `1.00` is the distance between adjacent category centers (`i` and `i + 1`), not between paired bars in one category.

</details>

---

### 71. Question

Trace the execution of `data_vis.ipynb` Cell 9:

```python
plt.figure(figsize=(9, 4))
plt.plot(sales_df["month"], sales_df["online"])
plt.show()
plt.plot(sales_df["month"], sales_df["store"])
```

Which statements accurately describe the notebook output produced by Cell 9? Select all that apply.

- [ ] **A.** Two separate figures are produced: the first has size `900x400` and the second has default size `640x480`
- [ ] **B.** The second `plt.plot(...)` call returns a list containing a `Line2D` object (`[<matplotlib.lines.Line2D at ...>]`) as cell output because there is no `plt.show()` after it
- [ ] **C.** Both `online` and `store` appear overlaid on the same `900x400` axes
- [ ] **D.** `plt.show()` in line 3 suppresses the second `plt.plot()` so no second chart is rendered

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** Cell 9 outputs `<Figure size 900x400 with 1 Axes>` for `online`, and then `<Figure size 640x480 with 1 Axes>` for `store` because `plt.show()` ended the first figure.
- **Option B (Correct):** Because `plt.plot(...)` is the last expression in the cell without `plt.show()` or a semicolon, IPython displays its return value `[<matplotlib.lines.Line2D at ...>]` along with the rendered figure.
- **Option C (Incorrect):** Calling `plt.show()` between the two `plt.plot()` calls separates them into two different figures.
- **Option D (Incorrect):** Jupyter still auto-renders open figures at the end of a cell even without a trailing `plt.show()`.

</details>

---

### 72. Question

Examine `data_vis.ipynb` Cell 22 and Cell 23:

```python
sales_df = pd.DataFrame({
    "month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
    "online":  [120, 135, 150, 142, 160, 175],
    "store":   [80,  90,  95,  88,  100, 110],
    "region":  ["North", "North", "South", "South", "North", "South"]
})
region_totals = sales_df.groupby("region")[['online', 'store']].sum()
region_totals
```

What exact table values are produced for `region_totals`?

- [ ] **A.** `North: online=415, store=270`; `South: online=467, store=293`
- [ ] **B.** `North: online=467, store=293`; `South: online=415, store=270`
- [ ] **C.** `North: online=405, store=265`; `South: online=477, store=298`
- [ ] **D.** `North: online=255, store=170`; `South: online=292, store=183`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `North` rows are Jan (`120, 80`), Feb (`135, 90`), May (`160, 100`) -> `online = 120+135+160 = 415`, `store = 80+90+100 = 270`. `South` rows are Mar (`150, 95`), Apr (`142, 88`), Jun (`175, 110`) -> `online = 150+142+175 = 467`, `store = 95+88+110 = 293`.
- **Option B (Incorrect):** This swaps the `North` and `South` totals.
- **Option C (Incorrect):** Arithmetic error (does not match the row sums of `sales_df`).
- **Option D (Incorrect):** Sums only 2 months per region instead of all 3 months (`May` for North and `Jun` for South were omitted).

</details>

---

### 73. Question

Look at `data_vis.ipynb` Cell 30 through Cell 33:

```python
a, b = plt.subplots(1, 2, figsize=(12, 4))
```

What do `a`, `b`, and `b[0]` evaluate to when inspected in subsequent cells?

- [ ] **A.** `a` is the `Axes` array, `b` is the `Figure`, and `b[0]` raises a `TypeError`
- [ ] **B.** `a` is `<Figure size 1200x400 with 2 Axes>`, `b` is `array([<Axes: >, <Axes: >], dtype=object)`, and `b[0]` is `<Axes: >`
- [ ] **C.** `a` is `<Figure size 640x480 with 1 Axes>`, `b` is a Python `list` of length 1, and `b[0]` is a `Line2D` object
- [ ] **D.** `a` is `1` and `b` is `2`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `plt.subplots()` always returns `(fig, axes)` in that order (`Figure` first, `Axes` second).
- **Option B (Correct):** As verified in Cells 31–33 of `data_vis.ipynb`, `a` holds `<Figure size 1200x400 with 2 Axes>`, `b` holds the 1D NumPy object array `array([<Axes: >, <Axes: >], dtype=object)`, and `b[0]` indexes the first `<Axes: >`.
- **Option C (Incorrect):** `figsize=(12, 4)` creates a `1200x400` figure with 2 axes, and `b` is a NumPy `ndarray` of length 2.
- **Option D (Incorrect):** `plt.subplots()` returns visualization objects, not the row/column integers passed in.

</details>

---

### 74. Question

In `data_vis.ipynb` Cell 14 vs Cell 17, both cells produce a legend with `online` and `store` in the upper left. Why is Cell 17's pattern preferred?

```python
# Cell 14
plt.plot(sales_df["month"], sales_df["online"])
plt.plot(sales_df["month"], sales_df["store"])
plt.legend(["online", "store"], loc='upper left')

# Cell 17
plt.plot(sales_df["month"], sales_df["online"], marker='o', label='online')
plt.plot(sales_df["month"], sales_df["store"], marker='*', label='store')
plt.legend(loc='upper left')
```

- [ ] **A.** Cell 14 raises a `SyntaxError` in Matplotlib 3.x
- [ ] **B.** In Cell 17, each `label=` is bound directly to its `plt.plot()` call, preventing accidental label-to-line mismatches if the plotting order is swapped
- [ ] **C.** Cell 17 automatically enables Plotly interactive hover tooltips
- [ ] **D.** Cell 14 cannot display a legend when `loc='upper left'` is passed

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Cell 14 executes cleanly without a `SyntaxError`.
- **Option B (Correct):** Binding `label='online'` and `label='store'` inside each `plt.plot()` ensures labels always follow their lines even if lines are reordered or a third line is inserted.
- **Option C (Incorrect):** Both cells are static Matplotlib plots.
- **Option D (Incorrect):** `loc='upper left'` works identically in both Cell 14 and Cell 17.

</details>

---

### 75. Question

Consider `data_vis.ipynb` Cell 10 vs Cell 11:

```python
# Cell 10
plt.figure(figsize=(9, 4))
plt.plot(sales_df["month"], sales_df["online"])
plt.plot(sales_df["month"], sales_df["store"])

# Cell 11
plt.figure(figsize=(9, 4))
plt.plot(sales_df["month"], sales_df["online"])
plt.plot(sales_df["month"], sales_df["store"])
plt.show()
```

What extra output appears in Cell 10 that is suppressed in Cell 11?

- [ ] **A.** `[<matplotlib.lines.Line2D at ...>]` printed above the `<Figure size 900x400 with 1 Axes>` display
- [ ] **B.** A `UserWarning` about missing legend labels
- [ ] **C.** Two separate figures instead of one combined figure
- [ ] **D.** The raw `sales_df` DataFrame table

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In Cell 10, the final statement `plt.plot(...)` returns a list `[<matplotlib.lines.Line2D at ...>]`, which Jupyter prints as the cell's execution result; adding `plt.show()` in Cell 11 returns `None` and displays only the figure cleanly.
- **Option B (Incorrect):** Neither cell calls `plt.legend()`, so no legend warning occurs.
- **Option C (Incorrect):** Both cells create one `900x400` figure with both lines on the same axes.
- **Option D (Incorrect):** `plt.plot()` does not print the DataFrame table.

</details>

---
### 76. Question

Inspect the following code from `data_vis.ipynb` Cell 18 and Cell 19:

```python
plt.figure(figsize=(9, 4))
plt.plot(sales_df["month"], sales_df["online"], marker='o', label='online', color='#2E86AB', linewidth=2)
plt.plot(sales_df["month"], sales_df["store"],  marker='*', label='store',  color='#E84855', linewidth=2)
plt.title("Sales by channel -H1 2026", fontsize=14)
plt.xlabel("Month")
plt.ylabel("Units Sold")
plt.legend(loc='upper left')
plt.grid(axis='y', alpha=1)
plt.tight_layout()
plt.show()
```

Which statements accurately describe the rendered figure? Select all that apply.

- [ ] **A.** The `online` series is drawn in `#2E86AB` (blue-teal) with circular `'o'` markers
- [ ] **B.** The `store` series is drawn in `#E84855` (coral-red) with star `'*'` markers
- [ ] **C.** Solid horizontal gridlines (`alpha=1`, `axis='y'`) are drawn without vertical gridlines
- [ ] **D.** The figure output size is `640x480` pixels at default 100 DPI

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `label='online'` uses `color='#2E86AB'` and `marker='o'`.
- **Option B (Correct):** `label='store'` uses `color='#E84855'` and `marker='*'`.
- **Option C (Correct):** `plt.grid(axis='y', alpha=1)` enables opaque horizontal gridlines along the y-axis only.
- **Option D (Incorrect):** `figsize=(9, 4)` at 100 DPI yields `900x400`, not `640x480`.

</details>

---

### 77. Question

A developer writes the following subplot code and gets an `AttributeError: 'numpy.ndarray' object has no attribute 'bar'`. Why did the error occur?

```python
fig, axes = plt.subplots(2, 2, figsize=(12, 9))
axes[0].bar(["A", "B"], [40, 65])
```

- [ ] **A.** `plt.subplots(2, 2)` returns a 2D array of shape `(2, 2)`, so `axes[0]` is a 1D row array of two `Axes` rather than a single `Axes` object; it must be indexed as `axes[0, 0]` or `axes[0, 1]`
- [ ] **B.** `plt.subplots()` does not support `.bar()` on any axis object
- [ ] **C.** `figsize=(12, 9)` is too large for a `2 × 2` grid
- [ ] **D.** `axes` is indexed starting at `1` (`axes[1]`), not `0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** For any grid where both `nrows > 1` and `ncols > 1`, `axes` is a 2D NumPy `ndarray`. Indexing only one dimension (`axes[0]`) returns a row of two `Axes` objects, which lacks `.bar()`; two indices (`axes[0, 0]`) are required.
- **Option B (Incorrect):** Individual `Axes` objects fully support `.bar()`, `.plot()`, `.scatter()`, and `.hist()`.
- **Option C (Incorrect):** `figsize=(12, 9)` is valid and matches `Pre-Notes.md` Section G.
- **Option D (Incorrect):** Python and NumPy arrays are 0-indexed (`0` and `1`), not 1-indexed.

</details>

---

### 78. Question

What output does `data_vis.ipynb` Cell 29 produce when executed as a standalone statement?

```python
plt.subplots(2, 5, figsize=(12, 4))
```

- [ ] **A.** A single `<Axes: >` object and a `200x500` figure
- [ ] **B.** A tuple containing `<Figure size 1200x400 with 10 Axes>` and a `2 × 5` NumPy array (`dtype=object`) of 10 `<Axes: >` objects, plus the rendered figure
- [ ] **C.** A `ValueError` because 5 columns cannot fit in a `12`-inch width
- [ ] **D.** A Pandas DataFrame with 2 rows and 5 columns

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `2 × 5` produces 10 axes and `figsize=(12, 4)` produces `1200x400` pixels at 100 DPI.
- **Option B (Correct):** As seen in `data_vis.ipynb` Cell 29, `plt.subplots(2, 5, figsize=(12, 4))` returns `(fig, axes)` where `fig` is `<Figure size 1200x400 with 10 Axes>` and `axes` is a `(2, 5)` `ndarray` of `<Axes: >` objects.
- **Option C (Incorrect):** Matplotlib scales subplot widths automatically to fit 5 columns into 12 inches without error.
- **Option D (Incorrect):** `plt.subplots()` creates Matplotlib `Figure` and `Axes` objects, not DataFrames.

</details>

---

### 79. Question

Examine this buggy snippet where a student tries to plot `online` and `store` side by side by region:

```python
region_totals = sales_df.groupby("region")[["online", "store"]].sum()
x = range(len(region_totals.index))
width = 0.5
plt.bar([i - width/2 for i in x], region_totals["online"], width=width, label="online")
plt.bar([i + width/2 for i in x], region_totals["store"],  width=width, label="store")
plt.legend()
plt.show()
```

What visual bug appears on the x-axis of the resulting chart?

- [ ] **A.** The bars for `online` and `store` overlap completely at `x = 0` and `x = 1`
- [ ] **B.** The x-axis displays numeric ticks (such as `-0.25, 0.0, 0.25, ...` or integers) instead of `"North"` and `"South"` because `plt.xticks(x, region_totals.index)` was omitted
- [ ] **C.** The `store` bars disappear completely because `i + width/2` is negative
- [ ] **D.** `plt.legend()` throws a `UserWarning` because `label=` was omitted

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** The offsets `i - width/2` and `i + width/2` prevent bar overlap.
- **Option B (Correct):** Because numeric positions `x` were passed to `plt.bar()` without calling `plt.xticks(x, region_totals.index)`, Matplotlib labels the x-axis numerically rather than showing `"North"` and `"South"`.
- **Option C (Incorrect):** For `x = [0, 1]` and `width = 0.5`, `i + width/2` produces positive values `0.25` and `1.25`.
- **Option D (Incorrect):** Both `plt.bar()` calls provide `label="online"` and `label="store"`, so `plt.legend()` works without warning.

</details>

---

### 80. Question

In `data_vis.ipynb` Cell 46, what caused the `UserWarning` shown in the cell stream output?

```python
plt.figure(figsize=(8, 4))
plt.hist(order_sizes, bins=30, color='steelblue', edgecolor='white', alpha=0.85)
plt.title("Order Size Distribution (right-skewed)")
plt.xlabel("Order Value (₹)")
plt.ylabel("Number of Orders")
plt.legend()
plt.tight_layout()
plt.show()
```

- [ ] **A.** `edgecolor='white'` is not supported by `plt.hist()`
- [ ] **B.** `plt.legend()` was called without any `label=...` argument on `plt.hist()`
- [ ] **C.** `bins=30` exceeds the number of rows in `order_sizes`
- [ ] **D.** Using the rupee symbol `(₹)` in `plt.xlabel()` raises a `UserWarning`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `edgecolor='white'` is valid in `plt.hist()` and cleanly separates adjacent bars.
- **Option B (Correct):** The exact stream output in Cell 46 states `UserWarning: No artists with labels found to put in legend.` because `plt.legend()` was invoked without `label=...` in `plt.hist()`.
- **Option C (Incorrect):** `order_sizes` has `size=500`, far larger than `30` bins.
- **Option D (Incorrect):** The warning explicitly refers to missing legend artist labels, not the currency character.

</details>

---

### 81. Question

Consider the following code from `data_vis.ipynb` Cell 38–40:

```python
study_df = pd.DataFrame({
    "hours_studied": [1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 7, 8, 8, 9, 10],
    "exam_score":    [42, 48, 50, 55, 58, 60, 62, 65, 68, 72, 78, 82, 85, 90, 95],
    "subject":       ["Math"]*5 + ["Physics"]*5 + ["Chemistry"]*5
})
for subject, group in study_df.groupby("subject"):
    print(subject, len(group))
```

What exact output does that loop print?

- [ ] **A.** `Math 5`, `Physics 5`, `Chemistry 5`
- [ ] **B.** `Chemistry 5`, `Math 5`, `Physics 5`
- [ ] **C.** `Physics 5`, `Math 5`, `Chemistry 5`
- [ ] **D.** `Chemistry 15`, `Math 15`, `Physics 15`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `groupby()` sorts group keys alphabetically by default (`Chemistry`, `Math`, `Physics`), not by appearance order (`Math`, `Physics`, `Chemistry`).
- **Option B (Correct):** Alphabetical sorting yields `Chemistry`, `Math`, `Physics`, each having `5` rows (`["..."]*5`).
- **Option C (Incorrect):** `Physics` comes last alphabetically (`C` < `M` < `P`).
- **Option D (Incorrect):** Total rows in `study_df` is 15, split into 5 rows per subject.

</details>

---

### 82. Question

Look at `data_vis.ipynb` Cell 43–45:

```python
import numpy as np
np.random.seed(999999999)
order_sizes = np.random.lognormal(mean=3.5, sigma=0.8, size=500)
```

Which statements about `order_sizes` are true? Select all that apply.

- [ ] **A.** `order_sizes` is a 1D NumPy `ndarray` of length `500`
- [ ] **B.** Every element in `order_sizes` is strictly greater than `0`
- [ ] **C.** Re-running `np.random.seed(999999999)` followed by the exact same `np.random.lognormal(...)` call produces identical numbers
- [ ] **D.** `order_sizes.mean()` equals `3.5`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `size=500` produces a 1D NumPy array of 500 floats.
- **Option B (Correct):** Because `lognormal` exponentiates normal draws (`e^X`), all generated values are strictly positive (`min ≈ 3.01` for seed `999999999`).
- **Option C (Correct):** Calling `np.random.seed(999999999)` resets the legacy RNG state deterministically.
- **Option D (Incorrect):** `3.5` is the mean of `ln(order_sizes)`, so `order_sizes.mean()` is approximately `47.42`, not `3.5`.

</details>

---

### 83. Question

In `Pre-Notes.md` Section E, an analyst creates an interactive scatter plot with `px.scatter(...)`. Which keyword argument must be fixed in the broken code below so that axis labels and hover tooltips read `"Hours Studied"` and `"Exam Score (%)"`?

```python
fig = px.scatter(
    scatter_df,
    x="hours",
    y="score",
    trendline="ols",
    title="Study Hours vs Exam Score",
    names={"hours": "Hours Studied", "score": "Exam Score (%)"}
)
fig.show()
```

- [ ] **A.** Replace `names=...` with `labels={"hours": "Hours Studied", "score": "Exam Score (%)"}`
- [ ] **B.** Replace `trendline="ols"` with `labels="ols"`
- [ ] **C.** Replace `px.scatter` with `plt.scatter`
- [ ] **D.** Replace `x="hours"` with `xlabel="Hours Studied"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `plotly.express` functions use `labels={col_name: display_label}` (not `names=`) to customize axis titles and hover names.
- **Option B (Incorrect):** `trendline="ols"` is valid and adds the OLS regression line; replacing it breaks the trendline.
- **Option C (Incorrect):** `plt.scatter` is Matplotlib and does not support `DataFrame` string column names or `trendline="ols"`.
- **Option D (Incorrect):** `x` must specify the DataFrame column name `"hours"`, and `xlabel` is not a valid `px.scatter` keyword.

</details>

---

### 84. Question

What happens when you execute `data_vis.ipynb` Cell 7?

```python
plt.figure(figsize=(9, 4))
plt.plot(sales_df["month"], sales_df["online"])
plt.show()
plt.plot(sales_df["month"], sales_df["store"])
plt.show()
```

- [ ] **A.** Two separate figures are rendered: first `<Figure size 900x400 with 1 Axes>` showing `online`, then `<Figure size 640x480 with 1 Axes>` showing `store`
- [ ] **B.** One `<Figure size 900x400 with 1 Axes>` is rendered showing both `online` and `store`
- [ ] **C.** Two identical `<Figure size 900x400 with 1 Axes>` figures are rendered
- [ ] **D.** Only `store` is rendered because the second `plt.show()` overwrites the first

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** As recorded in Cell 7's exact cell output, the first `plt.show()` outputs `<Figure size 900x400 with 1 Axes>`, and the second `plt.plot` + `plt.show()` creates a new default-sized `<Figure size 640x480 with 1 Axes>`.
- **Option B (Incorrect):** Calling `plt.show()` closes the first figure before `store` is plotted.
- **Option C (Incorrect):** `figsize=(9, 4)` applies only to the first figure; the second uses Matplotlib's default `(6.4, 4.8)`.
- **Option D (Incorrect):** Notebook cells display outputs from both `plt.show()` calls sequentially.

</details>

---

### 85. Question

Compare Cell 7 and Cell 8 in `data_vis.ipynb`. What change in Cell 8 ensures the second chart (`store`) also renders at `900x400` instead of `640x480`?

```python
# Cell 8
plt.figure(figsize=(9, 4))
plt.plot(sales_df["month"], sales_df["online"])
plt.show()
plt.figure(figsize=(9, 4))
plt.plot(sales_df["month"], sales_df["store"])
plt.show()
```

- [ ] **A.** Calling `plt.figure(figsize=(9, 4))` a second time before plotting `store`
- [ ] **B.** Removing `plt.show()` at the end of the cell
- [ ] **C.** Adding `dpi=900` inside `plt.plot()`
- [ ] **D.** Passing `figsize=(9, 4)` inside `plt.show(figsize=(9, 4))`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Calling `plt.figure(figsize=(9, 4))` before the second `plt.plot()` explicitly sets the second figure's dimensions to `(9, 4)` (`900x400`).
- **Option B (Incorrect):** Removing the second `plt.show()` does not change the second figure's dimensions from `(640x480)`.
- **Option C (Incorrect):** `plt.plot()` has no `dpi` parameter.
- **Option D (Incorrect):** `plt.show()` does not accept a `figsize` parameter.

</details>

---

### 86. Question

```python
region_totals = sales_df.groupby("region")[['online', 'store']].sum()
x = range(len(region_totals.index))
width = 0.5
plt.bar([i - width/2 for i in x], region_totals['online'], width=width, label='online')
plt.bar([i + width/2 for i in x], region_totals['store'],  width=width, label='store')
```

In `data_vis.ipynb` Cell 24, how many bars in total are drawn on the figure? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `4`

#### Explanations:
`region_totals` has 2 rows (`North`, `South`), so `x = range(2)` (`[0, 1]`). The first `plt.bar()` draws 2 bars (`online` for North and South), and the second `plt.bar()` draws 2 bars (`store` for North and South), totaling `2 + 2 = 4` bars.

</details>

---

### 87. Question

Which errors would occur if a student runs the following subplot snippet?

```python
fig, axes = plt.subplots(1, 2, figsize=(12, 4))
axes[0, 0].bar(["Jan", "Feb"], [100, 102])
axes[0, 1].bar(["Jan", "Feb"], [100, 102])
```

- [ ] **A.** `IndexError: too many indices for array: array is 1-dimensional, but 2 were indexed`
- [ ] **B.** `ValueError: not enough values to unpack`
- [ ] **C.** `KeyError: 'Jan'`
- [ ] **D.** No error; `axes[0, 0]` works identically for `1 × 2` and `2 × 2` grids

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `plt.subplots(1, 2)` returns a 1D `ndarray` of shape `(2,)` (verified in Cell 32: `array([<Axes: >, <Axes: >], dtype=object)`). Passing two indices `axes[0, 0]` raises an `IndexError`.
- **Option B (Incorrect):** `plt.subplots(1, 2)` returns 2 items `(fig, axes)`, so `fig, axes = ...` unpacks cleanly.
- **Option C (Incorrect):** `["Jan", "Feb"]` is a valid category list for `.bar()`.
- **Option D (Incorrect):** 2D indexing fails unless `squeeze=False` is passed or both `nrows > 1` and `ncols > 1`.

</details>

---

### 88. Question

Examine `data_vis.ipynb` Cell 49:

```python
fig = px.bar(
    sales_df,
    x="month",
    y="online",
    color="region",
    title="Online Sales by Month and Region",
    labels={"online": "Units Sold", "month": "Month"},
    color_discrete_sequence=px.colors.qualitative.Set2
)
fig.update_layout(hovermode="x unified")
fig.show()
```

Which statements accurately describe what this Plotly chart renders from `sales_df`? Select all that apply.

- [ ] **A.** There are 6 bars in total, one for each month `Jan` through `Jun`
- [ ] **B.** `Jan`, `Feb`, and `May` share one `Set2` color (`North`), while `Mar`, `Apr`, and `Jun` share a second `Set2` color (`South`)
- [ ] **C.** Hovering over a month displays a unified tooltip with `"Month"` and `"Units Sold"` labels rather than raw `"online"`
- [ ] **D.** The chart saves a static file named `Set2.png` to the working directory

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `sales_df` has 6 distinct rows (`Jan`–`Jun`), producing 6 bars across those months.
- **Option B (Correct):** `color="region"` maps `North` (`Jan, Feb, May`) to the first `Set2` color and `South` (`Mar, Apr, Jun`) to the second `Set2` color.
- **Option C (Correct):** `labels={"online": "Units Sold", "month": "Month"}` renames both axes and tooltip field names, and `hovermode="x unified"` unifies hover readouts per x-tick.
- **Option D (Incorrect):** `Set2` is a color palette; `fig.show()` renders interactively without saving any PNG file.

</details>

---

### 89. Question

In `data_vis.ipynb` Cell 15 vs Cell 14, what visual change does adding `marker='o'` and `marker='*'` introduce?

```python
plt.plot(sales_df["month"], sales_df["online"], marker='o')
plt.plot(sales_df["month"], sales_df["store"],  marker='*')
```

- [ ] **A.** Circular dots appear at each monthly data point on the `online` line, and star symbols appear at each monthly data point on the `store` line
- [ ] **B.** The connecting lines disappear, turning the chart into an unconnected scatter plot
- [ ] **C.** Only the first and last months (`Jan` and `Jun`) receive markers
- [ ] **D.** The legend automatically changes `"online"` to `"o"` and `"store"` to `"*"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Adding `marker='o'` and `marker='*'` places circle and star markers at every `(x, y)` vertex along the continuous lines, making individual monthly values easier to spot.
- **Option B (Incorrect):** `plt.plot()` keeps drawing connecting lines unless `linestyle='None'` or `''` is passed.
- **Option C (Incorrect):** By default, markers appear on all 6 data points (`Jan`–`Jun`).
- **Option D (Incorrect):** Legend text comes from `label=` or `plt.legend([...])`, not from marker characters.

</details>

---

### 90. Question

```python
sales_df = pd.DataFrame({
    "month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
    "online":  [120, 135, 150, 142, 160, 175],
    "store":   [80,  90,  95,  88,  100, 110],
    "region":  ["North", "North", "South", "South", "North", "South"]
})
```

What is the exact output of `sales_df["online"].max() - sales_df["online"].min()` for the DataFrame defined in `data_vis.ipynb` Cell 2? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `55`

#### Explanations:
`sales_df["online"]` has minimum `120` (`Jan`) and maximum `175` (`Jun`). Thus `175 - 120 = 55`.

</details>

---

### 91. Question

In `Pre-Notes.md` Section C, a code block creates four charts sequentially (`line`, `bar`, `scatter`, `hist`). Why do all four charts render cleanly as four separate figures without overlapping on the same axes?

```python
plt.figure(figsize=(8, 4))
plt.plot(days, visits, ...)
plt.show()

plt.figure(figsize=(6, 4))
plt.bar(categories, values, ...)
plt.show()

plt.figure(figsize=(6, 4))
plt.scatter(x, y, ...)
plt.show()

plt.figure(figsize=(6, 4))
plt.hist(scores, bins=8, ...)
plt.show()
```

- [ ] **A.** Because each chart starts with `plt.figure(...)` and ends with `plt.show()`, isolating every figure canvas
- [ ] **B.** Because Matplotlib refuses to draw a bar chart and a line chart in the same notebook
- [ ] **C.** Because `figsize=(6, 4)` clears all previous plots in the notebook
- [ ] **D.** Because `plt.hist()` automatically resets all figures created earlier in the Python session

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Both calling `plt.figure(...)` and calling `plt.show()` start/close separate figure lifecycles so each chart gets its own clean axes.
- **Option B (Incorrect):** Matplotlib can combine `plt.bar()` and `plt.plot()` on the same axes if desired; here they are separated intentionally by `plt.figure()` and `plt.show()`.
- **Option C (Incorrect):** `figsize` is a parameter to `plt.figure()`, which creates a new figure rather than deleting prior shown outputs.
- **Option D (Incorrect):** `plt.hist()` simply plots onto the active axes.

</details>

---

### 92. Question

Which lines of code from `data_vis.ipynb` Cell 16 vs Cell 19 are valid and produce an error-free chart? Select all that apply.

- [ ] **A.** `plt.grid(axis='y', alpha=1)`
- [ ] **B.** `plt.legend(["online", "store"], loc='upper left')`
- [ ] **C.** `plt.plot(sales_df["month"], sales_df["store"], marker='*', label='store', color='#E84855', linewidth=2)`
- [ ] **D.** `plt.tight_layout(axis='y')`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Used verbatim in Cell 16 (`axis='y'`, `alpha=1`).
- **Option B (Correct):** Used verbatim in Cell 16 to position the legend in the upper-left corner.
- **Option C (Correct):** Used verbatim in Cell 19 with valid marker, label, hex color, and linewidth.
- **Option D (Incorrect):** `plt.tight_layout()` does not accept an `axis` keyword argument and would raise a `TypeError`.

</details>

---

### 93. Question

Suppose an analyst replaces `plt.bar(sales_df["month"], sales_df["online"])` with `plt.barh(sales_df["month"], sales_df["online"])` to display horizontal bars. Which axis-labeling call must also be swapped to keep labels accurate?

- [ ] **A.** Swap `plt.xlabel("Month")` and `plt.ylabel("Units Sold")` so `xlabel` becomes `"Units Sold"` and `ylabel` becomes `"Month"`
- [ ] **B.** Replace `plt.title(...)` with `plt.suptitle(...)`
- [ ] **C.** Change `plt.grid(axis='y')` to `plt.grid(axis='z')`
- [ ] **D.** Replace `plt.show()` with `plt.close()`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In a horizontal bar chart (`plt.barh()`), categories run vertically along the y-axis (`ylabel("Month")`) and numeric values run horizontally along the x-axis (`xlabel("Units Sold")`).
- **Option B (Incorrect):** `plt.title()` still works normally for single-axes horizontal bar charts.
- **Option C (Incorrect):** 2D axes only accept `'x'`, `'y'`, or `'both'` for `plt.grid(axis=...)` (`'z'` raises a `ValueError`).
- **Option D (Incorrect):** `plt.close()` hides rather than displays the figure.

</details>

---

### 94. Question

Look at this code snippet inspired by `data_vis.ipynb` Cell 34:

```python
fig, axes = plt.subplots(1, 2, figsize=(12, 4))
months = ["Jan", "Feb", "Mar"]
values = [100, 102, 105]

axes[0].bar(months, values, color='steelblue')
axes[0].set_ylim(90, 110)
axes[0].set_title("Y starts at 90")

axes[1].bar(months, values, color='steelblue')
axes[1].set_ylim(0, 120)
axes[1].set_title("Y starts at 0")
```

Why does this code use `axes[0].set_title(...)` and `axes[0].set_ylim(...)` instead of `plt.title(...)` and `plt.ylim(...)`?

- [ ] **A.** Calling `plt.title(...)` and `plt.ylim(...)` would only affect whichever axes happened to be active last (`axes[1]`), whereas `axes[0].set_*` targets the first subplot explicitly
- [ ] **B.** `plt.title(...)` raises a `SyntaxError` whenever `plt.subplots()` is called
- [ ] **C.** `axes[0].set_ylim()` converts the chart to logarithmic scale automatically
- [ ] **D.** `plt.ylim()` cannot accept two integers as bounds

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In object-oriented subplot code, `axes[i].set_title(...)` and `axes[i].set_ylim(...)` cleanly configure each individual subplot panel without relying on pyplot's single active-axes pointer.
- **Option B (Incorrect):** `plt.title(...)` does not raise a `SyntaxError`; it simply applies only to the currently active axes.
- **Option C (Incorrect):** `set_ylim()` sets linear y-axis bounds unless `set_yscale('log')` is called separately.
- **Option D (Incorrect):** `plt.ylim(0, 120)` accepts two numbers when styling the active axes.

</details>

---

### 95. Question

In `Pre-Notes.md` Section G, which line prevents subplot titles and tick labels across a `2 × 2` grid from colliding with `plt.suptitle("Four-Chart Dashboard", fontsize=14)`?

- [ ] **A.** `plt.tight_layout()`
- [ ] **B.** `plt.grid(alpha=0.3)`
- [ ] **C.** `plt.legend(loc='upper left')`
- [ ] **D.** `plt.xticks([])`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `plt.tight_layout()` adjusts spacing between subplot panels and figure borders to prevent overlapping titles and axis labels.
- **Option B (Incorrect):** `plt.grid()` draws background reference lines and does not adjust subplot margins.
- **Option C (Incorrect):** `plt.legend()` draws a legend box and can actually add more elements if not positioned carefully.
- **Option D (Incorrect):** `plt.xticks([])` deletes x-axis tick marks rather than fixing subplot layout spacing.

</details>

---

### 96. Question

Which statements about `region_totals.plot(kind='bar', figsize=(7, 4))` in `data_vis.ipynb` Cell 26 are accurate? Select all that apply.

- [ ] **A.** It creates a `<Figure size 700x400 with 1 Axes>` at default 100 DPI
- [ ] **B.** Each region (`North`, `South`) appears on the x-axis with two adjacent bars (`online` and `store`)
- [ ] **C.** `plt.legend()` displays `"online"` and `"store"` automatically from `region_totals` column names
- [ ] **D.** It plots 6 groups on the x-axis corresponding to `Jan` through `Jun`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `figsize=(7, 4)` yields `700x400` pixels at 100 DPI (verified in Cell 26 output: `<Figure size 700x400 with 1 Axes>`).
- **Option B (Correct):** `region_totals` is indexed by `region` (`North`, `South`) with columns `online` and `store`, creating 2 category groups of 2 bars each.
- **Option C (Correct):** Pandas `.plot(kind='bar')` automatically labels each bar series with its column name.
- **Option D (Incorrect):** `region_totals` was already aggregated by `region`, so its index has 2 regions, not 6 months.

</details>

---

### 97. Question

An analyst runs the following code on `sales_df` (where `online` values are `[120, 135, 150, 142, 160, 175]`):

```python
plt.figure(figsize=(8, 4))
plt.bar(sales_df["month"], sales_df["online"], color='#2E86AB')
plt.ylim(0, 200)
plt.savefig("online_sales.png", dpi=150, bbox_inches='tight')
plt.close()
```

Which of the following is true about `"online_sales.png"` on disk?

- [ ] **A.** It is a static PNG saved at 150 DPI with tight bounding-box padding and the figure closed in memory afterward
- [ ] **B.** Because `plt.close()` is called, `"online_sales.png"` is deleted immediately from disk
- [ ] **C.** Because `plt.show()` was not called, `"online_sales.png"` is saved completely blank
- [ ] **D.** `dpi=150` makes the saved image `150x150` pixels regardless of `figsize`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `plt.savefig()` writes the PNG to disk before `plt.close()` frees memory, so the file remains safely on disk at 150 DPI (`1200x600` base pixels before tight cropping).
- **Option B (Incorrect):** `plt.close()` frees the in-memory figure object only; it never deletes saved disk files.
- **Option C (Incorrect):** `plt.savefig()` renders directly to the image file without requiring `plt.show()`.
- **Option D (Incorrect):** Pixel dimensions scale by `width * dpi` and `height * dpi` (e.g., `8×150 = 1200` by `4×150 = 600` before `bbox_inches='tight'`).

</details>

---

### 98. Question

In `Pre-Notes.md` Section B, why is `plt.plot(categories, values)` considered an error in analytical design even though Matplotlib runs the code without raising a Python exception?

- [ ] **A.** Matplotlib only allows integer strings in `plt.plot()`
- [ ] **B.** Connecting unrelated category names with lines visually suggests continuous movement or interpolation between categories that have no sequence
- [ ] **C.** `plt.plot()` silently drops every second category when given strings
- [ ] **D.** `plt.plot()` forces the y-axis to start at `90` when x-values are strings

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Matplotlib happily accepts string categories in `plt.plot()` without throwing an error.
- **Option B (Correct):** `Pre-Notes.md` warns that using a line chart for discrete product categories falsely implies continuity between unrelated labels; a bar chart is the valid design choice.
- **Option C (Incorrect):** Every category point is plotted.
- **Option D (Incorrect):** `plt.plot()` auto-scales the y-axis around the data range regardless of string vs. numeric x-values.

</details>

---

### 99. Question

Consider `data_vis.ipynb` Cell 41:

```python
plt.figure(figsize=(8, 5))
for subject, group in study_df.groupby("subject"):
    plt.scatter(group["hours_studied"], group["exam_score"], label=subject)
plt.title("Study Hours vs Exam score by Subject")
plt.xlabel("Hours Studied")
plt.ylabel("Exam Score")
plt.grid(alpha=1)
plt.legend()
plt.tight_layout()
plt.show()
```

Which statements are true about the output of Cell 41? Select all that apply.

- [ ] **A.** The figure reports `<Figure size 800x500 with 1 Axes>` at 100 DPI
- [ ] **B.** Exactly 15 scatter points are plotted across 3 distinct colors (5 points per subject)
- [ ] **C.** Both vertical and horizontal gridlines appear because `plt.grid(alpha=1)` does not restrict `axis=`
- [ ] **D.** Three separate figures are created because `plt.scatter()` is called three times inside the `for` loop

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `figsize=(8, 5)` at 100 DPI yields `800x500` pixels with `1 Axes`.
- **Option B (Correct):** `study_df` has 15 rows (5 `Chemistry`, 5 `Math`, 5 `Physics`), and each iteration plots 5 points in a distinct color.
- **Option C (Correct):** `plt.grid(alpha=1)` defaults to `axis='both'`, drawing both x and y gridlines solidly.
- **Option D (Incorrect):** `plt.figure(figsize=(8, 5))` is called once *outside* the loop, so all three `plt.scatter()` calls draw onto the same single axes.

</details>

---

### 100. Question

What happens if you move `plt.figure(figsize=(8, 5))` *inside* the `for subject, group in study_df.groupby("subject"):` loop in Cell 41 while keeping `plt.show()` outside the loop?

- [ ] **A.** All three subjects still overlay on a single figure, just with thicker borders
- [ ] **B.** Three separate `800x500` figures are created (one per subject), and every subject gets Matplotlib's first default color (blue) instead of three distinct colors
- [ ] **C.** `groupby("subject")` raises a `RuntimeError`
- [ ] **D.** Only the first subject (`Chemistry`) is plotted and the rest are ignored

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Calling `plt.figure(...)` inside the loop initializes a brand-new figure on each iteration, separating the subjects instead of overlaying them.
- **Option B (Correct):** Each of the 3 iterations creates its own fresh `800x500` figure and plots 1 series on it (always starting at color cycle index 0 = blue), and `plt.legend()` / `plt.title()` afterward only apply to the final active figure (`Physics`).
- **Option C (Incorrect):** Python executes the loop cleanly without raising a `RuntimeError`.
- **Option D (Incorrect):** All 3 iterations execute and create figures; Jupyter renders open figures at cell end.

</details>

---
### 101. Question

In `data_vis.ipynb` Cell 35, the chart is configured with `plt.figure(figsize=(8, 4))` and saved via `plt.savefig("online_sales.png", dpi=150)`. Before any tight-bounding-box cropping, what is the exact width in pixels of the saved image? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `1200`

#### Explanations:
Pixel width equals `figure_width_inches × dpi`. Here `8 × 150 = 1200` pixels (and height is `4 × 150 = 600` pixels).

</details>

---

### 102. Question

Evaluate the following subplot indexing statements for `fig, axes = plt.subplots(2, 3, figsize=(12, 6))` (`Notes.md` configuration). Which statements are valid and true? Select all that apply.

- [ ] **A.** Total number of subplot panels is `6`
- [ ] **B.** `axes.shape` is `(2, 3)`
- [ ] **C.** `axes[1, 2]` accesses the bottom-right subplot panel
- [ ] **D.** `axes[3, 0]` accesses the bottom-left subplot panel

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** A `2 × 3` grid creates `2 × 3 = 6` individual `Axes` panels.
- **Option B (Correct):** Both `nrows > 1` and `ncols > 1`, so `axes` is a 2D NumPy array with shape `(2, 3)`.
- **Option C (Correct):** Zero-based indexing puts row index `1` at the second (bottom) row and column index `2` at the third (rightmost) column.
- **Option D (Incorrect):** Valid row indices are `0` and `1` only; `axes[3, 0]` raises an `IndexError`.

</details>

---

### 103. Question

In `data_vis.ipynb` Cell 24, `width = 0.5` is used with `x = [0, 1]` (`North` at `0`, `South` at `1`). What are the left and right x-edge boundaries of the `online` bar for `North` (`i = 0`)?

```python
plt.bar([i - width/2 for i in x], region_totals['online'], width=width, label='online')
```

- [ ] **A.** Left edge at `-0.50`, right edge at `0.00` (centered at `-0.25`)
- [ ] **B.** Left edge at `-0.25`, right edge at `+0.25` (centered at `0.00`)
- [ ] **C.** Left edge at `0.00`, right edge at `+0.50` (centered at `+0.25`)
- [ ] **D.** Left edge at `-0.75`, right edge at `-0.25` (centered at `-0.50`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** For `i = 0`, the center is `0 - 0.5/2 = -0.25`. With bar width `0.5`, the edges extend `0.5/2 = 0.25` to each side: `[-0.25 - 0.25, -0.25 + 0.25] = [-0.50, 0.00]`, meeting the `store` bar (`[0.00, 0.50]`) cleanly at `0.00`.
- **Option B (Incorrect):** `[-0.25, +0.25]` describes a single unshifted bar centered at `0.00`.
- **Option C (Incorrect):** `[0.00, +0.50]` is the `store` bar centered at `+0.25`, not the `online` bar.
- **Option D (Incorrect):** Centering at `-0.50` corresponds to `i - width` rather than `i - width/2`.

</details>

---

### 104. Question

Consider the misleading vs. honest bar chart in `Pre-Notes.md` Section H and `data_vis.ipynb` Cell 34 (`values = [100, 102, 105]`):

```python
axes[0].bar(["Jan", "Feb", "Mar"], values)
axes[0].set_ylim(90, 110)

axes[1].bar(["Jan", "Feb", "Mar"], values)
axes[1].set_ylim(0, 120)
```

Which quantitative comparisons between `axes[0]` and `axes[1]` are accurate? Select all that apply.

- [ ] **A.** The true percentage increase from `Jan` (`100`) to `Mar` (`105`) is `5%`
- [ ] **B.** On `axes[0]` (`ylim` starting at `90`), the visible bar height above the baseline is `10` for `Jan` and `15` for `Mar`, making `Mar` appear `1.5×` (`50%`) taller than `Jan`
- [ ] **C.** On `axes[1]` (`ylim` starting at `0`), the visible bar height ratio of `Mar` to `Jan` is `105 / 100 = 1.05`
- [ ] **D.** On `axes[0]`, `Feb` (`102`) appears shorter than `Jan` (`100`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `(105 - 100) / 100 = 5 / 100 = 5%`.
- **Option B (Correct):** Above baseline `90`, `Jan` spans `100 - 90 = 10` units and `Mar` spans `105 - 90 = 15` units, so `15 / 10 = 1.5` (an exaggerated 50% visual jump).
- **Option C (Correct):** Starting from `0`, bar heights equal the true values `100` and `105`, preserving the exact `1.05` ratio.
- **Option D (Incorrect):** `102 - 90 = 12` is still taller than `100 - 90 = 10`, though its `20%` apparent jump over `Jan` exaggerates the true `2%` difference.

</details>

---

### 105. Question

```python
sales_df = pd.DataFrame({
    "month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
    "online":  [120, 135, 150, 142, 160, 175],
    "store":   [80,  90,  95,  88,  100, 110],
    "region":  ["North", "North", "South", "South", "North", "South"]
})
```

In `data_vis.ipynb` Cell 2, `sales_df` tracks monthly `online` and `store` units sold across 6 months (`Jan`–`Jun`). What is the combined total units sold (`online + store`) across all 6 months in the `South` region (`Mar`, `Apr`, `Jun`)? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `760`

#### Explanations:
In `South`, `online = 150 + 142 + 175 = 467` and `store = 95 + 88 + 110 = 293`. Combined total = `467 + 293 = 760` units.

</details>

---

### 106. Question

Suppose an array of 500 synthetic order values has `min = 5.0` and `max = 455.0`, and you plot `plt.hist(order_sizes, bins=30)` with equal-width bins. Which statements are true? Select all that apply.

- [ ] **A.** Each bin has an exact width of `(455.0 - 5.0) / 30 = 15.0`
- [ ] **B.** The sum of heights across all 30 bars (when `density=False`, the default) equals `500`
- [ ] **C.** Changing `bins=30` to `bins=15` doubles the bin width to `30.0`
- [ ] **D.** Increasing `bins` from `30` to `100` decreases the total sum of bar counts below `500`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Equal-width histogram bin width is `(max - min) / bins = 450.0 / 30 = 15.0`.
- **Option B (Correct):** With default frequency mode (`density=False`), every observation falls into exactly one bin, so bar counts sum to `N = 500`.
- **Option C (Correct):** Halving the bin count from `30` to `15` doubles each bin's width: `450.0 / 15 = 30.0`.
- **Option D (Incorrect):** Regardless of how many bins are used (`10`, `30`, or `100`), all `500` observations are still counted across the bars.

</details>

---

### 107. Question

In `Pre-Notes.md` Section B, why is a pie chart with 12 equal-sized slices problematic, and what central angle (in degrees) would each of 12 equal slices occupy?

- [ ] **A.** `30°` per slice; small visual angle differences around `30°` are hard for humans to compare accurately, making a horizontal bar chart superior
- [ ] **B.** `12°` per slice; Matplotlib cannot render angles smaller than `15°`
- [ ] **C.** `45°` per slice; 12 slices exceed `360°` so Matplotlib drops 4 categories
- [ ] **D.** `15°` per slice; pie charts are strictly limited to datetime variables

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** A full circle is `360°`, so 12 equal slices take `360° / 12 = 30°` each. When slices differ by only a few degrees, humans struggle to tell which category is larger, whereas a horizontal bar chart aligns lengths on a shared baseline.
- **Option B (Incorrect):** `360 / 12 = 30`, not `12`, and Matplotlib can draw slices of any positive angle.
- **Option C (Incorrect):** `12 × 45° = 540°`, which exceeds `360°`; pie slices always normalize to sum to `360°`.
- **Option D (Incorrect):** `360 / 12 = 30°`, and pie charts apply to categorical parts-of-a-whole, not datetimes.

</details>

---

### 108. Question

Analyze the 15 `exam_score` values in `data_vis.ipynb` Cell 38 (`study_df`):

```rust
[42, 48, 50, 55, 58, 60, 62, 65, 68, 72, 78, 82, 85, 90, 95]
```

If you visualize `exam_score` with a box plot (recommended for numeric distributions in `Pre-Notes.md`), which summary statistics are accurate? Select all that apply.

- [ ] **A.** Median (`Q2`, middle 8th value) is `65`
- [ ] **B.** `Q1` (25th percentile) is `56.5` and `Q3` (75th percentile) is `80.0` (linear interpolation), giving `IQR = 23.5`
- [ ] **C.** Using the `1.5 × IQR` rule (`IQR = 23.5`), the lower fence is `21.25` and upper fence is `115.25`, so there are `0` outliers in `exam_score`
- [ ] **D.** The `IQR` equals `95 - 42 = 53`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** With `n = 15` sorted values, index `7` (the 8th element) is `65`.
- **Option B (Correct):** At `25%` (`0.25 × 14 = 3.5`, halfway between indices 3 and 4: `(55 + 58)/2 = 56.5`) and `75%` (`0.75 × 14 = 10.5`, halfway between indices 10 and 11: `(78 + 82)/2 = 80.0`), `IQR = 80.0 - 56.5 = 23.5`.
- **Option C (Correct):** `1.5 × 23.5 = 35.25`; lower fence = `56.5 - 35.25 = 21.25`, upper fence = `80.0 + 35.25 = 115.25`. Since `min = 42` and `max = 95` both fall inside `[21.25, 115.25]`, there are zero outliers.
- **Option D (Incorrect):** `95 - 42 = 53` is the full range (`max - min`), not the interquartile range (`Q3 - Q1`).

</details>

---

### 109. Question

In `data_vis.ipynb` Cell 38 (`study_df`), the three subjects have mean `exam_score` values (`Math`, `Physics`, `Chemistry`). Which statements accurately describe the subject-level averages and point counts? Select all that apply.

- [ ] **A.** Each subject (`Math`, `Physics`, `Chemistry`) contains `5` data points
- [ ] **B.** Mean `exam_score` for `Math` (`[42, 48, 50, 55, 58]`) is `50.6`
- [ ] **C.** Mean `exam_score` for `Physics` (`[60, 62, 65, 68, 72]`) is `65.4`
- [ ] **D.** Mean `exam_score` for `Chemistry` (`[78, 82, 85, 90, 95]`) is `88.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `["Math"]*5 + ["Physics"]*5 + ["Chemistry"]*5` allocates 5 rows per subject.
- **Option B (Correct):** `(42 + 48 + 50 + 55 + 58) / 5 = 253 / 5 = 50.6`.
- **Option C (Correct):** `(60 + 62 + 65 + 68 + 72) / 5 = 327 / 5 = 65.4`.
- **Option D (Incorrect):** `(78 + 82 + 85 + 90 + 95) / 5 = 430 / 5 = 86.0`, not `88.0`.

</details>

---

### 110. Question

In `data_vis.ipynb` Cell 6, `plt.figure(figsize=(9, 4))` produces a figure with an aspect ratio (`width / height`). What is that aspect ratio? (Enter a number rounded to 2 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `2.25`

#### Explanations:
Aspect ratio = `width / height = 9 / 4 = 2.25`.

</details>

---

### 111. Question

You create a `1 × 2` subplot grid in `data_vis.ipynb` Cell 34 with `figsize=(12, 4)`. At default 100 DPI, what is the full figure pixel size, and approximately how wide (in inches) is the entire figure vs. each half?

- [ ] **A.** `1200x400` total pixels; `12` inches total width divided into two side-by-side panels (~`6` inches of horizontal space per panel including margins)
- [ ] **B.** `600x400` total pixels; `6` inches total width
- [ ] **C.** `1200x800` total pixels; two panels stacked vertically
- [ ] **D.** `2400x400` total pixels; each panel is `12` inches wide

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `figsize=(12, 4)` at 100 DPI outputs `<Figure size 1200x400 with 2 Axes>` (verified in Cell 34 output). A `1 × 2` layout arranges 1 row and 2 columns horizontally across the 12-inch width.
- **Option B (Incorrect):** Width is `12 × 100 = 1200`, not `600`.
- **Option C (Incorrect):** `1 × 2` has 1 row and 2 columns (side by side), not stacked vertically (`2 × 1`), and height is `400`, not `800`.
- **Option D (Incorrect):** `figsize` specifies total figure size (`12` inches), not per-subplot size.

</details>

---

### 112. Question

Which combinations of `plt.subplots(nrows, ncols)` dimensions and valid axis indexing match Matplotlib's default (`squeeze=True`) behavior? Select all that apply.

- [ ] **A.** `plt.subplots(3, 2)` -> total `6` axes, indexed via `axes[2, 1]` for bottom-right
- [ ] **B.** `plt.subplots(4, 1)` -> total `4` axes, indexed via `axes[3]` for the bottom plot
- [ ] **C.** `plt.subplots(1, 3)` -> total `3` axes, indexed via `axes[2]` for the rightmost plot
- [ ] **D.** `plt.subplots(1, 1)` -> returns a 2D array indexed via `axes[0, 0]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** When both `nrows > 1` and `ncols > 1`, `axes` is 2D (`(3, 2)`), so `axes[2, 1]` accesses the bottom-right panel.
- **Option B (Correct):** When `ncols == 1` and `nrows > 1`, `squeeze=True` returns a 1D array of length 4 indexed `axes[0]` through `axes[3]`.
- **Option C (Correct):** When `nrows == 1` and `ncols > 1`, `squeeze=True` returns a 1D array of length 3 indexed `axes[0]` through `axes[2]`.
- **Option D (Incorrect):** `plt.subplots(1, 1)` squeezes both dimensions and returns a single `Axes` object directly, so `axes[0, 0]` raises a `TypeError: 'Axes' object is not subscriptable`.

</details>

---

### 113. Question

In `sales_df` (`online = [120, 135, 150, 142, 160, 175]`), `Notes.md` specifically notes a slight dip in April (`142` down from March's `150`). What is the exact percentage decrease from March to April?

- [ ] **A.** `-5.33%` (a `5.33%` decrease)
- [ ] **B.** `-8.00%` (an `8.00%` decrease)
- [ ] **C.** `-5.63%` (a `5.63%` decrease)
- [ ] **D.** `-12.00%` (a `12.00%` decrease)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Percentage change = `(142 - 150) / 150 × 100 = -8 / 150 × 100 = -5.333...% ≈ -5.33%`.
- **Option B (Incorrect):** `-8` is the raw unit drop (`142 - 150`), not the percentage change.
- **Option C (Incorrect):** `-8 / 142 × 100 = -5.63%` divides by the new value (`142`) instead of the baseline March value (`150`).
- **Option D (Incorrect):** `-12%` does not match `-8 / 150`.

</details>

---

### 114. Question

A multi-panel figure uses `fig, axes = plt.subplots(2, 2, figsize=(10, 8))` and runs a nested loop to label every panel:

```python
fig, axes = plt.subplots(2, 2, figsize=(10, 8))
titles = [["Trend", "Categories"], ["Relationship", "Distribution"]]
for r in range(2):
    for c in range(2):
        axes[r, c].set_title(titles[r][c])
        axes[r, c].grid(axis='y', alpha=0.3)
```

Which statements accurately trace this code? Select all that apply.

- [ ] **A.** `axes[0, 1]` receives the title `"Categories"`
- [ ] **B.** `axes[1, 0]` receives the title `"Relationship"`
- [ ] **C.** `.grid(axis='y', alpha=0.3)` is called `4` times in total (once on each panel)
- [ ] **D.** Calling `axes[r, c].set_title(...)` replaces `plt.suptitle(...)` across the top of the figure

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** At `r=0, c=1`, `titles[0][1]` is `"Categories"`, assigned to `axes[0, 1]`.
- **Option B (Correct):** At `r=1, c=0`, `titles[1][0]` is `"Relationship"`, assigned to `axes[1, 0]`.
- **Option C (Correct):** The `2 × 2` nested loop runs `2 × 2 = 4` iterations, configuring gridlines on all 4 panels.
- **Option D (Incorrect):** `axes[r, c].set_title(...)` sets individual subplot titles; `plt.suptitle(...)` sets the separate figure-wide master title above the grid.

</details>

---

### 115. Question

In `sales_df` (`online = [120, 135, 150, 142, 160, 175]`), what is the arithmetic mean of monthly `online` sales across the 6 months (`Jan`–`Jun`)? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `147`

#### Explanations:
Sum of `online` = `120 + 135 + 150 + 142 + 160 + 175 = 882`. Dividing by `6` months gives `882 / 6 = 147`.

</details>

---

### 116. Question

Suppose you draw a pie chart of total combined sales (`online + store`) by region in `sales_df`, where `North = 685` and `South = 760` (`Total = 1445`). Which statements are mathematically accurate? Select all that apply.

- [ ] **A.** `North` accounts for approximately `47.40%` of total sales
- [ ] **B.** `South` accounts for approximately `52.60%` of total sales
- [ ] **C.** The `North` pie wedge subtends a central angle of approximately `170.66°`
- [ ] **D.** The `South` pie wedge subtends a central angle of `220.00°`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `685 / 1445 × 100 ≈ 47.40%`.
- **Option B (Correct):** `760 / 1445 × 100 ≈ 52.60%`.
- **Option C (Correct):** `(685 / 1445) × 360° ≈ 170.66°`.
- **Option D (Incorrect):** `(760 / 1445) × 360° ≈ 189.34°`, not `220.00°` (`170.66° + 189.34° = 360°`).

</details>

---

### 117. Question

In `data_vis.ipynb` Cell 49, `px.bar(sales_df, x="month", y="online", color="region", ...)` plots `sales_df` interactively. If a user clicks `"North"` in the Plotly legend to toggle it off, how many bars remain visible on the chart?

- [ ] **A.** `2` bars (`Jan` and `Feb`)
- [ ] **B.** `3` bars (`Mar`, `Apr`, and `Jun`)
- [ ] **C.** `4` bars (`Mar`, `Apr`, `May`, and `Jun`)
- [ ] **D.** `0` bars (toggling one region hides the entire chart)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `Jan` and `Feb` belong to `North`, which was toggled off (and `May` is also `North`).
- **Option B (Correct):** In `sales_df`, `region` is `["North", "North", "South", "South", "North", "South"]`. Hiding `North` hides `Jan`, `Feb`, and `May`, leaving the 3 `South` bars (`Mar`, `Apr`, `Jun`) visible.
- **Option C (Incorrect):** `May` has `region = "North"`, so it is hidden along with `Jan` and `Feb`.
- **Option D (Incorrect):** Plotly legend toggling hides only the clicked trace/category (`North`), keeping `South` visible.

</details>

---

### 118. Question

Which combinations of `figsize` and `dpi` produce an image with an area of at least `700,000` total pixels when exported via `plt.savefig(...)`? Select all that apply.

- [ ] **A.** `figsize=(8, 4)` at `dpi=150`
- [ ] **B.** `figsize=(9, 4)` at `dpi=100`
- [ ] **C.** `figsize=(10, 6)` at `dpi=150`
- [ ] **D.** `figsize=(12, 4)` at `dpi=150`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C, D**

#### Explanations:
- **Option A (Correct):** `(8 × 150) × (4 × 150) = 1200 × 600 = 720,000` pixels (`≥ 700,000`).
- **Option B (Incorrect):** `(9 × 100) × (4 × 100) = 900 × 400 = 360,000` pixels (`< 700,000`).
- **Option C (Correct):** `(10 × 150) × (6 × 150) = 1500 × 900 = 1,350,000` pixels (`≥ 700,000`).
- **Option D (Correct):** `(12 × 150) × (4 × 150) = 1800 × 600 = 1,080,000` pixels (`≥ 700,000`).

</details>

---

### 119. Question

Consider a grouped bar chart with 3 regions (`North`, `South`, `East`) at `x = [0, 1, 2]` and 2 series (`online`, `store`) using `width = 0.4` (`i - width/2` and `i + width/2`). Which center positions and tick labels are accurate? Select all that apply.

- [ ] **A.** `North` (`i = 0`) has `online` centered at `-0.2` and `store` centered at `+0.2`
- [ ] **B.** `East` (`i = 2`) has `online` centered at `1.8` and `store` centered at `2.2`
- [ ] **C.** Total number of bars rendered on the chart is `6`
- [ ] **D.** The gap between the right edge of `North`'s `store` bar and the left edge of `South`'s `online` bar is `0.4`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** At `i = 0` with `width/2 = 0.2`, centers are `0 - 0.2 = -0.2` and `0 + 0.2 = +0.2`.
- **Option B (Correct):** At `i = 2`, centers are `2 - 0.2 = 1.8` and `2 + 0.2 = 2.2`.
- **Option C (Correct):** `3 regions × 2 series = 6` bars.
- **Option D (Incorrect):** `North` `store` bar spans `[0.0, 0.4]` (center `0.2 ± 0.2`), and `South` `online` bar spans `[0.6, 1.0]` (center `0.8 ± 0.2`). The gap between `0.4` and `0.6` is `0.6 - 0.4 = 0.2`, not `0.4`.

</details>

---

### 120. Question

In `data_vis.ipynb` Cell 2, `online` sales grew from `120` in `Jan` to `175` in `Jun`. What is the percentage growth in `online` sales from `Jan` to `Jun`? (Enter a number rounded to 2 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `45.83`

#### Explanations:
Percentage growth = `(175 - 120) / 120 × 100 = 55 / 120 × 100 = 45.8333...% ≈ 45.83%`.

</details>

---

### 121. Question

Which statements accurately synthesize `Pre-Notes.md`, `Notes.md`, and `data_vis.ipynb` regarding choosing charts and verifying distributions? Select all that apply.

- [ ] **A.** `plt.hist(order_sizes, bins=30)` reveals a right-skewed shape for `np.random.lognormal(mean=3.5, sigma=0.8, size=500)` whereas `bins=10` hides fine detail
- [ ] **B.** `plt.scatter()` with `study_df.groupby("subject")` reveals a strong positive linear relationship (`r ≈ 0.997`) between `hours_studied` and `exam_score`
- [ ] **C.** `plt.bar()` should start its y-axis at `0` (`set_ylim(0, ...)`), while `plt.subplots(1, 2)` places honest and truncated comparisons side by side
- [ ] **D.** `px.bar()` produces static PNG images with no hover or legend toggling

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `Notes.md` contrasts `bins=10` (collapsing values) vs `bins=30` (revealing the right-skewed log-normal curve).
- **Option B (Correct):** Across `study_df`, `hours_studied` (`1–10`) and `exam_score` (`42–95`) have Pearson correlation `0.9965 ≈ 0.997`.
- **Option C (Correct):** `Pre-Notes.md` and `data_vis.ipynb` Cell 34 use `plt.subplots(1, 2)` specifically to contrast `set_ylim(90, 110)` against `set_ylim(0, 120)`.
- **Option D (Incorrect):** `px.bar()` is Plotly Express and creates interactive HTML charts with hover tooltips and legend toggling.

</details>

---

### 122. Question

Suppose you create a `3 × 4` dashboard grid via `fig, axes = plt.subplots(3, 4, figsize=(16, 9))` and populate only the first `10` subplots in row-major order (`[0,0]` through `[2,1]`). How many empty `Axes` panels remain unused at the bottom right?

- [ ] **A.** `1`
- [ ] **B.** `2`
- [ ] **C.** `3`
- [ ] **D.** `4`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `12 - 10 = 2`, not `1`.
- **Option B (Correct):** A `3 × 4` grid contains `3 × 4 = 12` panels. Filling 10 panels leaves `12 - 10 = 2` empty axes (`axes[2, 2]` and `axes[2, 3]`).
- **Option C (Incorrect):** Leaving 3 empty panels would mean only 9 panels were populated.
- **Option D (Incorrect):** Leaving 4 empty panels would mean only 8 panels were populated.

</details>

---

### 123. Question

A histogram plots `200` exam scores across 5 equal-width bins spanning `[50, 100]` (`[50,60), [60,70), [70,80), [80,90), [90,100]`) with bar counts `[10, 30, 70, 60, 30]`. Which quantitative statements are true? Select all that apply.

- [ ] **A.** Each bin has a width of `10` points
- [ ] **B.** The modal (tallest) bin is `[70, 80)` containing `35%` of all students
- [ ] **C.** If plotted with `density=True`, the bar height of the `[70, 80)` bin equals `70 / (200 × 10) = 0.035`
- [ ] **D.** Exactly `50%` of students scored `80` or higher

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `(100 - 50) / 5 = 10` points per bin.
- **Option B (Correct):** `70 / 200 × 100 = 35%`, the largest count across the 5 bins.
- **Option C (Correct):** In a probability density histogram (`density=True`), `height = count / (N × bin_width) = 70 / (200 × 10) = 0.035`, ensuring total bar area `∑ height × width = 1.0`.
- **Option D (Incorrect):** Students scoring `80` or higher total `60 + 30 = 90`, which is `90 / 200 = 45%`, not `50%`.

</details>

---

### 124. Question

Which fixes resolve ALL issues in the multi-chart script below? Select all that apply.

```python
fig, axes = plt.subplots(1, 2, figsize=(10, 4))
axes[0, 0].bar(["A", "B"], [100, 105])
axes[0, 0].set_ylim(95, 110)
axes[0, 1].hist(order_sizes, bins=5)
plt.legend()
plt.savefig("dashboard.png")
plt.show()
```

- [ ] **A.** Change `axes[0, 0]` and `axes[0, 1]` to `axes[0]` and `axes[1]` because a `1 × 2` grid produces a 1D `axes` array
- [ ] **B.** Change `axes[0].set_ylim(95, 110)` to `axes[0].set_ylim(0, 120)` so the bar chart starts honestly at zero
- [ ] **C.** Increase `bins=5` to `bins=30` so the right-skewed `order_sizes` distribution is not collapsed, and remove the label-less `plt.legend()` (or add `label=...`) to eliminate the `UserWarning`
- [ ] **D.** Move `plt.show()` before `plt.savefig("dashboard.png")` so the saved PNG is not blank

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `plt.subplots(1, 2)` returns a 1D array, so 2D indexing raises `IndexError`; `axes[0]` and `axes[1]` are required.
- **Option B (Correct):** Truncating bars at `95` exaggerates the `100` vs. `105` difference; starting at `0` restores honest proportions.
- **Option C (Correct):** `bins=30` reveals skewed order sizes clearly, and omitting label-less `plt.legend()` avoids `UserWarning: No artists with labels found`.
- **Option D (Incorrect):** `plt.savefig()` must stay *before* `plt.show()` (moving `plt.show()` first causes `savefig` to write a blank image).

</details>

---

### 125. Question

An analyst creates a `2 × 2` subplot grid via `fig, axes = plt.subplots(2, 2, figsize=(10, 5))` and saves the figure with `plt.savefig("grid.png", dpi=200)`. How many total pixels (`width × height`) are in the saved image (before any tight-bbox cropping)? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `2000000`

#### Explanations:
Width in pixels = `10 × 200 = 2000`. Height in pixels = `5 × 200 = 1000`. Total pixels = `2000 × 1000 = 2000000`.

</details>

---
