import subprocess
import sys
import os

def run_script(script_name):
    """Run a Python script and print its output"""
    print(f"\n{'='*60}")
    print(f"Running {script_name}...")
    print('='*60)
    
    try:
        result = subprocess.run([sys.executable, script_name], 
                              capture_output=True, text=True, cwd=os.getcwd())
        if result.stdout:
            print(result.stdout)
        if result.stderr:
            print("STDERR:", result.stderr)
        if result.returncode != 0:
            print(f"Error running {script_name}: Return code {result.returncode}")
            return False
        return True
    except Exception as e:
        print(f"Exception running {script_name}: {e}")
        return False

def main():
    """Main function to run the entire pipeline"""
    print("Synthetic E-Commerce Pipeline")
    print("="*60)
    
    # Step 1: Generate synthetic data
    if not run_script("generate_synthetic_data.py"):
        print("Failed to generate synthetic data. Exiting.")
        return
    
    # Step 2: Create database and ingest data
    if not run_script("create_database.py"):
        print("Failed to create database. Exiting.")
        return
    
    # Step 3: Execute query and print results
    print(f"\n{'='*60}")
    print("Executing SQL Query...")
    print('='*60)
    if not run_script("execute_query.py"):
        print("Failed to execute query.")
        return
    
    print("\nPipeline completed successfully!")

if __name__ == "__main__":
    main()