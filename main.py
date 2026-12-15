from pathlib import Path

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.preprocessing import LabelEncoder
import matplotlib.pyplot as plt

dataset_path = Path(__file__).resolve().with_name("Aden Housing Data.xlsx")
df = pd.read_excel(dataset_path)

df = df.dropna()

district_encoder = LabelEncoder()
df["district"] = district_encoder.fit_transform(df["district"])

TARGET_COLUMN = "price"

X = df.drop(TARGET_COLUMN, axis=1)
y = df[TARGET_COLUMN]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

model = LinearRegression()

model.fit(X_train, y_train)

y_pred = model.predict(X_test)

mae = mean_absolute_error(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print("MAE:", mae)
print("MSE:", mse)
print("R2 Score:", r2)

results = pd.DataFrame({
    "Actual": y_test,
    "Predicted": y_pred
})

print(results.head(10))

plt.figure(figsize=(8,6))
plt.scatter(y_test, y_pred)
plt.xlabel("Actual Prices")
plt.ylabel("Predicted Prices")
plt.title("Actual vs Predicted Prices")
plt.grid(True)
plt.show()

new_house = pd.DataFrame([{
    "area": 120,
    "rooms": 3,
    "bathrooms": 2,
    "age": 1,
    "district": district_encoder.transform(["Crater"])[0],
}], columns=X.columns)

predicted_price = model.predict(new_house)

print("Predicted Price:", predicted_price[0])
