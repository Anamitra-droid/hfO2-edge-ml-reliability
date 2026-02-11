\# HfO₂ Edge ML Reliability Prototype



\## Overview



This project presents a physics-informed machine learning prototype for early degradation detection in HfO₂ gate dielectric devices.  



The objective is to demonstrate how time-resolved leakage current data can be converted into computationally tractable features suitable for lightweight, edge-level anomaly detection.



This work aligns with the broader goal of proactive reliability assessment in semiconductor devices used in safety-critical systems.



---



\## Motivation



In semiconductor gate dielectrics such as HfO₂, early degradation often manifests as gradual acceleration in leakage current before catastrophic failure.  



Instead of waiting for breakdown, this prototype explores:



\- Detection of early leakage acceleration

\- Device-specific degradation trends

\- Low-complexity ML models suitable for edge deployment



---



\## Dataset



Since experimental long-duration degradation data is not yet available, a physics-informed synthetic dataset is generated.



\### Simulation Logic



For each device:



Normal devices:

I(t) = I₀ + a·t + noise



Degrading devices:

I(t) = I₀ + a·t + b·t² + noise



Where:

\- Linear term represents normal drift

\- Quadratic term represents accelerating degradation

\- Noise represents measurement fluctuation



Configuration:

\- 20 devices

\- 1000 time steps per device

\- 15 normal + 5 degrading devices



---



\## Feature Engineering



For each device, the following features are extracted:



\- Mean leakage current

\- Linear slope (trend estimation using polyfit)

\- Variance of leakage signal



These features are chosen for:

\- Physical interpretability

\- Low computational complexity

\- Suitability for edge devices



---



\## Model



A Logistic Regression classifier is trained to distinguish:



0 → Normal device  

1 → Early degrading device  



This model was selected because:



\- It is lightweight

\- It is interpretable

\- It is edge-friendly



---



\## Files



\- `generate\_data.py` → Generates synthetic leakage dataset

\- `train\_model.py` → Extracts features and trains ML model

\- `edge\_demo.py` → Simulates edge-level inference

\- `simulated\_leakage\_data.csv` → Generated dataset

\- `trained\_model.pkl` → Saved trained model



---



\## How to Run



1\. Install dependencies:

pip install numpy pandas scikit-learn matplotlib joblib



2\. Generate dataset:



3\. Train model:

python train\_model.py



4\. Run edge demo:

python edge\_demo.py



---



\## Future Scope



\- Integration with real experimental leakage data

\- Population-aware anomaly scoring

\- Deployment on embedded IoT nodes

\- Edge-intelligence optimization



---



\## Author



Anamitra Chattopadhyay  

Physics-informed reliability modeling and edge-oriented anomaly detection prototype.





