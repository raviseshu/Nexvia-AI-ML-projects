import streamlit as st
import pandas as pd

st.set_page_config(page_title="Fraud Detection Analyst Dashboard", layout="wide")

st.title("Real-Time Fraud Detection Dashboard")
st.caption("Review fraud alerts, case status, and analyst feedback.")

alerts = pd.DataFrame(
    [
        {
            "alert_id": "alert_001",
            "transaction_id": "txn_123",
            "user_id": "user_456",
            "amount": 250.75,
            "fraud_probability": 0.87,
            "risk_tier": "high",
            "status": "open",
        },
        {
            "alert_id": "alert_002",
            "transaction_id": "txn_124",
            "user_id": "user_789",
            "amount": 45.00,
            "fraud_probability": 0.32,
            "risk_tier": "low",
            "status": "closed",
        },
    ]
)

st.subheader("Fraud Alerts")
st.dataframe(alerts, use_container_width=True)

st.subheader("Risk Distribution")
st.bar_chart(alerts["risk_tier"].value_counts())

st.subheader("Case Review")
selected_alert = st.selectbox("Select alert", alerts["alert_id"])
selected = alerts[alerts["alert_id"] == selected_alert].iloc[0]

st.write(f"**Transaction:** {selected.transaction_id}")
st.write(f"**User:** {selected.user_id}")
st.write(f"**Amount:** {selected.amount}")
st.write(f"**Fraud probability:** {selected.fraud_probability:.2%}")
st.write(f"**Risk tier:** {selected.risk_tier}")

status = st.selectbox("Update case status", ["open", "investigating", "closed"])
feedback = st.selectbox("Analyst feedback", ["fraud", "not_fraud", "needs_review"])
notes = st.text_area("Analyst notes")

if st.button("Save feedback"):
    st.success("Feedback saved locally. Connect this action to the API in production.")
