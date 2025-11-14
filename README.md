# Synthetic E-Commerce Pipeline Using Cursor

This project generates synthetic e-commerce data, stores it in a SQLite database, and provides querying capabilities.

## Project Structure

```
├── generate_synthetic_data.py    # Script to generate synthetic CSV files
├── create_database.py           # Script to create SQLite DB and ingest CSV data
├── query_success_payments.sql   # SQL query to join tables and filter successful payments
├── execute_query.py             # Script to execute the SQL query and display results
├── main.py                      # Main orchestration script
├── requirements.txt             # Python package dependencies
└── synthetic_data/              # Directory containing generated CSV files
    ├── customers.csv
    ├── products.csv
    ├── orders.csv
    ├── order_items.csv
    └── payments.csv
```

## Prerequisites

- Python 3.6 or higher
- pip (Python package installer)

## Setup Instructions

1. **Clone or Download the Repository**
   ```
   git clone <your-repo-url>
   cd <your-repo-directory>
   ```

2. **Create a Virtual Environment (Recommended)**
   ```bash
   python -m venv ecommerce_env
   source ecommerce_env/bin/activate  # On Windows: ecommerce_env\Scripts\activate
   ```

3. **Install Required Packages**
   ```bash
   pip install -r requirements.txt
   ```

4. **Generate Synthetic Data**
   ```bash
   python generate_synthetic_data.py
   ```
   This creates CSV files in the `synthetic_data/` directory with 200-500 rows each.

5. **Create Database and Ingest Data**
   ```bash
   python create_database.py
   ```
   This creates `ecommerce.db` SQLite database and populates it with data from CSV files.

6. **Execute Query and View Results**
   ```bash
   python execute_query.py
   ```
   This runs the SQL query joining all tables, filtering for successful payments, and sorting by order date.

7. **Run the Complete Pipeline**
   ```bash
   python main.py
   ```
   This executes all steps in sequence.

## Database Schema

- **customers**: customer_id (PK), name, email, join_date, country
- **products**: product_id (PK), product_name, category, price
- **orders**: order_id (PK), customer_id (FK), order_date, total_amount
- **order_items**: item_id (PK), order_id (FK), product_id (FK), quantity
- **payments**: payment_id (PK), order_id (FK), payment_method, payment_status, payment_date

## Query Details

The SQL query joins all five tables and:
- Filters for successful payments only
- Sorts results by order_date in descending order
- Displays: customer_name, order_id, product_name, quantity, price, total_amount, payment_method, payment_status

## Pushing to GitHub

1. **Initialize Git Repository**
   ```bash
   git init
   ```

2. **Add Files to Repository**
   ```bash
   git add .
   ```

3. **Commit Changes**
   ```bash
   git commit -m "Initial commit: Synthetic e-commerce pipeline"
   ```

4. **Create Repository on GitHub**
   - Go to GitHub.com
   - Click "New repository"
   - Name it appropriately (e.g., "synthetic-ecommerce-pipeline")
   - Copy the repository URL

5. **Add Remote Origin and Push**
   ```bash
   git remote add origin <your-github-repo-url>
   git branch -M main
   git push -u origin main
   ```

## Requirements

See [requirements.txt](requirements.txt) for the list of Python packages used in this project.