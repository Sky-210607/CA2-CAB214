import pandas as pd

def feature_engineering():
    df = pd.read_csv("data/processed/data.csv")

    df['Fare_per_age'] = df['Fare'] / (df['Age'] + 1)

    df.to_csv("data/processed/data_fe.csv", index=False)

if __name__ == "__main__":
    feature_engineering()