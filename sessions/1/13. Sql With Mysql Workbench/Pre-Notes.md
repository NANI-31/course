# SQL with MySQL Workbench

---

# Mental Map

```mermaid
flowchart TD
    subgraph Foundation["Foundation"]
        A["<b>Previous Session</b><br/>Exploratory Data Analysis (EDA)<br/>Python • Pandas • Visualization<br/>Finding insights from datasets"]
        B["<b>Current Session</b><br/>SQL with MySQL Workbench<br/>Retrieve • Filter • Join • Analyze Data"]
        A --> B
    end

    subgraph WhatsNext["What's Next"]
        C["Spreadsheet Data Analysis"]
        D["Machine Learning"]
        C -.-> D
    end

    subgraph WhyThisMatters["Why This Matters"]
        E["<b>Course Value</b><br/>Learn to query real databases efficiently"]
        F["<b>Industry Value</b><br/>Every Data Analyst and Data Scientist uses SQL daily"]
    end

    B --> C
    B --> E
    B --> F
```

---

# What You'll Learn

By the end of this session, you will be able to:

- Understand how SQL queries are structured.
- Write queries using the correct clause order.
- Filter records using `WHERE` and `HAVING`.
- Combine multiple tables using SQL JOINs.
- Use subqueries to solve complex business questions.
- Execute SQL queries inside MySQL Workbench.
- Recognize common analytical SQL patterns used in industry.
- Build a strong foundation for advanced SQL topics such as Window Functions and Common Table Expressions (CTEs).

---

# Introduction

In the previous session, you explored a dataset using **Python**, **Pandas**, and **visualizations**. You learned how to understand a dataset, identify patterns, detect anomalies, and ask meaningful business questions.

However, in most companies, the data you need is **not stored inside CSV files**.

Instead, it is stored inside **databases**.

Before you can perform Exploratory Data Analysis or build Machine Learning models, you first need to retrieve the required data from those databases.

That is exactly where **SQL (Structured Query Language)** comes in.

SQL allows you to communicate with relational databases, retrieve specific information, combine data from multiple tables, summarize large datasets, and answer business questions efficiently.

Think of Python as the language used **after you have collected the data**, whereas SQL is the language used **to fetch the right data in the first place**.

---

# Why SQL Matters

Imagine an e-commerce company that stores millions of orders every month.

If your manager asks,

> "Show me the top five customers by revenue during the last quarter."

Would you download the complete database into Excel?

Of course not.

Instead, you would write a SQL query that returns exactly the required records.

This saves:

- Time
- Storage
- Computational resources
- Human effort

SQL is therefore one of the most important skills for every Data Analyst, Data Scientist, Business Analyst, and Backend Developer.

---

# SQL Query Anatomy

> 💡 **Analogy**

Imagine ordering food in a restaurant.

You don't randomly tell the waiter everything at once.

Instead, there is a natural order:

1. Tell what you want.
2. Tell where it should come from.
3. Mention any conditions.
4. Ask for grouping if needed.
5. Ask for sorting.
6. Decide how many results you want.

SQL follows exactly the same principle.

---

## One-Line Definition

A SQL query is a collection of clauses that retrieve, filter, group, and organize data from a database in a fixed logical order.

---

# Basic Query Structure

```sql
SELECT column_name
FROM table_name
WHERE condition
GROUP BY column_name
HAVING condition
ORDER BY column_name
LIMIT number;
```

Although not every query uses all these clauses, **their order never changes**.

---

# SQL Clause Order

| Clause   | Purpose                                       |
| -------- | --------------------------------------------- |
| SELECT   | Choose the columns you want to display.       |
| FROM     | Specify the table containing the data.        |
| JOIN     | Combine another table with the current table. |
| WHERE    | Filter individual rows before grouping.       |
| GROUP BY | Create groups of similar records.             |
| HAVING   | Filter grouped data after aggregation.        |
| ORDER BY | Sort the final output.                        |
| LIMIT    | Return only a fixed number of rows.           |

---

## Example

Suppose we have an **Orders** table.

| Order_ID | Customer | Amount |
| -------- | -------- | ------ |
| 101      | Aman     | 800    |
| 102      | Priya    | 1200   |
| 103      | Rahul    | 600    |

To display all customers:

```sql
SELECT Customer
FROM Orders;
```

Output

