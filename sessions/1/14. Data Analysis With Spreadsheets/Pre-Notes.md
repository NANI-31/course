# Data Analysis with Spreadsheets

> **Pre-Read — Academic Session 7.2** | Module 1: Foundations of Data

---

## Mental Map

## What You'll Learn

In this pre-read, you'll discover:

- How **VLOOKUP** and **XLOOKUP** pull a value from another sheet, the way a SQL join pulls it from another table
- How a **pivot table** summarises rows into totals, the way `GROUP BY` did in SQL
- How **filters and sorting** narrow down what you're looking at
- How **conditional formatting** makes patterns visible at a glance
- How **SUM, AVERAGE, and COUNTIF** answer quick questions without a full pivot table
- How a **named range** makes a formula readable instead of cryptic

---

## A. VLOOKUP — Retrieving Values Across Sheets

_(Session 7.1 link)_ You already did this in SQL — `INNER JOIN` and `LEFT JOIN` pulled matching rows from a second table using a shared key like `customer_id`. **VLOOKUP does the same job inside a single spreadsheet.**

> 💡 **Analogy:** A restaurant's ordering app looks up a menu item's price from a separate price list the moment you tap it — you never re-type the price by hand. **VLOOKUP** does exactly this lookup inside a spreadsheet.

**One-line definition:** **VLOOKUP** searches for a value in the leftmost column of a range, and returns a value from a specified column in that same row.

```
=VLOOKUP(lookup_value, table_range, column_index, FALSE)
```

| Argument       | Meaning                                                     |
| -------------- | ----------------------------------------------------------- |
| `lookup_value` | The value you're searching for (e.g. a product ID)          |
| `table_range`  | The range to search, including the column you want returned |
| `column_index` | Which column in that range to return (1 = first column)     |
| `FALSE`        | Require an exact match (almost always what you want)        |

**Worked example:** a `Products` sheet has `product_id` in column A and `product_name` in column B. In an `Orders` sheet:

```
=VLOOKUP(A2, Products!A:B, 2, FALSE)
```

This looks up the order's `product_id` (cell A2) in the `Products` sheet, and returns the matching name from column 2 — the exact result an `INNER JOIN` on `product_id` would have given you in SQL.

> ⚠️ **Common trap:** VLOOKUP only searches **to the right** of the lookup column — if the value you want is in a column to the _left_ of the lookup column, VLOOKUP can't find it at all.

---

## B. XLOOKUP — VLOOKUP's More Flexible Successor

> 💡 **Analogy:** An old landline phone could only dial numbers in one fixed way. A smartphone can search contacts by name, number, or even a partial match, in any direction. **XLOOKUP** is that upgrade over VLOOKUP.

**One-line definition:** **XLOOKUP** is a newer lookup function that searches a specified column and returns a value from any other column — left or right — without VLOOKUP's left-to-right restriction.

```
=XLOOKUP(lookup_value, lookup_array, return_array)
```

| VLOOKUP limitation                                             | How XLOOKUP fixes it                                 |
| -------------------------------------------------------------- | ---------------------------------------------------- |
| Can only look right of the lookup column                       | Can return a value from any column, either direction |
| Returns `#N/A` with no clean way to customise it               | Has a built-in "if not found" argument               |
| Column position specified by a number (breaks if columns move) | Column specified directly by range (safer)           |

**The same lookup, in XLOOKUP:**

```
=XLOOKUP(A2, Products!A:A, Products!B:B, "Not found")
```

---

## C. Pivot Tables — Summarise and Slice Data Fast

_(Session 7.1 link)_ This is the visual version of `GROUP BY` with `SUM`/`AVG`/`COUNT` from SQL — where you wrote a query to get revenue per tier, a pivot table gets you there by dragging fields into boxes.

> 💡 **Analogy:** A pivot table is like sorting a pile of receipts into labelled envelopes by category, then writing the total on each envelope — instead of adding up the whole pile by hand.

**One-line definition:** A **pivot table** summarises a large table by grouping rows into categories and calculating totals, averages, or counts for each group — without writing any formula.

**Building one, step by step:**

1. Select your data range (or a whole table)
2. Insert a Pivot Table
3. Drag the category column (e.g. `tier`) into **Rows**
4. Drag the numeric column (e.g. `amount`) into **Values**, choose **Sum**
5. The pivot table now shows one row per tier, with total revenue — the same result the SQL `GROUP BY c.tier` query gave you

| SQL                           | Pivot table equivalent                                   |
| ----------------------------- | -------------------------------------------------------- |
| `GROUP BY tier`               | Drag `tier` into Rows                                    |
| `SUM(amount)`                 | Drag `amount` into Values, set to Sum                    |
| `COUNT(DISTINCT customer_id)` | Drag `customer_id` into Values, set to "Count of unique" |

---

## D. Filters and Sorting — Narrowing Down What You See

> 💡 **Analogy:** A wardrobe filter — "show me only winter jackets" — doesn't remove your summer clothes, it just hides them from view for now. **Filters** in a spreadsheet work the same way.

**One-line definition:** A **filter** temporarily hides rows that don't match a condition, while **sorting** reorders the visible rows by a chosen column.

_(Session 7.1 link)_ SQL's `WHERE o.status = 'completed'` and a spreadsheet filter set to `status = completed` do the exact same job — keep only the rows you care about.

