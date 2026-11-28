import argparse
import json
from pathlib import Path

import pandas as pd
import mlflow
import yaml
from sklearn.metrics import (
    average_precision_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
)
from sklearn.model_selection import train_test_split

from src.models.xgboost_model import FraudXGBoostModel


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", default="configs/xgboost.yaml")
    args = parser.parse_args()

    with open(args.config) as f:
        config = yaml.safe_load(f)

    df = pd.read_parquet(config["data_path"])
    target = config["target_column"]

    feature_columns = [
        "amount",
        "amount_vs_user_avg",
        "txn_count_1h",
        "txn_count_24h",
        "device_change_flag",
        "location_change_flag",
        "user_avg_amount",
        "user_txn_count",
    ]
    feature_columns = [column for column in feature_columns if column in df.columns]

    X = df[feature_columns]
    y = df[target]

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=config["test_size"],
        random_state=config["random_state"],
        stratify=y,
    )

    mlflow.set_tracking_uri(config["mlflow"]["tracking_uri"])
    mlflow.set_experiment(config["mlflow"]["experiment_name"])

    with mlflow.start_run():
        model = FraudXGBoostModel(config["model"])
        model.fit(X_train, y_train)

        probabilities = model.predict_proba(X_test)
        predictions = model.predict(X_test, config["threshold"])

        metrics = {
            "pr_auc": average_precision_score(y_test, probabilities),
            "precision": precision_score(y_test, predictions, zero_division=0),
            "recall": recall_score(y_test, predictions, zero_division=0),
            "f1": f1_score(y_test, predictions, zero_division=0),
            "roc_auc": roc_auc_score(y_test, probabilities),
        }

        mlflow.log_params(config["model"])
        mlflow.log_metrics(metrics)
        mlflow.sklearn.log_model(model.model, "xgboost_model")

        Path("models").mkdir(exist_ok=True)
        model.save("models/xgboost_fraud.pkl")
        Path("results").mkdir(exist_ok=True)
        Path("results/xgboost_metrics.json").write_text(
            json.dumps(metrics, indent=2)
        )

        print(json.dumps(metrics, indent=2))


if __name__ == "__main__":
    main()
