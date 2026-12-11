# Data Visualization

## 1. What You'll Learn in This Section

In this lesson, you'll learn to:

- Build and customize line charts and bar charts using `matplotlib.pyplot`.
- Apply styling controls — figure size, titles, labels, legends, colors, markers, and grid lines — to make charts readable.
- Identify misleading chart techniques, such as manipulated y-axis ranges, and apply honest visualization practices.
- Create subplots, scatter plots, and histograms, and save finished figures to disk.

## 2. Detailed Explanation

### The basic line chart workflow

**Matplotlib** is a Python plotting library, and `matplotlib.pyplot` (usually imported as `plt`) is its most common interface. The core workflow for drawing a line chart is just two calls:

```python
plt.plot(x, y)
plt.show()
```

A working example uses a sales dataset — a pandas DataFrame with `month`, `online`, and `store` columns — plotting online sales over time. Reading the chart month by month, values run roughly: January 120, February 135, March 150, April 142 (a slight dip from March), and June in the 170–175 range. Straight out of the box, without any styling, this kind of chart is hard to read. That gap is exactly what the customization tools below are for.

### Figure size

`plt.figure(figsize=(width, height))` sets the physical size of the chart before you plot anything into it. Working examples used sizes like `(9, 4)`, `(8, 5)`, and `(7, 4)` — the first number is width, the second is height.

Calling `plt.figure()` starts a brand-new figure rather than reusing the last one. That matters for combining plots:

- Two `plt.plot()` calls **without** an intervening `plt.figure()` call draw both lines on the same set of axes.
- Calling `plt.figure()` again in between starts a fresh, separate figure.

### Titles, axis labels, and font size

`plt.title("...")` sets the chart title, and a `fontsize` parameter controls how big it renders — one example bumped the title font size from a default around 8 up to `fontsize=14` for readability. An example title used was "Sales by Channel — H1" (H1 meaning first half of the year).

`plt.xlabel("...")` and `plt.ylabel("...")` label the horizontal and vertical axes. In the sales example, the x-axis was labeled "Month" and the y-axis "Units Sold" — small additions that make a chart self-explanatory to someone seeing it for the first time.

### Labels and the legend

Each `plt.plot()` call accepts a `label` argument, such as `label="online"` or `label="store"`, tagging that specific line. Calling `plt.legend()` afterward renders those labels in a legend box, and a `loc` argument places it:

```python
plt.legend(loc="upper left")
```

One default-coloring quirk is worth knowing: whichever series is plotted **first** gets Matplotlib's first default color (in the sales example, the first line plotted appeared blue and the second orange). Swap the plotting order, and the colors swap too.

### Colors, markers, and line width

Three more parameters fine-tune how a line looks:

- **`color`** accepts either a named color or an exact hex code, e.g. `color="#265..."`, passed as a string directly into `plt.plot()`.
- **`marker`** sets the point-marker style, e.g. `marker="*"` for a star or `marker="o"` for a circle. In practice, only a handful of standard shapes get used regularly, since overly decorative markers make a chart harder to read rather than easier.
- **`linewidth`** controls line thickness. The default is 2; pushing it toward 0 makes the line almost invisible, while pushing it toward 10 makes it look like a marker-pen stroke. Most practical charts settle around 2 or 3 for clarity.

### Grid lines and tight layout

`plt.grid()` adds gridlines to a chart. An `axis` argument restricts them to one direction — `axis="y"` draws only horizontal gridlines — and an `alpha` argument controls opacity: `alpha=0` is invisible, while values approaching `1` make the lines darker and more solid.

`plt.tight_layout()` adjusts the layout so titles, labels, and legends don't get clipped or overlap the figure's edges. In one demonstrated example, commenting it out made no visible difference because `plt.show()` already handled the layout fine. It remains standard practice to include it, though — especially before saving or displaying charts with several elements.

**Watch out for:** don't assume `tight_layout()` is optional just because one example looked fine without it — charts with more elements (multiple subplots, long labels) can clip badly without it.

### Custom axis ticks

`plt.xticks(...)` and `plt.yticks(...)` let you pass an explicit list or range of values to control exactly which tick marks appear and where, overriding Matplotlib's automatic tick placement.

### Bar charts: simple and grouped

`plt.bar(x, y)` draws a basic bar chart — the bar-chart equivalent of `plt.plot()`. A first example plotted monthly online sales using `plt.bar(sales_df["month"], sales_df["online"])`, followed by the same `plt.title()`, `plt.xlabel()`, and `plt.ylabel()` customization calls used for line charts.

Comparing two series side by side per category — say, online vs. store sales by region — needs grouped bars. With a `region` column alongside `online` and `store`, the manual approach is:

```python
region_totals = sales_df.groupby("region").agg({"online": "sum", "store": "sum"})

x = range(len(region_totals.index))
width = 0.35
plt.bar([i - width/2 for i in x], region_totals["online"], width=width, label="online")
plt.bar([i + width/2 for i in x], region_totals["store"], width=width, label="store")
plt.xticks(x, region_totals.index)
```

Step by step:

