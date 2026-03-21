# End-to-End Financial Risk Analytics Pipeline

## Overview
Built an end-to-end data analytics pipeline to process financial news data and detect market risk signals using sentiment analysis. This project ingests raw financial text, cleans the data, applies AI-driven sentiment scoring, and visualizes high-risk market signals across multiple stock tickers.

![Dashboard Preview](dashboard_preview.png)

## Tech Stack
* **Data Engineering & ETL:** Python (Pandas, Numpy), `uv`
* **AI / NLP:** VADER Sentiment Analysis
* **Data Storage:** PostgreSQL (Local Schema), Snowflake (Cloud Simulation)
* **Reporting & Visualization:** Power BI, Excel

## Pipeline Architecture
1. **Extract:** Ingests raw financial news data (based on the academically validated Financial PhraseBank).
2. **Transform:** Cleans text, standardizes formats, and engineers synthetic entity tags (tickers/dates) to enable time-series architectural modeling.
3. **Analyze:** Utilizes VADER AI to calculate compound sentiment scores (-1.0 to 1.0) and automatically flags "High-Risk" market days (score < -0.5).
4. **Load:** Exports structured data to highly efficient Parquet files and generates `.xlsx` reports for stakeholder ad-hoc analysis.
5. **Visualize:** Interactive Power BI dashboard filtering daily sentiment trends and risk spikes by individual ticker.

## How to Run the Pipeline
1. Clone the repository.
2. Ensure you have `uv` installed.
3. Run the master ETL script from the root directory:
   `uv run python scripts/etl_pipeline.py`