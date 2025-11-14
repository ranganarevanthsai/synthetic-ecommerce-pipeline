import pandas as pd
import numpy as np
from faker import Faker
import random
import os
from datetime import datetime, timedelta

# Initialize Faker
fake = Faker()

# Set random seed for reproducibility
random.seed(42)
np.random.seed(42)

# Create synthetic_data directory if it doesn't exist
os.makedirs('synthetic_data', exist_ok=True)

def generate_customers(n=300):
    """Generate synthetic customer data"""
    customers = []
    for i in range(n):
        customers.append({
            'customer_id': f'CUST{i+1:04d}',
            'name': fake.name(),
            'email': fake.email(),
            'join_date': fake.date_between(start_date='-3y', end_date='today').strftime('%Y-%m-%d'),
            'country': fake.country()
        })
    return pd.DataFrame(customers)

def generate_products(n=200):
    """Generate synthetic product data"""
    categories = ['Electronics', 'Clothing', 'Books', 'Home & Kitchen', 'Sports', 'Beauty', 'Toys', 'Automotive']
    products = []
    for i in range(n):
        products.append({
            'product_id': f'PROD{i+1:04d}',
            'product_name': fake.catch_phrase(),
            'category': random.choice(categories),
            'price': round(random.uniform(5.0, 500.0), 2)
        })
    return pd.DataFrame(products)

def generate_orders(n=400, customer_ids=None):
    """Generate synthetic order data"""
    orders = []
    for i in range(n):
        customer_id = random.choice(customer_ids) if customer_ids else f'CUST{random.randint(1, 300):04d}'
        # Generate order date (within 3 years)
        order_date = fake.date_between(start_date='-3y', end_date='today')
        orders.append({
            'order_id': f'ORD{i+1:04d}',
            'customer_id': customer_id,
            'order_date': order_date.strftime('%Y-%m-%d'),
            'total_amount': 0  # Will be calculated later
        })
    return pd.DataFrame(orders)

def generate_order_items(n=800, order_ids=None, product_ids=None, prices=None):
    """Generate synthetic order items data"""
    order_items = []
    # Create a mapping of product_id to price for easy lookup
    price_map = dict(zip(product_ids, prices)) if product_ids and prices else {}
    
    for i in range(n):
        order_id = random.choice(order_ids) if order_ids else f'ORD{random.randint(1, 400):04d}'
        product_id = random.choice(product_ids) if product_ids else f'PROD{random.randint(1, 200):04d}'
        quantity = random.randint(1, 5)
        
        order_items.append({
            'item_id': f'ITEM{i+1:04d}',
            'order_id': order_id,
            'product_id': product_id,
            'quantity': quantity
        })
    return pd.DataFrame(order_items)

def generate_payments(n=400, order_ids=None):
    """Generate synthetic payment data"""
    payment_methods = ['Credit Card', 'Debit Card', 'PayPal', 'Bank Transfer']
    payment_statuses = ['Success', 'Failed', 'Pending']
    # Make success more common (70% chance)
    weights = [0.7, 0.2, 0.1]
    
    payments = []
    for i in range(n):
        order_id = random.choice(order_ids) if order_ids else f'ORD{random.randint(1, 400):04d}'
        status = random.choices(payment_statuses, weights=weights)[0]
        
        payments.append({
            'payment_id': f'PAY{i+1:04d}',
            'order_id': order_id,
            'payment_method': random.choice(payment_methods),
            'payment_status': status,
            'payment_date': fake.date_between(start_date='-3y', end_date='today').strftime('%Y-%m-%d')
        })
    return pd.DataFrame(payments)

def calculate_order_totals(orders_df, order_items_df, products_df):
    """Calculate total amounts for orders based on items and product prices"""
    # Create price lookup dictionary
    price_lookup = dict(zip(products_df['product_id'], products_df['price']))
    
    # Calculate totals
    order_totals = {}
    for _, item in order_items_df.iterrows():
        order_id = item['order_id']
        product_price = price_lookup.get(item['product_id'], 0)
        item_total = item['quantity'] * product_price
        
        if order_id in order_totals:
            order_totals[order_id] += item_total
        else:
            order_totals[order_id] = item_total
    
    # Update orders dataframe
    orders_df['total_amount'] = orders_df['order_id'].map(order_totals).fillna(0)
    orders_df['total_amount'] = orders_df['total_amount'].round(2)
    
    return orders_df

# Generate data
print("Generating synthetic data...")
customers_df = generate_customers(300)
products_df = generate_products(200)

# Generate orders using customer IDs
orders_df = generate_orders(400, customers_df['customer_id'].tolist())

# Generate order items using order and product IDs
order_items_df = generate_order_items(800, orders_df['order_id'].tolist(), 
                                     products_df['product_id'].tolist(), 
                                     products_df['price'].tolist())

# Calculate order totals
orders_df = calculate_order_totals(orders_df, order_items_df, products_df)

# Generate payments using order IDs
payments_df = generate_payments(400, orders_df['order_id'].tolist())

# Save to CSV files
print("Saving data to CSV files...")
customers_df.to_csv('synthetic_data/customers.csv', index=False)
products_df.to_csv('synthetic_data/products.csv', index=False)
orders_df.to_csv('synthetic_data/orders.csv', index=False)
order_items_df.to_csv('synthetic_data/order_items.csv', index=False)
payments_df.to_csv('synthetic_data/payments.csv', index=False)

print("Data generation complete!")
print(f"Customers: {len(customers_df)} records")
print(f"Products: {len(products_df)} records")
print(f"Orders: {len(orders_df)} records")
print(f"Order Items: {len(order_items_df)} records")
print(f"Payments: {len(payments_df)} records")