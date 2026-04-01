"""
Analyze the cleaned sales data.
Generates various insights and metrics.
"""

import pandas as pd


def analyze_sales_data(df):
    """
    Perform analysis on the cleaned sales data.
    
    Args:
        df (pd.DataFrame): Cleaned sales dataframe
        
    Returns:
        dict: Dictionary containing analysis results
    """
    print("Starting data analysis...")
    
    results = {}
    
    # 1. Total Sales
    total_sales = df['total_price'].sum()
    total_quantity = df['quantity'].sum()
    results['total_sales'] = round(total_sales, 2)
    results['total_items_sold'] = int(total_quantity)
    print(f"✓ Total Sales: ${total_sales:,.2f}")
    print(f"✓ Total Items Sold: {total_quantity:,}")
    
    # 2. Sales per Product
    sales_per_product = df.groupby('product_name').agg({
        'total_price': 'sum',
        'quantity': 'sum'
    }).round(2)
    sales_per_product = sales_per_product.sort_values('total_price', ascending=False)
    results['sales_per_product'] = sales_per_product
    print(f"✓ Calculated sales per product")
    
    # 3. Sales per Day
    sales_per_day = df.groupby('date')['total_price'].sum().reset_index()
    sales_per_day = sales_per_day.sort_values('date')
    results['sales_per_day'] = sales_per_day
    print(f"✓ Calculated sales per day ({len(sales_per_day)} days)")
    
    # 4. Top 5 Products by Revenue
    top_5_products = sales_per_product.head(5)
    results['top_5_products'] = top_5_products
    print(f"✓ Identified top 5 products by revenue")
    
    # 5. Average Transaction Value
    avg_transaction = df['total_price'].mean()
    results['avg_transaction_value'] = round(avg_transaction, 2)
    print(f"✓ Average Transaction Value: ${avg_transaction:,.2f}")
    
    # 6. Sales by Month
    if 'month' in df.columns:
        sales_by_month = df.groupby('month')['total_price'].agg(['sum', 'mean']).round(2)
        results['sales_by_month'] = sales_by_month
        print(f"✓ Calculated sales by month")
    
    # 7. Best Performing Day of Week
    if 'day_of_week' in df.columns:
        sales_by_day = df.groupby('day_of_week')['total_price'].sum()
        best_day = sales_by_day.idxmax()
        results['best_day_of_week'] = best_day
        results['sales_by_day_of_week'] = sales_by_day.sort_values(ascending=False)
        print(f"✓ Best performing day: {best_day}")
    
    print("\nAnalysis complete!")
    
    return results


def print_analysis_summary(results):
    """
    Print a formatted summary of the analysis.
    
    Args:
        results (dict): Analysis results dictionary
    """
    print("\n" + "="*60)
    print("SALES ANALYSIS SUMMARY")
    print("="*60)
    
    print(f"\nTotal Revenue: ${results['total_sales']:,.2f}")
    print(f"Total Items Sold: {results['total_items_sold']:,}")
    print(f"Average Transaction: ${results['avg_transaction_value']:,.2f}")
    
    print("\n--- TOP 5 PRODUCTS BY REVENUE ---")
    for i, (product, row) in enumerate(results['top_5_products'].iterrows(), 1):
        print(f"{i}. {product}: ${row['total_price']:,.2f} ({int(row['quantity'])} units)")
    
    if 'best_day_of_week' in results:
        print(f"\nBest Sales Day: {results['best_day_of_week']}")
    
    print("="*60)


if __name__ == "__main__":
    # Test the function
    from load_data import load_sales_data
    from clean_data import clean_sales_data
    
    raw_data = load_sales_data("../data/raw_sales.csv")
    if raw_data is not None:
        cleaned = clean_sales_data(raw_data)
        results = analyze_sales_data(cleaned)
        print_analysis_summary(results)
