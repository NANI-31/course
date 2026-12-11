### SQL Joins and Window Functions for Data Analysis

## Overview

This lecture covers SQL fundamentals, including joins, aggregation queries, and advanced window functions for analyzing multi-table databases. The practical examples use SQLite3 with Python integration to query orders, customers, and products data.

## Database Structure

**Three main tables created:**

- **Orders Table**: order_id, customer_id, product_id, amount, status, order_date
- **Customers Table**: customer_id, name, city, tier
- **Products Table**: product_id, product_name, category, unit_price

## SQL Joins Overview

**Types of Joins:**

- **Inner Join**: Returns only rows with matching values in both tables
- **Left Join**: Returns all rows from the left table with matching rows from the right table; unmatched rows show NULL values
- **Right Join**: Returns all rows from the right table with matching rows from the left table
- **Full Join**: Returns all rows from both tables; unmatched rows show NULL values on both sides

## Practical Query Examples

### 1. All Completed Orders with Customer and Product Details

**Objective**: Retrieve completed orders along with customer names and product information

**Approach**:

- Use INNER JOIN to connect orders with customers and products tables
- Filter where status equals "completed"
- Select relevant columns: order_id, customer_name, product_name

**Key Concept**: Primary keys (customer_id, product_id) ensure unique matching between tables

### 2. Find Customers with No Orders

**Objective**: Identify customers who have not placed any orders

**Approach**:

- Use LEFT JOIN between customers and orders tables
- Filter where order_id IS NULL (indicates no matching orders)
- The NULL values in the orders columns indicate customers without orders

**Why Left Join**: Preserves all customers from the left table, even those without orders

### 3. Revenue Analysis by Customer Tier

**Objective**: Calculate total revenue and average order value by customer tier

**Approach**:

- Join orders with customers table
- Use GROUP BY on customer tier
- Calculate SUM(amount) for total revenue
- Calculate AVG(amount) for average order value
- Count DISTINCT customer_id for number of unique customers per tier

**Query Components**:

```
SELECT customer_tier,
       SUM(amount) AS total_revenue,
       AVG(amount) AS avg_order_value,
       COUNT(DISTINCT customer_id) AS unique_customers
FROM orders
INNER JOIN customers ON orders.customer_id = customers.customer_id
WHERE status = 'completed'
GROUP BY customer_tier
```

### 4. Top Customer per City

**Objective**: Find the highest-spending customer in each city

**Approach**:

- Join orders with customers table
- Group by city and customer name
- Calculate SUM(amount) as total spending
- Order by total spending in descending order
- Use GROUP BY without collapsing individual rows to preserve customer information per city

## Window Functions

**Purpose**: Compute aggregate values over a window of rows while keeping all individual rows (unlike GROUP BY which collapses rows)

### Key Window Function Concepts:

**OVER Clause**: Defines the window of rows for computation

**PARTITION BY**: Divides rows into groups within the window (similar to GROUP BY but without row collapse)

- Example: `PARTITION BY customer_id` creates separate windows for each customer

**ORDER BY**: Specifies ordering within the window for ranking and running calculations

### Window Function Types:

**1. Aggregate Functions with OVER**

- `SUM(amount) OVER (PARTITION BY customer_id)`: Running total per customer while maintaining all rows
- Each row displays the aggregate value for its entire partition

**2. Ranking Functions**

- **RANK()**: Assigns rank with gaps (e.g., 1, 2, 2, 4)
  - Multiple rows with same value receive same rank
  - Next rank skips numbers based on count of ties

- **DENSE_RANK()**: Assigns rank without gaps (e.g., 1, 2, 2, 3)
  - No skipped numbers regardless of ties

- **ROW_NUMBER()**: Assigns unique sequential numbers (e.g., 1, 2, 3, 4)
  - Every row gets distinct number even with identical values

**Example Application**:

```
SELECT order_id,
       amount,
       RANK() OVER (ORDER BY amount DESC) AS overall_rank,
       RANK() OVER (PARTITION BY customer_id ORDER BY amount DESC) AS customer_rank
FROM orders
WHERE status = 'completed'
```

### Partition vs Group By Difference:

- **GROUP BY**: Collapses multiple rows into single summary row per group
- **PARTITION BY**: Keeps all individual rows but assigns aggregate values based on grouping

## Important Notes

- **Null Handling**: LEFT JOINs introduce NULL values for unmatched rows; filter appropriately with `WHERE column IS NULL`
- **Inner vs Left Join**: Use INNER JOIN when you only need matching records; use LEFT JOIN when you need all records from the left table regardless of matches
- **Subqueries**: Can use `WHERE column IN (SELECT ...)` as an alternative to joins, though joins are generally faster
- **Column Aliasing**: Use `AS` to rename columns for clarity in results (e.g., `SUM(amount) AS total_revenue`)

## Query Execution Best Practices

- Always specify table aliases (e.g., `FROM orders O`) for readability
- Use WHERE clauses to filter data before grouping for better performance
- Verify primary keys match correctly before joining
- Test queries with LIMIT or smaller datasets first to verify logic
