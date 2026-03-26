from kafka import KafkaProducer
import json
import random
import time

print("🚀 Producer started")

producer = KafkaProducer(
    bootstrap_servers='localhost:9092',
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

print("✅ Connected to Kafka")

while True:
    transaction = {
        "user_id": random.randint(1, 5),
        "amount": random.randint(100, 100000),
        "location": random.choice(["India", "US", "UK"]),
        "time": time.time()
    }

    print("Sending:", transaction)
    producer.send("transactions", transaction)
    producer.flush()
    time.sleep(2)