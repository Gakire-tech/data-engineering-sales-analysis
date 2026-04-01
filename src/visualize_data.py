"""
Simple visualization of sales data.
Bonus script - basic charts using Matplotlib.
"""

import pandas as pd
import matplotlib.pyplot as plt


def create_simple_charts():
    """
    Create basic charts from the cleaned sales data.
    """
    # Load cleaned data
    try:
        df = pd.read_csv("data/cleaned_sales.csv")
    except FileNotFoundError:
        print("Error: Please run main.py first to generate cleaned_sales.csv")
        return
    
    # Convert date column back to datetime
    df['date'] = pd.to_datetime(df['date'])
    
    # Set up the plot style
    plt.style.use('default')
    
    # Create figure with 2 subplots
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))
    
    # Chart 1: Sales per Day
    daily_sales = df.groupby('date')['total_price'].sum()
    ax1.plot(daily_sales.index, daily_sales.values, marker='o', linewidth=2, markersize=4)
    ax1.set_title('Daily Sales Trend', fontsize=12, fontweight='bold')
    ax1.set_xlabel('Date')
    ax1.set_ylabel('Revenue ($)')
    ax1.tick_params(axis='x', rotation=45)
    ax1.grid(True, alpha=0.3)
    
    # Chart 2: Sales by Product
    product_sales = df.groupby('product_name')['total_price'].sum().sort_values()
    colors = ['#2ecc71', '#3498db', '#e74c3c', '#f39c12', '#9b59b6']
    bars = ax2.barh(product_sales.index, product_sales.values, color=colors[:len(product_sales)])
    ax2.set_title('Revenue by Product', fontsize=12, fontweight='bold')
    ax2.set_xlabel('Revenue ($)')
    ax2.set_ylabel('Product')
    
    # Add value labels on bars
    for bar, value in zip(bars, product_sales.values):
        ax2.text(value + 200, bar.get_y() + bar.get_height()/2, 
                f'${value:,.0f}', va='center', fontsize=9)
    
    plt.tight_layout()
    
    # Save the chart
    plt.savefig('data/sales_chart.png', dpi=300, bbox_inches='tight')
    print("✓ Chart saved as data/sales_chart.png")
    
    # Also show it (if running interactively)
    plt.show()


if __name__ == "__main__":
    print("Creating sales visualizations...")
    create_simple_charts()
    print("Done!")
