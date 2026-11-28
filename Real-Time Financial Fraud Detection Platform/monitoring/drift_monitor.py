import json
from pathlib import Path

import pandas as pd
from evidently.report import Report
from evidently.metric_preset import DataDriftPreset


def generate_drift_report(
    reference_path: str,
    current_path: str,
    report_path: str,
    drift_threshold: float = 0.2,
):
    reference = pd.read_parquet(reference_path)
    current = pd.read_parquet(current_path)

    report = Report(metrics=[DataDriftPreset()])
    report.run(reference_data=reference, current_data=current)

    Path(report_path).parent.mkdir(parents=True, exist_ok=True)
    report.save_html(report_path)

    result = report.as_dict()
    drift_share = result["metrics"][0]["result"].get("drift_share", 0.0)
    return drift_share >= drift_threshold


def create_retraining_trigger(path: str, reason: str = "data_drift_detected"):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump({"retrain": True, "reason": reason}, f, indent=2)
