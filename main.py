"""
Main script to run the complete sales data analysis pipeline.
This orchestrates all steps from loading to exporting data.
"""

import sys
import os

# Add src directory to path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from src.load_data import load_sales_data
from src.clean_data import clean_sales_data
from src.analyze_data import analyze_sales_data, print_analysis_summary
from src.export_data import export_data


def main():
    """
    Main function to run the complete data pipeline.
    """
    print("="*60)
    print("RETAIL SALES DATA ANALYSIS PIPELINE")
    print("="*60)
    print()
    
    # Step 1: Load raw data
    print("STEP 1: Loading Data")
    print("-"*60)
    raw_df = load_sales_data("data/raw_sales.csv")
    
    if raw_df is None:
        print("Error: Failed to load data. Exiting...")
        return
    
    print(f"Loaded dataset shape: {raw_df.shape}")
    print()
    
    # Step 2: Clean the data
    print("\nSTEP 2: Cleaning Data")
    print("-"*60)
    cleaned_df = clean_sales_data(raw_df)
    print(f"Cleaned dataset shape: {cleaned_df.shape}")
    print()
    
    # Step 3: Analyze the data
    print("\nSTEP 3: Analyzing Data")
    print("-"*60)
    analysis_results = analyze_sales_data(cleaned_df)
    print()
    
    # Print summary
    print_analysis_summary(analysis_results)
    
    # Step 4: Export results
    print("\nSTEP 4: Exporting Results")
    print("-"*60)
    success = export_data(cleaned_df, analysis_results, "data")
    
    if not success:
        print("Warning: Some exports may have failed")
    
    # Final summary
    print("\n" + "="*60)
    print("PIPELINE COMPLETED SUCCESSFULLY!")
    print("="*60)
    print("\nOutput files generated:")
    print("  - data/cleaned_sales.csv")
    print("  - data/sales_per_product.csv")
    print("  - data/sales_per_day.csv")
    print("  - data/analysis_summary.json")
    print()
    print("You can now use these files for reporting or visualization.")
    print("="*60)


if __name__ == "__main__":
    main()
