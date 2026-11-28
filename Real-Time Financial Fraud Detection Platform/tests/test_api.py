from fastapi.testclient import TestClient

from services.api.main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_score_transaction():
    payload = {
        "transaction_id": "txn_123",
        "user_id": "user_456",
        "card_id": "card_789",
        "device_id": "device_001",
        "merchant_id": "merchant_010",
        "amount": 250.75,
        "transaction_time": "2026-11-20T10:30:00Z",
        "location": "Bengaluru",
        "features": {
            "amount_vs_user_avg": 3.4,
            "txn_count_1h": 5,
            "txn_count_24h": 12,
            "device_change_flag": 1,
            "location_change_flag": 0,
        },
    }

    response = client.post("/score", json=payload)
    assert response.status_code == 200

    data = response.json()
    assert data["transaction_id"] == "txn_123"
    assert 0 <= data["fraud_probability"] <= 1
    assert data["risk_tier"] in {"low", "medium", "high"}
