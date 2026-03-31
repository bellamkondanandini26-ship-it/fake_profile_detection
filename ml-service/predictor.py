"""
ML model predictor.
Loads a trained RandomForestClassifier and returns predictions.
"""

import os
import pickle
import logging
import numpy as np

logger = logging.getLogger(__name__)

# Global model cache
_model = None
_model_path = os.path.join(os.path.dirname(__file__), "model", "fake_profile_model.pkl")


def _load_model():
    """Lazy-load the trained model from disk."""
    global _model
    if _model is None:
        if not os.path.exists(_model_path):
            raise FileNotFoundError(
                f"Model file not found at {_model_path}. "
                "Run 'python train_model.py' first to train the model."
            )
        with open(_model_path, "rb") as f:
            _model = pickle.load(f)
        logger.info("ML model loaded successfully")
    return _model


def predict(features: np.ndarray) -> dict:
    """
    Predict whether a profile is FAKE or REAL.

    Args:
        features: numpy array of shape (1, n_features)

    Returns:
        dict with 'prediction' (str) and 'confidence' (float 0-100)
    """
    model = _load_model()

    # Get prediction and probability
    pred = model.predict(features)[0]
    probabilities = model.predict_proba(features)[0]

    # Class mapping: 0 = REAL, 1 = FAKE
    prediction = "FAKE" if pred == 1 else "REAL"
    confidence = round(float(max(probabilities)) * 100, 2)

    logger.info(f"Prediction: {prediction} (confidence: {confidence}%)")

    return {
        "prediction": prediction,
        "confidence": confidence,
    }
