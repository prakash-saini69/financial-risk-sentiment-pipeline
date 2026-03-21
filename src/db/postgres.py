import os
from sqlalchemy import create_engine
from dotenv import load_dotenv

# Load the passwords/URLs from the .env file
load_dotenv()

def load_to_postgres(df, table_name='news_sentiment'):
    """Uploads the dataframe directly into the local PostgreSQL database."""
    
    db_url = os.getenv('DB_URL')
    if not db_url:
        print("Error: DB_URL not found. Check your .env file!")
        return
    
    print(f"Connecting to database...")
    # Create the SQLAlchemy engine (the bridge to Postgres)
    engine = create_engine(db_url)
    
    # Push the data! 
    # if_exists='replace' means it will overwrite the table cleanly every time we run the ETL
    df.to_sql(table_name, engine, if_exists='replace', index=False)
    
    print(f"Success! {len(df)} rows loaded into PostgreSQL table '{table_name}'.")