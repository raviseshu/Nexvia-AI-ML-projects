import argparse
from pathlib import Path

import pandas as pd
import torch
import mlflow
import yaml
from sklearn.metrics import average_precision_score, roc_auc_score
from torch_geometric.data import Data

from src.graph.build_graph import build_transaction_graph
from src.graph.gnn_model import FraudGNN


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", default="configs/gnn.yaml")
    parser.add_argument("--data", default="data/processed/features.parquet")
    args = parser.parse_args()

    with open(args.config) as f:
        config = yaml.safe_load(f)

    df = pd.read_parquet(args.data)
    graph: Data = build_transaction_graph(df)

    model = FraudGNN(
        input_dim=graph.num_node_features,
        hidden_channels=config["hidden_channels"],
        dropout=config["dropout"],
    )

    optimizer = torch.optim.Adam(
        model.parameters(),
        lr=config["learning_rate"],
    )
    criterion = torch.nn.BCEWithLogitsLoss()

    mlflow.set_tracking_uri(config["mlflow"]["tracking_uri"])
    mlflow.set_experiment(config["mlflow"]["experiment_name"])

    with mlflow.start_run():
        model.train()
        for epoch in range(config["epochs"]):
            optimizer.zero_grad()
            logits = model(graph.x, graph.edge_index)
            loss = criterion(logits, graph.y.float())
            loss.backward()
            optimizer.step()

            if epoch % 5 == 0:
                mlflow.log_metric("loss", float(loss.item()), step=epoch)

        model.eval()
        with torch.no_grad():
            probabilities = torch.sigmoid(model(graph.x, graph.edge_index)).numpy()

        labels = graph.y.numpy()
        metrics = {
            "pr_auc": average_precision_score(labels, probabilities),
            "roc_auc": roc_auc_score(labels, probabilities),
        }

        mlflow.log_metrics(metrics)
        Path("models").mkdir(exist_ok=True)
        torch.save(model.state_dict(), "models/gnn_fraud.pt")

        Path("results").mkdir(exist_ok=True)
        Path("results/gnn_metrics.json").write_text(
            __import__("json").dumps(metrics, indent=2)
        )

        print(metrics)


if __name__ == "__main__":
    main()
