# Feast Feature Repository

This directory defines features used consistently during training and online serving.

## Apply feature definitions

```bash
cd feature_repo
feast apply
```

## Materialize features

```bash
feast materialize-incremental $(date -u +"%Y-%m-%dT%H:%M:%S")
```

## Retrieve online features

```python
from feast import FeatureStore

store = FeatureStore(repo_path=".")
features = store.get_online_features(
    features=[
        "transaction_features:amount_vs_user_avg",
        "transaction_features:txn_count_1h",
        "transaction_features:device_change_flag",
        "transaction_features:location_change_flag",
    ],
    entity_rows=[{"user_id": "user_456"}],
).to_dict()
```
