import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import pickle

print("📥 Loading dataset...")

df = pd.read_csv("creditcard.csv")

# Reduce size for faster training
df = df.sample(n=20000, random_state=42)

# Features + label
X = df[["Amount"]]
y = df["Class"]

print("🧠 Training model...")

model = RandomForestClassifier(n_estimators=50)
model.fit(X, y)

# Save model
with open("fraud_model.pkl", "wb") as f:
    pickle.dump(model, f)

print("✅ Real model trained and saved")