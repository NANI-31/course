### 1. Question

```rust
Orders sheet:    order_id | cust_id | product | amount
Customers sheet: cust_id  | name    | city    | segment
```

In spreadsheet data analysis, which SQL operation does `VLOOKUP` conceptually mirror when pulling a customer's city from `Customers` into `Orders` using `cust_id`?

- [ ] **A.** `GROUP BY` aggregation on `cust_id`
- [ ] **B.** A table join (`INNER JOIN` / `LEFT JOIN`) on a shared key column
- [ ] **C.** `ORDER BY` sorting of rows across sheets
- [ ] **D.** `DELETE` filtering of unmatched rows

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `GROUP BY` summarizes rows into category totals, which corresponds to a Pivot Table rather than `VLOOKUP`.
- **Option B (Correct):** Just as SQL `INNER JOIN` or `LEFT JOIN` matches rows from two tables using a shared key like `cust_id`, `VLOOKUP` matches a lookup value in one sheet against the leftmost column of another table range to pull related attributes.
- **Option C (Incorrect):** `ORDER BY` reorders rows by column values, which corresponds to spreadsheet sorting rather than cross-table lookup.
- **Option D (Incorrect):** `VLOOKUP` retrieves matching values without deleting rows from either sheet.

</details>

---

### 2. Question

```rust
=VLOOKUP(lookup_value, table_array, col_index_num, [range_lookup])
```

In the `VLOOKUP` syntax above, what does the third argument (`col_index_num`) specify?

- [ ] **A.** The spreadsheet column letter (such as `C` or `D`) in the target workbook
- [ ] **B.** The row offset from the top of the `Orders` sheet
- [ ] **C.** The 1-based column position within `table_array` from which to return the matching value
- [ ] **D.** The maximum number of duplicate matches `VLOOKUP` is allowed to return

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `col_index_num` is an integer index, not a column letter string.
- **Option B (Incorrect):** `VLOOKUP` searches vertically down rows and returns from the matching row; the third argument selects the column, not a row offset.
- **Option C (Correct):** `col_index_num` counts columns starting at `1` for the leftmost column of `table_array` (e.g., `3` returns the third column of `table_array`).
- **Option D (Incorrect):** `VLOOKUP` always returns a single value from the first match it finds, regardless of `col_index_num`.

</details>

---

### 3. Question

```rust
Customers table:
Col A: city | Col B: cust_id | Col C: segment
```

Select every correct statement about the constraints and rules of `VLOOKUP`.

- [ ] **A.** The lookup value must appear in the leftmost column of `table_array`
- [ ] **B.** `VLOOKUP` can only retrieve return columns located to the right of the lookup column within `table_array`
- [ ] **C.** Setting the fourth argument to `FALSE` enforces an exact match
- [ ] **D.** `VLOOKUP` can return `city` (Col A) when searching for `cust_id` (Col B) using `Customers!$A$2:$C$10`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `VLOOKUP` strictly searches only the first (leftmost) column of the supplied `table_array`.
- **Option B (Correct):** Because `col_index_num` counts rightward starting at 1, `VLOOKUP` cannot look left of the lookup column.
- **Option C (Correct):** Passing `FALSE` as `[range_lookup]` requires an exact match, which is essential for identifiers like `cust_id` or `product_id`.
- **Option D (Incorrect):** In `$A$2:$C$10`, Column A is `city`, not `cust_id`; `VLOOKUP` cannot search Column B and return Column A to its left.

</details>

---

### 4. Question

```rust
=XLOOKUP(A2, Products!A:A, Products!B:B, "Not found")
```

Why does `XLOOKUP` solve a classic structural limitation of `VLOOKUP` when columns sit to the left of the key column?

- [ ] **A.** `XLOOKUP` automatically sorts the `Products` sheet in ascending order before searching
- [ ] **B.** `XLOOKUP` separates `lookup_array` and `return_array` into independent range arguments, removing the left-to-right restriction
- [ ] **C.** `XLOOKUP` converts all numeric IDs into text strings during comparison
- [ ] **D.** `XLOOKUP` scans horizontally across row headers instead of vertically down columns

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Neither exact-match `XLOOKUP` nor `VLOOKUP(..., FALSE)` requires sorting, and `XLOOKUP` does not mutate sheet order.
- **Option B (Correct):** Because `lookup_array` (`Products!A:A`) and `return_array` (`Products!B:B`) are specified separately, `return_array` can sit either to the left or to the right of `lookup_array`.
- **Option C (Incorrect):** `XLOOKUP` does not implicitly cast numbers to text; type consistency still matters.
- **Option D (Incorrect):** While `XLOOKUP` can also work on horizontal arrays, its ability to return a column to the left of a vertical lookup column comes from decoupling `lookup_array` and `return_array`.

</details>

---

### 5. Question

```rust
=VLOOKUP(A2, Products!A:B, 2, FALSE)
=XLOOKUP(A2, Products!A:A, Products!B:B, "Not found")
```

Select every advantage that `XLOOKUP` provides over `VLOOKUP`.

- [ ] **A.** It can return values from columns located to the left of the lookup column
- [ ] **B.** It provides a built-in fourth argument to specify a custom value when no match is found instead of defaulting only to `#N/A`
- [ ] **C.** Specifying `return_array` directly by column reference prevents breakage if intermediate columns are inserted or moved
- [ ] **D.** It eliminates the need to have any matching key column between two tables

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `XLOOKUP` works in either direction (left or right of the lookup column).
- **Option B (Correct):** The `"if_not_found"` parameter (e.g., `"Not found"`) avoids wrapping the formula in `IFERROR` just to customize missing-key output.
- **Option C (Correct):** Because `return_array` is a cell range rather than a hard-coded integer `col_index_num`, inserting columns between lookup and return columns automatically adjusts the range rather than breaking the index.
- **Option D (Incorrect):** Every relational lookup still requires a shared key connecting the lookup value and `lookup_array`.

</details>

---

### 6. Question

```rust
=VLOOKUP(B2, Customers!$A$2:$D$6, 3, FALSE)
```

When looking up customer IDs or order IDs with `VLOOKUP`, why should `[range_lookup]` almost always be set to `FALSE` instead of `TRUE`?

- [ ] **A.** `TRUE` causes `VLOOKUP` to return every matching row concatenated into one cell
- [ ] **B.** `TRUE` performs an approximate match assuming sorted keys, which can silently return a wrong nearby customer if an ID is missing or unsorted
- [ ] **C.** `FALSE` automatically locks the `table_array` so dollar signs (`$`) are unnecessary
- [ ] **D.** `TRUE` is only valid when the return column contains numeric values

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `VLOOKUP` never concatenates multiple matches; both `TRUE` and `FALSE` return a single value.
- **Option B (Correct):** Approximate match (`TRUE`, the default if omitted) expects the first column to be sorted ascending and matches the largest value less than or equal to `lookup_value`, which produces silent wrong matches for IDs.
- **Option C (Incorrect):** `[range_lookup]` controls match exactness, not absolute vs relative reference locking.
- **Option D (Incorrect):** `[range_lookup]` applies to matching the lookup key in the first column, regardless of whether the return column is text or numeric.

</details>

---

### 7. Question

```rust
=VLOOKUP(B2, Customers!$A$2:$D$6, 3, FALSE)
```

In the formula above, what is the specific purpose of the dollar signs in `Customers!$A$2:$D$6` when the formula is copied down from row 2 to row 11?

- [ ] **A.** They format the returned values as US currency
- [ ] **B.** They freeze the `Customers` lookup range so it stays `$A$2:$D$6` in every row while `B2` shifts to `B3`, `B4`, ..., `B11`
- [ ] **C.** They convert the formula into an array formula that spills into all rows automatically
- [ ] **D.** They force Excel to refresh the `Customers` sheet from an external SQL database

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Dollar signs in cell addresses denote absolute references, not currency formatting.
- **Option B (Correct):** Locking `$A$2:$D$6` prevents the lookup table bounds from drifting downward to `A3:D7`, `A4:D8`, etc., while the un-locked `B2` updates per row as intended.
- **Option C (Incorrect):** Dynamic array spilling does not depend on `$` reference locking.
- **Option D (Incorrect):** `$` is strictly a relative/absolute cell reference operator inside spreadsheet formulas.

</details>

---

### 8. Question

```rust
=SUMIF(range, criteria, sum_range)
=COUNTIF(range, criteria)
=AVERAGEIF(range, criteria, average_range)
```

Select every accurate statement comparing `SUMIF`, `COUNTIF`, and `AVERAGEIF`.

- [ ] **A.** All three evaluate a single condition against `range` using `criteria`
- [ ] **B.** `COUNTIF` does not take a third value range because it counts matching rows rather than aggregating a separate numeric column
- [ ] **C.** In both `SUMIF` and `AVERAGEIF`, the column to be summed or averaged appears as the third argument
- [ ] **D.** All three functions require at least two `criteria` arguments to execute without an error

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Each of the `-IF` (singular) functions applies one criterion to one range.
- **Option B (Correct):** `COUNTIF(range, criteria)` only needs to know which cells match `criteria`, so it takes two arguments.
- **Option C (Correct):** `SUMIF` places `sum_range` third and `AVERAGEIF` places `average_range` third (after `range` and `criteria`).
- **Option D (Incorrect):** Multiple criteria belong to `SUMIFS`/`COUNTIFS`/`AVERAGEIFS`; the singular functions only accept one condition.

</details>

---

### 9. Question

```rust
Formula 1: =SUMIF(Orders!F2:F11, "Completed", Orders!E2:E11)
Formula 2: =SUMIFS(Orders!E2:E11, Orders!H2:H11, "Enterprise", Orders!F2:F11, "Completed")
```

How does the position of the `sum_range` argument (`Orders!E2:E11`) differ between `SUMIF` and `SUMIFS`?

- [ ] **A.** It is the first argument in `SUMIF` and the last argument in `SUMIFS`
- [ ] **B.** It is the last argument in `SUMIF` and the first argument in `SUMIFS`
- [ ] **C.** It is omitted in `SUMIFS` because `SUMIFS` infers the numeric column automatically
- [ ] **D.** It appears twice in `SUMIFS` to bracket the criteria ranges

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** This reverses the actual parameter order of the two functions.
- **Option B (Correct):** In `SUMIF(range, criteria, sum_range)`, `sum_range` comes third (last); in `SUMIFS(sum_range, criteria_range1, criteria1, ...)`, `sum_range` comes first so an arbitrary number of `criteria_range`/`criteria` pairs can follow.
- **Option C (Incorrect):** `SUMIFS` always requires `sum_range` explicitly as its first argument.
- **Option D (Incorrect):** `sum_range` appears once at the start of `SUMIFS`.

</details>

---

### 10. Question

```rust
=COUNTIFS(Orders!E2:E11, ">50000", Orders!F2:F11, "Completed")
```

Which logical operator does `COUNTIFS` (and `SUMIFS`) apply when combining multiple `criteria_range` / `criteria` pairs?

- [ ] **A.** `OR` logic — a row is included if at least one condition matches
- [ ] **B.** `XOR` logic — a row is included only if exactly one condition matches
- [ ] **C.** `AND` logic — every condition must be true simultaneously for a row to be included
- [ ] **D.** `NOT` logic — rows matching the second condition are excluded from the first

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Multiple pairs inside a single `COUNTIFS`/`SUMIFS` never combine with `OR`; summing separate `COUNTIFS` calls is used for mutually exclusive `OR` cases.
- **Option B (Incorrect):** `COUNTIFS` does not perform exclusive-OR matching.
- **Option C (Correct):** Each additional `range, criteria` pair narrows the set further using `AND` logic: here, amount must exceed 50,000 AND status must equal `"Completed"`.
- **Option D (Incorrect):** The second pair is an inclusion condition, not an automatic negation.

</details>

---

### 11. Question

```rust
SQL query:
SELECT tier, SUM(amount), COUNT(DISTINCT customer_id)
FROM orders
GROUP BY tier;
```

Select every valid mapping between the SQL query above and building the equivalent Pivot Table.

- [ ] **A.** `GROUP BY tier` maps to dragging `tier` into the **Rows** area
- [ ] **B.** `SUM(amount)` maps to dragging `amount` into **Values** and setting aggregation to **Sum**
- [ ] **C.** `COUNT(DISTINCT customer_id)` maps to dragging `customer_id` into **Values** and choosing **Count of unique** (Distinct Count)
- [ ] **D.** `GROUP BY tier` maps to placing `tier` into **Values** with aggregation set to **Text Join**

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Putting a categorical field in **Rows** groups the table into one row per unique category, mirroring `GROUP BY`.
- **Option B (Correct):** Putting a numeric column in **Values** and selecting **Sum** computes the per-group total.
- **Option C (Correct):** Distinct customer counts correspond to adding `customer_id` to **Values** with unique/distinct counting.
- **Option D (Incorrect):** Grouping fields belong in **Rows** or **Columns**, not **Values**, and there is no "Text Join" Pivot aggregation here.

</details>

---

### 12. Question

```rust
Pivot Table Areas:
[ Filters ]   [ Columns ]
[ Rows    ]   [ Values  ]
```

If you want a Pivot Table where Regions appear down the left side, Customer Segments appear across the top, Total Revenue fills the grid cells, and you can toggle `status = completed` for the whole table without adding status as a grid header, how should the fields be placed?

- [ ] **A.** Rows: `Amount` | Columns: `Status` | Values: `Region` | Filters: `Segment`
- [ ] **B.** Rows: `Region` | Columns: `Segment` | Values: `Sum of Amount` | Filters: `Status`
- [ ] **C.** Rows: `Status` | Columns: `Region` | Values: `Count of Segment` | Filters: `Amount`
- [ ] **D.** Rows: `Segment` | Columns: `Amount` | Values: `Region` | Filters: `Status`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Numeric `Amount` belongs in **Values**, not **Rows**, and `Region` is a category, not an aggregated numeric value.
- **Option B (Correct):** **Rows** controls row labels (`Region`), **Columns** controls column headers (`Segment`), **Values** aggregates the numeric metric (`Sum of Amount`), and **Filters** slices the entire grid by `Status`.
- **Option C (Incorrect):** Putting `Status` in Rows displays status categories as rows instead of filtering the whole table cleanly.
- **Option D (Incorrect):** `Amount` in Columns would create one column per distinct rupee amount rather than summing revenue.

</details>

---

### 13. Question

```rust
Pre-Notes Mental Model:
"A wardrobe filter — 'show me only winter jackets' — doesn't remove your summer clothes, it just hides them from view for now."
```

What happens to non-matching rows when you apply a spreadsheet column Filter (e.g., `status = completed`), and which SQL clause performs the equivalent job?

- [ ] **A.** Non-matching rows are permanently deleted from the sheet; equivalent to `DROP`
- [ ] **B.** Non-matching rows are temporarily hidden from view without being deleted; equivalent to `WHERE`
- [ ] **C.** Non-matching rows are moved to a separate worksheet; equivalent to `JOIN`
- [ ] **D.** Non-matching rows are averaged into a single summary row; equivalent to `GROUP BY`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Spreadsheet filters are non-destructive; clearing the filter reveals all hidden rows again.
- **Option B (Correct):** Filtering hides rows that fail the condition, keeping only matching rows visible—the exact analytical role of SQL's `WHERE` clause.
- **Option C (Incorrect):** Filtering keeps all rows in the same sheet and never spawns new worksheets.
- **Option D (Incorrect):** Filtering does not aggregate or collapse rows; `GROUP BY` / Pivot Tables do aggregation.

</details>

---

### 14. Question

How does Sorting a column (e.g., `amount`, largest to smallest) differ from Filtering a column in a spreadsheet?

- [ ] **A.** Sorting hides low-value rows, while Filtering deletes them
- [ ] **B.** Sorting reorders all visible rows by a chosen column without hiding any rows, whereas Filtering hides rows that do not meet a criterion
- [ ] **C.** Sorting requires writing a `VLOOKUP` formula, whereas Filtering requires a Pivot Table
- [ ] **D.** Sorting only works on text columns, whereas Filtering only works on numeric columns

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Sorting never hides rows; it only changes their vertical order.
- **Option B (Correct):** Sorting changes row sequence (like SQL `ORDER BY`), while Filtering restricts which rows are displayed (like SQL `WHERE`).
- **Option C (Incorrect):** Both sorting and filtering are built-in UI/data operations requiring neither `VLOOKUP` nor Pivot Tables.
- **Option D (Incorrect):** Both sorting and filtering work on text, numeric, and date columns.

</details>

---

### 15. Question

Select every valid real-world analytical use of Conditional Formatting described in the course materials.

- [ ] **A.** Highlighting cells below a performance target in red so underperforming rows stand out immediately
- [ ] **B.** Applying a color scale across a revenue column so the darkest shade visually signals the highest revenue
- [ ] **C.** Highlighting duplicate values in a column to spot repeated entries instantly
- [ ] **D.** Automatically joining two separate sheets on `cust_id` without using lookup formulas

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Target-threshold rules automatically color-code underperforming values without manual inspection.
- **Option B (Correct):** Color scales encode numeric magnitude visually across a range.
- **Option C (Correct):** Duplicate-value conditional rules flag repeated entries at a glance.
- **Option D (Incorrect):** Conditional formatting changes visual appearance only; it cannot pull values from another sheet like `VLOOKUP` or `XLOOKUP`.

</details>

---

### 16. Question

```rust
Without named range: =B2 * $D$2
With named range:    =B2 * TaxRate
```

Why is using a Named Range like `TaxRate` safer than hardcoding `$D$2` when someone later inserts a new row above row 2?

- [ ] **A.** A Named Range automatically tracks the cell if it shifts to `D3`, whereas a literal description or assumption that tax rate lives at `D2` breaks silently if cells/formulas get misaligned
- [ ] **B.** Named Ranges automatically lock the value so no user can ever insert rows above row 2
- [ ] **C.** Named Ranges convert relative references like `B2` into Pivot Table dimensions
- [ ] **D.** Named Ranges bypass spreadsheet recalculation so old values are cached permanently

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** As explained in the Pre-Notes, referring to `TaxRate` is both human-readable and move-proof—when rows are inserted and the tax cell moves, the named range continues pointing to the moved tax cell rather than relying on a fragile fixed address.
- **Option B (Incorrect):** Named Ranges do not restrict worksheet editing or block row insertions.
- **Option C (Incorrect):** Named Ranges name cells or ranges; they do not turn `B2` into a Pivot Table.
- **Option D (Incorrect):** Formulas using Named Ranges recalculate dynamically whenever the underlying cell value changes.

</details>

---

### 17. Question

Select every accurate equivalence between SQL concepts and Spreadsheet features covered in the pre-read and lesson notes.

- [ ] **A.** SQL `WHERE status = 'completed'` ↔ Spreadsheet Filter on `status` set to `completed`
- [ ] **B.** SQL `COUNT(*)` with `WHERE rep = 'Riya'` ↔ `=COUNTIF(C2:C100, "Riya")`
- [ ] **C.** SQL `GROUP BY tier` with `SUM(amount)` ↔ Pivot Table with `tier` in Rows and `Sum of amount` in Values
- [ ] **D.** SQL `INNER JOIN` on `product_id` ↔ Conditional Formatting color scale on `product_id`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Both keep only rows matching the status criterion.
- **Option B (Correct):** `COUNTIF` counts rows matching a single condition, matching `COUNT(*)` with a `WHERE` filter.
- **Option C (Correct):** A Pivot Table visually performs `GROUP BY` aggregation without SQL code.
- **Option D (Incorrect):** A SQL join corresponds to `VLOOKUP`/`XLOOKUP`, not Conditional Formatting.

</details>

---

### 18. Question

