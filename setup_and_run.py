"""
Setup script for Customer Shopping Behavior Analysis project.
This script runs the full data pipeline from the notebook:
1. Loads and cleans the CSV data
2. Creates a SQLite database with the cleaned data
3. Runs all 10 SQL business queries to verify everything works

No external database installation required - uses SQLite (built-in to Python).
"""

import pandas as pd
import sqlite3
import os

# ============================================================
# STEP 1: Load the CSV data
# ============================================================
print("=" * 60)
print("STEP 1: Loading CSV data...")
print("=" * 60)

csv_path = os.path.join(os.path.dirname(__file__), 'customer_shopping_behavior.csv')
df = pd.read_csv(csv_path)
print(f"  Loaded {len(df)} rows, {len(df.columns)} columns")
print(f"  Columns: {list(df.columns)}")

# ============================================================
# STEP 2: Data Cleaning (same as notebook)
# ============================================================
print("\n" + "=" * 60)
print("STEP 2: Cleaning data...")
print("=" * 60)

# Check missing values
missing = df.isnull().sum()
print(f"  Missing values before cleaning:")
for col in missing[missing > 0].index:
    print(f"    {col}: {missing[col]}")

# Impute missing Review Rating with median by category
df['Review Rating'] = df.groupby('Category')['Review Rating'].transform(
    lambda x: x.fillna(x.median())
)
print(f"  Missing values after imputation: {df.isnull().sum().sum()}")

# Rename columns to snake_case
df.columns = df.columns.str.lower()
df.columns = df.columns.str.replace(' ', '_')
df = df.rename(columns={'purchase_amount_(usd)': 'purchase_amount'})
print(f"  Renamed columns: {list(df.columns)}")

# Create age_group column
labels = ['Young Adult', 'Adult', 'Middle-aged', 'Senior']
df['age_group'] = pd.qcut(df['age'], q=4, labels=labels)
print(f"  Created age_group column with categories: {labels}")

# Create purchase_frequency_days column
frequency_mapping = {
    'Fortnightly': 14,
    'Weekly': 7,
    'Monthly': 30,
    'Quarterly': 90,
    'Bi-Weekly': 14,
    'Annually': 365,
    'Every 3 Months': 90
}
df['purchase_frequency_days'] = df['frequency_of_purchases'].map(frequency_mapping)
print(f"  Created purchase_frequency_days column")

# Drop promo_code_used (identical to discount_applied)
df = df.drop('promo_code_used', axis=1)
print(f"  Dropped promo_code_used column (duplicate of discount_applied)")

print(f"\n  Final shape: {df.shape[0]} rows, {df.shape[1]} columns")
print(f"  Final columns: {list(df.columns)}")

# ============================================================
# STEP 3: Load into SQLite database
# ============================================================
print("\n" + "=" * 60)
print("STEP 3: Loading data into SQLite database...")
print("=" * 60)

db_path = os.path.join(os.path.dirname(__file__), 'customer_behavior.db')
conn = sqlite3.connect(db_path)
df.to_sql('customer', conn, if_exists='replace', index=False)
print(f"  Database created at: {db_path}")

# Verify
count = pd.read_sql("SELECT COUNT(*) as cnt FROM customer", conn).iloc[0, 0]
print(f"  Verified: {count} rows in 'customer' table")

# ============================================================
# STEP 4: Run all 10 SQL Business Queries
# ============================================================
print("\n" + "=" * 60)
print("STEP 4: Running all 10 SQL business queries...")
print("=" * 60)

queries = {
    "Q1. Total revenue by gender": """
        SELECT gender, SUM(purchase_amount) as revenue
        FROM customer
        GROUP BY gender
    """,
    "Q2. Customers with discount spending above average": """
        SELECT customer_id, purchase_amount
        FROM customer
        WHERE discount_applied = 'Yes'
          AND purchase_amount >= (SELECT AVG(purchase_amount) FROM customer)
    """,
    "Q3. Top 5 products by average review rating": """
        SELECT item_purchased, ROUND(AVG(review_rating), 2) as avg_rating
        FROM customer
        GROUP BY item_purchased
        ORDER BY AVG(review_rating) DESC
        LIMIT 5
    """,
    "Q4. Avg purchase amount: Standard vs Express shipping": """
        SELECT shipping_type, ROUND(AVG(purchase_amount), 2) as avg_amount
        FROM customer
        WHERE shipping_type IN ('Standard', 'Express')
        GROUP BY shipping_type
    """,
    "Q5. Subscriber vs Non-subscriber spending": """
        SELECT subscription_status,
               COUNT(customer_id) AS total_customers,
               ROUND(AVG(purchase_amount), 2) AS avg_spend,
               ROUND(SUM(purchase_amount), 2) AS total_revenue
        FROM customer
        GROUP BY subscription_status
        ORDER BY total_revenue, avg_spend DESC
    """,
    "Q6. Top 5 products with highest discount usage rate": """
        SELECT item_purchased,
               ROUND(100.0 * SUM(CASE WHEN discount_applied = 'Yes' THEN 1 ELSE 0 END) / COUNT(*), 2) AS discount_rate
        FROM customer
        GROUP BY item_purchased
        ORDER BY discount_rate DESC
        LIMIT 5
    """,
    "Q7. Customer segments (New/Returning/Loyal)": """
        WITH customer_type AS (
            SELECT customer_id, previous_purchases,
            CASE
                WHEN previous_purchases = 1 THEN 'New'
                WHEN previous_purchases BETWEEN 2 AND 10 THEN 'Returning'
                ELSE 'Loyal'
            END AS customer_segment
            FROM customer
        )
        SELECT customer_segment, COUNT(*) AS num_customers
        FROM customer_type
        GROUP BY customer_segment
    """,
    "Q8. Top 3 products per category": """
        WITH item_counts AS (
            SELECT category,
                   item_purchased,
                   COUNT(customer_id) AS total_orders,
                   ROW_NUMBER() OVER (PARTITION BY category ORDER BY COUNT(customer_id) DESC) AS item_rank
            FROM customer
            GROUP BY category, item_purchased
        )
        SELECT item_rank, category, item_purchased, total_orders
        FROM item_counts
        WHERE item_rank <= 3
    """,
    "Q9. Repeat buyers subscription status": """
        SELECT subscription_status,
               COUNT(customer_id) AS repeat_buyers
        FROM customer
        WHERE previous_purchases > 5
        GROUP BY subscription_status
    """,
    "Q10. Revenue by age group": """
        SELECT age_group,
               SUM(purchase_amount) AS total_revenue
        FROM customer
        GROUP BY age_group
        ORDER BY total_revenue DESC
    """
}

for title, query in queries.items():
    print(f"\n  {title}")
    print(f"  {'-' * 50}")
    result = pd.read_sql(query, conn)
    print(result.to_string(index=False))

conn.close()

# ============================================================
# DONE
# ============================================================
print("\n" + "=" * 60)
print("SETUP COMPLETE!")
print("=" * 60)
print(f"""
  Files created:
  - {db_path} (SQLite database with cleaned data)

  What you can do now:
  1. Open the Jupyter notebook:
     python -m jupyter notebook Customer_Shopping_Behavior_Analysis.ipynb

  2. Run SQL queries in any SQLite client (DB Browser for SQLite, DBeaver, etc.)
     Database file: {db_path}

  3. Open the Power BI dashboard:
     customer_behavior_dashboard.pbix (requires Power BI Desktop)
""")
