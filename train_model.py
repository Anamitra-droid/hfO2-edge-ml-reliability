import pandas as pd
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
import joblib

data = pd.read_csv("simulated_leakage_data.csv")

features = []

for device in data["device_id"].unique():
    df = data[data["device_id"] == device]
    
    slope = np.polyfit(df["time"], df["leakage_current"], 1)[0]
    mean_leakage = df["leakage_current"].mean()
    variance = df["leakage_current"].var()
    
    features.append({
        "device_id": device,
        "mean_leakage": mean_leakage,
        "slope": slope,
        "variance": variance,
        "label": df["label"].iloc[0]
    })

feature_df = pd.DataFrame(features)

X = feature_df[["mean_leakage", "slope", "variance"]]
y = feature_df["label"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42
)

model = LogisticRegression()
model.fit(X_train, y_train)

predictions = model.predict(X_test)

print(classification_report(y_test, predictions))

joblib.dump(model, "trained_model.pkl")
print("Model saved successfully.")
