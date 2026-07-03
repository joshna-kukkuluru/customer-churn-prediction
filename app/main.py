from flask import Flask, request, jsonify
import joblib
import numpy as np
import pandas as pd

app = Flask(__name__)

model = joblib.load("../model/churn_model.pkl")
scaler = joblib.load("../model/scaler.pkl")
columns = joblib.load("../model/columns.pkl")



@app.route("/")
def home():
    return "Customer Churn Prediction API"


@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "healthy"
    })


@app.route("/predict", methods=["POST"])
def predict():

    data = request.get_json()

    features = np.array(data["features"]).reshape(1, -1)

    features = scaler.transform(features)

    prediction = model.predict(features)

    return jsonify({
        "prediction": int(prediction[0])
    })
@app.route("/features", methods=["GET"])
def features():
    return jsonify({
        "total_features": 32
    })


if __name__=="__main__":
    app.run(debug=True)