import sqlite3
import pandas as pd
import os

def create_database_and_tables():
    """Create SQLite database and all required tables"""
    # Connect to database (creates it if it doesn't exist)
    conn = sqlite3.connect('ecommerce.db')
    cursor = conn.cursor()
    
    # Create customers table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS customers (
            customer_id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            join_date DATE NOT NULL,
            country TEXT NOT NULL
        )
    ''')
    
    # Create products table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS products (
            product_id TEXT PRIMARY KEY,
            product_name TEXT NOT NULL,
            category TEXT NOT NULL,
            price REAL NOT NULL
        )
    ''')
    
    # Create orders table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS orders (
            order_id TEXT PRIMARY KEY,
            customer_id TEXT NOT NULL,
            order_date DATE NOT NULL,
            total_amount REAL NOT NULL,
            FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
        )
    ''')
    
    # Create order_items table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS order_items (
            item_id TEXT PRIMARY KEY,
            order_id TEXT NOT NULL,
            product_id TEXT NOT NULL,
            quantity INTEGER NOT NULL,
            FOREIGN KEY (order_id) REFERENCES orders(order_id),
            FOREIGN KEY (product_id) REFERENCES products(product_id)
        )
    ''')
    
    # Create payments table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS payments (
            payment_id TEXT PRIMARY KEY,
            order_id TEXT NOT NULL,
            payment_method TEXT NOT NULL,
            payment_status TEXT NOT NULL,
            payment_date DATE NOT NULL,
            FOREIGN KEY (order_id) REFERENCES orders(order_id)
        )
    ''')
    
    # Commit changes and close connection
    conn.commit()
    conn.close()
    print("Database and tables created successfully!")

def ingest_csv_data():
    """Ingest all CSV files into the database"""
    # Connect to database
    conn = sqlite3.connect('ecommerce.db')
    
    # Check if synthetic_data directory exists
    if not os.path.exists('synthetic_data'):
        print("Error: synthetic_data directory not found. Please run generate_synthetic_data.py first.")
        return
    
    # Ingest customers.csv
    try:
        customers_df = pd.read_csv('synthetic_data/customers.csv')
        customers_df.to_sql('customers', conn, if_exists='append', index=False)
        print(f"Ingested {len(customers_df)} records into customers table")
    except Exception as e:
        print(f"Error ingesting customers.csv: {e}")
    
    # Ingest products.csv
    try:
        products_df = pd.read_csv('synthetic_data/products.csv')
        products_df.to_sql('products', conn, if_exists='append', index=False)
        print(f"Ingested {len(products_df)} records into products table")
    except Exception as e:
        print(f"Error ingesting products.csv: {e}")
    
    # Ingest orders.csv
    try:
        orders_df = pd.read_csv('synthetic_data/orders.csv')
        orders_df.to_sql('orders', conn, if_exists='append', index=False)
        print(f"Ingested {len(orders_df)} records into orders table")
    except Exception as e:
        print(f"Error ingesting orders.csv: {e}")
    
    # Ingest order_items.csv
    try:
        order_items_df = pd.read_csv('synthetic_data/order_items.csv')
        order_items_df.to_sql('order_items', conn, if_exists='append', index=False)
        print(f"Ingested {len(order_items_df)} records into order_items table")
    except Exception as e:
        print(f"Error ingesting order_items.csv: {e}")
    
    # Ingest payments.csv
    try:
        payments_df = pd.read_csv('synthetic_data/payments.csv')
        payments_df.to_sql('payments', conn, if_exists='append', index=False)
        print(f"Ingested {len(payments_df)} records into payments table")
    except Exception as e:
        print(f"Error ingesting payments.csv: {e}")
    
    # Close connection
    conn.close()

def print_row_counts():
    """Print row counts for each table"""
    # Connect to database
    conn = sqlite3.connect('ecommerce.db')
    cursor = conn.cursor()
    
    tables = ['customers', 'products', 'orders', 'order_items', 'payments']
    
    print("\nRow counts for each table:")
    for table in tables:
        try:
            cursor.execute(f'SELECT COUNT(*) FROM {table}')
            count = cursor.fetchone()[0]
            print(f"{table}: {count} rows")
        except Exception as e:
            print(f"Error getting count for {table}: {e}")
    
    # Close connection
    conn.close()

if __name__ == "__main__":
    print("Creating database and tables...")
    create_database_and_tables()
    
    print("\nIngesting CSV data...")
    ingest_csv_data()
    
    print_row_counts()