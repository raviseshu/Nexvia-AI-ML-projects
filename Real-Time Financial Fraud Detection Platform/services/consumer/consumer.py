"""Planned Kafka consumer worker.

The FastAPI service exposes scoring, while this worker demonstrates the intended
background consumption design.
"""

import json
from kafka import KafkaConsumer


def consume(topic: str = "transactions", bootstrap: str = "localhost:9092"):
    consumer = KafkaConsumer(
        topic,
        bootstrap_servers=bootstrap,
        value_deserializer=lambda value: json.loads(value.decode("utf-8")),
        auto_offset_reset="earliest",
        group_id="fraud-scoring-service",
    )

    for message in consumer:
        transaction = message.value
        # Planned: retrieve Feast features, invoke XGBoost and GNN, store alert.
        print(transaction)


if __name__ == "__main__":
    consume()
