# Data

This folder is intentionally empty in the repository.

Download one of the following datasets and place the CSV files under `data/raw/`:

- IEEE-CIS Fraud Detection
- PaySim synthetic mobile-money transactions
- Credit Card Fraud Detection
- Bank Account Fraud suite

Do not commit large CSV, Parquet, ZIP, or model files.

## Expected processed files

```text
data/processed/
├── features.parquet
├── reference_features.parquet
├── current_features.parquet
└── fraud_graph.pt
```