| Customer |
| -------- |
| Aman     |
| Priya    |
| Rahul    |

Notice that SQL only returns the column requested inside the `SELECT` clause.

---

# Rule to Remember

Every SQL query begins with **SELECT** because the first thing you tell the database is **what information you want to see**.

Then you specify **FROM**, which tells SQL where that information is stored.

---

# Understanding Each Clause

## SELECT

The `SELECT` clause determines which columns will appear in the final output.

Example:

```sql
SELECT Customer, Amount
FROM Orders;
```

Output

| Customer | Amount |
| -------- | ------ |
| Aman     | 800    |
| Priya    | 1200   |
| Rahul    | 600    |

---

## FROM

The `FROM` clause specifies the table from which SQL retrieves the data.

Example

```sql
SELECT *
FROM Orders;
```

The `*` symbol means **all columns**.

---

## WHERE

The `WHERE` clause filters rows before any grouping takes place.

Example

```sql
SELECT Customer, Amount
FROM Orders
WHERE Amount > 700;
```

Output

| Customer | Amount |
| -------- | ------ |
| Aman     | 800    |
| Priya    | 1200   |

Rahul is excluded because his order amount does not satisfy the condition.

---

# Important Observation

Notice that the database first checks every row.

Only the rows satisfying the condition continue to the next step.

Rows that fail the condition are discarded permanently.

This is why `WHERE` is called a **row-level filter**.

---

# Common Mistake

Students often think SQL executes queries from top to bottom exactly as written.

That is **not entirely true**.

Although you **write** the query starting with `SELECT`, the database internally processes it in a different sequence.

Fortunately, as a beginner, you only need to remember the **writing order**, not the execution order.

---

# Business Thinking

Suppose your manager asks:

> "Show only customers whose purchase amount exceeds ₹1,000."

Immediately, you should think:

"I need a row-level filter."

That means using:

```sql
WHERE Amount > 1000
```

Instead of searching for syntax first, always think about the business question before writing SQL.

Just like EDA, SQL is also **question-driven**.

The code exists only to answer a business question.

---

# JOINs — Combining Multiple Tables

In real companies, information is rarely stored inside a single table.

Instead, databases are **normalized**, meaning different kinds of information are stored separately.

For example:

Customer information may exist in one table.

Orders may exist in another.

Payments may exist in another.

Products may exist in another.

To answer business questions, we need to combine these tables.

This process is called a **JOIN**.

---

## One-Line Definition

A JOIN combines rows from two or more tables using a common column called a **join key**.

---

## Real-Life Analogy

Think about a school.

The administration office stores student details.

The examination department stores marks.

The library stores issued books.

Each department has a different register.

The only common field is the **Student ID**.

Whenever someone wants complete information about a student, the school matches records using the Student ID.

SQL performs exactly the same operation using JOINs.

---

# Example Tables

### Customers

| Customer_ID | Customer |
| ----------- | -------- |
| 101         | Aman     |
| 102         | Priya    |
| 103         | Rahul    |

### Orders

| Order_ID | Customer_ID | Amount |
| -------- | ----------- | ------ |
| 1        | 101         | 800    |
| 2        | 102         | 1200   |
| 3        | 101         | 450    |

Notice that **Customer_ID** appears in both tables.

## This becomes the **Join Key**.

# INNER JOIN

The **INNER JOIN** returns only the rows that have matching values in **both tables**.

If a record does not have a match in either table, it is excluded from the final result.

---

## Syntax

```sql
SELECT
    Customers.Customer_Name,
    Orders.Amount
FROM Customers
INNER JOIN Orders
ON Customers.Customer_ID = Orders.Customer_ID;
```

---

## Result

| Customer | Amount |
| -------- | ------ |
| Aman     | 800    |
| Priya    | 1200   |
| Aman     | 450    |

Notice that every order now contains the customer's name.

SQL matched the rows using the common column:

`Customer_ID`

---

## Business Thinking

Suppose your manager asks,

> "Show every customer's name along with their order amount."

Immediately think:

- Customer name → Customers table
- Order amount → Orders table

Since the information is stored in different tables, a **JOIN** is required.

---

# LEFT JOIN

Sometimes we want to keep **every record from the first table**, even if matching data does not exist in the second table.

This is where **LEFT JOIN** is used.

---

## One-Line Definition

