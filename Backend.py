from pathlib import Path
import joblib
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent

MODEL_PATH = BASE_DIR / "model.pkl"
SCALER_PATH = BASE_DIR/ "scaler.pkl"

# Load Linear Regression model only
model = joblib.load(MODEL_PATH)
scaler = joblib.load(SCALER_PATH)

# Check model
print("Loaded model:", type(model).__name__)


def predict_student(studytime, absences, G1, G2):

    try:
        features = pd.DataFrame([{
            "studytime": studytime,
            "absences": absences,
            "G1": G1,
            "G2": G2
        }])

        scaled_features = scaler.transform(features)
        
        scaled_features = pd.DataFrame(
        scaled_features,
        columns=features.columns
    )

        prediction = model.predict(scaled_features)

        return round(float(prediction[0]), 2)

    except Exception as e:
        raise ValueError(f"Prediction failed: {e}")