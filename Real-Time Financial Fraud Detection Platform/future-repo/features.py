from feast import Entity, Field, FileSource, KafkaSource, FeatureView, ValueType
from feast.types import Float32, Int64, String
from datetime import timedelta


user = Entity(name="user_id", join_keys=["user_id"])

transaction_source = FileSource(
    name="transaction_features",
    path="data/processed/features.parquet",
    timestamp_field="event_timestamp",
)

transaction_features = FeatureView(
    name="transaction_features",
    entities=[user],
    ttl=timedelta(days=1),
    schema=[
        Field(name="amount", dtype=Float32),
        Field(name="amount_vs_user_avg", dtype=Float32),
        Field(name="txn_count_1h", dtype=Int64),
        Field(name="txn_count_24h", dtype=Int64),
        Field(name="device_change_flag", dtype=Int64),
        Field(name="location_change_flag", dtype=Int64),
        Field(name="user_avg_amount", dtype=Float32),
        Field(name="user_txn_count", dtype=Int64),
    ],
    source=transaction_source,
)
