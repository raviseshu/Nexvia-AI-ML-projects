# Architecture

## Real-time scoring flow

1. A Kafka producer replays historical transactions as event messages.
2. The FastAPI consumer consumes messages from the `transactions` topic.
3. The service retrieves online features from Feast.
4. The XGBoost model produces a transaction-level fraud probability.
5. The graph module constructs or updates an account-device-card graph.
6. The GNN produces a graph-based fraud-risk score.
7. The ensemble module blends both scores.
8. High-risk transactions are written to an alert store.
9. Evidently AI monitors feature drift.
10. The Streamlit dashboard displays alerts, case status, and analyst feedback.

## Component responsibilities

| Component | Responsibility |
|---|---|
| Kafka producer | Replays transactions as JSON events |
| Kafka topic | Buffers transaction events |
| FastAPI consumer | Consumes events and exposes scoring API |
| Feast | Ensures consistent training and serving features |
| XGBoost | Learns transaction-level fraud patterns |
| PyTorch Geometric | Learns relationships among accounts, devices, and cards |
| Ensemble | Blends XGBoost and GNN scores |
| Evidently AI | Detects feature and prediction drift |
| MLflow | Tracks training runs, parameters, metrics, and artifacts |
| Streamlit | Provides analyst case-review dashboard |
| Kubernetes | Planned container orchestration layer |

## Graph design

Nodes:

- Account
- Card
- Device
- Merchant

Edges:

- Account used card
- Account used device
- Card used at merchant
- Device used by account

The GNN receives node features and edge connections, then predicts a fraud-risk score for an account or transaction-associated node.

## Data contracts

### Kafka transaction event

```json
{
  "transaction_id": "string",
  "user_id": "string",
  "card_id": "string",
  "device_id": "string",
  "merchant_id": "string",
  "amount": 0.0,
  "transaction_time": "ISO-8601 timestamp",
  "location": "string",
  "features": {
    "amount_vs_user_avg": 0.0,
    "txn_count_1h": 0,
    "device_change_flag": 0,
    "location_change_flag": 0
  }
}
```

### Fraud-score response

```json
{
  "transaction_id": "string",
  "fraud_probability": 0.0,
  "xgboost_score": 0.0,
  "gnn_score": 0.0,
  "blended_score": 0.0,
  "risk_tier": "low|medium|high",
  "is_fraud_predicted": false,
  "model_version": "string"
}
```
