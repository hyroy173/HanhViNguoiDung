import pandas as pd

def load_data(path):
    return pd.read_csv(path)

def preprocess(df):
    df["time"] = pd.to_datetime(df["time"])
    df["hour"] = df["time"].dt.hour

    # Label học hành vi
    df["light_on"] = (df["light"] < 1500).astype(int)
    df["fan_on"] = ((df["temperature"] > 30) | (df["co2"] > 1000)).astype(int)

    X = df[["hour", "temperature", "light", "co2"]]

    return X, df["light_on"], df["fan_on"]