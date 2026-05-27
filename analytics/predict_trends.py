import pandas as pd
from sklearn.linear_model import LinearRegression
import numpy as np

data = pd.read_csv("sample_data.csv")

X = np.array(range(len(data))).reshape(-1, 1)

y = data["people_count"]

model = LinearRegression()

model.fit(X, y)

future_hour = np.array([[10]])

prediction = model.predict(future_hour)

print(f"Predicted future crowd count: {prediction[0]:.2f}")