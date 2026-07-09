import joblib
import numpy as np

from config import SCALER_PATH

scaler = joblib.load(SCALER_PATH)


def preprocess(features: list) -> np.ndarray:
    """
    Convert input features into a NumPy array and apply feature scaling.

    Args:
        features (list): Customer feature values.

    Returns:
        numpy.ndarray: Scaled feature array.
    """

    features = np.array(features).reshape(1, -1)

    return scaler.transform(features)