import pandas as pd

def preprocess():
    df = pd.read_csv("data/raw/titanic_synthetic.csv")

    # handle missing (none here but example)
    df.fillna(df.mean(numeric_only=True), inplace=True)

    # encode categorical
    df['Sex'] = df['Sex'].map({'male': 0, 'female': 1})

    df.to_csv("data/processed/data.csv", index=False)

if __name__ == "__main__":
    preprocess()