# Data Visualization — Calculation & Tracing Test (50 Questions)

---

### 1. Question

In a manual grouped bar chart (`width = 0.35`), two bar series are positioned at `i - width/2` and `i + width/2` for integer category positions `x = [0, 1]`. What are the exact x-center coordinates of the two bars at category `i = 1`?

- [ ] **A.** `0.65` and `1.35`
- [ ] **B.** `0.825` and `1.175`
- [ ] **C.** `0.50` and `1.50`
- [ ] **D.** `-0.175` and `0.175`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `0.65` and `1.35` subtract and add the full `width = 0.35` instead of `width / 2 = 0.175`.
- **Option B (Correct):** At `i = 1`, `1 - 0.35 / 2 = 1 - 0.175 = 0.825` and `1 + 0.35 / 2 = 1 + 0.175 = 1.175`.
- **Option C (Incorrect):** `0.50` and `1.50` correspond to `width = 1.0`, not `0.35`.
- **Option D (Incorrect):** `-0.175` and `0.175` are the bar centers for `i = 0`, not `i = 1`.

</details>

---

### 2. Question

In `data_vis.ipynb` Cell 24, `width = 0.5` is used to plot `online` (`i - width/2`) and `store` (`i + width/2`). For category index `i = 2`, what are the center coordinates and the left/right edges of the `online` bar?

- [ ] **A.** Center `1.75`; left edge `1.50`, right edge `2.00`
- [ ] **B.** Center `2.25`; left edge `2.00`, right edge `2.50`
- [ ] **C.** Center `1.50`; left edge `1.25`, right edge `1.75`
- [ ] **D.** Center `2.00`; left edge `1.75`, right edge `2.25`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** For `i = 2` and `width = 0.5`, the `online` center is `2 - 0.5 / 2 = 1.75`. Extending `0.25` (`width / 2`) on each side gives edges `[1.75 - 0.25, 1.75 + 0.25] = [1.50, 2.00]`.
- **Option B (Incorrect):** `[2.00, 2.50]` centered at `2.25` corresponds to the `store` bar (`i + width/2`), not `online`.
- **Option C (Incorrect):** Center `1.50` subtracts the full width `0.5` instead of `0.25`.
- **Option D (Incorrect):** Center `2.00` represents an unshifted bar centered on the tick mark.

</details>

---

### 3. Question

A grouped bar chart displays 3 series (`Online`, `Store`, `Wholesale`) around category `i = 1` using `width = 0.25` at offsets `i - width`, `i`, and `i + width`. Which statements are true? Select all that apply.

- [ ] **A.** The three bar centers at `i = 1` are `0.75`, `1.00`, and `1.25`
- [ ] **B.** The leftmost bar (`Online`) has edges `[0.625, 0.875]`
- [ ] **C.** Adjacent bars within category `i = 1` touch edge-to-edge with zero overlap
- [ ] **D.** The total horizontal span of the 3-bar cluster is `0.50`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `1 - 0.25 = 0.75`, `1`, and `1 + 0.25 = 1.25`.
- **Option B (Correct):** Centered at `0.75` with `width = 0.25`, half-width is `0.125`, giving `[0.625, 0.875]`.
- **Option C (Correct):** `Online` spans `[0.625, 0.875]`, `Store` spans `[0.875, 1.125]`, and `Wholesale` spans `[1.125, 1.375]`, touching cleanly at `0.875` and `1.125`.
- **Option D (Incorrect):** Total horizontal span is `1.375 - 0.625 = 0.75` (`3 × 0.25`), not `0.50`.

</details>

---

### 4. Question

A Matplotlib chart is initialized with `plt.figure(figsize=(12, 5))` at default `100` DPI. What are its pixel dimensions and aspect ratio (`width / height`)?

- [ ] **A.** `1200x500` pixels; aspect ratio `2.40`
- [ ] **B.** `500x1200` pixels; aspect ratio `0.42`
- [ ] **C.** `1200x500` pixels; aspect ratio `1.70`
- [ ] **D.** `2400x1000` pixels; aspect ratio `2.40`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** At `100` DPI, `12 × 100 = 1200` px wide and `5 × 100 = 500` px tall, and `width / height = 12 / 5 = 2.40`.
- **Option B (Incorrect):** Width comes first and height second in `figsize=(width, height)`.
- **Option C (Incorrect):** `12 / 5 = 2.40`, not `1.70`.
- **Option D (Incorrect):** `2400x1000` corresponds to `200` DPI, not `100` DPI.

</details>

---

### 5. Question

An analyst creates a chart with `plt.figure(figsize=(8, 6))` and exports it using `plt.savefig("report.png", dpi=150)` without tight-bbox cropping. How many total pixels (`width_px × height_px`) does the saved image contain? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `1080000`

#### Explanations:
Width in pixels = `8 × 150 = 1200`. Height in pixels = `6 × 150 = 900`. Total pixel count = `1200 × 900 = 1080000`.

</details>

---

### 6. Question

A publication requires a static chart image measuring exactly `1800 × 900` pixels when saved at `dpi=150` (with no tight cropping). Which `figsize=(w, h)` tuple should be passed to `plt.figure()`?

- [ ] **A.** `(18, 9)`
- [ ] **B.** `(12, 6)`
- [ ] **C.** `(9, 18)`
- [ ] **D.** `(15, 7.5)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `(18, 9)` at `150` DPI yields `2700 × 1350` pixels.
- **Option B (Correct):** Dividing target pixels by DPI gives `1800 / 150 = 12` inches width and `900 / 150 = 6` inches height (`figsize=(12, 6)`).
- **Option C (Incorrect):** Swaps width and height and produces `1350 × 2700` pixels.
- **Option D (Incorrect):** `(15, 7.5)` at `150` DPI yields `2250 × 1125` pixels.

</details>

---

### 7. Question

You run `fig, axes = plt.subplots(3, 4, figsize=(16, 9))`. How many total `Axes` objects are in `axes`, and which expression accesses the bottom-right panel?

- [ ] **A.** `7` axes; `axes[2, 3]`
- [ ] **B.** `12` axes; `axes[2, 3]`
- [ ] **C.** `12` axes; `axes[3, 4]`
- [ ] **D.** `12` axes; `axes[11]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Total axes in a `3 × 4` grid is `3 × 4 = 12`, not `3 + 4 = 7`.
- **Option B (Correct):** `3 × 4 = 12` panels in a 2D array of shape `(3, 4)`; with 0-based indexing, the bottom-right cell is `axes[2, 3]`.
- **Option C (Incorrect):** Indices `3` and `4` are out of bounds (`IndexError`).
- **Option D (Incorrect):** `axes` is a 2D `(3, 4)` array, not a 1D array of length 12, so `axes[11]` raises an `IndexError`.

</details>

---

### 8. Question

For `fig, axes = plt.subplots(4, 2, figsize=(10, 12))`, which statements about `axes` are correct? Select all that apply.

