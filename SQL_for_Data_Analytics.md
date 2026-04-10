# SQL for Data Analytics — Complete Student Guide

> **Who this is for:** Beginners to intermediate learners who want to use SQL to explore, transform, and analyze data professionally.
> **What you need:** Any SQL environment — PostgreSQL, MySQL, SQLite, BigQuery, Snowflake, or an online playground like [DB Fiddle](https://www.db-fiddle.com/) or [SQLiteOnline](https://sqliteonline.com/).

---

## Table of Contents

1. [What is SQL and Why Does It Matter?](#1-what-is-sql-and-why-does-it-matter)
2. [Database Basics](#2-database-basics)
3. [Your First Queries — SELECT](#3-your-first-queries--select)
4. [Filtering Data — WHERE](#4-filtering-data--where)
5. [Sorting and Limiting Results](#5-sorting-and-limiting-results)
6. [Aggregate Functions](#6-aggregate-functions)
7. [Grouping Data — GROUP BY & HAVING](#7-grouping-data--group-by--having)
8. [Joining Tables](#8-joining-tables)
9. [Subqueries](#9-subqueries)
10. [Common Table Expressions (CTEs)](#10-common-table-expressions-ctes)
11. [Window Functions](#11-window-functions)
12. [String Functions](#12-string-functions)
13. [Date and Time Functions](#13-date-and-time-functions)
14. [Conditional Logic — CASE WHEN](#14-conditional-logic--case-when)
15. [NULL Handling](#15-null-handling)
16. [Data Types and Casting](#16-data-types-and-casting)
17. [Creating and Modifying Tables](#17-creating-and-modifying-tables)
18. [Indexes and Performance](#18-indexes-and-performance)
19. [Views](#19-views)
20. [Analytical Patterns and Real-World Recipes](#20-analytical-patterns-and-real-world-recipes)
21. [Common Mistakes to Avoid](#21-common-mistakes-to-avoid)
22. [Practice Exercises](#22-practice-exercises)
23. [Quick Reference Cheat Sheet](#23-quick-reference-cheat-sheet)

---

## 1. What is SQL and Why Does It Matter?

**SQL** (Structured Query Language, pronounced "sequel" or "S-Q-L") is the standard language for interacting with relational databases. It lets you:

- **Retrieve** data from massive datasets in seconds
- **Transform** raw data into meaningful summaries
- **Combine** information from multiple tables
- **Answer business questions** like "Which product had the highest revenue last quarter?"

### SQL in the Data Analytics Stack

```
Raw Data → Database (SQL) → Analysis → Dashboard / Report
```

SQL sits at the heart of almost every analytics workflow — even when you use Python, R, or BI tools, SQL is running underneath.

### SQL Dialects

All dialects share the same core syntax, but differ in small ways:

| Dialect | Used In |
|---|---|
| PostgreSQL | Open-source, very feature-rich |
| MySQL / MariaDB | Web applications, LAMP stack |
| SQLite | Embedded, local files |
| T-SQL | Microsoft SQL Server |
| BigQuery SQL | Google Cloud analytics |
| Snowflake SQL | Cloud data warehouses |

> **Tip:** Learn standard SQL first. Dialect differences are minor and easy to pick up later.

---

## 2. Database Basics

### Relational Database Concepts

A **relational database** stores data in **tables** (also called *relations*). Each table has:

- **Columns** (fields/attributes) — the properties, e.g., `customer_name`, `order_date`
- **Rows** (records/tuples) — individual entries, e.g., one customer or one order
- **Primary Key** — a unique identifier for each row (e.g., `customer_id`)
- **Foreign Key** — a column that references a primary key in another table

### Sample Schema Used in This Guide

We'll use a simple e-commerce database throughout:

```
customers         orders              products          order_items
----------        ----------          ----------        ----------
customer_id (PK)  order_id (PK)       product_id (PK)   item_id (PK)
first_name        customer_id (FK)    product_name      order_id (FK)
last_name         order_date          category          product_id (FK)
email             status              price             quantity
city              total_amount        stock_qty         unit_price
signup_date
```

---

## 3. Your First Queries — SELECT

The `SELECT` statement is the foundation of all data retrieval.

### Basic Syntax

```sql
SELECT column1, column2
FROM table_name;
```

### Select All Columns

```sql
SELECT *
FROM customers;
```

> **Warning:** `SELECT *` is handy for exploration but avoid it in production — it's slow and fragile.

### Select Specific Columns

```sql
SELECT first_name, last_name, email
FROM customers;
```

### Column Aliases — AS

Rename columns in your output without changing the actual table:

```sql
SELECT
    first_name        AS "First Name",
    last_name         AS "Last Name",
    signup_date       AS "Member Since"
FROM customers;
```

### Computed Columns

You can create new columns on the fly with expressions:

```sql
SELECT
    product_name,
    price,
    price * 0.9    AS discounted_price,
    price * 0.18   AS gst_amount
FROM products;
```

### Removing Duplicates — DISTINCT

```sql
-- How many unique cities are our customers from?
SELECT DISTINCT city
FROM customers;

-- Unique combinations
SELECT DISTINCT category, city
FROM products, customers;
```

---

## 4. Filtering Data — WHERE

The `WHERE` clause filters rows before they are returned.

### Comparison Operators

```sql
SELECT * FROM products WHERE price > 500;
SELECT * FROM orders  WHERE status = 'delivered';
SELECT * FROM orders  WHERE total_amount != 0;
SELECT * FROM products WHERE price >= 100 AND price <= 999;
```

| Operator | Meaning |
|---|---|
| `=` | Equal |
| `!=` or `<>` | Not equal |
| `>` | Greater than |
| `<` | Less than |
| `>=` | Greater than or equal |
| `<=` | Less than or equal |

### Logical Operators — AND, OR, NOT

```sql
-- Orders that are pending AND above ₹1000
SELECT * FROM orders
WHERE status = 'pending' AND total_amount > 1000;

-- Customers from Mumbai or Delhi
SELECT * FROM customers
WHERE city = 'Mumbai' OR city = 'Delhi';

-- Products that are NOT in the 'Electronics' category
SELECT * FROM products
WHERE NOT category = 'Electronics';
```

> **Rule:** `AND` is evaluated before `OR`. Use parentheses to make logic explicit:
> ```sql
> WHERE (city = 'Mumbai' OR city = 'Delhi') AND signup_date > '2023-01-01'
> ```

### BETWEEN

```sql
-- Products priced between 200 and 800 (inclusive)
SELECT * FROM products
WHERE price BETWEEN 200 AND 800;

-- Orders placed in Q1 2024
SELECT * FROM orders
WHERE order_date BETWEEN '2024-01-01' AND '2024-03-31';
```

### IN

```sql
-- Customers in specific cities
SELECT * FROM customers
WHERE city IN ('Mumbai', 'Delhi', 'Bangalore', 'Chennai');

-- Orders with specific statuses
SELECT * FROM orders
WHERE status IN ('pending', 'processing');
```

### LIKE — Pattern Matching

```sql
-- Names starting with 'A'
SELECT * FROM customers WHERE first_name LIKE 'A%';

-- Email addresses from Gmail
SELECT * FROM customers WHERE email LIKE '%@gmail.com';

-- Names with exactly 5 characters
SELECT * FROM customers WHERE first_name LIKE '_____';

-- Names containing 'kumar' anywhere
SELECT * FROM customers WHERE last_name LIKE '%kumar%';
```

| Wildcard | Meaning |
|---|---|
| `%` | Any sequence of characters (including none) |
| `_` | Exactly one character |

### IS NULL / IS NOT NULL

```sql
-- Orders without a delivery date
SELECT * FROM orders WHERE delivery_date IS NULL;

-- Customers who have provided a phone number
SELECT * FROM customers WHERE phone IS NOT NULL;
```

---

## 5. Sorting and Limiting Results

### ORDER BY

```sql
-- Most expensive products first
SELECT product_name, price
FROM products
ORDER BY price DESC;

-- Alphabetical order
SELECT first_name, last_name
FROM customers
ORDER BY last_name ASC, first_name ASC;
```

- `ASC` = ascending (default, low → high, A → Z)
- `DESC` = descending (high → low, Z → A)

### LIMIT / TOP / FETCH

```sql
-- PostgreSQL / MySQL / SQLite
SELECT * FROM products
ORDER BY price DESC
LIMIT 10;

-- SQL Server
SELECT TOP 10 * FROM products
ORDER BY price DESC;

-- Standard SQL (works in most modern databases)
SELECT * FROM products
ORDER BY price DESC
FETCH FIRST 10 ROWS ONLY;
```

### OFFSET — Pagination

```sql
-- Page 2 of results (rows 11-20)
SELECT * FROM products
ORDER BY product_id
LIMIT 10 OFFSET 10;
```

---

## 6. Aggregate Functions

Aggregate functions collapse multiple rows into a single value.

| Function | Description |
|---|---|
| `COUNT()` | Number of rows |
| `SUM()` | Total of a numeric column |
| `AVG()` | Mean value |
| `MIN()` | Smallest value |
| `MAX()` | Largest value |

### Examples

```sql
-- Total number of customers
SELECT COUNT(*) AS total_customers FROM customers;

-- Count non-null email addresses
SELECT COUNT(email) AS customers_with_email FROM customers;

-- Total revenue
SELECT SUM(total_amount) AS total_revenue FROM orders;

-- Average order value
SELECT AVG(total_amount) AS avg_order_value FROM orders;

-- Cheapest and most expensive product
SELECT
    MIN(price) AS cheapest,
    MAX(price) AS most_expensive
FROM products;
```

### COUNT(*) vs COUNT(column)

```sql
-- COUNT(*) counts all rows including NULLs
SELECT COUNT(*) FROM customers;        -- returns 500

-- COUNT(column) skips NULL values
SELECT COUNT(phone) FROM customers;    -- returns 423 (77 have no phone)
```

### DISTINCT with Aggregates

```sql
-- How many unique cities do our customers come from?
SELECT COUNT(DISTINCT city) AS unique_cities FROM customers;
```

---

## 7. Grouping Data — GROUP BY & HAVING

### GROUP BY

`GROUP BY` splits rows into groups and applies aggregate functions to each group.

```sql
-- Total revenue by order status
SELECT
    status,
    COUNT(*)            AS order_count,
    SUM(total_amount)   AS total_revenue
FROM orders
GROUP BY status;
```

```sql
-- Customer count per city
SELECT
    city,
    COUNT(*) AS num_customers
FROM customers
GROUP BY city
ORDER BY num_customers DESC;
```

```sql
-- Average product price per category
SELECT
    category,
    COUNT(*)        AS product_count,
    AVG(price)      AS avg_price,
    MIN(price)      AS min_price,
    MAX(price)      AS max_price
FROM products
GROUP BY category;
```

> **Rule:** Every column in `SELECT` that is NOT inside an aggregate function MUST appear in `GROUP BY`.

### HAVING — Filtering Groups

`WHERE` filters rows. `HAVING` filters groups (after aggregation).

```sql
-- Cities with more than 50 customers
SELECT
    city,
    COUNT(*) AS num_customers
FROM customers
GROUP BY city
HAVING COUNT(*) > 50
ORDER BY num_customers DESC;
```

```sql
-- Categories where average price exceeds 500
SELECT
    category,
    AVG(price) AS avg_price
FROM products
GROUP BY category
HAVING AVG(price) > 500;
```

### WHERE vs HAVING

```sql
-- WHERE filters raw rows BEFORE grouping
-- HAVING filters groups AFTER aggregation

SELECT
    category,
    AVG(price) AS avg_price
FROM products
WHERE stock_qty > 0          -- filters out out-of-stock products first
GROUP BY category
HAVING AVG(price) > 300;     -- then filters categories by their average
```

### Query Execution Order

Understanding this prevents many errors:

```
1. FROM       — which table(s)?
2. JOIN       — combine tables
3. WHERE      — filter rows
4. GROUP BY   — create groups
5. HAVING     — filter groups
6. SELECT     — compute output columns
7. DISTINCT   — remove duplicates
8. ORDER BY   — sort
9. LIMIT      — restrict rows
```

---

## 8. Joining Tables

Joins combine rows from two or more tables based on a related column.

### INNER JOIN

Returns only rows that have a match in **both** tables.

```sql
SELECT
    o.order_id,
    c.first_name,
    c.last_name,
    o.order_date,
    o.total_amount
FROM orders o
INNER JOIN customers c ON o.customer_id = c.customer_id;
```

### LEFT JOIN (LEFT OUTER JOIN)

Returns **all rows from the left table**, and matching rows from the right. Non-matching right rows show NULL.

```sql
-- All customers, with their orders (NULL if no orders)
SELECT
    c.customer_id,
    c.first_name,
    c.last_name,
    COUNT(o.order_id) AS total_orders
FROM customers c
LEFT JOIN orders o ON c.customer_id = o.customer_id
GROUP BY c.customer_id, c.first_name, c.last_name;
```

```sql
-- Find customers who have NEVER placed an order
SELECT c.customer_id, c.first_name, c.email
FROM customers c
LEFT JOIN orders o ON c.customer_id = o.customer_id
WHERE o.order_id IS NULL;
```

### RIGHT JOIN (RIGHT OUTER JOIN)

Returns **all rows from the right table**. Less commonly used — you can always rewrite it as a LEFT JOIN by swapping the tables.

```sql
SELECT c.first_name, o.order_id
FROM orders o
RIGHT JOIN customers c ON o.customer_id = c.customer_id;
```

### FULL OUTER JOIN

Returns **all rows from both tables**, with NULLs where there is no match.

```sql
SELECT c.customer_id, o.order_id
FROM customers c
FULL OUTER JOIN orders o ON c.customer_id = o.customer_id;
```

### CROSS JOIN

Returns every combination of rows from both tables (cartesian product). Use with care — 1000 × 1000 = 1,000,000 rows!

```sql
-- All possible product-category combinations
SELECT p.product_name, c.category_name
FROM products p
CROSS JOIN categories c;
```

### Joining Multiple Tables

```sql
SELECT
    c.first_name,
    c.last_name,
    o.order_date,
    p.product_name,
    oi.quantity,
    oi.unit_price,
    (oi.quantity * oi.unit_price) AS line_total
FROM customers c
INNER JOIN orders o      ON c.customer_id = o.customer_id
INNER JOIN order_items oi ON o.order_id   = oi.order_id
INNER JOIN products p    ON oi.product_id = p.product_id
WHERE o.order_date >= '2024-01-01'
ORDER BY o.order_date DESC;
```

### Self Join

A table joined to itself — useful for hierarchical data.

```sql
-- Employee and their manager (both in same 'employees' table)
SELECT
    e.name       AS employee,
    m.name       AS manager
FROM employees e
LEFT JOIN employees m ON e.manager_id = m.employee_id;
```

### Join Visual Summary

```
Table A    Table B
-------    -------
  1          1   ← INNER JOIN: rows 1
  2          3   ← LEFT JOIN:  rows 1, 2 (2 has NULL for B)
  3              ← RIGHT JOIN: rows 1, 3 (3 has NULL for A)
             4   ← FULL JOIN:  rows 1, 2, 3, 4
```

---

## 9. Subqueries

A subquery is a query nested inside another query.

### Subquery in WHERE

```sql
-- Customers who placed an order above average order value
SELECT first_name, last_name
FROM customers
WHERE customer_id IN (
    SELECT customer_id
    FROM orders
    WHERE total_amount > (SELECT AVG(total_amount) FROM orders)
);
```

### Subquery in FROM (Derived Table)

```sql
-- Average of per-customer totals
SELECT AVG(customer_total) AS avg_customer_spend
FROM (
    SELECT customer_id, SUM(total_amount) AS customer_total
    FROM orders
    GROUP BY customer_id
) AS customer_summary;
```

### Subquery in SELECT (Scalar Subquery)

```sql
-- Each order's amount vs. overall average
SELECT
    order_id,
    total_amount,
    (SELECT AVG(total_amount) FROM orders) AS overall_avg,
    total_amount - (SELECT AVG(total_amount) FROM orders) AS diff_from_avg
FROM orders;
```

### Correlated Subquery

The inner query references the outer query — runs once per outer row.

```sql
-- Most recent order date for each customer
SELECT
    c.customer_id,
    c.first_name,
    (SELECT MAX(o.order_date)
     FROM orders o
     WHERE o.customer_id = c.customer_id) AS last_order_date
FROM customers c;
```

### EXISTS / NOT EXISTS

```sql
-- Customers who have at least one order
SELECT first_name, last_name
FROM customers c
WHERE EXISTS (
    SELECT 1 FROM orders o WHERE o.customer_id = c.customer_id
);

-- Products that have never been ordered
SELECT product_name FROM products p
WHERE NOT EXISTS (
    SELECT 1 FROM order_items oi WHERE oi.product_id = p.product_id
);
```

---

## 10. Common Table Expressions (CTEs)

CTEs (introduced with `WITH`) make complex queries readable by naming intermediate result sets.

### Basic CTE

```sql
WITH high_value_orders AS (
    SELECT customer_id, order_id, total_amount
    FROM orders
    WHERE total_amount > 5000
)
SELECT
    c.first_name,
    c.last_name,
    h.total_amount
FROM high_value_orders h
INNER JOIN customers c ON h.customer_id = c.customer_id;
```

### Multiple CTEs

```sql
WITH
    order_summary AS (
        SELECT
            customer_id,
            COUNT(*)          AS total_orders,
            SUM(total_amount) AS lifetime_value
        FROM orders
        GROUP BY customer_id
    ),
    top_customers AS (
        SELECT customer_id
        FROM order_summary
        WHERE lifetime_value > 10000
    )
SELECT
    c.first_name,
    c.last_name,
    os.total_orders,
    os.lifetime_value
FROM customers c
INNER JOIN order_summary os   ON c.customer_id = os.customer_id
INNER JOIN top_customers tc   ON c.customer_id = tc.customer_id
ORDER BY os.lifetime_value DESC;
```

### Recursive CTE

Used for hierarchical data (org charts, category trees).

```sql
WITH RECURSIVE org_chart AS (
    -- Base case: top-level employees (no manager)
    SELECT employee_id, name, manager_id, 0 AS level
    FROM employees
    WHERE manager_id IS NULL

    UNION ALL

    -- Recursive case: employees with managers
    SELECT e.employee_id, e.name, e.manager_id, oc.level + 1
    FROM employees e
    INNER JOIN org_chart oc ON e.manager_id = oc.employee_id
)
SELECT level, name
FROM org_chart
ORDER BY level, name;
```

> **CTE vs Subquery:** CTEs are more readable, can be referenced multiple times, and support recursion. Prefer CTEs for anything beyond a simple one-liner.

---

## 11. Window Functions

Window functions perform calculations across a set of rows **related to the current row**, without collapsing them into a single output row. They are one of the most powerful tools for analytics.

### Syntax

```sql
function_name() OVER (
    PARTITION BY column   -- optional: groups like GROUP BY
    ORDER BY column       -- optional: defines row order within partition
    ROWS/RANGE ...        -- optional: frame specification
)
```

### ROW_NUMBER, RANK, DENSE_RANK

```sql
SELECT
    customer_id,
    order_id,
    total_amount,
    ROW_NUMBER() OVER (ORDER BY total_amount DESC)                         AS row_num,
    RANK()       OVER (ORDER BY total_amount DESC)                         AS rank,
    DENSE_RANK() OVER (ORDER BY total_amount DESC)                         AS dense_rank
FROM orders;
```

| Function | Behaviour for ties |
|---|---|
| `ROW_NUMBER()` | Always unique — ties get consecutive numbers |
| `RANK()` | Tied rows share the same rank; next rank skips (1,1,3) |
| `DENSE_RANK()` | Tied rows share the same rank; no skipping (1,1,2) |

### PARTITION BY — Rank Within Groups

```sql
-- Top 3 products by revenue within each category
SELECT *
FROM (
    SELECT
        category,
        product_name,
        SUM(quantity * unit_price) AS revenue,
        RANK() OVER (PARTITION BY category ORDER BY SUM(quantity * unit_price) DESC) AS rnk
    FROM products p
    JOIN order_items oi ON p.product_id = oi.product_id
    GROUP BY category, product_name
) ranked
WHERE rnk <= 3;
```

### Running Totals — SUM() OVER

```sql
SELECT
    order_date,
    total_amount,
    SUM(total_amount) OVER (ORDER BY order_date)  AS running_total,
    AVG(total_amount) OVER (ORDER BY order_date
        ROWS BETWEEN 6 PRECEDING AND CURRENT ROW) AS rolling_7day_avg
FROM orders
ORDER BY order_date;
```

### LAG and LEAD — Access Adjacent Rows

```sql
-- Month-over-month revenue change
SELECT
    DATE_TRUNC('month', order_date) AS month,
    SUM(total_amount)               AS monthly_revenue,
    LAG(SUM(total_amount)) OVER (ORDER BY DATE_TRUNC('month', order_date))
                                    AS prev_month_revenue,
    SUM(total_amount) -
        LAG(SUM(total_amount)) OVER (ORDER BY DATE_TRUNC('month', order_date))
                                    AS revenue_change
FROM orders
GROUP BY DATE_TRUNC('month', order_date)
ORDER BY month;
```

### FIRST_VALUE, LAST_VALUE, NTH_VALUE

```sql
SELECT
    customer_id,
    order_id,
    order_date,
    total_amount,
    FIRST_VALUE(total_amount) OVER (
        PARTITION BY customer_id ORDER BY order_date
    ) AS first_order_amount
FROM orders;
```

### NTILE — Divide into Buckets

```sql
-- Divide customers into 4 spending quartiles
SELECT
    customer_id,
    SUM(total_amount) AS total_spend,
    NTILE(4) OVER (ORDER BY SUM(total_amount)) AS quartile
FROM orders
GROUP BY customer_id;
```

### PERCENT_RANK and CUME_DIST

```sql
SELECT
    product_name,
    price,
    PERCENT_RANK() OVER (ORDER BY price) AS percentile,
    CUME_DIST()    OVER (ORDER BY price) AS cumulative_dist
FROM products;
```

---

## 12. String Functions

### Common String Functions

```sql
-- Length of a string
SELECT LENGTH('Hello World');        -- 11

-- Upper and lower case
SELECT UPPER(first_name) FROM customers;
SELECT LOWER(email) FROM customers;

-- Trim whitespace
SELECT TRIM('  hello  ');            -- 'hello'
SELECT LTRIM('  hello');             -- 'hello'
SELECT RTRIM('hello  ');             -- 'hello'

-- Substring extraction
SELECT SUBSTRING('Hello World', 1, 5);   -- 'Hello'  (start, length)
SELECT LEFT('Hello World', 5);           -- 'Hello'
SELECT RIGHT('Hello World', 5);          -- 'World'

-- Find position of a character
SELECT POSITION('@' IN 'user@example.com');  -- 5
SELECT CHARINDEX('@', 'user@example.com');   -- SQL Server syntax

-- Replace text
SELECT REPLACE('Hello World', 'World', 'SQL');  -- 'Hello SQL'

-- Concatenate strings
SELECT first_name || ' ' || last_name AS full_name FROM customers;       -- PostgreSQL
SELECT CONCAT(first_name, ' ', last_name) AS full_name FROM customers;   -- MySQL/Standard

-- String padding
SELECT LPAD('42', 5, '0');    -- '00042'
SELECT RPAD('hi', 5, '.');    -- 'hi...'

-- Split string
SELECT SPLIT_PART('2024-03-15', '-', 1);   -- '2024'  (PostgreSQL)
```

### Practical String Examples

```sql
-- Extract domain from email
SELECT
    email,
    SUBSTRING(email, POSITION('@' IN email) + 1) AS domain
FROM customers;

-- Standardize phone number format
SELECT REPLACE(REPLACE(REPLACE(phone, '-', ''), ' ', ''), '(', '') AS clean_phone
FROM customers;

-- Full name from first and last
SELECT CONCAT(UPPER(LEFT(first_name, 1)), LOWER(SUBSTRING(first_name, 2)),
              ' ', last_name) AS formatted_name
FROM customers;
```

---

## 13. Date and Time Functions

Dates are critical in analytics. Most date functions are dialect-specific.

### Current Date and Time

```sql
SELECT CURRENT_DATE;          -- today's date
SELECT CURRENT_TIMESTAMP;     -- current date + time
SELECT NOW();                 -- same as CURRENT_TIMESTAMP (PostgreSQL, MySQL)
SELECT GETDATE();             -- SQL Server
```

### Extracting Parts of a Date

```sql
SELECT
    order_date,
    EXTRACT(YEAR  FROM order_date) AS year,
    EXTRACT(MONTH FROM order_date) AS month,
    EXTRACT(DAY   FROM order_date) AS day,
    EXTRACT(DOW   FROM order_date) AS day_of_week    -- 0=Sunday in PostgreSQL
FROM orders;

-- MySQL alternative
SELECT YEAR(order_date), MONTH(order_date), DAY(order_date) FROM orders;
```

### Date Arithmetic

```sql
-- Orders placed in the last 30 days
SELECT * FROM orders
WHERE order_date >= CURRENT_DATE - INTERVAL '30 days';   -- PostgreSQL

-- MySQL
WHERE order_date >= DATE_SUB(CURDATE(), INTERVAL 30 DAY)

-- Days between order and delivery
SELECT
    order_id,
    order_date,
    delivery_date,
    delivery_date - order_date AS days_to_deliver    -- PostgreSQL
FROM orders
WHERE delivery_date IS NOT NULL;
```

### Truncating Dates — DATE_TRUNC

Extremely useful for grouping by time periods:

```sql
-- Monthly revenue
SELECT
    DATE_TRUNC('month', order_date) AS month,
    SUM(total_amount) AS revenue
FROM orders
GROUP BY DATE_TRUNC('month', order_date)
ORDER BY month;

-- Weekly summary
SELECT
    DATE_TRUNC('week', order_date) AS week_start,
    COUNT(*) AS orders
FROM orders
GROUP BY DATE_TRUNC('week', order_date);
```

### Formatting Dates

```sql
-- PostgreSQL
SELECT TO_CHAR(order_date, 'DD Mon YYYY')  FROM orders;   -- '15 Mar 2024'
SELECT TO_CHAR(order_date, 'YYYY-MM')      FROM orders;   -- '2024-03'

-- MySQL
SELECT DATE_FORMAT(order_date, '%d %b %Y') FROM orders;
```

---

## 14. Conditional Logic — CASE WHEN

`CASE WHEN` is SQL's if-then-else.

### Simple CASE

```sql
SELECT
    order_id,
    total_amount,
    CASE
        WHEN total_amount < 500   THEN 'Small'
        WHEN total_amount < 2000  THEN 'Medium'
        WHEN total_amount < 10000 THEN 'Large'
        ELSE 'Enterprise'
    END AS order_size
FROM orders;
```

### CASE in Aggregates — Pivoting Data

```sql
-- Count orders by status in one row
SELECT
    COUNT(*) AS total_orders,
    SUM(CASE WHEN status = 'delivered'  THEN 1 ELSE 0 END) AS delivered,
    SUM(CASE WHEN status = 'pending'    THEN 1 ELSE 0 END) AS pending,
    SUM(CASE WHEN status = 'cancelled'  THEN 1 ELSE 0 END) AS cancelled
FROM orders;
```

```sql
-- Monthly revenue by category (pivot table)
SELECT
    DATE_TRUNC('month', o.order_date) AS month,
    SUM(CASE WHEN p.category = 'Electronics' THEN oi.quantity * oi.unit_price ELSE 0 END) AS electronics,
    SUM(CASE WHEN p.category = 'Clothing'    THEN oi.quantity * oi.unit_price ELSE 0 END) AS clothing,
    SUM(CASE WHEN p.category = 'Books'       THEN oi.quantity * oi.unit_price ELSE 0 END) AS books
FROM orders o
JOIN order_items oi ON o.order_id   = oi.order_id
JOIN products p    ON oi.product_id = p.product_id
GROUP BY DATE_TRUNC('month', o.order_date)
ORDER BY month;
```

### CASE for Bucketing

```sql
SELECT
    CASE
        WHEN EXTRACT(MONTH FROM order_date) IN (3,4,5)   THEN 'Q1 (Mar-May)'
        WHEN EXTRACT(MONTH FROM order_date) IN (6,7,8)   THEN 'Q2 (Jun-Aug)'
        WHEN EXTRACT(MONTH FROM order_date) IN (9,10,11) THEN 'Q3 (Sep-Nov)'
        ELSE                                                   'Q4 (Dec-Feb)'
    END AS quarter,
    SUM(total_amount) AS revenue
FROM orders
GROUP BY 1
ORDER BY 1;
```

---

## 15. NULL Handling

`NULL` means "unknown" or "missing" — it is not zero and not an empty string.

### NULL Rules

```sql
NULL = NULL       -- FALSE (nothing equals NULL)
NULL != NULL      -- FALSE
1 + NULL          -- NULL (any arithmetic with NULL = NULL)
```

### COALESCE — Return First Non-NULL

```sql
-- Use 0 if no phone provided
SELECT
    first_name,
    COALESCE(phone, 'No phone on file') AS contact
FROM customers;
```

```sql
-- Use delivery_date if available, else estimate
SELECT
    order_id,
    COALESCE(actual_delivery_date, estimated_delivery_date, 'Date unknown') AS delivery
FROM orders;
```

### NULLIF — Return NULL If Condition Met

Useful to avoid division by zero:

```sql
-- Safe division
SELECT
    product_name,
    revenue / NULLIF(units_sold, 0) AS avg_unit_price
FROM product_summary;
```

### IFNULL / ISNULL / NVL

```sql
SELECT IFNULL(phone, 'N/A')   FROM customers;    -- MySQL
SELECT ISNULL(phone, 'N/A')   FROM customers;    -- SQL Server
SELECT NVL(phone, 'N/A')      FROM customers;    -- Oracle
-- COALESCE works in all dialects — prefer it
```

---

## 16. Data Types and Casting

### Common Data Types

| Category | Types |
|---|---|
| Integer | `INT`, `BIGINT`, `SMALLINT` |
| Decimal | `DECIMAL(p,s)`, `NUMERIC(p,s)`, `FLOAT`, `REAL` |
| String | `VARCHAR(n)`, `CHAR(n)`, `TEXT` |
| Date/Time | `DATE`, `TIME`, `TIMESTAMP`, `INTERVAL` |
| Boolean | `BOOLEAN` (`TRUE`/`FALSE`) |
| JSON | `JSON`, `JSONB` (PostgreSQL) |

### CAST and :: (Type Conversion)

```sql
-- CAST (standard SQL)
SELECT CAST('2024-03-15' AS DATE);
SELECT CAST(price AS INTEGER) FROM products;
SELECT CAST(total_amount AS VARCHAR) FROM orders;

-- :: shorthand (PostgreSQL)
SELECT '2024-03-15'::DATE;
SELECT price::INTEGER FROM products;

-- TO_NUMBER, TO_DATE, TO_CHAR (Oracle/PostgreSQL)
SELECT TO_DATE('15/03/2024', 'DD/MM/YYYY');
SELECT TO_NUMBER('1,234.56', '9,999.99');
```

### Implicit vs Explicit Casting

```sql
-- Implicit (database does it automatically — can cause errors!)
SELECT '5' + 3;           -- may return 8 or error depending on dialect

-- Explicit (always safe and clear)
SELECT CAST('5' AS INT) + 3;   -- always returns 8
```

---

## 17. Creating and Modifying Tables

### CREATE TABLE

```sql
CREATE TABLE customers (
    customer_id   SERIAL          PRIMARY KEY,     -- auto-increment (PostgreSQL)
    first_name    VARCHAR(50)     NOT NULL,
    last_name     VARCHAR(50)     NOT NULL,
    email         VARCHAR(100)    UNIQUE NOT NULL,
    phone         VARCHAR(20),
    city          VARCHAR(50),
    signup_date   DATE            DEFAULT CURRENT_DATE,
    is_active     BOOLEAN         DEFAULT TRUE
);
```

### Constraints

```sql
-- PRIMARY KEY: unique, not null identifier
-- FOREIGN KEY: enforces referential integrity
-- UNIQUE: no duplicate values allowed
-- NOT NULL: column cannot be empty
-- CHECK: custom condition that must be true

CREATE TABLE orders (
    order_id      SERIAL          PRIMARY KEY,
    customer_id   INT             NOT NULL
                  REFERENCES customers(customer_id) ON DELETE CASCADE,
    order_date    TIMESTAMP       DEFAULT CURRENT_TIMESTAMP,
    status        VARCHAR(20)     CHECK (status IN ('pending','processing','delivered','cancelled')),
    total_amount  DECIMAL(10,2)   CHECK (total_amount >= 0)
);
```

### INSERT

```sql
-- Insert one row
INSERT INTO customers (first_name, last_name, email, city)
VALUES ('Priya', 'Sharma', 'priya@example.com', 'Mumbai');

-- Insert multiple rows
INSERT INTO products (product_name, category, price, stock_qty)
VALUES
    ('Laptop Pro 15',   'Electronics', 75000, 50),
    ('Cotton Kurta',    'Clothing',      899,  200),
    ('Data Science 101','Books',         499,  300);
```

### UPDATE

```sql
-- Always use WHERE with UPDATE or you'll update every row!
UPDATE products
SET price = price * 1.05       -- 5% price increase
WHERE category = 'Electronics';

-- Update multiple columns
UPDATE customers
SET
    city      = 'Pune',
    is_active = TRUE
WHERE customer_id = 42;
```

### DELETE

```sql
-- Delete specific rows
DELETE FROM orders
WHERE status = 'cancelled' AND order_date < '2023-01-01';

-- Delete all rows (dangerous!)
DELETE FROM temp_table;

-- Safer: TRUNCATE (much faster for clearing whole tables)
TRUNCATE TABLE temp_table;
```

### ALTER TABLE

```sql
-- Add a column
ALTER TABLE customers ADD COLUMN age INT;

-- Drop a column
ALTER TABLE customers DROP COLUMN age;

-- Rename a column
ALTER TABLE customers RENAME COLUMN phone TO phone_number;

-- Change column type
ALTER TABLE customers ALTER COLUMN city TYPE VARCHAR(100);

-- Add a constraint
ALTER TABLE products ADD CONSTRAINT chk_price CHECK (price > 0);
```

---

## 18. Indexes and Performance

### What is an Index?

An index is a data structure that speeds up data retrieval, similar to an index in a textbook.

```sql
-- Create an index
CREATE INDEX idx_customers_email ON customers(email);
CREATE INDEX idx_orders_date     ON orders(order_date);

-- Composite index (multiple columns)
CREATE INDEX idx_orders_customer_date ON orders(customer_id, order_date);

-- Unique index
CREATE UNIQUE INDEX idx_products_name ON products(product_name);

-- Drop an index
DROP INDEX idx_customers_email;
```

### When to Index

**Index these columns:**
- Primary keys (automatic in most databases)
- Foreign keys (join columns)
- Columns frequently used in `WHERE` clauses
- Columns used in `ORDER BY`

**Don't over-index:**
- Indexes slow down `INSERT`, `UPDATE`, `DELETE`
- Small tables don't need indexes
- Low-cardinality columns (e.g., boolean, status with 3 values) are poor candidates

### EXPLAIN — Query Execution Plan

```sql
-- See how the database will execute your query
EXPLAIN SELECT * FROM orders WHERE customer_id = 42;

-- More detail (PostgreSQL)
EXPLAIN ANALYZE SELECT * FROM orders WHERE customer_id = 42;
```

---

## 19. Views

A view is a saved query that behaves like a table.

```sql
-- Create a view
CREATE VIEW vw_order_details AS
SELECT
    o.order_id,
    c.first_name || ' ' || c.last_name AS customer_name,
    o.order_date,
    o.status,
    o.total_amount,
    COUNT(oi.item_id) AS item_count
FROM orders o
JOIN customers c   ON o.customer_id  = c.customer_id
JOIN order_items oi ON o.order_id    = oi.order_id
GROUP BY o.order_id, c.first_name, c.last_name, o.order_date, o.status, o.total_amount;

-- Use the view just like a table
SELECT * FROM vw_order_details WHERE status = 'delivered';

-- Drop a view
DROP VIEW vw_order_details;
```

### Materialized Views (PostgreSQL, Oracle, Snowflake)

A materialized view stores the query results physically — much faster to read, but must be refreshed.

```sql
CREATE MATERIALIZED VIEW mv_monthly_revenue AS
SELECT
    DATE_TRUNC('month', order_date) AS month,
    SUM(total_amount) AS revenue
FROM orders
GROUP BY 1;

-- Refresh the materialized view
REFRESH MATERIALIZED VIEW mv_monthly_revenue;
```

---

## 20. Analytical Patterns and Real-World Recipes

### Cohort Analysis — Retention by Signup Month

```sql
WITH cohorts AS (
    SELECT
        customer_id,
        DATE_TRUNC('month', signup_date) AS cohort_month
    FROM customers
),
orders_with_cohort AS (
    SELECT
        o.customer_id,
        c.cohort_month,
        DATE_TRUNC('month', o.order_date) AS order_month,
        EXTRACT(YEAR FROM AGE(DATE_TRUNC('month', o.order_date), c.cohort_month)) * 12 +
        EXTRACT(MONTH FROM AGE(DATE_TRUNC('month', o.order_date), c.cohort_month)) AS months_since_signup
    FROM orders o
    JOIN cohorts c ON o.customer_id = c.customer_id
)
SELECT
    cohort_month,
    months_since_signup,
    COUNT(DISTINCT customer_id) AS active_customers
FROM orders_with_cohort
GROUP BY cohort_month, months_since_signup
ORDER BY cohort_month, months_since_signup;
```

### Funnel Analysis

```sql
WITH funnel AS (
    SELECT
        SUM(CASE WHEN visited_home    THEN 1 ELSE 0 END) AS step1_visits,
        SUM(CASE WHEN viewed_product  THEN 1 ELSE 0 END) AS step2_product_views,
        SUM(CASE WHEN added_to_cart   THEN 1 ELSE 0 END) AS step3_cart_adds,
        SUM(CASE WHEN placed_order    THEN 1 ELSE 0 END) AS step4_orders
    FROM user_sessions
    WHERE session_date = CURRENT_DATE - 1
)
SELECT
    step1_visits,
    step2_product_views,
    ROUND(step2_product_views * 100.0 / NULLIF(step1_visits, 0), 1)     AS pct_step1_to_2,
    step3_cart_adds,
    ROUND(step3_cart_adds    * 100.0 / NULLIF(step2_product_views, 0), 1) AS pct_step2_to_3,
    step4_orders,
    ROUND(step4_orders       * 100.0 / NULLIF(step3_cart_adds, 0), 1)   AS pct_step3_to_4
FROM funnel;
```

### Customer Segmentation — RFM Analysis

RFM = Recency, Frequency, Monetary

```sql
WITH rfm_base AS (
    SELECT
        customer_id,
        MAX(order_date)       AS last_order_date,
        COUNT(order_id)       AS frequency,
        SUM(total_amount)     AS monetary
    FROM orders
    GROUP BY customer_id
),
rfm_scores AS (
    SELECT
        customer_id,
        CURRENT_DATE - last_order_date       AS recency_days,
        frequency,
        monetary,
        NTILE(5) OVER (ORDER BY CURRENT_DATE - last_order_date ASC)  AS r_score,
        NTILE(5) OVER (ORDER BY frequency DESC)                       AS f_score,
        NTILE(5) OVER (ORDER BY monetary DESC)                        AS m_score
    FROM rfm_base
)
SELECT
    customer_id,
    recency_days,
    frequency,
    ROUND(monetary, 2) AS monetary,
    r_score, f_score, m_score,
    r_score + f_score + m_score AS rfm_total,
    CASE
        WHEN r_score >= 4 AND f_score >= 4 THEN 'Champion'
        WHEN r_score >= 3 AND f_score >= 3 THEN 'Loyal Customer'
        WHEN r_score >= 4 AND f_score < 2  THEN 'New Customer'
        WHEN r_score < 2 AND f_score >= 3  THEN 'At Risk'
        WHEN r_score < 2 AND f_score < 2   THEN 'Lost'
        ELSE 'Potential Loyalist'
    END AS segment
FROM rfm_scores;
```

### Year-over-Year Comparison

```sql
WITH yearly AS (
    SELECT
        EXTRACT(YEAR FROM order_date) AS year,
        SUM(total_amount)             AS revenue
    FROM orders
    GROUP BY EXTRACT(YEAR FROM order_date)
)
SELECT
    year,
    revenue,
    LAG(revenue) OVER (ORDER BY year) AS prev_year_revenue,
    ROUND((revenue - LAG(revenue) OVER (ORDER BY year)) /
          NULLIF(LAG(revenue) OVER (ORDER BY year), 0) * 100, 1) AS yoy_growth_pct
FROM yearly
ORDER BY year;
```

### Moving Average

```sql
SELECT
    order_date,
    total_amount,
    AVG(total_amount) OVER (
        ORDER BY order_date
        ROWS BETWEEN 6 PRECEDING AND CURRENT ROW
    ) AS moving_avg_7day
FROM orders
ORDER BY order_date;
```

### Deduplication — Keep Only the Latest Record

```sql
-- Keep only the most recent record per customer
WITH ranked AS (
    SELECT *,
           ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY updated_at DESC) AS rn
    FROM customer_updates
)
SELECT * FROM ranked WHERE rn = 1;
```

### Percentiles and Distribution

```sql
SELECT
    PERCENTILE_CONT(0.25) WITHIN GROUP (ORDER BY total_amount) AS p25,
    PERCENTILE_CONT(0.50) WITHIN GROUP (ORDER BY total_amount) AS median,
    PERCENTILE_CONT(0.75) WITHIN GROUP (ORDER BY total_amount) AS p75,
    PERCENTILE_CONT(0.90) WITHIN GROUP (ORDER BY total_amount) AS p90,
    PERCENTILE_CONT(0.95) WITHIN GROUP (ORDER BY total_amount) AS p95
FROM orders;
```

---

## 21. Common Mistakes to Avoid

### 1. Forgetting WHERE in UPDATE/DELETE

```sql
-- 🚫 This deletes ALL rows!
DELETE FROM orders;

-- ✅ Always specify which rows
DELETE FROM orders WHERE status = 'test' AND order_date < '2020-01-01';
```

### 2. NULL Comparisons

```sql
-- 🚫 This never matches anything
SELECT * FROM customers WHERE phone = NULL;

-- ✅ Always use IS NULL / IS NOT NULL
SELECT * FROM customers WHERE phone IS NULL;
```

### 3. Ambiguous Column Names in Joins

```sql
-- 🚫 Ambiguous — which table's customer_id?
SELECT customer_id, order_id FROM customers JOIN orders ON ...;

-- ✅ Always qualify columns with table alias
SELECT c.customer_id, o.order_id FROM customers c JOIN orders o ON ...;
```

### 4. Division by Zero

```sql
-- 🚫 Will error if denominator is 0
SELECT sales / total_users FROM stats;

-- ✅ Use NULLIF to handle zero divisor
SELECT sales / NULLIF(total_users, 0) FROM stats;
```

### 5. Using SELECT * in Production

```sql
-- 🚫 Fragile, slow, returns unused columns
SELECT * FROM orders JOIN customers ON ...;

-- ✅ Only select what you need
SELECT o.order_id, o.total_amount, c.email FROM orders o JOIN customers c ON ...;
```

### 6. HAVING vs WHERE Confusion

```sql
-- 🚫 Can't use aggregate in WHERE
SELECT city, COUNT(*) FROM customers WHERE COUNT(*) > 50 GROUP BY city;   -- ERROR

-- ✅ Use HAVING for aggregates
SELECT city, COUNT(*) FROM customers GROUP BY city HAVING COUNT(*) > 50;
```

### 7. Non-deterministic ORDER in Window Functions

```sql
-- 🚫 Ties in ORDER BY give non-deterministic row numbers
ROW_NUMBER() OVER (ORDER BY total_amount)

-- ✅ Add a tiebreaker
ROW_NUMBER() OVER (ORDER BY total_amount, order_id)
```

---

## 22. Practice Exercises

### Beginner

1. List all customers from 'Delhi', sorted alphabetically by last name.
2. Find all products with a price between ₹500 and ₹5000 in the 'Electronics' category.
3. How many orders were placed in 2024?
4. What is the most expensive product in each category?
5. List all customers who signed up in the last 6 months.

### Intermediate

6. Find the top 5 customers by total spending, including their full name, number of orders, and total amount.
7. Which products have never been ordered? (Use a join or subquery.)
8. Calculate the month-over-month change in total revenue.
9. For each city, what percentage of customers have placed at least one order?
10. Find orders where the total amount is more than 2 standard deviations above the mean.

### Advanced

11. Write a cohort retention table showing, for each signup month, how many customers placed an order in each of the next 6 months.
12. Identify the first and most recent product purchased by each customer.
13. Calculate a 30-day rolling average of daily order value.
14. Find customers who placed orders in 3 or more consecutive months.
15. Build a full RFM segmentation and calculate the average order value per segment.

---

## 23. Quick Reference Cheat Sheet

```sql
-- ─── RETRIEVAL ────────────────────────────────────────────
SELECT col1, col2          FROM table;
SELECT DISTINCT col        FROM table;
SELECT col AS alias        FROM table;

-- ─── FILTERING ────────────────────────────────────────────
WHERE col = 'value'
WHERE col BETWEEN 10 AND 20
WHERE col IN ('a', 'b', 'c')
WHERE col LIKE 'prefix%'
WHERE col IS NULL
WHERE col IS NOT NULL
WHERE cond1 AND cond2
WHERE cond1 OR  cond2

-- ─── SORTING & LIMITS ─────────────────────────────────────
ORDER BY col DESC
LIMIT 10
LIMIT 10 OFFSET 20

-- ─── AGGREGATES ───────────────────────────────────────────
COUNT(*)   SUM(col)   AVG(col)   MIN(col)   MAX(col)
COUNT(DISTINCT col)

-- ─── GROUPING ─────────────────────────────────────────────
GROUP BY col1, col2
HAVING COUNT(*) > 10

-- ─── JOINS ────────────────────────────────────────────────
FROM a INNER JOIN b ON a.id = b.a_id
FROM a LEFT  JOIN b ON a.id = b.a_id
FROM a RIGHT JOIN b ON a.id = b.a_id
FROM a FULL  JOIN b ON a.id = b.a_id
FROM a CROSS JOIN b

-- ─── CTEs ─────────────────────────────────────────────────
WITH cte AS (SELECT ...)
SELECT * FROM cte;

-- ─── WINDOW FUNCTIONS ─────────────────────────────────────
ROW_NUMBER()   OVER (PARTITION BY col ORDER BY col)
RANK()         OVER (ORDER BY col)
DENSE_RANK()   OVER (ORDER BY col)
SUM(col)       OVER (ORDER BY date ROWS BETWEEN 6 PRECEDING AND CURRENT ROW)
LAG(col, 1)    OVER (ORDER BY date)
LEAD(col, 1)   OVER (ORDER BY date)
NTILE(4)       OVER (ORDER BY col)

-- ─── CONDITIONALS ─────────────────────────────────────────
CASE WHEN cond THEN val ELSE other END
COALESCE(col, fallback)
NULLIF(col, 0)

-- ─── STRINGS ──────────────────────────────────────────────
UPPER(col)  LOWER(col)  LENGTH(col)  TRIM(col)
SUBSTRING(col, 1, 5)
REPLACE(col, 'old', 'new')
CONCAT(a, ' ', b)   or   a || ' ' || b
LIKE '%pattern%'

-- ─── DATES ────────────────────────────────────────────────
CURRENT_DATE     CURRENT_TIMESTAMP
EXTRACT(YEAR FROM col)
DATE_TRUNC('month', col)
col + INTERVAL '7 days'

-- ─── TYPE CASTING ─────────────────────────────────────────
CAST(col AS INTEGER)
col::DATE                   -- PostgreSQL shorthand

-- ─── DATA MODIFICATION ────────────────────────────────────
INSERT INTO table (col1) VALUES (val1);
UPDATE table SET col = val WHERE condition;
DELETE FROM table WHERE condition;
TRUNCATE TABLE table;

-- ─── DDL ──────────────────────────────────────────────────
CREATE TABLE t (id SERIAL PRIMARY KEY, name VARCHAR(50));
ALTER TABLE t ADD COLUMN col INT;
DROP TABLE t;
CREATE INDEX idx ON t(col);
CREATE VIEW v AS SELECT ...;
```

---

## Further Learning Resources

- **Official Docs:** PostgreSQL Documentation at postgresql.org is the gold standard
- **Practice Platforms:** LeetCode (Database), HackerRank (SQL), Mode Analytics, SQLZoo
- **Books:** *Learning SQL* by Alan Beaulieu; *SQL Cookbook* by Anthony Molinaro
- **Online:** Khan Academy SQL course, W3Schools SQL (for quick reference)
- **Real Datasets:** Kaggle datasets, Google BigQuery public datasets, data.gov

---

*This guide covers the core 95% of SQL used in real analytics work. Master these concepts and you'll be able to answer almost any business question from a database. Good luck!*
