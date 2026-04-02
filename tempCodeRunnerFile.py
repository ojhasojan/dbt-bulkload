from dotenv import load_dotenv
import os
import pandas as pd
from sqlalchemy import create_engine

# Load environment variables
load_dotenv()  # looks for .env in the same folder

# DB credentials
user = os.getenv("DB_USER")
password = os.getenv("DB_PASSWORD")
host = os.getenv("DB_HOST")
port = os.getenv("DB_PORT")
db = os.getenv("DB_NAME")

# Create SQLAlchemy engine
engine = create_engine(f"postgresql://{user}:{password}@{host}:{port}/{db}")

# CSV folder path
csv_folder = os.path.join(os.getcwd(), "data")

# Loop through CSV files
for file in os.listdir(csv_folder):
    if file.endswith(".csv"):
        table_name = file.replace(".csv", "")
        file_path = os.path.join(csv_folder, file)
        
        print(f"Loading {file_path} into table {table_name}...")
        
        df = pd.read_csv(file_path)
        df.to_sql(table_name, engine, schema="public", if_exists="replace", index=False)
        
        print(f"{table_name} uploaded successfully!")