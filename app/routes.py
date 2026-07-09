import joblib

from flask import Blueprint, jsonify, request

from config import APP_NAME, COLUMNS_PATH
from prediction import predict_customer
from utils import log_message, validate_input

columns = joblib.load(COLUMNS_PATH)

api = Blueprint("api", __name__)


@api.route("/")
def home():
    return jsonify({
        "application": APP_NAME,
        "version": "1.0.0",
        "author": "Joshna K",
        "status": "Running",
        "available_endpoints": {
            "GET": [
                "/",
                "/health",
                "/features"
            ],
            "POST": [
                "/predict"
            ]
        }
    })


@api.route("/health")
def health():
    return jsonify({
    "status": "healthy",
    "message": "API is running successfully."
    })


@api.route("/features")
def features():

    return jsonify({
        "total_features": len(columns),
        "feature_names": list(columns)
    })


@api.route("/predict", methods=["POST"])
def predict():

    data = request.get_json()

    valid, result = validate_input(data)

    if not valid:

        return jsonify({
            "status": "error",
            "message": result
        }), 400

    try:

        log_message("info", "Prediction request received")

        prediction = predict_customer(result)

        log_message("info", f"Prediction completed: {prediction}")

        return jsonify({
            "status": "success",
            "prediction": prediction
        }), 200

    except Exception as e:

        log_message(
            "error",
            f"Prediction Error: {str(e)}"
        )
        return jsonify({
            "status": "error",
            "message": "Internal Server Error"
        }), 500