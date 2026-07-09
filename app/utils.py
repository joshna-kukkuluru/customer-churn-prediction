import logging
import math
import os

os.makedirs("logs", exist_ok=True)

logging.basicConfig(
    filename="logs/app.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

EXPECTED_FEATURES = 32


def validate_input(data: dict):
    """
    Validate incoming JSON request before prediction.

    Args:
        data (dict): JSON payload.

    Returns:
        tuple:
            (True, features)
            or
            (False, error_message)
    """

    if data is None:
        return False, "Request body is missing."

    if "features" not in data:
        return False, "'features' key is required."

    features = data["features"]

    if not isinstance(features, list):
        return False, "'features' must be a list."

    if len(features) != EXPECTED_FEATURES:
        return False, f"Expected {EXPECTED_FEATURES} features."

    for index, value in enumerate(features):

        if value is None:
            return False, f"Feature {index + 1} cannot be null."

        if isinstance(value, str):
            if value.strip() == "":
                 return False, f"Feature {index + 1} cannot be empty."
            try:
                float(value)
            except ValueError:
                return False, f"Feature {index + 1} must be numeric."

        if isinstance(value, float) and math.isnan(value):
            return False, f"Feature {index + 1} contains NaN."

    return True, features


def log_message(level: str, message: str) -> None:
    
    """
    Log application messages.

    Args:
        level (str): Log level (info, warning, error).
        message (str): Message to be written to the log file.
    """

    if level == "info":
        logging.info(message)

    elif level == "warning":
        logging.warning(message)

    elif level == "error":
        logging.error(message)