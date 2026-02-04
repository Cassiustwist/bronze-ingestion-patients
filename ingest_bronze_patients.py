import os
import pandas as pd
from dotenv import load_dotenv

load_dotenv()

DATA_DIR = os.getenv("DATA_DIR")

raw_path = os.path.join(DATA_DIR, "raw", "patients.csv")
bronze_path = os.path.join(DATA_DIR, "bronze", "bronze_patients.csv")

# leitura do CSV bruto
df = pd.read_csv(raw_path)

print("✅ Arquivo carregado com sucesso")
print(f"📊 Total de linhas: {len(df)}")
print(f"📋 Colunas: {list(df.columns)}")

# garante que a pasta bronze existe
os.makedirs(os.path.dirname(bronze_path), exist_ok=True)

# salvando na camada bronze
df.to_csv(bronze_path, index=False)

print(f"🟫 Bronze salvo em: {bronze_path}")


