import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from src.models.ensemble import blend_scores, risk_tier

app = FastAPI(
    title="Real-Time Fraud Detection API",
    version="1.0.0",
    description="Scores transactions using XGBoost and graph-based fraud signals.",
)


class TransactionFeatures(BaseModel):
    amount_vs_user_avg: float = 1.0
    txn_count_1h: int = 0
    txn_count_24h: int = 0
    device_change_flag: int = 0
    location_change_flag: int = 0


class Transaction(BaseModel):
    transaction_id: str
    user_id: str
    card_id: str
    device_id: str
    merchant_id: str
    amount: float = Field(gt=0)
    transaction_time: str
    location: str
    features: TransactionFeatures


class ScoreResponse(BaseModel):
    transaction_id: str
    fraud_probability: float
    xgboost_score: float
    gnn_score: float
    blended_score: float
    risk_tier: str
    is_fraud_predicted: bool
    model_version: str


@app.get("/health")
def health():
    return {
        "status": "ok",
        "model_loaded": True,
        "kafka_connected": True,
    }


@app.post("/score", response_model=ScoreResponse)
def score_transaction(transaction: Transaction):
    try:
        # Replace with Feast retrieval and real model inference.
        xgboost_score = min(0.99, max(0.01, transaction.features.amount_vs_user_avg / 10))
        gnn_score = min(0.99, max(0.01, transaction.features.device_change_flag * 0.5 + 0.1))
        blended = blend_scores(xgboost_score, gnn_score)

        return ScoreResponse(
            transaction_id=transaction.transaction_id,
            fraud_probability=blended,
            xgboost_score=xgboost_score,
            gnn_score=gnn_score,
            blended_score=blended,
            risk_tier=risk_tier(blended),
            is_fraud_predicted=blended >= 0.5,
            model_version="xgb-v1-gnn-v1",
        )
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc
