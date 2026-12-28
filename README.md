Pakistan Macroeconomic & Inflation Explorer

An interactive data analytics web application built in Python with Streamlit to explore historical inflation, GDP growth, and unemployment trends in Pakistan.

Overview

Static charts make it difficult to inspect specific economic windows or compare indicators across regimes. This application fetches live public macroeconomic data from the World Bank, caches the processed dataset, and provides interactive year-range filtering, KPI summary cards, and multi-series trend charts.

Features

• Live Data Ingestion: Pulls and caches CPI inflation, GDP growth, and unemployment series via pandas-datareader.
• Interactive Filtering: Sidebar year-range slider dynamically updates KPI metrics, charts, and data tables.
• Clean Modular Architecture: Built entirely as a standalone Python application (app.py) with pinned dependencies (requirements.txt).

How to Run Locally

1. Install dependencies:
pip install -r requirements.txt
2. Launch the Streamlit app:
streamlit run app.py