- [ ] **A.** `axes.shape` equals `(4, 2)`
- [ ] **B.** Total number of subplot panels equals `8`
- [ ] **C.** The panel in the 3rd row and 2nd column is accessed via `axes[2, 1]`
- [ ] **D.** `axes[0]` directly returns a single `<Axes: >` object ready for `axes[0].bar(...)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `4` rows and `2` columns produce a 2D array of shape `(4, 2)`.
- **Option B (Correct):** `4 × 2 = 8` subplot panels.
- **Option C (Correct):** 0-based indexing maps the 3rd row to index `2` and the 2nd column to index `1`.
- **Option D (Incorrect):** `axes[0]` returns the entire first row (a 1D array of 2 `Axes`), not a single `Axes` object.

</details>

---

### 9. Question

A continuous variable has `min = 12.0` and `max = 92.0`. You plot `plt.hist(data, bins=16)` using equal-width bins across `[12.0, 92.0]`. What is the exact width of each bin?

- [ ] **A.** `4.5`
- [ ] **B.** `5.0`
- [ ] **C.** `5.75`
- [ ] **D.** `8.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `4.5 × 16 = 72.0`, not `80.0`.
- **Option B (Correct):** Bin width = `(max - min) / bins = (92.0 - 12.0) / 16 = 80.0 / 16 = 5.0`.
- **Option C (Incorrect):** `92.0 / 16 = 5.75` forgets to subtract `min = 12.0`.
- **Option D (Incorrect):** `8.0` would correspond to `10` bins (`80 / 10`), not `16`.

</details>

---

### 10. Question

In a probability density histogram (`plt.hist(x, bins=..., density=True)`) of `N = 250` observations with bin width `4.0`, one bin contains `35` observations. What is the exact height (density) of that bin's bar?

