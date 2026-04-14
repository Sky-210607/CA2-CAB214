import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def eda():
    df = pd.read_csv("data/processed/data.csv")

    print(df.describe())

    sns.histplot(df['Age'])
    plt.savefig("notebooks/age_dist.png")

    sns.heatmap(df.corr(), annot=True)
    plt.savefig("notebooks/correlation.png")

if __name__ == "__main__":
    eda()