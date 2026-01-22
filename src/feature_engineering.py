def add_features(df):
    df["Tenure_Risk"] = df["tenure"].apply(lambda x: 1 if x < 12 else 0)
    return df
