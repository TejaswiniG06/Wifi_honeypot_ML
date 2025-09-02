import random
import pandas as pd
import joblib

# Load trained model
model = joblib.load("honeypot_model.pkl")

feature_cols = ["Total Flows", "Total Unique Src IPs", "Total Bytes", "Total Packets",
                "TCP Flows", "UDP Flows", "ICMP Flows", "ARP Flows", "SCTP Flows", "UDT Flows"]

# Generate a random fake honeypot summary (like a new day of logs)
new_data = {
    "Total Flows": random.randint(20000, 800000),
    "Total Unique Src IPs": random.randint(5000, 30000),
    "Total Bytes": random.randint(1_000_000, 200_000_000),
    "Total Packets": random.randint(50_000, 1_000_000),
    "TCP Flows": random.randint(1000, 700000),
    "UDP Flows": random.randint(1000, 10000),
    "ICMP Flows": random.randint(100, 10000),
    "ARP Flows": random.randint(200, 300),
    "SCTP Flows": random.randint(0, 20),
    "UDT Flows": random.randint(0, 10),
}

df = pd.DataFrame([new_data])

print("\n📡 New honeypot traffic summary:")
print(df)

# Predict anomaly (-1=anomaly, 1=normal)
prediction = model.predict(df[feature_cols])[0]

if prediction == -1:
    print("🚨 Classified as: Malicious / Anomalous pattern")
else:
    print("✅ Classified as: Legitimate / Normal traffic")
