import numpy as np
import pandas as pd

np.random.seed(42)

num_devices = 20
time_steps = 1000

all_data = []

for device in range(num_devices):
    time = np.arange(time_steps)
    
    I0 = 1e-6 + np.random.normal(0, 1e-8)
    linear_drift = 1e-9
    
    if device < 15:
        leakage = I0 + linear_drift*time + np.random.normal(0, 1e-8, time_steps)
        label = 0
    else:
        quadratic_term = 1e-12
        leakage = I0 + linear_drift*time + quadratic_term*(time**2) + np.random.normal(0, 1e-8, time_steps)
        label = 1
    
    df = pd.DataFrame({
        "device_id": device,
        "time": time,
        "leakage_current": leakage,
        "label": label
    })
    
    all_data.append(df)

final_df = pd.concat(all_data)
final_df.to_csv("simulated_leakage_data.csv", index=False)

print("Data generation complete.")
