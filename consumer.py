from kafka import KafkaConsumer
import json
import pickle
import pandas as pd

print("🚀 Consumer started")

# Load trained model
with open("fraud_model.pkl", "rb") as f:
    model = pickle.load(f)

# Kafka consumer
consumer = KafkaConsumer(
    'transactions',
    bootstrap_servers='localhost:9092',
    value_deserializer=lambda m: json.loads(m.decode('utf-8'))
)

for message in consumer:
    data = message.value

    print("📩 Received:", data)

    # 🔥 ONLY use Amount (matches real dataset)
    features = pd.DataFrame(
        [[data["amount"]]],
        columns=["Amount"]
    )

    prediction = model.predict(features)[0]

    if prediction == 1:
        print("🚨 ML FRAUD DETECTED:", data)
    else:
        print("✅ ML Normal:", data)