- [ ] **A.** `0.035`
- [ ] **B.** `0.140`
- [ ] **C.** `0.0875`
- [ ] **D.** `35.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Density height = `count / (N × bin_width) = 35 / (250 × 4.0) = 35 / 1000 = 0.035`.
- **Option B (Incorrect):** `35 / 250 = 0.140` is the relative frequency (proportion), forgetting to divide by `bin_width = 4.0`.
- **Option C (Incorrect):** `35 / 400 = 0.0875` uses `100` instead of `N = 250`.
- **Option D (Incorrect):** `35.0` is the raw count height when `density=False`.

</details>

---

### 11. Question

A density histogram (`density=True`) constructed from `N = 400` data points has uniform bin width `5.0`. If a particular bar has density height `0.04`, how many observations fall inside that bin?

- [ ] **A.** `16`
- [ ] **B.** `20`
- [ ] **C.** `80`
- [ ] **D.** `100`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `0.04 × 400 = 16` forgets to multiply by `bin_width = 5.0`.
- **Option B (Incorrect):** `0.04 × 500 = 20` does not use the density formula `count = density × N × width`.
- **Option C (Correct):** `proportion = density × bin_width = 0.04 × 5.0 = 0.20` (`20%`). Thus `count = 0.20 × 400 = 80`.
- **Option D (Incorrect):** `100` corresponds to `25%` (`density = 0.05`).

</details>

---

### 12. Question

Consider the following sorted dataset of 9 order values visualized with a box plot:

```rust
[10, 14, 18, 22, 26, 30, 34, 38, 42]
```

Using linear percentile interpolation (`np.percentile(..., [25, 50, 75])`), what is the interquartile range (`IQR = Q3 - Q1`)? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `16`

#### Explanations:
With `n = 9` elements (indices `0` through `8`):
- `Q1` (25th percentile) is at index `0.25 × 8 = 2` -> `18`.
- `Median` (50th percentile) is at index `0.50 × 8 = 4` -> `26`.
- `Q3` (75th percentile) is at index `0.75 × 8 = 6` -> `34`.
- `IQR = Q3 - Q1 = 34 - 18 = 16`.

</details>

---

### 13. Question

For the sorted dataset `[20, 24, 28, 30, 32, 34, 36, 40, 80]` (`n = 9`), compute `Q1`, `Q3`, `IQR`, and the `1.5 × IQR` outlier fences (`np.percentile`). Which statements are correct? Select all that apply.

- [ ] **A.** `Q1 = 28`, `Median = 32`, `Q3 = 36`, and `IQR = 8`
- [ ] **B.** The lower fence is `16.0` and the upper fence is `48.0`
- [ ] **C.** `80` is flagged as an upper outlier (`80 > 48.0`)
- [ ] **D.** `20` is flagged as a lower outlier (`20 < 16.0`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** At indices `2`, `4`, and `6` of the 9-element array, `Q1 = 28`, `Median = 32`, `Q3 = 36`, and `IQR = 36 - 28 = 8`.
- **Option B (Correct):** `1.5 × IQR = 1.5 × 8 = 12.0`. Lower fence = `28 - 12 = 16.0`; upper fence = `36 + 12 = 48.0`.
- **Option C (Correct):** `80 > 48.0`, so `80` lies outside the upper whisker fence and is plotted as an outlier point.
- **Option D (Incorrect):** `20 >= 16.0`, so `20` is inside the lower fence and is not an outlier.

</details>

---

### 14. Question

A pie chart displays four product categories with total sales `[180, 90, 60, 30]`. What are the central angles (in degrees) of the four slices?

- [ ] **A.** `180°, 90°, 60°, 30°`
- [ ] **B.** `200°, 80°, 50°, 30°`
- [ ] **C.** `150°, 100°, 70°, 40°`
- [ ] **D.** `50°, 25°, 16.67°, 8.33°`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Total = `180 + 90 + 60 + 30 = 360`. Since total sales happen to equal `360`, each unit equals `1°`: `(180/360)×360° = 180°`, `90°`, `60°`, and `30°`.
- **Option B (Incorrect):** Values are not proportional to `[180, 90, 60, 30]`.
- **Option C (Incorrect):** Does not preserve the `6:3:2:1` ratio of `[180, 90, 60, 30]`.
- **Option D (Incorrect):** `[50, 25, 16.67, 8.33]` are the percentage shares (summing to `100%`), not angles in degrees (summing to `360°`).

</details>

---

### 15. Question

Using `sales_df` from `data_vis.ipynb` (`North` online = `415`, `South` online = `467`, total online = `882`), what percentage share and central pie angle does the `South` region hold for online sales?

- [ ] **A.** `47.05%` and `169.39°`
- [ ] **B.** `52.95%` and `190.61°`
- [ ] **C.** `56.20%` and `202.32°`
- [ ] **D.** `50.00%` and `180.00°`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `47.05%` and `169.39°` correspond to `North` (`415 / 882`), not `South`.
- **Option B (Correct):** `South` share = `467 / 882 × 100 = 52.9478...% ≈ 52.95%`, and central angle = `(467 / 882) × 360° = 190.6122...° ≈ 190.61°`.
- **Option C (Incorrect):** Overstates `South`'s share.
- **Option D (Incorrect):** `467 != 415`, so the split is not `50/50`.

</details>

---

### 16. Question

Two bars with actual values `200` and `220` are plotted on a truncated y-axis starting at `190` (`set_ylim(190, 230)`). How many times taller does the `220` bar look compared to the `200` bar on the truncated chart versus an honest chart starting at `0`?

- [ ] **A.** `3.00×` taller on the truncated chart vs. `1.10×` taller on an honest chart
- [ ] **B.** `2.00×` taller on the truncated chart vs. `1.20×` taller on an honest chart
- [ ] **C.** `1.10×` taller on the truncated chart vs. `3.00×` taller on an honest chart
- [ ] **D.** `1.50×` taller on the truncated chart vs. `1.10×` taller on an honest chart

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Above baseline `190`, the visible heights are `200 - 190 = 10` and `220 - 190 = 30`, giving visual ratio `30 / 10 = 3.00×` (an apparent +200% jump), whereas the true ratio from zero is `220 / 200 = 1.10×` (+10%).
- **Option B (Incorrect):** Visible heights are `10` and `30`, not `10` and `20`.
- **Option C (Incorrect):** Reverses the truncated and honest ratios.
- **Option D (Incorrect):** `1.50×` corresponds to `baseline = 180` (`40 / 20 = 2.00` or `baseline = 160` -> `60/40 = 1.50`), not `190`.

</details>

---

### 17. Question

Consider the following `4 × 4` correlation heatmap matrix across four student metrics (`Hours`, `Practice`, `Attendance`, `Score`):

| Metric | Hours | Practice | Attendance | Score |
| :--- | :---: | :---: | :---: | :---: |
| **Hours** | `1.00` | `0.78` | `0.55` | `0.92` |
| **Practice** | `0.78` | `1.00` | `0.40` | `0.84` |
| **Attendance** | `0.55` | `0.40` | `1.00` | `0.65` |
| **Score** | `0.92` | `0.84` | `0.65` | `1.00` |

Which statements about this correlation matrix are true? Select all that apply.

- [ ] **A.** The strongest positive correlation between two distinct metrics is between `Hours` and `Score` (`r = 0.92`)
- [ ] **B.** Every diagonal cell equals `1.00` because every variable correlates perfectly with itself
- [ ] **C.** There are `6` unique off-diagonal variable pairs (`4 × 3 / 2`) because the matrix is symmetric (`r(A, B) = r(B, A)`)
- [ ] **D.** `Attendance` correlates more strongly with `Practice` (`0.40`) than with `Hours` (`0.55`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Among all off-diagonal pairs, `0.92` (`Hours` vs `Score`) is the largest.
- **Option B (Correct):** Self-correlation on the main diagonal is always `1.00`.
- **Option C (Correct):** An `n × n` symmetric correlation matrix has `n(n - 1) / 2 = 4 × 3 / 2 = 6` unique pairs.
- **Option D (Incorrect):** `0.40 < 0.55`, so `Attendance` correlates *less* strongly with `Practice` than with `Hours`.

</details>

---

### 18. Question

From the correlation heatmap in Question 17, `Hours` and `Score` have Pearson correlation `r = 0.92`. If an analyst overlays an OLS linear trendline (`px.scatter(..., trendline="ols")`) predicting `Score` from `Hours`, what is the exact coefficient of determination (`R² = r²`) rounded to 4 decimal places?

- [ ] **A.** `0.8464`
- [ ] **B.** `0.9592`
- [ ] **C.** `0.4600`
- [ ] **D.** `1.8400`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** For simple linear regression with one predictor, `R² = r² = 0.92² = 0.8464` (`84.64%` of variance in `Score` explained).
- **Option B (Incorrect):** `√0.92 ≈ 0.9592` takes the square root instead of squaring `r`.
- **Option C (Incorrect):** `0.92 / 2 = 0.4600` divides by 2 instead of squaring.
- **Option D (Incorrect):** `0.92 × 2 = 1.8400` doubles `r` and exceeds the `[0, 1]` bounds of `R²`.

</details>

---

### 19. Question

In `data_vis.ipynb` Cell 38 (`study_df`), the 15 scatter points have `hours_studied = [1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 7, 8, 8, 9, 10]` and `exam_score = [42, 48, 50, 55, 58, 60, 62, 65, 68, 72, 78, 82, 85, 90, 95]`. What are the overall means (`hours_studied`, `exam_score`) across all 15 points?

- [ ] **A.** `5.13` hours and `67.33` score
- [ ] **B.** `5.50` hours and `68.50` score
- [ ] **C.** `4.80` hours and `65.40` score
- [ ] **D.** `6.00` hours and `70.00` score

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `sum(hours_studied) = 1+2+2+3+3+4+4+5+5+6+7+8+8+9+10 = 77`, so `77 / 15 = 5.1333 ≈ 5.13`. `sum(exam_score) = 42+48+50+55+58+60+62+65+68+72+78+82+85+90+95 = 1010`, so `1010 / 15 = 67.3333 ≈ 67.33`.
- **Option B (Incorrect):** Corresponds to sums `82.5` and `1027.5`.
- **Option C (Incorrect):** `4.80` and `65.40` are the means for the `Physics` subset only (`5` points), not all `15` points.
- **Option D (Incorrect):** Overstates both sums (`90` and `1050`).

</details>

---

### 20. Question

In `data_vis.ipynb` Cell 2, `sales_df` has `online = [120, 135, 150, 142, 160, 175]` and `store = [80, 90, 95, 88, 100, 110]`. What is the combined grand total (`online + store`) across all 6 months? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `1445`

#### Explanations:
`sum(online) = 120 + 135 + 150 + 142 + 160 + 175 = 882`.
`sum(store) = 80 + 90 + 95 + 88 + 100 + 110 = 563`.
Combined grand total = `882 + 563 = 1445`.

</details>

---

### 21. Question

Analyze the following 11 sorted numeric observations for a box plot (`np.percentile` linear interpolation):

```rust
[5, 22, 25, 28, 30, 32, 34, 36, 38, 60, 72]
```

Which statements accurately compute `Q1`, `Q3`, `IQR`, and the outlier fences? Select all that apply.

- [ ] **A.** `Q1 = 26.5`, `Median = 32.0`, `Q3 = 37.0`, and `IQR = 10.5`
- [ ] **B.** Lower fence = `10.75` and upper fence = `52.75`
- [ ] **C.** Exactly `3` values (`5`, `60`, `72`) are flagged as outliers outside `[10.75, 52.75]`
- [ ] **D.** Only `1` value (`72`) is flagged as an outlier

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** With `n = 11` (indices `0..10`): `Q1` is at `0.25 × 10 = 2.5` -> `(25 + 28)/2 = 26.5`; `Median` at index `5` -> `32.0`; `Q3` at `0.75 × 10 = 7.5` -> `(36 + 38)/2 = 37.0`; `IQR = 37.0 - 26.5 = 10.5`.
- **Option B (Correct):** `1.5 × IQR = 1.5 × 10.5 = 15.75`. Lower fence = `26.5 - 15.75 = 10.75`; upper fence = `37.0 + 15.75 = 52.75`.
- **Option C (Correct):** `5 < 10.75` (1 lower outlier), while `60 > 52.75` and `72 > 52.75` (2 upper outliers), totaling `3` outliers.
- **Option D (Incorrect):** Both `5` (below lower fence) and `60` (above upper fence) are also outside the fences.

</details>

---

### 22. Question

In a grouped bar chart with `x = [0, 1]` (`North` at `0`, `South` at `1`), `width = 0.35`, `online` at `i - width/2`, and `store` at `i + width/2`, what is the exact empty gap between the right edge of `North`'s `store` bar and the left edge of `South`'s `online` bar?

- [ ] **A.** `0.15`
- [ ] **B.** `0.30`
- [ ] **C.** `0.35`
- [ ] **D.** `0.65`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `0.15` is half of the actual gap.
- **Option B (Correct):** `North` `store` bar is centered at `0 + 0.175 = 0.175`, so its right edge is `0.175 + 0.175 = 0.35`. `South` `online` bar is centered at `1 - 0.175 = 0.825`, so its left edge is `0.825 - 0.175 = 0.65`. The gap is `0.65 - 0.35 = 0.30` (equivalently `1 - 2 × width`).
- **Option C (Incorrect):** `0.35` is the width of one bar and also the right edge of `North`'s `store` bar.
- **Option D (Incorrect):** `0.65` is the left edge of `South`'s `online` bar, not the gap width.

</details>

---

### 23. Question

A histogram of `150` exam scores uses `6` equal-width bins spanning `[0, 60]` with frequencies `[12, 28, 45, 35, 20, 10]` for `[0,10), [10,20), [20,30), [30,40), [40,50), [50,60]`. Which multi-step calculations are correct? Select all that apply.

- [ ] **A.** Each bin has width `10`
- [ ] **B.** The density height (`density=True`) of the modal bin `[20, 30)` is `0.030`
- [ ] **C.** Approximately `43.33%` of observations (`65 / 150`) fall in scores `≥ 30`
- [ ] **D.** The cumulative count below `20` (`[0, 20)`) is `85`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `(60 - 0) / 6 = 10`.
- **Option B (Correct):** `45 / (150 × 10) = 45 / 1500 = 0.030`.
- **Option C (Correct):** Scores `≥ 30` sum across the last three bins: `35 + 20 + 10 = 65`, and `65 / 150 × 100 = 43.333...% ≈ 43.33%`.
- **Option D (Incorrect):** `[0, 20)` sums the first two bins: `12 + 28 = 40`, whereas `85` includes the third bin `[20, 30)` (`12 + 28 + 45 = 85`).

</details>

---

### 24. Question

Five regional categories have sales `[120, 180, 90, 60, 150]`, visualized in a pie chart. Which statements accurately match the percentages and central angles? Select all that apply.

- [ ] **A.** Total sales across all 5 categories equal `600`
- [ ] **B.** Category 2 (`180`) represents `30%` of the total and spans `108°`
- [ ] **C.** Category 4 (`60`) represents `10%` of the total and spans `36°`
- [ ] **D.** Category 1 (`120`) and Category 5 (`150`) combined span `180°`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `120 + 180 + 90 + 60 + 150 = 600`.
- **Option B (Correct):** `180 / 600 = 30%`, and `0.30 × 360° = 108°`.
- **Option C (Correct):** `60 / 600 = 10%`, and `0.10 × 360° = 36°`.
- **Option D (Incorrect):** Combined share is `(120 + 150) / 600 = 270 / 600 = 45%`, which spans `0.45 × 360° = 162°`, not `180°`.

</details>

---

### 25. Question

In `Notes.md` and `data_vis.ipynb` Cell 45, synthetic order values are drawn via `np.random.lognormal(mean=3.5, sigma=0.8, size=500)`. Using the analytical log-normal formulas (`median = e^μ` and `theoretical mean = e^(μ + σ²/2)`), what are the theoretical median and mean of this distribution?

- [ ] **A.** Theoretical median `3.50` and theoretical mean `3.82`
- [ ] **B.** Theoretical median `33.12` and theoretical mean `45.60`
- [ ] **C.** Theoretical median `45.60` and theoretical mean `33.12`
- [ ] **D.** Theoretical median `12.25` and theoretical mean `24.50`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `3.50` and `3.82` are `μ` and `μ + σ²/2` in log-space before exponentiating with `e^(...)`.
- **Option B (Correct):** `e^3.5 ≈ 33.1155 ≈ 33.12`, and `μ + σ²/2 = 3.5 + 0.64/2 = 3.82`, giving `e^3.82 ≈ 45.6042 ≈ 45.60` (closely matching the sample means `46.20` and `47.42` observed in Python for `size=500`).
- **Option C (Incorrect):** Swaps the theoretical median and mean; in a right-skewed log-normal distribution, the mean exceeds the median.
- **Option D (Incorrect):** Does not apply the exponential transformation `e^μ` and `e^(μ + σ²/2)`.

</details>

---
### 26. Question

Consider the following 13 sorted data values visualized in a box plot:

```rust
[12, 30, 34, 36, 38, 40, 42, 44, 46, 48, 50, 70, 85]
```

Compute `Q1`, `Median`, `Q3`, `IQR`, and the `1.5 × IQR` outlier fences (`np.percentile`). How many values are flagged as outliers outside the fences?

- [ ] **A.** `1` outlier (`85` only)
- [ ] **B.** `2` outliers (`70` and `85`)
- [ ] **C.** `3` outliers (`12`, `70`, and `85`)
- [ ] **D.** `0` outliers (all 13 values fall inside the whiskers)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Both `12` (below the lower fence) and `70` (above the upper fence) also fall outside `[18.0, 66.0]`.
- **Option B (Incorrect):** Misses `12` on the lower tail (`12 < 18.0`).
- **Option C (Correct):** With `n = 13` (indices `0..12`), `Q1` is index `3` (`36`), `Median` is index `6` (`42`), and `Q3` is index `9` (`48`). Thus `IQR = 48 - 36 = 12`, and `1.5 × IQR = 18`. Lower fence = `36 - 18 = 18`; upper fence = `48 + 18 = 66`. Values outside `[18, 66]` are `12`, `70`, and `85` (`3` outliers).
- **Option D (Incorrect):** `12`, `70`, and `85` exceed the `1.5 × IQR` whisker bounds.

</details>

---

### 27. Question

An analyst plots a `5 × 5` correlation heatmap across 5 numerical features (`A, B, C, D, E`). Which quantitative properties hold for every valid `5 × 5` Pearson correlation matrix? Select all that apply.

- [ ] **A.** Total number of cells in the heatmap grid is `25`
- [ ] **B.** The trace (sum of the `5` diagonal cells) equals `5.0`
- [ ] **C.** There are `10` unique off-diagonal variable pairs (`5 × 4 / 2`)
- [ ] **D.** Off-diagonal entries can validly take values up to `+2.0` if variance is high

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** A `5 × 5` matrix has `5 × 5 = 25` grid cells.
- **Option B (Correct):** Each of the 5 diagonal self-correlations equals `1.0`, summing to `5.0`.
- **Option C (Correct):** Symmetry implies `n(n - 1) / 2 = 5 × 4 / 2 = 10` unique pairs (20 off-diagonal cells total).
- **Option D (Incorrect):** Pearson correlation is strictly bounded between `-1.0` and `+1.0`.

</details>

---

### 28. Question

Two quarterly revenue values `[85, 95]` (in ₹ lakhs) are plotted on a truncated bar chart with `set_ylim(80, 100)`. How many times taller does the `95` bar appear relative to the `85` bar on the truncated chart? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `3`

#### Explanations:
Above the truncated baseline of `80`, the visible bar heights are `85 - 80 = 5` and `95 - 80 = 15`. The apparent height ratio is `15 / 5 = 3` (even though the true ratio from `0` is `95 / 85 ≈ 1.12`).

</details>

---

### 29. Question

A `2 × 3` subplot dashboard is initialized with `fig, axes = plt.subplots(2, 3, figsize=(15, 6))`. Ignoring inner margins, what is the approximate inch dimensions (`width × height`) and aspect ratio (`width / height`) allotted to each individual subplot cell?

- [ ] **A.** `5.0 × 3.0` inches per panel; aspect ratio `1.67`
- [ ] **B.** `7.5 × 2.0` inches per panel; aspect ratio `3.75`
- [ ] **C.** `3.0 × 5.0` inches per panel; aspect ratio `0.60`
- [ ] **D.** `15.0 × 6.0` inches per panel; aspect ratio `2.50`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Dividing total `15` inches across `3` columns gives `15 / 3 = 5.0` inches width per cell; dividing total `6` inches across `2` rows gives `6 / 2 = 3.0` inches height per cell. Aspect ratio = `5.0 / 3.0 ≈ 1.67`.
- **Option B (Incorrect):** Divides width by `nrows = 2` and height by `ncols = 3` (swapped).
- **Option C (Incorrect):** Swaps width and height.
- **Option D (Incorrect):** `15.0 × 6.0` is the total figure size across all 6 panels, not per-panel dimensions.

</details>

---

### 30. Question

In `sales_df` (`online` total = `882`, `store` total = `563`, combined grand total = `1445`), which channel percentage shares across H1 2026 are accurate? Select all that apply.

- [ ] **A.** `online` accounts for `61.04%` of total H1 units sold
- [ ] **B.** `store` accounts for `38.96%` of total H1 units sold
- [ ] **C.** `online` outsold `store` by `319` total units across H1
- [ ] **D.** `online` and `store` shares sum to `95.00%`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `882 / 1445 × 100 = 61.038...% ≈ 61.04%`.
- **Option B (Correct):** `563 / 1445 × 100 = 38.961...% ≈ 38.96%`.
- **Option C (Correct):** `882 - 563 = 319` units.
- **Option D (Incorrect):** Exhaustive shares sum to `61.04% + 38.96% = 100.00%`.

</details>

---

### 31. Question

A histogram displays `300` test scores across `6` equal-width bins `[40,50), [50,60), [60,70), [70,80), [80,90), [90,100]` with bar counts `[15, 30, 75, 90, 60, 30]`. Which quantitative statements are true? Select all that apply.

- [ ] **A.** Percentage of students scoring in `[60, 80)` is `55.0%`
- [ ] **B.** Under `density=True`, the `[70, 80)` bar has height `0.030`
- [ ] **C.** Under `density=True`, the `[40, 50)` bar has height `0.005`
- [ ] **D.** The total area of all 6 bars under `density=True` equals `300.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `[60, 80)` covers `[60, 70)` (`75`) and `[70, 80)` (`90`), totaling `165 / 300 = 55.0%`.
- **Option B (Correct):** Width = `10`; `90 / (300 × 10) = 90 / 3000 = 0.030`.
- **Option C (Correct):** `15 / (300 × 10) = 15 / 3000 = 0.005`.
- **Option D (Incorrect):** A probability density histogram always integrates to a total bar area of `1.0` (`∑ (count / (N × w)) × w = 1.0`), not `300.0`.

