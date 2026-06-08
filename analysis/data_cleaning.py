import pandas as pd
import numpy as np
from pathlib import Path

def load_data():
    """
    Load raw data files
    """
    data_path = Path('data/raw')
    
    sales = pd.read_csv(data_path / 'sales_data_sample.csv')
    customers = pd.read_csv(data_path / 'customers_sample.csv')
    products = pd.read_csv(data_path / 'products_sample.csv')
    
    return sales, customers, products

def clean_sales_data(sales):
    """
    Clean sales data:
    - Convert date column to datetime
    - Check for missing values
    - Remove duplicates
    - Validate amounts are positive
    """
    print("Cleaning sales data...")
    
    # Convert date column
    sales['transaction_date'] = pd.to_datetime(sales['transaction_date'])
    
    # Check for missing values
    print(f"\nMissing values in sales data:")
    print(sales.isnull().sum())
    
    # Remove duplicates
    initial_rows = len(sales)
    sales = sales.drop_duplicates()
    print(f"\nRemoved {initial_rows - len(sales)} duplicate rows")
    
    # Validate data
    assert (sales['quantity'] > 0).all(), "Found non-positive quantities"
    assert (sales['total_amount'] >= 0).all(), "Found negative amounts"
    assert (sales['price_per_unit'] > 0).all(), "Found non-positive prices"
    
    print("✓ Sales data cleaned successfully")
    return sales

def clean_customers_data(customers):
    """
    Clean customer data:
    - Handle missing values
    - Remove duplicates
    - Validate categorical values
    """
    print("\nCleaning customer data...")
    
    # Convert date column
    customers['join_date'] = pd.to_datetime(customers['join_date'])
    
    # Check for missing values
    print(f"\nMissing values in customer data:")
    print(customers.isnull().sum())
    
    # Fill missing annual_spend with median
    if customers['annual_spend'].isnull().any():
        median_spend = customers['annual_spend'].median()
        customers['annual_spend'].fillna(median_spend, inplace=True)
        print(f"Filled missing annual_spend values with median: {median_spend}")
    
    # Remove duplicates
    initial_rows = len(customers)
    customers = customers.drop_duplicates(subset=['customer_id'])
    print(f"Removed {initial_rows - len(customers)} duplicate customer records")
    
    # Validate segments and regions
    valid_segments = ['Premium', 'Standard', 'Basic']
    valid_regions = ['North America', 'Europe', 'Asia']
    valid_statuses = ['Active', 'Inactive']
    
    assert customers['segment'].isin(valid_segments).all(), "Invalid segment found"
    assert customers['region'].isin(valid_regions).all(), "Invalid region found"
    assert customers['status'].isin(valid_statuses).all(), "Invalid status found"
    
    print("✓ Customer data cleaned successfully")
    return customers

def clean_products_data(products):
    """
    Clean product data:
    - Remove duplicates
    - Validate prices and stock
    """
    print("\nCleaning product data...")
    
    # Check for missing values
    print(f"\nMissing values in product data:")
    print(products.isnull().sum())
    
    # Remove duplicates
    initial_rows = len(products)
    products = products.drop_duplicates(subset=['product_id'])
    print(f"Removed {initial_rows - len(products)} duplicate product records")
    
    # Validate data
    assert (products['unit_price'] > 0).all(), "Found non-positive prices"
    assert (products['current_stock'] >= 0).all(), "Found negative stock values"
    
    print("✓ Product data cleaned successfully")
    return products

def generate_summary_statistics(sales, customers, products):
    """
    Generate summary statistics for cleaned data
    """
    print("\n" + "="*50)
    print("DATA SUMMARY STATISTICS")
    print("="*50)
    
    print(f"\nSales Data:")
    print(f"  - Total Records: {len(sales)}")
    print(f"  - Date Range: {sales['transaction_date'].min().date()} to {sales['transaction_date'].max().date()}")
    print(f"  - Total Revenue: ${sales['total_amount'].sum():,.2f}")
    print(f"  - Avg Order Value: ${sales['total_amount'].mean():,.2f}")
    print(f"  - Regions: {sales['region'].nunique()}")
    
    print(f"\nCustomer Data:")
    print(f"  - Total Customers: {len(customers)}")
    print(f"  - Active Customers: {(customers['status'] == 'Active').sum()}")
    print(f"  - Segments: {customers['segment'].unique().tolist()}")
    print(f"  - Avg Annual Spend: ${customers['annual_spend'].mean():,.2f}")
    
    print(f"\nProduct Data:")
    print(f"  - Total Products: {len(products)}")
    print(f"  - Categories: {products['category'].unique().tolist()}")
    print(f"  - Avg Unit Price: ${products['unit_price'].mean():,.2f}")

def main():
    """
    Main data cleaning pipeline
    """
    print("Starting data cleaning pipeline...\n")
    
    # Load data
    sales, customers, products = load_data()
    
    # Clean each dataset
    sales = clean_sales_data(sales)
    customers = clean_customers_data(customers)
    products = clean_products_data(products)
    
    # Save cleaned data
    output_path = Path('data/processed')
    output_path.mkdir(parents=True, exist_ok=True)
    
    sales.to_csv(output_path / 'cleaned_sales_data.csv', index=False)
    customers.to_csv(output_path / 'cleaned_customers_data.csv', index=False)
    products.to_csv(output_path / 'cleaned_products_data.csv', index=False)
    
    print(f"\n✓ Cleaned data saved to {output_path}")
    
    # Generate summary statistics
    generate_summary_statistics(sales, customers, products)
    
    print("\n✓ Data cleaning pipeline completed successfully!")

if __name__ == "__main__":
    main()
