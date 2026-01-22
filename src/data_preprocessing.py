import pandas as pd

def preprocess_data(path):
    df = pd.read_csv(path)
    df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")
    df.fillna(df.median(numeric_only=True), inplace=True)
    return df
