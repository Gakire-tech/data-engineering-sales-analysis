"""
Export cleaned data and analysis results to files.
Supports CSV and JSON formats.
"""

import pandas as pd
import json
from datetime import datetime


def export_data(df, results, output_dir="data"):
    """
    Export cleaned dataframe and analysis results to files.
    
    Args:
        df (pd.DataFrame): Cleaned dataframe
        results (dict): Analysis results dictionary
        output_dir (str): Directory to save files
        
    Returns:
        bool: True if export successful
    """
    print(f"\nExporting data to {output_dir}/ directory...")
    
    try:
        # 1. Save cleaned dataset
        cleaned_file = f"{output_dir}/cleaned_sales.csv"
        
        # Convert date to string for CSV export
        df_export = df.copy()
        df_export['date'] = df_export['date'].astype(str)
        
        df_export.to_csv(cleaned_file, index=False)
        print(f"✓ Saved cleaned dataset: {cleaned_file}")
        
        # 2. Save sales per product
        product_file = f"{output_dir}/sales_per_product.csv"
        results['sales_per_product'].to_csv(product_file)
        print(f"✓ Saved sales per product: {product_file}")
        
        # 3. Save sales per day
        if 'sales_per_day' in results:
            daily_file = f"{output_dir}/sales_per_day.csv"
            sales_day_export = results['sales_per_day'].copy()
            sales_day_export['date'] = sales_day_export['date'].astype(str)
            sales_day_export.to_csv(daily_file, index=False)
            print(f"✓ Saved sales per day: {daily_file}")
        
        # 4. Save summary results as JSON
        summary_file = f"{output_dir}/analysis_summary.json"
        
        # Prepare JSON-safe summary
        json_summary = {
            'total_sales': results['total_sales'],
            'total_items_sold': results['total_items_sold'],
            'avg_transaction_value': results['avg_transaction_value'],
            'top_5_products': results['top_5_products'].to_dict(),
            'export_timestamp': datetime.now().isoformat()
        }
        
        if 'best_day_of_week' in results:
            json_summary['best_day_of_week'] = results['best_day_of_week']
        
        with open(summary_file, 'w') as f:
            json.dump(json_summary, f, indent=2)
        
        print(f"✓ Saved analysis summary: {summary_file}")
        
        print("\n✓ All data exported successfully!")
        return True
        
    except Exception as e:
        print(f"Error exporting data: {e}")
        return False


if __name__ == "__main__":
    # Test the function
    from load_data import load_sales_data
    from clean_data import clean_sales_data
    from analyze_data import analyze_sales_data
    
    raw_data = load_sales_data("../data/raw_sales.csv")
    if raw_data is not None:
        cleaned = clean_sales_data(raw_data)
        results = analyze_sales_data(cleaned)
        success = export_data(cleaned, results, "../data")
        print(f"\nExport {'successful' if success else 'failed'}!")