1. **Group and aggregate** by `region`, summing `online` and `store`, producing a DataFrame indexed by region (e.g., `north`, `south`).
2. **Build numeric x-positions** with `x = range(len(region_totals.index))`. With two regions, `x` iterates over `0` and `1` — one integer position per region.
3. **Offset each series** left or right of the category's center by half the bar `width`: `i - width/2` shifts a bar left, `i + width/2` shifts it right. This keeps the two bars for a category sitting side by side instead of overlapping. `plt.xticks(x, region_totals.index)` then maps those numeric positions back to readable labels like `north` and `south`.

A simpler alternative lets pandas handle the grouping and offsetting automatically:

```python
plt.figure(figsize=(7, 4))
region_totals.plot(kind="bar")
```

Calling `.plot(kind="bar")` on the aggregated DataFrame draws all its columns (`online`, `store`) as grouped bars per index value, with no manual offset math needed. The usual `plt.xlabel()`, `plt.ylabel()`, `plt.legend()`, `plt.grid()`, `plt.title()`, and `plt.show()` calls still apply afterward.

**Worked example — the offset math.** With `width = 0.5` and a category at position `x = 1`:

- Left bar center: `1 - 0.5/2 = 1 - 0.25 = 0.75`
- Right bar center: `1 + 0.5/2 = 1 + 0.25 = 1.25`

So the two bars for that category sit at 0.75 and 1.25 — each offset half a bar-width away from the category's true position, adjacent but not overlapping. The same logic at position `x = 0` centers the two bars at -0.25 and 0.25.

### Misleading charts and data visualization ethics

The same underlying data can look dramatically different depending on how the y-axis is scaled. A demonstrated example used near-flat monthly values, where January and February were almost identical, with only a small real difference between them.

- A chart whose y-axis window started around 90–120, instead of at 0, made that small difference look large and dramatic.
- Resetting the axis to start from zero showed the same data correctly, as an almost flat trend.

**Watch out for:** truncating or narrowing the y-axis range can visually exaggerate small differences and mislead a viewer, even though the underlying numbers never changed. Choosing an honest axis range — typically starting at zero, or otherwise clearly labeled — is part of responsible visualization practice. Related concerns include other misleading visual "tricks" and statistical malpractice, such as manipulating significance thresholds, which deserve conscious attention when building charts for an audience. As optional further reading, _"How to Lie with Statistics"_ is a classic text on how statistics and visualizations can be presented deceptively.

### Subplots

`plt.subplots(nrows, ncols, figsize=(...))` creates multiple chart axes inside a single figure, arranged in a grid. Discussed configurations included a 2×3 grid (two rows, three columns) and a 1×2 grid (one row, two columns):

```python
fig, axes = plt.subplots(nrows, ncols, figsize=(...))
```

This call returns two things: the overall `fig` (figure) object, and `axes`, an array of individual axis objects — one per subplot position. Each axis can be plotted into independently, e.g. `axes[0].bar(...)` for the first subplot. In a demonstrated example, a bar chart of monthly online sales was drawn on one axis using `color="steelblue"`. That chart was then reused to compare how different y-axis ranges change the same data's visual impression, tying back to the misleading-charts discussion above.

### Saving figures

`plt.savefig("filename.png")` writes the current figure to disk as an image file — a working example saved a chart as `online_sales.png`. Additional arguments exist for controlling image resolution (a DPI/`dpi` parameter) and padding around the figure (a "tight" bounding-box option); check current Matplotlib documentation for exact syntax on these when you need them. `plt.close()` can optionally be called after saving to close the figure and free memory, though it isn't strictly required.

### Scatter plots

`plt.scatter(x, y, label=...)` draws a scatter plot. A working example used a dataset with `study_hours`, `exam_score`, and `subject` columns (roughly 15 rows) to visualize the relationship between hours studied and exam score, split out by subject — math, physics, chemistry.

The approach groups the DataFrame by `subject`, then loops over each `(subject, group)` pair, calling `plt.scatter()` once per subject so each subject's points get their own color and legend label automatically:

```python
plt.figure(figsize=(8, 5))
for subject, group in df.groupby("subject"):
    plt.scatter(group["study_hours"], group["exam_score"], label=subject)
plt.title("Study Hours vs Exam Score by Subject")
plt.xlabel("Study Hours")
plt.ylabel("Exam Score")
plt.legend()
plt.tight_layout()
plt.show()
```

Reading the resulting chart: math scores (plotted in orange in the example) tended to fall between the other two subjects, while overall higher study hours generally corresponded with higher exam scores across subjects.

### Generating practice data and reading distribution shape

To build a dataset for histogram practice, `np.random.seed(...)` is called first to make random-number generation reproducible. The same seed value produces the same sequence of "random" numbers on every run, which is useful for consistent examples and debugging — any integer works as the seed.

Order sizes were then generated from a log-normal distribution:

```python
np.random.seed(42)
order_sizes = np.random.lognormal(mean=3.5, sigma=0.8, size=500)
```

This draws 500 samples from a log-normal distribution, using `mean=3.5` and `sigma=0.8` as the mean and standard deviation of the underlying normal distribution that the log-normal transform is built from. Because of that transform, the actual values in `order_sizes` run much higher than 3.5 — calling `order_sizes.mean()` afterward returns the sample's real average, which is a useful sanity check but will not equal the `mean=3.5` parameter directly.