A LEFT JOIN returns every row from the left table and the matching rows from the right table. If no match exists, SQL returns **NULL** for the missing columns.

---

### Example

Customers

| Customer_ID | Customer |
| ----------- | -------- |
| 101         | Aman     |
| 102         | Priya    |
| 103         | Rahul    |
| 104         | Rohit    |

Orders

| Order_ID | Customer_ID | Amount |
| -------- | ----------- | ------ |
| 1        | 101         | 800    |
| 2        | 102         | 1200   |
| 3        | 101         | 450    |

Query

```sql
SELECT
Customers.Customer_Name,
Orders.Amount
FROM Customers
LEFT JOIN Orders
ON Customers.Customer_ID = Orders.Customer_ID;
```

Output

| Customer | Amount |
| -------- | ------ |
| Aman     | 800    |
| Aman     | 450    |
| Priya    | 1200   |
| Rahul    | NULL   |
| Rohit    | NULL   |

Rahul and Rohit have never placed an order.

Instead of removing them, SQL keeps them and fills the missing values with **NULL**.

---

## When Do Analysts Use LEFT JOIN?

LEFT JOIN is one of the most frequently used joins in Data Analytics.

Example business questions:

- Which customers have never placed an order?
- Which employees have not completed training?
- Which students have not submitted the assignment?
- Which products have never been sold?

In all these cases, we want **every record from the primary table**, even if matching data does not exist.

---

# RIGHT JOIN

A RIGHT JOIN works exactly like a LEFT JOIN, but in reverse.

Instead of keeping every row from the left table, it keeps every row from the right table.

---

## One-Line Definition

A RIGHT JOIN returns every row from the right table and only the matching rows from the left table.

---

## Example

```sql
SELECT
Customers.Customer_Name,
Orders.Amount
FROM Customers
RIGHT JOIN Orders
ON Customers.Customer_ID = Orders.Customer_ID;
```

In practice, RIGHT JOIN is used much less frequently because developers usually rewrite the query as a LEFT JOIN by swapping the table order.

---

# FULL OUTER JOIN

A FULL OUTER JOIN returns every record from both tables.

Matching rows are combined.

Unmatched rows appear with NULL values wherever data is missing.

---

## Note

MySQL does **not** support FULL OUTER JOIN directly.

It is usually simulated using a combination of:

- LEFT JOIN
- UNION
- RIGHT JOIN

For now, simply understand its purpose.

---

# Choosing the Correct JOIN

| Business Requirement            | JOIN            |
| ------------------------------- | --------------- |
| Only matching records           | INNER JOIN      |
| Keep every row from left table  | LEFT JOIN       |
| Keep every row from right table | RIGHT JOIN      |
| Keep every row from both tables | FULL OUTER JOIN |

---

# Multi-Table JOINs

Real business databases often contain dozens or even hundreds of tables.

A single business report may require data from several tables.

For example,

- Orders
- Customers
- Products
- Employees
- Payments

All of these tables can be joined together.

---

## Example

```sql
SELECT
Customers.Customer_Name,
Products.Product_Name,
Orders.Amount
FROM Orders

INNER JOIN Customers
ON Orders.Customer_ID = Customers.Customer_ID

INNER JOIN Products
ON Orders.Product_ID = Products.Product_ID;
```

Every JOIN simply adds another table to the query.

As long as each JOIN uses the correct key, SQL can combine information from many tables.

---

# Important Rule

A JOIN should always use columns that logically represent the same entity.

Examples include:

- Customer_ID
- Employee_ID
- Product_ID
- Order_ID

These are called **Primary Keys** and **Foreign Keys**.

Matching unrelated columns may produce completely incorrect results.

---

# WHERE vs HAVING

Students often confuse these two clauses because both are used for filtering.

However, they operate at different stages of query execution.

---

## One-Line Definition

- **WHERE filters individual rows before grouping.**
- **HAVING filters groups after aggregation.**

---

## Real-Life Analogy

Imagine organizing a cricket tournament.

First, players are checked at the entrance.

Anyone without a valid registration is stopped immediately.

This is similar to **WHERE**.

Now imagine the tournament has already finished.

The organizers decide to award only teams that scored more than 500 runs.

This decision is based on the **group's total performance**, not individual players.

That is similar to **HAVING**.

---

# WHERE Example

Orders

