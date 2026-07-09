import os
from dotenv import load_dotenv
from pathlib import Path

load_dotenv()


BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = os.path.join(BASE_DIR, "model", "churn_model.pkl")
SCALER_PATH = os.path.join(BASE_DIR, "model", "scaler.pkl")
COLUMNS_PATH = os.path.join(BASE_DIR, "model", "columns.pkl")

FLASK_DEBUG = os.getenv("FLASK_DEBUG", "False") == "True"
FLASK_PORT = int(os.getenv("FLASK_PORT", 5000))
APP_NAME = os.getenv("APP_NAME", "Customer Churn Prediction API")