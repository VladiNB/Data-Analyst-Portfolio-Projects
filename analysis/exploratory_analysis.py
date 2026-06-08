import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Set style for visualizations
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)

def load_cleaned_data():
    """
    Load cleaned data files
    """
    data_path = Path('data/processed')
    
    sales = pd.read_csv(data_path / 'cleaned_sales_data.csv')
    sales['transaction_date'] = pd.to_datetime(sales['transaction_date'])
    
    customers = pd.read_csv(data_path / 'cleaned_customers_data.csv')
    customers['join_date'] = pd.to_datetime(customers['join_date'])
    
    products = pd.read_csv(data_path / 'cleaned_products_data.csv')
    
    return sales, customers, products

def analyze_revenue_trends(sales):
    """
    Analyze revenue trends over time
    """
    print("\n" + "="*50)
    print("REVENUE TREND ANALYSIS")
    print("="*50)
    
    # Monthly revenue
    monthly_revenue = sales.groupby(sales['transaction_date'].dt.to_period('M'))['total_amount'].agg(['sum', 'count', 'mean'])
    monthly_revenue.columns = ['Revenue', 'Orders', 'Avg Order Value']
    print("\nMonthly Revenue:")
    print(monthly_revenue.tail())
    
    # Revenue by region
    regional_revenue = sales.groupby('region')['total_amount'].agg(['sum', 'count', 'mean']).round(2)
    regional_revenue.columns = ['Total Revenue', 'Order Count', 'Avg Order Value']
    regional_revenue['% of Total'] = (regional_revenue['Total Revenue'] / regional_revenue['Total Revenue'].sum() * 100).round(2)
    print("\nRevenue by Region:")
    print(regional_revenue)
    
    return monthly_revenue, regional_revenue

def analyze_customer_patterns(customers):
    """
    Analyze customer distribution and patterns
    """
    print("\n" + "="*50)
    print("CUSTOMER ANALYSIS")
    print("="*50)
    
    # Segment distribution
    segment_dist = customers['segment'].value_counts()
    segment_spend = customers.groupby('segment')['annual_spend'].agg(['sum', 'mean', 'count'])
    segment_spend.columns = ['Total Spend', 'Avg Spend', 'Customer Count']
    segment_spend['% of Customers'] = (segment_spend['Customer Count'] / len(customers) * 100).round(2)
    print("\nCustomer Segment Analysis:")
    print(segment_spend)
    
    # Regional distribution
    regional_dist = customers.groupby('region').agg({
        'customer_id': 'count',
        'annual_spend': ['sum', 'mean']
    }).round(2)
    regional_dist.columns = ['Count', 'Total Spend', 'Avg Spend']
    print("\nCustomer Distribution by Region:")
    print(regional_dist)
    
    # Status analysis
    status_dist = customers['status'].value_counts()
    churn_rate = (1 - status_dist.get('Active', 0) / len(customers)) * 100
    print(f"\nCustomer Retention: {status_dist.get('Active', 0)} Active, {status_dist.get('Inactive', 0)} Inactive")
    print(f"Churn Rate: {churn_rate:.2f}%")
    
    return segment_spend, regional_dist

def analyze_product_performance(sales, products):
    """
    Analyze product sales performance
    """
    print("\n" + "="*50)
    print("PRODUCT PERFORMANCE ANALYSIS")
    print("="*50)
    
    # Merge sales with products
    sales_products = sales.merge(products, on='product_id')
    
    # Category performance
    category_perf = sales_products.groupby('category').agg({
        'total_amount': 'sum',
        'order_id': 'count',
        'quantity': 'sum'
    }).round(2)
    category_perf.columns = ['Total Revenue', 'Orders', 'Units Sold']
    category_perf['Avg Order Value'] = (category_perf['Total Revenue'] / category_perf['Orders']).round(2)
    category_perf['% Revenue'] = (category_perf['Total Revenue'] / category_perf['Total Revenue'].sum() * 100).round(2)
    print("\nProduct Category Performance:")
    print(category_perf)
    
    # Top 5 products
    top_products = sales_products.groupby('product_name').agg({
        'total_amount': 'sum',
        'quantity': 'sum',
        'order_id': 'count'
    }).round(2).sort_values('total_amount', ascending=False).head()
    top_products.columns = ['Total Revenue', 'Units Sold', 'Orders']
    print("\nTop 5 Products by Revenue:")
    print(top_products)
    
    return category_perf, top_products

def correlation_analysis(sales, customers):
    """
    Analyze correlations between variables
    """
    print("\n" + "="*50)
    print("CORRELATION ANALYSIS")
    print("="*50)
    
    # Merge for analysis
    merged_data = sales.merge(customers[['customer_id', 'annual_spend', 'segment']], on='customer_id')
    
    # Numeric correlations
    numeric_cols = merged_data[['quantity', 'price_per_unit', 'total_amount', 'annual_spend']].corr()
    print("\nNumeric Variable Correlations:")
    print(numeric_cols.round(3))
    
    # Segment impact on order value
    segment_analysis = merged_data.groupby('segment')['total_amount'].describe().round(2)
    print("\nOrder Value by Customer Segment:")
    print(segment_analysis)
    
    return numeric_cols, segment_analysis

def generate_insights(sales, customers, products):
    """
    Generate key business insights
    """
    print("\n" + "="*50)
    print("KEY BUSINESS INSIGHTS")
    print("="*50)
    
    # Calculate key metrics
    total_revenue = sales['total_amount'].sum()
    avg_order_value = sales['total_amount'].mean()
    total_orders = len(sales)
    unique_customers = sales['customer_id'].nunique()
    active_customers = len(customers[customers['status'] == 'Active'])
    
    # Regional insights
    top_region = sales.groupby('region')['total_amount'].sum().idxmax()
    top_region_revenue = sales.groupby('region')['total_amount'].sum().max()
    
    # Segment insights
    premium_segment = customers[customers['segment'] == 'Premium']
    premium_spend = premium_segment['annual_spend'].sum() if len(premium_segment) > 0 else 0
    
    print(f"\n1. REVENUE METRICS:")
    print(f"   - Total Revenue: ${total_revenue:,.2f}")
    print(f"   - Average Order Value: ${avg_order_value:,.2f}")
    print(f"   - Total Orders: {total_orders}")
    
    print(f"\n2. CUSTOMER METRICS:")
    print(f"   - Total Customers: {len(customers)}")
    print(f"   - Active Customers: {active_customers}")
    print(f"   - Revenue per Customer: ${total_revenue / unique_customers:,.2f}")
    
    print(f"\n3. TOP PERFORMING REGION:")
    print(f"   - Region: {top_region}")
    print(f"   - Revenue: ${top_region_revenue:,.2f}")
    print(f"   - % of Total: {top_region_revenue / total_revenue * 100:.1f}%")
    
    print(f"\n4. PREMIUM SEGMENT VALUE:")
    print(f"   - Premium Customers: {len(premium_segment)}")
    print(f"   - Premium Total Spend: ${premium_spend:,.2f}")
    print(f"   - Avg Premium Spend: ${premium_segment['annual_spend'].mean():,.2f}")

def main():
    """
    Main exploratory analysis pipeline
    """
    print("Starting Exploratory Data Analysis...")
    
    # Load cleaned data
    sales, customers, products = load_cleaned_data()
    
    # Run analyses
    monthly_revenue, regional_revenue = analyze_revenue_trends(sales)
    segment_spend, regional_dist = analyze_customer_patterns(customers)
    category_perf, top_products = analyze_product_performance(sales, products)
    numeric_cors, segment_analysis = correlation_analysis(sales, customers)
    
    # Generate insights
    generate_insights(sales, customers, products)
    
    print("\n✓ Exploratory Data Analysis completed successfully!")

if __name__ == "__main__":
    main()
