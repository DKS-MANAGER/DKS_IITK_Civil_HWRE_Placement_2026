"""
Laboratory 01: SQL Business Intelligence & Revenue Analytics
Role Focus: Data Analyst / Analytics Associate
Objective: End-to-end relational data querying using SQLite simulating enterprise OLAP.
Covers: Multi-table JOINs, Common Table Expressions (CTEs), Window Functions
(ROW_NUMBER, DENSE_RANK, LEAD, Trailing Moving Averages), and Cohort Retention Analysis.
"""

import sqlite3
import pandas as pd
import numpy as np

def run_lab():
    conn = sqlite3.connect(':memory:')
    cursor = conn.cursor()

    # 1. Schema Definition
    cursor.executescript("""
    CREATE TABLE customers (
        customer_id INTEGER PRIMARY KEY,
        customer_name TEXT,
        signup_date DATE,
        region TEXT
    );

    CREATE TABLE orders (
        order_id INTEGER PRIMARY KEY,
        customer_id INTEGER,
        order_date DATE,
        status TEXT,
        FOREIGN KEY(customer_id) REFERENCES customers(customer_id)
    );

    CREATE TABLE order_items (
        order_item_id INTEGER PRIMARY KEY,
        order_id INTEGER,
        product_category TEXT,
        quantity INTEGER,
        unit_price REAL,
        FOREIGN KEY(order_id) REFERENCES orders(order_id)
    );
    """)

    # 2. Seed Data
    customers_data = [
        (1, 'Alpha Corp', '2026-01-10', 'North'),
        (2, 'Beta Ltd', '2026-01-15', 'South'),
        (3, 'Gamma Inc', '2026-02-01', 'West'),
        (4, 'Delta LLC', '2026-02-12', 'East'),
        (5, 'Epsilon Co', '2026-03-05', 'North')
    ]
    cursor.executemany("INSERT INTO customers VALUES (?, ?, ?, ?)", customers_data)

    orders_data = [
        (101, 1, '2026-01-12', 'COMPLETED'),
        (102, 1, '2026-02-14', 'COMPLETED'),
        (103, 1, '2026-03-10', 'COMPLETED'),
        (104, 2, '2026-01-20', 'COMPLETED'),
        (105, 2, '2026-01-25', 'CANCELLED'),
        (106, 3, '2026-02-05', 'COMPLETED'),
        (107, 3, '2026-03-15', 'COMPLETED'),
        (108, 4, '2026-02-20', 'COMPLETED'),
        (109, 5, '2026-03-10', 'COMPLETED')
    ]
    cursor.executemany("INSERT INTO orders VALUES (?, ?, ?, ?)", orders_data)

    order_items_data = [
        (1, 101, 'Hardware', 2, 500.0),
        (2, 101, 'Software', 1, 1200.0),
        (3, 102, 'Services', 10, 150.0),
        (4, 103, 'Hardware', 1, 750.0),
        (5, 104, 'Software', 3, 1200.0),
        (6, 105, 'Hardware', 1, 500.0),
        (7, 106, 'Services', 5, 200.0),
        (8, 107, 'Services', 8, 200.0),
        (9, 108, 'Hardware', 4, 450.0),
        (10, 109, 'Software', 2, 1100.0)
    ]
    cursor.executemany("INSERT INTO order_items VALUES (?, ?, ?, ?, ?)", order_items_data)
    conn.commit()

    print("=== TASK 1: Customer Order Frequency & Latency between Orders ===")
    q1 = """
    WITH CustomerOrderSeq AS (
        SELECT 
            o.customer_id,
            c.customer_name,
            o.order_id,
            o.order_date,
            ROW_NUMBER() OVER (PARTITION BY o.customer_id ORDER BY o.order_date) AS order_num,
            LEAD(o.order_date) OVER (PARTITION BY o.customer_id ORDER BY o.order_date) AS next_order_date
        FROM orders o
        JOIN customers c ON o.customer_id = c.customer_id
        WHERE o.status = 'COMPLETED'
    )
    SELECT 
        customer_id,
        customer_name,
        order_num,
        order_date,
        next_order_date,
        JULIANDAY(next_order_date) - JULIANDAY(order_date) AS days_to_next_order
    FROM CustomerOrderSeq;
    """
    df1 = pd.read_sql_query(q1, conn)
    print(df1)
    assert not df1.empty, "Query 1 failed!"

    print("\n=== TASK 2: Trailing Moving Average & Revenue Trend ===")
    q2 = """
    WITH DailyRevenue AS (
        SELECT 
            o.order_date,
            SUM(oi.quantity * oi.unit_price) AS daily_rev
        FROM orders o
        JOIN order_items oi ON o.order_id = oi.order_id
        WHERE o.status = 'COMPLETED'
        GROUP BY o.order_date
    )
    SELECT 
        order_date,
        daily_rev,
        ROUND(AVG(daily_rev) OVER (ORDER BY order_date ROWS BETWEEN 2 PRECEDING AND CURRENT ROW), 2) AS trailing_3d_avg_rev,
        ROUND(SUM(daily_rev) OVER (ORDER BY order_date), 2) AS cumulative_rev
    FROM DailyRevenue;
    """
    df2 = pd.read_sql_query(q2, conn)
    print(df2)
    assert len(df2) > 0, "Query 2 failed!"

    print("\n=== TASK 3: Product Category Revenue Contribution & Pareto Rank ===")
    q3 = """
    WITH CategoryRev AS (
        SELECT 
            oi.product_category,
            SUM(oi.quantity * oi.unit_price) AS category_revenue
        FROM order_items oi
        JOIN orders o ON oi.order_id = o.order_id
        WHERE o.status = 'COMPLETED'
        GROUP BY oi.product_category
    )
    SELECT 
        product_category,
        category_revenue,
        ROUND(100.0 * category_revenue / SUM(category_revenue) OVER (), 2) AS rev_share_pct,
        DENSE_RANK() OVER (ORDER BY category_revenue DESC) AS rank
    FROM CategoryRev;
    """
    df3 = pd.read_sql_query(q3, conn)
    print(df3)
    assert df3['rev_share_pct'].sum() >= 99.9, "Revenue share sum must equal 100%"

    conn.close()
    print("\n[SUCCESS] Laboratory 01 executed cleanly with all assertions verified.")

if __name__ == '__main__':
    run_lab()
