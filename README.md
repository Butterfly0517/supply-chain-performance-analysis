# Supply Chain Performance Analysis

A beginner-friendly portfolio project built with Python, Pandas, Streamlit and Plotly.

## Important data note
All records in `data/` are **synthetic demonstration data**, generated for this portfolio project. They do not represent a real company. Do not describe the results as real operational improvements.

## Features
- Order volume and delivery performance
- On-time delivery rate (OTD)
- Fill rate
- Average fulfillment time
- Freight cost by shipping mode
- Supplier OTD comparison
- Illustrative inventory reorder-point and days-of-inventory view

## Run locally (Windows)
1. Install Python 3.11 or newer from https://www.python.org/downloads/
   - During installation, tick **Add python.exe to PATH**.
2. Open the project folder in File Explorer.
3. Click the address bar, type `cmd`, and press Enter.
4. Run:

```bash
py -m venv .venv
.venv\Scripts\activate
py -m pip install -r requirements.txt
py -m streamlit run app.py
```

5. A browser tab should open at the local Streamlit address.

## Metric definitions
- OTD = delivered orders delivered on/before promised date / all delivered orders.
- Fill rate = total delivered quantity / total ordered quantity.
- Average fulfillment time = average calendar days from order date to delivery date, for delivered orders only.
- Days of inventory = on-hand quantity / average daily demand (illustrative snapshot).

## Project structure
- `app.py`: Streamlit dashboard
- `data/orders.csv`: synthetic order-line data
- `data/inventory.csv`: synthetic inventory snapshot
- `requirements.txt`: Python dependencies

## Suggested next steps
- Validate calculations and discuss denominator choices.
- Add an executive summary with evidence-based findings.
- Improve the dashboard design and document limitations.
