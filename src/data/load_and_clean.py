import pandas as pd
import os

def load_raw_data(file_path='data/raw/enhanced_news.csv'):
    # Extract
    return pd.read_csv(file_path)

def clean_data(df):
    # Transform (using the exact logic you just tested!)
    df_clean = df.dropna().copy()
    df_clean['News_Headline'] = df_clean['News_Headline'].astype(str).str.strip().str.lower()
    
    sentiment_map = {'positive': 1, 'neutral': 0, 'negative': -1}
    df_clean['sentiment_score'] = df_clean['Sentiment'].map(sentiment_map)
    
    return df_clean

def save_processed(df, output_path='data/processed/cleaned_news.parquet'):
    # Load
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_parquet(output_path, index=False)
    print(f"Success! Processed {len(df)} records and saved to {output_path}")




def export_for_business(df):
    """Exports data for Excel stakeholders and Snowflake cloud upload."""
    
    # 1. Save for Excel (The Business Hand-Off)
    excel_path = 'outputs/dashboards/business_report.xlsx'
    os.makedirs(os.path.dirname(excel_path), exist_ok=True)
    df.to_excel(excel_path, index=False)
    print(f"Excel report generated at {excel_path}")
    
    # 2. Save a clean CSV for our Snowflake Cloud Data Warehouse upload
    snowflake_path = 'outputs/dashboards/snowflake_upload.csv'
    df.to_csv(snowflake_path, index=False)
    print(f"Snowflake ready-file generated at {snowflake_path}")