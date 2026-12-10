# Analytics Report & Insights Documentation

## Project overview
This project demonstrates how to turn structured retail sales data into a concise,
business-focused analytics report. It includes data validation, KPI calculation,
segmentation, visualizations, and documentation of findings.

## Dataset
`data/retail_sales.csv` is a synthetic practice dataset created for this project.
It contains order dates, regions, sales channels, products, categories, quantities,
unit prices, and discount percentages. It contains no real customer information.

## Repository structure
```text
Analytics_Report_Insights_Documentation/
├── data/
│   └── retail_sales.csv
├── notebooks/
│   └── analytics_report.ipynb
├── src/
│   └── analytics.py
├── README.md
├── requirements.txt
└── .gitignore
```

## Setup
Use Python 3.10 or later. From the repository folder:

```bash
python -m venv .venv
```

Activate the environment:
- Windows: `.venv\\Scripts\\activate`
- macOS/Linux: `source .venv/bin/activate`

Install packages:
```bash
pip install -r requirements.txt
```

## Run
Run the notebook:
```bash
jupyter notebook
```
Open `notebooks/analytics_report.ipynb` and run all cells in order.

Or run the script:
```bash
python src/analytics.py
```
The script prints summary metrics and saves charts to an `outputs/` directory.

## Analysis included
- Data structure, missing-value, and duplicate checks
- Data preparation and net-sales calculation after discounts
- Key performance indicators: order count, units sold, and net sales
- Category, region, and sales-channel comparisons
- Monthly sales trend visualization
- Executive-summary and recommendation writing prompts

## Important
The dataset is synthetic. Treat any results as practice analysis, not as claims
about a real company. Use the computed outputs from your run when writing final
findings and recommendations.
