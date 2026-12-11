# Data Analysis with Spreadsheets

## 1. What You'll Learn in This Section

In this lesson, you'll learn to:

- Use `VLOOKUP` to pull matching values from another table based on a shared column, and lock a range so it doesn't shift when a formula is copied down.
- Build conditional summary metrics with `SUMIF`, `COUNTIF`, `SUMIFS`, `COUNTIFS`, and `AVERAGEIF`.
- Combine these formulas into a simple analytical dashboard.
- Build a pivot table to summarize and slice data without writing formulas, and reference a pivot table's cells from another sheet.

## 2. Detailed Explanation

### The two tables and why they need to be joined

The working dataset has two related tables:

- **Orders table** — Order ID, Product, Status (Pending / Completed / Cancelled), and Amount, plus Region and Segment columns.
- **Customers table** — Customer ID, Name, City, and Segment (Enterprise / SMB).

Both tables share a common key — the customer identifier — which is what lets you pull information from one table into the other. This is the spreadsheet equivalent of a SQL join: the same underlying logic (matching rows on a common key) applies whether you're working in a spreadsheet or in SQL/pandas — only the syntax changes.

### VLOOKUP: pulling values from another table

`VLOOKUP` retrieves a value from another table based on a matching value in the current sheet.

```text
=VLOOKUP(lookup_value, table_array, column_index_number, [range_lookup])
```

Worked example: given a customer ID in the orders sheet, pull that customer's **city** from the customers table.

```text
=VLOOKUP(B2, Customers!$A$2:$D$6, 3, FALSE)
```

- `B2` is the lookup value (the customer ID already in this row).
- `Customers!$A$2:$D$6` is the table to search — the customer ID column must be the **first column** of this range.
- `3` is the column index: counting from the first column of the range, the **third** column (City) is what gets returned.
- `FALSE` means an exact match is required, not an approximate one.

To pull a different column instead — for example, **Segment**, which sits one column further to the right — only the column index needs to change, from `3` to `4`. Everything else in the formula stays the same.

**Watch out for:** the `$` signs around the table range (`$A$2:$D$6`) freeze that range so it doesn't shift when the formula is copied down to other rows. Without the dollar signs, copying the formula down would silently shift the lookup range along with it, breaking the lookup for every row after the first. `SUMIF` and `COUNTIF` ranges need the same treatment — freeze the range argument with `$` so it stays fixed while you copy the formula across multiple cells.

### SUMIF: summing values that meet one condition

`SUMIF` totals a column, but only for rows matching a condition.

```text
=SUMIF(range, criteria, sum_range)
```

Worked example — total revenue from completed orders only:

```text
=SUMIF(Orders!F2:F11, "Completed", Orders!E2:E11)
```

This checks every row's Status column (`F2:F11`); wherever it says "Completed", the corresponding Amount (`E2:E11`) gets added to the running total.

### COUNTIF: counting rows that meet one condition

`COUNTIF` counts how many rows match a single condition, without summing anything.

```text
=COUNTIF(range, criteria)
```

Worked example — how many orders are in the SMB segment:

```text
=COUNTIF(Orders!H2:H11, "SMB")
```

Walking through this against the actual data: out of the SMB rows, most were completed and one was pending — filtering to only the completed ones gave a count of 4.

### SUMIFS and COUNTIFS: combining multiple conditions

Adding an "S" to `SUMIF`/`COUNTIF` lets you require **more than one condition at once**, combined with AND logic — every condition must be true for a row to count.

```text
=SUMIFS(sum_range, criteria_range1, criteria1, criteria_range2, criteria2, ...)
=COUNTIFS(criteria_range1, criteria1, criteria_range2, criteria2, ...)
```

Worked example — total revenue from Enterprise-segment orders that are also completed:

```text
=SUMIFS(Orders!E2:E11, Orders!H2:H11, "Enterprise", Orders!F2:F11, "Completed")
```

Worked example — counting high-value completed orders (amount greater than 50,000):

```text
=COUNTIFS(Orders!E2:E11, ">50000", Orders!F2:F11, "Completed")
```

Conditions are added as range/criteria pairs — each additional pair narrows the result further, since every pair has to match for a row to be included.

### AVERAGEIF: averaging values that meet a condition

`AVERAGEIF` works exactly like `SUMIF`, but returns an average instead of a total.