| Customer | Amount |
| -------- | ------ |
| Aman     | 800    |
| Aman     | 700    |
| Priya    | 1200   |
| Rahul    | 500    |

Query

```sql
SELECT *
FROM Orders
WHERE Amount > 700;
```

Output

| Customer | Amount |
| -------- | ------ |
| Aman     | 800    |
| Priya    | 1200   |

Each row is checked individually.

Rows failing the condition are removed before any grouping occurs.

---

# GROUP BY

Before understanding HAVING, we first need GROUP BY.

GROUP BY combines rows having the same value into a single group.

Instead of analyzing individual records, SQL now analyzes each group.

---

## Example

```sql
SELECT
Customer,
SUM(Amount)
FROM Orders
GROUP BY Customer;
```

Output

| Customer | Total Sales |
| -------- | ----------- |
| Aman     | 1500        |
| Priya    | 1200        |
| Rahul    | 500         |

Notice that SQL merged both orders placed by Aman into one group.

GROUP BY changes the level of analysis from **rows** to **groups**.

---

# HAVING Example

Suppose the manager asks,

> "Show only customers whose total purchases exceed ₹1,000."

We cannot use WHERE because the total purchase value does not exist until after grouping.

Instead, we use HAVING.

```sql
SELECT
Customer,
SUM(Amount) AS Total_Sales
FROM Orders
GROUP BY Customer
HAVING SUM(Amount) > 1000;
```

Output

| Customer | Total Sales |
| -------- | ----------- |
| Aman     | 1500        |
| Priya    | 1200        |

Rahul is excluded because his total sales are only ₹500.

---

# Easy Way to Remember

Ask yourself one simple question:

**Am I filtering individual rows or grouped results?**

If the answer is:

- Individual rows → `WHERE`
- Aggregated groups → `HAVING`

This simple rule solves almost every confusion between these two clauses.

# Subqueries — A Query Inside Another Query

As your SQL skills grow, you'll encounter business questions that cannot be answered using a single query alone.

Sometimes, you first need to calculate one result and then use that result inside another query.

This is exactly what a **subquery** does.

---

## One-Line Definition

A **Subquery** is a complete SQL query written inside another SQL query. The result of the inner query is used by the outer query.

---

## Real-Life Analogy

Imagine your manager asks,

> "Find all employees earning more than the company's average salary."

Before identifying those employees, you first need to know:

**What is the average salary?**

This itself requires another SQL query.

Once the average salary is calculated, you compare every employee against it.

The first query becomes the **inner query**, while the second becomes the **outer query**.

---

# Example Dataset

Employees

| Employee | Salary |
| -------- | ------ |
| Aman     | 50000  |
| Priya    | 70000  |
| Rahul    | 45000  |
| Sneha    | 90000  |

---

## Step 1

Find the average salary.

```sql
SELECT AVG(Salary)
FROM Employees;
```

Output

```
63750
```

---

## Step 2

Instead of manually writing 63750, SQL can calculate it automatically.

```sql
SELECT Employee,
Salary
FROM Employees
WHERE Salary >
(
SELECT AVG(Salary)
FROM Employees
);
```

Output

| Employee | Salary |
| -------- | ------ |
| Priya    | 70000  |
| Sneha    | 90000  |

The inner query runs first.

Its output becomes the input for the outer query.

---

# Types of Subqueries

Although subqueries can appear in different places, beginners should know the three most common forms.

---

## 1. Subquery inside WHERE

Used when the outer query needs a calculated value for filtering.

Example

```sql
SELECT *
FROM Orders
WHERE Amount >
(
SELECT AVG(Amount)
FROM Orders
);
```

---

## 2. Subquery inside FROM

Sometimes the result of one query becomes a temporary table.

```sql
SELECT *
FROM
(
SELECT
Customer,
SUM(Amount) AS Total_Sales
FROM Orders
GROUP BY Customer
) AS Sales_Table;
```

Here, the grouped result behaves like a normal table.

---

## 3. Subquery inside SELECT

A subquery can even create an additional column.

```sql
SELECT
Customer,
Amount,
(
SELECT AVG(Amount)
FROM Orders
) AS Average_Order
FROM Orders;
```

Every row now also displays the average order amount.

---

# When Should You Use a Subquery?

Typical business questions include:

- Orders above average sales
- Employees earning above average salary
- Customers with maximum purchases
- Products costing more than category average

