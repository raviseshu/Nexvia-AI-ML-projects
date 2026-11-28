import argparse
import json
import time
from pathlib import Path

import pandas as pd
from kafka import KafkaProducer


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--topic", default="transactions")
    parser.add_argument("--bootstrap", default="localhost:9092")
    parser.add_argument("--speed", type=float, default=10, help="Transactions per second")
    args = parser.parse_args()

    producer = KafkaProducer(
        bootstrap_servers=args.bootstrap,
        value_serializer=lambda value: json.dumps(value).encode("utf-8"),
    )

    df = pd.read_csv(args.input)
    delay = 1 / args.speed if args.speed > 0 else 0

    for row in df.to_dict(orient="records"):
        producer.send(args.topic, value=row)
        if delay:
            time.sleep(delay)

    producer.flush()
    producer.close()


if __name__ == "__main__":
    main()
