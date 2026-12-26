# Restaurant Analytics — Interactive Dashboard

A college mini-project dashboard based on the supplied synthetic restaurant-analysis code.

## Features
- KPI cards: restaurant count, average rating, average cost for two, votes, online-order share
- Sidebar filters for location, cuisine, restaurant type, rating, cost, online ordering and table booking
- Interactive Plotly charts
- Top-rated and popularity-ranked restaurants
- Auto-updating insights
- Searchable/filterable data explorer and CSV export
- Reproducible sample dataset generated using NumPy seed `42`

## Important note
The data is synthetically generated for demonstration. It is not live data and should not be presented as real Zomato data.

## Run on Windows (PowerShell)
1. Extract the ZIP and open the extracted folder in VS Code.
2. Open Terminal in that folder.
3. Create a virtual environment:
   ```powershell
   py -m venv .venv
   ```
4. Activate it:
   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```
   If PowerShell blocks activation, use:
   ```powershell
   .\.venv\Scripts\python.exe -m pip install -r requirements.txt
   .\.venv\Scripts\python.exe -m streamlit run app.py
   ```
5. Install dependencies:
   ```powershell
   python -m pip install -r requirements.txt
   ```
6. Start dashboard:
   ```powershell
   python -m streamlit run app.py
   ```
7. Streamlit will print a local URL, usually `http://localhost:8501`. Open it in your browser.

## Project files
- `app.py` — interactive dashboard
- `requirements.txt` — Python dependencies
- `README.md` — setup and submission notes

## Suggested college explanation
"This project explores a reproducible synthetic dataset of 50 restaurants. It uses Pandas for data preparation and calculated fields, Streamlit for dashboard controls and layout, and Plotly for interactive charts. Filters update the KPIs, charts, rankings and exported data."
