# 🛰️ WiFi Honeypot with Machine Learning

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![ML](https://img.shields.io/badge/Machine%20Learning-Isolation%20Forest-orange)

## 🔹 Overview
This project demonstrates how to use **honeypot traffic data** and **machine learning** to detect suspicious or malicious network behavior.  
We use the **Hornet-7 dataset** (publicly available honeypot logs) instead of capturing real WiFi packets, which require special hardware and root permissions.

The project trains an **Isolation Forest model** on honeypot traffic statistics such as:
- Total Flows  
- Unique Source IPs  
- Total Packets & Bytes  
- TCP, UDP, ICMP flows  

Then it simulates new honeypot traffic snapshots and classifies them as:
- ✅ **Normal traffic**  
- 🚨 **Suspicious / Malicious traffic**



## 🔹 Workflow
1. **Data Collection**  
   - Dataset: [Hornet-7 Honeypot Dataset](https://data.mendeley.com/datasets/w6yskg3ffy/3)  
   - Includes honeypot traffic from cities like Amsterdam, Bangalore, London, New York, etc.

2. **Preprocessing**  
   - Clean numeric values (remove commas).  
   - Select honeypot statistics as ML features.  

3. **Model Training**  
   - Algorithm: `IsolationForest` (unsupervised anomaly detection).  
   - Assumes ~25% anomalies in the dataset.  
   - Model saved as `honeypot_model.pkl`.

4. **Demo Simulation**  
   - Generates a random new traffic summary.  
   - Predicts **normal** or **anomalous** behavior.



## 🔹 Example Run


> python run_demo.py

📡 New honeypot traffic summary:
   Total Flows  Total Unique Src IPs  Total Bytes  Total Packets  TCP Flows  UDP Flows  ICMP Flows  ARP Flows  SCTP Flows  UDT Flows
0       543210                 19000     15000000         300000     500000       2500         800        250           2          0

🚨 Classified as: Malicious / Anomalous pattern


## 🔹 Tech Stack

* [Python 3.10+](https://www.python.org/)
* [Pandas](https://pandas.pydata.org/) – data handling
* [Scikit-learn](https://scikit-learn.org/stable/) – machine learning
* [Joblib](https://joblib.readthedocs.io/) – model persistence



## 🔹 Project Structure


wifi-honeypot-ml/
│── honeypot_dataset.csv   # real dataset (Hornet-7 sample)
│── train_model.py         # trains Isolation Forest model
│── run_demo.py            # simulates traffic & classifies it
│── requirements.txt       # dependencies
│── README.md              # project documentation




## 🔹 Setup & Run

### 1. Clone Repo


git clone https://github.com/yourname/wifi-honeypot-ml.git
cd wifi-honeypot-ml


### 2. Install Dependencies


py -m pip install -r requirements.txt


### 3. Train Model


py train_model.py


### 4. Run Demo


py run_demo.py


## 🔹 Future Improvements

* Collect live WiFi packet captures with `Scapy` or `Wireshark`.
* Extend features to include **ports, flags, timing patterns**.
* Deploy on a Raspberry Pi as a real **WiFi Honeypot trap**.
* Add visualization dashboards (matplotlib/plotly).