| Task                            | How                                           |
| ------------------------------- | --------------------------------------------- |
| Show only gold-tier customers   | Filter the `tier` column to `Gold`            |
| Show highest-value orders first | Sort the `amount` column, largest to smallest |
| Show orders from a date range   | Filter `order_date` between two dates         |

---

## E. Conditional Formatting — Spotting Patterns Visually

> 💡 **Analogy:** A fuel gauge doesn't make you read the exact litre count to know you're low — the needle moving into the red zone tells you instantly. **Conditional formatting** does the same for spreadsheet data.

**One-line definition:** **Conditional formatting** automatically changes a cell's appearance (colour, bold, icons) based on a rule, so patterns and outliers are visible without reading every value.

**Common uses:**

| Rule                             | What it reveals                               |
| -------------------------------- | --------------------------------------------- |
| Highlight cells below a target   | Underperforming rows jump out in red          |
| Colour scale on a revenue column | Darkest colour = highest revenue, at a glance |
| Highlight duplicate values       | Spot repeated entries instantly               |

---

## F. Basic Formulas — SUM, AVERAGE, COUNTIF

> 💡 **Analogy:** Not every question needs a full pivot table — sometimes you just want one quick number, the way you'd glance at a running total on a shop receipt rather than auditing the whole ledger.

**One-line definition:** **SUM** and **AVERAGE** total or average a range of numbers; **COUNTIF** counts how many cells in a range match a specific condition.

```
=SUM(B2:B100)              " total of all values in the range
=AVERAGE(B2:B100)          " average of all values in the range
=COUNTIF(C2:C100, "Riya")  " how many cells in C2:C100 equal "Riya"
```

**Worked example — counting how many orders a sales rep handled:**

Given a column of rep names `["Riya", "Aman", "Riya", "Sana", "Riya", "Aman"]`:

```
=COUNTIF(C2:C7, "Riya")
```

This returns `3` — Riya appears three times in that range.

_(Session 7.1 link)_ `COUNTIF` with a condition is the spreadsheet version of `COUNT(*)` combined with a `WHERE` clause in SQL — both count rows matching a specific criterion.

---

## G. Named Ranges — Giving Cells Meaningful Names

> 💡 **Analogy:** Calling a phone contact "Mom" instead of memorising her number makes every future call easier and less error-prone. A **named range** does the same for a group of cells.

**One-line definition:** A **named range** gives a cell or range of cells a readable name, so formulas can refer to `TaxRate` instead of `$D$2`.

```
" Without a named range:
=B2 * $D$2

" With a named range called TaxRate:
=B2 * TaxRate
```

If the tax rate cell ever moves, a named range keeps referring to it correctly — a fixed cell reference like `$D$2` would silently break or point to the wrong cell.

---

## Quick Reference — Which Tool for the Job?

| Your situation                                   | Use this                | Because                                      |
| ------------------------------------------------ | ----------------------- | -------------------------------------------- |
| Pull a value from another sheet by a shared key  | VLOOKUP / XLOOKUP       | Same idea as a SQL join, inside one file     |
| Need a lookup that can search in any direction   | XLOOKUP                 | Not limited to left-to-right like VLOOKUP    |
| Summarise totals per category                    | Pivot table             | Visual equivalent of `GROUP BY` + `SUM`      |
| Temporarily hide irrelevant rows                 | Filter                  | Same idea as SQL's `WHERE`                   |
| Reorder rows by a column                         | Sort                    | —                                            |
| Make patterns visible without reading every cell | Conditional formatting  | Colour/highlight does the reading for you    |
| Get one quick total, average, or count           | SUM / AVERAGE / COUNTIF | Faster than building a full pivot table      |
| Make a formula readable and move-proof           | Named range             | Refers to a name, not a fragile cell address |

---

## Practice Exercises

**1. Pattern Recognition** You need to pull a customer's city from a `Customers` sheet into an `Orders` sheet, and the city column sits to the _left_ of the lookup column. Which function should you use, VLOOKUP or XLOOKUP, and why?

**2. Concept Detective** A colleague builds a pivot table to show total sales per region, then insists they still need to write a formula for it. Explain in one sentence why the pivot table alone already answers this, no formula required.

**3. Real-Life Application** Think of a spreadsheet you've used for personal budgeting, a class project, or a hobby. Name one place where a VLOOKUP, a pivot table, or conditional formatting would have made it easier to work with.

**4. Spot the Error** A formula `=B2 * $D$2` breaks after someone inserts a new row above row 2, shifting the tax rate to `D3`. What spreadsheet feature from this pre-read would have prevented this, and how?

**5. Planning Ahead** You have a sales sheet with `rep_name`, `region`, `amount`, and `date` columns. Using the ideas from this pre-read, describe your plan: which formula or feature would you use to (a) count how many sales each rep made, (b) get total revenue per region, and (c) visually flag any sale under a target amount.

---

> ✅ **You're done!** You now know how to pull values across sheets with VLOOKUP and XLOOKUP, summarise data instantly with pivot tables, narrow your view with filters and sorting, spot patterns with conditional formatting, and keep formulas readable with named ranges — the same analytical questions SQL answered, now answered visually in a spreadsheet. Next up: **ML Workflow & Problem Framing**, where you'll take data prepared this way and start framing it as a machine learning problem.
