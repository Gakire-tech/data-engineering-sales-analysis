"""
Clean and preprocess the sales data.
Handles missing values, duplicates, data types, and adds calculated columns.
"""

import pandas as pd


def clean_sales_data(df):
    """
    Clean the sales dataframe by handling missing values, removing duplicates,
    converting data types, and adding new columns.
    
    Args:
        df (pd.DataFrame): Raw sales dataframe
        
    Returns:
        pd.DataFrame: Cleaned dataframe
    """
    # Make a copy to avoid modifying original data
    cleaned_df = df.copy()
    
    print(f"Starting with {len(cleaned_df)} rows")
    
    # 1. Handle missing values
    # Fill missing numeric values with 0
    cleaned_df['quantity'] = cleaned_df['quantity'].fillna(0)
    cleaned_df['price'] = cleaned_df['price'].fillna(0)
    
    # Fill missing strings with 'Unknown'
    cleaned_df['product_name'] = cleaned_df['product_name'].fillna('Unknown')
    cleaned_df['customer_id'] = cleaned_df['customer_id'].fillna('Unknown')
    
    print("✓ Handled missing values")
    
    # 2. Remove duplicates
    initial_count = len(cleaned_df)
    cleaned_df = cleaned_df.drop_duplicates()
    removed_duplicates = initial_count - len(cleaned_df)
    if removed_duplicates > 0:
        print(f"✓ Removed {removed_duplicates} duplicate rows")
    else:
        print("✓ No duplicates found")
    
    # 3. Convert data types
    # Convert date column to datetime
    cleaned_df['date'] = pd.to_datetime(cleaned_df['date'], errors='coerce')
    
    # Ensure quantity is integer
    cleaned_df['quantity'] = cleaned_df['quantity'].astype(int)
    
    # Ensure price is float with 2 decimals
    cleaned_df['price'] = cleaned_df['price'].round(2)
    
    print("✓ Converted data types")
    
    # 4. Add new calculated column: total_price
    cleaned_df['total_price'] = cleaned_df['quantity'] * cleaned_df['price']
    cleaned_df['total_price'] = cleaned_df['total_price'].round(2)
    
    print("✓ Added total_price column (quantity * price)")
    
    # 5. Extract additional useful columns
    cleaned_df['month'] = cleaned_df['date'].dt.month
    cleaned_df['year'] = cleaned_df['date'].dt.year
    cleaned_df['day_of_week'] = cleaned_df['date'].dt.day_name()
    
    print("✓ Added time-based columns (month, year, day_of_week)")
    
    print(f"Final cleaned dataset: {len(cleaned_df)} rows")
    
    return cleaned_df


if __name__ == "__main__":
    # Test the function
    from load_data import load_sales_data
    
    raw_data = load_sales_data("../data/raw_sales.csv")
    if raw_data is not None:
        cleaned = clean_sales_data(raw_data)
        print(f"\nCleaned data sample:\n{cleaned.head()}")
