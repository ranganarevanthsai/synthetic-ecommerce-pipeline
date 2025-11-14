import sqlite3
import pandas as pd

def execute_query_and_print_results():
    """Execute the SQL query and print the results"""
    # Connect to the database
    conn = sqlite3.connect('ecommerce.db')
    
    # Read the SQL query from file
    try:
        with open('query_success_payments.sql', 'r') as file:
            query = file.read()
    except FileNotFoundError:
        print("Error: query_success_payments.sql file not found.")
        return
    except Exception as e:
        print(f"Error reading SQL query file: {e}")
        return
    
    try:
        # Execute the query and fetch results
        df = pd.read_sql_query(query, conn)
        
        # Ensure total_amount is numeric
        df['total_amount'] = pd.to_numeric(df['total_amount'], errors='coerce')
        
        # Print the results
        print("Query Results:")
        print("=" * 100)
        print(df.to_string(index=False))
        
        # Print summary statistics
        print(f"\nTotal records: {len(df)}")
        
        # Show some additional insights
        if len(df) > 0:
            print(f"\nPayment Methods Used:")
            print(df['payment_method'].value_counts().to_string())
            
            print(f"\nTop 5 Orders by Total Amount:")
            # Simplify the operation to avoid type issues
            order_subset = df[['order_id', 'total_amount']].copy()
            order_subset = order_subset.drop_duplicates()
            order_subset = order_subset.sort_values('total_amount', ascending=False)
            top_orders = order_subset.head(5)
            print(top_orders.to_string(index=False))
        
    except Exception as e:
        print(f"Error executing query: {e}")
    finally:
        # Close the connection
        conn.close()

if __name__ == "__main__":
    execute_query_and_print_results()