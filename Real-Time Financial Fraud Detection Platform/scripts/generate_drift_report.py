import argparse
import yaml

from monitoring.drift_monitor import create_retraining_trigger, generate_drift_report


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", default="configs/monitoring.yaml")
    args = parser.parse_args()

    with open(args.config) as f:
        config = yaml.safe_load(f)

    drift_detected = generate_drift_report(
        reference_path=config["reference_data"],
        current_path=config["current_data"],
        report_path=config["report_path"],
        drift_threshold=config["drift_threshold"],
    )

    if drift_detected:
        create_retraining_trigger(config["retraining_trigger_file"])
        print("Data drift detected. Retraining trigger created.")
    else:
        print("No significant data drift detected.")


if __name__ == "__main__":
    main()
