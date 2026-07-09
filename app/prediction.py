import joblib

from config import MODEL_PATH
from preprocessing import preprocess

model = joblib.load(MODEL_PATH)


def predict_customer(features: list) -> int:
    """
    Preprocess customer features and predict churn.

    Args:
        features (list): Input customer features.

    Returns:
        int: Prediction (0 = Stay, 1 = Churn)
    """

    try:
        processed_features = preprocess(features)

        prediction = model.predict(processed_features)

        return int(prediction[0])

    except Exception as e:
        raise RuntimeError(f"Prediction Error: {e}") from e