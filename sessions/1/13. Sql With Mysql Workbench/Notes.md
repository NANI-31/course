# SQL with MySQL Workbench

## 1. What You'll Learn in This Section

In this lesson, you'll learn to:

- Write `SELECT` queries using `WHERE`, `ORDER BY`, and aliases to filter and sort data.
- Use `DISTINCT` and `GROUP BY` with aggregate functions to summarize data.
- Apply inner, left, and right joins to answer "match everything," "find what's missing," and "keep everything on the other side" questions across multiple tables.

## 2. Detailed Explanation

### The three tables: orders, customers, products

The examples that follow work against three related tables, each with its own primary key.

| Table       | Columns                                                                   | Notes                                            |
| ----------- | ------------------------------------------------------------------------- | ------------------------------------------------ |
| `orders`    | `order_id`, `customer_id`, `product_id`, `amount`, `status`, `order_date` | `status` values include `completed`, `cancelled` |
| `customers` | `customer_id`, `name`, `city`, `tier`                                     | `tier` is `gold`, `silver`, or `bronze`          |
| `products`  | `product_id`, `product_name`, `category`, `unit_price`                    |                                                  |

Each customer has a unique `customer_id` and each product has a unique `product_id`. These primary keys are what join conditions match on. Before attempting any joins, simple preview queries were run (`SELECT * FROM orders`, etc.) to visualize the shape of each table.

### Recap: the four types of joins

A **join** combines rows from two tables based on a matching column. Four join types come up repeatedly:

- **Inner join** — returns only the rows that have a match in both tables.
- **Left join** — returns all rows from the left table, with matched columns from the right table where a match exists; unmatched rows get `NULL` in the right table's columns.
- **Right join** — returns all rows from the right table, with matched columns from the left table where a match exists; unmatched rows get `NULL` in the left table's columns.
- **Full join** (a type of outer join) — returns all rows from both tables, with `NULL` inserted on whichever side has no match.

### Combining tables with inner joins (completed orders)

The first business question: list every completed order with customer and product names. Every order should reference a valid customer and product. An **inner join** is used: orders to customers on `customer_id`, and orders to products on `product_id`. The query filters to `completed` orders only.

Short aliases keep the query readable: `o` for `orders`, `c` for `customers`, `p` for `products`.

```sql
SELECT o.order_id, c.name AS customer_name, p.product_name
FROM orders o
INNER JOIN customers c ON o.customer_id = c.customer_id
INNER JOIN products p ON o.product_id = p.product_id
WHERE o.status = 'completed';
```

**Watch out for:** if a customer or product were missing, an inner join would silently drop that order. A left join would keep it and show `NULL` instead. Inner join is correct here because every completed order should have valid references.

### Finding what's missing with left joins (customers with no orders)

To find every customer who has placed zero orders, use the **left-join anti-pattern**. Start from `customers` (so every customer appears), left join to `orders` on `customer_id`, then filter for rows where the order side is `NULL`.

```sql
SELECT *
FROM customers c
LEFT JOIN orders o ON c.customer_id = o.customer_id
WHERE o.order_id IS NULL;
```

Because a left join keeps every row from the left table even without a match, customers with no orders show `NULL` specifically in `order_id`. Filtering `WHERE order_id IS NULL` isolates exactly those customers.

**Watch out for:** using an inner join instead of a left join here is a common mistake — an inner join would drop customers with no matching order entirely, making it impossible to filter for them afterward.

### The same result from the other side: right joins

A **right join** is the mirror image of a left join: it keeps every row from the _right_ table, filling in `NULL` on the left side wherever there's no match. The same "customers with no orders" question can be written as a right join by flipping which table is written first and switching the join keyword:

```sql
SELECT o.order_id, c.name, c.customer_id
FROM orders o
RIGHT JOIN customers c ON o.customer_id = c.customer_id
WHERE o.order_id IS NULL;
```

Here `orders` is on the left and `customers` is on the right, so `RIGHT JOIN` preserves every customer row, with `NULL` in `order_id` for any customer with no matching order — the identical result to the left-join version above, just written from the opposite direction. In practice, most people default to writing this as a left join (putting the table you want "everything from" first) rather than a right join, but the two are interchangeable if you swap which table comes first.

### Grouping and aggregating: revenue by customer tier

The next question asks for total revenue, average order value, and distinct customer count, broken down by tier (gold / silver / bronze). Orders are inner-joined to customers on `customer_id`, then grouped by `tier`.

```sql
SELECT
    c.tier,
    SUM(o.amount) AS total_revenue,
    AVG(o.amount) AS avg_order_value,
    COUNT(DISTINCT c.customer_id) AS distinct_customers
FROM orders o
INNER JOIN customers c ON o.customer_id = c.customer_id
GROUP BY c.tier;
```

**`DISTINCT`** removes duplicate values from a result, keeping only unique values. Worked figures from this query:

- Bronze tier: customer C4 contributes a total revenue of 800.
- Silver tier: customer C2 has two completed orders that sum to a total revenue of 12,000.
- Gold tier: customers C1 and C3 placed 5 orders together, but `COUNT(DISTINCT customer_id)` correctly reports 2 unique customers. Without `DISTINCT`, the count would be 5 (one per order, not per customer).

A quick note on style: SQL keyword casing (uppercase vs. lowercase) is a convention, not a strict rule. Stay consistent within a query. Different SQL dialects have small syntax differences, but core keywords like `SELECT`, `FROM`, `JOIN`, `WHERE`, and `GROUP BY` work the same across versions and across tools.

## 3. Key Takeaways

- Inner joins keep only matched rows (good for "everything should match" questions).
- Left joins keep every row from the left table and fill unmatched rows with `NULL` (good for "find what's missing" questions, using `WHERE ... IS NULL`); right joins do the same thing from the opposite table.
- `GROUP BY` with aggregate functions (`SUM`, `AVG`) summarizes data per category, and `DISTINCT` prevents duplicate rows (like a customer appearing in multiple orders) from inflating a count.
- Table aliases (`o`, `c`, `p`) keep multi-table queries short and readable.

**Mental model:** Think of a join as lining up two tables side by side on a shared key column — inner join keeps only the rows where both sides have a partner, left/right join keeps every row from one chosen side and pads the other side with blanks where there's no partner.
