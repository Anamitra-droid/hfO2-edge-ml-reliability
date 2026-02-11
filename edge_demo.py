import joblib
import pandas as pd

model = joblib.load("trained_model.pkl")

new_device = pd.DataFrame({
    "mean_leakage": [1.2e-6],
    "slope": [1.5e-9],
    "variance": [2e-8]
})

prediction = model.predict(new_device)

if prediction[0] == 1:
    print("⚠ Early degradation detected.")
else:
    print("Device operating normally.")
