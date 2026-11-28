import argparse
from pathlib import Path

import pandas as pd

from src.features.engineering import build_features


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()

    df = pd.read_csv(args.input)
    features = build_features(df)

    Path(args.output).parent.mkdir(parents=True, exist_ok=True)
    features.to_parquet(args.output, index=False)
    print(f"Saved {len(features)} feature rows to {args.output}")


if __name__ == "__main__":
    main()
