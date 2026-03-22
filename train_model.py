import pandas as pd
from sklearn.tree import DecisionTreeRegressor
import pickle

# Load data
data = pd.read_csv("data.csv")

X = data.drop("cost", axis=1)
y = data["cost"]

# Better model
model = DecisionTreeRegressor(max_depth=10)
model.fit(X, y)

# Save model
with open("model.pkl", "wb") as f:
    pickle.dump(model, f)

print("Improved model trained!")