A log-normal distribution like this produces a **right-skewed** shape: most values cluster toward the lower end, with a longer tail extending toward higher values. This contrasts with a symmetric normal distribution and with a left-skewed distribution, where the tail extends toward lower values instead.

### Histograms and choosing a bin count

```python
plt.figure(figsize=(...))
plt.hist(order_sizes, bins=30)
plt.show()
```

The `bins` parameter controls how many buckets the value range gets divided into:

| Bin count                        | Effect                                                                    |
| -------------------------------- | ------------------------------------------------------------------------- |
| Very few (around 10)             | Most data collapses into one or two bars, hiding the distribution's shape |
| 30 (used in the working example) | Reveals finer detail — clearly shows the right-skewed pattern             |
| 100 (also demonstrated)          | Even finer detail                                                         |

Choosing too few bins is a common way to accidentally obscure the very shape you're trying to show.

### A first look at Plotly

**Plotly** is an interactive charting library, introduced as a preview of upcoming material and contrasted with Matplotlib's static output. It requires installation via `pip install plotly`, and its most common interface, `plotly.express`, is conventionally imported as:

```python
import plotly.express as px
```

Interactivity features include hovering over data points for details, zooming and panning into a chart, and selectively toggling specific series — for example, showing only "north" or only "south" in a chart with multiple categories. The rendered chart can also be downloaded as an image directly from the interactive view. This is a beginner-friendly first look, positioning Plotly as a natural next step toward more advanced, interactive analytics visualization once you have a solid Matplotlib foundation.

### Choosing the right chart for the data

Two practical judgment calls come up often:

- **Categorical x-values:** when the x-axis represents discrete categories (such as region names) rather than a continuous variable, a bar chart is generally a more natural and less confusing choice than a line chart.
- **Subplot axis indexing:** when `plt.subplots()` returns multiple axes, individual subplots are accessed by indexing into the returned axes array — operations like drawing a bar chart get called on the specific axis object rather than on `plt` directly.

The diagram below summarizes the overall path from raw data to a finished, honest chart:

```mermaid
flowchart TD
    A["Data - pandas DataFrame or NumPy array"] --> B{"Choose chart type"}

    B -->|"Trend over time"| C["plt.plot - line chart"]
    B -->|"Compare categories"| D["plt.bar - bar chart"]
    B -->|"Relationship between two variables"| E["plt.scatter - scatter plot"]
    B -->|"Distribution of values"| F["plt.hist - histogram"]

    C --> G["Customize: title, labels, legend, colors, grid, tight_layout"]
    D --> G
    E --> G
    F --> G

    G --> H{"Honest y-axis range?"}

    H -->|"No - truncated axis"| I["Misleading chart"]
    H -->|"Yes - starts at zero"| J["plt.show or plt.savefig"]

    %% Color Styling
    classDef default fill:#ECECFF,stroke:#9370DB,stroke-width:1.5px,color:#333333;
    classDef decision fill:#E0E7FF,stroke:#6366F1,stroke-width:1.5px,color:#1E1B4B;
    classDef chartType fill:#F3E8FF,stroke:#A855F7,stroke-width:1.5px,color:#3B0764;
    classDef warning fill:#FEE2E2,stroke:#EF4444,stroke-width:1.5px,color:#7F1D1D;
    classDef success fill:#DCFCE7,stroke:#22C55E,stroke-width:1.5px,color:#14532D;

    class A,G default;
    class B,H decision;
    class C,D,E,F chartType;
    class I warning;
    class J success;

```

## 3. Key Takeaways

- The line-chart workflow (`plt.plot` + `plt.show`) is the base pattern; customization calls like `plt.figure`, `plt.title`, `plt.xlabel`/`plt.ylabel`, `plt.legend`, `color`, `marker`, `linewidth`, and `plt.grid` turn a default chart into a readable one.
- `plt.tight_layout()` keeps those customization elements from clipping or overlapping the figure's edges.
- Grouped bar charts need x-positions offset by half the bar `width` in each direction (`i - width/2`, `i + width/2`) — or you can skip the manual math with `DataFrame.plot(kind="bar")`.
- An honest y-axis range (typically starting at zero) is essential — truncating it can make tiny differences look dramatic even though the data hasn't changed.
- `plt.subplots()` returns a figure and an array of axes for building multi-chart grids; `plt.savefig()` persists a finished chart to disk.
- Scatter plots reveal relationships between two variables, and histograms — with a well-chosen `bins` count — reveal a distribution's shape (e.g., right-skewed vs. normal vs. left-skewed).
- Plotly extends these ideas into interactive charts, adding hover details, zoom/pan, and toggleable series on top of Matplotlib's static output.

**Mental model:** A Matplotlib chart is built in two stages. First, pick your plot type (`plot` for line, `bar` for bars, `scatter` for relationships, `hist` for distributions) and call it with your data. Then layer on customization — title, axis labels, legend, colors, grid lines, and an honest y-axis range — to make it readable and trustworthy.
