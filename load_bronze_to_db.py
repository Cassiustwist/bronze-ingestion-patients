import os
import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine, text

load_dotenv()

# Paths
DATA_DIR = os.getenv("DATA_DIR", "data")
bronze_path = os.path.join(DATA_DIR, "bronze", "bronze_patients.csv")

# DB config
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = os.getenv("DB_PORT", "5432")
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASS = os.getenv("DB_PASS")
DB_SCHEMA = os.getenv("DB_SCHEMA", "bronze")
DB_TABLE = os.getenv("DB_TABLE", "patients")

# Basic validations
if not DB_NAME or not DB_USER or not DB_PASS:
    raise ValueError("DB_NAME, DB_USER e DB_PASS precisam estar definidos no .env")

if not os.path.exists(bronze_path):
    raise FileNotFoundError(f"Arquivo bronze não encontrado: {bronze_path}")

df = pd.read_csv(bronze_path)
if df.empty:
    raise ValueError("Arquivo bronze está vazio. Nada para carregar no banco.")

# Create engine and load
engine = create_engine(
    f"postgresql+psycopg2://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

# Create schema if needed
with engine.begin() as conn:
    conn.execute(text(f"CREATE SCHEMA IF NOT EXISTS {DB_SCHEMA}"))

# Load table (training mode: replace)
df.to_sql(
    name=DB_TABLE,
    con=engine,
    schema=DB_SCHEMA,
    if_exists="replace",
    index=False
)

print(f"✅ Carregado com sucesso em {DB_NAME}: {DB_SCHEMA}.{DB_TABLE} (linhas: {len(df)})")