Whenever one query depends on the result of another, think about using a **Subquery**.

---

# Analytical SQL Patterns

Professional SQL developers rarely write every query from scratch.

Instead, they recognize common patterns that solve recurring business problems.

Learning these patterns helps you write SQL faster and more confidently.

---

# Pattern 1 — Top N Records

Business Question

> Which five products generated the highest revenue?

```sql
SELECT
Product_Name,
SUM(Sales) AS Revenue
FROM Orders
GROUP BY Product_Name
ORDER BY Revenue DESC
LIMIT 5;
```

Concepts used

- GROUP BY
- SUM()
- ORDER BY
- LIMIT

---

# Pattern 2 — Date Range Analysis

Business Question

> Show orders placed during the first quarter of 2024.

```sql
SELECT *
FROM Orders
WHERE Order_Date
BETWEEN '2024-01-01'
AND '2024-03-31';
```

The `BETWEEN` operator checks whether a value falls within a specified range.

---

# Pattern 3 — Counting Records

Business Question

> How many customers placed orders?

```sql
SELECT
COUNT(DISTINCT Customer_ID)
FROM Orders;
```

Important Difference

```sql
COUNT(*)
```

Counts all rows.

Whereas

```sql
COUNT(DISTINCT Customer_ID)
```

Counts only unique customers.

---

# Pattern 4 — Missing Data

Business Question

> Which employees have not submitted their documents?

Missing values are represented using **NULL**.

```sql
SELECT *
FROM Employees
WHERE Document IS NULL;
```

To find available values,

```sql
WHERE Document IS NOT NULL;
```

---

# Thinking Like an Analyst

Whenever you receive a business requirement, do not immediately think about SQL syntax.

Instead, ask yourself:

- Am I filtering rows?
- Am I grouping data?
- Do I need multiple tables?
- Do I need sorting?
- Do I need aggregation?
- Do I need another query first?

Once these questions are answered, the SQL query becomes much easier to write.

---

# MySQL Workbench

Writing SQL requires a database management tool.

Throughout this course, we will use **MySQL Workbench**.

---

## One-Line Definition

MySQL Workbench is a graphical application used to connect to MySQL databases, write SQL queries, execute them, and analyze the results.

---

# Why Do We Need MySQL Workbench?

Imagine writing Python code without VS Code or Jupyter Notebook.

Technically possible.

Practically difficult.

Similarly, MySQL Workbench provides a professional environment for writing SQL.

It allows you to

- Connect to databases
- Execute SQL queries
- Browse tables
- View results
- Export datasets
- Save SQL scripts

from a single interface.

---

# Typical Workflow

```text
Open MySQL Workbench

↓

Connect to Database

↓

Write SQL Query

↓

Execute Query

↓

Review Results

↓

Modify Query if Needed

↓

Save Script
```

---

# Common Shortcuts

| Action                  | Shortcut             |
| ----------------------- | -------------------- |
| Execute current query   | Ctrl + Enter         |
| Execute complete script | Ctrl + Shift + Enter |
| Comment line            | Ctrl + /             |
| Format SQL              | Workbench Formatter  |

---

# SQLite vs MySQL

Earlier, we used SQLite while working inside Python.

Now, we are shifting to MySQL Workbench.

The SQL syntax remains almost identical.

The difference lies mainly in the environment.

| SQLite             | MySQL                |
| ------------------ | -------------------- |
| Embedded database  | Database server      |
| Used for learning  | Used in production   |
| Python integration | Standalone Workbench |
| Lightweight        | Enterprise-ready     |

## For learning SQL concepts, both are nearly identical.

# Window Functions — Aggregate Without Losing Individual Rows

As you learned earlier, `GROUP BY` combines multiple rows into a single group.

While this is useful, it has one limitation:

Once rows are grouped, the individual row details are no longer available.

In many real-world scenarios, analysts want to perform calculations while still preserving every row.

This is where **Window Functions** become useful.

---

## One-Line Definition

A **Window Function** performs calculations across a group of related rows while keeping every original row in the output.

Unlike `GROUP BY`, it does **not** collapse rows.

---

## Real-Life Analogy

Imagine checking your bank statement.

Every transaction is shown separately.

However, after each transaction, your updated account balance is also displayed.

Notice something important:

The transactions are **not merged together**.

Instead, each row contains additional calculated information.

