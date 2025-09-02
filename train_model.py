import pandas as pd
from sklearn.ensemble import IsolationForest
import joblib

# 1. Load dataset
df = pd.read_csv("honeypot_dataset.csv")

print("✅ Dataset loaded with shape:", df.shape)

# 2. Clean numeric columns (remove commas, convert to int)
for col in ["Total Flows", "Total Unique Src IPs", "Total Bytes", "Total Packets",
            "TCP Flows", "UDP Flows", "ICMP Flows", "ARP Flows", "SCTP Flows", "UDT Flows"]:
    df[col] = df[col].astype(str).str.replace(",", "").astype(int)

# 3. Select numeric features
feature_cols = ["Total Flows", "Total Unique Src IPs", "Total Bytes", "Total Packets",
                "TCP Flows", "UDP Flows", "ICMP Flows", "ARP Flows", "SCTP Flows", "UDT Flows"]

X = df[feature_cols]

print("📊 Using features:", feature_cols)

# 4. Train Isolation Forest
model = IsolationForest(
    n_estimators=100,
    contamination=0.25,  # assume ~25% anomalies
    random_state=42
)
model.fit(X)

# 5. Save model
joblib.dump(model, "honeypot_model.pkl")
print("✅ Model trained and saved as honeypot_model.pkl")
