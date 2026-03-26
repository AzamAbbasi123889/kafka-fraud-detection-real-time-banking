import streamlit as st
import pickle
import pandas as pd
import random
import time

st.set_page_config(page_title="Fraud Detection", layout="wide")

st.title("💳 Real-Time Fraud Detection Dashboard")

# Load trained model
with open("fraud_model.pkl", "rb") as f:
    model = pickle.load(f)

fraud_list = []
normal_list = []

placeholder1 = st.empty()
placeholder2 = st.empty()

for i in range(50):
    # 🔥 Simulated transaction (for deployment)
    data = {
        "user_id": random.randint(1, 5),
        "amount": random.randint(100, 100000),
        "location": random.choice(["India", "US", "UK"])
    }

    # ✅ FIXED FEATURE (matches training)
    features = pd.DataFrame(
        [[data["amount"]]],
        columns=["Amount"]
    )

    prediction = model.predict(features)[0]

    if prediction == 1:
        fraud_list.append(data)
    else:
        normal_list.append(data)

    # Display Fraud Transactions
    with placeholder1.container():
        st.subheader("🚨 Fraud Transactions")
        if fraud_list:
            st.dataframe(pd.DataFrame(fraud_list))
        else:
            st.write("No fraud detected yet")

    # Display Normal Transactions
    with placeholder2.container():
        st.subheader("✅ Normal Transactions")
        if normal_list:
            st.dataframe(pd.DataFrame(normal_list))
        else:
            st.write("No normal transactions yet")

    time.sleep(1)