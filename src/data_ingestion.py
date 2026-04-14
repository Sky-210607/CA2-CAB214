import pandas as pd
import numpy as np
from faker import Faker

fake = Faker()

def generate_data(n=1000):
    data = []

    for _ in range(n):
        age = np.random.randint(1, 80)
        fare = np.random.uniform(10, 100)
        sex = np.random.choice(['male', 'female'])
        pclass = np.random.choice([1, 2, 3])

        survived = 1 if (sex == 'female' and pclass == 1) else np.random.choice([0, 1])

        data.append({
            "Age": age,
            "Fare": fare,
            "Sex": sex,
            "Pclass": pclass,
            "Survived": survived
        })

    return pd.DataFrame(data)

if __name__ == "__main__":
    df = generate_data()
    df.to_csv("data/raw/titanic_synthetic.csv", index=False)
    print("Dataset created")