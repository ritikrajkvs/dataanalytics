# 📊 Customer Shopping Behavior — Data Analytics Project

A complete, end-to-end data analytics project analyzing **Customer Shopping Trends** from retail data using **Python**, **SQL**, and **Power BI**.

This project demonstrates a corporate-grade data analytics workflow — from raw data cleaning to actionable business insights.

---

## 📌 Project Overview

The goal of this project is to translate raw retail customer data into strategic business intelligence by:

✅ **Data Preparation & EDA (Python):** Clean, transform, and explore the raw dataset using Pandas, NumPy, Matplotlib & Seaborn.

✅ **Data Analysis (SQL):** Run structured queries to extract insights on customer segments, loyalty patterns, and purchase drivers.

✅ **Visualization & Dashboard (Power BI):** Build an interactive dashboard highlighting key patterns and trends for stakeholder decision-making.

✅ **Reporting:** Summarize key findings and business recommendations in a clear project report.

---

## 🗂️ Project Structure

| File | Description |
|------|-------------|
| `customer_shopping_behavior.csv` | Raw dataset (3,900 customer records) |
| `Customer_Shopping_Behavior_Analysis.ipynb` | Jupyter notebook — data import, cleaning, EDA |
| `setup_and_run.py` | One-click setup script — cleans data & loads into SQLite |
| `customer_behavior.db` | SQLite database with cleaned data (ready to query) |
| `customer_behavior_sql_queries.sql` | SQL queries (PostgreSQL syntax) |
| `customer_behavior_sql_queries_sqlite.sql` | SQL queries (SQLite syntax) |
| `customer_behavior_dashboard.pbix` | Power BI interactive dashboard |
| `Business Problem Document.pdf` | Business problem statement |
| `Customer Shopping Behavior Analysis.pdf` | Project report |
| `Customer-Shopping-Behavior-Analysis.pptx` | Presentation deck |

---

## 🛠️ Tech Stack

- **Python 3** — Pandas, NumPy, Matplotlib, Seaborn, SQLAlchemy
- **SQL** — SQLite / PostgreSQL
- **Power BI** — Interactive dashboards
- **Jupyter Notebook** — Data exploration & analysis

---

## 🚀 Quick Start

### Option 1: One-Click Setup (Recommended)
```bash
git clone https://github.com/ritikrajkvs/dataanalytics.git
cd dataanalytics
python setup_and_run.py
```
This will:
1. Load and clean the CSV data
2. Create a SQLite database (`customer_behavior.db`)
3. Run all 10 business SQL queries and show results

### Option 2: Jupyter Notebook
```bash
git clone https://github.com/ritikrajkvs/dataanalytics.git
cd dataanalytics
pip install jupyter pandas numpy matplotlib seaborn sqlalchemy
jupyter notebook Customer_Shopping_Behavior_Analysis.ipynb
```

---

## 📈 Key Business Questions Answered

| # | Question |
|---|----------|
| Q1 | Total revenue by gender |
| Q2 | High-spending discount users |
| Q3 | Top 5 products by review rating |
| Q4 | Standard vs Express shipping comparison |
| Q5 | Subscriber vs non-subscriber spending |
| Q6 | Products with highest discount usage |
| Q7 | Customer segmentation (New / Returning / Loyal) |
| Q8 | Top 3 products per category |
| Q9 | Repeat buyer subscription analysis |
| Q10 | Revenue contribution by age group |

---

## 📊 Sample Insights

- **Male customers** generated 2x more revenue ($157,890) than female customers ($75,191)
- **Young Adults** are the highest revenue-contributing age group ($62,143)
- **Subscribers and non-subscribers** spend roughly the same on average
- **Loyal customers** (10+ previous purchases) make up the largest segment

---

## 👨‍💻 About the Author

**Ritik Raj** — Data Analytics Enthusiast

📧 GitHub: [ritikrajkvs](https://github.com/ritikrajkvs)

---

## 📜 License

MIT — feel free to fork, star ⭐, and use in your portfolio.