That is exactly how a Window Function works.

---

# Example Dataset

| Customer | Order Date | Amount |
| -------- | ---------- | ------ |
| Aman     | 01-Jan     | 500    |
| Aman     | 05-Jan     | 700    |
| Aman     | 09-Jan     | 300    |
| Priya    | 02-Jan     | 800    |
| Priya    | 08-Jan     | 400    |

---

## Running Total

Business Question

> "Show every order along with the customer's running total."

```sql
SELECT
Customer,
Order_Date,
Amount,
SUM(Amount)
OVER
(
PARTITION BY Customer
ORDER BY Order_Date
)
AS Running_Total
FROM Orders;
```

---

### Output

| Customer | Date   | Amount | Running Total |
| -------- | ------ | ------ | ------------- |
| Aman     | 01-Jan | 500    | 500           |
| Aman     | 05-Jan | 700    | 1200          |
| Aman     | 09-Jan | 300    | 1500          |
| Priya    | 02-Jan | 800    | 800           |
| Priya    | 08-Jan | 400    | 1200          |

Notice that every row still exists.

The window function simply adds a new calculated column.

---

# Understanding PARTITION BY

Think of `PARTITION BY` as creating invisible groups.

Instead of physically merging rows, SQL temporarily separates them while performing calculations.

Each customer's running total is calculated independently.

---

# Common Window Functions

| Function       | Purpose                             |
| -------------- | ----------------------------------- |
| ROW_NUMBER()   | Assigns a unique sequence number    |
| RANK()         | Ranks rows, allowing ties           |
| DENSE_RANK()   | Ranks rows without skipping numbers |
| SUM() OVER()   | Running totals                      |
| AVG() OVER()   | Moving averages                     |
| COUNT() OVER() | Running counts                      |

---

## ROW_NUMBER()

Business Question

> "Assign a serial number to every employee."

```sql
SELECT
Employee_Name,
ROW_NUMBER()
OVER
(
ORDER BY Salary DESC
)
AS Row_Number
FROM Employees;
```

Output

| Employee | Row Number |
| -------- | ---------- |
| Sneha    | 1          |
| Priya    | 2          |
| Aman     | 3          |
| Rahul    | 4          |

---

## RANK()

Business Question

> "Rank employees based on salary."

```sql
SELECT
Employee_Name,
Salary,
RANK()
OVER
(
ORDER BY Salary DESC
)
AS Salary_Rank
FROM Employees;
```

If two employees have the same salary, they receive the same rank.

The next rank is skipped.

Example

```
1
2
2
4
```

---

## DENSE_RANK()

`DENSE_RANK()` is similar to `RANK()`.

However, rank numbers are **not skipped**.

Example

```
1
2
2
3
```

This is often preferred for business reporting.

---

# Business Applications of Window Functions

Window Functions are widely used for:

- Running sales totals
- Employee rankings
- Leaderboards
- Monthly revenue tracking
- Customer lifetime value
- Moving averages
- Trend analysis

Most dashboards and BI reports use Window Functions extensively.

---

# Common Table Expressions (CTEs)

As SQL queries become larger, they become difficult to read.

Instead of writing one extremely long query, SQL allows us to divide it into logical steps.

These steps are called **Common Table Expressions (CTEs).**

---

## One-Line Definition

A Common Table Expression (CTE) is a temporary named result set that exists only during the execution of a SQL query.

---

## Why Use CTEs?

Imagine solving a mathematics problem.

Instead of performing every calculation in one line, you solve it step by step.

Similarly, CTEs divide SQL queries into smaller, readable sections.

This improves readability, debugging, and maintenance.

---

## Syntax

```sql
WITH Sales AS
(
SELECT
Customer,
SUM(Amount) AS Total_Sales
FROM Orders
GROUP BY Customer
)

SELECT *
FROM Sales;
```

Here,

`Sales`

acts like a temporary table.

It exists only while the query executes.

---

# Example

Business Question

> "Show customers whose total purchases exceed ₹2,000."

```sql
WITH CustomerSales AS
(
SELECT
Customer,
SUM(Amount) AS Total
FROM Orders
GROUP BY Customer
)

SELECT *
FROM CustomerSales
WHERE Total > 2000;
```

Notice how much easier this query is to understand compared to using multiple nested subqueries.

---

# When Should You Use a CTE?

