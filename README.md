# Retail Sales Data Analysis Pipeline

A simple data analysis project for retail sales data. I built this to learn how to work with Pandas and create a complete data pipeline from raw data to insights.

## What This Project Does

This project takes raw sales data from a CSV file, cleans it up, analyzes it, and exports the results. It's basically a mini ETL (Extract, Transform, Load) pipeline that shows what you can do with sales data.

## Tools Used

- **Python** - Main programming language
- **Pandas** - For data manipulation and analysis
- **Matplotlib** - For simple charts 
- **CSV** - For data storage

Nothing too fancy here - just the basics to get the job done.

## Project Structure

```
data-project/
│
├── data/
│   ├── raw_sales.csv          # Original sales data (55 rows)
│   ├── cleaned_sales.csv      # Cleaned data (generated after running)
│   ├── sales_per_product.csv  # Analysis by product (generated)
│   ├── sales_per_day.csv      # Daily sales (generated)
│   └── analysis_summary.json  # Key metrics in JSON (generated)
│
├── src/
│   ├── load_data.py           # Loads the CSV file
│   ├── clean_data.py          # Cleans and preprocesses data
│   ├── analyze_data.py        # Calculates metrics and insights
│   ├── export_data.py         # Saves results to files
│   └── visualize_data.py      # Creates simple charts 
│
├── main.py                    # Runs the whole pipeline
└── requirements.txt           # Python dependencies
```

## How to Run

### 1. Install Dependencies

Open your terminal and run:

```bash
pip install -r requirements.txt
```

### 2. Run the Pipeline

From the project folder, run:

```bash
python main.py
```

That's it! The script will process everything and generate output files in the `data/` folder.

## What You'll Get

After running the pipeline, you'll see:

**Console Output:**
- Loading status
- Cleaning steps (missing values, duplicates, etc.)
- Analysis summary with key metrics
- Top 5 products by revenue
- Export confirmation

**Generated Files:**
- `cleaned_sales.csv` - The cleaned dataset with new columns (total_price, month, day_of_week, etc.)
- `sales_per_product.csv` - Revenue and units sold per product
- `sales_per_day.csv` - Daily sales trends
- `analysis_summary.json` - Key metrics in JSON format
- `sales_chart.png` - Visual charts showing sales trends (if you run the script)

## Example Output

Here's what the analysis looks like:

```
Total Revenue: $28,679.45
Total Items Sold: 308
Average Transaction: $521.44

TOP 5 PRODUCTS BY REVENUE:
1. Laptop Pro 15: $19,499.85 (15 units)
2. Monitor 27": $7,599.78 (19 units)
3. Mechanical Keyboard: $1,439.84 (16 units)
4. Wireless Mouse: $2,309.23 (77 units)
5. USB-C Hub: $1,149.77 (23 units)

Best Sales Day: Thursday
```

## Data Details

The dataset contains 55 rows of sales transactions with:
- **date** - When the sale happened
- **product_name** - What was sold
- **quantity** - How many items
- **price** - Price per item
- **customer_id** - Customer identifier

The cleaning step adds:
- `total_price` = quantity × price
- `month`, `year`, `day_of_week` - Extracted from date

## Things I Learned

While building this, I figured out:
- How to handle missing data properly
- Working with dates in Pandas
- GroupBy operations for aggregation
- Exporting to different formats (CSV, JSON)
- Structuring code into modules

## Future Improvements

Stuff I want to add next:

- [x] Add some visualizations (charts with Matplotlib) - DONE!
- [ ] Handle more edge cases in data cleaning
- [ ] Add unit tests
- [ ] Maybe connect to a real database instead of CSV
- [ ] Create a simple dashboard

## Notes

- The dataset is fake/synthetic but realistic
- Code is commented to explain what's happening
- Error handling is basic but works
- Feel free to use this as a starting point for your own projects!

---

Built with ❤️ while learning Data Engineering
