import pandas as pd
import os

# load Data
def ingest_data():
    os.makedirs("ingested", exist_ok=True)
    fitur = pd.read_csv('A_fitur.csv')
    targets = pd.read_csv('A_targets.csv')
    
    # Menggabungkan berdasarkan Student_ID
    df = fitur.merge(targets, on='Student_ID')
    df.to_csv("ingested/combined_data.csv", index=False)
    print("Data Ingestion Selesai: ingested/combined_data.csv")

if __name__ == "__main__":
    ingest_data()
    
