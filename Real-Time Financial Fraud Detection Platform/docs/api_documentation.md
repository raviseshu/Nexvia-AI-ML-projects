# API Documentation

## Base URL

```text
http://localhost:8000
```

## Endpoints

### `GET /health`

Returns service health.

```bash
curl http://localhost:8000/health
```

Response:

```json
{
  "status": "ok",
  "model_loaded": true,
  "kafka_connected": true
}
```

### `POST /score`

Scores a single transaction.

```bash
curl -X POST http://localhost:8000/score \
  -H "Content-Type: application/json" \
  -d '{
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
      "device_change_flag": 1,
      "location_change_flag": 1
    }
  }'
```

### `GET /alerts`

Returns fraud alerts for analyst review.

```bash
curl http://localhost:8000/alerts
```

### `POST /alerts/{alert_id}/feedback`

Stores analyst feedback for model improvement.

```bash
curl -X POST http://localhost:8000/alerts/alert_123/feedback \
  -H "Content-Type: application/json" \
  -d '{"label": "fraud", "analyst": "analyst_01", "notes": "Confirmed fraudulent transaction"}'
```
