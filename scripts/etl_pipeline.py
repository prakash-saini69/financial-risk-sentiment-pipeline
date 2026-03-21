import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.data.load_and_clean import load_raw_data, clean_data, save_processed, export_for_business
from src.features.sentiment import compute_sentiment
from src.db.postgres import load_to_postgres

if __name__ == "__main__":
    print("Starting AI-Driven ETL Pipeline...")
    
    print("1. Extracting data...")
    raw_df = load_raw_data()
    
    print("2. Transforming and cleaning data...")
    cleaned_df = clean_data(raw_df)
    
    print("3. AI Phase: Computing market sentiment and risk signals...")
    analyzed_df = compute_sentiment(cleaned_df)
    
    print("4. Loading processed data (Parquet)...")
    save_processed(analyzed_df)
    
    print("5. Generating Business Exports (Excel & Snowflake CSV)...")
    export_for_business(analyzed_df)

    print("6. Loading data into PostgreSQL database...")
    load_to_postgres(analyzed_df)
    
    print("\nPipeline completed successfully! 🚀")