</details>

---

### 32. Question

A pie chart shows 4 regional revenues `[North: 180, South: 270, East: 90, West: 180]` (total `720`). In the following quarter, `West` doubles from `180` to `360` while `North`, `South`, and `East` stay unchanged. By how many degrees does `South`'s pie slice shrink?

- [ ] **A.** Shrinks by `27°` (from `135°` down to `108°`)
- [ ] **B.** Shrinks by `15°` (from `135°` down to `120°`)
- [ ] **C.** Remains unchanged at `135°` because `South` stayed at `270`
- [ ] **D.** Shrinks by `45°` (from `135°` down to `90°`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Initially, `South` angle = `(270 / 720) × 360° = 135°`. When `West` doubles (`+180`), the new total becomes `720 + 180 = 900`, so `South`'s new angle is `(270 / 900) × 360° = 108°`. Shrinkage = `135° - 108° = 27°`.
- **Option B (Incorrect):** `120°` corresponds to `33.33%`, whereas `270 / 900 = 30%`.
- **Option C (Incorrect):** Pie charts encode relative proportions of the whole; increasing one category shrinks every other slice's percentage and angle.
- **Option D (Incorrect):** `90°` corresponds to `25%` (`270 / 1080`), not `270 / 900`.

</details>

---

### 33. Question

A grouped bar chart plots `4` categories (`i = 0, 1, 2, 3`) with `3` bar series at `i - width`, `i`, and `i + width` using `width = 0.25`. Which calculations are accurate? Select all that apply.

- [ ] **A.** Total number of bars plotted is `12`
- [ ] **B.** At category `i = 3`, the three bar centers are `2.75`, `3.00`, and `3.25`
- [ ] **C.** The empty horizontal gap between the rightmost bar of category `i` and the leftmost bar of category `i + 1` is `0.25`
- [ ] **D.** At category `i = 0`, the leftmost bar spans `[-0.25, 0.00]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `4 categories × 3 series = 12` bars.
- **Option B (Correct):** `3 - 0.25 = 2.75`, `3.00`, and `3 + 0.25 = 3.25`.
- **Option C (Correct):** Right edge of category `i`'s rightmost bar is `(i + 0.25) + 0.125 = i + 0.375`. Left edge of category `i + 1`'s leftmost bar is `(i + 1 - 0.25) - 0.125 = i + 0.625`. Gap = `0.625 - 0.375 = 0.25`.
- **Option D (Incorrect):** At `i = 0`, the leftmost bar is centered at `-0.25` with half-width `0.125`, so it spans `[-0.375, -0.125]`.

</details>

---

### 34. Question

In `data_vis.ipynb` Cell 38 (`study_df`), the subject means are `Math: (2.2 hrs, 50.6 score)` and `Chemistry: (8.4 hrs, 86.0 score)`. What is the difference in mean score (`Chemistry - Math`) and the slope between those two subject centroids (`Δscore / Δhours`)?

- [ ] **A.** Difference `35.4` points; centroid slope `5.71` points/hour
- [ ] **B.** Difference `30.0` points; centroid slope `4.84` points/hour
- [ ] **C.** Difference `35.4` points; centroid slope `6.20` points/hour
- [ ] **D.** Difference `20.6` points; centroid slope `3.32` points/hour

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `Δscore = 86.0 - 50.6 = 35.4` points. `Δhours = 8.4 - 2.2 = 6.2` hours. Slope = `35.4 / 6.2 = 5.7096... ≈ 5.71` points per study hour.
- **Option B (Incorrect):** `30.0` miscalculates `86.0 - 50.6`.
- **Option C (Incorrect):** `6.20` is `Δhours`, not the ratio `Δscore / Δhours`.
- **Option D (Incorrect):** `20.6` equals `86.0 - 65.4` (`Chemistry - Physics`), not `Chemistry - Math`.

</details>

---

### 35. Question

Consider this `3 × 3` correlation matrix computed before rendering a heatmap of `sales_df` metrics (`online`, `store`, `returns`):

| Metric | online | store | returns |
| :--- | :---: | :---: | :---: |
| **online** | `1.00` | `0.85` | `-0.42` |
| **store** | `0.85` | `1.00` | `-0.30` |
| **returns** | `-0.42` | `-0.30` | `1.00` |

Which quantitative interpretations are true? Select all that apply.

- [ ] **A.** `online` and `store` move strongly together (`r = +0.85`, `R² = 0.7225`)
- [ ] **B.** `returns` has a negative correlation with both `online` (`-0.42`) and `store` (`-0.30`)
- [ ] **C.** The sum of all `9` cells in this `3 × 3` symmetric matrix equals `3.26`
- [ ] **D.** Because `-0.42` is negative, `online` and `returns` are weaker in absolute correlation than `store` and `returns` (`|-0.42| < |-0.30|`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `0.85² = 0.7225`, showing strong positive co-movement.
- **Option B (Correct):** Both off-diagonal correlations involving `returns` are negative (`-0.42` and `-0.30`).
- **Option C (Correct):** Sum = `3 × 1.00 + 2 × (0.85 - 0.42 - 0.30) = 3.00 + 2 × (0.13) = 3.26`.
- **Option D (Incorrect):** Correlation strength depends on magnitude (`|r|`), and `|-0.42| = 0.42 > |-0.30| = 0.30`.

</details>

---

### 36. Question

Trace the execution of the following loop-based figure export pipeline:

```python
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
for m in months:
    plt.figure(figsize=(8, 4))
    plt.bar([m], [100])
    plt.savefig(f"{m}.png", dpi=150)
    plt.close()
```

How many PNG files are saved, what are the pixel dimensions (`w × h`) of each PNG, and how many figures remain open in memory after the loop completes?

- [ ] **A.** `6` files; `1200 × 600` pixels each; `0` open figures in memory
- [ ] **B.** `6` files; `800 × 400` pixels each; `6` open figures in memory
- [ ] **C.** `1` file (`Jun.png`); `1200 × 600` pixels; `0` open figures in memory
- [ ] **D.** `6` files; `1200 × 600` pixels each; `1` open figure in memory

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `months` has `6` items, creating `6` separate PNGs (`Jan.png`..`Jun.png`). Each has `8 × 150 = 1200` by `4 × 150 = 600` pixels, and `plt.close()` closes every figure at the end of each iteration so `0` remain open.
- **Option B (Incorrect):** `dpi=150` produces `1200 × 600` (not `800 × 400`), and `plt.close()` prevents open-figure accumulation.
- **Option C (Incorrect):** Each iteration writes to a distinct filename `f"{m}.png"`, so none are overwritten.
- **Option D (Incorrect):** `plt.close()` runs inside the loop on every iteration, leaving `0` figures open.

</details>

---

### 37. Question

Trace the following nested subplot loop:

```python
fig, axes = plt.subplots(3, 3, figsize=(9, 9))
plotted = 0
for r in range(3):
    for c in range(3):
        if r != c:
            axes[r, c].plot([1, 2], [r, c])
            plotted += 1
```

What exact integer value does `plotted` hold when the loop finishes? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `6`

#### Explanations:
The `3 × 3` grid has `9` cells. The condition `r != c` skips the `3` main-diagonal cells `(0,0)`, `(1,1)`, and `(2,2)`, plotting on the remaining `9 - 3 = 6` off-diagonal axes.

</details>

---

### 38. Question

Trace this Pandas aggregation code from `data_vis.ipynb` Cell 22–23:

```python
sales_df = pd.DataFrame({
    "month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
    "online":  [120, 135, 150, 142, 160, 175],
    "store":   [80,  90,  95,  88,  100, 110],
    "region":  ["North", "North", "South", "South", "North", "South"]
})
rt = sales_df.groupby("region")[["online", "store"]].sum()
print(rt.shape, list(rt.index), rt.loc["South", "online"] - rt.loc["North", "online"])
```

What exact `shape`, `index`, and `online` difference are printed by the `groupby` summary?

- [ ] **A.** `(2, 2) ['North', 'South'] 52`
- [ ] **B.** `(2, 3) ['South', 'North'] 52`
- [ ] **C.** `(2, 2) ['North', 'South'] 23`
- [ ] **D.** `(6, 2) ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun'] 55`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `rt` has `2` rows (`['North', 'South']` sorted alphabetically) and `2` columns (`['online', 'store']`), so `rt.shape == (2, 2)`. `South` online = `150+142+175 = 467`; `North` online = `120+135+160 = 415`; `467 - 415 = 52`.
- **Option B (Incorrect):** `rt` has `2` columns (not `3`) and `groupby` sorts `'North'` before `'South'`.
- **Option C (Incorrect):** `23` is `South store - North store` (`293 - 270 = 23`), not `online`.
- **Option D (Incorrect):** Grouping by `region` reduces 6 month rows into 2 region rows.

</details>

---

### 39. Question

Trace the filtered DataFrame plotting snippet below using `sales_df` from Question 38:

```python
filtered = sales_df[sales_df["online"] >= 150]
plt.bar(filtered["month"], filtered["store"])
print(len(filtered), list(filtered["month"]), filtered["store"].sum())
```

What exact length, month list, and `store` sum are printed by the filtered snippet?

- [ ] **A.** `3 ['Mar', 'May', 'Jun'] 305`
- [ ] **B.** `4 ['Mar', 'Apr', 'May', 'Jun'] 393`
- [ ] **C.** `2 ['May', 'Jun'] 210`
- [ ] **D.** `3 ['Mar', 'May', 'Jun'] 485`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Months with `online >= 150` are `Mar` (`150`, store `95`), `May` (`160`, store `100`), and `Jun` (`175`, store `110`). Length is `3`, months are `['Mar', 'May', 'Jun']`, and `store` sum is `95 + 100 + 110 = 305`.
- **Option B (Incorrect):** `Apr` has `online = 142 < 150`, so it is excluded.
- **Option C (Incorrect):** `150 >= 150` is `True`, so `Mar` is included.
- **Option D (Incorrect):** `485` is `filtered["online"].sum()` (`150+160+175`), not `filtered["store"].sum()`.

</details>

---

### 40. Question

Trace the following loop over `study_df` (`data_vis.ipynb` Cell 38):

```python
study_df = pd.DataFrame({
    "hours_studied": [1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 7, 8, 8, 9, 10],
    "exam_score":    [42, 48, 50, 55, 58, 60, 62, 65, 68, 72, 78, 82, 85, 90, 95],
    "subject":       ["Math"]*5 + ["Physics"]*5 + ["Chemistry"]*5
})
res = []
for subj, grp in study_df.groupby("subject"):
    plt.scatter(grp["hours_studied"], grp["exam_score"], label=subj)
    res.append((subj, int(grp["exam_score"].max() - grp["exam_score"].min())))
print(res)
```

What exact list `res` is printed?

- [ ] **A.** `[('Chemistry', 17), ('Math', 16), ('Physics', 12)]`
- [ ] **B.** `[('Math', 16), ('Physics', 12), ('Chemistry', 17)]`
- [ ] **C.** `[('Chemistry', 95), ('Math', 58), ('Physics', 72)]`
- [ ] **D.** `[('Chemistry', 16), ('Math', 17), ('Physics', 12)]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `groupby("subject")` iterates alphabetically: `Chemistry` (`95 - 78 = 17`), `Math` (`58 - 42 = 16`), `Physics` (`72 - 60 = 12`).
- **Option B (Incorrect):** Uses appearance order (`Math`, `Physics`, `Chemistry`) instead of `groupby`'s default alphabetical order.
- **Option C (Incorrect):** Lists each subject's `max()` rather than `max() - min()`.
- **Option D (Incorrect):** Swaps the ranges of `Chemistry` (`17`) and `Math` (`16`).

</details>

---

### 41. Question

Trace the exact figure descriptions emitted by `data_vis.ipynb` Cell 6, Cell 7, and Cell 8:

```python
# Snippet X
plt.figure(figsize=(9, 4))
plt.plot(sales_df["month"], sales_df["online"])
plt.show()
plt.plot(sales_df["month"], sales_df["store"])
plt.show()
```

Which `<Figure size ...>` outputs appear in order when Snippet X runs?

- [ ] **A.** `<Figure size 900x400 with 1 Axes>` followed by `<Figure size 640x480 with 1 Axes>`
- [ ] **B.** `<Figure size 900x400 with 1 Axes>` followed by `<Figure size 900x400 with 1 Axes>`
- [ ] **C.** Only `<Figure size 900x400 with 2 Axes>`
- [ ] **D.** `<Figure size 640x480 with 1 Axes>` followed by `<Figure size 900x400 with 1 Axes>`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** First `plt.show()` renders the `(9, 4)` figure (`900x400`). Because no `plt.figure(figsize=...)` is called before the second `plt.plot()`, Matplotlib starts a new figure with default `(6.4, 4.8)` inches (`640x480`).
- **Option B (Incorrect):** `figsize=(9, 4)` applies only to the first figure until `plt.show()` closes it.
- **Option C (Incorrect):** `plt.show()` separates the two calls into two distinct 1-axes figures, not one 2-axes figure.
- **Option D (Incorrect):** Reverses the order of sizes.

</details>

---

### 42. Question

Trace the NumPy histogram binning output used internally by `plt.hist()`:

```python
import numpy as np
data = [10, 15, 20, 22, 25, 30, 35, 40]
counts, edges = np.histogram(data, bins=3)
print("counts:", counts.tolist(), "edges:", edges.tolist())
```

What exact `counts` and `edges` are printed (noting NumPy's half-open `[a, b)` intervals except the final closed `[c, d]` bin)?

- [ ] **A.** `counts: [2, 3, 3]`, `edges: [10.0, 20.0, 30.0, 40.0]`
- [ ] **B.** `counts: [3, 2, 3]`, `edges: [10.0, 20.0, 30.0, 40.0]`
- [ ] **C.** `counts: [2, 2, 4]`, `edges: [10.0, 20.0, 30.0, 40.0]`
- [ ] **D.** `counts: [2, 3, 2]`, `edges: [10.0, 20.0, 30.0, 40.0]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `edges` splits `[10, 40]` into 3 width-10 bins: `[10, 20)` holds `{10, 15}` -> `2`; `[20, 30)` holds `{20, 22, 25}` -> `3`; final closed bin `[30, 40]` holds `{30, 35, 40}` -> `3`.
- **Option B (Incorrect):** `20` falls into `[20, 30)`, not `[10, 20)`.
- **Option C (Incorrect):** `{20, 22, 25}` has `3` items in `[20, 30)` and `{30, 35, 40}` has `3` items in `[30, 40]`, so `[2, 2, 4]` misplaces `25` into the third bin.
- **Option D (Incorrect):** Sums to `7` instead of `8`, dropping `40` from the closed upper edge.

</details>

---

### 43. Question

Trace the explicit bin-edge histogram below:

```python
import numpy as np
scores = [5, 12, 18, 20, 24, 29, 30, 35, 45]
counts, edges = np.histogram(scores, bins=[0, 15, 30, 45])
print(counts.tolist())
```

What exact list is printed?

- [ ] **A.** `[2, 4, 3]`
- [ ] **B.** `[2, 5, 2]`
- [ ] **C.** `[3, 3, 3]`
- [ ] **D.** `[2, 4, 2]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Bin `[0, 15)` contains `{5, 12}` -> `2`. Bin `[15, 30)` contains `{18, 20, 24, 29}` -> `4`. Final closed bin `[30, 45]` contains `{30, 35, 45}` -> `3`. Output: `[2, 4, 3]`.
- **Option B (Incorrect):** `30` belongs to `[30, 45]`, not `[15, 30)`.
- **Option C (Incorrect):** `18` exceeds `15`, so it is in bin 2, not bin 1.
- **Option D (Incorrect):** Drops `45` from the closed final bin `[30, 45]`.

</details>

---

### 44. Question

Trace the following Matplotlib color-cycle and legend tracing snippet:

```python
fig, ax = plt.subplots(figsize=(6, 4))
for idx, col in enumerate(["online", "store"]):
    ax.plot(sales_df["month"], sales_df[col], label=col)
lines = ax.get_lines()
print(len(lines), len(lines[0].get_xdata()))
```

What is the product `len(lines) * len(lines[0].get_xdata())` printed from `sales_df` (6 months)? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `12`

#### Explanations:
The loop calls `ax.plot(...)` twice (`"online"` and `"store"`), so `len(lines) == 2`. Each line plots the `6` months of `sales_df`, so `len(lines[0].get_xdata()) == 6`. Product = `2 × 6 = 12`.

</details>

---

### 45. Question

Trace the following `plt.subplots` code and identify which statements hold after execution:

```python
fig, axes = plt.subplots(2, 2, figsize=(10, 6))
axes[0, 0].plot([1, 2, 3], [10, 20, 30], label="A")
axes[0, 1].bar(["X", "Y"], [5, 15])
axes[1, 0].scatter([1, 2, 3, 4], [2, 4, 6, 8])
axes[1, 1].hist([1, 2, 2, 3, 4, 4, 4], bins=4)
```

Which statements accurately trace the objects inside `fig` and `axes`? Select all that apply.

- [ ] **A.** `len(fig.axes)` equals `4`
- [ ] **B.** `axes[0, 0].get_legend_handles_labels()[1]` returns `['A']`
- [ ] **C.** `len(axes[0, 1].patches)` (number of bar rectangles) equals `2`
- [ ] **D.** `len(axes[1, 1].patches)` (number of histogram bar rectangles) equals `7`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** A `2 × 2` grid registers `4` `Axes` objects in `fig.axes`.
- **Option B (Correct):** Only `axes[0, 0]` has a labeled artist (`label="A"`), so its legend label list is `['A']`.
- **Option C (Correct):** `bar(["X", "Y"], [5, 15])` creates `2` rectangle patches.
- **Option D (Incorrect):** `hist(..., bins=4)` creates `4` bin rectangle patches (one per bin), not `7` (which is the number of data points).

</details>

---

### 46. Question

Trace this conditional subplot-filling loop:

```python
fig, axes = plt.subplots(2, 3, figsize=(12, 6))
count = 0
for r in range(2):
    for c in range(3):
        idx = r * 3 + c
        if idx % 2 == 0:
            axes[r, c].bar(["A", "B"], [idx + 1, idx + 2])
            count += 1
```

Which coordinates `(r, c)` are plotted, and how many panels remain empty?

- [ ] **A.** `(0, 0)`, `(0, 2)`, and `(1, 1)` are plotted (`count = 3`); `3` panels remain empty
- [ ] **B.** `(0, 0)`, `(0, 1)`, and `(1, 0)` are plotted (`count = 3`); `3` panels remain empty
- [ ] **C.** `(0, 0)` and `(1, 1)` are plotted (`count = 2`); `4` panels remain empty
- [ ] **D.** `(0, 1)`, `(1, 0)`, and `(1, 2)` are plotted (`count = 3`); `3` panels remain empty

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Linear indices `idx = r * 3 + c`: `(0,0)->0`, `(0,1)->1`, `(0,2)->2`, `(1,0)->3`, `(1,1)->4`, `(1,2)->5`. Even indices (`0, 2, 4`) correspond to `(0, 0)`, `(0, 2)`, and `(1, 1)`, leaving `6 - 3 = 3` empty panels.
- **Option B (Incorrect):** `(0, 1)` has `idx = 1` (odd) and `(1, 0)` has `idx = 3` (odd).
- **Option C (Incorrect):** Omits `(0, 2)` where `idx = 2` is even.
- **Option D (Incorrect):** `(0, 1)`, `(1, 0)`, and `(1, 2)` are the *odd* indices (`1, 3, 5`).

</details>

---

### 47. Question

Trace this manual multi-series bar loop across 3 regions (`North`, `South`, `East`) and 2 channels (`online`, `store`):

```python
regions = ["North", "South", "East"]
series = ["online", "store"]
width = 0.4
x = range(len(regions))
centers = []
for s_idx, name in enumerate(series):
    offset = -width/2 if s_idx == 0 else width/2
    pos = [i + offset for i in x]
    centers.extend(pos)
print(centers)
```

What exact list `centers` is printed?

- [ ] **A.** `[-0.2, 0.8, 1.8, 0.2, 1.2, 2.2]`
- [ ] **B.** `[-0.2, 0.2, 0.8, 1.2, 1.8, 2.2]`
- [ ] **C.** `[-0.4, 0.6, 1.6, 0.4, 1.4, 2.4]`
- [ ] **D.** `[0.0, 1.0, 2.0, 0.4, 1.4, 2.4]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Iteration `s_idx = 0` (`offset = -0.2`) extends `centers` with `[0-0.2, 1-0.2, 2-0.2] = [-0.2, 0.8, 1.8]`. Iteration `s_idx = 1` (`offset = +0.2`) extends `centers` with `[0.2, 1.2, 2.2]`. Combined list: `[-0.2, 0.8, 1.8, 0.2, 1.2, 2.2]`.
- **Option B (Incorrect):** Interleaves centers by region instead of appending series 0 then series 1.
- **Option C (Incorrect):** Uses `±width` (`±0.4`) instead of `±width/2` (`±0.2`).
- **Option D (Incorrect):** Uses `offset = 0` and `+width` instead of `±width/2`.

</details>

---

### 48. Question

Trace this derived-column line plot calculation on `sales_df` (`data_vis.ipynb` Cell 2):

```python
sales_df["total"] = sales_df["online"] + sales_df["store"]
peak_idx = sales_df["total"].idxmax()
print(sales_df.loc[peak_idx, "month"], sales_df["total"].max(), round(sales_df["total"].mean(), 2))
```

What exact values are printed?

- [ ] **A.** `Jun 285 240.83`
- [ ] **B.** `Jun 285 235.5`
- [ ] **C.** `May 260 240.83`
- [ ] **D.** `Jun 175 147.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Monthly totals (`online + store`) are `Jan: 200`, `Feb: 225`, `Mar: 245`, `Apr: 230`, `May: 260`, `Jun: 285`. Peak is `Jun` at `285`, and mean is `1445 / 6 = 240.8333... ≈ 240.83`.
- **Option B (Incorrect):** Mean is `1445 / 6 = 240.83`, not `235.5`.
- **Option C (Incorrect):** `May` total (`260`) is second highest behind `Jun` (`285`).
- **Option D (Incorrect):** `175` and `147.0` are for `online` alone, ignoring `store`.

</details>

---

### 49. Question

Trace the `px.bar()` hover/trace breakdown in `data_vis.ipynb` Cell 49:

```python
fig = px.bar(
    sales_df,
    x="month",
    y="online",
    color="region",
    color_discrete_sequence=px.colors.qualitative.Set2
)
print(len(fig.data), [t.name for t in fig.data], [len(t.x) for t in fig.data])
```

Which trace structure does Plotly Express build internally for `sales_df`?

- [ ] **A.** `2 ['North', 'South'] [3, 3]`
- [ ] **B.** `6 ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun'] [1, 1, 1, 1, 1, 1]`
- [ ] **C.** `1 ['online'] [6]`
- [ ] **D.** `2 ['North', 'South'] [6, 6]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Because `color="region"` has `2` unique categories (`North` and `South`), Plotly Express creates `2` separate `Bar` traces (`len(fig.data) == 2`), each containing `3` months (`North`: `Jan, Feb, May`; `South`: `Mar, Apr, Jun`).
- **Option B (Incorrect):** Grouping for colors is by `color="region"`, not by `x="month"`.
- **Option C (Incorrect):** Without `color="region"` there would be 1 trace; with `color="region"`, there is one trace per unique region.
- **Option D (Incorrect):** Each region trace holds only its 3 matching rows from `sales_df`, not all 6 rows.

</details>

---

### 50. Question

Trace the total pixel count generated by the following multi-chart export loop:

```python
for i in range(6):
    plt.figure(figsize=(10, 4))
    plt.plot([1, 2, 3], [i, i + 1, i + 2])
    plt.savefig(f"chart_{i}.png", dpi=120)
    plt.close()
```

Summing `width_px × height_px` across all `6` saved PNG files (before any tight cropping), how many total pixels are written across all files? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `3456000`

#### Explanations:
Each image has width `10 × 120 = 1200` pixels and height `4 × 120 = 480` pixels, so one image contains `1200 × 480 = 576,000` pixels. Across `6` iterations (`range(6)`), total pixels = `6 × 576,000 = 3456000`.

</details>

---
