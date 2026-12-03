import os
import json
import joblib
import numpy as np
import pandas as pd


# Required input features
FEATURES = [
    "Type",
    "Air temperature [K]",
    "Process temperature [K]",
    "Rotational speed [rpm]",
    "Torque [Nm]",
    "Tool wear [min]"
]


def model_fn(model_dir):
    """Load the trained model and preprocessing transformer."""

    model = joblib.load(
        os.path.join(model_dir, "final_xgboost_model.pkl")
    )

    preprocessor = joblib.load(
        os.path.join(model_dir, "preprocessor.pkl")
    )

    return {
        "model": model,
        "preprocessor": preprocessor
    }


def input_fn(request_body, content_type):
    """Convert incoming JSON readings into a DataFrame."""

    if content_type != "application/json":
        raise ValueError("Content type must be application/json")

    data = json.loads(request_body)

    if isinstance(data, dict):
        data = [data]

    for record in data:
        if not isinstance(record, dict):
            raise ValueError("Each input must be a JSON object")

        missing = [
            feature for feature in FEATURES
            if feature not in record
        ]

        if missing:
            raise ValueError(f"Missing required fields: {missing}")

        if record["Type"] not in ["L", "M", "H"]:
            raise ValueError("Type must be L, M, or H")

        for feature in FEATURES[1:]:
            value = record[feature]

            if isinstance(value, bool):
                raise ValueError(f"{feature} must be numeric")

            try:
                numeric_value = float(value)
            except (TypeError, ValueError):
                raise ValueError(f"{feature} must be numeric")

            if not np.isfinite(numeric_value):
                raise ValueError(f"{feature} must be finite")

            record[feature] = numeric_value

    return pd.DataFrame(data)[FEATURES]


def predict_fn(input_data, artifacts):
    """Generate machine-failure predictions."""

    processed_data = artifacts["preprocessor"].transform(input_data)

    predictions = artifacts["model"].predict(processed_data)

    return predictions


def output_fn(prediction, accept):
    """Return predictions as JSON."""

    results = [
        {
            "prediction": int(value),
            "result": (
                "Machine Failure Detected"
                if value == 1
                else "No Machine Failure Detected"
            )
        }
        for value in prediction
    ]

    return json.dumps(results), "application/json"