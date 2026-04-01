"""
Load raw sales data from CSV file.
Handles file reading and basic validation.
"""

import pandas as pd
import os


def load_sales_data(file_path):
    """
    Load sales data from a CSV file.
    
    Args:
        file_path (str): Path to the CSV file
        
    Returns:
        pd.DataFrame: Loaded dataframe or None if error
    """
    # Check if file exists
    if not os.path.exists(file_path):
        print(f"Error: File not found at {file_path}")
        return None
    
    try:
        # Load the CSV file
        df = pd.read_csv(file_path)
        print(f"✓ Successfully loaded {len(df)} rows from {file_path}")
        return df
    
    except Exception as e:
        print(f"Error loading file: {e}")
        return None


if __name__ == "__main__":
    # Test the function
    data = load_sales_data("data/raw_sales.csv")
    if data is not None:
        print(f"\nFirst few rows:\n{data.head()}")
