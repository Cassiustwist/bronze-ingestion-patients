import os
import pandas as pd
from dotenv import load_dotenv

load_dotenv()

DATA_DIR = os.getenv("DATA_DIR")
print("DATA_DIR =", DATA_DIR)

csv_path = os.path.join(DATA_DIR, "raw", "patients.csv")
print("Lendo arquivo:", csv_path)

df = pd.read_csv(csv_path)
print(df)
