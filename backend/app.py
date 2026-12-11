
#Create the FastAPI backend


import pickle
import pandas as pd

from pathlib import Path
from fastapi import FastAPI, HTTPException

from backend.schemas import BearingPredictionInput


# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Model paths
MODEL_PATH = BASE_DIR / "models" / "automl_model.pkl"
TRANSFORMER_PATH = BASE_DIR / "models" / "transformer.pkl"


# Load trained model
with open(MODEL_PATH, "rb") as file:
    automl_model = pickle.load(file)


# Load preprocessing transformer
with open(TRANSFORMER_PATH, "rb") as file:
    transformer = pickle.load(file)


# Initialize FastAPI
app = FastAPI(
    title="CoalMine Bearing Failure Prediction API",
    description="Predict bearing failure within 7 days",
    version="1.0.0"
)


@app.get("/")
def home():

    return {
        "message": "CoalMine Bearing Prediction API is running"
    }


@app.post("/predict")
def predict_failure(data: BearingPredictionInput):

    try:

        # Convert input into DataFrame
        input_data = pd.DataFrame([data.model_dump()])

        # Apply preprocessing
        transformed_data = transformer.transform(input_data)

        # Generate prediction
        prediction = automl_model.predict(transformed_data)

        result = int(prediction[0])

        if result == 1:
            label = "Bearing Failure Expected Within 7 Days"
        else:
            label = "No Bearing Failure Expected Within 7 Days"

        return {
            "prediction": result,
            "result": label
        }

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )
