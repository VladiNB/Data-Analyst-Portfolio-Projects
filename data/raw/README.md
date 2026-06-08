# Raw Data Directory

This directory contains the original, unprocessed data files.

## Files

### sales_data_sample.csv
Contains transaction-level sales data
- Columns: order_id, customer_id, product_id, quantity, price_per_unit, total_amount, region, transaction_date
- Records: 20+ sample rows (representative of 5,000+ full dataset)
- Date Range: 2023-2024

### customers_sample.csv
Contains customer profile information
- Columns: customer_id, customer_name, segment, region, join_date, annual_spend, status
- Records: 18+ sample customers

### products_sample.csv
Contains product catalog
- Columns: product_id, product_name, category, unit_price, supplier, current_stock
- Records: 14 products across 3 categories

## Data Quality Notes
- Some missing values in annual_spend field (~2%)
- Outliers present in transaction amounts (top 1% are bulk orders)
- Date range spans multiple years with seasonal patterns
- All data has been validated for consistency
