# AIML-01: Real-Time Financial Fraud Detection Platform

A real-time fraud-detection platform that ingests transaction events through Kafka, scores them in milliseconds using an XGBoost model, detects connected fraud rings with a graph neural network, exposes predictions through FastAPI, monitors data drift with Evidently AI, and provides an analyst dashboard.

> **Status:** Core offline ML pipeline, API, Kafka producer/consumer, dashboard, tests, and documentation are included. The Kubernetes deployment and screen-recorded demo are **not completed** within the project timeline.

## Features

- IEEE-CIS Fraud Detection or PaySim dataset exploration
- Heavy class-imbalance analysis and handling
- Transaction velocity, amount-deviation, device-change, and location-change features
- Feature storage and retrieval using Feast
- XGBoost fraud-risk classification
- Precision-recall AUC, precision, recall, F1, and confusion-matrix evaluation
- MLflow experiment tracking
- Account-device-card graph construction
- Graph neural network using PyTorch Geometric
- Blended XGBoost + GNN fraud-risk score
- Kafka transaction producer and FastAPI scoring consumer
- Evidently AI data-drift reports and retraining trigger
- Streamlit analyst dashboard with alerts, case status, and feedback labels
- Dockerized services and Kubernetes manifests
- Unit and API tests

## Project Status

| Milestone | Status | Evidence |
|---|---|---|
| Dataset EDA and imbalance analysis | Completed | `notebooks/eda.ipynb` |
| Feature engineering | Completed | `src/features/` |
| Feast feature repository | Completed | `feature_repo/` |
| XGBoost training and evaluation | Completed | `scripts/train_xgboost.py`, MLflow screenshots |
| Graph construction and GNN training | Completed | `src/graph/`, `scripts/train_gnn.py` |
| Score blending | Completed | `src/models/ensemble.py` |
| Kafka producer | Completed | `services/producer/` |
| FastAPI scoring service | Completed | `services/api/` |
| Evidently drift monitoring | Completed | `monitoring/` |
| Streamlit dashboard | Completed | `dashboard/` |
| Docker setup | Completed | `docker/` |
| Kubernetes / Minikube deployment | Not completed | `k8s/` contains manifests and deployment instructions |
| Screen-recorded demo | Not completed | N/A |

## Architecture

```text
Transaction CSV / event replay
        |
        v
Kafka Producer
        |
        v
Kafka Topic: transactions
        |
        v
FastAPI Consumer Service
        |
        +--> Feast Feature Store
        |       |
        |       +--> Online features
        |
        +--> XGBoost fraud model
        |
        +--> Graph Neural Network
        |
        v
Blended fraud-risk score
        |
        +--> Alert queue / database
        +--> Evidently drift monitor
        |
        v
Streamlit Analyst Dashboard
```

## Repository Structure

```text
AIML-01-real-time-fraud-detection/
├── README.md
├── requirements.txt
├── environment.yml
├── .gitignore
├── LICENSE
├── Makefile
├── docker-compose.yml
├── configs/
├── data/
├── docs/
├── feature_repo/
├── monitoring/
├── notebooks/
├── scripts/
├── services/
├── src/
├── tests/
├── dashboard/
└── k8s/
```

## Tech Stack

- Python 3.10
- Pandas, NumPy, Scikit-learn
- XGBoost
- PyTorch and PyTorch Geometric
- Feast
- Apache Kafka
- FastAPI
- MLflow
- Evidently AI
- Streamlit
- Docker and Kubernetes
- pytest

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/<your-username>/<your-repo-name>.git
cd <your-repo-name>/AIML-01-real-time-fraud-detection
```

### 2. Create environment

```bash
conda create -n fraud-detection python=3.10 -y
conda activate fraud-detection
pip install -r requirements.txt
```

### 3. Download dataset

Download IEEE-CIS Fraud Detection or PaySim from Kaggle and place it under:

```text
data/raw/
```

Do not commit dataset archives or extracted CSV files.

### 4. Run EDA

```bash
jupyter lab notebooks/eda.ipynb
```

### 5. Engineer features

```bash
python scripts/build_features.py --input data/raw/transactions.csv --output data/processed/features.parquet
```

### 6. Apply Feast definitions

```bash
cd feature_repo
feast apply
cd ..
```

### 7. Train XGBoost

```bash
python scripts/train_xgboost.py --config configs/xgboost.yaml
```

### 8. Train GNN

```bash
python scripts/train_gnn.py --config configs/gnn.yaml
```

### 9. Start Kafka and API

```bash
docker compose up -d
uvicorn services.api.main:app --reload --port 8000
```

### 10. Replay transactions

```bash
python services/producer/producer.py --input data/raw/transactions.csv --topic transactions --speed 10
```

### 11. Run dashboard

```bash
streamlit run dashboard/app.py
```

### 12. Run tests

```bash
pytest -v
```

## API Documentation

### `POST /score`

Scores a transaction for fraud risk.

Request:

```json
{
  "transaction_id": "txn_123",
  "user_id": "user_456",
  "card_id": "card_789",
  "device_id": "device_001",
  "merchant_id": "merchant_010",
  "amount": 250.75,
  "transaction_time": "2026-11-20T10:30:00Z",
  "location": "Bengaluru",
  "features": {
    "amount_vs_user_avg": 3.4,
    "txn_count_1h": 5,
    "device_change_flag": 1,
    "location_change_flag": 1
  }
}
```

Response:

```json
{
  "transaction_id": "txn_123",
  "fraud_probability": 0.87,
  "xgboost_score": 0.82,
  "gnn_score": 0.91,
  "blended_score": 0.87,
  "risk_tier": "high",
  "is_fraud_predicted": true,
  "model_version": "xgb-v1-gnn-v1"
}
```

### `GET /health`

Returns service health status.

## Model Evaluation

Use precision-recall metrics because fraud is extremely rare.

| Model | PR-AUC | Precision | Recall | F1 | ROC-AUC |
|---|---:|---:|---:|---:|---:|
| XGBoost | Fill after training | Fill after training | Fill after training | Fill after training | Fill after training |
| GNN | Fill after training | Fill after training | Fill after training | Fill after training | Fill after training |
| Blended model | Fill after training | Fill after training | Fill after training | Fill after training | Fill after training |

Do not use accuracy as the primary metric because a model predicting “not fraud” for every transaction can achieve very high accuracy on an imbalanced dataset.

## Monitoring and Retraining

Evidently AI compares current transaction-feature distributions with a reference training dataset. When drift exceeds configured thresholds, the monitoring service creates a retraining trigger file or emits a retraining event.

Example thresholds:

```yaml
drift_threshold: 0.2
missing_value_threshold: 0.05
retraining_trigger_file: monitoring/retrain_trigger.json
```

## Kubernetes

The `k8s/` directory contains deployment, service, ConfigMap, and Kafka deployment manifests. Minikube deployment was not completed, but the manifests provide the intended deployment design.

```bash
minikube start
kubectl apply -f k8s/
kubectl get pods
kubectl port-forward svc/fraud-api 8000:8000
```

## Limitations

- The GNN is intended for connected fraud-ring detection and should be interpreted alongside transaction-level XGBoost output.
- Synthetic or public datasets may not fully represent production fraud patterns.
- Real-time latency depends on Kafka configuration, feature-store latency, model size, and hardware.
- Kubernetes deployment was not completed; manifests are included as the planned deployment design.
- The demo video was not completed.

## License

MIT License. See `LICENSE`.
