# MarketWatch ETL Dashboard
## Overview

MarketWatch is an end-to-end Data Engineering project that automates competitor product monitoring.

The pipeline collects publicly available product data, cleans and standardizes it, stores it in a database, and presents business insights through an interactive dashboard.

This helps businesses monitor pricing trends, product availability, and ratings to support faster market decisions.

## Business Problem

Businesses often need competitor product intelligence but manual tracking is slow, repetitive, and inefficient.

This project solves that problem by building an automated ETL pipeline with a live dashboard.

## Features

- Web scraping with pagination support
- Handles missing values and failures gracefully
- Data cleaning and standardization
- SQLite database integration
- Interactive Streamlit dashboard
- Search and filter options
- KPI metrics (total products, average price, highest price)
- AI insights section for pricing recommendations
- Automated refresh script (`scheduler.py`)

## Tech Stack

- Python
- Requests
- BeautifulSoup
- Pandas
- SQLite
- Streamlit
- Schedule

## Project Structure

MarketWatch/
│── scraper.py
│── cleaner.py
│── db.py
│── app.py
│── scheduler.py
│── requirements.txt
│── README.md
│── raw.csv
│── clean.csv
│── marketwatch.db

## How to Run Locally

### Install dependencies

pip install -r requirements.txt

### Run ETL Pipeline

python scraper.py  
python cleaner.py  
python db.py

### Launch Dashboard

python -m streamlit run app.py

## Automation

A scheduler script is included to refresh the pipeline automatically at a configured time.

(Optional)

python scheduler.py

## AI Layer

An intelligent insights section summarizes market pricing trends, top-rated products, and pricing recommendations for business users.

## Dashboard Insights

- Total products tracked
- Average market price
- Highest priced product
- Product search
- Rating filter
- Price chart
- AI recommendations

## Future Improvements

- PostgreSQL integration
- Cloud deployment
- Real-time alerts
- AI price prediction
- Email reports

## Author

Diya Khanna