```text
=AVERAGEIF(range, criteria, average_range)
```

Worked example — average order value across completed orders only:

```text
=AVERAGEIF(Orders!F2:F11, "Completed", Orders!E2:E11)
```

### Building a dashboard from these formulas

A small analytical dashboard combines several of the formulas above into one summary view:

- **Total completed revenue:** `=SUMIF(Orders!F:F, "Completed", Orders!E:E)`
- **Enterprise revenue (completed only):** `=SUMIFS(Orders!E:E, Orders!H:H, "Enterprise", Orders!F:F, "Completed")`
- **SMB order count (completed only):** `=COUNTIFS(Orders!H:H, "SMB", Orders!F:F, "Completed")`
- **High-value order count (>50,000, completed only):** `=COUNTIFS(Orders!E:E, ">50000", Orders!F:F, "Completed")`

Each metric is just one of the formulas above, reused with a different condition — the dashboard is really a collection of small, targeted formula answers sitting next to each other.

### Pivot tables: summarizing without writing formulas

A **pivot table** automatically cross-tabulates data — grouping and aggregating it — without requiring any formula at all.

To build one: select the full data range (including headers), then **Insert → Pivot table**, and choose to place it on a new or existing sheet. Once created, four drop areas control the layout:

- **Rows** — a dimension to group by down the side (e.g., Region).
- **Columns** — a second dimension to group by across the top (e.g., Segment).
- **Values** — the numeric field to aggregate (e.g., Sum of Amount).
- **Filters** — a field to slice the whole table by without putting it in rows or columns (e.g., Status, so you can show only Completed orders).

Worked example: Region in Rows, Segment in Columns, Sum of Amount in Values, and Status in Filters — this produces a grid showing total order amount for every Region/Segment combination, filterable by order status. A second value (Count of Order ID) can be added alongside Sum of Amount to show both the total revenue and the number of orders per cell.

Renaming the pivot table's sheet to something descriptive (for example, "PivotRegion") makes it easier to reference later.

**Watch out for:** a pivot table updates its own numbers automatically whenever the underlying source data changes — but it does not replicate everything a formula like `SUMIF` or `COUNTIF` can do. Some conditional calculations are more naturally expressed as a formula than squeezed into a pivot table's row/column/value structure.

### Cross-sheet references: pulling a pivot value into a dashboard

Once a pivot table exists, its cells can be referenced directly from another sheet using the standard cross-sheet syntax:

```text
=PivotRegion!B4
```

This pulls whatever value sits in cell B4 of the sheet named "PivotRegion" into the current sheet — useful for pulling a specific pivot-table result into a dashboard layout alongside your `SUMIF`/`COUNTIFS` metrics. Note that this is a reference to a fixed cell address, not to the labeled row/column it currently represents — if the pivot table's shape changes (a field is added or the data resorts), the cell reference may end up pointing at a different value than before.

### VLOOKUP and XLOOKUP

`XLOOKUP` is a newer lookup function intended as a more flexible successor to `VLOOKUP`. In practice, for the kind of exact-match, single-direction lookups covered in this session, `VLOOKUP` handled every case, and `XLOOKUP` wasn't needed as a separate technique for these particular problems.

## 3. Key Takeaways

- `VLOOKUP(lookup_value, table_array, column_index_number, FALSE)` pulls a value from another table by matching a shared key column; freeze the table range with `$` so it survives being copied down.
- `SUMIF`/`COUNTIF`/`AVERAGEIF` apply one condition; `SUMIFS`/`COUNTIFS` combine multiple conditions with AND logic, using range/criteria pairs.
- A small dashboard is really just several of these conditional formulas placed side by side, each answering one specific question.
- Pivot tables summarize data into a grid (Rows × Columns × Values, optionally sliced by Filters) without writing any formula, and update automatically when source data changes — but they don't replace every conditional formula.
- A pivot table's cells can be pulled into another sheet with standard cross-sheet references (`=SheetName!Cell`), which point at a fixed cell address rather than a dynamically-tracked label.

**Mental model:** Think of `VLOOKUP` and the `IF`-family formulas as asking one precise question at a time ("what's this customer's city," "what's total revenue where status is completed"), while a pivot table is like asking the whole dataset to sort and total itself into a grid in one motion — same underlying data, two different ways of getting an answer out of it.
