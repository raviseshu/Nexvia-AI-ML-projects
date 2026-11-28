.PHONY: install test eda features train-xgb train-gnn api dashboard

install:
	pip install -r requirements.txt

test:
	pytest -v

eda:
	jupyter lab notebooks/eda.ipynb

features:
	python scripts/build_features.py --input data/raw/transactions.csv --output data/processed/features.parquet

train-xgb:
	python scripts/train_xgboost.py --config configs/xgboost.yaml

train-gnn:
	python scripts/train_gnn.py --config configs/gnn.yaml

api:
	uvicorn services.api.main:app --reload --port 8000

dashboard:
	streamlit run dashboard/app.py
