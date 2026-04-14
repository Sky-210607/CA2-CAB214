import pandas as pd
import joblib
from sklearn.metrics import accuracy_score

def evaluate():
    df = pd.read_csv("data/processed/data_fe.csv")

    X = df.drop("Survived", axis=1)
    y = df["Survived"]

    model = joblib.load("models/model.pkl")

    preds = model.predict(X)

    print("Accuracy:", accuracy_score(y, preds))

if __name__ == "__main__":
    evaluate()