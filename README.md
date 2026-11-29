# RetailIQ
Interactive retail analytics portfolio demo using Python, Pandas, SQLite, Streamlit and Plotly. The 2,000 transactions are synthetic, not actual business records.

## Run locally
Install Python 3.10+ and open this folder in a terminal.

```sh
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

## Features
Revenue, profit, orders and margin KPIs; date, region and category filters; monthly, category, product and regional charts; dynamic findings; CSV export. The SQL file provides additional example queries for a sales table. The app loads the CSV into an in-memory SQLite database for product aggregation.

## Data and methodology
Each row represents one simulated order. Revenue is quantity times discounted unit price; profit subtracts product cost (not operating expenses). Profit margin is total profit divided by total revenue. Run `python generate_data.py` to recreate the seeded dataset. Results illustrate the workflow and do not establish real-world business findings.

## Portfolio and interview preparation
AI-assisted starter project. Run, test and customize before publishing. Explain how filters work, why weighted profit margin is used, how GROUP BY aggregates rows, and why synthetic data limits conclusions. Power BI is not included.
