import pandas as pd

from src.features.engineering import add_amount_features, add_change_flags


def test_amount_features():
    df = pd.DataFrame(
        {
            "user_id": ["u1", "u1"],
            "amount": [100.0, 300.0],
        }
    )
    result = add_amount_features(df)
    assert result["user_avg_amount"].iloc[0] == 200.0
    assert result["amount_vs_user_avg"].iloc[0] == 0.5


def test_change_flags():
    df = pd.DataFrame(
        {
            "user_id": ["u1", "u1"],
            "device_id": ["d1", "d2"],
            "location": ["Delhi", "Delhi"],
            "transaction_time": ["2026-01-01", "2026-01-02"],
        }
    )
    result = add_change_flags(df)
    assert result["device_change_flag"].iloc[1] == 1
    assert result["location_change_flag"].iloc[1] == 0