Use a CTE when:

- A query has multiple logical steps.
- The same calculation is reused several times.
- Readability is important.
- Multiple developers work on the same SQL script.

---

# Choosing Between Subqueries and CTEs

| Situation                       | Recommended Approach |
| ------------------------------- | -------------------- |
| Simple calculation              | Subquery             |
| Large query with multiple steps | CTE                  |
| Reusable intermediate result    | CTE                  |
| Single comparison               | Subquery             |

---

# SQL Analyst Cheat Sheet

| Business Requirement    | SQL Feature           |
| ----------------------- | --------------------- |
| Retrieve columns        | SELECT                |
| Choose table            | FROM                  |
| Filter rows             | WHERE                 |
| Combine tables          | JOIN                  |
| Create groups           | GROUP BY              |
| Filter groups           | HAVING                |
| Sort output             | ORDER BY              |
| Limit records           | LIMIT                 |
| Aggregate calculations  | SUM(), AVG(), COUNT() |
| Running calculations    | Window Functions      |
| Temporary named queries | CTEs                  |

---

# How Analysts Think

A good SQL analyst does not start by writing code.

Instead, they first understand the business question.

Then they identify:

- Which table contains the required data?
- Is filtering required?
- Is grouping required?
- Are multiple tables involved?
- Is aggregation required?
- Is ranking required?
- Should a Window Function or CTE be used?

Only after answering these questions do they begin writing SQL.

Business thinking always comes before SQL syntax.

---

# Key Takeaways

- SQL retrieves information stored inside relational databases.
- Every SQL query follows a fixed clause order.
- WHERE filters individual rows.
- HAVING filters grouped results.
- JOINs combine information from multiple tables.
- Subqueries solve problems that depend on another query.
- Analytical SQL patterns help answer common business questions efficiently.
- MySQL Workbench provides a professional environment for writing and executing SQL.
- Window Functions perform calculations without collapsing rows.
- CTEs make complex SQL queries easier to read and maintain.

---

# Mental Model

Think of SQL as asking questions to a database.

Every SQL query follows the same cycle:

```
Business Question

↓

Identify Required Tables

↓

Retrieve Data

↓

Filter

↓

Combine Tables

↓

Group

↓

Aggregate

↓

Analyze

↓

Business Insight
```

SQL is not just a programming language.

It is the language used to communicate with data.

The better your questions, the better your answers.

---

# Practice Exercises

## 1. Pattern Recognition

Identify the purpose of each clause in the following query:

```sql
SELECT Customer,
SUM(Amount)
FROM Orders
WHERE Order_Date >= '2024-01-01'
GROUP BY Customer
HAVING SUM(Amount) > 5000
ORDER BY SUM(Amount) DESC
LIMIT 10;
```

---

## 2. Concept Detective

A classmate writes:

```sql
SELECT Customer,
SUM(Amount)
FROM Orders
WHERE SUM(Amount) > 1000
GROUP BY Customer;
```

Explain why this query is incorrect.

Rewrite it using the correct SQL clause.

---

## 3. Real-Life Application

For each business question below, identify the SQL concepts required.

- Top 10 customers by revenue
- Employees without managers
- Products selling above average
- Running monthly revenue
- Customer purchase ranking

---

## 4. Spot the Error

A LEFT JOIN returns several NULL values.

List two possible reasons before concluding that the JOIN is incorrect.

---

## 5. Planning Ahead

A company stores data in the following tables:

- Customers
- Orders
- Products
- Payments

Write the sequence of SQL operations required to answer:

> "Find the top five cities by revenue during the last quarter, considering only completed orders."

Mention every SQL clause you would use in the correct order.

---

# Before the Next Session

Before moving ahead, ensure that you can confidently:

✔ Write a basic SELECT query.

✔ Filter data using WHERE.

✔ Use GROUP BY and HAVING correctly.

✔ Join multiple tables.

✔ Read and write simple subqueries.

✔ Execute SQL queries inside MySQL Workbench.

✔ Understand when to use Window Functions and CTEs.

These concepts form the foundation for every advanced SQL topic you will learn later.

---

> **You're Done!**
>
> You now understand how professional analysts retrieve, combine, filter, summarize, and analyze data using SQL. These skills will be used throughout the remainder of the Data Analytics program and are essential for real-world business reporting and data-driven decision making.