When should an analyst choose quick formulas like `SUM`, `AVERAGE`, or `COUNTIF` instead of building a full Pivot Table?

- [ ] **A.** When they only need one quick targeted metric (such as total completed revenue or a rep's order count) rather than a multi-category cross-tabulation
- [ ] **B.** When the dataset has more than 5 rows, because Pivot Tables only support 5 rows
- [ ] **C.** Whenever they want to group by both Region and Segment simultaneously without writing any formulas
- [ ] **D.** Whenever they need to pull a customer's city from a separate `Customers` sheet

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Quick formulas answer single specific questions rapidly (like glancing at a receipt total), whereas Pivot Tables shine for multi-row/column summaries.
- **Option B (Incorrect):** Pivot Tables are specifically designed to summarize large tables with thousands of rows.
- **Option C (Incorrect):** Grouping by two dimensions simultaneously without formulas is the exact strength of a Pivot Table.
- **Option D (Incorrect):** Cross-sheet key lookups require `VLOOKUP` or `XLOOKUP`, not `SUM`/`AVERAGE`/`COUNTIF`.

</details>

---

### 19. Question

```rust
Customers: cust_id (unique per customer), name, city, segment
Orders:    order_id (unique per order), cust_id, product, region, amount, status
```

In the two-table dataset above, what role does `cust_id` play in `Customers` versus in `Orders`?

- [ ] **A.** Foreign key in `Customers`, Primary key in `Orders`
- [ ] **B.** Primary key in `Customers` (uniquely identifies each customer) and Foreign key in `Orders` (links each order back to a customer)
- [ ] **C.** Computed aggregate value in both sheets
- [ ] **D.** Pivot Table filter field only, unusable in formulas

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `cust_id` repeats across multiple orders in `Orders` (e.g., `C01` places multiple orders), so it cannot be the primary key of `Orders`.
- **Option B (Correct):** Each row in `Customers` represents one unique customer (`cust_id` is the primary key), while `Orders.cust_id` references `Customers.cust_id` as a foreign key so `VLOOKUP` can join them.
- **Option C (Incorrect):** `cust_id` is an identifier key, not an aggregated numeric metric.
- **Option D (Incorrect):** `cust_id` is the exact lookup key used in `VLOOKUP` and `XLOOKUP` formulas.

</details>

---

### 20. Question

```rust
Customers sheet:
Col A: phone | Col B: cust_id | Col C: name | Col D: city | Col E: segment

Formula: =VLOOKUP("C02", Customers!$B$2:$E$6, 1, FALSE)
```

What does `col_index_num = 1` in the `VLOOKUP` formula above instruct the spreadsheet to return?

- [ ] **A.** Column A (`phone`) of the `Customers` sheet
- [ ] **B.** The first column of `table_array` (`Customers!$B$2:$E$6`), which is `cust_id` (`"C02"`)
- [ ] **C.** A `#VALUE!` error because `col_index_num` must be at least `2`
- [ ] **D.** The row number (`3`) where `"C02"` was found

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `col_index_num` counts relative to the start of `table_array` (`B:E`), not Column A of the worksheet.
- **Option B (Correct):** Column 1 of `$B$2:$E$6` is Column B (`cust_id`), so `VLOOKUP` returns the matched key `"C02"` itself (often used simply to verify existence).
- **Option C (Incorrect):** `col_index_num = 1` is completely valid in `VLOOKUP`; `0` or values larger than the number of columns in `table_array` cause errors.
- **Option D (Incorrect):** Returning the relative row position is the job of `MATCH`, not `VLOOKUP(..., 1, FALSE)`.

</details>

---

### 21. Question

Select every spreadsheet best practice explicitly emphasized in the lecture notes and video summary.

- [ ] **A.** Always use exact match (`FALSE`) when looking up order IDs or customer IDs with `VLOOKUP`
- [ ] **B.** Lock lookup and conditional aggregation ranges with `$` when copying formulas across rows
- [ ] **C.** Prefer `COUNTIFS` and `SUMIFS` for multi-condition metrics instead of deeply nested `IF` statements
- [ ] **D.** Omit `$` signs on `table_array` in `VLOOKUP` so each copied row automatically shifts the lookup table downward

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Exact match (`FALSE`) prevents accidental approximate matches on ID keys.
- **Option B (Correct):** Freezing table/criteria ranges with `$` prevents silent range drift when dragging formulas down.
- **Option C (Correct):** `COUNTIFS`/`SUMIFS` are cleaner, less error-prone, and easier to audit than nested `IF` workarounds.
- **Option D (Incorrect):** Omitting `$` on `table_array` is a classic bug that causes lookups in lower rows to miss top rows of the lookup table.

</details>

---

### 22. Question

```rust
Dashboard layout:
- Total Completed Revenue: =SUMIF(...)
- Enterprise Completed Revenue: =SUMIFS(...)
- SMB Completed Orders: =COUNTIFS(...)
- High-Value Orders (>50,000): =COUNTIFS(...)
```

According to the lesson notes, what is an analytical spreadsheet dashboard fundamentally composed of?

- [ ] **A.** A specialized Python macro that replaces all cell formulas with static screenshots
- [ ] **B.** Several targeted conditional summary formulas (and/or linked Pivot Table cells) arranged side by side in a single summary view
- [ ] **C.** A single mega-formula that outputs an entire multi-row table into one cell
- [ ] **D.** Raw unaggregated transaction rows sorted alphabetically by `order_id`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Spreadsheet dashboards here are built from live Excel/Sheets formulas and Pivot Tables, not Python screenshots.
- **Option B (Correct):** The dashboard brings multiple focused `SUMIF`, `SUMIFS`, `COUNTIFS`, `AVERAGEIF`, and Pivot cross-sheet references together so stakeholders see key metrics at a glance.
- **Option C (Incorrect):** Each KPI cell answers one specific question using a clean formula.
- **Option D (Incorrect):** Raw sorted transaction rows belong on the `Orders` tab, not as the KPI summary on `Dashboard`.

</details>

---

### 23. Question

```rust
Dashboard cell formula: =PivotRegion!B4
```

What risk must you watch out for when a Dashboard cell directly references a Pivot Table cell address like `=PivotRegion!B4`?

- [ ] **A.** Cross-sheet syntax with `!` only works in Google Sheets and fails in Excel
- [ ] **B.** `=PivotRegion!B4` points to a fixed cell coordinate rather than a tracked label, so re-sorting or adding fields to the Pivot Table can make `B4` point to a different category or value
- [ ] **C.** Cross-sheet references convert numbers into text strings automatically
- [ ] **D.** `=PivotRegion!B4` deletes the original cell from `PivotRegion`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `SheetName!Cell` is standard cross-sheet reference syntax in both Excel and Google Sheets.
- **Option B (Correct):** Because `B4` is a fixed cell address, if the Pivot Table shape changes (e.g., sorted differently, rows expanded, or another field added), `B4` may now hold a different region's figure or a header.
- **Option C (Incorrect):** Numeric values remain numeric when referenced across sheets.
- **Option D (Incorrect):** Cell references read values without removing anything from the source sheet.

</details>

---

### 24. Question

Select every true statement about Pivot Tables in spreadsheet data analysis.

- [ ] **A.** A Pivot Table can display multiple Value metrics side by side (for example, both `Sum of Amount` and `Count of Order ID`)
- [ ] **B.** Pivot Tables automatically summarize data into a cross-tabulated grid without requiring you to write `SUMIFS` formulas manually
- [ ] **C.** Pivot Tables show Grand Totals and subtotals and allow interactive filtering and sorting across dimensions
- [ ] **D.** Pivot Tables completely eliminate all uses for `SUMIF`, `COUNTIF`, and `VLOOKUP` in every analytical workflow

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Dragging two fields (or the same field twice with different aggregations) into **Values** shows both revenue and order count per cell.
- **Option B (Correct):** Drag-and-drop configuration builds the cross-tabulation automatically without manual formula writing.
- **Option C (Correct):** Grand totals, subtotals, filtering, and sorting are core built-in Pivot Table capabilities.
- **Option D (Incorrect):** The notes explicitly warn that Pivot Tables do not replace every conditional formula or row-level lookup (`VLOOKUP`).

</details>

---

### 25. Question

Which mental model best captures the difference between `VLOOKUP`/`IF`-family formulas and a Pivot Table?

- [ ] **A.** `VLOOKUP`/`IF`-family formulas ask one precise question at a time, while a Pivot Table asks the whole dataset to sort and total itself into a grid in one motion
- [ ] **B.** `VLOOKUP`/`IF`-family formulas can only analyze text, while Pivot Tables can only analyze dates
- [ ] **C.** `VLOOKUP`/`IF`-family formulas modify the raw database on disk, while Pivot Tables only change cell background colors
- [ ] **D.** `VLOOKUP`/`IF`-family formulas work only within one sheet, while Pivot Tables work only across separate workbooks

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Both extract insights from the same underlying data, but formulas target one specific cell/question at a time whereas a Pivot Table cross-tabulates the dataset into a summary grid at once.
- **Option B (Incorrect):** `SUMIF`/`AVERAGEIF` aggregate numbers, and Pivot Tables aggregate numeric fields grouped by text/date categories.
- **Option C (Incorrect):** Neither modifies an external database, and Conditional Formatting—not Pivot Tables—primarily controls conditional cell colors.
- **Option D (Incorrect):** `VLOOKUP` is commonly used *across* sheets (`Orders` to `Customers`), and Pivot Tables normally summarize a range within the same workbook.

</details>

---
### 26. Question

```rust
Formula A: =AVERAGEIF(Orders!F2:F11, "completed", Orders!E2:E11)
Formula B: =SUMIF(Orders!F2:F11, "completed", Orders!E2:E11) / COUNTIF(Orders!F2:F11, "completed")
```

How do Formula A and Formula B relate when calculating the average order value for completed orders?

- [ ] **A.** Formula A includes cancelled orders in the denominator, whereas Formula B excludes them
- [ ] **B.** Both formulas compute the exact same ratio: total completed revenue divided by the count of completed orders
- [ ] **C.** Formula B fails with `#DIV/0!` whenever there are any pending orders in `F2:F11`
- [ ] **D.** Formula A only returns whole numbers, whereas Formula B returns decimals

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `AVERAGEIF` only averages cells in `E2:E11` whose corresponding status in `F2:F11` is `"completed"`.
- **Option B (Correct):** As noted in `video_summary.md`, `AVERAGEIF` is mathematically equivalent to `SUMIF(...) / COUNTIF(...)` using the exact same condition and ranges (assuming at least one matching row exists).
- **Option C (Incorrect):** `#DIV/0!` only occurs if zero rows match `"completed"`; pending rows are simply ignored by both `SUMIF` and `COUNTIF`.
- **Option D (Incorrect):** Both formulas return floating-point numbers unless formatted otherwise.

</details>

---

### 27. Question

```rust
=SUMIFS(Orders!E2:E11, Orders!H2:H11, "Enterprise", Orders!F2:F11, "completed")
```

Select every true statement about writing `SUMIFS` and `COUNTIFS` formulas.

- [ ] **A.** Every criteria range (`Orders!H2:H11`, `Orders!F2:F11`) must have the same row count/dimensions as `sum_range` (`Orders!E2:E11`)
- [ ] **B.** Comparison operators such as `">50000"` must be enclosed in double quotes as the criteria string
- [ ] **C.** You can add additional `criteria_range, criteria` pairs to enforce three or more `AND` conditions simultaneously
- [ ] **D.** `SUMIFS` sums `sum_range` if *either* the first criterion *or* the second criterion is true

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Mismatched range sizes in `SUMIFS`/`COUNTIFS` cause `#VALUE!` errors; all ranges must match in shape.
- **Option B (Correct):** Criteria with operators like `">50000"` are passed as text strings (`">50000"`).
- **Option C (Correct):** `SUMIFS` and `COUNTIFS` accept multiple `range, criteria` pairs sequentially.
- **Option D (Incorrect):** Multiple conditions inside `SUMIFS` combine with `AND` logic, not `OR` logic.

</details>

---

### 28. Question

```rust
Rep names in C2:C7: ["Riya", "Aman", "Riya", "Sana", "Riya", "Aman"]
Formula: =COUNTIF(C2:C7, "Riya")
```

What does `=COUNTIF(C2:C7, "Riya")` return, and is text matching in `COUNTIF` case-sensitive?

- [ ] **A.** Returns `3`; `COUNTIF` is case-insensitive (`"riya"` also matches `"Riya"`)
- [ ] **B.** Returns `2`; `COUNTIF` counts unique occurrences only
- [ ] **C.** Returns `3`; `COUNTIF` is strictly case-sensitive (`"riya"` returns `0`)
- [ ] **D.** Returns `6`; `COUNTIF` counts all non-empty cells in `C2:C7`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `"Riya"` appears in 3 cells (`C2`, `C4`, `C6`), and standard spreadsheet `COUNTIF` string comparisons are case-insensitive.
- **Option B (Incorrect):** `COUNTIF` counts every matching cell, not distinct values.
- **Option C (Incorrect):** Excel and Google Sheets `COUNTIF` are case-insensitive for text criteria.
- **Option D (Incorrect):** Counting all non-empty cells is `COUNTA(C2:C7)`, which would return `6`.

</details>

---

### 29. Question

```rust
Customers sheet (A1:D6):
A: cust_id | B: name | C: city | D: segment

Cell G2 in Orders: =VLOOKUP(B2, Customers!$A$2:$D$6, 3, FALSE)
```

If you want cell `H2` in `Orders` to pull the customer's `segment` instead of `city` using the same `Customers` table range, which single change to the formula in `G2` is required?

- [ ] **A.** Change `3` to `4`
- [ ] **B.** Change `FALSE` to `TRUE`
- [ ] **C.** Change `B2` to `C2`
- [ ] **D.** Change `$A$2:$D$6` to `$D$2:$D$6`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** As shown in `Notes.md` and `Orders!H2`, `segment` is the 4th column of `Customers!$A$2:$D$6`, so changing `col_index_num` from `3` to `4` returns `segment`.
- **Option B (Incorrect):** Changing `FALSE` to `TRUE` switches to approximate matching, not a different column.
- **Option C (Incorrect):** `B2` holds `cust_id`, which must remain the lookup value; `C2` holds `product`.
- **Option D (Incorrect):** `table_array` must still begin with Column A (`cust_id`) so `VLOOKUP` can match `B2`.

</details>

---

### 30. Question

```rust
Pivot_Region note in Session16_Dashboard_Answer_Key.xlsx:
"Note: built with SUMIFS/COUNTIFS so it recalculates without Excel's PivotTable engine.
In class, build this live as an actual Insert -> PivotTable (Rows: region, Values: Sum of amount, Filter: status) — same result, drag-and-drop."
```

Select every true statement regarding `Pivot_Region` in the course workbook.

- [ ] **A.** The `Pivot_Region` sheet demonstrates the exact layout of a Pivot Table grouped by `region` in Rows and filtered to `status = completed`
- [ ] **B.** Using `SUMIFS` and `COUNTIFS` inside `Pivot_Region` ensures the totals recalculate cleanly across spreadsheet tools without needing Excel's PivotTable cache engine
- [ ] **C.** Both a live Pivot Table and the `SUMIFS`/`COUNTIFS` grid produce the same regional revenue and order counts for completed orders
- [ ] **D.** A live Pivot Table requires you to manually type `SUMIFS` inside every cell of its Values area

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `Pivot_Region` lays out Regions (`North`, `South`, `East`, `West`) down rows with `Sum of Amount` and `Count of Orders` for `completed` orders.
- **Option B (Correct):** Standard `SUMIFS`/`COUNTIFS` formulas evaluate identically in Excel, LibreOffice, Google Sheets, or static readers without requiring Pivot cache refreshes.
- **Option C (Correct):** Both approaches compute `130000`, `99000`, `65000`, and `15000` (Grand Total `309000`).
- **Option D (Incorrect):** A live Pivot Table aggregates values automatically via drag-and-drop with zero typed formulas.

</details>

---

### 31. Question

```rust
Dashboard!B6:
=INDEX(Pivot_Region!A4:A7, MATCH(MAX(Pivot_Region!B4:B7), Pivot_Region!B4:B7, 0))
```

What analytical role does combining `INDEX`, `MATCH`, and `MAX` play in cell `Dashboard!B6`?

- [ ] **A.** It sums all four regional revenues into a single KPI
- [ ] **B.** It finds the highest revenue in `B4:B7` and returns the corresponding Region name from `A4:A7`
- [ ] **C.** It counts how many regions exceeded `50,000` in revenue
- [ ] **D.** It sorts `Pivot_Region!A4:B7` alphabetically in place

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Summing `B4:B7` is `SUM(B4:B7)`, shown in `Pivot_Region!B8`.
- **Option B (Correct):** `MAX(Pivot_Region!B4:B7)` finds the peak value (`130000`), `MATCH(..., 0)` finds its 1-based row position (`1`), and `INDEX(Pivot_Region!A4:A7, 1)` returns the Region label at that position (`"North"`).
- **Option C (Incorrect):** Counting regions over a threshold would use `COUNTIF`, not `INDEX/MATCH/MAX`.
- **Option D (Incorrect):** Formulas never mutate or re-sort source cells in place.

</details>

---

### 32. Question

Select every correct pairing of an exploratory spreadsheet task and the most appropriate tool from the Pre-Read.

- [ ] **A.** Temporarily view only `Gold`-tier customers without deleting other rows → **Filter**
- [ ] **B.** Display the highest-value orders at the top of the sheet → **Sort** (largest to smallest on `amount`)
- [ ] **C.** Visually flag all cells below a monthly target in red → **Conditional Formatting**
- [ ] **D.** Compute total revenue for every product category without writing formulas → **Named Range**

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Filtering the `tier` column to `Gold` hides all non-Gold rows temporarily.
- **Option B (Correct):** Sorting `amount` descending puts top-value orders first.
- **Option C (Correct):** Conditional Formatting applies automatic red highlighting when a rule condition is triggered.
- **Option D (Incorrect):** Summarizing totals per category without formulas is a **Pivot Table**, not a Named Range.

</details>

---

### 33. Question

According to `Notes.md`, why was `VLOOKUP` sufficient for all lookup tasks in the `Orders` and `Customers` session workbook even though `XLOOKUP` is newer?

- [ ] **A.** `XLOOKUP` cannot perform exact matches on text IDs like `"C01"`
- [ ] **B.** Every required lookup searched `cust_id` in the leftmost column of `Customers` (`A`) and returned columns to its right (`C` and `D`), fitting `VLOOKUP`'s exact-match, left-to-right pattern cleanly
- [ ] **C.** `VLOOKUP` automatically ignores `#N/A` errors while `XLOOKUP` crashes the workbook
- [ ] **D.** `XLOOKUP` does not support `$` absolute cell references

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `XLOOKUP` defaults to exact match and handles text IDs seamlessly.
- **Option B (Correct):** In `Customers`, `cust_id` is already in Column A and `city`/`segment` sit to its right in Columns C and D, so `VLOOKUP(..., FALSE)` handles every lookup cleanly and recalculates universally across spreadsheet versions.
- **Option C (Incorrect):** Actually `XLOOKUP` has the built-in `if_not_found` parameter, whereas `VLOOKUP` returns `#N/A` unless wrapped in `IFERROR`.
- **Option D (Incorrect):** `XLOOKUP` fully supports `$` absolute references (e.g., `Customers!$A:$A`).

</details>

---

### 34. Question

```rust
Bounded range:     =SUMIF(Orders!$F$2:$F$11, "completed", Orders!$E$2:$E$11)
Full-column range: =SUMIF(Orders!F:F, "Completed", Orders!E:E)
```

What is the practical benefit and potential caveat of using full-column references (`F:F`, `E:E`) instead of fixed row bounds (`$F$2:$F$11`, `$E$2:$E$11`)?

- [ ] **A.** Benefit: newly appended orders below row 11 are automatically included; Caveat: any stray text/notes or summary totals placed further down in columns `E` or `F` could accidentally be matched or summed
- [ ] **B.** Benefit: full-column references run 100× faster than bounded ranges; Caveat: they require `XLOOKUP` to work
- [ ] **C.** Benefit: full-column references automatically exclude row 1 headers even if `"Completed"` appears in `F1`; Caveat: they only work for `SUMIF` and fail in `COUNTIFS`
- [ ] **D.** There is zero difference between full-column and bounded ranges in any situation

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Full-column ranges grow automatically as new rows are added below row 11, which is great for appending data, provided no unrelated footer notes or subtotals sit below the table in those columns.
- **Option B (Incorrect):** Full-column references do not require `XLOOKUP` and are not 100× faster (scanning 1M rows can actually be heavier in complex workbooks).
- **Option C (Incorrect):** Full-column references work in `COUNTIFS` and `SUMIFS` too, and they scan all rows including row 1 if a criterion matches.
- **Option D (Incorrect):** Appending row 12 is included by `F:F` and missed by `$F$2:$F$11`.

</details>

---

### 35. Question

```rust
Range A2:A7 contains: [100, "", 250, "N/A", 0, 50]  (where "" is truly empty)
```

Select every accurate statement about how `COUNT`, `COUNTA`, and `COUNTIF` evaluate `A2:A7`.

- [ ] **A.** `=COUNT(A2:A7)` counts only numeric entries (`100`, `250`, `0`, `50`) and returns `4`
- [ ] **B.** `=COUNTA(A2:A7)` counts all non-empty cells (both numbers and text `"N/A"`) and returns `5`
- [ ] **C.** `=COUNTIF(A2:A7, ">0")` counts strictly positive numbers (`100`, `250`, `50`) and returns `3`
- [ ] **D.** `=COUNT(A2:A7)` includes the text string `"N/A"` and returns `5`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `COUNT` counts cells containing numeric values (`0` is numeric, empty and `"N/A"` text are excluded), giving `4`.
- **Option B (Correct):** `COUNTA` counts every non-blank cell regardless of data type, giving `5`.
- **Option C (Correct):** `">0"` matches numbers strictly greater than `0`, excluding `0`, empty, and text, giving `3`.
- **Option D (Incorrect):** `COUNT` ignores text strings like `"N/A"`.

</details>

---

### 36. Question

```rust
Orders!G2 (missing $ signs): =VLOOKUP(B2, Customers!A2:D6, 3, FALSE)
Customers has 5 rows of data in rows 2 to 6 (C01 in row 2 ... C05 in row 6).
```

An analyst writes the unlocked formula above in `Orders!G2` and drags it down to `Orders!G5` (where `B5` is `"C03"`, stored in `Customers!A4`). What happens in `G5`?

- [ ] **A.** It still returns `"Mumbai"` because `VLOOKUP` ignores row shifts on `table_array`
- [ ] **B.** The formula in `G5` becomes `=VLOOKUP(B5, Customers!A5:D9, 3, FALSE)`, skipping `Customers` rows 2–4 and returning `#N/A` even though `"C03"` exists in `Customers!A4`
- [ ] **C.** It shifts `B2` to `B5` but keeps `A2:D6` unchanged automatically
- [ ] **D.** It returns `"Enterprise"` instead of `"Mumbai"` because `col_index_num` increments to `4`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Without `$`, relative references shift downward by 1 row for every row copied down.
- **Option B (Correct):** Copying down 3 rows shifts `A2:D6` to `A5:D9`. Since `"C03"` is in row 4 (`A4`), it falls outside `A5:D9`, producing `#N/A`.
- **Option C (Incorrect):** Only `$A$2:$D$6` keeps the lookup range fixed when copied down.
- **Option D (Incorrect):** Literal integer arguments like `3` never auto-increment when copied down.

</details>

---

### 37. Question

```rust
Sheet setup:
- Cell D2 currently holds tax rate 0.18 (18%)
- Cell C2 holds =B2 * $D$2
- A colleague inserts a blank row at row 1, pushing headers and data down by 1 row.
  Wait: Suppose instead a formula on another sheet hardcoded the text address "D2" or an unupdated import overwrites D2 while tax moved to D3, OR compare referencing `TaxRate` vs literal cell expectations.
```

Wait — let's frame Q37 cleanly around `Pre-Notes.md` Practice Exercise 4! Let's read `Pre-Notes.md` line 200:
`**4. Spot the Error** A formula =B2 * $D$2 breaks after someone inserts a new row above row 2, shifting the tax rate to D3. What spreadsheet feature from this pre-read would have prevented this, and how?`
Aha! Let's ground Q37 directly in that exact scenario from `Pre-Notes.md`!

```rust
Pre-Notes Scenario:
A pricing sheet has =B2 * $D$2, and inserting a new row above row 2 shifts the tax rate value to D3 (or breaks fixed-address references assuming D2).
```

Based on `Pre-Notes.md`, which spreadsheet feature prevents this breakage when the tax rate cell moves, and why?

- [ ] **A.** Conditional Formatting, because coloring `D2` locks its position against row insertions
- [ ] **B.** A Named Range (e.g., `TaxRate`), because `=B2 * TaxRate` continues pointing to the moved tax cell by name instead of relying on a fragile cell address
- [ ] **C.** `COUNTIF`, because it counts non-empty tax cells across column D
- [ ] **D.** Sorting column B descending, because sorting keeps row 2 fixed

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Conditional Formatting only controls visual cell styling, not formula cell targeting.
- **Option B (Correct):** As taught in Section G and Exercise 4 of `Pre-Notes.md`, replacing `$D$2` with a Named Range like `TaxRate` (`=B2 * TaxRate`) keeps the formula readable and resilient when the tax cell moves.
- **Option C (Incorrect):** `COUNTIF` counts occurrences matching a criterion; it does not look up a named rate cell.
- **Option D (Incorrect):** Sorting reorders rows and does not make formulas move-proof.

</details>

---

### 38. Question

```rust
Customers sheet:
Col A: city | Col B: cust_id | Col C: name | Col D: segment
```

Using the modified `Customers` layout above, an analyst needs to pull `city` into the `Orders` sheet by matching `cust_id`. Why will `VLOOKUP` fail on `Customers!A:D`, and which formula solves it without rearranging columns?

- [ ] **A.** `VLOOKUP` cannot look left of `cust_id` (Col B) to return `city` (Col A); use `=XLOOKUP(B2, Customers!$B:$B, Customers!$A:$A, "Not found")`
- [ ] **B.** `VLOOKUP` fails because `city` is text; use `=SUMIF(Customers!B:B, B2, Customers!A:A)`
- [ ] **C.** `VLOOKUP` fails because `cust_id` is in Column B; use `=VLOOKUP(B2, Customers!$A:$D, -1, FALSE)`
- [ ] **D.** `VLOOKUP` fails because 4 columns is too wide; use `=COUNTIF(Customers!B:B, B2)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `VLOOKUP` only looks rightward from the first column of `table_array`. Decoupling `lookup_array` (`$B:$B`) and `return_array` (`$A:$A`) in `XLOOKUP` cleanly returns a column to the left.
- **Option B (Incorrect):** `SUMIF` aggregates numbers and returns `0` on text columns, not a city name.
- **Option C (Incorrect):** `VLOOKUP` does not accept negative `col_index_num` values (it returns `#VALUE!`).
- **Option D (Incorrect):** `VLOOKUP` supports tables with many columns; `COUNTIF` returns an integer count, not a city.

</details>

---

### 39. Question

```rust
Orders!G8 formula: =VLOOKUP(B8, Customers!$A$2:$D$6, 3, FALSE)
```

In real-world datasets, select every root cause that can make an exact-match `VLOOKUP` return `#N/A` even when the ID appears visually present in the lookup table.

- [ ] **A.** Extra trailing or leading whitespace in one sheet (e.g., `"C04 "` vs `"C04"`)
- [ ] **B.** Storing a numeric ID as text `"1004"` in one table and as a number `1004` in the other
- [ ] **C.** The `lookup_value` genuinely does not exist in the first column of `table_array` (or was excluded because `table_array` wasn't locked with `$` when copied down)
- [ ] **D.** Using `$A$2:$D$6` with absolute dollar signs on both rows and columns

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Exact match (`FALSE`) treats `"C04 "` and `"C04"` as unequal strings, producing `#N/A`.
- **Option B (Correct):** Type mismatches between text-formatted numbers and numeric values fail exact matching.
- **Option C (Correct):** Missing keys or a shifted unlocked lookup range (`A8:D12`) both cause `#N/A`.
- **Option D (Incorrect):** Locking `$A$2:$D$6` with `$` *prevents* `#N/A` caused by range drift; it never causes `#N/A`.

</details>

---

### 40. Question

```rust
Customers!$A$2:$D$6 (unsorted or missing C06):
C01 | Alice   | Mumbai | Enterprise
C02 | Bob     | Pune   | SMB
C03 | Charlie | Mumbai | Enterprise
C04 | Diana   | Delhi  | SMB
C05 | Eve     | Bangalore | SMB

Formula in Orders: =VLOOKUP("C06", Customers!$A$2:$D$6, 3, TRUE)
```

An analyst accidentally sets the fourth argument of `VLOOKUP` to `TRUE` (approximate match) while looking up `"C06"`, which does not exist in `Customers`. What happens?

- [ ] **A.** It returns `#N/A` safely to warn that `"C06"` is missing
- [ ] **B.** It silently matches `"C05"` (the largest key less than `"C06"`) and returns `"Bangalore"`, falsely assigning Eve's city to a nonexistent customer
- [ ] **C.** It automatically appends `"C06"` as row 7 in `Customers`
- [ ] **D.** It returns all 5 cities concatenated together

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Only `FALSE` (exact match) returns `#N/A` when `"C06"` is missing; `TRUE` falls back to the largest value `≤ "C06"`.
- **Option B (Correct):** Because `"C01"`–`"C05"` are sorted ascending, approximate match stops at `"C05"` and silently returns `"Bangalore"`—a dangerous silent data-integrity bug for IDs.
- **Option C (Incorrect):** Formulas are read-only and never insert rows into other sheets.
- **Option D (Incorrect):** `VLOOKUP` always returns a single cell's value.

</details>

---

### 41. Question

Select every condition that must hold before you should intentionally use `TRUE` (approximate match) in `VLOOKUP` (per `video_summary.md`).

- [ ] **A.** The lookup column (first column of `table_array`) is sorted in ascending order
- [ ] **B.** You are performing a range-based or bracket/band lookup (such as tax brackets, discount tiers, or score grades) rather than an exact ID lookup
- [ ] **C.** You want values falling between two thresholds to map to the lower threshold's tier
- [ ] **D.** You are matching `order_id` or `cust_id` strings that may be missing or unsorted

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Approximate `VLOOKUP(..., TRUE)` requires the first column to be sorted ascending to work reliably.
- **Option B (Correct):** `video_summary.md` states: use `TRUE` only when data is sorted and you need range-based lookups.
- **Option C (Correct):** `TRUE` finds the largest boundary value less than or equal to `lookup_value`, ideal for continuous bands.
- **Option D (Incorrect):** IDs must always use `FALSE` (exact match).

</details>

---

### 42. Question

```rust
Goal: Count completed orders with amount > 50,000 across rows 2 to 11.
Approach 1 (Helper column + nested IF): =IF(F2="completed", IF(E2>50000, 1, 0), 0)  copied down, then SUM
Approach 2 (Single formula): =COUNTIFS(F2:F11, "completed", E2:E11, ">50000")
```

Why does `video_summary.md` explicitly advise using `COUNTIFS`/`SUMIFS` (Approach 2) instead of nested `IF` statements (Approach 1)?

- [ ] **A.** Nested `IF` statements cannot compare numbers greater than `50,000`
- [ ] **B.** `COUNTIFS`/`SUMIFS` evaluate multiple `AND` conditions cleanly in one self-contained cell without cluttering the raw data table with extra helper columns or fragile nested branches
- [ ] **C.** `COUNTIFS` runs on unsorted data whereas `IF` requires sorting first
- [ ] **D.** Nested `IF` formulas do not update when `amount` changes

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `IF` can compare any numbers, including `>50000`.
- **Option B (Correct):** `COUNTIFS`/`SUMIFS` keep dashboard logic concise, readable, and easy to maintain in a single summary cell rather than scattering helper columns and nested `IF`s.
- **Option C (Incorrect):** Neither `COUNTIFS` nor `IF` requires sorting.
- **Option D (Incorrect):** Both `IF` and `COUNTIFS` recalculate when underlying cells change.

</details>

---

### 43. Question

```rust
Desired Pivot Table grid:
- Down the left: Region (North, South, East, West)
- Across the top: Segment (Enterprise, SMB)
- Whole-table slicer/filter: Status = completed
- Inside each cell: BOTH Total Revenue AND Number of Orders
```

How should the Pivot Table fields be configured in the Values area to show both metrics per Region–Segment cell?

- [ ] **A.** Put `Amount` in Values (set to **Sum**) and also put `Order ID` (or `Amount` a second time) in Values (set to **Count**)
- [ ] **B.** Put `Amount` in Columns and `Order ID` in Rows
- [ ] **C.** Put `Order ID` in Filters and `Amount` in Rows
- [ ] **D.** Create a separate Pivot Table for each Region because Pivot Tables only allow one field in Values

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** As noted in `Notes.md`, a second Value field (`Count of Order ID`) can be added alongside `Sum of Amount` in the **Values** area so every grid intersection shows both revenue and order count.
- **Option B (Incorrect):** Putting `Amount` and `Order ID` in Columns/Rows lists individual values as headers instead of aggregating them.
- **Option C (Incorrect):** Neither `Order ID` nor `Amount` is being used as a filter/row dimension here.
- **Option D (Incorrect):** Pivot Tables easily support multiple fields in the **Values** area.

</details>

---

### 44. Question

```rust
Pivot_Region (sorted descending by revenue):
Row 4: North | 130000
Row 5: South | 99000
Row 6: East  | 65000
Row 7: West  | 15000

Dashboard!B15: =Pivot_Region!B4
```

Select every potential issue if someone later changes the live Pivot Table layout (for example, sorting Regions alphabetically A→Z or adding `Segment` above `Region` in Rows) while `Dashboard!B15` stays `=Pivot_Region!B4`.

- [ ] **A.** If sorted alphabetically (`East`, `North`, `South`, `West`), `=Pivot_Region!B4` will now display `East`'s revenue (`65000`) in the Dashboard cell labeled `North`
- [ ] **B.** Adding `Segment` to Rows shifts cell positions downward, so `B4` may become a segment subtotal instead of `North`'s total
- [ ] **C.** Because `=Pivot_Region!B4` is a fixed address reference, it does not automatically follow the `"North"` label if `"North"` moves to row 5
- [ ] **D.** Changing the Pivot Table layout automatically rewrites `Dashboard!B15` from `B4` to `B5` to follow `"North"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Alphabetical sorting puts `East` in row 4, causing `=Pivot_Region!B4` to pull `65000` under `North`'s Dashboard label unless `A15` also points to `Pivot_Region!A4` (and even then, `North` wouldn't stay on row 15's fixed expectation).
- **Option B (Correct):** Inserting a second row dimension changes row coordinates of all region totals.
- **Option C (Correct):** `Notes.md` specifically warns that `=PivotRegion!B4` points to a fixed cell coordinate, not a tracked label.
- **Option D (Incorrect):** Standard cell references do not dynamically re-point themselves when a Pivot Table re-sorts or reshapes.

</details>

---

### 45. Question

```rust
Orders!E2:E11 amounts:
7 completed orders sum to 309,000
2 cancelled orders sum to 12,800
1 pending order equals 12,000
```

An analyst uses the UI Filter on `Orders!F1:F11` to display only `status = completed`, and then types `=SUM(E2:E11)` below the table expecting `309,000`. What does `=SUM(E2:E11)` actually return, and why?

- [ ] **A.** `309,000`, because `SUM` automatically skips rows hidden by a filter
- [ ] **B.** `333,800`, because `SUM(E2:E11)` still adds hidden cancelled and pending rows; `=SUMIF(F2:F11, "completed", E2:E11)` (or `SUBTOTAL`) is needed to sum only completed orders
- [ ] **C.** `#VALUE!`, because `SUM` cannot run while a filter is active
- [ ] **D.** `12,800`, because `SUM` sums only the hidden rows

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Standard `SUM` includes *all* cells in `E2:E11`, even those hidden by an AutoFilter.
- **Option B (Correct):** Filtering hides non-matching rows visually without removing their values from `SUM(E2:E11)`, so it returns `309,000 + 12,800 + 12,000 = 333,800`. Using `SUMIF` explicitly enforces the condition in the formula itself.
- **Option C (Incorrect):** `SUM` runs normally while a filter is active.
- **Option D (Incorrect):** `SUM` does not isolate hidden rows.

</details>

---

### 46. Question

```rust
Orders columns:
E: amount | F: status | G: city | H: segment
```

Select every question–formula pairing that correctly solves the stated business question.

- [ ] **A.** "How many total orders are in the SMB segment?" → `=COUNTIF(Orders!$H$2:$H$11, "SMB")`
- [ ] **B.** "What is the average amount across completed orders?" → `=AVERAGEIF(Orders!$F$2:$F$11, "completed", Orders!$E$2:$E$11)`
- [ ] **C.** "What is total revenue from Enterprise completed orders?" → `=SUMIFS(Orders!$E$2:$E$11, Orders!$H$2:$H$11, "Enterprise", Orders!$F$2:$F$11, "completed")`
- [ ] **D.** "How many completed orders exceeded 50,000?" → `=SUMIFS(Orders!$E$2:$E$11, Orders!$F$2:$F$11, "completed", Orders!$E$2:$E$11, ">50000")`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `COUNTIF` counts all rows where `segment` equals `"SMB"`.
- **Option B (Correct):** `AVERAGEIF` averages `amount` where `status` equals `"completed"`.
- **Option C (Correct):** `SUMIFS` sums `amount` where both `segment = "Enterprise"` and `status = "completed"`.
- **Option D (Incorrect):** `SUMIFS` returns total *rupees* (`260000`), not the *count* of orders (`4`); counting requires `COUNTIFS`.

</details>

---

### 47. Question

```rust
Pre-Notes Exercise 2:
A colleague builds a Pivot Table with Region in Rows and Sum of Amount in Values, then insists they must still write a =SUMIF(...) formula inside the Pivot Table to see regional totals.
```

Why is the colleague's extra `=SUMIF(...)` step unnecessary?

- [ ] **A.** A Pivot Table automatically groups by Region and aggregates `Sum of Amount` for every category row—answering total sales per region with zero formulas required
- [ ] **B.** Because Pivot Tables disallow any formulas from existing anywhere in the same workbook
- [ ] **C.** Because `SUMIF` cannot group by Region
- [ ] **D.** Because Pivot Tables already run `VLOOKUP` on every row automatically

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** As highlighted in `Pre-Notes.md` (Section C & Exercise 2), dragging `region` to Rows and `amount` (Sum) to Values directly computes every regional total automatically.
- **Option B (Incorrect):** Other sheets (like `Dashboard`) frequently contain formulas alongside Pivot Tables.
- **Option C (Incorrect):** `SUMIF` *can* sum by Region (as seen in `Pivot_Region`'s formula emulation), it's simply redundant when an actual Pivot Table is already built.
- **Option D (Incorrect):** Pivot Tables aggregate columns in a single table; they do not perform `VLOOKUP` joins.

</details>

---

### 48. Question

```rust
Orders!F1: "status"  | Orders!E1: "amount"
Orders!F2:F11: completed / cancelled / pending
Orders!F13: "Note: city/segment use VLOOKUP..."
```

Suppose someone later writes `"completed"` inside a free-text note in `Orders!F15` and puts a summary number `5000` in `Orders!E15` on the same sheet. How does `=SUMIF(Orders!F:F, "completed", Orders!E:E)` behave compared to `=SUMIF(Orders!$F$2:$F$11, "completed", Orders!$E$2:$E$11)`?

- [ ] **A.** Both ignore row 15 because `SUMIF` automatically stops at the first blank row (`row 12`)
- [ ] **B.** `F:F` / `E:E` accidentally includes row 15 and inflates the total by `5,000`, whereas `$F$2:$F$11` / `$E$2:$E$11` stays immune to stray rows below the table
- [ ] **C.** `$F$2:$F$11` produces a `#REF!` error if row 15 has text
- [ ] **D.** `F:F` skips row 15 because row 15 is outside the Pivot Table

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `SUMIF` never stops at blank rows; full-column `F:F` evaluates every row from 1 to 1,048,576.
- **Option B (Correct):** Full-column references scan everything below the table, so stray notes/totals in matching columns pollute the sum, whereas bounded `$F$2:$F$11` isolates only the order table rows.
- **Option C (Incorrect):** Adding content in row 15 never causes `#REF!` in `$F$2:$F$11`.
- **Option D (Incorrect):** `SUMIF(F:F, ...)` knows nothing about Pivot Table bounds.

</details>

---

### 49. Question

Select every valid step in the exact workflow for building a live Regional Sales Pivot Table from `Orders!A1:H11`.

- [ ] **A.** Select the full data range `A1:H11`, including the column header row (`order_id`, `cust_id`, ..., `segment`)
- [ ] **B.** Click **Insert → PivotTable** and choose a new worksheet (or an existing destination sheet)
- [ ] **C.** Drag `region` into **Rows**, `amount` into **Values** (set to **Sum**), and `status` into **Filters** (filtered to `completed`)
- [ ] **D.** Delete all `cancelled` and `pending` rows from `Orders` first because Pivot Tables do not support a **Filters** area

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Pivot Tables require headers in row 1 so field names appear in the PivotTable Fields list.
- **Option B (Correct):** `Insert -> PivotTable` creates the Pivot Table on a new or specified sheet.
- **Option C (Correct):** Placing `region` in Rows, `Sum of amount` in Values, and `status` in Filters produces the exact Regional Sales Summary.
- **Option D (Incorrect):** Pivot Tables have a dedicated **Filters** area specifically so you can slice by `status` non-destructively.

</details>

---

### 50. Question

```rust
Orders!E2:E11: 10 order amounts (7 completed = 309,000; 2 cancelled = 12,800; 1 pending = 12,000)
Faulty formula: =SUMIF(F2:F11, "completed", E2:E11) / COUNTA(E2:E11)
```

What mistake is inside the faulty formula above, and what incorrect value does it produce instead of the true completed average (`44,142.86`)?

- [ ] **A.** `COUNTA(E2:E11)` counts all `10` orders instead of only the `7` completed orders, returning `30,900` instead of `44,142.86`
- [ ] **B.** `SUMIF` sums all `10` orders (`333,800`), returning `47,685.71`
- [ ] **C.** `COUNTA` returns `0` on numeric cells, causing `#DIV/0!`
- [ ] **D.** The formula is actually valid and returns `44,142.86`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `SUMIF` correctly sums only the 7 completed orders (`309,000`), but `COUNTA(E2:E11)` unconditionally counts all 10 non-empty amount cells, yielding `309,000 / 10 = 30,900` instead of `309,000 / 7 = 44,142.86`. Replacing `COUNTA` with `COUNTIF(F2:F11, "completed")` (or using `AVERAGEIF`) fixes it.
- **Option B (Incorrect):** `SUMIF` filters to `"completed"` (`309,000`), not `333,800`.
- **Option C (Incorrect):** `COUNTA` counts non-empty cells of any type, including numbers, so it returns `10`.
- **Option D (Incorrect):** Dividing a filtered sum by an unfiltered count skews the average downward.

</details>

---
### 51. Question

```rust
Orders!A13 Note:
XLOOKUP(B2, Customers!$A:$A, Customers!$C:$C, "Unknown")

Customers!$A:$C has keys C01..C05. Row 12 has B12 = "C99".
```

Comparing `=VLOOKUP(B12, Customers!$A$2:$D$6, 3, FALSE)` and `=XLOOKUP(B12, Customers!$A:$A, Customers!$C:$C, "Unknown")` when `B12` contains `"C99"`, what does each formula return?

- [ ] **A.** Both return `#N/A`
- [ ] **B.** `VLOOKUP` returns `#N/A`, whereas `XLOOKUP` returns `"Unknown"`
- [ ] **C.** `VLOOKUP` returns `"Bangalore"`, whereas `XLOOKUP` returns `0`
- [ ] **D.** Both return `"Unknown"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `XLOOKUP` was passed `"Unknown"` as its 4th (`if_not_found`) argument, so it avoids `#N/A`.
- **Option B (Correct):** Exact-match `VLOOKUP` returns `#N/A` when `"C99"` is absent, whereas `XLOOKUP` returns its custom fallback `"Unknown"`.
- **Option C (Incorrect):** `VLOOKUP(..., FALSE)` never falls back to `"Bangalore"` (only `TRUE` does), and `XLOOKUP` returns `"Unknown"`, not `0`.
- **Option D (Incorrect):** `VLOOKUP` has no built-in `if_not_found` parameter.

</details>

---

### 52. Question

```rust
Pre-Notes Exercise 5 Sales Sheet Columns:
rep_name | region | amount | date
```

Select every correct tool choice from `Pre-Notes.md` to answer the three analysis tasks on this sales sheet.

- [ ] **A.** Count how many sales each rep made → `=COUNTIF(rep_range, "RepName")` (or Pivot Table with `rep_name` in Rows and Count in Values)
- [ ] **B.** Get total revenue per region → Pivot Table with `region` in Rows and `Sum of amount` in Values (or `=SUMIF(...)`)
- [ ] **C.** Visually flag any sale under a target amount → Conditional Formatting rule (`Cell Value < target`)
- [ ] **D.** Temporarily hide sales below target without formatting → `=XLOOKUP(target, amount_range, rep_range)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `COUNTIF` (or a Pivot Table count) directly counts sales per rep.
- **Option B (Correct):** A Pivot Table with `region` in Rows and `Sum of amount` in Values summarizes total revenue per region cleanly.
- **Option C (Correct):** Conditional Formatting visually flags cells below target automatically.
- **Option D (Incorrect):** Hiding rows temporarily uses a **Filter**, not `XLOOKUP`.

</details>

---

### 53. Question

```rust
Modified Customers table:
Row 2: C01 | Alice | Mumbai    | Enterprise
Row 3: C02 | Bob   | Pune      | SMB
Row 4: C01 | Alice | Bengaluru | Enterprise

Formula: =VLOOKUP("C01", Customers!$A$2:$D$4, 3, FALSE)
```

If a lookup table accidentally contains duplicate `cust_id` entries (`"C01"` in both Row 2 and Row 4), what does `VLOOKUP` return?

- [ ] **A.** `"Bengaluru"` (the last matching row)
- [ ] **B.** `"Mumbai"` (the first matching row encountered from top to bottom)
- [ ] **C.** `"Mumbai, Bengaluru"` (both values joined)
- [ ] **D.** `#VALUE!` because duplicate keys are disallowed in `VLOOKUP`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** By default `VLOOKUP` scans top-to-bottom and stops at the first exact match, never the last.
- **Option B (Correct):** `VLOOKUP` always returns the first match found scanning downward, which is why primary keys in lookup tables like `Customers` should be unique.
- **Option C (Incorrect):** `VLOOKUP` returns a single cell value, not a concatenated list.
- **Option D (Incorrect):** `VLOOKUP` does not raise an error on duplicate keys; it silently picks the first one.

</details>

---

### 54. Question

```rust
Pivot_Region!B4:
=SUMIFS(Orders!$E$2:$E$11, Orders!$D$2:$D$11, A4, Orders!$F$2:$F$11, "completed")
```

Why does `Pivot_Region!B4` lock `$E$2:$E$11`, `$D$2:$D$11`, and `$F$2:$F$11` with dollar signs (`$`), while intentionally leaving `A4` WITHOUT dollar signs?

- [ ] **A.** Because `A4` contains text and text cells cannot accept `$` signs
- [ ] **B.** Because copying the formula down to `B5:B7` must keep the `Orders` data ranges fixed while letting `A4` shift relatively to `A5` (`South`), `A6` (`East`), and `A7` (`West`)
- [ ] **C.** Because leaving `A4` unlocked turns `SUMIFS` into an `OR` condition
- [ ] **D.** Because `Orders` is on another sheet and cross-sheet references require `$`, whereas same-sheet references forbid `$`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `$` works identically on cells holding text or numbers.
- **Option B (Correct):** Absolute references lock the source table bounds (`Orders!$E$2:$E$11`, etc.), while relative `A4` updates row-by-row to match each region label in `A5:A7`.
- **Option C (Incorrect):** Reference locking affects formula copy-down behavior, not Boolean `AND`/`OR` semantics.
- **Option D (Incorrect):** Both same-sheet and cross-sheet references support `$` freely.

</details>

---

### 55. Question

```rust
Orders!E2:E11 = amount | Orders!H2:H11 = segment | Orders!F2:F11 = status
```

Select every broken `SUMIFS` / `COUNTIFS` formula below that will return an error (`#VALUE!`) or silently wrong syntax.

- [ ] **A.** `=SUMIFS(Orders!$E$2:$E$11, Orders!$H$2:$H$10, "Enterprise", Orders!$F$2:$F$11, "completed")`
- [ ] **B.** `=SUMIFS(Orders!$H$2:$H$11, "Enterprise", Orders!$E$2:$E$11)`
- [ ] **C.** `=COUNTIFS(Orders!$E$2:$E$11, >50000, Orders!$F$2:$F$11, "completed")`
- [ ] **D.** `=SUMIFS(Orders!$E$2:$E$11, Orders!$H$2:$H$11, "Enterprise", Orders!$F$2:$F$11, "completed")`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `H2:H10` has 9 rows whereas `E2:E11` and `F2:F11` have 10 rows; mismatched dimensions trigger `#VALUE!`.
- **Option B (Correct):** This formula is broken because `SUMIFS` requires `sum_range` (`E2:E11`) first, not last (`SUMIF` order); also it passes text `"Enterprise"` as criteria without pairing properly with `sum_range` first.
- **Option C (Correct):** This formula is broken because comparison operator `>50000` is unquoted, which causes a formula syntax error instead of `">50000"`.
- **Option D (Incorrect):** This is the exact valid `Dashboard!B10` pattern (`sum_range` first, equal-length ranges, quoted criteria).

</details>

---

### 56. Question

```rust
Orders!F2:F11 statuses: 7 "completed", 2 "cancelled", 1 "pending"
```

An analyst wants to count orders whose status is EITHER `"cancelled"` OR `"pending"` and writes `=COUNTIFS(Orders!F2:F11, "cancelled", Orders!F2:F11, "pending")`. What does that formula return, and how should the analyst fix it?

- [ ] **A.** It returns `3`; no fix is needed
- [ ] **B.** It returns `0` because `COUNTIFS` uses `AND` logic (a cell cannot equal both `"cancelled"` and `"pending"` simultaneously); fix it with `=COUNTIF(F2:F11,"cancelled") + COUNTIF(F2:F11,"pending")` (which returns `3`)
- [ ] **C.** It returns `#VALUE!`; fix it by replacing `COUNTIFS` with `VLOOKUP`
- [ ] **D.** It returns `10`; fix it by wrapping in `AVERAGEIF`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `COUNTIFS` enforces `AND` across all criteria pairs, never `OR`.
- **Option B (Correct):** No single status cell can be both `"cancelled"` and `"pending"` at once, so `COUNTIFS` returns `0`. Adding two mutually exclusive `COUNTIF` calls (`2 + 1 = 3`) implements `OR` correctly (or `=COUNTIF(F2:F11, "<>completed")` when only those 3 statuses exist).
- **Option C (Incorrect):** `COUNTIFS` on the same range is syntactically valid and returns `0`, not `#VALUE!`.
- **Option D (Incorrect):** It does not return `10`.

</details>

---

### 57. Question

```rust
video_summary.md Note:
"Pivot tables update automatically when source data changes, but formulas referencing them may require manual refresh in some cases."
```

Suppose you update `Orders!E11` from `12000` to `25000` and change `Orders!F11` from `"pending"` to `"completed"`. In Excel, why might a live Pivot Table and a Dashboard cell referencing `=PivotRegion!B4` temporarily show stale numbers until refreshed?

- [ ] **A.** Excel Pivot Tables read from an internal Pivot Cache that often requires **PivotTable Analyze → Refresh** (or `Refresh All`) after source edits before both the Pivot Table and cells referencing it reflect the new numbers
- [ ] **B.** `=PivotRegion!B4` freezes the source sheet `Orders` permanently once created
- [ ] **C.** Excel automatically deletes `PivotRegion` whenever `Orders` is edited
- [ ] **D.** `SUMIF` formulas also never recalculate in Excel without rebuilding the workbook

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In Excel, Pivot Tables snapshot source data in a Pivot Cache and do not always auto-refresh on every cell edit unless refreshed (`Refresh All`), whereas direct `SUMIF`/`SUMIFS` formulas recalculate immediately.
- **Option B (Incorrect):** `=PivotRegion!B4` never locks `Orders`.
- **Option C (Incorrect):** Editing source rows never deletes the Pivot sheet.
- **Option D (Incorrect):** Standard `SUMIF`/`SUMIFS` formulas recalculate automatically whenever calculation mode is Automatic.

</details>

---

### 58. Question

```rust
Orders!E2:E11 has amounts [65000, 12000, 800, 65000, 65000, 12000, 15000, 22000, 65000, 12000].
Conditional Formatting rule applied to E2:E11: Highlight cells > 50000 in green.
```

Select every true statement about applying this Conditional Formatting rule to `Orders!E2:E11`.

- [ ] **A.** The four `65000` cells (`E2`, `E5`, `E6`, `E10`) are visually highlighted in green
- [ ] **B.** The numeric values stored inside `E2:E11` remain unchanged, so `=SUM(E2:E11)` and `=COUNTIFS(...)` still return the exact same numbers
- [ ] **C.** If `E4` (`800`) is later edited to `60000`, Conditional Formatting automatically highlights `E4` in green too
- [ ] **D.** Conditional Formatting deletes any rows below `50000` from the range

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Four cells in `E2:E11` exceed `50,000` (all `65000`), so they match the rule.
- **Option B (Correct):** Conditional Formatting changes only cell appearance (fill/font/icons), never underlying values or formula outputs.
- **Option C (Correct):** Conditional Formatting rules evaluate dynamically whenever cell values change.
- **Option D (Incorrect):** Conditional Formatting never hides or deletes rows.

</details>

---

### 59. Question

```rust
Customers!$A$2:$D$6 has 4 columns:
A: cust_id | B: name | C: city | D: segment

Analyst types in Orders!I2: =VLOOKUP(B2, Customers!$A$2:$D$6, 5, FALSE)
```

What does `Orders!I2` return when `col_index_num` is set to `5` on a 4-column `table_array`?

- [ ] **A.** `"Enterprise"` (wrapping around to column 1 or 4)
- [ ] **B.** `#REF!` because column index `5` exceeds the 4 columns present in `$A$2:$D$6`
- [ ] **C.** `0`
- [ ] **D.** `"C01"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `VLOOKUP` never wraps around columns.
- **Option B (Correct):** Asking for column 5 of a 4-column range (`A:D`) is an invalid column reference, returning `#REF!`.
- **Option C (Incorrect):** It returns `#REF!`, not `0`.
- **Option D (Incorrect):** `"C01"` is column 1, not column 5.

</details>

---

### 60. Question

```rust
Orders!A1:H11 columns:
order_id | cust_id | product | region | amount | status | city | segment
```

An analyst enables AutoFilter on `Orders!A1:H11`, filters `city` to `"Mumbai"`, and simultaneously filters `segment` to `"Enterprise"`. Which rows remain visible, and how do multiple column filters combine?

- [ ] **A.** Filters across different columns combine with `OR` logic, showing Mumbai rows plus Pune SMB rows
- [ ] **B.** Filters across different columns combine with `AND` logic, showing the 5 rows where `city = "Mumbai"` AND `segment = "Enterprise"` (`O1001`, `O1003`, `O1004`, `O1006`, `O1009`)
- [ ] **C.** Applying a filter on `segment` automatically clears the filter on `city`
- [ ] **D.** Only `completed` rows remain visible automatically

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Multi-column AutoFilters combine with `AND`, not `OR`.
- **Option B (Correct):** Every active column filter restricts the visible rows simultaneously (`AND` logic). In `Orders`, `C01` (`O1001`, `O1003`, `O1009`) and `C03` (`O1004`, `O1006`) are all Mumbai + Enterprise (5 rows).
- **Option C (Incorrect):** Multiple columns can be filtered concurrently.
- **Option D (Incorrect):** `status` was not filtered, so cancelled orders `O1003` and `O1006` remain visible too.

</details>

---

### 61. Question

```rust
Notes.md line 121:
- SMB order count (completed only): =COUNTIFS(Orders!H:H, "SMB", Orders!F:F, "Completed")

Session16_Dashboard_Answer_Key.xlsx Dashboard!C11:
- Segment: SMB | C11 formula: =COUNTIF(Orders!$H$2:$H$11, A11)
```

Select every accurate statement comparing the `Notes.md` formula and the `Dashboard!C11` workbook formula.

- [ ] **A.** The `Notes.md` `COUNTIFS` formula counts only `completed` SMB orders and returns `4`
- [ ] **B.** `Dashboard!C11` uses `COUNTIF` without a `status` filter, so it counts all SMB orders (`completed` + `pending`) and returns `5`
- [ ] **C.** The difference of `1` between `5` and `4` comes from order `O1010` (`C05`, `SMB`, `pending`)
- [ ] **D.** Both formulas return `4` because `COUNTIF` automatically excludes `"pending"` rows

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Filtering both `segment = "SMB"` and `status = "completed"` keeps `O1002`, `O1005`, `O1007`, `O1008` → count `4`.
- **Option B (Correct):** `Dashboard!C11` checks only `Orders!$H$2:$H$11 = "SMB"`, counting all 5 SMB orders regardless of status.
- **Option C (Correct):** `O1010` (`C05`, `Bangalore`, `SMB`, `pending`) is the 5th SMB order excluded by `COUNTIFS`.
- **Option D (Incorrect):** `COUNTIF` does not implicitly filter by `status`.

</details>

---

### 62. Question

```rust
Orders!F2:F11 stores lowercase "completed", "cancelled", "pending".
Notes.md writes: =SUMIF(Orders!F2:F11, "Completed", Orders!E2:E11)
```

In Excel and Google Sheets, what happens when the formula criterion uses Title Case (`"Completed"`) while the worksheet cells store lowercase (`"completed"`)?

- [ ] **A.** It returns `0` because `SUMIF` is strictly case-sensitive
- [ ] **B.** It still matches all 7 completed rows and returns `309,000`, because `SUMIF`/`COUNTIF`/`SUMIFS`/`COUNTIFS` text matching is case-insensitive
- [ ] **C.** It returns `#NAME?`
- [ ] **D.** It matches only the first row and stops

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Unlike SQL in case-sensitive databases (e.g., PostgreSQL), spreadsheet `SUMIF`/`COUNTIF`/`VLOOKUP` are case-insensitive.
- **Option B (Correct):** `"Completed"` and `"completed"` match identically in spreadsheet conditional functions, returning `309,000`.
- **Option C (Incorrect):** Valid quoted text never triggers `#NAME?`.
- **Option D (Incorrect):** `SUMIF` aggregates all matching rows, not just the first.

</details>

---

### 63. Question

```rust
Orders!E2:E11: [65000, 12000, 800, 65000, 65000, 12000, 15000, 22000, 65000, 12000]
Formula: =SUMIF(Orders!E2:E11, ">50000")
```

Notice that `sum_range` (the 3rd argument) is omitted above. What does this 2-argument `=SUMIF(Orders!E2:E11, ">50000")` return?

- [ ] **A.** `#VALUE!` because `SUMIF` always requires 3 arguments
- [ ] **B.** `4`, the count of orders over `50,000`
- [ ] **C.** `260,000`, because when `sum_range` is omitted, `SUMIF` sums the `range` (`E2:E11`) itself for all cells matching `">50000"`
- [ ] **D.** `333,800`, the sum of all 10 orders

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** The third argument (`[sum_range]`) in `SUMIF` is optional.
- **Option B (Incorrect):** `4` is returned by `COUNTIF`, not `SUMIF`.
- **Option C (Correct):** When `[sum_range]` is omitted, `SUMIF` sums the same cells being tested (`E2:E11`): four orders of `65,000` each = `4 × 65,000 = 260,000`.
- **Option D (Incorrect):** Only values `> 50,000` are summed, not all 10 orders.

</details>

---

### 64. Question

```rust
Session16_Dashboard_Answer_Key.xlsx checks:
- Dashboard!B3 (Total Completed Revenue) = 309,000
- Dashboard!B10 (Enterprise completed) = 195,000
- Dashboard!B11 (SMB completed) = 114,000
- Pivot_Region!B8 (Grand Total completed) = 309,000
```

Select every valid manual cross-check recommended by `video_summary.md` ("Verify calculations manually before implementing in dashboards") for auditing this dashboard.

- [ ] **A.** Verify that `Enterprise completed + SMB completed = Total Completed Revenue` (`195,000 + 114,000 = 309,000`)
- [ ] **B.** Verify that the sum of regional completed totals (`130,000 + 99,000 + 65,000 + 15,000`) equals `Dashboard!B3` (`309,000`)
- [ ] **C.** Verify that `Dashboard!B5` (`Avg Completed Order Value = 44,142.86`) equals `Dashboard!B3 / Pivot_Region!C8` (`309,000 / 7`)
- [ ] **D.** Verify that `Dashboard!C10 + Dashboard!C11` (`5 + 5 = 10`) equals `Pivot_Region!C8` (`7`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Since every customer is either `Enterprise` or `SMB`, their completed revenues must partition `Total Completed Revenue` (`195,000 + 114,000 = 309,000`).
- **Option B (Correct):** All four regions (`North`, `South`, `East`, `West`) must sum to `309,000`.
- **Option C (Correct):** `309,000 / 7 = 44,142.857...`, matching `AVERAGEIF`.
- **Option D (Incorrect):** `C10` and `C11` count *all* 10 orders across all statuses (`COUNTIF`), whereas `Pivot_Region!C8` counts only the `7` *completed* orders (`COUNTIFS`), so `10 ≠ 7` by design.

</details>

---

### 65. Question

```rust
Original Customers: A: cust_id | B: name | C: city | D: segment
Orders!G2 (VLOOKUP): =VLOOKUP(B2, Customers!$A$2:$D$6, 3, FALSE)
Orders!G2 (XLOOKUP): =XLOOKUP(B2, Customers!$A$2:$A$6, Customers!$C$2:$C$6, "Unknown")
```

Suppose someone inserts a new column `phone` between `name` (Col B) and `city` (Col C) in `Customers`, pushing `city` to Column D and `segment` to Column E. What happens to the two formulas in `Orders!G2`?

- [ ] **A.** Both formulas break and return `#N/A`
- [ ] **B.** `VLOOKUP` silently starts returning `phone` (now Column 3) because `col_index_num` stays hardcoded as `3`, whereas `XLOOKUP` automatically adjusts `Customers!$C$2:$C$6` to `Customers!$D$2:$D$6` and still returns `city`
- [ ] **C.** `XLOOKUP` starts returning `phone`, whereas `VLOOKUP` automatically changes `3` to `4`
- [ ] **D.** Both formulas automatically adjust to return `city`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Neither returns `#N/A`; `cust_id` is still in Column A.
- **Option B (Correct):** This demonstrates the exact structural fragility highlighted in `Pre-Notes.md`: `VLOOKUP`'s integer column index `3` stays `3` when columns shift, silently pulling the wrong column (`phone`), while `XLOOKUP`'s range reference updates automatically with the moved column.
- **Option C (Incorrect):** Integer literals in `VLOOKUP` never auto-update on column insertion; range references do.
- **Option D (Incorrect):** `VLOOKUP` keeps `col_index_num = 3`.

</details>

---

### 66. Question

```rust
Session16_Dashboard_Answer_Key.xlsx Dashboard!A21 reads:
"West and North lead completed revenue this period — replicate the North campaign playbook in Q2 and review the South pipeline for cancelled-order causes."

Meanwhile, Pivot_Region shows:
North: 130,000 (2 completed) | South: 99,000 (3 completed) | East: 65,000 (1 completed) | West: 15,000 (1 completed)
And Orders shows cancelled orders are O1003 (North) and O1006 (East), with 0 cancelled in South.
```

What critical analytical lesson does comparing `Dashboard!A21` against `Pivot_Region` and `Orders` illustrate?

- [ ] **A.** Always verify static text recommendations against the live formula/Pivot numbers: here `North` (130K) and `South` (99K) actually lead revenue (not `West` at 15K), and `North`/`East` have the cancelled orders (not `South`)
- [ ] **B.** `Dashboard!A21` proves that `SUMIFS` inverted `South` and `West`
- [ ] **C.** Static text notes in Excel automatically rewrite themselves when `Pivot_Region` updates
- [ ] **D.** `West` leads revenue because `15,000` is the highest single-order average

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Static narrative text in a cell like `A21` does not recalculate dynamically like formulas—auditing the text against `Pivot_Region` (`North 130K`, `South 99K`, `East 65K`, `West 15K`) and `Orders` (`O1003` North cancelled, `O1006` East cancelled) catches stale or inaccurate commentary before sharing with stakeholders.
- **Option B (Incorrect):** The formulas in `Pivot_Region` and `Dashboard!B15:B18` are completely accurate (`North 130,000`, `South 99,000`, `East 65,000`, `West 15,000`); only the typed text in `A21` contradicts the data.
- **Option C (Incorrect):** Plain text strings never auto-update.
- **Option D (Incorrect):** `West` has the lowest revenue (`15,000`), and `North`/`East`/`South` average higher (`65K`, `65K`, `33K`).

</details>

---

### 67. Question

```rust
Orders!A1:H11:
A: order_id | B: cust_id | C: product | D: region | E: amount | F: status | G: city | H: segment
```

Select every consequence of selecting ONLY `E1:E11` (instead of the whole table `A1:H11`) and clicking Sort Largest to Smallest on `amount`.

- [ ] **A.** Column E (`amount`) reorders independently while Columns A–D and F–H stay in their original row order, corrupting which order and status belong to each amount
- [ ] **B.** `SUMIF(F2:F11, "completed", E2:E11)` will now add mismatched amounts to the wrong order statuses
- [ ] **C.** Spreadsheet software typically warns "Expand the selection" vs "Continue with the current selection" to help prevent this table-scrambling bug
- [ ] **D.** Only `VLOOKUP` in Columns G and H fails while `SUMIF` stays completely accurate

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Sorting a single column detaches `amount` from `order_id`, `product`, `region`, and `status` on the same row.
- **Option B (Correct):** Because `E` shifted without `F`, `SUMIF` pairs wrong amounts with `"completed"` statuses.
- **Option C (Correct):** Excel prompts to expand the selection specifically to keep all columns of each record aligned.
- **Option D (Incorrect):** `VLOOKUP` on `cust_id` (`B2:B11`) wouldn't even notice `amount` scrambled, whereas `SUMIF` on `F` and `E` becomes completely wrong!

</details>

---

### 68. Question

```rust
Orders Row 11:
O1010 | C05 | Chair | North | 12000 | pending | Bangalore | SMB
```

If `Orders!F11` is updated from `"pending"` to `"completed"`, what is the new value of `Dashboard!B3` (`Total Completed Revenue`), `Dashboard!B11` (`SMB Revenue completed`), and `Pivot_Region!B4` (`North Sum of Amount`)?

- [ ] **A.** `B3` becomes `321,000`; `B11` becomes `126,000`; `Pivot_Region!B4` becomes `142,000`
- [ ] **B.** `B3` stays `309,000`; `B11` becomes `126,000`; `Pivot_Region!B4` stays `130,000`
- [ ] **C.** `B3` becomes `321,000`; `B11` stays `114,000`; `Pivot_Region!B4` becomes `142,000`
- [ ] **D.** `B3` becomes `333,800`; `B11` becomes `195,000`; `Pivot_Region!B4` becomes `142,800`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `O1010` is `12,000`, `North`, and `SMB`. Flipping it to `"completed"` adds `12,000` to Total Completed Revenue (`309,000 + 12,000 = 321,000`), SMB Completed Revenue (`114,000 + 12,000 = 126,000`), and North Completed Revenue (`130,000 + 12,000 = 142,000`).
- **Option B (Incorrect):** All three metrics filter on `status = "completed"`, so all three increase by `12,000`.
- **Option C (Incorrect):** `O1010` belongs to `C05` (`SMB`), so `B11` increases by `12,000`.
- **Option D (Incorrect):** Cancelled orders `O1003` (`800`) and `O1006` (`12,000`) remain excluded.

</details>

---

### 69. Question

```rust
Orders!F2:F11 contains only "completed", "cancelled", and "pending".
Formula: =AVERAGEIF(Orders!$F$2:$F$11, "refunded", Orders!$E$2:$E$11)
```

What does the formula above return when zero rows match the `"refunded"` criterion?

- [ ] **A.** `0`
- [ ] **B.** `#N/A`
- [ ] **C.** `#DIV/0!`
- [ ] **D.** `""` (empty string)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `SUMIF` and `COUNTIF` return `0` when zero rows match, but `AVERAGEIF` divides `0` by `0`.
- **Option B (Incorrect):** `#N/A` is produced by lookup failures like `VLOOKUP`/`MATCH`, not `AVERAGEIF`.
- **Option C (Correct):** Because `0` rows match `"refunded"`, computing the average attempts `0 / 0`, producing `#DIV/0!`.
- **Option D (Incorrect):** `AVERAGEIF` never returns an empty string on zero matches unless wrapped in `IFERROR(..., "")`.

</details>

---

### 70. Question

```rust
Cell D1 holds the threshold 50000.
Formula A: =COUNTIFS(Orders!E2:E11, ">D1", Orders!F2:F11, "completed")
Formula B: =COUNTIFS(Orders!E2:E11, ">" & D1, Orders!F2:F11, "completed")
```

Why does Formula B return `4` while Formula A returns `0`?

- [ ] **A.** Inside quotes `">D1"`, Excel treats `"D1"` as literal text rather than cell `D1`; concatenating `">" & D1` resolves `D1` to `50000` and builds the string `">50000"`
- [ ] **B.** Formula A uses `COUNTIFS` with a relative reference while Formula B uses an absolute reference
- [ ] **C.** `"&"` converts `COUNTIFS` from `AND` logic to `OR` logic
- [ ] **D.** Cell `D1` cannot be referenced inside `COUNTIFS` unless named `TaxRate`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Putting `D1` inside `"..."` passes the literal characters `D` and `1` instead of the numeric cell value `50000`. Using `">" & D1` joins `">"` with the value in `D1` (`50000`).
- **Option B (Incorrect):** Neither uses `$` absolute locks; both reference `D1`.
- **Option C (Incorrect):** `&` is the string concatenation operator in spreadsheets, unrelated to `AND`/`OR`.
- **Option D (Incorrect):** Any normal cell address works with `">" & D1` without requiring a Named Range.

</details>

---

### 71. Question

```rust
Session16_Dashboard_Answer_Key.xlsx -> Orders Row 5 (O1004):
A5: "O1004" | B5: "C03" | C5: "Laptop" | D5: "East" | E5: 65000 | F5: "completed"
G5: =VLOOKUP(B5, Customers!$A$2:$D$6, 3, FALSE())
H5: =VLOOKUP(B5, Customers!$A$2:$D$6, 4, FALSE())

Customers!$A$2:$D$6 Row 4:
A4: "C03" | B4: "Charlie" | C4: "Mumbai" | D4: "Enterprise"
```

What exact values do `Orders!G5` and `Orders!H5` evaluate to in `Session16_Dashboard_Answer_Key.xlsx`?

- [ ] **A.** `G5 = "Charlie"`, `H5 = "Mumbai"`
- [ ] **B.** `G5 = "Mumbai"`, `H5 = "Enterprise"`
- [ ] **C.** `G5 = "East"`, `H5 = "SMB"`
- [ ] **D.** `G5 = "Pune"`, `H5 = "SMB"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `Charlie` is column 2 (`B4`), whereas `G5` asks for column 3 (`city`) and `H5` asks for column 4 (`segment`).
- **Option B (Correct):** `B5` (`"C03"`) matches `Customers!A4`; column 3 of `$A$2:$D$6` returns `"Mumbai"` (`G5`) and column 4 returns `"Enterprise"` (`H5`).
- **Option C (Incorrect):** `"East"` is the order's `region` (`D5`), not `city`, and `C03` is `Enterprise`, not `SMB`.
- **Option D (Incorrect):** `"Pune"` / `"SMB"` belongs to `C02` (`Bob`), not `C03`.

</details>

---

### 72. Question

```rust
Session16_Dashboard_Answer_Key.xlsx sheets:
Dashboard | Orders | Customers | Pivot_Region
```

Select every accurate statement about the structure of `Session16_Dashboard_Answer_Key.xlsx`.

- [ ] **A.** `Customers` holds 5 customer records (`C01`–`C05`) in rows `2:6` across columns `A:D` (`cust_id`, `name`, `city`, `segment`)
- [ ] **B.** `Orders` holds 10 order records (`O1001`–`O1010`) in rows `2:11`, using `VLOOKUP` in columns `G` (`city`) and `H` (`segment`)
- [ ] **C.** `Pivot_Region` summarizes `completed` orders by `region` (`North`, `South`, `East`, `West`) in rows `4:7` with a `Grand Total` in row `8`
- [ ] **D.** `Dashboard` pulls `Region Totals` (`A15:B18`) directly from `Pivot_Region!A4:B7` using cross-sheet cell references

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** `Customers` spans `A1:D6` with 1 header row and 5 customer rows (`C01`–`C05`).
- **Option B (Correct):** `Orders` spans `A1:H11` with 10 orders and `VLOOKUP` formulas populating `G2:H11`.
- **Option C (Correct):** `Pivot_Region` lists the 4 regions in rows `4:7` and `Grand Total` (`309000`, `7`) in row `8`.
- **Option D (Correct):** `Dashboard!A15:B18` uses `=Pivot_Region!A4` through `=Pivot_Region!B7`.

</details>

---

### 73. Question

```rust
Dashboard!B10:
=SUMIFS(Orders!$E$2:$E$11, Orders!$H$2:$H$11, A10, Orders!$F$2:$F$11, "completed")
where A10 = "Enterprise".
```

Which exact rows in `Orders` (`O1001`–`O1010`) satisfy BOTH conditions in `Dashboard!B10`, and what total does `B10` display?

- [ ] **A.** `O1001`, `O1003`, `O1004`, `O1006`, `O1009` → `207,800`
- [ ] **B.** `O1001`, `O1004`, `O1009` → `195,000`
- [ ] **C.** `O1001`, `O1004`, `O1005`, `O1009` → `260,000`
- [ ] **D.** `O1002`, `O1005`, `O1007`, `O1008` → `114,000`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `O1003` (`800`) and `O1006` (`12,000`) are `Enterprise` orders, but their status is `"cancelled"`, not `"completed"`.
- **Option B (Correct):** Only `O1001` (`65,000`), `O1004` (`65,000`), and `O1009` (`65,000`) are both `"Enterprise"` and `"completed"`, summing to `195,000`.
- **Option C (Incorrect):** `O1005` (`65,000`) belongs to `C02` (`SMB`), not `Enterprise`.
- **Option D (Incorrect):** `114,000` is the completed revenue for `SMB` (`Dashboard!B11`).

</details>

---

### 74. Question

```rust
Pivot_Region!A4:B7:
A4: "North" | B4: 130000
A5: "South" | B5: 99000
A6: "East"  | B6: 65000
A7: "West"  | B7: 15000

Dashboard!B6:
=INDEX(Pivot_Region!A4:A7, MATCH(MAX(Pivot_Region!B4:B7), Pivot_Region!B4:B7, 0))
```

Trace `Dashboard!B6` from inside out: what do `MAX(...)`, `MATCH(...)`, and `INDEX(...)` return in order?

- [ ] **A.** `MAX = 130000` → `MATCH = 4` → `INDEX = "West"`
- [ ] **B.** `MAX = 130000` → `MATCH = 1` → `INDEX = "North"`
- [ ] **C.** `MAX = 99000` → `MATCH = 2` → `INDEX = "South"`
- [ ] **D.** `MAX = 130000` → `MATCH = 4` → `INDEX = "North"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `130000` is the 1st element of `B4:B7`, not the 4th.
- **Option B (Correct):** `MAX(B4:B7)` returns `130000`; `MATCH(130000, B4:B7, 0)` finds `130000` at relative position `1` inside `B4:B7`; `INDEX(A4:A7, 1)` returns `"North"`.
- **Option C (Incorrect):** `130000 > 99000`, so `MAX` is `130000`, not `99000`.
- **Option D (Incorrect):** `MATCH` returns relative index `1` within `B4:B7`, not worksheet row number `4`.

</details>

---

### 75. Question

```rust
Customers: C01=Mumbai/Enterprise, C02=Pune/SMB, C03=Mumbai/Enterprise, C04=Delhi/SMB, C05=Bangalore/SMB
Orders!B2:B11: [C01, C02, C01, C03, C02, C03, C04, C02, C01, C05]
```

Select every true statement about the `VLOOKUP` outputs in `Orders!G2:H11`.

- [ ] **A.** Exactly `5` order rows resolve to `"Mumbai"` in Column G (`O1001`, `O1003`, `O1004`, `O1006`, `O1009`)
- [ ] **B.** Every `"Mumbai"` order row in `Orders` also resolves to `"Enterprise"` in Column H
- [ ] **C.** `Orders!G11` (`O1010`, `cust_id = C05`) resolves to `"Bangalore"` and `Orders!H11` resolves to `"SMB"`
- [ ] **D.** `Orders!G8` (`O1007`, `cust_id = C04`) resolves to `"Pune"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `C01` appears 3 times (`G2, G4, G10`) and `C03` appears 2 times (`G5, G7`), both mapping to `"Mumbai"` (total `5` rows).
- **Option B (Correct):** Both Mumbai customers (`C01` and `C03`) belong to `"Enterprise"`.
- **Option C (Correct):** `C05` (`Eve`) is in `"Bangalore"` and `"SMB"`.
- **Option D (Incorrect):** `C04` (`Diana`) maps to `"Delhi"`, not `"Pune"` (`C02`).

</details>

---
### 76. Question

```rust
Dashboard!B4:
=COUNTIFS(Orders!$F$2:$F$11, "completed", Orders!$E$2:$E$11, ">50000")

Orders (status, amount):
O1001: completed, 65000 | O1002: completed, 12000 | O1003: cancelled, 800
O1004: completed, 65000 | O1005: completed, 65000 | O1006: cancelled, 12000
O1007: completed, 15000 | O1008: completed, 22000 | O1009: completed, 65000
O1010: pending,   12000
```

Which exact order IDs pass both criteria in `Dashboard!B4`, and what integer does `B4` return?

- [ ] **A.** `O1001`, `O1004`, `O1009` → `3`
- [ ] **B.** `O1001`, `O1004`, `O1005`, `O1009` → `4`
- [ ] **C.** `O1001`, `O1004`, `O1005`, `O1008`, `O1009` → `5`
- [ ] **D.** `O1001` through `O1009` → `7`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** It omits `O1005` (`South`, `Laptop`, `65,000`, `completed`), which also passes both filters.
- **Option B (Correct):** Four orders are simultaneously `"completed"` and strictly `> 50,000`: `O1001`, `O1004`, `O1005`, and `O1009` (all `65,000`), so `B4` evaluates to `4`.
- **Option C (Incorrect):** `O1008` has amount `22,000`, which is not `> 50,000`.
- **Option D (Incorrect):** `7` is the count of all completed orders regardless of amount.

</details>

---

### 77. Question

```rust
Pivot_Region Row 5 (A5 = "South"):
B5: =SUMIFS(Orders!$E$2:$E$11, Orders!$D$2:$D$11, A5, Orders!$F$2:$F$11, "completed")
C5: =COUNTIFS(Orders!$D$2:$D$11, A5, Orders!$F$2:$F$11, "completed")
```

Evaluating `Pivot_Region!B5` and `Pivot_Region!C5` against `Orders`, what exact pair of values is displayed for `South`?

- [ ] **A.** `B5 = 77000`, `C5 = 2`
- [ ] **B.** `B5 = 99000`, `C5 = 3`
- [ ] **C.** `B5 = 130000`, `C5 = 2`
- [ ] **D.** `B5 = 87000`, `C5 = 2`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `77,000` is the all-status sum of `East` (`65,000 + 12,000`).
- **Option B (Correct):** `South` has three orders—`O1002` (`12,000`), `O1005` (`65,000`), and `O1008` (`22,000`)—all `"completed"`. Thus `C5 = 3` and `B5 = 12,000 + 65,000 + 22,000 = 99,000`.
- **Option C (Incorrect):** `130,000` and `2` belong to `North` (`Pivot_Region!B4:C4`).
- **Option D (Incorrect):** None of the South orders are cancelled or excluded.

</details>

---

### 78. Question

```rust
Base working formula in Orders!G2:
=VLOOKUP(B2, Customers!$A$2:$D$6, 3, FALSE)
```

Select every erroneous modification to `Orders!G2` paired with its accurate symptom.

- [ ] **A.** Changing `3` to `5` → returns `#REF!` because `Customers!$A$2:$D$6` only contains `4` columns
- [ ] **B.** Changing `B2` to `"C99"` → returns `#N/A` because `"C99"` is absent from `Customers!$A$2:$A$6`
- [ ] **C.** Changing `3` to `2` → returns customer `name` (`"Alice"`) instead of `city` (`"Mumbai"`)
- [ ] **D.** Changing `FALSE` to `TRUE` when `B2 = "C02"` → always returns `#VALUE!`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Requesting column 5 from a 4-column range raises `#REF!`.
- **Option B (Correct):** Exact-match `VLOOKUP` returns `#N/A` on missing lookup keys.
- **Option C (Correct):** Column 2 of `Customers!$A$2:$D$6` is `name`, not `city`.
- **Option D (Incorrect):** `"C01"`–`"C05"` are sorted ascending and `"C02"` exists, so `TRUE` actually returns `"Pune"` without throwing `#VALUE!`.

</details>

---

### 79. Question

```rust
Dashboard!B5:
=AVERAGEIF(Orders!$F$2:$F$11, "completed", Orders!$E$2:$E$11)
```

What exact numerator, denominator, and rounded value (to 2 decimal places) does `Dashboard!B5` compute?

- [ ] **A.** `333,800 / 10 = 33,380.00`
- [ ] **B.** `309,000 / 7 = 44,142.86`
- [ ] **C.** `309,000 / 10 = 30,900.00`
- [ ] **D.** `260,000 / 4 = 65,000.00`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `333,800 / 10` is the average across *all* 10 orders regardless of status (`=AVERAGE(Orders!E2:E11)`).
- **Option B (Correct):** Seven completed orders sum to `309,000`; `309,000 / 7 = 44,142.85714...`, which rounds to `44,142.86`.
- **Option C (Incorrect):** Dividing completed revenue by `10` mixes a filtered numerator with an unfiltered denominator.
- **Option D (Incorrect):** `260,000 / 4` is the average of only the high-value (`>50,000`) completed orders.

</details>

---

### 80. Question

```rust
Orders!C2:F11 (C=product, D=region, E=amount, F=status):
Row 2:  Laptop   | North | 65000 | completed
Row 3:  Chair    | South | 12000 | completed
Row 4:  Notebook | North |   800 | cancelled
Row 5:  Laptop   | East  | 65000 | completed

Formula: =VLOOKUP("Laptop", Orders!$C$2:$F$11, 3, FALSE)
```

What exact value does `=VLOOKUP("Laptop", Orders!$C$2:$F$11, 3, FALSE)` return?

- [ ] **A.** `"North"`
- [ ] **B.** `65000`
- [ ] **C.** `260000`
- [ ] **D.** `#N/A`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `"North"` is column 2 (`D`) of `$C$2:$F$11`, whereas `col_index_num` is `3`.
- **Option B (Correct):** `$C$2:$F$11` starts at Column C (`product` = col 1, `region` = col 2, `amount` = col 3, `status` = col 4). The first `"Laptop"` match is Row 2, so column 3 returns `65000`.
- **Option C (Incorrect):** `VLOOKUP` returns the first match's value (`65000`), not the sum across all Laptop rows (`SUMIF` gives `260000`).
- **Option D (Incorrect):** `"Laptop"` exists in Column C (the first column of `$C$2:$F$11`), so no `#N/A` occurs.

</details>

---

### 81. Question

```rust
Orders (product, amount, status):
O1001: Laptop, 65000, completed | O1002: Chair, 12000, completed
O1003: Notebook, 800, cancelled | O1004: Laptop, 65000, completed
O1005: Laptop, 65000, completed | O1006: Chair, 12000, cancelled
O1007: Monitor, 15000, completed| O1008: Desk, 22000, completed
O1009: Laptop, 65000, completed | O1010: Chair, 12000, pending
```

Select every true formula result when aggregating by `product` in `Orders`.

- [ ] **A.** `=SUMIF(Orders!$C$2:$C$11, "Laptop", Orders!$E$2:$E$11)` returns `260000`
- [ ] **B.** `=COUNTIFS(Orders!$C$2:$C$11, "Chair", Orders!$F$2:$F$11, "completed")` returns `1`
- [ ] **C.** `=SUMIFS(Orders!$E$2:$E$11, Orders!$C$2:$C$11, "Chair", Orders!$F$2:$F$11, "completed")` returns `12000`
- [ ] **D.** `=SUMIF(Orders!$C$2:$C$11, "Chair", Orders!$E$2:$E$11)` returns `12000`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** All 4 `Laptop` orders (`O1001`, `O1004`, `O1005`, `O1009`) are `65,000`, totaling `260,000`.
- **Option B (Correct):** Out of 3 `Chair` orders (`O1002`, `O1006`, `O1010`), only `O1002` is `"completed"`, so `COUNTIFS` returns `1`.
- **Option C (Correct):** The single completed `Chair` order (`O1002`) has amount `12,000`.
- **Option D (Incorrect):** `SUMIF` without a status condition sums all 3 `Chair` orders (`12,000 × 3 = 36,000`), not `12,000`.

</details>

---

### 82. Question

```rust
Orders!C2:C11:
["Laptop", "Chair", "Notebook", "Laptop", "Laptop", "Chair", "Monitor", "Desk", "Laptop", "Chair"]
```

What exact value does `=COUNTIF(Orders!$C$2:$C$11, "Chair")` return? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `3`

#### Explanations:
Scanning `Orders!C2:C11` (`O1001`–`O1010`), `"Chair"` appears in:
1. `C3` (`O1002`, South, completed)
2. `C7` (`O1006`, East, cancelled)
3. `C11` (`O1010`, North, pending)
Because `COUNTIF` checks only the `product` column without filtering `status`, the count is `3`.

</details>

---

### 83. Question

```rust
Formula:
=SUMIFS(Orders!$E$2:$E$11, Orders!$G$2:$G$11, "Mumbai", Orders!$F$2:$F$11, "completed")
```

Based on `Orders!A1:H11`, what does the formula above return?

- [ ] **A.** `207,800`
- [ ] **B.** `195,000`
- [ ] **C.** `130,000`
- [ ] **D.** `65,000`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `207,800` includes the two cancelled Mumbai orders (`O1003` for `800` and `O1006` for `12,000`).
- **Option B (Correct):** The completed Mumbai orders are `O1001` (`C01`, `65,000`), `O1004` (`C03`, `65,000`), and `O1009` (`C01`, `65,000`), totaling `195,000`.
- **Option C (Incorrect):** `130,000` only sums `C01`'s completed Mumbai orders (`O1001` + `O1009`), missing `C03`'s `O1004`.
- **Option D (Incorrect):** `65,000` is a single Laptop order.

</details>

---

### 84. Question

```rust
Customers!A2:D6:
A2: "C01" | B2: "Alice" | C2: "Mumbai" | D2: "Enterprise"

Analyst accidentally edits Orders!G2 to:
=VLOOKUP(B2, Customers!$A$2:$D$6, 2, FALSE())
where B2 = "C01".
```

What does `Orders!G2` display after this edit?

- [ ] **A.** `"Mumbai"`
- [ ] **B.** `"Alice"`
- [ ] **C.** `"C01"`
- [ ] **D.** `"Enterprise"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `"Mumbai"` is column `3` (`C2`), not column `2`.
- **Option B (Correct):** Column `2` of `Customers!$A$2:$D$6` is `name` (`B2`), so `VLOOKUP` returns `"Alice"`.
- **Option C (Incorrect):** `"C01"` is column `1` (`A2`).
- **Option D (Incorrect):** `"Enterprise"` is column `4` (`D2`).

</details>

---

### 85. Question

```rust
Dashboard!A15:B18:
A15: =Pivot_Region!A4 | B15: =Pivot_Region!B4
A16: =Pivot_Region!A5 | B16: =Pivot_Region!B5
A17: =Pivot_Region!A6 | B17: =Pivot_Region!B6
A18: =Pivot_Region!A7 | B18: =Pivot_Region!B7
```

Select every exact cell pair present in `Dashboard!A15:B18` of `Session16_Dashboard_Answer_Key.xlsx`.

- [ ] **A.** `A15 = "North"`, `B15 = 130000`
- [ ] **B.** `A16 = "South"`, `B16 = 99000`
- [ ] **C.** `A17 = "East"`, `B17 = 65000`
- [ ] **D.** `A18 = "West"`, `B18 = 65000`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `Pivot_Region!A4:B4` holds `"North"` and `130000` (`O1001 + O1009`).
- **Option B (Correct):** `Pivot_Region!A5:B5` holds `"South"` and `99000` (`O1002 + O1005 + O1008`).
- **Option C (Correct):** `Pivot_Region!A6:B6` holds `"East"` and `65000` (`O1004`).
- **Option D (Incorrect):** `Pivot_Region!A7:B7` holds `"West"` and `15000` (`O1007`), not `65000`.

</details>

---

### 86. Question

```rust
Dashboard!B10 (correct): =SUMIFS(Orders!$E$2:$E$11, Orders!$H$2:$H$11, A10, Orders!$F$2:$F$11, "completed")
Faulty replacement:     =SUMIF(Orders!$H$2:$H$11, A10, Orders!$E$2:$E$11)
where A10 = "Enterprise".
```

If someone replaces `Dashboard!B10` with the faulty `SUMIF` above (dropping the `"completed"` status filter), by how much does the reported Enterprise revenue increase erroneously?

- [ ] **A.** `0` (no change)
- [ ] **B.** `12,800` (from `195,000` to `207,800`)
- [ ] **C.** `12,000` (from `195,000` to `207,000`)
- [ ] **D.** `24,800` (from `195,000` to `219,800`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Two Enterprise orders are cancelled (`O1003` and `O1006`).
- **Option B (Correct):** Dropping the `"completed"` filter sweeps in cancelled Enterprise orders `O1003` (`800`) and `O1006` (`12,000`), inflating the sum by `12,800` (`195,000 -> 207,800`).
- **Option C (Incorrect):** It misses `O1003` (`800`), which is also an Enterprise cancelled order (`C01`).
- **Option D (Incorrect):** `O1010` (`12,000`, pending) belongs to `SMB`, not `Enterprise`.

</details>

---

### 87. Question

```rust
Orders!A2:A11: ["O1001", "O1002", "O1003", "O1004", "O1005", "O1006", "O1007", "O1008", "O1009", "O1010"]
Orders!E2:E11: [65000, 12000, 800, 65000, 65000, 12000, 15000, 22000, 65000, 12000]

Formula: =INDEX(Orders!A2:A11, MATCH(MIN(Orders!E2:E11), Orders!E2:E11, 0))
```

What value does the formula above return?

- [ ] **A.** `800`
- [ ] **B.** `"O1003"`
- [ ] **C.** `3`
- [ ] **D.** `"O1002"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `800` is returned by `MIN(Orders!E2:E11)`, which is only the inner sub-expression.
- **Option B (Correct):** `MIN(E2:E11)` is `800`; `MATCH(800, E2:E11, 0)` returns position `3`; `INDEX(A2:A11, 3)` returns `"O1003"`.
- **Option C (Incorrect):** `3` is the `MATCH` position, not the final `INDEX` output.
- **Option D (Incorrect):** `"O1002"` has amount `12,000`, which is larger than `800`.

</details>

---

### 88. Question

```rust
Pivot_Region!A3:C8 (Filter: status = completed):
North: Sum = 130000 | Count = 2
South: Sum =  99000 | Count = 3
East:  Sum =  65000 | Count = 1
West:  Sum =  15000 | Count = 1
Grand Total: Sum = 309000 | Count = 7
```

Select every accurate statement about the completed orders per region in `Pivot_Region`.

- [ ] **A.** `South` has the highest number of completed orders (`3`), even though `North` has the highest completed revenue (`130,000`)
- [ ] **B.** Both `East` and `West` have `Count of Orders = 1`
- [ ] **C.** `East` has a higher average completed order value (`65,000`) than `South` (`33,000`)
- [ ] **D.** `North` has `4` completed orders in `Pivot_Region!C4`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `South` has 3 completed orders (`99,000`), while `North` has 2 completed orders (`130,000`).
- **Option B (Correct):** `East` (`O1004`) and `West` (`O1007`) each have 1 completed order.
- **Option C (Correct):** `East` averages `65,000 / 1 = 65,000`, whereas `South` averages `99,000 / 3 = 33,000`.
- **Option D (Incorrect):** `North` has 4 *total* orders (`O1001`, `O1003`, `O1009`, `O1010`), but only `2` *completed* orders (`O1001`, `O1009`), so `C4 = 2`.

</details>

---

### 89. Question

```rust
Sheet values:
Row 2: B2 = 100 | D2 = 0.18
Row 3: B3 = 200 | D3 = 0.10
Row 4: B4 = 300 | D4 = 0.05

Formula entered in C2 and copied down to C3 and C4:
Version 1: =B2 * $D$2
Version 2: =B2 * D2
```

When copied down to row 4 (`C4`), what do Version 1 and Version 2 evaluate to?

- [ ] **A.** Version 1 returns `54`; Version 2 returns `15`
- [ ] **B.** Version 1 returns `15`; Version 2 returns `54`
- [ ] **C.** Both Version 1 and Version 2 return `54`
- [ ] **D.** Version 1 returns `18`; Version 2 returns `15`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In row 4, Version 1 becomes `=B4 * $D$2 = 300 * 0.18 = 54` (`$D$2` stays locked), whereas Version 2 becomes `=B4 * D4 = 300 * 0.05 = 15` (relative `D2` shifted to `D4`).
- **Option B (Incorrect):** This swaps the two formulas.
- **Option C (Incorrect):** Only `$D$2` stays pinned to `0.18`.
- **Option D (Incorrect):** `18` is row 2 (`100 * 0.18`), not row 4.

</details>

---

### 90. Question

```rust
Orders (product, amount, status):
O1002: Chair, 12000, completed
O1006: Chair, 12000, cancelled
O1010: Chair, 12000, pending
```

What value does `=SUMIFS(Orders!$E$2:$E$11, Orders!$C$2:$C$11, "Chair", Orders!$F$2:$F$11, "completed")` return? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `12000`

#### Explanations:
Out of the three `"Chair"` rows in `Orders`:
- `O1002` (`12,000`) has status `"completed"` → included.
- `O1006` (`12,000`) has status `"cancelled"` → excluded.
- `O1010` (`12,000`) has status `"pending"` → excluded.
Thus `SUMIFS` returns `12000`.

</details>

---

### 91. Question

```rust
Formula copied down from J2 to J11:
=IF(AND(F2="completed", E2>50000), "High", "Normal")

Row 2 (O1001): E2 = 65000, F2 = "completed"
Row 9 (O1008): E9 = 22000, F9 = "completed"
Row 4 (O1003): E4 = 800,   F4 = "cancelled"
```

What does the formula return in `J2`, `J9`, and `J4` respectively?

- [ ] **A.** `"High"`, `"High"`, `"Normal"`
- [ ] **B.** `"High"`, `"Normal"`, `"Normal"`
- [ ] **C.** `"Normal"`, `"Normal"`, `"Normal"`
- [ ] **D.** `"High"`, `"Normal"`, `"High"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** For `J9` (`O1008`), `E9 = 22000` fails `E9 > 50000`, so `AND` is `FALSE` and `IF` returns `"Normal"`.
- **Option B (Correct):** `J2` satisfies both (`"completed"` and `65000 > 50000`) → `"High"`; `J9` fails `>50000` → `"Normal"`; `J4` fails both → `"Normal"`.
- **Option C (Incorrect):** `J2` passes both conditions, so it returns `"High"`.
- **Option D (Incorrect):** `J4` is `"cancelled"` and `800`, so it returns `"Normal"`.

</details>

---

### 92. Question

```rust
Bands!$A$2:$B$5 (sorted ascending by Min Amount):
Row 2:     0 | 0%
Row 3: 20000 | 5%
Row 4: 50000 | 10%
Row 5: 100000| 15%

Formula: =VLOOKUP(amount, Bands!$A$2:$B$5, 2, TRUE)
```

Select every accurate approximate-match (`TRUE`) output on the sorted discount-band table above.

- [ ] **A.** `amount = 15000` → returns `0%`
- [ ] **B.** `amount = 20000` → returns `5%`
- [ ] **C.** `amount = 65000` → returns `10%`
- [ ] **D.** `amount = 45000` → returns `10%`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Largest threshold `≤ 15000` is `0`, returning `0%`.
- **Option B (Correct):** Exact boundary `20000` matches row 3, returning `5%`.
- **Option C (Correct):** Largest threshold `≤ 65000` is `50000`, returning `10%`.
- **Option D (Incorrect):** Largest threshold `≤ 45000` is `20000` (`5%`), not `50000` (`10%`).

</details>

---

### 93. Question

```rust
Broken formula:
=SUMIFS(Orders!$E$2:$E$11, Orders!$F$2:$F$11, "completed", Orders!$H$2:$H$10, "Enterprise")
```

What error does the formula above produce, and why?

- [ ] **A.** `#N/A`, because `"Enterprise"` is not found
- [ ] **B.** `#VALUE!`, because `Orders!$H$2:$H$10` covers 9 rows while `$E$2:$E$11` and `$F$2:$F$11` cover 10 rows
- [ ] **C.** `#REF!`, because column `H` is populated by `VLOOKUP`
- [ ] **D.** `#NAME?`, because `SUMIFS` requires at least three criteria pairs

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Missing criteria matches return `0` in `SUMIFS`, never `#N/A`.
- **Option B (Correct):** Every range in `SUMIFS` must have identical dimensions; a 9-row range paired with 10-row ranges triggers `#VALUE!`.
- **Option C (Incorrect):** `SUMIFS` reads calculated values from `H2:H11` normally; `VLOOKUP` in column `H` does not cause `#REF!`.
- **Option D (Incorrect):** `SUMIFS` works with 1, 2, or more criteria pairs.

</details>

---

### 94. Question

```rust
Dashboard!A10:C11:
Row 10: A10 = "Enterprise" | C10 = =COUNTIF(Orders!$H$2:$H$11, A10)
Row 11: A11 = "SMB"        | C11 = =COUNTIF(Orders!$H$2:$H$11, A11)
```

What values appear in `Dashboard!C10` and `Dashboard!C11`, and why does their sum (`10`) differ from `Pivot_Region!C8` (`7`)?

- [ ] **A.** `C10 = 3`, `C11 = 4`; their sum is `7`
- [ ] **B.** `C10 = 5`, `C11 = 5`; `C10` and `C11` count orders of *all* statuses (`completed`, `cancelled`, `pending`), whereas `Pivot_Region!C8` counts only the `7` `completed` orders
- [ ] **C.** `C10 = 6`, `C11 = 4`; `O1005` was double-counted
- [ ] **D.** `C10 = 5`, `C11 = 4`; `O1010` (`pending`) is ignored by `COUNTIF`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `3` and `4` would be the counts if `"completed"` were added via `COUNTIFS`.
- **Option B (Correct):** `Enterprise` appears 5 times in `Orders!H2:H11` (`O1001, O1003, O1004, O1006, O1009`) and `SMB` appears 5 times (`O1002, O1005, O1007, O1008, O1010`), totaling `10`, while `Pivot_Region!C8` counts only the `7` completed orders.
- **Option C (Incorrect):** Every order has exactly one segment.
- **Option D (Incorrect):** `COUNTIF` on column `H` does not inspect column `F` (`status`), so `O1010` is counted in `C11`.

</details>

---

### 95. Question

```rust
Orders!D2:D11 (region) & Orders!F2:F11 (status):
North: O1001(completed), O1003(cancelled), O1009(completed), O1010(pending)
South: O1002(completed), O1005(completed), O1008(completed)
East:  O1004(completed), O1006(cancelled)
West:  O1007(completed)
```

Select every accurate comparison between unfiltered regional order counts (`=COUNTIF(Orders!$D$2:$D$11, region)`) and completed regional order counts (`=COUNTIFS(Orders!$D$2:$D$11, region, Orders!$F$2:$F$11, "completed")`).

- [ ] **A.** For `North`, total orders = `4` while completed orders = `2`
- [ ] **B.** For `South`, total orders = `3` and completed orders = `3` (zero non-completed orders)
- [ ] **C.** For `East`, total orders = `2` while completed orders = `1`
- [ ] **D.** For `West`, total orders = `2` while completed orders = `1`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `North` has 4 total orders (`O1001, O1003, O1009, O1010`), of which 2 are completed.
- **Option B (Correct):** All 3 `South` orders (`O1002, O1005, O1008`) are completed.
- **Option C (Correct):** `East` has 2 orders (`O1004` completed, `O1006` cancelled), so completed = 1.
- **Option D (Incorrect):** `West` has only `1` order total (`O1007`), not `2`.

</details>

---

### 96. Question

```rust
Customers!A2:D6:
C01 | Alice   | Mumbai    | Enterprise
C02 | Bob     | Pune      | SMB
C03 | Charlie | Mumbai    | Enterprise
C04 | Diana   | Delhi     | SMB
C05 | Eve     | Bangalore | SMB

Formula: =XLOOKUP("C02", Customers!$A$2:$A$6, Customers!$B$2:$B$6, "Unknown")
```

What does the `XLOOKUP` formula above return?

- [ ] **A.** `"Pune"`
- [ ] **B.** `"Bob"`
- [ ] **C.** `"SMB"`
- [ ] **D.** `"Unknown"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `"Pune"` is in Column C (`$C$2:$C$6`), whereas `return_array` is `$B$2:$B$6`.
- **Option B (Correct):** `"C02"` matches row 3 in `$A$2:$A$6`, and `$B$2:$B$6` returns column B (`name`) from row 3: `"Bob"`.
- **Option C (Incorrect):** `"SMB"` is in Column D (`$D$2:$D$6`).
- **Option D (Incorrect):** `"C02"` exists in `Customers`, so the `"Unknown"` fallback is not triggered.

</details>

---

### 97. Question

```rust
Orders rows for cust_id = "C01":
O1001 | C01 | Laptop   | North | 65000 | completed
O1003 | C01 | Notebook | North |   800 | cancelled
O1009 | C01 | Laptop   | North | 65000 | completed
```

What do `=COUNTIF(Orders!$B$2:$B$11, "C01")` and `=SUMIF(Orders!$B$2:$B$11, "C01", Orders!$E$2:$E$11)` return respectively?

- [ ] **A.** `2` and `130,000`
- [ ] **B.** `3` and `130,800`
- [ ] **C.** `3` and `130,000`
- [ ] **D.** `2` and `130,800`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `2` and `130,000` would only occur if `"completed"` were also filtered via `COUNTIFS`/`SUMIFS`.
- **Option B (Correct):** `C01` appears in 3 rows (`O1001`, `O1003`, `O1009`), and without a status criterion `SUMIF` sums all three: `65,000 + 800 + 65,000 = 130,800`.
- **Option C (Incorrect):** `800` (`O1003`) is not excluded by a single-condition `SUMIF` on `cust_id`.
- **Option D (Incorrect):** `C01` has 3 rows, not 2.

</details>

---

### 98. Question

```rust
Customers!A2:D6:
A: cust_id | B: name | C: city | D: segment

Formula 1: =INDEX(Customers!$A$2:$A$6, MATCH("Pune", Customers!$C$2:$C$6, 0))
Formula 2: =VLOOKUP("Pune", Customers!$A$2:$D$6, 1, FALSE)
```

Why does Formula 1 return `"C02"` while Formula 2 returns `#N/A`?

- [ ] **A.** Formula 1 searches Column C (`city`) and looks left to return Column A (`cust_id`), whereas Formula 2 (`VLOOKUP`) searches only Column A (`cust_id`), where `"Pune"` does not exist
- [ ] **B.** `VLOOKUP` cannot accept `1` as `col_index_num`
- [ ] **C.** `MATCH(..., 0)` performs approximate matching while `FALSE` performs exact matching
- [ ] **D.** `INDEX` automatically searches all 4 columns `A:D` simultaneously

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `INDEX/MATCH` decouples the match column (`$C$2:$C$6`, `city`) from the return column (`$A$2:$A$6`, `cust_id`), allowing leftward retrieval. `VLOOKUP` on `$A$2:$D$6` searches only Column A (`C01..C05`), failing to find `"Pune"`.
- **Option B (Incorrect):** `col_index_num = 1` is valid in `VLOOKUP`; the failure is because `"Pune"` isn't in Column A.
- **Option C (Incorrect):** `0` in `MATCH` means exact match, just like `FALSE` in `VLOOKUP`.
- **Option D (Incorrect):** `INDEX` only returns from the given single-column range `$A$2:$A$6`.

</details>

---

### 99. Question

```rust
Orders (order_id, amount, status):
O1001: 65000, completed | O1002: 12000, completed | O1003:   800, cancelled
O1004: 65000, completed | O1005: 65000, completed | O1006: 12000, cancelled
O1007: 15000, completed | O1008: 22000, completed | O1009: 65000, completed
O1010: 12000, pending
```

Select every true statement about `=COUNTIFS(Orders!$E$2:$E$11, ">=15000", Orders!$F$2:$F$11, "completed")` and `=SUMIFS(Orders!$E$2:$E$11, Orders!$E$2:$E$11, ">=15000", Orders!$F$2:$F$11, "completed")`.

- [ ] **A.** The `COUNTIFS` formula returns `6` (`O1001`, `O1004`, `O1005`, `O1007`, `O1008`, `O1009`)
- [ ] **B.** `O1007` (`15,000`) is included because `>=15000` is inclusive of `15,000`
- [ ] **C.** The `SUMIFS` formula returns `297,000` (`309,000 - 12,000` from `O1002`)
- [ ] **D.** `O1002` (`12,000`, completed) is included in both results

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** All 7 completed orders except `O1002` (`12,000`) are `≥ 15,000`, leaving `6` orders.
- **Option B (Correct):** `>=15000` includes `15,000` (`O1007`, West, Monitor).
- **Option C (Correct):** `65,000 × 4 + 15,000 + 22,000 = 260,000 + 37,000 = 297,000`.
- **Option D (Incorrect):** `O1002` is `12,000 < 15,000`, so it is excluded.

</details>

---

### 100. Question

```rust
Formula copied down column I (rows 2 to 11):
=IF(OR(F2="cancelled", F2="pending"), 0, E2)

Row 4  (O1003): E4 = 800,   F4 = "cancelled"
Row 11 (O1010): E11 = 12000, F11 = "pending"
Row 3  (O1002): E3 = 12000, F3 = "completed"
```

What values appear in `I4`, `I11`, and `I3`, and what does `=SUM(I2:I11)` equal?

- [ ] **A.** `I4 = 0`, `I11 = 0`, `I3 = 12000`; `=SUM(I2:I11)` equals `309,000`
- [ ] **B.** `I4 = 800`, `I11 = 12000`, `I3 = 0`; `=SUM(I2:I11)` equals `24,800`
- [ ] **C.** `I4 = 0`, `I11 = 12000`, `I3 = 12000`; `=SUM(I2:I11)` equals `321,000`
- [ ] **D.** `I4 = 0`, `I11 = 0`, `I3 = 0`; `=SUM(I2:I11)` equals `0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `OR(F="cancelled", F="pending")` zeros out cancelled (`O1003`, `O1006`) and pending (`O1010`) orders while keeping completed amounts (`I3 = 12000`), so `SUM(I2:I11)` equals Total Completed Revenue `309,000`.
- **Option B (Incorrect):** This reverses the `IF` true/false branches.
- **Option C (Incorrect):** `O1010` is `"pending"`, so `OR` evaluates to `TRUE` and returns `0` in `I11`.
- **Option D (Incorrect):** Completed row `O1002` evaluates `OR` to `FALSE`, returning `E3 = 12000`.

</details>

---
### 101. Question

```rust
Dashboard!B3  (Total Completed Revenue):      309,000
Dashboard!B10 (Enterprise Completed Revenue): 195,000
```

What percentage of Total Completed Revenue is generated by Enterprise completed orders? (Enter a number rounded to 2 decimal places, without the `%` sign)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `63.11`

#### Explanations:
Enterprise completed revenue is `195,000` out of Total Completed Revenue `309,000`:
- Share = `(195,000 / 309,000) × 100`
- `= 0.63106796... × 100 = 63.106796...%`
Rounded to 2 decimal places, the answer is `63.11`.

</details>

---

### 102. Question

```rust
Orders!E2:E11: [65000, 12000, 800, 65000, 65000, 12000, 15000, 22000, 65000, 12000]
Dashboard!B3 (Total Completed Revenue): 309,000
```

What is the exact difference between `=SUM(Orders!$E$2:$E$11)` (all statuses) and `Dashboard!B3` (completed only)? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `24800`

#### Explanations:
1. Total amount across all 10 orders (`=SUM(Orders!$E$2:$E$11)`) = `65000 + 12000 + 800 + 65000 + 65000 + 12000 + 15000 + 22000 + 65000 + 12000 = 333,800`.
2. Completed revenue (`Dashboard!B3`) = `309,000`.
3. Difference = `333,800 - 309,000 = 24,800` (which equals the two cancelled orders `800 + 12,000` plus the pending order `12,000`).

</details>

---

### 103. Question

```rust
All 10 orders total:       333,800 (count = 10)
7 completed orders total:  309,000 (count = 7)
```

By how much does the Completed Average Order Value (`Dashboard!B5`) exceed the overall Average Order Value (`=AVERAGE(Orders!$E$2:$E$11)`), rounded to 2 decimal places?

- [ ] **A.** `10,762.86`
- [ ] **B.** `10,000.00`
- [ ] **C.** `24,800.00`
- [ ] **D.** `3,542.86`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Completed average (`Dashboard!B5`) = `309,000 / 7 = 44,142.8571...`. Overall average = `333,800 / 10 = 33,380.00`. Their difference is `44,142.8571 - 33,380 = 10,762.8571... ≈ 10,762.86`.
- **Option B (Incorrect):** `10,000.00` is only a rough estimate, not the exact difference.
- **Option C (Incorrect):** `24,800.00` is the difference in *total sum*, not average per order.
- **Option D (Incorrect):** `3,542.86` divides `24,800` by `7`, which does not compute the difference of the two averages.

</details>

---

### 104. Question

```rust
Pivot_Region Completed Revenue:
North: 130,000 | South: 99,000 | East: 65,000 | West: 15,000 | Grand Total: 309,000
```

Select every true percentage share of Total Completed Revenue (`309,000`) rounded to 2 decimal places.

- [ ] **A.** `North` accounts for `42.07%` of completed revenue
- [ ] **B.** `South` accounts for `32.04%` of completed revenue
- [ ] **C.** `East` accounts for `21.04%` of completed revenue
- [ ] **D.** `West` accounts for `15.00%` of completed revenue

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `130,000 / 309,000 = 0.4207119... → 42.07%`.
- **Option B (Correct):** `99,000 / 309,000 = 0.3203883... → 32.04%`.
- **Option C (Correct):** `65,000 / 309,000 = 0.2103559... → 21.04%`.
- **Option D (Incorrect):** `15,000 / 309,000 = 0.0485436... → 4.85%`, not `15.00%`.

</details>

---

### 105. Question

```rust
Pivot Table configuration:
- Rows: region (North, South, East, West)
- Columns: segment (Enterprise, SMB)
- Values: Sum of amount
- Filters: status = completed
```

Excluding row/column headers and Grand Total rows/columns, how many interior Region × Segment data cells does this Pivot Table grid contain? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `8`

#### Explanations:
There are `4` unique regions in **Rows** (`North`, `South`, `East`, `West`) and `2` unique segments in **Columns** (`Enterprise`, `SMB`).
The interior cross-tabulation grid contains `4 × 2 = 8` Region × Segment cells.

</details>

---

### 106. Question

```rust
Orders completed rows:
O1001: North | Enterprise | 65000
O1002: South | SMB        | 12000
O1004: East  | Enterprise | 65000
O1005: South | SMB        | 65000
O1007: West  | SMB        | 15000
O1008: South | SMB        | 22000
O1009: North | Enterprise | 65000
```

In a Pivot Table with `region` in Rows, `segment` in Columns, `Sum of amount` in Values, and `status = completed` in Filters, what are the values in the `(South, SMB)` cell and `(South, Enterprise)` cell respectively?

- [ ] **A.** `99,000` and `0` (or blank)
- [ ] **B.** `65,000` and `34,000`
- [ ] **C.** `114,000` and `195,000`
- [ ] **D.** `99,000` and `99,000`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** All three completed South orders (`O1002 = 12,000`, `O1005 = 65,000`, `O1008 = 22,000`) belong to customer `C02` (`SMB`), summing to `99,000` in `(South, SMB)`, while `(South, Enterprise)` has zero matching orders (`0` or blank in Pivot Table display).
- **Option B (Incorrect):** South has zero Enterprise orders.
- **Option C (Incorrect):** `114,000` and `195,000` are the column Grand Totals for SMB and Enterprise across all regions.
- **Option D (Incorrect):** `99,000` is not duplicated under Enterprise.

</details>

---

### 107. Question

```rust
Orders SMB rows (across all statuses):
O1002: 12,000 (completed)
O1005: 65,000 (completed)
O1007: 15,000 (completed)
O1008: 22,000 (completed)
O1010: 12,000 (pending)
```

What whole number does `=AVERAGEIF(Orders!$H$2:$H$11, "SMB", Orders!$E$2:$E$11)` return? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `25200`

#### Explanations:
`AVERAGEIF` checks only `segment = "SMB"` (all 5 SMB orders regardless of status):
- Sum = `12,000 + 65,000 + 15,000 + 22,000 + 12,000 = 126,000`
- Count = `5`
- Average = `126,000 / 5 = 25,200`.

</details>

---

### 108. Question

```rust
Formula 1: =AVERAGEIFS(Orders!$E$2:$E$11, Orders!$H$2:$H$11, "SMB", Orders!$F$2:$F$11, "completed")
Formula 2: =AVERAGEIFS(Orders!$E$2:$E$11, Orders!$H$2:$H$11, "Enterprise", Orders!$F$2:$F$11, "completed")
```

What exact pair of completed-order averages do Formula 1 (`SMB`) and Formula 2 (`Enterprise`) evaluate to?

- [ ] **A.** `SMB = 25,200`, `Enterprise = 41,560`
- [ ] **B.** `SMB = 28,500`, `Enterprise = 65,000`
- [ ] **C.** `SMB = 28,500`, `Enterprise = 41,560`
- [ ] **D.** `SMB = 22,800`, `Enterprise = 65,000`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `25,200` and `41,560` are the averages across *all* statuses (`126,000 / 5` and `207,800 / 5`).
- **Option B (Correct):** Completed SMB revenue is `114,000` across `4` orders (`114,000 / 4 = 28,500`); completed Enterprise revenue is `195,000` across `3` orders (`195,000 / 3 = 65,000`).
- **Option C (Incorrect):** Enterprise average is `65,000`, not `41,560`.
- **Option D (Incorrect):** Dividing `114,000` by `5` gives `22,800`, mixing a filtered numerator with an unfiltered denominator.

</details>

---

### 109. Question

```rust
New order appended at Orders Row 12:
O1011 | C04 | Laptop | West | 65000 | completed | Delhi | SMB
(Assume all Dashboard & Pivot_Region ranges expand from $2:$11 to $2:$12.)
```

Select every updated KPI value after appending `O1011` and expanding ranges to row 12.

- [ ] **A.** `Dashboard!B3` (`Total Completed Revenue`) becomes `374,000`
- [ ] **B.** `Dashboard!B4` (`High-Value Orders >₹50K`) becomes `5`
- [ ] **C.** `Pivot_Region!B7` (`West Sum of Amount`) becomes `80,000`
- [ ] **D.** `Dashboard!B10` (`Enterprise completed revenue`) becomes `260,000`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `309,000 + 65,000 = 374,000`.
- **Option B (Correct):** `O1011` is `completed` and `65,000 > 50,000`, increasing the count from `4` to `5`.
- **Option C (Correct):** `West` previously had `15,000` (`O1007`); adding `65,000` raises it to `80,000`.
- **Option D (Incorrect):** Customer `C04` (`Diana`) is `SMB`, not `Enterprise`, so `Dashboard!B11` (`SMB`) rises to `179,000` while `Dashboard!B10` stays `195,000`.

</details>

---

### 110. Question

```rust
Continuing from the expanded workbook with O1011 (West, 65000, completed) added:
Total completed orders = 8
Total completed revenue = 374,000
```

After adding `O1011`, what whole number does `Dashboard!B5` (`=AVERAGEIF(Orders!$F$2:$F$12, "completed", Orders!$E$2:$E$12)`) return? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `46750`

#### Explanations:
With 8 completed orders totaling `309,000 + 65,000 = 374,000`:
- `Average = 374,000 / 8 = 46,750`.

</details>

---

### 111. Question

```rust
Session16_Dashboard_Answer_Key.xlsx formula layout:
- Customers:    no formulas
- Orders:       G2:H11 (VLOOKUP)
- Pivot_Region: B4:C8 (SUMIFS, COUNTIFS, SUM)
- Dashboard:    B3:B6, B10:C11, A15:B18
```

How many total formula cells exist across the entire `Session16_Dashboard_Answer_Key.xlsx` workbook?

- [ ] **A.** `36`
- [ ] **B.** `46`
- [ ] **C.** `40`
- [ ] **D.** `26`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `36` omits the `10` formula cells in `Pivot_Region`.
- **Option B (Correct):** Counting sheet-by-sheet: `Customers` = `0`, `Orders` (`G2:H11`, 10×2) = `20`, `Pivot_Region` (`B4:C8`, 5×2) = `10`, `Dashboard` (`B3:B6` = 4, `B10:C11` = 4, `A15:B18` = 8 → `16`). Total = `0 + 20 + 10 + 16 = 46` formula cells.
- **Option C (Incorrect):** `40` undercounts `Dashboard` or `Pivot_Region`.
- **Option D (Incorrect):** `26` omits `Orders!G2:H11`.

</details>

---

### 112. Question

```rust
Completed orders by product:
Laptop:  4 orders (O1001, O1004, O1005, O1009) at 65,000 each
Chair:   1 order  (O1002) at 12,000
Monitor: 1 order  (O1007) at 15,000
Desk:    1 order  (O1008) at 22,000
```

Select every true quantitative comparison between `Laptop` completed revenue and all non-Laptop completed revenue.

- [ ] **A.** `Laptop` completed revenue totals `260,000`, while all other completed products combined (`Chair + Monitor + Desk`) total `49,000`
- [ ] **B.** `Laptop` orders account for over `84%` (`260,000 / 309,000 ≈ 84.14%`) of Total Completed Revenue
- [ ] **C.** `Laptop` completed revenue exceeds non-Laptop completed revenue by `211,000`
- [ ] **D.** All `4` Laptop orders come from the `Enterprise` segment

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `4 × 65,000 = 260,000`; `12,000 + 15,000 + 22,000 = 49,000`.
- **Option B (Correct):** `260,000 / 309,000 = 0.841423... = 84.14%`.
- **Option C (Correct):** `260,000 - 49,000 = 211,000`.
- **Option D (Incorrect):** `O1005` is a Laptop order placed by `C02` (`Bob`), who is in the `SMB` segment, so 3 Laptop orders are Enterprise and 1 is SMB.

</details>

---

### 113. Question

```rust
Orders!G2:G11 (city) and Orders!F2:F11 (status):
Customer C02 (Pune) placed O1002 (12000, completed), O1005 (65000, completed), O1008 (22000, completed).
No other customer is in Pune.
```

What whole number does `=SUMIFS(Orders!$E$2:$E$11, Orders!$G$2:$G$11, "Pune", Orders!$F$2:$F$11, "completed")` return? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `99000`

#### Explanations:
Only `C02` (`Bob`) lives in `"Pune"`, and all three of his orders (`O1002 = 12,000`, `O1005 = 65,000`, `O1008 = 22,000`) have `status = "completed"`.
Sum = `12,000 + 65,000 + 22,000 = 99,000`.

</details>

---

### 114. Question

```rust
Customers!A2:D6:
Row 2: C01 | Row 3: C02 | Row 4: C03 | Row 5: C04 | Row 6: C05

Orders!B2:B11:
Row 2: C01 | Row 3: C02 | Row 4: C01 | Row 5: C03 | Row 6: C02
Row 7: C03 | Row 8: C04 | Row 9: C02 | Row 10: C01 | Row 11: C05

Unlocked formula entered in Orders!G2 and copied down to G11:
=VLOOKUP(B2, Customers!A2:D6, 3, FALSE)
```

Because `$` signs were omitted from `Customers!A2:D6`, which exact rows in `Orders!G2:G11` still return a valid city instead of `#N/A`?

- [ ] **A.** Only Row 2 (`O1001`) and Row 3 (`O1002`)
- [ ] **B.** Rows 2 through 6 (`O1001`–`O1005`)
- [ ] **C.** Only Row 2 (`O1001`) and Row 11 (`O1010`)
- [ ] **D.** Rows 2, 3, 5, 8, and 11

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Tracing the shifted range per row:
  - Row 2 (`B2=C01`): searches `A2:D6` → finds `C01` (`Mumbai`)!
  - Row 3 (`B3=C02`): searches `A3:D7` → finds `C02` (`Pune`)!
  - Row 4 (`B4=C01`): searches `A4:D8` → `C01` (row 2) skipped → `#N/A`!
  - Row 5 (`B5=C03`): searches `A5:D9` → `C03` (row 4) skipped → `#N/A`!
  - Row 6 (`B6=C02`): searches `A6:D10` → `#N/A`!
  - Rows 7–11 search `A7:D11` through `A11:D15` (all empty below row 6) → `#N/A`!
  Only Rows 2 and 3 succeed.
- **Option B (Incorrect):** Rows 4, 5, and 6 already miss `C01`, `C03`, and `C02` because the top boundary slid past them.
- **Option C (Incorrect):** Row 11 searches `A11:D15`, completely below `Customers!A2:D6`, so `C05` (row 6) returns `#N/A`.
- **Option D (Incorrect):** Rows 5, 8, and 11 all search past the target customer's row.

</details>

---

### 115. Question

```rust
Using the exact same unlocked copy-down bug from Question 114:
Orders!G2 =VLOOKUP(B2, Customers!A2:D6, 3, FALSE) copied down G2:G11 (10 rows total).
```

Out of the 10 rows in `Orders!G2:G11`, how many rows return `#N/A`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `8`

#### Explanations:
Only `G2` (`A2:D6` finds `C01`) and `G3` (`A3:D7` finds `C02`) successfully locate their key.
The remaining `10 - 2 = 8` rows (`G4:G11`, i.e., `O1003` through `O1010`) all have their lookup table top shifted past the customer's row in `Customers`, returning `#N/A`.

</details>

---

### 116. Question

```rust
Customers!D3 currently holds "SMB" for cust_id = "C02" (Bob).
Orders!H2:H11 uses =VLOOKUP(B2, Customers!$A$2:$D$6, 4, FALSE()).
Dashboard!B10:C11 and B3:B5 reference Orders columns E, F, and H.
```

Suppose `Customers!D3` is changed from `"SMB"` to `"Enterprise"` (with automatic recalculation enabled). Select every downstream item that updates as a result.

- [ ] **A.** `Orders!H3`, `H6`, and `H9` (`O1002`, `O1005`, `O1008`) automatically flip from `"SMB"` to `"Enterprise"`
- [ ] **B.** `Dashboard!B10` (`Enterprise completed revenue`) and `Dashboard!B11` (`SMB completed revenue`) update
- [ ] **C.** `Dashboard!C10` (`Enterprise order count`) and `Dashboard!C11` (`SMB order count`) update
- [ ] **D.** `Dashboard!B3` (`Total Completed Revenue`) and `Pivot_Region!B5` (`South revenue`) change

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `O1002`, `O1005`, and `O1008` all have `cust_id = "C02"`, so their `VLOOKUP` in column `H` updates to `"Enterprise"`.
- **Option B (Correct):** Segment-based completed revenue formulas (`SUMIFS` on column `H`) recalculate automatically.
- **Option C (Correct):** Segment order counts (`COUNTIF` on column `H`) shift from `5 / 5` to `8 / 2`.
- **Option D (Incorrect):** Changing a customer's `segment` does not alter order `amount`, `status`, or `region`, so `Dashboard!B3` (`309,000`) and `Pivot_Region!B5` (`99,000`) stay unchanged.

</details>

---

### 117. Question

```rust
Continuing from Question 116:
Customers!D3 ("C02" / Bob) is updated from "SMB" to "Enterprise".
C02's orders: O1002 (12000, completed), O1005 (65000, completed), O1008 (22000, completed).
```

What do `Dashboard!B10` (`Enterprise completed revenue`) and `Dashboard!B11` (`SMB completed revenue`) become after this change?

- [ ] **A.** `B10 = 294,000`, `B11 = 15,000`
- [ ] **B.** `B10 = 260,000`, `B11 = 49,000`
- [ ] **C.** `B10 = 309,000`, `B11 = 0`
- [ ] **D.** `B10 = 195,000`, `B11 = 114,000`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `C02`'s three completed orders sum to `12,000 + 65,000 + 22,000 = 99,000`. Moving `C02` to `Enterprise` adds `99,000` to `B10` (`195,000 + 99,000 = 294,000`) and subtracts `99,000` from `B11` (`114,000 - 99,000 = 15,000`, leaving only `O1007`).
- **Option B (Incorrect):** Only shifting `O1005` (`65,000`) misses `O1002` and `O1008`.
- **Option C (Incorrect):** `C04` (`O1007 = 15,000`) remains in `SMB`.
- **Option D (Incorrect):** These are the original values prior to editing `Customers!D3`.

</details>

---

### 118. Question

```rust
Orders (amount, status):
O1001: 65000, completed | O1002: 12000, completed | O1003:   800, cancelled
O1004: 65000, completed | O1005: 65000, completed | O1006: 12000, cancelled
O1007: 15000, completed | O1008: 22000, completed | O1009: 65000, completed
O1010: 12000, pending
```

Select every accurate result for mid-tier completed orders (`amount >= 12000` AND `amount <= 25000` AND `status = "completed"`).

- [ ] **A.** `=COUNTIFS(E2:E11, ">=12000", E2:E11, "<=25000", F2:F11, "completed")` returns `3` (`O1002`, `O1007`, `O1008`)
- [ ] **B.** `=SUMIFS(E2:E11, E2:E11, ">=12000", E2:E11, "<=25000", F2:F11, "completed")` returns `49,000`
- [ ] **C.** `=AVERAGEIFS(E2:E11, E2:E11, ">=12000", E2:E11, "<=25000", F2:F11, "completed")` returns `16,333.33` (rounded to 2 decimals)
- [ ] **D.** `O1006` (`12,000`) and `O1010` (`12,000`) are included in the count, making it `5`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Only `O1002` (`12,000`), `O1007` (`15,000`), and `O1008` (`22,000`) fall in `[12000, 25000]` with `status = "completed"` → count `3`.
- **Option B (Correct):** `12,000 + 15,000 + 22,000 = 49,000`.
- **Option C (Correct):** `49,000 / 3 = 16,333.333... ≈ 16,333.33`.
- **Option D (Incorrect):** `O1006` is `"cancelled"` and `O1010` is `"pending"`, so both fail `F2:F11 = "completed"`.

</details>

---

### 119. Question

```rust
Pricing sheet:
Named Range TaxRate refers to cell $D$2 = 0.18.
B2:B5 hold base prices: [200, 400, 600, 800].
Cell C2 holds =B2 * (1 + TaxRate), copied down to C5.
```

What whole number does `=SUM(C2:C5)` return? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `2360`

#### Explanations:
Each row multiplies base price by `1 + 0.18 = 1.18`:
- `C2 = 200 × 1.18 = 236`
- `C3 = 400 × 1.18 = 472`
- `C4 = 600 × 1.18 = 708`
- `C5 = 800 × 1.18 = 944`
Sum = `236 + 472 + 708 + 944 = 2,360` (equivalently `(200+400+600+800) × 1.18 = 2,000 × 1.18 = 2,360`).

</details>

---

### 120. Question

```rust
Formula:
=SUMIF(Orders!$F$2:$F$11, "completed", Orders!$E$2:$E$11) - SUMIFS(Orders!$E$2:$E$11, Orders!$C$2:$C$11, "Laptop", Orders!$F$2:$F$11, "completed")
```

What does the difference formula above compute and return?

- [ ] **A.** `49,000` (completed revenue from all non-Laptop products)
- [ ] **B.** `73,800` (all-status non-Laptop revenue)
- [ ] **C.** `260,000` (completed Laptop revenue)
- [ ] **D.** `24,800` (cancelled and pending revenue)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Total Completed Revenue is `309,000`; completed Laptop revenue is `260,000` (`4 × 65,000`). Subtracting gives `309,000 - 260,000 = 49,000` (which equals `Chair 12,000 + Monitor 15,000 + Desk 22,000`).
- **Option B (Incorrect):** `73,800` would include cancelled/pending orders (`333,800 - 260,000`).
- **Option C (Incorrect):** `260,000` is just the second `SUMIFS` term.
- **Option D (Incorrect):** `24,800` is non-completed revenue, not non-Laptop completed revenue.

</details>

---

### 121. Question

```rust
Non-completed orders in Orders:
O1003 | C01 | Notebook | North |   800 | cancelled | Mumbai    | Enterprise
O1006 | C03 | Chair    | East  | 12000 | cancelled | Mumbai    | Enterprise
O1010 | C05 | Chair    | North | 12000 | pending   | Bangalore | SMB
```

Select every true statement about the non-completed orders in `Session16_Dashboard_Answer_Key.xlsx`.

- [ ] **A.** Total cancelled order amount (`=SUMIF(Orders!$F$2:$F$11, "cancelled", Orders!$E$2:$E$11)`) is `12,800`
- [ ] **B.** Both cancelled orders (`O1003` and `O1006`) belong to the `Enterprise` segment and `Mumbai`
- [ ] **C.** Total pending order amount (`=SUMIF(Orders!$F$2:$F$11, "pending", Orders!$E$2:$E$11)`) is `12,000` (`O1010`)
- [ ] **D.** `South` has `1` cancelled order and `West` has `1` pending order

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `O1003` (`800`) + `O1006` (`12,000`) = `12,800`.
- **Option B (Correct):** `O1003` (`C01`) and `O1006` (`C03`) are both `Mumbai` / `Enterprise`.
- **Option C (Correct):** `O1010` is the sole `"pending"` order with amount `12,000`.
- **Option D (Incorrect):** `South` and `West` have zero cancelled or pending orders; non-completed orders occur only in `North` (`O1003`, `O1010`) and `East` (`O1006`).

</details>

---

### 122. Question

```rust
Orders summary:
Total orders: 10 (total value = 333,800)
Cancelled orders: 2 (O1003 = 800, O1006 = 12,000 -> total value = 12,800)
```

In `Orders`, what is the cancellation rate by order count (`cancelled / total`) and by order value (`cancelled amount / total amount`, rounded to 2 decimal places)?

- [ ] **A.** `20.00%` by count; `3.83%` by value
- [ ] **B.** `20.00%` by count; `4.14%` by value
- [ ] **C.** `30.00%` by count; `7.43%` by value
- [ ] **D.** `28.57%` by count; `3.83%` by value

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** By count: `2 / 10 = 20.00%`. By value: `12,800 / 333,800 = 0.038346... ≈ 3.83%`.
- **Option B (Incorrect):** `4.14%` divides `12,800` by `309,000` (completed revenue) instead of total revenue `333,800`.
- **Option C (Incorrect):** `30.00%` and `7.43%` include `"pending"` (`O1010`) alongside `"cancelled"`.
- **Option D (Incorrect):** `28.57%` divides `2` by `7` instead of `10`.

</details>

---

### 123. Question

```rust
Pivot_Region!A4:B7:
North: 130000 | South: 99000 | East: 65000 | West: 15000

Modified Dashboard!B6 formula:
=INDEX(Pivot_Region!A4:A7, MATCH(MIN(Pivot_Region!B4:B7), Pivot_Region!B4:B7, 0))
```

If `MAX` in `Dashboard!B6` is replaced with `MIN` as shown above, what does the formula return?

- [ ] **A.** `15000`
- [ ] **B.** `"West"`
- [ ] **C.** `4`
- [ ] **D.** `"East"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `15000` is the inner `MIN(...)` value, not the Region name returned by `INDEX`.
- **Option B (Correct):** `MIN(B4:B7)` = `15000`, `MATCH(15000, B4:B7, 0)` = `4`, and `INDEX(A4:A7, 4)` = `"West"`.
- **Option C (Incorrect):** `4` is the relative position returned by `MATCH`.
- **Option D (Incorrect):** `"East"` has `65,000`, which is higher than `"West"`'s `15,000`.

</details>

---

### 124. Question

```rust
Formula 1: =SUMIF(Orders!$D$2:$D$11, "North", Orders!$E$2:$E$11)
Formula 2: =Pivot_Region!B4
```

What values do Formula 1 and Formula 2 return, and why do they differ?

- [ ] **A.** Formula 1 returns `142,800` (all North orders regardless of status); Formula 2 returns `130,000` (North `completed` orders only), differing by `12,800` (`O1003` cancelled `800` + `O1010` pending `12,000`)
- [ ] **B.** Both return `130,000`
- [ ] **C.** Formula 1 returns `130,000`; Formula 2 returns `142,800`
- [ ] **D.** Formula 1 returns `142,000`; Formula 2 returns `130,000`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** North has four rows: `O1001` (`65,000`, completed), `O1003` (`800`, cancelled), `O1009` (`65,000`, completed), and `O1010` (`12,000`, pending). Unfiltered `SUMIF` totals `142,800`, whereas `Pivot_Region!B4` filters `status = "completed"` (`130,000`), a difference of `800 + 12,000 = 12,800`.
- **Option B (Incorrect):** Formula 1 has no status filter.
- **Option C (Incorrect):** This reverses the two formulas.
- **Option D (Incorrect):** `142,000` omits `O1003` (`800`).

</details>

---

### 125. Question

Select every accurate capstone synthesis statement connecting the four sheets of `Session16_Dashboard_Answer_Key.xlsx` (`Customers`, `Orders`, `Pivot_Region`, `Dashboard`).

- [ ] **A.** `Customers` serves as the dimension lookup table (`cust_id` primary key), and `Orders!G2:H11` joins `city` and `segment` into `Orders` via exact-match `VLOOKUP` with `$A$2:$D$6` locked
- [ ] **B.** `Dashboard!B10:B11` depends dynamically on `Orders!H2:H11`, which in turn comes from `VLOOKUP` on `Customers`
- [ ] **C.** `Dashboard!B6` uses `INDEX/MATCH/MAX` over `Pivot_Region!A4:B7` to identify `"North"` as the top revenue region (`130,000`)
- [ ] **D.** `Pivot_Region!B8` (`309,000`) and `Dashboard!B3` (`309,000`) always agree because both filter `Orders` to `status = "completed"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** `VLOOKUP(B2, Customers!$A$2:$D$6, 3/4, FALSE())` performs the relational join from `Orders` to `Customers`.
- **Option B (Correct):** `Dashboard!B10:B11` aggregates by `Orders!$H$2:$H$11` (`segment`), chaining `Customers -> Orders -> Dashboard`.
- **Option C (Correct):** `INDEX(Pivot_Region!A4:A7, MATCH(MAX(Pivot_Region!B4:B7), Pivot_Region!B4:B7, 0))` evaluates to `"North"`.
- **Option D (Correct):** Both `SUM(Pivot_Region!B4:B7)` and `Dashboard!B3` (`SUMIF` on `"completed"`) sum the exact same 7 completed orders to `309,000`.

</details>

---
