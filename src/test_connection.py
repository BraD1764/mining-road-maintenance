import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text

load_dotenv()

engine = create_engine(os.getenv("DB_CONNECTION"))

with engine.connect() as conn:
    result = conn.execute(text("SELECT version();"))
    print("Connected:", result.fetchone()[0])